# Project Status

> Current truth of the repo. Keep it short and current < 100 lines. Human-agent interface document.

## Current Focus

- Active spec: `docs/specs/timed-helper.md`

## Current State

- `src.timing.timed` reports labeled elapsed time after a managed block exits.
- Tests cover normal completion and exception propagation.

## Checks

- Focused tests: 2 passed
- Ruff lint and format: passed
- `harness preflight`: passed
- `harness gate`: blocked by six existing dependency advisories and missing local Vale
- Full Windows suite: 258 passed, 19 environment-specific failures

## Next

1. Open a draft pull request for issue #5.
2. Confirm the focused change on Linux CI.

## Changelog

- Added the opt-in timing helper and deterministic behavioral tests.

## Blockers

- The current dependency resolution fails `pip-audit` before this change.
- Vale is not installed in the local Windows environment.
