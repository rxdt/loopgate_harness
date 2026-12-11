"""Small timing utilities for local debugging."""

from collections.abc import Generator
from contextlib import contextmanager
from time import perf_counter

from rich import print as rprint


@contextmanager
def timed(label: str) -> Generator[None, None, None]:
    """Print how long the managed block took."""
    start = perf_counter()
    try:
        yield
    finally:
        rprint(f"[dim]{label} {perf_counter() - start:.3f}s[/dim]")
