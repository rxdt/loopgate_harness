"""Regression tests for agent containment on partial commits (-m, -a -m, <path> -m)."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from harness.gate import run_git


@pytest.mark.parametrize(
    "index_file",
    [
        ".git/index",
        ".git/index.lock",
        ".git/next-index-12345.lock",
    ],
)
def test_run_git_preserves_git_index_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, index_file: str) -> None:
    """run_git must preserve GIT_INDEX_FILE so hooks inspect the index being committed."""
    monkeypatch.setenv("GIT_INDEX_FILE", index_file)
    monkeypatch.setenv("GIT_DIR", ".git")
    proc = MagicMock(stdout="harness/cli.py\n")

    with patch("harness.gate.subprocess.run", return_value=proc) as mock_run:
        out = run_git(["diff", "--cached", "--name-only"], repo=tmp_path)

    assert out == "harness/cli.py\n"
    env_passed = mock_run.call_args.kwargs["env"]
    assert env_passed["GIT_INDEX_FILE"] == index_file
    assert "GIT_DIR" not in env_passed
