# Instructions for coding agents

## First read
- Read this file, then `docs/plan/README.md` and every document in `docs/plan/`.
- Audit the current Git state, repository tree, and latest CI before making changes.
- Follow `docs/plan/CODEX_HANDOFF.md` for the current next task and required final report.

## Non-negotiable safety
- Default to read-only behavior. Never implement automatic remediation.
- On Windows, only the network scan requires an elevated terminal; the CLI must not self-elevate.
- Do not kill processes, delete files, change firewall/system settings, or modify accounts.
- Never collect or print passwords, tokens, private keys, or secret file contents.
- Do not collect process command-line arguments or environment variable values by default.
- Never execute arbitrary shell commands from AI, network input, or remote controllers.
- Do not label suspicion as confirmed compromise without validated evidence.
- Keep severity and confidence separate.
- Preserve collection errors and evidence references; never silently convert errors to empty/clean results.
- AI is optional and must not be part of the trusted detection core.

## Engineering workflow
- Work on one milestone at a time; do not expand scope without approval.
- Audit repository state before changes. Never reset, force-push, or overwrite user work.
- Make small, reviewable changes and tests alongside implementation.
- Run Ruff and pytest; report exact commands and outcomes. Do not claim unrun tests passed.
- Keep Windows and Linux behavior explicit. Do not claim cross-platform validation from a single OS.
- Document platform limitations and evidence requirements for detection rules.
- Avoid adding dependencies without a clear need.
- Ask before adding a license or making public-facing legal claims.
- Update `docs/plan/` whenever milestone status, architecture, security requirements, or next steps change.
- Do not mark a milestone verified until all acceptance criteria in `docs/plan/MILESTONES.md` pass.
