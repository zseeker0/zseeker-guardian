# Instructions for coding agents

## Non-negotiable safety
- Default to read-only behavior. Never implement automatic remediation.
- Do not kill processes, delete files, change firewall/system settings, or modify accounts.
- Never collect or print passwords, tokens, private keys, or secret file contents.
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
