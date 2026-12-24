# mp3redactor

PyQt6 Windows desktop tool for bulk-checking and bulk-editing MP3 metadata, mp3tag-style. Part of the Redactor family; shared code lives in [redactor_common](https://github.com/Erlbon/redactor_common), pinned by tag in `requirements.txt`.

## Commands
- Set up: `python ../redactor-build-tools/devenv/venv_sync.py .` makes this repo's own `.venv` at the redactor_common pin (never `pip install -r requirements.txt` into the shared Python: one repo's pin then breaks the others, 2026-11-04). Run: `.venv/Scripts/python main.py`
- Test: `.venv/Scripts/python -m pytest`, as the pre-push hook does (tests in `tests/`)
- Build: `build_exe.bat` (`mp3redactor.spec`, `installer/mp3redactor.iss`; needs Inno Setup 6) builds `dist/mp3redactor.exe` (channel windows-exe) and `dist/mp3redactor-setup.exe`. Releases deliberately do not bundle the external tools.
- Release: `.venv/Scripts/python -m redactor_common.release publish` (config in `pyproject.toml`; redactor_common `docs/update-framework.md`). It needs `docs/releases/v<build>.md` first (`python -m redactor_common.core.release_notes <tag> <published tags file> <out>` drafts it). `.github/workflows/release.yml` only adds the Linux tarball once the release is published.
- Bump version: `.venv/Scripts/python bump_version.py`

## Layout
`core/` (`tag_writer.py`, `ffmpeg_probe.py`, `mp3_converter.py`, `keyfinder_runner.py`), `gui/` (`tag_panel.py`), `mp3cli/` (the command line), `tools/`, `main.py`, `CHANGELOG.md`. `ABOUT.md` is the user-facing page (Help > About) and documents every command-line option (tests/test_cli.py checks it); it also holds the menu/shortcut table (tests/test_docs.py checks it against the real menus). `README.md` is a short page for users; `docs/DEVELOPING.md` is the developer's page.

## Domain notes
- Integrity check and fix: `core/mp3_validator.py`, an in-process port of mp3val 0.1.8 (quirks kept: it must print the same lines and write byte-identical fixed files; check with `tools/compare_mp3val.py`); mp3val.exe only as a fallback. Deep check and loudness: ffmpeg/ffprobe. Key detection: `keyfinder-cli` (no upstream Windows binary; see [keyfinder-cli-windows](https://github.com/Erlbon/keyfinder-cli-windows)). BPM: `aubio` bindings in-process (the `aubio-ledfx` fork; building locally needs MSVC Build Tools). Tags: `mutagen` in-process.
- Every `subprocess.run()` against ffmpeg/ffprobe must pass `stdin=subprocess.DEVNULL`, or ffmpeg can hang waiting on stdin.
- Table sorting is numeric for Track, Disc, Year, BPM, Loudness, Sample Rate, Channels (`redactor_common.gui.sortable_table`).
- Cover art (roadmap item 8) shipped 2026-09-23: `core/cover_art.py`. Covers are never kept in memory for every file -- `has_cover` is read on load and the image is read from disk on demand, off the GUI thread (lazy table thumbnails, async panel preview); only a pending change lives in `MP3File` until Save. Lyrics fetch shipped as roadmap item 7.
## Family conventions (apply to every Redactor repo)
1. **Sync first.** Other Claude sessions, sometimes on other machines, edit these repos concurrently. Before editing, and again right before every `git push`: `git fetch origin -q; git status --porcelain -b`. Confirm you match origin and the tree is clean. Fast-forward if behind; resolve if diverged.
2. **Version bump at check-in.** Any commit that changes real code must, in the same check-in, run `.venv/Scripts/python bump_version.py` and add a matching `CHANGELOG.md` entry, before pushing, without being asked. This was missed twice on epubredactor (2026-09-14, 2026-09-17). `release.ps1` does not bump versions for you.
3. **Progress feedback for every slow operation.** Every slow operation (folder scan, load, probe, conversion, network call, reload) shows a progress dialog: `redactor_common.gui.progress.run_with_progress()` for loops, `run_busy()` for a single long call (and `redactor_common.gui.work_progress.run_work_with_progress()` for a core function that reports its own progress and must stay off the GUI thread), with a working Cancel where the work can be stopped. The only exception is a live-typing preview (search/replace, rename pattern) whose per-item work is confirmed cheap.
4. **Promote to redactor_common first.** A fix or feature useful to more than one app is built and verified in `redactor_common`, version-bumped, tagged, and pushed. Then each app bumps its `requirements.txt` pin plus its own `APP_VERSION` and `CHANGELOG.md`. Flag a stale pin rather than ignoring it. The family keeps one pin (decided 2026-11-04): when redactor_common gets a new tag, every app moves to it in its next check-in, and a release built on an older pin is flagged first.
5. **Landing page honesty.** erlbon.github.io's Formats table must match the app's real menu actions and file-picker filters, not what the underlying library could theoretically do.
6. **Cross-platform goal.** A Linux/Mac port is planned. Avoid new unguarded Windows-only code (registry, hardcoded `C:\` paths, Windows APIs without a `sys.platform` guard). Follow the existing patterns: PATH-based tool lookup (`redactor_common/core/tool_locator.py`), `QSettings` with `IniFormat` and an explicit path, `sys.platform == "win32"` guards.
7. **PowerShell 5.1 pitfall in release scripts.** Under `$ErrorActionPreference = "Stop"`, a native command's stderr becomes a terminating error. Redirect only stdout (`cmd | Out-Null`), never `2>&1`, and reset `$LASTEXITCODE` after reading it. Also, the release script tags and pushes before `gh release create`, so "tag exists, release doesn't" is a resumable state; check with `gh release view <tag>`.

8. **Merge straight to main.** One developer, no reviewer (Erlend, 2026-09-28). Finished work that passes its tests is merged into `main` and pushed, not left waiting on a branch or in a PR. If a PR was opened, merge it once CI is green and delete the branch.

Full text of these rules: `.claude/skills/redactor-conventions/SKILL.md` in redactor_common.

## Machine-local, not in git
The old release scripts (`release.ps1`, `release-<project>.ps1`, `release-all.ps1`) and a hand-placed `upx.exe` lived in a machine-local `_shared-tools` folder that is deliberately not in git. Since 2026-11-26 releases go through redactor_common's release tool instead (above); do not use `release-mp3redactor.ps1`, which uploads no manifest.

