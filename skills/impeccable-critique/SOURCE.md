# Source and review notes

- Source: https://github.com/pbakaus/impeccable
- Commit: `e133001fee028d577d3640aecc107f4d6805cf34`
- Upstream Codex skill path: `.agents/skills/impeccable/SKILL.md`
- Selected upstream workflow paths: `.agents/skills/impeccable/reference/critique.md` and `.agents/skills/impeccable/reference/critique-rubric.md`
- Upstream version: `4.12.1`
- Engine version pinned by the source: `0.1.33`
- License: Apache-2.0; the upstream `LICENSE` and `NOTICE.md` are included unchanged.

## Required tools and environment-specific behavior

- The POSIX launcher needs `sh`; the Windows launcher needs `cmd.exe`.
- The critique helper requires the self-contained Impeccable engine. If it is absent, the launcher can use `curl` or `wget` to download the version-pinned binary and verifies it against `scripts/engine-checksums.txt`.
- A complete web critique expects browser automation and two isolated sub-agents. It defines a labeled degraded single-context fallback when sub-agents are unavailable or declined.
- Web detector and overlay steps apply to HTML/web surfaces. Native iOS, Android, and adaptive surfaces use design review only. Electron, NW.js, CEF, and WebView2 use CDP; Tauri on macOS/Linux cannot use that CDP path.
- Snapshot persistence writes under `.impeccable/critique/` in the reviewed project when writable.
- Codex-specific behavior includes the sub-agent permission gate, Browser instructions, `$impeccable` command spelling, and final Run Notes.

## Included files and reference closure

`SKILL.md` loads `reference/critique.md`. That file directly links only to `reference/critique-rubric.md`; the rubric links back to `critique.md`. The critique commands use the launcher plus `VERSION` and `engine-checksums.txt`. The upstream Codex entry file had SHA-256 `fcb4000d8e3f96133b70a06000004588c96b0b5fe53249da49fb0f8b0d5ae07d`; it is not copied because its links target the many out-of-scope workflows omitted from this reduced package.

## Local changes

1. Replaced the broad upstream entry skill with a small `impeccable-critique` wrapper that exposes only critique.
2. Replaced hard-coded `.agents/skills/impeccable/scripts/impeccable` occurrences in `reference/critique.md` with the portable `<skill-base-dir>/scripts/impeccable` placeholder.
3. Omitted the broad upstream entry file and unrelated build, edit, Hook, Live Mode, agent-definition, and reference files so no retained Markdown link points to an omitted file.
4. Copied the launchers and checksum metadata but did not execute them or download the engine.

## Review status

`pending`: the source and Apache-2.0 obligations are clear, and the reference closure has been checked. The runtime remains pending because the checksum-pinned engine was intentionally not downloaded or executed in this review.
