# Codex Handoff — Start Here

This file is the operational handoff for Codex after cloning the repository.

## 1. First actions

1. Read the root `AGENTS.md`.
2. Read all files under `docs/plan/`, especially the master plan, security requirements, and current status.
3. Inspect the complete repository and current Git state. Do not assume this document is newer than the code.
4. Inspect the latest GitHub Actions run and identify the current failing or pending checks.
5. Read relevant implementation and tests before editing.
6. Report a short audit: current branch/commit, dirty files, milestone, CI state, issues, and proposed next small change.

Do not immediately rewrite the project or create a new scaffold.

## 2. Current checkout and next tasks

The M1 formatting fix and Windows network error-handling correction are on `main` through commit `77ce70c`. GitHub Actions run #40 passed all four Windows/Linux × Python 3.12/3.13 jobs. On Windows 11 AMD64 with Python 3.12.10, local Ruff lint, Ruff format, pytest, and CLI smoke checks pass. The network inventory reports a warning when this host's `GetExtendedTcpTable` call fails; see [M1 validation](M1_VALIDATION.md).

The owner deferred the real Linux-host smoke check. M1 remains in progress and M2 must not start until all M1 exit criteria are met and the owner approves milestone progression. Next:
- Keep M1 tests covering empty inventories, access denied, and partial/error results.
- When the owner is ready, run `zguardian scan processes` and `zguardian scan network` on a real Linux host.
- Record only redacted counts, warnings, and limitations in [M1 validation](M1_VALIDATION.md). Do not upload private process/network data to GitHub.

## 3. M1 completion requirements

M1 is complete only when:
- Process inventory is read-only and minimizes collected fields.
- Network inventory is read-only and reports permission/unsupported errors.
- Both commands work on Windows and Linux.
- Unit tests cover successful records, empty results, access denied, and partial/error conditions.
- CI passes all matrix jobs.
- Real Windows and Linux smoke tests are recorded.
- CLI clearly reports collection warnings and never calls incomplete data "clean".
- Documentation lists fields collected and fields deliberately excluded.

Do not start M2 until M1 exit criteria are satisfied and the owner approves milestone progression.

## 4. Workflow rules

- One milestone and one small reviewable task at a time.
- Audit before edits.
- Do not reset, force-push, rewrite history, or discard user changes.
- Do not modify unrelated repositories.
- Never commit secrets, local data, machine identifiers, or raw security telemetry.
- Prefer pull requests for substantial work; explain any direct-to-main change.
- Do not claim commands or tests ran unless they actually ran.
- Update plan/status docs when project status changes.
- Ask before adding a new dependency, changing license, adding telemetry upload, enabling privileged collection, or changing the threat model.

## 5. Safe local setup

Use a virtual environment. Do not run the application as Administrator/root for ordinary M1 inventory. If the OS restricts visibility, show the limitation; do not silently request elevation.

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
zguardian version
zguardian system info
zguardian health
zguardian scan processes
# On Windows, run the network scan from Administrator PowerShell.
zguardian scan network
```

Ubuntu/Linux:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
zguardian version
zguardian system info
zguardian health
zguardian scan processes
zguardian scan network
```

Run validation:

```bash
ruff check .
ruff format --check .
pytest
```

## 6. Required Codex final report

At the end of each task, report:
- What was inspected.
- Files changed and why.
- Security/privacy impact.
- Exact commands executed and outcomes.
- CI run URL and per-job status, if available.
- Platform tests actually performed.
- Known limitations and next smallest task.
- Whether plan/status documents were updated.

Do not say "all done" if a CI job or required platform test is still pending.
