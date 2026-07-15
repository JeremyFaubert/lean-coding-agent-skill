# Verification Strategy

Use this reference when selecting checks is not obvious or a check fails.

## Quality gate

Token savings never compensate for a correctness regression. A run is efficient only after it satisfies the task contract, preserves unrelated behavior, and leaves a scoped diff.

## Risk matrix

| Change | Minimum verification | Escalate when |
|---|---|---|
| comment/text-only | format/docs check if present; diff review | generated docs or examples are tested |
| local pure function | affected unit test + static/type check | shared utility or boundary cases change |
| bug fix | reproduction/regression test + affected suite | root cause crosses modules |
| API/public interface | direct tests + all direct callers + compatibility check | consumers are external or generated |
| schema/migration/data | migration validation + read/write path + rollback/compatibility reasoning | destructive or production data involved |
| auth/security/permissions | positive and negative tests + enforcement path review | trust boundary changes |
| concurrency/retries/time | deterministic targeted tests + race/idempotency reasoning | failure can duplicate/lose work |
| dependency/config/build | lock/config diff + build/startup check | multiple platforms/packages affected |
| refactor | tests before and after; behavior-equivalence review | change crosses package boundaries |

## Escalation ladder

1. Cheapest falsifier: parser, compiler, linter, type checker, or focused reproduction.
2. Exact test for touched behavior.
3. Affected module/package tests.
4. Integration test covering the boundary.
5. Full suite only when scope/risk justifies it or repository policy requires it.

Do not start with the full suite merely because it exists.

## Handling verbose commands

Prefer quiet flags. Otherwise run:

```bash
python scripts/bounded_run.py -- <command> <args>
```

The wrapper prints complete output when small. When large, it prints a head/tail excerpt and writes the full log to a temporary file.

## Failure triage

When a check fails:

1. capture command, exit code, concise error neighborhood, and whether failure is deterministic;
2. decide whether it is caused by the patch, pre-existing, or environmental;
3. run one discriminating check—not the same command unchanged;
4. fix only patch-caused failures;
5. report proven unrelated failures with evidence.

Never claim a check passed when it was skipped, timed out, unavailable, or partially run.

## Final diff review

Before completion verify:

- only intended files changed;
- no debug prints, temporary files, secrets, credentials, or local paths;
- no unexplained generated or formatting churn;
- public behavior and tests agree;
- imports and references introduced by the patch resolve;
- requested edge cases and negative paths are covered where material.
