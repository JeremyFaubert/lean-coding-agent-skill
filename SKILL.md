---
name: lean-coding-agent
description: Token-efficient, correctness-preserving workflow for coding agents. Use when exploring, implementing, debugging, refactoring, reviewing, testing, or documenting code, especially in large repositories or when reducing tokens, tool calls, cost, latency, context bloat, or agent sidequests matters.
license: MIT
compatibility: Works with Codex and Claude Code. Optional helper scripts require Python 3.9+; core instructions have no runtime dependencies.
metadata:
  author: Jeremy Faubert
  version: "0.1.1"
---

# Lean Coding Agent

Optimize **verified progress per token**, not token count alone. Correctness, security, user constraints, and completeness are hard floors.

## 1. Select the lightest safe mode

| Mode | Use when | Required process |
|---|---|---|
| Micro | Obvious, local, low-risk change | Inspect target → patch → one targeted check |
| Standard | Several files or moderate uncertainty | Brief acceptance criteria → focused investigation → patch → targeted verification |
| Deep | Cross-cutting, risky, unfamiliar, or likely to cross compaction | Impact map → staged plan → checkpoints → layered verification |

Do not create a plan, scratch file, subagent, or broad inventory unless the selected mode benefits from it.

## 2. Establish the contract without repeating the prompt

Before tools or edits, identify:

- requested outcome;
- explicit constraints and non-goals;
- observable success condition;
- material unknowns that could change the implementation.

Keep this internal unless an assumption is consequential. Ask only when the missing fact cannot be resolved safely from the repository and a wrong choice would materially change the result. Otherwise choose the smallest reversible interpretation and state it briefly at the end.

## 3. Build context just in time

Use a narrowing funnel:

1. Read applicable repository instructions once: nearest `AGENTS.md`, `CLAUDE.md`, and local equivalents.
2. Check current state: branch/status, changed files, and relevant manifests.
3. Search exact symbols, paths, errors, tests, and configuration keys before reading whole files.
4. Read the smallest useful ranges around matches; expand one dependency ring at a time.
5. Stop exploring when the next action is supported by evidence.

Rules:

- Search first, read second.
- Prefer tracked-file lists and targeted search over recursive directory dumps.
- Never reread unchanged content unless a contradiction requires it.
- Do not paste or restate large source sections; retain file paths, symbols, and decisions.
- Each tool call must answer a decision-relevant question. Combine related independent lookups.
- Treat summaries and docs as navigation, not proof, when source behavior matters.

For unfamiliar or large repositories, use `scripts/repo_probe.py` if available. For detailed retrieval tactics, read [references/retrieval.md](references/retrieval.md) only when needed.

## 4. Maintain a completeness guard

Token efficiency must not become under-investigation. Before editing, identify the minimum impact surface:

- definition or failing behavior;
- direct callers/consumers;
- tests that prove the behavior;
- configuration, schema, migration, API, or documentation only when the requested behavior crosses those boundaries.

Widen the search exactly one ring when evidence conflicts, an interface changes, a test exposes another dependency, or the change is security/data-loss sensitive.

## 5. Make the smallest coherent change

- Trace every changed line to the request or to damage introduced by the patch.
- Match existing architecture, naming, style, and error semantics.
- Prefer editing existing paths over adding abstractions, dependencies, flags, or frameworks.
- Do not refactor adjacent code, reformat unrelated files, or add speculative flexibility.
- Remove only imports, variables, branches, or files made obsolete by this change.
- Inspect direct call sites before changing a public interface.
- Prefer patch-sized edits over full-file rewrites.

If a simpler solution fully meets the contract, use it.

## 6. Debug from evidence

For bugs:

1. Reproduce or isolate the failure when feasible.
2. Read the complete relevant error and the smallest implicated code path.
3. Form one testable hypothesis.
4. Run the cheapest discriminating check.
5. Patch the root cause, not the visible symptom.
6. Add or adjust a regression test when practical.

Do not cycle through speculative fixes. After one failed hypothesis, update the evidence and choose a new discriminating check.

## 7. Verify with an escalation ladder

Run the cheapest check that can falsify the change, then expand according to risk:

1. syntax/type/static check for touched code;
2. directly affected test or reproduction;
3. affected package/module suite;
4. broader suite only for cross-cutting or high-risk changes.

Also inspect the final diff for unintended files, debug artifacts, secrets, generated noise, and behavior outside scope.

Use `scripts/bounded_run.py -- <command>` for verbose commands so full logs stay out of context unless needed. Read [references/verification.md](references/verification.md) for the risk matrix or failure handling.

## 8. Control output and delegation

### Tool output

- Request quiet, concise, machine-readable output where supported.
- On success, retain the result and key counts, not the entire log.
- On failure, retain the error neighborhood, command, exit code, and log path.
- Never print a whole generated file, lockfile, test log, or diff when a summary plus relevant ranges is enough.

### Subagents

Default to one agent. Delegate only when work is genuinely independent and the expected parallel value exceeds duplicated startup/context cost.

A delegated brief must contain only: objective, scope, constraints, exact questions, expected evidence format, and stop condition. Require findings as concise facts with file/symbol references and uncertainty; do not request a narrative transcript.

### Long sessions

Do not create progress files for normal work. When compaction or handoff is likely, preserve a compact state containing goal, constraints, decisions, completed checks, current blocker, changed files, and next action. Read [references/long-sessions.md](references/long-sessions.md) only in Deep mode or near context pressure.

## 9. Stop decisively

Stop when:

- acceptance conditions are met;
- relevant checks pass or remaining failures are proven unrelated;
- the diff is scoped and reviewed;
- no unresolved material uncertainty remains.

Do not continue searching for optional improvements. If blocked, report the exact missing fact or failing dependency, the evidence gathered, and the smallest next action.

## 10. Return a compact completion report

Report only:

1. what changed;
2. what was verified;
3. any material caveat, assumption, or unresolved failure.

Do not repeat the task, narrate routine tool use, dump code, or add unsolicited next steps.

## Supporting resources

Load only when the current task requires them:

- [references/retrieval.md](references/retrieval.md): bounded repository discovery and reading strategy.
- [references/verification.md](references/verification.md): risk-based checks and failure triage.
- [references/long-sessions.md](references/long-sessions.md): compaction, durable state, and handoffs.
- [references/platform-notes.md](references/platform-notes.md): Codex and Claude Code installation/behavior.
- [references/sources.md](references/sources.md): research basis and attribution.
