"""Command-line interface for ZSEEKER GUARDIAN."""

from __future__ import annotations

import typer

from zguardian import __version__
from zguardian.core.health import build_health_report
from zguardian.core.platform import get_platform_info

app = typer.Typer(
    name="zguardian",
    help="ZSEEKER GUARDIAN — cross-platform endpoint security foundation.",
    no_args_is_help=True,
)
system_app = typer.Typer(help="System information and diagnostics.")
app.add_typer(system_app, name="system")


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


if __name__ == "__main__":
    app()
