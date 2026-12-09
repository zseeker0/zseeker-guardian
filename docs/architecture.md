# Architecture

## Intended shape
1. Native endpoint agent on each Windows/Linux host.
2. Shared Python core for normalized events, findings, and detection logic.
3. Standalone local operation first; central controller/API later.
4. Optional dashboard and AI integrations in later milestones.

## Trust boundaries
Collectors are untrusted inputs to the shared core. They return typed evidence and explicit collection errors. Detection rules must explain what evidence supports a finding. Severity describes potential impact; confidence describes certainty in the evidence.

## M0 implementation
M0 includes platform identification, health checks, Pydantic event/finding models, a read-only collector interface, CLI, logging, tests, and CI.

## M1 implementation
M1 adds read-only process and internet-socket inventory through psutil. Process records intentionally omit command-line arguments, usernames, and environment variables. Network visibility may be restricted by operating-system permissions. Collectors return partial results and explicit error summaries; they do not elevate privileges or change host state.

No malware detection rules are active in M1.
