# Timed Helper

> **PRIORITY 1.** Add a lightweight way to report elapsed time while debugging local work.

## Scope

- Provide `src.timing.timed(label)` as a context manager.
- Print the label and elapsed seconds to three decimal places with Rich's dim style.
- Report timing after both normal and exceptional exits without swallowing exceptions.

## Definition of Done

- The helper uses `perf_counter` and existing dependencies.
- Tests cover successful and exceptional blocks.
- Existing code remains unwrapped by default.
- `harness gate` passes.

## Out of Scope

- Environment-variable gating.
- Instrumenting existing application code.
- Supporting decorator use.

## Changelog

- Codex: added the opt-in helper and deterministic behavioral tests for issue #5.
