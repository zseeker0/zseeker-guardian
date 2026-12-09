# Testing, Validation, and Release Gates

## 1. Local developer checks

Install the project and development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Run:

```bash
ruff check .
ruff format --check .
pytest
```

Do not suppress failures or weaken CI rules merely to get a green build. Format code with Ruff and inspect the diff.

## 2. CI matrix

Required matrix:
- Ubuntu latest + Python 3.12.
- Ubuntu latest + Python 3.13.
- Windows latest + Python 3.12.
- Windows latest + Python 3.13.

Each job must complete:
1. Dependency installation.
2. Ruff lint.
3. Ruff format check.
4. pytest.

All four jobs must pass before a milestone is marked CI-verified.

## 3. Real-host testing

GitHub-hosted runners are useful but do not replace tests on owner-controlled devices.

For every OS-dependent collector, record:
- OS edition/distribution and version.
- Python version.
- Whether process was run as standard user or elevated.
- Exact command and exit code.
- Number of records returned.
- Any collection warnings or access-denied errors.
- Expected platform limitations.
- Confirmation that no host state changed.

Do not publish raw process lists, IP addresses, hostnames, usernames, or other private telemetry. Use synthetic/redacted summaries.

## 4. Test design

Cover:
- Normal records.
- Empty inventories.
- Partial inventories.
- Access denied.
- Unsupported APIs/platforms.
- Transient OS/library errors.
- Malformed or missing fields.
- Large inventories and bounded resource use.
- Output redaction and privacy exclusions.
- CLI exit codes and warnings.

Mock OS/library calls in unit tests. Use real hosts for integration smoke tests.

## 5. Release gates

A milestone can be marked **Verified** only after:
- All acceptance criteria are met.
- Ruff lint and format pass.
- pytest passes.
- All CI matrix jobs pass.
- Required real-host checks are documented.
- Security and privacy review is complete.
- Documentation and plan status are updated.

A public release additionally requires:
- Explicit license decision by the repository owner.
- Supported platform/version policy.
- Dependency and supply-chain review.
- Installation, upgrade, rollback, and uninstall documentation.
- Changelog and known limitations.
- No unresolved critical security findings.
