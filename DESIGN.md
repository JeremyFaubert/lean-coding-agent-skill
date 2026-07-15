# Design Notes

## Goal

Increase verified coding output per token across Codex and Claude Code without trading away correctness, completeness, security, or maintainability.

## Architecture

1. **Portable core:** `SKILL.md` uses only shared Agent Skills frontmatter and contains the rules that must remain active throughout a coding task.
2. **Progressive references:** detailed retrieval, verification, long-session, and platform guidance is loaded only when the current task needs it.
3. **Deterministic helpers:** repository orientation, verbose command capture, validation, installation, and benchmark scoring are implemented as scripts so agents do not repeatedly synthesize them in context.
4. **Quality-gated evaluation:** token, tool-call, file-read, log-volume, and duration improvements count only for runs that pass completion and correctness gates.

## Main hypotheses

- Mode selection reduces planning overhead on easy tasks.
- Search-first, range-limited reading reduces duplicate and irrelevant file ingestion.
- A completeness guard preserves quality better than an unconditional “touch fewer files” rule.
- A verification ladder avoids both under-testing and expensive full-suite-first behavior.
- Bounded command output prevents logs from becoming the dominant context cost.
- Single-agent default reduces duplicated context; narrow delegation still helps genuinely parallel work.
- Compact state preserves long-horizon decisions more efficiently than transcript-style progress files.

## Non-goals

- Forcing the cheapest model or lowest reasoning level.
- Replacing repository-specific `AGENTS.md` or `CLAUDE.md` conventions.
- Minimizing tokens at the expense of hidden-test performance or engineering judgment.
- Automatically modifying model configuration, permissions, or compaction thresholds.

## Current status

Version 0.1.0 is structurally validated and its helper scripts are smoke-tested. It has not yet been benchmarked across live Codex and Claude Code runs. Use the included A/B eval kit before making quantitative performance claims.

## Recommended next iteration

Run the ten provided cases across at least two repositories and both agents. Inspect failures for four competing risks: over-reading, under-reading, over-verification, and premature stopping. Change only instructions tied to observed failures, then rerun the same cases plus new adversarial cases.
