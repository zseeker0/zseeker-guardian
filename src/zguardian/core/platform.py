"""Safe operating-system identification."""

from __future__ import annotations

import platform
from dataclasses import asdict, dataclass


@dataclass(frozen=True, slots=True)
class PlatformInfo:
    system: str
    release: str
    machine: str
    python_version: str
    supported: bool


def get_platform_info() -> PlatformInfo:
    """Return basic platform metadata; does not inspect sensitive host data."""
    system = platform.system()
    return PlatformInfo(
        system=system,
        release=platform.release(),
        machine=platform.machine(),
        python_version=platform.python_version(),
        supported=system in {"Windows", "Linux"},
    )


def platform_info_dict() -> dict[str, object]:
    """Return platform information as a plain dictionary."""
    return asdict(get_platform_info())
