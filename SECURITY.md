# Security Policy

## Reporting a vulnerability

Please do not open a public issue for a vulnerability that could expose credentials, execute untrusted code, or weaken repository isolation.

Use GitHub's private vulnerability reporting feature for this repository. Include reproduction steps, affected files, and the expected impact.

## Benchmark safety

The live benchmark runner invokes coding-agent CLIs against repositories. Run it only on repositories and prompts you trust, use isolated test credentials where possible, and inspect grading commands before execution.
