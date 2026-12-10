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

## WSL2 smoke check

- Environment: Ubuntu 26.04.1 LTS in WSL2, Linux kernel `6.18.58.1-microsoft-standard-WSL2`, Python 3.14.4, standard WSL user (not root).
- Commands were run from the Windows-mounted repository checkout on 2026-12-10. Raw process and network records were captured only in memory and were not retained.
- No host state was changed.

| Command | Exit | Redacted result |
| --- | ---: | --- |
| `python3 -m zguardian.cli version` | 0 | Version `0.1.0` |
| `python3 -m zguardian.cli system info` | 0 | Linux, AMD64, Python 3.14.4 |
| `python3 -m zguardian.cli health` | 0 | Overall status `ok` |
| `python3 -m zguardian.cli scan processes` | 0 | 34 records; no collection warnings |
| `python3 -m zguardian.cli scan network` | 0 | 8 records; no collection warnings |

This confirms Linux behavior in WSL2, not on a separate Linux host. M1 remains in progress until the required Linux host check is recorded.

## Windows recheck

- Environment: Windows, Python 3.12.10, standard user (not elevated), using the repository virtual environment on 2026-12-10.
- No host state was changed. Raw process and network records were captured only in memory and were not retained.

| Check | Exit | Redacted result |
| --- | ---: | --- |
| `python -m ruff check --no-cache .` | 0 | Passed |
| `python -m ruff format --check --no-cache .` | 0 | 32 files already formatted |
| `python -m pytest -p no:cacheprovider` | 0 | 14 tests passed |
| `python -m zguardian.cli version` | 0 | Version `0.1.0` |
| `python -m zguardian.cli system info` | 0 | Windows, AMD64, Python 3.12.10 |
| `python -m zguardian.cli health` | 0 | Overall status `ok` |
| `python -m zguardian.cli scan processes` | 0 | 7 records; no collection warnings |
| `python -m zguardian.cli scan network` | 0 | 0 records; one collection warning |

The network result is incomplete and is not evidence that no connections exist.

## Windows network error isolation

- On 2026-12-10, as a standard user and without elevation, direct `psutil.net_connections(kind=...)` calls for `tcp4`, `tcp6`, `udp4`, and `udp6` each raised `RuntimeError` with a Windows `GetExtended*Table` API marker.
- No connection records or endpoint data were retained. The failure occurs across all four socket families on this host, so querying each family separately would not recover data here.
- This does not establish whether the cause is host-specific, Windows-specific, or psutil-specific. Compare on another Windows environment before changing collection behavior or classifying the API as unsupported.

- After adding a bounded diagnostic detail for the two known Windows API messages, the CLI reports `RuntimeError: GetExtendedTcpTable failed` on this host. Unrecognized exception messages remain redacted.
- After the diagnostic change, Windows Ruff lint passed, format check passed (32 files), and pytest passed (16 tests).
- A direct, redacted call to the native TCP/UDP table APIs returned Win32 status `5` (`ERROR_ACCESS_DENIED`) during the IPv4 and IPv6 size probes. No table contents were read or printed. This confirms denial to this process; it does not distinguish a Windows host policy from the execution sandbox.

## Elevated Windows diagnostic

- On 2026-12-10, after confirming an administrator token, one read-only `python -m zguardian.cli scan network` run exited 0 with 133 records and no collection warnings.
- Raw connection records were captured only in memory and were not retained; no host state was changed.
- Compared with the standard-user result (Win32 `ERROR_ACCESS_DENIED`), administrator access resolves the network-table denial on this machine. The application still runs unprivileged by default and reports the limitation.

## Windows network elevation gate

- The CLI now checks for an administrator token before calling the Windows network collector. A standard-user `python -m zguardian.cli scan network` exits 1 with instructions to open an Administrator terminal; it does not attempt collection. `scan processes` remains available as a standard user.
- After the gate change, one UAC-elevated scan verified the administrator path: exit 0, 135 records, no collection warnings.
- Windows Ruff lint and format checks passed; pytest passed (19 tests). The CLI test covers denial without elevation, successful elevated flow, and no elevation check on non-Windows platforms.
- Raw records were captured only in memory and not retained. No host state was changed.
