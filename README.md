# Lean Coding Agent

[![Validate skill](https://github.com/JeremyFaubert/lean-coding-agent-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/JeremyFaubert/lean-coding-agent-skill/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A cross-compatible Agent Skill for Codex and Claude Code that reduces wasteful context, file reads, tool calls, verbose logs, sidequests, and unnecessary edits **without lowering the correctness bar**.

## What improves on Karpathy-style guidelines

Karpathy-inspired skills are strong at preventing overengineering and drive-by changes. This skill keeps those strengths and adds:

- a completeness guard so “surgical” does not become “missed dependency”;
- just-in-time repository retrieval with one-ring scope expansion;
- mode selection so trivial tasks do not pay for heavyweight planning;
- risk-based verification instead of always running either too little or everything;
- bounded command output and a deterministic repository probe;
- explicit rules for subagent economics, compaction, handoffs, and stopping;
- an A/B evaluation kit that treats quality as a hard gate before token savings count.

## Install

Python 3.9+ is needed only for the installer and helper scripts.

### User-wide install for both agents

```bash
python install.py --user --agent both
```

### Project-local install for both agents

From the extracted package, point the installer at the target repository:

```bash
python install.py --project /path/to/repository --agent both
```

When the package is stored beside the target repository, for example:

```bash
python lean-coding-agent/install.py --project my-repository --agent both
```

The installer copies the skill to:

- Codex: `.agents/skills/lean-coding-agent` or `~/.agents/skills/lean-coding-agent`
- Claude Code: `.claude/skills/lean-coding-agent` or `~/.claude/skills/lean-coding-agent`

Use `--force` to replace an existing install. Use `--link` to create symlinks instead of copies on systems where symlinks are reliable.

## Invoke

Codex can match the description automatically or invoke the skill explicitly through its skill selector. Claude Code can match it automatically or run:

```text
/lean-coding-agent
```

For maximum consistency, add the one-line file from `adapters/` to the applicable project instructions.

## Validate

```bash
python scripts/validate_skill.py .
```

## Evaluate

The package includes a headless A/B runner for authenticated Codex CLI and Claude Code sessions. It creates a fresh clone per run, captures provider-reported token usage and transcripts, runs an objective grading command, and compares baseline versus skill variants.

```bash
python evals/run_live_benchmark.py --preflight --agent both
python evals/run_live_benchmark.py evals/benchmark.local.jsonl --agent both --variant both --repeats 3
python evals/score_results.py benchmark-results/results.csv
```

See `evals/README.md` for manifest format and methodology. Token/tool savings count only when completion and correctness do not regress.

## License

MIT. The skill synthesizes ideas from the sources listed in `references/sources.md`; it does not reproduce their instruction text.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Optimization proposals should include a quality safeguard and a reproducible benchmark plan.
