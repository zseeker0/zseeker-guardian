from zguardian.core.health import build_health_report


def test_health_report_is_non_empty() -> None:
    report = build_health_report()
    assert report.status in {"ok", "warning"}
    assert len(report.checks) == 3
