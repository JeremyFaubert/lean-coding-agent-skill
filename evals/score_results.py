#!/usr/bin/env python3
"""Summarize Lean Coding Agent A/B benchmark CSV data."""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path
from statistics import median
from typing import Iterable

NUMERIC_CANDIDATES = [
    "input_tokens", "cached_input_tokens", "output_tokens", "total_tokens",
    "tool_calls", "command_calls", "file_change_events", "file_reads",
    "unique_files_read", "tool_output_chars", "duration_s", "changed_files",
    "insertions", "deletions", "quality_score", "total_cost_usd",
]


def as_bool(value: str) -> bool:
    return value.strip().lower() in {"1", "true", "yes", "y"}


def numbers(rows: Iterable[dict[str, str]], key: str) -> list[float]:
    values: list[float] = []
    for row in rows:
        value = row.get(key, "").strip()
        if not value:
            continue
        try:
            values.append(float(value))
        except ValueError:
            pass
    return values


def eligible(row: dict[str, str]) -> bool:
    return (
        as_bool(row.get("task_complete", ""))
        and as_bool(row.get("tests_passed", ""))
        and not as_bool(row.get("unintended_changes", ""))
    )


def group_key(row: dict[str, str]) -> tuple[str, str]:
    return (row.get("agent", "all") or "all", row.get("variant", "unknown"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()

    with args.csv_file.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        print("No rows found.")
        return 1

    groups: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        groups[group_key(row)].append(row)

    medians: dict[tuple[str, str], dict[str, float]] = {}
    for key, items in sorted(groups.items()):
        agent, variant = key
        print(f"[{agent}/{variant}] runs={len(items)}")
        medians[key] = {}
        for metric in NUMERIC_CANDIDATES:
            values = numbers(items, metric)
            if values:
                medians[key][metric] = median(values)
                print(f"  median_{metric}={medians[key][metric]:.2f}")
        for boolean in ("task_complete", "tests_passed", "unintended_changes"):
            values = [as_bool(r[boolean]) for r in items if r.get(boolean, "").strip()]
            if values:
                print(f"  {boolean}_rate={sum(values) / len(values):.1%}")
        print(f"  quality_gate_rate={sum(eligible(r) for r in items) / len(items):.1%}")

    agents = sorted({key[0] for key in groups})
    for agent in agents:
        baseline = medians.get((agent, "baseline"), {})
        skill = medians.get((agent, "skill"), {})
        if not baseline or not skill:
            continue
        print(f"[{agent}/skill-vs-baseline]")
        for metric in ("total_tokens", "input_tokens", "output_tokens", "tool_calls", "command_calls", "duration_s", "changed_files", "total_cost_usd"):
            before = baseline.get(metric)
            after = skill.get(metric)
            if before is None or after is None or before == 0:
                continue
            delta = (after - before) / before
            print(f"  {metric}_delta={delta:+.1%} ({before:.2f} -> {after:.2f})")
        base_gate = sum(eligible(r) for r in groups[(agent, "baseline")]) / len(groups[(agent, "baseline")])
        skill_gate = sum(eligible(r) for r in groups[(agent, "skill")]) / len(groups[(agent, "skill")])
        print(f"  quality_gate_delta={skill_gate - base_gate:+.1%} ({base_gate:.1%} -> {skill_gate:.1%})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
