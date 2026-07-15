# Live Test Report — Lean Coding Agent v0.1.1

**Test date:** July 15, 2026  
**Environment:** isolated Linux container, Python 3.13.5, Node.js 22.16.0

## Scope

The goal was to execute real Codex CLI and Claude Code A/B runs with and without the skill, while capturing token usage, tool calls, duration, diffs, transcripts, and objective grading results.

## Installed current CLIs

- Codex CLI `0.144.4`
- Claude Code `2.1.210`

Both CLIs installed and launched successfully. Authentication preflight returned:

- Codex: `Not logged in`
- Claude Code: `loggedIn: false`, `authMethod: none`

No real model request was sent and no provider tokens or money were consumed. Real performance claims are therefore intentionally withheld.

## Tests completed

| Test | Result |
|---|---|
| Agent Skill structural validation | Pass |
| Python compilation for installer, helpers, and eval scripts | Pass |
| Project install into `.agents/skills/lean-coding-agent` | Pass |
| Project install into `.claude/skills/lean-coding-agent` | Pass |
| Validation of both installed copies | Pass |
| Bounded-output truncation and full-log retention | Pass |
| Benchmark usage-parser self-test | Pass |
| Authentication preflight and fail-fast behavior | Pass |
| Fresh-clone A/B isolation | Pass |
| Skill installation committed before diff measurement | Pass |
| Objective grade command execution | Pass |
| Transcript, stderr, grade-log, metadata, and CSV retention | Pass |
| End-to-end mocked Codex baseline/skill runs | Pass |
| End-to-end mocked Claude baseline/skill runs | Pass |
| Per-agent median and delta report | Pass |

## New live benchmark runner

`evals/run_live_benchmark.py` now:

1. verifies CLI authentication before spending any run;
2. clones the same repository/ref into a fresh workspace for every repeat;
3. installs the skill only for the skill variant;
4. supports forced and automatic skill activation;
5. invokes Codex with JSONL output and Claude Code with stream-JSON output;
6. records provider-reported usage, tool calls, duration, cost where available, and agent messages;
7. runs a deterministic grading command;
8. records diff size and every raw artifact;
9. appends results safely even when an individual run fails.

## Remaining requirement for a real benchmark

An authenticated Codex CLI and Claude Code CLI are required. Do not paste account tokens or API keys into chat. Run the package locally under the accounts you already use, or authenticate the CLIs directly on a trusted benchmark machine.

Recommended initial run:

```bash
python evals/run_live_benchmark.py --preflight --agent both
python evals/run_live_benchmark.py evals/benchmark.local.jsonl \
  --agent both \
  --variant both \
  --activation forced \
  --repeats 3 \
  --output-dir benchmark-results
python evals/score_results.py benchmark-results/results.csv
```

Use at least five repeats per variant before accepting or rejecting a skill revision.
