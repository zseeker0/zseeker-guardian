# M1 Validation Record

## Windows smoke check

- Environment: Windows 11 AMD64, Python 3.12.10, standard user (not elevated).
- Commands were run locally from the repository virtual environment on 2026-12-09.
- No host state was changed. Process and network record contents were not retained.

| Command | Exit | Redacted result |
| --- | ---: | --- |
| `python -m zguardian.cli version` | 0 | Version `0.1.0` |
| `python -m zguardian.cli system info` | 0 | Windows 11, AMD64, Python 3.12.10 |
| `python -m zguardian.cli health` | 0 | Overall status `ok`; all three checks `ok` |
| `python -m zguardian.cli scan processes` | 0 | 5 records; no collection warning |
| `python -m zguardian.cli scan network` | 0 | 0 records; warning `network enumeration: RuntimeError` |

The network call raised `RuntimeError: GetExtendedTcpTable failed` on this host. The collector now preserves this as a warning instead of allowing the CLI to crash or treating it as a successful empty result. A regression test covers this failure. The zero-record network result is incomplete and is not evidence that no connections exist.

## Automated checks

On Windows 11 AMD64 with Python 3.12.10:

- `ruff check --no-cache .` — passed.
- `ruff format --check --no-cache .` — passed (32 files).
- `python -m pytest` — passed (14 tests).

## Remaining M1 evidence

- GitHub Actions run #40 for `77ce70c` passed all four Windows/Linux × Python 3.12/3.13 jobs.
- The owner deferred the real Linux-host smoke check. Process and network commands must still be exercised on a real Linux host before M1 is marked verified.
- The Windows network API warning should be compared with another Windows host or environment to distinguish a host-specific limitation from a broader psutil/Windows issue.
