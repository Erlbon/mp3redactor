# Developing the MP3 Redactor

This page is for people who work on the code. Users: read [README.md](../README.md) and [ABOUT.md](../ABOUT.md)
(the program shows ABOUT.md in Help > About).

The MP3 Redactor is a Python and PyQt6 program. It belongs to the Redactor family, and its first models were the EPUB
and Video Redactors and mp3tag. The code that the family shares lives in
[redactor_common](https://github.com/Erlbon/redactor_common), pinned by tag in `requirements.txt`. The full test
suite runs before every push.

## Run from source

```
python ../redactor-build-tools/devenv/venv_sync.py .
.venv\Scripts\python main.py
```

The first command makes this repository's own `.venv` at the redactor_common pin. Never run
`pip install -r requirements.txt` in the shared Python: one repository's pin then breaks the others.

## Tests

```
.venv\Scripts\python -m pytest
```

The core logic (parsing mp3val's output, the BPM fallback, finding files) has unit tests with mocked subprocess and aubio
calls. The ffmpeg, ffprobe and mp3_converter tests also run the real programs when `tools\` has them, and are skipped
otherwise (for example in a fresh clone). A real process tests the real arguments and output far better than a mock.
The window has tests too, which run without a screen (`QT_QPA_PLATFORM=offscreen`), but nothing tests how it looks.

## Where each part lives

| Feature | Code |
| --- | --- |
| Integrity check and fix | `core/mp3_validator.py` (port of mp3val, in-process), `core/mp3val_runner.py` (mp3val.exe fallback) |
| BPM | `core/bpm_detector.py` (aubio in-process, ffmpeg fallback) |
| Key | `core/key_detector.py` (Python/numpy port of libkeyfinder, in-process; aubio decodes, ffmpeg fallback), called through `core/keyfinder_runner.py`, which falls back to keyfinder-cli ([Erlbon/keyfinder-cli-windows](https://github.com/Erlbon/keyfinder-cli-windows)) only if the port fails. `tools/compare_keyfinder.py` compares the two on a folder of files. |
| Deep check, loudness, format details | `core/ffmpeg_probe.py` (ffmpeg / ffprobe) |
| Tags, covers, lyrics on disk | `core/tag_reader.py`, `core/tag_writer.py`, `core/cover_art.py` (mutagen) |
| Find Duplicates | `core/mp3_duplicates.py` on redactor_common's duplicates dialog |
| MusicBrainz / AcoustID | `core/musicbrainz_lookup.py`, `core/acoustid_lookup.py`, offline database `core/musicbrainz_local.py` + `core/musicbrainz_import.py` |
| Discogs | `core/discogs_lookup.py` (token in the secure credential store) |
| Lyrics | `core/lyrics_fetcher.py` (LRCLIB via `lyricy`) |
| Convert to MP3 | `core/mp3_converter.py` (ffmpeg libmp3lame) |
| M4B audiobooks | `core/m4b_builder.py`, lookup `core/audiobook_lookup.py` |
| Redact steps | `core/redact_steps.py` on redactor_common's pipeline |
| Command line | `mp3cli/` (the same exe, see ABOUT.md) |
| Slow work off the GUI thread | redactor_common's `run_work_with_progress` / `run_with_progress` / `run_busy` |
| Conversion policy (what happens to the originals) | `core/conversion_safety.py` on redactor_common's `core/conversion_policy.py`, page Preferences > Conversion |
| Create Notes | engine `core/notes_flow.py`, page `gui/notes_dialog.py`, its rules `core/notes_review.py` |
| Bitrate colours | `core/audio_quality.py`, `gui/convert_bitrate_dialog.py`, painted by redactor_common's `gui/quality_colour.py` |
| Change history | `core/history.py` on redactor_common's `core/journal.py` |

## The documents and their tests

- `ABOUT.md` is the user's page. It holds the menu table, the Redact steps and the command line.
- `tests/test_docs.py` checks the menu table in `ABOUT.md` against the real menus and shortcuts.
- `tests/test_cli.py` checks that `ABOUT.md` describes every command, option, field, Redact step and exit code.
- `README.md` is the short page for users on GitHub.

## Menus and shortcuts

- The menu bar is the family's standard skeleton (redactor_common's `gui/standard_menus.py`): File, Edit, View,
  Metadata, Analyze, Tools, Help.
- There are no Ctrl+Alt shortcuts, because AltGr types them on European keyboards.
- File > Include Subfolders and the checkbox on the toolbar share one saved setting.
- Number Tracks is a preset of Edit > Auto-Number (Track 1..N in table order, no padding).

## The Bitrate column's colours

- mutagen reads the bitrate on load. A variable file shows `VBR ~190 kbps`, and its average is judged.
- The bands come from redactor_common's shared profile (`core/quality_bands.classify_audio`).
  `gui/quality_colour.apply_band_colour` paints them, with the same solid tints as cbzredactor's Size column.
- Yellow is poor: below the poor limit (default 128 kbps), or a stereo file under 32 kHz. Such a file also turns its
  Sample Rate cell yellow. Green is fine, and no colour is unknown.
- The cell's tooltip gives the reason, and the header's tooltip is the legend.
- A failed file is never painted. The colour comes after the dirty-row tint.
- Preferences > Table colours sets the limits (32 to 320, poor below good). They apply at once, and they are part of
  Export Settings and Import Settings.
- Convert to MP3 names the band of the chosen bitrate under the choice.

## Filter List

- The filter hides each row whose Filename, Title, Artist, Album and Path all lack the text. Case does not count.
- A hidden row is never a target: the filter deselects it, and Select All reaches only the rows that show.
- The filter stays through edits, sorting and View > Refresh List. Clear List, or opening new files, clears it.

## Slow work and messages

Every action that can take more than a moment (opening a folder, loading, saving, the checks, conversion, lookups, M4B
builds) shows a progress dialog. Cancel works where the work can stop. Routine results go to the status bar. Message
boxes are for errors and questions.

## Redact

- Each file is worked on as a hidden copy, which then replaces the file. The original goes to the Recycle Bin.
- On a drive without a Recycle Bin (a network share, a removable drive) the original stays beside the file as
  `<name>.redact-orig.mp3`.
- Redact is not on the Undo stack, and it clears the stack.
- "Fix problems" of the integrity step is on by default. It was off from 2026-10-13#04 to #08, and a saved recipe with
  it off is switched on once.
- The Rename step starts on only when a rename pattern is saved, and the Discogs step only when a token is stored
  (`build_catalogue()` in `core/redact_steps.py`).
- Open Folder and Refresh List never list the leftover `.redact-orig.mp3` and `.bak` files, nor the temp and scratch
  files of the other Redactor apps (redactor_common's `core/temp_names`).

## History

- The entries follow a renamed or moved file: the app uses the RenameLog's `on_move` hook, and the command line's
  `rename`, `move` and `redact` do the same.
- Preferences > History > Delete History is a PrefAction that sends the file to the Recycle Bin.
- Export Settings and Import Settings carry `[history] enabled`.

## Design principles

- **Nothing is written that the user did not confirm.** Edits and lookup results stay in memory until a save. Redact
  applies only guesses at or above its confidence threshold, and it lists the rest for review.
- **Fail loud, not silent.** A file that cannot be read, saved or checked says so in its row and in the report. A
  missing tool shows TOOL MISSING, not a fake result.
- **Use the real tools.** Tags go through mutagen. The checks run ffmpeg/ffprobe and fpcalc as programs. The integrity
  check and fix are a faithful port of mp3val, and key detection is one of keyfinder-cli's libkeyfinder. Each port was
  checked against the real tool.

## Tooling decisions

- **mutagen only** for all tag reading and writing, and no eyeD3. This keeps a single tag-writing code path, like the
  single source of truth for metadata in the EPUB tool.
- **aubio's Python bindings**, not its command line. The app calls them in-process, because real bindings exist.
  - The package is `aubio-ledfx` from PyPI, not plain `aubio`. The original is source-only (no Windows wheels), so it
    needs MSVC Build Tools to build locally.
  - `aubio-ledfx` is a fork that ships prebuilt Windows wheels. The code still does `import aubio`, unchanged.
- **Key detection** runs in-process since 2026-11-26. `core/key_detector.py` is a numpy port of libkeyfinder 2.2.8. It
  gave the same key as keyfinder-cli 1.2.0 on every test file. keyfinder-cli is optional now: a fallback for files that
  the port cannot decode.
- **The integrity check and fix** run in-process since 2026-11-26#06. `core/mp3_validator.py` is a port of mp3val 0.1.8.
  - It printed the same findings and wrote byte-identical fixed files on 1,253 test files.
  - It opens any file name, which mp3val.exe cannot. mp3val.exe is optional now: a fallback if the port itself fails.
  - `tools/compare_mp3val.py <folder> --exe <mp3val.exe> [--fix]` repeats the comparison on any folder (the fix works
    on copies).
- **mp3val**, **keyfinder-cli** and **ffmpeg/ffprobe** run as separate programs.
  - mp3val and keyfinder-cli have no Python bindings.
  - ffmpeg and ffprobe are the real programs, not a Python wrapper package. keyfinder-cli's own dependencies need the
    same tool, so one copy does two jobs.
  - Put all four in `tools/` next to a frozen build, or on PATH for a run from source. See `core/tool_locator.py`.
- **Every `subprocess.run()` call against ffmpeg/ffprobe passes `stdin=subprocess.DEVNULL`** (`core/ffmpeg_probe.py`,
  `core/mp3_converter.py`).
  - Unlike mp3val and keyfinder-cli, ffmpeg can try to read stdin (interactive prompts, key presses).
  - It hangs forever if it inherits a stdin handle that is missing or that it cannot read. A `--windowed` frozen app has
    no console, so it can easily pass on such a handle.
  - A test run hit exactly this hang, so the rule is not a guess.

## Building the .exe (Windows only)

PyInstaller cannot make a Windows program on another system, so build it on Windows itself.

**Published releases deliberately do NOT bundle `tools\`.** An earlier release that did was about 226 MB, against about
50 MB without. That is too much for what most people need. Without the tools, Deep Check, Measure Loudness, Import and
Convert and the M4B builder report that ffmpeg is missing, until the user sets the path in Tools > External Tools. The
integrity check and key detection are built in and need no tool. This is a standing decision, not an oversight: do not
bundle the tools again in an official release.

To make a personal build with `tools\` in it:

1. Put `mp3val.exe`, `keyfinder-cli.exe` (with its 4 FFmpeg DLLs) and `ffmpeg.exe`/`ffprobe.exe` (with their own, larger
   set of DLLs) into `tools\`:
   - `mp3val.exe`: download the official Windows program and save it as `tools\mp3val.exe`.
   - `keyfinder-cli.exe`: **there is no prebuilt Windows program upstream.** It must be compiled, which needs vcpkg and an
     FFmpeg development package of about 120 MB. That build has its own repository:
     [Erlbon/keyfinder-cli-windows](https://github.com/Erlbon/keyfinder-cli-windows).
     1. Download the `keyfinder-cli-<version>-windows.zip` bundle from its
        [latest release](https://github.com/Erlbon/keyfinder-cli-windows/releases/latest). Do not download the files
        one by one: without its DLLs the program fails when it starts.
     2. Extract all 5 files into `tools\`.

     That repository also has the build script, for when `keyfinder-cli` or `libkeyfinder` needs a newer version.
   - `ffmpeg.exe`/`ffprobe.exe`: download gyan.dev's "full" shared build, `ffmpeg-release-full-shared.7z`, from
     [gyan.dev/ffmpeg/builds](https://www.gyan.dev/ffmpeg/builds/). From its `bin\` folder, copy these files into `tools\`:
     - `ffmpeg.exe` and `ffprobe.exe`;
     - **all 7** DLLs: `avcodec-*.dll`, `avdevice-*.dll`, `avfilter-*.dll`, `avformat-*.dll`, `avutil-*.dll`,
       `swresample-*.dll`, `swscale-*.dll`.

     This set is wider than the 4 DLLs of `keyfinder-cli.exe`. `ffmpeg.exe` links against the full filter and device
     stack, which the `loudnorm` filter of Measure Loudness needs. The download is unmodified, with no build step and no
     wrapper repository. It is still GPLv3: see the licensing note below.

   The build also works without a `tools\` folder. The functions that need a tool then report TOOL MISSING.
2. (Optional) Bump the version first:
   ```
   python bump_version.py
   ```
3. Run:
   ```
   build_exe.bat
   ```
   It does these things, and it stops with a clear message if a step fails:
   - It checks for Python 3.11 or later and for [Inno Setup 6](https://jrsoftware.org/isdl.php).
   - It makes or refreshes a clean build environment, `.venv-build`, at the redactor_common pin, with
     `..\redactor-build-tools\devenv\venv_sync.py`. So `redactor-build-tools` must sit next to this folder. Never run
     `pip install -r requirements.txt` in the shared Python.
   - It builds a windowed exe in one file, with `assets/icon.ico` as its icon, then the one-folder program and the
     installer.
   - It copies `tools\` into `dist\`, if you have it.

The results are `dist\mp3redactor.exe`, `dist\mp3redactor-setup.exe` and, with tools, `dist\tools\`. Copy the exe and
`tools\` to any folder and run the program. The PC does not need Python.

`mp3val.exe`, `keyfinder-cli.exe`, `ffmpeg.exe` and `ffprobe.exe` are separate programs, not data inside the exe. They sit
next to the built exe, where `core/tool_locator.py` looks for them. If one is not on PATH or in `tools\`, set its path in
Tools > External Tools.

### Licensing note on the bundled tools

`keyfinder-cli.exe`, `ffmpeg.exe`, `ffprobe.exe` and every DLL in `tools\` are GPLv3. `keyfinder-cli`, `libkeyfinder` and
this FFmpeg build are each GPLv3; `tools\NOTICE.txt` lists each program.

mp3redactor runs each of them as a separate process (command-line arguments and stdout/stderr) and never links them into
`mp3redactor.exe`. So this does not affect mp3redactor's own licence. But if you distribute a build that bundles these
programs (for example a zip beside `dist\mp3redactor.exe`), GPLv3 requires that the licence text and the source pointers
go with them. Two files do that, so keep them in `tools\`, and never distribute the programs alone:

- `tools\LICENSE.txt`: the GPLv3 text from the keyfinder-cli-windows release bundle. The same licence covers the
  ffmpeg/ffprobe programs, which come directly from gyan.dev and not through that repository.
- `tools\NOTICE.txt`: the licence of each program, with its source.

`build_exe.bat` copies the whole folder, the text files too, into `dist\tools\`.

### The program's own licence

The GUI uses PyQt6, and BPM detection uses `aubio` in-process. Both are GPL v3: PyQt6 has a paid commercial alternative
from Riverbank, and aubio is GPL only. So this project has GPL-compatible terms.
