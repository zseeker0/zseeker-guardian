"""Read-only TCP/UDP socket inventory using psutil."""

from __future__ import annotations

import psutil

from zguardian.collectors.base import CollectionResult, Collector
from zguardian.collectors.models import NetworkConnectionRecord

_SAFE_NATIVE_API_ERRORS = frozenset({"GetExtendedTcpTable failed", "GetExtendedUdpTable failed"})


def _format_address(address: object) -> str | None:
    if not address:
        return None
    if hasattr(address, "ip") and hasattr(address, "port"):
        return f"{address.ip}:{address.port}"
    if isinstance(address, tuple) and len(address) >= 2:
        return f"{address[0]}:{address[1]}"
    return str(address)


class NetworkCollector(Collector[NetworkConnectionRecord]):
    """Collect internet socket metadata; access may be limited by OS permissions."""

    name = "network"

    def collect(self) -> CollectionResult[NetworkConnectionRecord]:
        records: list[NetworkConnectionRecord] = []
        errors: list[str] = []

        try:
            connections = psutil.net_connections(kind="inet")
            for connection in connections:
                records.append(
                    NetworkConnectionRecord(
                        pid=connection.pid,
                        family=getattr(connection.family, "name", str(connection.family)),
                        socket_type=getattr(connection.type, "name", str(connection.type)),
                        local_address=_format_address(connection.laddr),
                        remote_address=_format_address(connection.raddr),
                        status=connection.status,
                    )
                )
        except (psutil.Error, OSError, RuntimeError) as exc:
            error_name = type(exc).__name__
            if isinstance(exc, RuntimeError) and str(exc) in _SAFE_NATIVE_API_ERRORS:
                error_name = f"{error_name}: {exc}"
            errors.append(f"network enumeration: {error_name}")

        return CollectionResult(items=tuple(records), errors=tuple(errors))
