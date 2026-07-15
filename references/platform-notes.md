# Codex and Claude Code Notes

The skill body uses only the shared Agent Skills format. Product-specific installation locations differ.

## Codex

Project scope:

```text
<repo>/.agents/skills/lean-coding-agent/SKILL.md
```

User scope:

```text
~/.agents/skills/lean-coding-agent/SKILL.md
```

Codex initially sees skill names/descriptions and loads the full `SKILL.md` only when selected. Keep the description precise and the body compact. Repository-specific conventions belong in `AGENTS.md`, not this general workflow skill.

## Claude Code

Project scope:

```text
<repo>/.claude/skills/lean-coding-agent/SKILL.md
```

User scope:

```text
~/.claude/skills/lean-coding-agent/SKILL.md
```

Claude Code retains an invoked skill in session context. Avoid repeatedly invoking the skill with changing arguments because changed rendered content may be appended again. Keep large references on demand. Use `/clear` between unrelated tasks and focused `/compact` for long tasks when appropriate.

## One canonical source

This package's `install.py` can copy or link the same source skill into both locations. Copy mode is most reliable on Windows. Link mode reduces drift where symlinks are supported.

## Optional instruction shim

Auto-selection can vary by task and installed-skill count. For projects where this workflow should apply to every coding task, add one concise instruction to `AGENTS.md` and `CLAUDE.md`:

```text
For coding work, invoke the installed lean-coding-agent skill and treat correctness as the quality floor for token optimization.
```

Do not paste the full skill into either instruction file; that defeats progressive disclosure.
