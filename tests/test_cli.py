from types import SimpleNamespace

from typer.testing import CliRunner

import zguardian.cli as cli


def test_windows_network_scan_requires_admin(monkeypatch) -> None:
    monkeypatch.setattr(cli.sys, "platform", "win32")
    monkeypatch.setattr(cli, "_is_windows_admin", lambda: False)

    def unexpected_collector():
        raise AssertionError("collector must not run without elevation")

    monkeypatch.setattr(cli, "NetworkCollector", unexpected_collector)

    result = CliRunner().invoke(cli.app, ["scan", "network"])

    assert result.exit_code == 1
    assert "require an administrator terminal" in result.output
    assert "zguardian scan network" in result.output


def test_elevated_windows_network_scan_runs_collector(monkeypatch) -> None:
    monkeypatch.setattr(cli.sys, "platform", "win32")
    monkeypatch.setattr(cli, "_is_windows_admin", lambda: True)
    monkeypatch.setattr(
        cli,
        "NetworkCollector",
        lambda: SimpleNamespace(collect=lambda: SimpleNamespace(items=(), errors=())),
    )

    result = CliRunner().invoke(cli.app, ["scan", "network"])

    assert result.exit_code == 0
    assert result.stdout.strip() == "Network connections collected: 0"


def test_non_windows_network_scan_does_not_check_admin(monkeypatch) -> None:
    monkeypatch.setattr(cli.sys, "platform", "linux")
    monkeypatch.setattr(cli, "_is_windows_admin", lambda: (_ for _ in ()).throw(AssertionError()))
    monkeypatch.setattr(
        cli,
        "NetworkCollector",
        lambda: SimpleNamespace(collect=lambda: SimpleNamespace(items=(), errors=())),
    )

    result = CliRunner().invoke(cli.app, ["scan", "network"])

    assert result.exit_code == 0
