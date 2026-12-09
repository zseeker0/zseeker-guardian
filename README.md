# ZSEEKER GUARDIAN

**SEE EVERYTHING. VERIFY EVERYTHING.**

Cross-platform endpoint security monitoring and investigation for Windows and Linux.

> M0 is a foundation release, not a malware scanner or a guarantee that a system is clean.

## Principles
- Read-only by default; no automatic remediation.
- Evidence, severity, and confidence are kept distinct.
- Collection failures are visible, never silently treated as clean results.
- Optional AI stays outside the trusted detection core.
- Never collect passwords, tokens, private keys, or secret file contents.

## Requirements
- Python 3.12+
- Windows or Linux

## Quick start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
zguardian version
zguardian system info
zguardian health
```

## M0 scope
M0 provides project foundations, platform identification, validated data models, safe collector contracts, logging, CLI health checks, tests, and CI. It does not yet perform endpoint threat detection or privileged collection.

## Development
```bash
ruff check .
ruff format --check .
pytest
```

See [architecture](docs/architecture.md), [security model](docs/security-model.md), [roadmap](docs/roadmap.md), and [contributing](CONTRIBUTING.md).
