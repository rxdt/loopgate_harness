"""Tests for the timing helper."""

from unittest.mock import patch

import pytest

from src.timing import timed


def test_timed_prints_elapsed_time() -> None:
    """Report the label and elapsed time after normal completion."""
    with (
        patch("src.timing.perf_counter", side_effect=(10.0, 11.23456)),
        patch("src.timing.rprint") as print_message,
        timed("load fixtures"),
    ):
        pass

    print_message.assert_called_once_with("[dim]load fixtures 1.235s[/dim]")


def test_timed_prints_when_block_raises() -> None:
    """Report elapsed time without swallowing an exception."""
    error_message = "failed"
    with (
        patch("src.timing.perf_counter", side_effect=(4.0, 4.25)),
        patch("src.timing.rprint") as print_message,
        pytest.raises(RuntimeError, match=error_message),
        timed("failing task"),
    ):
        raise RuntimeError(error_message)

    print_message.assert_called_once_with("[dim]failing task 0.250s[/dim]")
