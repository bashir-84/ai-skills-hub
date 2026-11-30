# Source and review notes

- Source: https://github.com/pbakaus/impeccable
- Commit: `e133001fee028d577d3640aecc107f4d6805cf34`
- Upstream Codex skill path: `.agents/skills/impeccable/SKILL.md`
- Selected upstream workflow paths: `.agents/skills/impeccable/reference/critique.md` and `.agents/skills/impeccable/reference/critique-rubric.md`
- Upstream version: `4.12.1`
- Engine version pinned by the source: `0.1.33` (not included in this static edition)
- License: Apache-2.0; the upstream `LICENSE` and `NOTICE.md` are included unchanged.

## Upstream environment-specific behavior

- The full upstream critique helper requires the self-contained Impeccable engine. Its launcher can download a version-pinned binary.
- A complete web critique expects browser automation and two isolated sub-agents. It defines a labeled degraded single-context fallback when sub-agents are unavailable or declined.
- Web detector and overlay steps apply to HTML/web surfaces. Native iOS, Android, and adaptive surfaces use design review only. Electron, NW.js, CEF, and WebView2 use CDP; Tauri on macOS/Linux cannot use that CDP path.
- Snapshot persistence writes under `.impeccable/critique/` in the reviewed project when writable.
- Codex-specific behavior includes the sub-agent permission gate, Browser instructions, `$impeccable` command spelling, and final Run Notes.

## Included files and reference closure

`SKILL.md` loads the local `reference/critique-static.md`; that guide loads `reference/critique-rubric.md` only when detailed scoring is needed. The upstream Codex entry file had SHA-256 `fcb4000d8e3f96133b70a06000004588c96b0b5fe53249da49fb0f8b0d5ae07d`; it is not copied because its links target many omitted workflows.

## Local changes

1. Replaced the broad upstream entry skill with a small `impeccable-critique` wrapper that exposes only critique.
2. Replaced the engine-backed `critique.md` with `critique-static.md`, a read-only assessment workflow derived from its Assessment A and reporting sections.
3. Omitted the broad upstream entry file, engine launcher, detector, persistence helper, Hook, Live Mode, downloads, agent definitions, and unrelated references.
4. Retained the upstream critique rubric, changing only its backlink from `critique.md` to `critique-static.md` so the reduced package has no broken reference.

## Review status

`approved`: the static edition has no executable or downloaded dependency, its Apache-2.0 attribution is included, and all retained references resolve locally. It does not claim parity with the full engine-backed critique.
