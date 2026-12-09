"""Non-invasive application health checks."""

from __future__ import annotations

import sys
from dataclasses import dataclass

from zguardian.core.platform import get_platform_info


@dataclass(frozen=True, slots=True)
class HealthCheck:
    name: str
    status: str
    detail: str


@dataclass(frozen=True, slots=True)
class HealthReport:
    status: str
    checks: tuple[HealthCheck, ...]


def build_health_report() -> HealthReport:
    info = get_platform_info()
    checks = (
        HealthCheck(
            name="platform",
            status="ok" if info.supported else "warning",
            detail=f"{info.system} {info.release} ({info.machine})",
        ),
        HealthCheck(
            name="python",
            status="ok" if sys.version_info >= (3, 12) else "warning",
            detail=f"{info.python_version}; Python 3.12+ is required",
        ),
        HealthCheck(
            name="execution-mode",
            status="ok",
            detail="M0 performs no privileged or destructive operations",
        ),
    )
    overall = "ok" if all(item.status == "ok" for item in checks) else "warning"
    return HealthReport(status=overall, checks=checks)
