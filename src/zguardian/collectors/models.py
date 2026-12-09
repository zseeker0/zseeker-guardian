"""Minimal, non-secret records returned by endpoint inventory collectors."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ProcessRecord:
    pid: int
    name: str | None
    parent_pid: int | None
    status: str | None
    started_at: float | None


@dataclass(frozen=True, slots=True)
class NetworkConnectionRecord:
    pid: int | None
    family: str
    socket_type: str
    local_address: str | None
    remote_address: str | None
    status: str
