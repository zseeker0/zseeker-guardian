# Security Model

- **Default posture:** read-only.
- **No remediation:** no process termination, deletion, account modification, firewall changes, or configuration writes.
- **No arbitrary command execution:** especially from AI or remote inputs.
- **Data minimization:** never collect credentials, tokens, private keys, or secret contents.
- **Evidence-first:** findings must reference evidence; collection failures remain visible.
- **Calibrated claims:** suspicion is not proof; severity and confidence are independent.
- **AI isolation:** optional AI may summarize sanitized evidence but cannot control the trusted detection core or perform host actions.

M0 does not claim to detect malware or prove a host is clean.
