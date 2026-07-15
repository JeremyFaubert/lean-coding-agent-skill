# Contributing

Contributions that improve token efficiency without reducing correctness are welcome.

## Development workflow

1. Fork the repository and create a focused branch.
2. Keep `SKILL.md` compact; move detailed guidance into `references/`.
3. Add or update an evaluation case for behavioral changes.
4. Run:

```bash
python scripts/validate_skill.py .
python -m compileall -q install.py scripts evals
```

5. Open a pull request explaining the expected quality and token-usage impact.

## Evaluation standard

Token savings are accepted only when the skill variant matches or exceeds the baseline quality score. Prefer repeated A/B runs on fresh repository clones and include raw result files when practical.
