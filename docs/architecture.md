# Architecture (M0)

## Intended shape
1. Native endpoint agent on each Windows/Linux host.
2. Shared Python core for normalized events, findings, and detection logic.
3. Standalone local operation first; central controller/API later.
4. Optional dashboard and AI integrations in later milestones.

## Trust boundaries
Collectors are untrusted inputs to the shared core. They return typed evidence and explicit collection errors. Detection rules must explain what evidence supports a finding. Severity describes potential impact; confidence describes certainty in the evidence.

## M0 implementation
M0 includes platform identification, health checks, Pydantic event/finding models, a read-only collector interface, CLI, logging, tests, and CI. No endpoint collection or detection rules are active yet.
