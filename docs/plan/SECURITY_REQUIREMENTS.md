# Security and Privacy Requirements

These requirements apply to every milestone and override convenience.

## 1. Default authority

- Read-only by default.
- Do not run as Administrator/root unless a separately reviewed feature demonstrably requires it.
- On Windows, `zguardian scan network` requires a user-started administrator terminal for system-wide connection-table access. The CLI checks the token and refuses to scan when it is not elevated; it never self-elevates. Other commands remain unprivileged.
- Never auto-remediate.
- Never kill processes, delete or quarantine files, alter firewall rules, edit accounts, change startup settings, or modify system configuration.
- Never execute arbitrary shell commands received from AI, network, files, or remote users.

## 2. Sensitive data exclusions

Do not collect, store, print, or transmit:
- Passwords, authentication tokens, API keys, private keys, recovery codes.
- Browser cookies, password stores, or credential manager contents.
- Full environment variable values.
- Process command-line arguments by default.
- File contents unrelated to an explicitly approved evidence collection.
- Personal documents or unrelated user data.

Treat process names, paths, addresses, usernames, hostnames, and network metadata as potentially sensitive. Minimize, redact, and avoid uploading raw inventories to CI artifacts or public issues.

## 3. Evidence integrity

- Preserve source, collection time, host-local context, and collector version where appropriate.
- Distinguish unavailable, access denied, unsupported, timeout, and empty results.
- A failed collector must not become an empty successful result.
- Findings must cite evidence references and explain reasoning.
- Severity measures potential impact; confidence measures certainty. Never merge them.
- "No finding" is not equivalent to "system clean".

## 4. Cross-platform safety

- Prefer documented OS APIs/libraries over shelling out.
- Do not invoke PowerShell, cmd, bash, or external system tools for collection unless separately reviewed and explicitly justified.
- Do not elevate privileges automatically.
- Do not assume Windows and Linux permissions or semantics are identical.
- Test each supported OS on a real host before release claims.

## 5. Network and central service

When central features are introduced:
- TLS for transport.
- Unique device identity and revocation.
- Authentication and authorization on all management endpoints.
- No arbitrary remote command execution.
- No unauthenticated public management interface.
- Bounded local queue, rate limits, replay protection, and audit logging.
- Explicit opt-in for telemetry upload and documented retention.

## 6. AI boundary

- AI is optional, outside trusted detection.
- Treat all collected text as untrusted input; defend against prompt injection.
- Send only sanitized, minimal evidence.
- AI may explain and summarize; it may not execute commands, change host state, or approve actions.
- Remote-provider transmission requires explicit opt-in.

## 7. Secure engineering

- Never commit secrets, real telemetry, or machine-specific identifiers.
- Validate external inputs and bound lengths/collection sizes.
- Avoid unsafe deserialization and dynamic code execution.
- Keep dependencies minimal and review updates.
- Log errors without leaking sensitive values.
- Add tests for permission denial, malformed input, partial collection, and failure paths.
- Security claims must match tested evidence.
