---
name: impeccable-critique
description: Use for a structured critique of an existing web or native interface, including heuristic scoring, persona checks, deterministic web evidence when available, and a prioritized report. This package is limited to the Impeccable critique workflow.
metadata:
  upstream-version: 4.12.1
  upstream-commit: e133001fee028d577d3640aecc107f4d6805cf34
  review-status: pending
---

# Impeccable Critique

Use this package only to critique an existing interface. Do not route to Impeccable build, edit, Hook, installer, or Live Mode workflows.

## Workflow

1. Treat the directory containing this file as `<skill-base-dir>`.
2. Read [`reference/critique.md`](reference/critique.md) and follow its critique workflow.
3. Read [`reference/critique-rubric.md`](reference/critique-rubric.md) when Assessment A runs in the current context, or give its path to the isolated Assessment A agent as directed by the critique workflow.
4. Use `<skill-base-dir>/scripts/impeccable` only for the critique commands named by that workflow. The launcher can download the checksum-pinned engine when no suitable engine is installed; obtain the user's authorization before allowing that network/write side effect.
5. Report any unavailable engine, browser automation, sub-agent support, or writable project storage exactly as the critique workflow requires. Do not silently omit an assessment.

The exact upstream path, commit, file hashes, environment assumptions, and local changes are recorded in [`SOURCE.md`](SOURCE.md).
