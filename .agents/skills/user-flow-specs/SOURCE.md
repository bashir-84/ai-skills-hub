# Source and review notes

- Source: https://github.com/rae-pendergrass/user-flow-specs
- Commit: `6efa6f0a40362cc2a3882efd2208bdcb4c50856c`
- Upstream skill path: `SKILL.md` at the repository root
- License: MIT; `LICENSE` is included unchanged.

## Required tools and environment-specific behavior

- The writing method itself needs only a Markdown-capable agent and write access to the target project.
- `validate-flow-specs.js` is expected by the upstream workflow. It requires Node.js and uses only the built-in `fs` and `path` modules, but it is archived and not active in this repository test edition.
- The upstream text is written for Claude Code, uses `${CLAUDE_SKILL_DIR}`, describes `/user-flow-specs`, and pairs later phases with a separate `figma-prototype` skill. Those assumptions are not required by the reduced Codex wrapper.
- Stakeholder approval gates are part of the method and cannot be automated safely.

## Included files and reference closure

The active writing workflow references `SPEC-TEMPLATE.md`, `REQUIREMENTS-TEMPLATE.md`, `terminology.md`, and `SOURCE.md`; all are included. The original upstream `SKILL.md` and validator remain archived in the central package for provenance but are not required by the repository-local test installation.

## Local changes

1. Added a Codex-neutral `SKILL.md` wrapper limited to requirements, flow selection/order, drafting, and human review.
2. Preserved the complete upstream skill as `reference/upstream-SKILL.md`.
3. Omitted the upstream README because it is installation documentation rather than a runtime dependency.
4. Kept both templates, terminology, validator, and license byte-for-byte unchanged.
5. Disabled validator execution in the test wrapper and did not execute it or any installation command.

## Review status

`approved`: the MIT license is explicit, all active references are present, and the test workflow has no executable dependency.
