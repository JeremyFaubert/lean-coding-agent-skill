# Research Basis and Attribution

This skill is an original synthesis. It paraphrases concepts rather than copying source instructions.

## Primary specifications and product guidance

- **Agent Skills specification** — shared directory structure, frontmatter constraints, progressive disclosure, focused references, and script guidance.
- **OpenAI Codex: Build skills** — Codex skill discovery, concise triggering descriptions, optional scripts/references, and focused-skill guidance.
- **OpenAI Codex: Best practices / AGENTS.md / subagents** — short practical project instructions, layered guidance, and the token cost of multi-agent workflows.
- **Anthropic Claude Code: Skills** — concise skill bodies, supporting files loaded on demand, skill lifecycle, and installation locations.
- **Anthropic Claude Code: Best practices / context window / costs** — aggressive context management, focused compaction, bounded large outputs, and subagent cost discipline.

## Prior art examined

- **multica-ai/andrej-karpathy-skills** (MIT) — think before coding, simplicity, surgical changes, and goal-driven verification.
- **obra/superpowers** (MIT) — evidence-first debugging, verification discipline, and test-driven skill evaluation.
- **anthropics/skills: skill-creator** — draft, baseline, evaluate, iterate, and expand the test set.
- **muratcankoylan/Agent-Skills-for-Context-Engineering** (MIT) — context optimization, compression, filesystem context, multi-agent economics, and evaluation concepts.
- **humanlayer/advanced-context-engineering-for-coding-agents** — intentional compaction and durable task state for brownfield work.
- **NeoLabHQ/context-engineering-kit** (GPL-3.0; ideas only, no copied text/code) — granular installation and minimal-context skill architecture.

## Evidence caution

A 2026 Augment Code benchmark reported lower cost, tool calls, and duration from Karpathy-style rules across its selected coding tasks, while Claude Code showed a small quality decline associated with touching fewer files. This skill therefore treats quality/completeness as a hard gate and uses an explicit impact-surface check rather than minimizing scope blindly.

Source behavior and product paths can change. Revalidate platform-specific installation and lifecycle details before publishing a future major version.
