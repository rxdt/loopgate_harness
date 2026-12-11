# Resuming Timed-Out Agent Sessions (Design Note)

This document captures the design and recovery contract for resuming agent sessions that time out with unfinished work (see issue #66).

## Problem

When an agent reaches the loop time limit, it may leave behind staged, unstaged, or untracked files, and the spec may be out of date.

## Proposed Flow

1. **Session Tracking**: The Python launcher records the exact agent session ID before starting the run.
2. **Timeout Detection**: If the agent exits due to timeout with unfinished changes (`git status --porcelain`), the launcher invokes a bounded resume pass using the recorded session ID (rather than "most recent").
3. **Bounded Recovery**: The resumed session is given a limited time allowance to:
   - Run local checks (`harness preflight` / `harness gate`)
   - Update the spec/status if needed
   - Commit its own work
4. **Failure Handling**: An unknown or expired session ID fails clearly without starting a fresh conversation.
