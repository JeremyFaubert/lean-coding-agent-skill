#!/usr/bin/env python3
"""Produce a bounded, high-signal repository orientation report."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path
import subprocess
import sys

INSTRUCTION_NAMES = {
    "AGENTS.md", "AGENTS.override.md", "CLAUDE.md", "CONTRIBUTING.md",
}
MANIFEST_NAMES = {
    "package.json", "pnpm-workspace.yaml", "pyproject.toml", "requirements.txt",
    "Cargo.toml", "go.mod", "pom.xml", "build.gradle", "settings.gradle",
    "Gemfile", "composer.json", "mix.exs", "Makefile", "justfile",
    "docker-compose.yml", "compose.yml", "Dockerfile",
}
SKIP_PARTS = {".git", ".agents", ".claude", "__pycache__", "node_modules", "vendor", "dist", "build", ".next", ".venv", "venv"}


def run_git(root: Path, *args: str) -> tuple[int, str]:
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), *args],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
    except FileNotFoundError:
        return 127, ""
    return proc.returncode, proc.stdout.strip()


def find_root(start: Path) -> Path:
    code, out = run_git(start, "rev-parse", "--show-toplevel")
    return Path(out) if code == 0 and out else start.resolve()


def tracked_files(root: Path) -> list[Path]:
    code, out = run_git(root, "ls-files")
    if code == 0:
        return [Path(line) for line in out.splitlines() if line]
    result = []
    for path in root.rglob("*"):
        if path.is_file() and not SKIP_PARTS.intersection(path.relative_to(root).parts):
            result.append(path.relative_to(root))
    return sorted(result)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, default=Path.cwd())
    parser.add_argument("--query", action="append", default=[], help="case-insensitive path filter; repeatable")
    parser.add_argument("--max-files", type=int, default=120)
    args = parser.parse_args()

    root = find_root(args.path)
    files = tracked_files(root)
    suffixes = Counter((p.suffix.lower() or "[none]") for p in files)
    top_dirs = Counter((p.parts[0] if len(p.parts) > 1 else "[root]") for p in files)

    print(f"root: {root}")
    code, branch = run_git(root, "branch", "--show-current")
    print(f"branch: {branch or '[detached/unknown]'}")
    code, status = run_git(root, "status", "--short")
    print("status:")
    print(status or "  clean or unavailable")

    instructions = [p for p in files if p.name in INSTRUCTION_NAMES or p.name.startswith("AGENTS.")]
    manifests = [p for p in files if p.name in MANIFEST_NAMES]
    print("instructions:")
    for p in instructions[:30]:
        print(f"  {p}")
    if not instructions:
        print("  none found")

    print("manifests:")
    for p in manifests[:40]:
        print(f"  {p}")
    if not manifests:
        print("  none found")

    print("top directories by tracked files:")
    for name, count in top_dirs.most_common(20):
        print(f"  {name}: {count}")

    print("file types:")
    for suffix, count in suffixes.most_common(20):
        print(f"  {suffix}: {count}")

    if args.query:
        lowered = [q.lower() for q in args.query]
        matches = [p for p in files if all(q in str(p).lower() for q in lowered)]
        print(f"path matches ({len(matches)}):")
        for p in matches[: args.max_files]:
            print(f"  {p}")
        if len(matches) > args.max_files:
            print(f"  ... {len(matches) - args.max_files} omitted")

    print(f"tracked_files: {len(files)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
