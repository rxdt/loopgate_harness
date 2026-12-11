"""Tests for optional independent correctness review."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import MagicMock, patch

from harness.review import parse_review_decision, run_independent_review


def test_parse_review_decision_json_approve() -> None:
    verdict = parse_review_decision('{"decision": "approve", "findings": []}')
    assert verdict.approved is True
    assert verdict.decision == "approve"


def test_parse_review_decision_invalid_or_rejected() -> None:
    assert parse_review_decision("").approved is False
    assert parse_review_decision('{"decision": "maybe"}').approved is False
    rejected = parse_review_decision('{"decision": "request-changes", "findings": ["Missing test"]}')
    assert rejected.approved is False
    assert rejected.findings == ["Missing test"]


def test_reviewer_cannot_override_failed_gate(tmp_path: Path) -> None:
    verdict = run_independent_review(["echo", "approve"], tmp_path, gate_passed=False)
    assert verdict.approved is False
    assert verdict.decision == "blocked"


def test_reviewer_invocation_failure_is_not_approval(tmp_path: Path) -> None:
    proc = MagicMock(returncode=1, stdout="", stderr="timeout")
    with patch("harness.review.subprocess.run", return_value=proc):
        verdict = run_independent_review(["reviewer"], tmp_path, gate_passed=True)
    assert verdict.approved is False
    assert verdict.decision == "error"
