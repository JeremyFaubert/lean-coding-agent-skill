# Retrieval and Context Strategy

Use this reference only when repository discovery is non-trivial.

## The retrieval funnel

### Pass 1: orient, do not ingest

Capture only:

- repository root and active instructions;
- working-tree changes;
- build/package manifests;
- likely module containing the requested behavior;
- exact user-provided symbols, errors, paths, or tests.

Prefer commands equivalent to:

```bash
git status --short
git ls-files
rg -n --hidden --glob '!vendor/**' --glob '!node_modules/**' '<exact-term>'
```

Use `python scripts/repo_probe.py` for a bounded combined view.

### Pass 2: inspect evidence neighborhoods

Start with the definition, caller, and test most likely to decide the implementation. Read narrow ranges around matches, then expand only when a referenced symbol or control flow matters.

Good sequence:

1. failing test/error location;
2. implementation symbol;
3. nearest direct callers;
4. relevant test fixture/config;
5. broader architecture only if the local path cannot explain behavior.

### Pass 3: construct an impact map

Record paths/symbols, not pasted source:

```text
behavior: src/payments/charge.py::charge
caller: src/api/routes.py::create_charge
test: tests/payments/test_charge.py::test_declined_card
config: none
unknown: retry policy ownership
```

This compact map prevents rereads and protects completeness.

## Read budget heuristics

These are defaults, not hard limits:

- start with 40–120 lines around a match;
- inspect at most 3–5 candidate files before reassessing the hypothesis;
- avoid entire files over roughly 400 lines unless structure or control flow requires it;
- avoid broad documentation until exact source search fails;
- do not load generated files, lockfiles, vendored code, snapshots, or build output unless directly implicated.

## Search escalation

Expand only for a reason:

| Signal | Expansion |
|---|---|
| symbol has multiple implementations | inspect dispatch/registration point |
| public signature changes | search all direct call sites and tests |
| schema or serialized shape changes | inspect migrations, compatibility, fixtures |
| permission/auth behavior changes | inspect enforcement and negative-path tests |
| failing targeted test points elsewhere | follow that dependency one ring |
| docs disagree with code | treat executable behavior/tests as primary, note mismatch |

## Avoid duplicate context

- Do not quote a file into a scratchpad; record path, symbol, and conclusion.
- Do not ask a subagent to reread files already understood unless it performs independent review.
- Do not rerun unchanged searches. Narrow or change the hypothesis.
- When a command emits repeated failures, preserve one representative error plus counts.
- After editing, use the diff as the authoritative change summary.

## Information-value test

Before a read or command, answer internally:

> What decision could this output change?

If no concrete decision changes, skip it. If several cheap queries support the same decision, batch them. If a result would be too large, filter before running it.
