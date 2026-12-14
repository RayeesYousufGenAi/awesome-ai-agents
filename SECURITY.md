# Security Policy

**Awesome AI Agents** — curated by [Rayees Yousuf](https://github.com/RayeesYousufGenAi).

## Reporting a Vulnerability

Please **do not** open public GitHub issues for suspected security vulnerabilities, exposed credentials, or unsafe code patterns.

Report security issues privately via GitHub Security Advisories (`https://github.com/RayeesYousufGenAi/awesome-ai-agents/security/advisories/new`) or by contacting the maintainer directly. Include:

- Affected directory (`agents/<slug>/`, `scripts/`, `demos/`, or `docs/`).
- Reproduction steps or minimal proof of concept.
- Potential impact (e.g., command injection, path traversal, unsafe dependency).

## Automated Security Controls

- **Dependency scanning:** `.github/workflows/security.yml` runs `pip-audit` across deduplicated requirement manifests.
- **Static analysis:** `bandit -r agents scripts tests demos -ll -q` (0 medium/high findings) and `ruff check scripts tests demos`.
- **Credential-free smoke testing:** `.github/workflows/smoke.yml` verifies startup across 64 shards without cloud API keys.
- **User responsibility:** Never commit API keys, review third-party dependencies before installing, and require human approval before executing consequential external actions.
