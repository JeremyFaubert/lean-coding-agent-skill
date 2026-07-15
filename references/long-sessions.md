# Long Sessions, Compaction, and Handoffs

Use this reference only for Deep mode, context pressure, session handoff, or multi-agent work.

## Preserve decisions, not transcripts

A compact state should contain no more than needed to resume:

```text
Goal:
Constraints/non-goals:
Acceptance checks:
Decisions and why:
Changed files:
Checks run + result:
Current blocker/unknown:
Next smallest action:
```

Do not paste source, logs, or conversation history. Reference paths, symbols, commands, and log locations.

## When to persist state

Persist only when one of these is true:

- context compaction is imminent;
- work spans distinct phases or sessions;
- another agent/person must continue;
- a long experiment or migration needs an audit trail.

For ordinary tasks, session notes are enough. Avoid adding a progress file to the repository unless project policy allows it. Prefer an existing plan location, an ignored `.agent/` directory, or a temporary path.

## Checkpoint cadence

Checkpoint on state changes, not every tool call:

- contract or approach changes;
- a phase completes;
- a new blocker appears;
- verification materially changes confidence;
- before compaction or handoff.

## Compaction guidance

Keep:

- user goal and constraints;
- accepted design decisions;
- exact changed files/symbols;
- current test status and representative failure;
- remaining acceptance conditions.

Drop:

- abandoned hypotheses;
- routine successful command output;
- source text recoverable from files;
- repeated explanations and narration.

Claude Code supports focused `/compact` and clearing unrelated tasks. Codex supports automatic compaction and session status. Use product-native controls when available, but do not make the workflow depend on them.

## Subagent handoff format

Send:

```text
Objective: one measurable outcome
Scope: exact modules/files or search domain
Constraints: do-not-change boundaries
Questions: at most 3 concrete questions
Evidence: file:symbol or file:line, command/result, uncertainty
Stop: return when questions are answered; do not edit unless authorized
```

Return only deduplicated findings. The parent agent owns integration and final verification.
