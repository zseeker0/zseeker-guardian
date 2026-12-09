# ZSEEKER GUARDIAN — Master Project Plan

**Tagline:** SEE EVERYTHING. VERIFY EVERYTHING.  
**Short ID:** ZS-GUARDIAN  
**Repository:** `zseeker0/zseeker-guardian`  
**Package:** `zseeker-guardian`  
**CLI:** `zguardian`

## 1. Vision

Build a reliable, cross-platform endpoint security monitoring and investigation platform for Windows and Linux. It should help an owner understand what is happening on their own computers and servers, preserve evidence, surface suspicious behavior with calibrated confidence, and support investigations without silently taking control of a machine.

The first deployment model is one standalone agent per machine. A central controller for multiple machines comes later, after local collection and detection are dependable.

## 2. Product goals

- Inventory processes and network connections on Windows and Linux.
- Inventory accounts, authentication events, persistence locations, services, scheduled tasks, and security configuration in later stages.
- Identify suspicious patterns using explainable, evidence-backed rules.
- Preserve timestamps, source, collection errors, and evidence references.
- Run manual scans and continuous monitoring.
- Export portable reports.
- Eventually manage multiple enrolled devices from one authenticated controller.
- Offer optional AI assistance for summarizing and explaining sanitized evidence.

## 3. Non-goals and boundaries

This project is not intended to:
- Replace a commercial antivirus or endpoint detection platform.
- Promise detection of every malware family, rootkit, or kernel compromise.
- Claim a computer is clean solely because a scan found nothing.
- Automatically delete files, kill processes, quarantine software, or change firewall/account/system settings.
- Collect passwords, tokens, private keys, browser secrets, or unrelated private content.
- Provide arbitrary remote shell execution or remote command-and-control.
- Use AI as the trusted detection engine or grant AI authority over the host.

Any future remediation capability requires a separate design review and explicit human approval. It is not part of the current roadmap baseline.

## 4. Target platforms and operating model

### Supported platforms
- Windows 10/11 and supported Windows Server releases (validate exact versions before release).
- Ubuntu and other Linux distributions only when explicitly tested and documented.
- Python 3.12+ initially.

### Deployment
1. Local standalone CLI first.
2. Optional local service/daemon only after permissions, lifecycle, and update model are designed.
3. Central controller and web dashboard later.
4. Native endpoint collection; do not require Docker on endpoint devices. Docker may be used for future server-side services.

### Multi-device direction
Each device should have a unique identity and local data store. Future enrollment must use authenticated device identity and TLS. Network outages must not erase local findings; queue and retry behavior must be bounded and documented. No public unauthenticated management port.

## 5. Architecture

### Trusted local core
- CLI and later service lifecycle.
- Platform abstraction.
- Read-only collectors.
- Normalized schemas for events, observations, findings, and evidence references.
- Detection rules with explicit evidence requirements.
- Local persistence and report export.
- Audit log for security-relevant application actions.

### Collector layer
Collectors are platform-specific adapters that return typed records plus explicit errors. A collector must:
- Declare its scope and whether it is read-only.
- Avoid privilege escalation.
- Return partial results alongside errors when possible.
- Never silently convert access-denied or unsupported states into empty/clean results.
- Minimize collected data.
- Have unit tests and platform integration tests.

### Detection layer
Rules consume normalized evidence, not raw arbitrary host state. Every rule documents:
- Rule ID and version.
- What it detects and what it does not detect.
- Required data sources.
- Evidence and rationale.
- False-positive conditions.
- Severity and confidence independently.
- Test cases, including negative cases.

### Storage
- Standalone: SQLite is the planned local store when scan history is introduced.
- Central: PostgreSQL is a possible later choice.
- Reports: JSON first; other formats only when needed.
- Define retention, redaction, and deletion behavior before storing sensitive telemetry.

### Future API and dashboard
- API: FastAPI is a candidate, introduced only when central management begins.
- UI: React + TypeScript is a candidate.
- Keep dashboard and API outside the endpoint trusted core.
- Do not expose management APIs directly to the public internet without an explicit threat model and strong authentication.

### Optional AI
AI providers may include local Hermes/Ollama or an external API through a provider-neutral adapter. AI receives only the minimum sanitized evidence required. It may summarize, explain, and suggest investigation steps. It may not execute commands, change system state, approve remediation, or override deterministic detection results.

## 6. Technology baseline

Current choices:
- Python 3.12+.
- Typer CLI.
- Pydantic schemas.
- psutil for initial cross-platform process and socket inventory.
- pytest for tests.
- Ruff for lint and formatting.
- GitHub Actions matrix for Windows/Linux and Python 3.12/3.13.

Later candidates (not approved dependencies until their milestone):
- SQLite, FastAPI, PostgreSQL, React/TypeScript.
- YARA for signature/rule matching after licensing and deployment review.
- Sysmon integration as optional Windows enrichment.
- Native Windows Event Log and Linux journald/audit integrations.
- ClamAV as optional external scanner integration, not a mandatory dependency.

Avoid dependency growth without a documented reason. Pinning/lock strategy and supported version ranges must be considered before a public release.

## 7. User-facing product shape

### CLI first
- `zguardian version`
- `zguardian system info`
- `zguardian health`
- `zguardian scan processes`
- `zguardian scan network`
- Future: scoped scans, findings, monitor status, report export, device enrollment.

Commands must clearly state when collection is partial or permission-limited. Output must not imply a clean security state if data sources failed.

### Future dashboard
- Device inventory and health.
- Scan history.
- Findings and evidence timeline.
- Monitoring status.
- Reports and export.
- Device enrollment and policy status.
- Audit history.

## 8. Milestone strategy

M0 Foundation — complete and CI-verified.  
M1 Read-only process and network inventory — in progress.  
M2 Detection engine — explainable rules and evidence.  
M3 Manual scanner — orchestrated scans, local history, JSON reports.  
M4 Monitoring — event-driven sources, polling reconciliation, local buffering.  
M5 Central controller — enrollment, device identity, authenticated transport, TLS.  
M6 Dashboard — multi-device overview and investigation workflow.  
M7 Optional AI and integrations — sanitized evidence, no host authority.  
M8 Release hardening — packaging, documentation, security review, support matrix.

See [Milestones](MILESTONES.md) for exit criteria.

## 9. Definition of done

A feature is not done merely because it works on the developer's machine. Require:
- Requirements and threat implications documented.
- Unit tests and negative/error-path tests.
- Ruff lint and format pass.
- CI pass on Windows/Linux and supported Python versions.
- Platform-specific integration evidence for OS-dependent behavior.
- Permission behavior documented.
- No secrets in logs, fixtures, or reports.
- Documentation and CLI help updated.
- Known limitations recorded.
- Human review for changes affecting permissions, collection scope, network exposure, or system state.

## 10. Project status discipline

Keep actual status separate from planned status. Use these labels:
- **Planned:** not implemented.
- **In progress:** implementation underway.
- **Implemented, unverified:** code exists but tests/platform checks are incomplete.
- **Verified:** automated and required platform checks passed.
- **Blocked:** dependency, permission, or design decision prevents progress.

Never claim a Windows/Linux host was tested based only on GitHub-hosted CI runners.
