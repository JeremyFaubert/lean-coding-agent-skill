#!/usr/bin/env python3
"""Validate the portable structure of an Agent Skill without dependencies."""

from __future__ import annotations

import argparse
from pathlib import Path
import py_compile
import re
import sys

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REF_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ValueError("frontmatter closing delimiter not found")
    block = text[4:end]
    data: dict[str, str] = {}
    for line in block.splitlines():
        if line.startswith(" ") or not line.strip() or ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"\'')
    return data, text[end + 5 :]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", nargs="?", type=Path, default=Path.cwd())
    args = parser.parse_args()
    root = args.skill.resolve()
    skill_file = root / "SKILL.md"
    errors: list[str] = []
    warnings: list[str] = []

    if not skill_file.is_file():
        print(f"ERROR: missing {skill_file}", file=sys.stderr)
        return 1

    text = skill_file.read_text(encoding="utf-8")
    try:
        meta, body = parse_frontmatter(text)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    name = meta.get("name", "")
    description = meta.get("description", "")
    if not name:
        errors.append("missing required frontmatter field: name")
    elif not NAME_RE.fullmatch(name):
        errors.append("name must use lowercase letters, numbers, and single hyphens")
    if name and root.name != name:
        errors.append(f"directory name {root.name!r} must match skill name {name!r}")
    if not description:
        errors.append("missing required frontmatter field: description")
    elif len(description) > 1024:
        errors.append("description exceeds 1024 characters")
    if len(name) > 64:
        errors.append("name exceeds 64 characters")
    if "compatibility" in meta and len(meta["compatibility"]) > 500:
        errors.append("compatibility exceeds 500 characters")

    lines = text.count("\n") + 1
    if lines > 500:
        errors.append(f"SKILL.md has {lines} lines; maximum recommended is 500")
    words = len(body.split())
    if words > 3600:
        warnings.append(f"SKILL.md body has {words} words; consider stronger progressive disclosure")

    for ref in REF_RE.findall(body):
        if "://" in ref or ref.startswith("#"):
            continue
        target = (root / ref).resolve()
        try:
            target.relative_to(root)
        except ValueError:
            errors.append(f"reference escapes skill root: {ref}")
            continue
        if not target.exists():
            errors.append(f"missing referenced file: {ref}")

    for script in (root / "scripts").glob("*.py") if (root / "scripts").exists() else []:
        try:
            py_compile.compile(str(script), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"Python compile failed for {script.relative_to(root)}: {exc.msg}")

    for warning in warnings:
        print(f"WARN: {warning}")
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)

    print(f"name={name or '[missing]'} lines={lines} body_words={words} references_checked={len(REF_RE.findall(body))}")
    if errors:
        print(f"validation=failed errors={len(errors)}", file=sys.stderr)
        return 1
    print("validation=passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
