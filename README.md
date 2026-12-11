# ZSEEKER GUARDIAN

**SEE EVERYTHING. VERIFY EVERYTHING.**

Cross-platform endpoint security monitoring and investigation for Windows and Linux.

> M1 adds read-only process and network inventory. It is not a malware scanner or a guarantee that a system is clean.

## Start here
- [Full project plan and Codex handoff](docs/plan/README.md)
- [Master plan](docs/plan/MASTER_PLAN.md)
- [Codex handoff](docs/plan/CODEX_HANDOFF.md)
- [Milestones](docs/plan/MILESTONES.md)
- [Security requirements](docs/plan/SECURITY_REQUIREMENTS.md)
- [Testing and release gates](docs/plan/TESTING_AND_RELEASE.md)
- [NemesIIS CVE-2026-142748 security research note](docs/security/NEMESIIS-CVE-2026-142748.md) — Codex must audit this before claiming coverage.

## Principles
- Read-only by default; no automatic remediation.
- Evidence, severity, and confidence are kept distinct.
- Collection failures are visible, never silently treated as clean results.
- Optional AI stays outside the trusted detection core.
- Never collect passwords, tokens, private keys, command-line arguments, or environment variables.

## Requirements
- Python 3.12+
- Windows or Linux

## Quick start
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
zguardian version
zguardian system info
zguardian health
```

## Read-only inventory
```bash
zguardian scan processes
zguardian scan network
```

Process inventory includes PID, parent PID, process name, status, and start time in the internal record. It deliberately excludes command-line arguments, usernames, and environment variables. Network inventory includes internet socket endpoints, protocol family/type, status, and PID when available. Operating-system permissions may limit visibility; warnings are displayed rather than treated as an empty/clean result.

On Windows, run `zguardian scan network` from an Administrator terminal. The command checks permissions and exits with instructions if the terminal is not elevated; it never requests elevation automatically. Other commands remain usable without elevation.

## Development
```bash
ruff check .
ruff format --check .
pytest
```

See [architecture](docs/architecture.md), [security model](docs/security-model.md), [roadmap](docs/roadmap.md), and [contributing](CONTRIBUTING.md).
