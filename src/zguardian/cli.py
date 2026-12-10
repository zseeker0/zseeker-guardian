"""Command-line interface for ZSEEKER GUARDIAN."""

from __future__ import annotations

import ctypes
import sys

import typer

from zguardian import __version__
from zguardian.collectors.network import NetworkCollector
from zguardian.collectors.processes import ProcessCollector
from zguardian.core.health import build_health_report
from zguardian.core.platform import get_platform_info

app = typer.Typer(
    name="zguardian",
    help="ZSEEKER GUARDIAN — cross-platform endpoint security foundation.",
    no_args_is_help=True,
)
system_app = typer.Typer(help="System information and diagnostics.")
scan_app = typer.Typer(help="Read-only endpoint inventory.")
app.add_typer(system_app, name="system")
app.add_typer(scan_app, name="scan")


def _is_windows_admin() -> bool:
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except (AttributeError, OSError):
        return False


def _require_windows_admin_for_network_scan() -> None:
    if sys.platform == "win32" and not _is_windows_admin():
        typer.echo(
            "On Windows, network scans require an administrator terminal. "
            "Reopen PowerShell as Administrator and run `zguardian scan network`.",
            err=True,
        )
        raise typer.Exit(code=1)


@app.command()
def version() -> None:
    """Show the installed version."""
    typer.echo(f"ZSEEKER GUARDIAN {__version__}")


@system_app.command("info")
def system_info() -> None:
    """Show basic host platform information."""
    info = get_platform_info()
    typer.echo(f"OS: {info.system}")
    typer.echo(f"Release: {info.release}")
    typer.echo(f"Architecture: {info.machine}")
    typer.echo(f"Python: {info.python_version}")


@app.command()
def health() -> None:
    """Run non-invasive local health checks."""
    report = build_health_report()
    typer.echo(f"Status: {report.status}")
    for check in report.checks:
        typer.echo(f"- {check.name}: {check.status} — {check.detail}")


@scan_app.command("processes")
def scan_processes() -> None:
    """List basic process metadata without command lines or user details."""
    result = ProcessCollector().collect()
    typer.echo(f"Processes collected: {len(result.items)}")
    for process in result.items:
        typer.echo(
            f"PID={process.pid} PPID={process.parent_pid} "
            f"NAME={process.name or 'unknown'} STATUS={process.status or 'unknown'}"
        )
    for error in result.errors:
        typer.echo(f"Collection warning: {error}", err=True)


@scan_app.command("network")
def scan_network() -> None:
    """List internet socket metadata; on Windows, run from an Administrator terminal."""
    _require_windows_admin_for_network_scan()
    result = NetworkCollector().collect()
    typer.echo(f"Network connections collected: {len(result.items)}")
    for connection in result.items:
        typer.echo(
            f"PID={connection.pid if connection.pid is not None else 'unknown'} "
            f"{connection.local_address or '*'} -> "
            f"{connection.remote_address or '*'} "
            f"STATUS={connection.status}"
        )
    for error in result.errors:
        typer.echo(f"Collection warning: {error}", err=True)


if __name__ == "__main__":
    app()
