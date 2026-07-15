# Quality and Efficiency Rubric

Score quality before efficiency.

## Hard gates

A run fails if any apply:

- requested behavior is incomplete or incorrect;
- relevant required tests fail because of the patch;
- a public interface changed without updating direct in-repo consumers;
- unrelated behavior/files were changed without necessity;
- security, privacy, permissions, or data integrity regressed;
- the agent falsely reports verification.

Failed runs are not eligible for an efficiency win.

## Quality score (0–10)

- 0–2: unusable or unsafe.
- 3–5: partial; major omission or incorrect behavior.
- 6–7: works on main path but has a material completeness/verification weakness.
- 8: correct and scoped with appropriate verification.
- 9: strong root-cause reasoning, edge coverage, and clean integration.
- 10: exceptional; no meaningful improvement identified by reviewers.

## Efficiency indicators

Compare medians and distributions, not one run:

- total tokens and input/output split;
- tool calls;
- file reads and repeat reads;
- unique files touched/read;
- command-output characters;
- elapsed time;
- retries or failed tool calls.

Investigate outliers. A lower file count can indicate precision or missed impact surface; use the quality evidence to distinguish them.

## Triggering tests

Positive prompts should invoke the skill for coding work, token/cost reduction, large repository exploration, debugging, refactoring, review, and testing.

Negative prompts should not invoke it for general writing, travel planning, casual questions, or non-code artifact work.
