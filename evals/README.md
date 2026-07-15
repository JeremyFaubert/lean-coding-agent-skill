# Evaluation Guide

The objective is not the fewest tokens. It is lower median token/tool use **subject to no meaningful quality regression**.

## Live A/B runner

`run_live_benchmark.py` executes real Codex CLI and Claude Code runs in fresh clones, records provider-reported usage, runs an objective grading command, and saves the full transcript for audit.

Requirements:

- authenticated `codex` and/or `claude` CLI;
- Git;
- a reproducible repository commit for every case;
- a deterministic `grade_command` that returns zero only when the task is correct.

Start with the included manifest:

```bash
cp evals/benchmark.example.jsonl evals/benchmark.local.jsonl
```

Replace its paths, commits, prompts, and grading commands. Then check authentication without spending a model run:

```bash
python evals/run_live_benchmark.py --preflight --agent both
```

Run three repeats of baseline and skill variants:

```bash
python evals/run_live_benchmark.py evals/benchmark.local.jsonl \
  --agent both \
  --variant both \
  --activation forced \
  --repeats 3 \
  --output-dir benchmark-results
```

Summarize:

```bash
python evals/score_results.py benchmark-results/results.csv
```

Use `--activation forced` for the cleanest efficacy test. It invokes `/lean-coding-agent` in Claude Code and explicitly selects `$lean-coding-agent` in Codex. Run a second pass with `--activation auto` to test description-based discovery.

The runner compares only within the same agent/model. Codex and Claude report cache usage differently, so cross-provider token totals are not a valid head-to-head metric.

## A/B protocol

For each case:

1. Select a real repository and immutable commit; every run starts from a fresh clone.
2. Use the same task prompt, model, effort, permissions, tools, environment, and limits.
3. Run both baseline and skill variants.
4. Use at least 5 repeats per variant for decisions; 3 is useful for an initial smoke benchmark.
5. Grade completion and correctness blind to variant where human review is required.
6. Inspect transcripts and diffs when metrics move unexpectedly.

Do not optimize against one repository only. Include easy, moderate, hard, greenfield, and brownfield tasks.

## Required metrics

Efficiency:

- provider-reported input/output tokens;
- cached input where exposed;
- tool and command calls;
- duration and cost where exposed;
- changed-file and diff size.

Quality gates:

- task complete;
- required and hidden/regression tests pass;
- no unintended changes;
- no missed direct consumer after interface changes;
- security and data integrity preserved;
- human or judge quality score for cases that cannot be fully automated.

## Decision rule

Reject a version when task success, correctness, or completeness drops materially, even if token use improves. Among versions that pass the quality floor, prefer the Pareto-dominant version or the one with the best median efficiency at equivalent quality.

## Suggested iteration loop

1. **RED:** run baseline cases and identify concrete waste or failure patterns.
2. **GREEN:** add the minimum instruction that corrects those patterns.
3. **REFACTOR:** shorten wording, move details to references, and retest triggering.
4. Add adversarial cases that tempt over-reading, under-reading, over-planning, over-testing, delegation, or premature stopping.
