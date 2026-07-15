#!/usr/bin/env python3
"""Run a command while keeping large output out of agent context."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import time


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run COMMAND, print bounded output, and save the full log when truncated."
    )
    parser.add_argument("--max-lines", type=int, default=160)
    parser.add_argument("--head-lines", type=int, default=80)
    parser.add_argument("--tail-lines", type=int, default=60)
    parser.add_argument("--max-chars", type=int, default=24000)
    parser.add_argument("--timeout", type=float, default=None)
    parser.add_argument("--cwd", type=Path, default=None)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if args.command and args.command[0] == "--":
        args.command = args.command[1:]
    if not args.command:
        parser.error("provide a command after --")
    if min(args.max_lines, args.head_lines, args.tail_lines, args.max_chars) < 1:
        parser.error("line and character limits must be positive")
    return args


def write_log(text: str) -> Path:
    fd, name = tempfile.mkstemp(prefix="lean-agent-", suffix=".log")
    os.close(fd)
    path = Path(name)
    path.write_text(text, encoding="utf-8", errors="replace")
    return path


def main() -> int:
    args = parse_args()
    started = time.monotonic()
    display = shlex.join(args.command)
    try:
        result = subprocess.run(
            args.command,
            cwd=args.cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=args.timeout,
            check=False,
        )
        output = result.stdout or ""
        code = result.returncode
        timed_out = False
    except subprocess.TimeoutExpired as exc:
        raw = exc.stdout or ""
        if isinstance(raw, bytes):
            raw = raw.decode("utf-8", errors="replace")
        output = raw
        code = 124
        timed_out = True
    duration = time.monotonic() - started
    lines = output.splitlines()
    small = len(lines) <= args.max_lines and len(output) <= args.max_chars

    print(f"$ {display}")
    print(f"exit={code} duration={duration:.2f}s lines={len(lines)} chars={len(output)}")
    if timed_out:
        print("status=timeout")

    if small:
        if output:
            print(output, end="" if output.endswith("\n") else "\n")
    else:
        log_path = write_log(output)
        head = lines[: args.head_lines]
        tail = lines[-args.tail_lines :] if args.tail_lines else []
        omitted = max(0, len(lines) - len(head) - len(tail))
        print(f"full_log={log_path}")
        print("--- output head ---")
        print("\n".join(head))
        print(f"--- {omitted} lines omitted ---")
        print("--- output tail ---")
        print("\n".join(tail))

    return code


if __name__ == "__main__":
    raise SystemExit(main())
