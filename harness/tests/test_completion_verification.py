"""Tests for final completion verification."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import MagicMock, patch

from harness.gate import Gate


def _make_gate(tmp_path: Path) -> Gate:
    (tmp_path / "pyproject.toml").write_text("[tool.harness.settings]\nlanguages = ['py']\n", encoding="utf-8")
    g = Gate(tmp_path)
    g.run_gate = MagicMock(return_value={"pass": ["lint"], "fail": [], "warn": []})
    return g


def test_verify_completion_passes_when_clean_and_gate_passes(tmp_path: Path) -> None:
    g = _make_gate(tmp_path)
    with patch("harness.gate.run_git", return_value=""):
        ok, reasons = g.verify_completion()
    assert ok is True
    assert reasons == []


def test_verify_completion_fails_on_dirty_tree_and_failed_gate(tmp_path: Path) -> None:
    g = _make_gate(tmp_path)
    g.run_gate = MagicMock(return_value={"pass": [], "fail": ["pytest"], "warn": []})
    with patch("harness.gate.run_git", return_value=" M src/app.py\n?? temp.txt\n"):
        ok, reasons = g.verify_completion(unchecked_criteria=["Add docs"])
    assert ok is False
    assert len(reasons) == 3
    assert "pytest" in reasons[0]
    assert "src/app.py" in reasons[1]
    assert "Add docs" in reasons[2]
