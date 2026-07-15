#!/usr/bin/env python3
"""Install Lean Coding Agent for Codex, Claude Code, or both."""

from __future__ import annotations

import argparse
from pathlib import Path
import shutil
import sys
from typing import Optional

SKILL_NAME = "lean-coding-agent"


def destinations(scope: str, base: Optional[Path], agent: str) -> list[Path]:
    roots: list[Path] = []
    if scope == "user":
        home = Path.home()
        if agent in {"codex", "both"}:
            roots.append(home / ".agents" / "skills" / SKILL_NAME)
        if agent in {"claude", "both"}:
            roots.append(home / ".claude" / "skills" / SKILL_NAME)
    else:
        project = (base or Path.cwd()).resolve()
        if agent in {"codex", "both"}:
            roots.append(project / ".agents" / "skills" / SKILL_NAME)
        if agent in {"claude", "both"}:
            roots.append(project / ".claude" / "skills" / SKILL_NAME)
    return roots


def install(source: Path, destination: Path, force: bool, link: bool) -> None:
    try:
        destination.resolve().relative_to(source.resolve())
    except ValueError:
        pass
    else:
        raise OSError(f"destination cannot be inside the source package: {destination}")
    if destination.exists() or destination.is_symlink():
        if not force:
            raise FileExistsError(f"{destination} exists; use --force to replace it")
        if destination.is_symlink() or destination.is_file():
            destination.unlink()
        else:
            shutil.rmtree(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    if link:
        destination.symlink_to(source, target_is_directory=True)
    else:
        shutil.copytree(
            source,
            destination,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "*.zip"),
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    scope = parser.add_mutually_exclusive_group(required=True)
    scope.add_argument("--user", action="store_true", help="install under the current user's home directory")
    scope.add_argument("--project", type=Path, metavar="PATH", help="install inside a repository")
    parser.add_argument("--agent", choices=["codex", "claude", "both"], default="both")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--link", action="store_true", help="symlink instead of copy")
    args = parser.parse_args()

    source = Path(__file__).resolve().parent
    if source.name != SKILL_NAME or not (source / "SKILL.md").is_file():
        print("Run install.py from inside the lean-coding-agent package.", file=sys.stderr)
        return 2

    scope_name = "user" if args.user else "project"
    try:
        for dest in destinations(scope_name, args.project, args.agent):
            install(source, dest, args.force, args.link)
            print(f"installed: {dest}")
    except (OSError, FileExistsError) as exc:
        print(f"install failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
