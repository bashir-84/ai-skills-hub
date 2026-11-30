---
name: impeccable-critique
description: Use for a structured critique of an existing web or native interface, including heuristic scoring, persona checks, deterministic web evidence when available, and a prioritized report. This package is limited to the Impeccable critique workflow.
metadata:
  upstream-version: 4.12.1
  upstream-commit: e133001fee028d577d3640aecc107f4d6805cf34
  review-status: approved
---

# Impeccable Critique

Use this package only to critique an existing interface. This approved test edition is read-only and static: do not route to Impeccable build, edit, Hook, installer, Live Mode, engine, detector, overlay, or download workflows.

## Workflow

1. Read [`reference/critique-static.md`](reference/critique-static.md) and follow its read-only critique workflow.
2. Read [`reference/critique-rubric.md`](reference/critique-rubric.md) only when detailed scoring or persona selection is needed.
3. Inspect the target source and, when an already-available browser or screenshot tool can open it without installation or injection, inspect the rendered interface.
4. Produce the report in chat. Do not edit the reviewed interface unless the user separately asks for fixes.

The upstream path, commit, file hashes, environment assumptions, and local changes are recorded in [`SOURCE.md`](SOURCE.md).
