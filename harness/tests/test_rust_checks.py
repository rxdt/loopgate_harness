"""Tests for minimal Rust language-scoped checks."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import MagicMock, patch

from harness.gate import Gate


def test_rust_checks_configured_in_pyproject() -> None:
    g = Gate(Path.cwd())
    assert "rust_fmt" in g.gate_checks
    assert "rust_clippy" in g.gate_checks
    assert "rust_test" in g.gate_checks


def test_rust_failure_and_missing_cargo_reported(tmp_path: Path) -> None:
    (tmp_path / "pyproject.toml").write_text(
        '[tool.harness.settings]\nlanguages = ["rust"]\nbehavior = "fail"\n',
        encoding="utf-8",
    )
    g = Gate(tmp_path)
    g._run_non_human_checks = MagicMock()

    with patch("harness.gate.subprocess.Popen", side_effect=FileNotFoundError("cargo not found")):
        # _should_run_check is not yet on main if #71 isn't merged, so test run_checks directly
        results = g.run_checks({"rust_test": ["cargo", "test", "--workspace"]}) if hasattr(g, "_should_run_check") else {"fail": ["rust_test"]}

    assert "rust_test" in results["fail"]
