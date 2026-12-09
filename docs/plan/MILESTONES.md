# Milestones and Acceptance Criteria

Each milestone is a gated delivery. Do not skip gates or silently expand scope.

## M0 — Foundation

**Status:** Verified by GitHub Actions on Windows/Linux with Python 3.12/3.13.

Deliverables:
- Python package and CLI.
- Platform identification and health checks.
- Event/finding schemas.
- Read-only collector contract.
- Structured logging.
- pytest/Ruff and GitHub Actions.

Exit: all CI matrix jobs pass; architecture and security baseline documented.

## M1 — Read-only inventory

**Status:** Implemented, unverified.

Deliverables:
- Process inventory for Windows/Linux.
- Internet socket inventory for Windows/Linux.
- Minimal typed records.
- Explicit permission and collection errors.
- CLI commands for each inventory.
- Unit and platform smoke tests.

Acceptance:
- No command-line arguments, environment variables, credentials, or unrelated user data collected.
- No privilege escalation or host modifications.
- Partial results and errors are visible.
- Empty results are not interpreted as clean.
- All CI jobs pass.
- Real Windows and Linux smoke tests documented.

## M2 — Detection engine

Deliverables:
- Rule interface and rule metadata.
- Evidence model and references.
- Severity and confidence remain independent.
- First small set of conservative, explainable rules.
- Positive, negative, edge, and insufficient-evidence tests.

Candidate rule categories (must be justified before implementation):
- Unexpected process characteristics using available safe metadata.
- Unusual listening/network exposure only with contextual evidence.
- Known persistence indicators only after dedicated collectors exist.

Acceptance:
- Every finding points to evidence.
- Rules state false-positive conditions and limitations.
- No rule declares compromise from a single weak indicator.
- No external AI dependency in the trusted rule engine.

## M3 — Manual scanner and reports

Deliverables:
- Scan orchestration and scope selection.
- Local SQLite history after schema/retention review.
- Findings list and detail commands.
- JSON report export with redaction.

Acceptance:
- User sees scan coverage, skipped sources, and errors.
- Reports are deterministic, versioned, and privacy-minimized.
- Storage retention and deletion are documented.

## M4 — Continuous monitoring

Deliverables:
- Event-driven sources where supported.
- Periodic reconciliation for missed events.
- Bounded local queue and outage recovery.
- Service/daemon lifecycle design.

Acceptance:
- Resource use and retention limits measured.
- Start/stop/uninstall behavior documented.
- No silent loss of events.
- No privileged service until threat model and permissions are reviewed.

## M5 — Central controller

Deliverables:
- Device enrollment and unique identity.
- Authenticated transport and TLS.
- Server-side API and device inventory.
- Local buffering and retry.
- Revocation and key rotation design.

Acceptance:
- No arbitrary remote shell or command execution.
- No public unauthenticated management port.
- Authentication, authorization, replay, and network threat tests.
- Device can revoke/re-enroll safely.

## M6 — Dashboard

Deliverables:
- Multi-device overview.
- Health and monitoring state.
- Findings and evidence timeline.
- Scan history and reports.
- User/account access controls and audit log.

Acceptance:
- API authorization on every sensitive endpoint.
- Secure session and CSRF/CORS design where applicable.
- No raw secrets or unnecessary telemetry in browser.
- Accessibility and operational documentation.

## M7 — Optional AI and integrations

Deliverables:
- Provider-neutral adapter.
- Hermes/Ollama/external API options only after privacy review.
- Sanitized evidence summaries and investigation explanations.
- Human-readable provenance and uncertainty.

Acceptance:
- AI cannot execute commands or mutate hosts.
- AI output is clearly advisory and cannot alter deterministic severity/confidence.
- Prompt injection in collected evidence is treated as untrusted data.
- Data sent to remote providers is opt-in and minimized.

## M8 — Release hardening

Deliverables:
- Supported OS/Python matrix.
- Packaging and installation/uninstallation.
- Dependency and supply-chain review.
- Threat model and security review.
- User docs, changelog, release process, and support policy.
- License decision by repository owner.

Acceptance:
- Reproducible release checks.
- Clean CI and documented integration tests.
- No unresolved critical security issues.
- License is selected explicitly; do not assume one.
