---
name: user-flow-specs
description: Use to select, order, draft, and review prose User Flow Specs before prototyping. Each step records what the user wants, sees, does, and what happens.
metadata:
  upstream-commit: 6efa6f0a40362cc2a3882efd2208bdcb4c50856c
  review-status: approved
---

# User Flow Specs — Writing Workflow

Use this package for requirements, flow selection and ordering, drafting, and the human review loop. Prototype generation and post-prototype audit are outside this reduced package's active scope.

## Rules

- One user goal per spec.
- Every flow step uses exactly these labels in this order: `**What they want:**`, `**What they see:**`, `**What they do:**`, `**What happens:**`.
- Specs own behavior, sequence, structure, content intent, and tone. Keep visual design decisions for the prototype phase. Mark literal proposed strings as `(draft copy)`.
- Write self-contained, affirmative, scannable documents with one fact per bullet.

## Workflow

1. Copy [`REQUIREMENTS-TEMPLATE.md`](REQUIREMENTS-TEMPLATE.md) to the project root as `REQUIREMENTS.md`, complete it, and obtain stakeholder review.
2. Derive candidate flows from numbered requirements. Order the core red route first, onboarding after the core loop, shared mechanisms before consumers, shared-screen flows together, and create before edit before delete. Present the proposed order and rationale before drafting.
3. For each approved flow, copy [`SPEC-TEMPLATE.md`](SPEC-TEMPLATE.md) to `flow-specs/NN-kebab-title.md`. Trace it to requirements with `**Covers:** R#` and update `flow-specs/SCREENS.md` in the same pass.
4. Consider ideal, empty, loading, partial, and error states for each key screen. Put applicable non-ideal states in the Edge Cases table.
5. Review one spec at a time with the stakeholder. Record unresolved choices explicitly and reconcile conflicts with previously reviewed specs before continuing.
6. If Node.js is available, run `node <skill-base-dir>/validate-flow-specs.js <path-to-flow-specs-dir>` after a draft and after each review edit session. The linter is advisory; fix structural issues and judge warnings in context.

Read [`terminology.md`](terminology.md) when definitions, red routes, UI Stack guidance, or methodology grounding are needed. The complete upstream instructions are retained at [`reference/upstream-SKILL.md`](reference/upstream-SKILL.md) for provenance and for lifecycle details outside this reduced workflow.
