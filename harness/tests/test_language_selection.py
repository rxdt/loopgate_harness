"""Tests for language-scoped check selection by check-name prefix."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from harness.gate import Gate


@pytest.fixture
def gate(tmp_path: Path) -> Gate:
    (tmp_path / "pyproject.toml").write_text("[tool.harness.settings]\nlanguages = ['py']\n", encoding="utf-8")
    g = Gate(tmp_path)
    g._run_non_human_checks = MagicMock()
    return g


@pytest.mark.parametrize(
    ("languages", "expected"),
    [
        (["py"], ["py_lint", "harness_diff"]),
        (["rust"], ["rust_fmt", "rust_test", "harness_diff"]),
        (["py", "rust"], ["py_lint", "rust_fmt", "rust_test", "harness_diff"]),
    ],
)
def test_language_prefix_selection(gate: Gate, languages: list[str], expected: list[str]) -> None:
    gate.settings["languages"] = languages
    checks = {
        "py_lint": ["ruff", "check"],
        "rust_fmt": ["cargo", "fmt", "--check"],
        "rust_test": ["cargo", "test"],
        "harness_diff": ["git", "diff", "--stat"],
    }
    proc = MagicMock()
    proc.__enter__.return_value = proc
    proc.wait.return_value = 0

    with (
        patch("harness.gate.subprocess.Popen", return_value=proc),
        patch("harness.gate.analyze_mutmut_report_passed", return_value=100),
    ):
        results = gate.run_checks(checks)

    for name in expected:
        assert name in results["pass"]
    if "py" not in languages:
        assert "mutmut" not in results["pass"]
        assert "py_lint" not in results["pass"]
    if "rust" not in languages:
        assert "rust_fmt" not in results["pass"]
        assert "rust_test" not in results["pass"]
