# ZSEEKER GUARDIAN — Project Plan

This folder is the canonical implementation plan for Codex and human contributors.

## Read in this order

1. [Master plan](MASTER_PLAN.md) — product goals, scope, architecture, and end state.
2. [Codex handoff](CODEX_HANDOFF.md) — exact instructions for starting work in a cloned repository.
3. [Milestones](MILESTONES.md) — staged roadmap, deliverables, and acceptance criteria.
4. [Security requirements](SECURITY_REQUIREMENTS.md) — mandatory safety and privacy rules.
5. [Testing and release](TESTING_AND_RELEASE.md) — local validation, CI, platform testing, and release gates.

## Current repository snapshot

- Repository: https://github.com/zseeker0/zseeker-guardian
- Default branch: `main`
- Package: `zseeker-guardian`
- CLI: `zguardian`
- Supported targets: Windows and Linux
- Minimum Python: 3.12
- Current milestone: M1 — read-only process and network inventory
- M0 foundation: implemented; CI passed on Windows/Linux with Python 3.12/3.13.
- M1: initial collectors, CLI commands, and unit tests have been committed. Do not call M1 complete until CI and real-host checks pass.

The latest audited CI run at the time this plan was written failed only at Ruff format check because `src/zguardian/collectors/processes.py` needs formatting. Lint passed; tests were skipped after the format step failed. Fix this first, rerun CI, and then continue M1 validation. See the GitHub Actions page for live status.

## Change control

This plan is intended to evolve with the project. When Codex changes scope, architecture, security posture, dependencies, or milestone status, it must update the relevant plan document and explain why in its final report. Do not mark a task complete merely because code was written; require tests and evidence.
