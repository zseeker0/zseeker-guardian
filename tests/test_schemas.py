import pytest
from pydantic import ValidationError

from zguardian.schemas.findings import Confidence, Finding, Severity


def test_finding_keeps_severity_and_confidence_separate() -> None:
    finding = Finding(
        title="Review startup entry",
        description="A startup entry requires analyst review.",
        severity=Severity.MEDIUM,
        confidence=Confidence.LOW,
    )
    assert finding.severity is Severity.MEDIUM
    assert finding.confidence is Confidence.LOW
    assert finding.status == "needs_review"


def test_finding_rejects_unknown_fields() -> None:
    with pytest.raises(ValidationError):
        Finding(
            title="x",
            description="y",
            severity="low",
            confidence="low",
            verified_compromise=True,
        )
