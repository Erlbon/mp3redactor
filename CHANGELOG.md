# Changelog

## 2027-01-02#01 -- Detect BPM is right for tracks that fade out

- **Detect BPM measures the whole track.** Before, it used the tempo at the very end. That tempo was wrong for some tracks with
  a quiet end: one track of 107 BPM got 160. Now it uses the typical time between the beats of the whole track.
- **Files you already tagged keep their old BPM.** To correct one, run Detect BPM on it again and save.

## 2026-12-27#01 -- the Recycle Bin never takes the wrong file

- **Folders with a name that ends in a dot or a space, such as `R.E.M.`:** Windows drops the dot. Thus the Recycle Bin found
  no file, or it took the file with the same name from a folder `R.E.M` beside it. Now the program does not send such a file
  to the Recycle Bin. It keeps the file and tells you. If you chose a fallback folder, the file goes there.
- **Some shared messages are clearer:** in the duplicates, overwrite and list windows, and when a path is too long.
- The shared library is now redactor_common 2026-12-26-02.

## 2026-12-24#01 -- Help and messages in plain English

- **Help > About is rewritten.** The sentences are short, and a warning comes before each step that changes or deletes files.
  It now also has the table of all menus and shortcuts.
- **Clearer questions before files change.** Redact, Fix Integrity Issues, the replace question for audiobooks and the
  question about unsaved changes now say what happens to your files, and if you can go back.
- **The .bak setting is clear.** Tools > Preferences > Fixing now says that the automatic delete is permanent.
- **Command line help.** `set`, `rename`, `move` and `analyze --save` now say that they have no undo or keep no copy.
- **Correct menu names.** The Redact recipe named two menu items by their old names.
- README.md is now a short page for users. The text for developers is in docs/DEVELOPING.md.
- **Tempo and key detection:** the program stays on the version of the aubio library that works. The newest version (1.0)
  cannot read files in the way that this program needs.
- **Rename / Export / Move never replaces a file.** Before, an export could replace a file that appeared in the folder after
  the preview. On Linux, a rename could do the same. Now the program leaves that file alone and tells you.

## 2026-12-11#01 -- the erlbon logo in the About box

- **The About box has a bottom row**: "made by erlbon" on the left and the erlbon logo in the right corner. Both open
  https://erlbon.github.io. The logo is the new one, black on a light theme and white on a dark one.
- The family's shared library moves to redactor_common 2026-12-11-01, which brings it.

## 2026-11-28#01 -- redactor_common 2026-11-28-01

- The family's shared library moves to 2026-11-28-01 (one pin across the family). It brings the fixes from its
  code review: a lookup that fails on one song shows the error on that row instead of losing the whole batch, and
  the overwrite review reads enum fields by their value.

## 2026-11-27#06 -- Checks that turned out real (code review batch 4)

- **Redact no longer replaces a song that another program saved while Redact was running.** It compares the file's
  size and time with the moment the working copy was made, and leaves the file alone (reported as not saved) if it
  changed.
- **Redact's Discogs lookup keeps the whole folder in view after the Move step** has carried the first files off, so
  the later files are no longer searched with fewer tracks and sent to Needs review.
- **Key detection through ffmpeg stops ffmpeg when the analysis fails** (for example a very low sample rate) and gives
  up on a decode that hangs for half an hour.
- **Look Up Audiobook: Search and the result list are switched off while a search runs**, so a second search cannot
  end with the first one's results.
- **Create Notes: "Write all remaining" and "Write ticked" show a progress dialog** with Cancel between two notes.
- **Create Notes: one odd answer from a service fails that folder only** (listed with its problem), not the run.
- **Create M4B keeps a hidden `.replaced.m4b` left by a killed build** under a visible name and tells you, instead of
  overwriting your older audiobook.
- **The mouse wheel over a field in the side panel changes its value only after you click into the field.**

## 2026-11-27#05 -- Cancel and slow work off the GUI thread; safer Import Settings (code review batch 3)

- **Cancel stops the AcoustID fingerprint pass**, in Redact and in Look Up via MusicBrainz, at the next file. A second
  Search no longer runs beside the first. After the first AcoustID timeout the rest of the folder is not asked.
- **Create Notes for a selection** decides once per album and artist folder, from a sample of the tags, and shows a
  progress dialog instead of freezing the window.
- **Create Notes: Cancel also ends a wait for a busy MusicBrainz** within a fraction of a second.
- **Saving one or two files shows the progress dialog** too, not only three or more.
- **Redact's start-up cleanup** (looking for leftover scratch files) runs under a progress dialog instead of freezing
  the window on a big or slow folder.
- **Import Settings takes a tool path only if the file is on this computer and is named like the tool** (ffmpeg,
  ffprobe, mp3val, keyfinder-cli, fpcalc, with or without .exe). The import preview already lists the paths.

## 2026-11-27#04 -- Crashes and wrong results (code review batch 2)

- **Key detection works in the released exe again.** The build no longer leaves out `numpy.fft`, which the built-in
  key detector needs. A test now fails if the build list excludes something `core/` uses.
- **Delete Files accepts files that were only checked.** A completed integrity or deep check no longer counts as
  "unsaved changes", in Delete Files and in Find Duplicates.
- **Auto-Number numbers in table order**, not in the order you clicked the rows, and leaves out files that could
  not be read (and says so).
- **A settings file saved as ANSI no longer stops the app from starting**, and one saved with a byte-order mark keeps
  its settings. An unreadable file is kept as `.bad` before the next save replaces it.
- **Local MusicBrainz search copes with names made only of symbols** ("+", "!!!"): no more "Database query failed",
  and an exact release id found earlier is kept. An album such as "1980 - 1990" is no longer taken for a barcode only.
- **AcoustID answers that are cut off or of the wrong shape** become a normal "(error)" instead of an exception.
- **Create Notes:** a busy MusicBrainz no longer makes every other album of that artist come out as not found; a bad
  Wikidata value in a pasted link gives a message instead of crashing.
- **A BPM tag of "nan" or "inf"** is ignored, so the file can be saved again.
- **BPM and key detection use the ffmpeg path set in External Tools** (Detect BPM, Detect Key, Redact, `analyze`).
- **Preferences:** zero-pad widths are limited to 0-10, and the Rename dialog offers the saved width.
- **Redact, Tidy Whitespace and Create M4B with nothing selected and a filter on** take only the files shown, and
  Redact says how many of how many.
- **Redact's integrity messages name the song**, not the hidden scratch file.
- **Lyrics** now match an artist or title made only of symbols ("!!!").
- **Look Up (MusicBrainz):** a failed AcoustID pass is shown on the row and is not kept until the dialog closes.
- **Create Notes, Local files tab:** a read error is not remembered for the whole session.
- **Audiobook cover URLs:** only http and https are followed, a malformed URL no longer stops `m4b --lookup`, and an
  answer is cut off at 8 MB.

## 2026-11-27#03 -- Safer saves, fixes and undo (code review batch 1) -- redactor_common 2026-11-27-06

- **redactor_common 2026-11-27-06** (was 2026-11-27-05): safe Windows device names in file names, and a folder
  image like `albumartsmall.jpg` no longer counts as a cover.
- **Fix Integrity Issues never leaves an empty song.** A rebuild that is empty or holds no audio is refused and the
  file is left alone. If the fixed file does not read back, the original is put back. When the rebuild is identical
  to the file, nothing is touched. An existing `.bak` is no longer replaced: the new backup is numbered
  (`song.mp3.bak.1`).
- **Comment and Lyrics only touch the plain frame.** Frames with a description (iTunes' iTunNORM and iTunSMPB
  gapless data, other taggers' notes) are no longer shown, tidied, edited or deleted.
- **A Year that is not a date is refused** (use YYYY, YYYY-MM or YYYY-MM-DD) instead of deleting the old year and
  saying "saved".
- **Tidy Whitespace leaves a tag with several values alone** (Artist or Genre written by Picard, for example)
  instead of cutting it to the first one.
- **Saving no longer rewrites BPM, Key and ReplayGain** that the file already holds ("127.6" stayed "128" before).
  They are written only when a detection in this session produced a new value.
- **Redact's Loudness step leaves a file alone when it already holds that gain**, so a second run no longer
  rewrites every song and fills the Recycle Bin.
- **Redact sends a folder image over 8 MB to Needs review** instead of embedding it in every track.
- **Look Up (MusicBrainz) embeds the 500 px cover**, not the 250 px preview.
- **Undo** puts back the edited text and a pending cover only. BPM, key, loudness and integrity results survive
  it, and a cover that is already saved is not shown as missing.
- **Create Notes:** with "Only uncertain or not found" on, a pick now moves the dialog's current row with the
  panel, so Skip, Build as level and the next pick apply to the row you see.
- **Convert to MP3 on the command line (`--trash-original`)** checks the new MP3 (opens, length) before the
  original is trashed, as the app does.
- **A conversion's undo log is written before an original is moved**; if it cannot be written the original stays.
- **The "unsaved changes" question defaults to No**, so Enter keeps your edits.
- **Rename by Pattern logs its renames even after an error or Cancel**, and a rename log that cannot be written is
  reported.
- **Save keeps the file's creation date and read-only flag**, and a failed or killed save no longer leaves a hidden
  `.mp3redactor-*.tmp` copy (a Redact run also sweeps old ones).
- Linux CI fix for the tool-locator tests (they now give the fake tool an executable bit).

## 2026-11-27#02 -- redactor_common 2026-11-27-05, paced lyrics fetch

- **redactor_common 2026-11-27-05** (was 2026-11-26-02). It brings this morning's library review fixes: among them a
  checked cross-volume move before an original is trashed, Cancel during Redact that waits for the file being
  written, the creation date and read-only flag kept on Redact's saves, and a guard against broken MusicBrainz
  answers.
- **pywin32 is listed for Windows.** The library now refuses the Recycle Bin when send2trash's modern Windows
  back-end cannot load, because the old one deletes a file too big for the bin outright. The build names its
  modules too.
- **The Play window lets go of a file before it is saved, renamed or moved.** An open player held the file, and
  Windows refused the rename or the save. The window stays open.
- **Fetch Lyrics is paced.** At most two lookups run at once, and they start at least half a second apart (it ran
  one per processor core). LRCLIB is a free service. lyricy already gives every request a 10-15 s timeout (checked in its
  source).
- **A history that cannot be written is still reported.** The library's journal no longer raises when a line
  cannot be written; mp3redactor now notices and shows "The change history could not be written" once, as before.

## 2026-11-27#01 -- Auto-Number opens on Track

- **Edit > Auto-Number...** now opens with **Track** chosen as the field, instead of Title. The other fields are still in the list.

## 2026-11-26#09 -- Redact fixes integrity problems again by default -- redactor_common 2026-11-26-02

- **Redact repairs what the integrity check finds.** The Integrity step's "Fix problems" option is on by default
  again: fixable problems are repaired on Redact's working copy, the file is checked again and that result is
  stamped. It had been off by default since 2026-10-13#04 (review point A14), so Redact only reported warnings and a
  separate Fix Integrity Issues pass was needed afterwards.
- **Saved recipes are switched on once.** A recipe saved while the option was off by default has it stored as off.
  The first time the settings are loaded after this update it is turned on, once; if you turn it off again in Edit >
  Edit Redact Recipe, that stays. A recipe file given with `--recipe` on the command line is used as it is.

## 2026-11-26#08 -- Check Integrity checks four files at once -- redactor_common 2026-11-26-02

- **Check Integrity is faster on a network share.** It now checks four files at once, as Detect BPM and Detect Key
  already do. Measured on a 130 MB album on the home server: 17.2 s down to 12.6 s when the files were not cached,
  5.0 s down to 2.9 s when they were. On a local disk it makes no difference (the check is quick Python work that
  runs one file at a time either way). Cancel stops files that have not started; the ones running finish.
- Fix Integrity Issues still fixes one file at a time, on purpose: it rewrites files and keeps backups.

## 2026-11-26#07 -- Fix Integrity Issues stamps what the file is after the fix -- redactor_common 2026-11-26-02

- **A fixed file is no longer stamped with the problems it had before the fix.** mp3val -f, and the built-in port of
  it, report what they found before rebuilding the file. Fix Integrity Issues stamped that, so a repaired file still
  showed WARNING (for example "MPEG stream error") until it was checked again. It now checks each fixed file once more
  and stamps that result: OK when everything was repaired, or what is left that a fix cannot change (too few MPEG
  frames, no tags, ...). If that second check fails, the file shows TOOL ERROR and is not stamped. The Redact step
  already checked again after a fix and is unchanged.

## 2026-11-26#06 -- The integrity check and fix are built in: mp3val.exe is no longer needed -- redactor_common 2026-11-26-02

- **Check Integrity and Fix Integrity Issues work without mp3val.exe.** They now run in-process in
  `core/mp3_validator.py`, a Python port of mp3val 0.1.8 that follows its C++ function by function, quirks included.
- **Same results as before.** On 1,253 test files (real encodes at MPEG 1, 2 and 2.5, Layer II, VBR with and
  without a Xing header, synthetic streams with CRCs, VBRI headers, APEv2 tags and RIFF wrappers, files damaged on
  purpose, and 1,000 randomly mutated files) the port printed the same WARNING/ERROR/INFO lines as mp3val.exe for
  every file, and the fix wrote byte-identical files and the same .bak backups, with and without "delete .bak".
  About ten times faster. `tools/compare_mp3val.py <folder> --exe <mp3val.exe> --fix` repeats the comparison on any
  music folder (the fix only ever works on copies) and writes a report.
- **Files with any letters in their path are checked.** mp3val.exe could not open a path with letters outside the
  Windows code page (Polish, Czech, Cyrillic, Greek, Japanese, ...): since 2026-11-26#05 those were TOOL ERROR, now
  they are checked and fixed like any other file.
- A file mp3val.exe would hang or crash on (for example a tag whose size field points backwards) is TOOL ERROR with a
  message saying why, at once instead of after the 30-second timeout.
- mp3val.exe stays as a fallback only if the port itself fails on a file, if it is installed; it is optional now.
- Not changed: as with mp3val -f, the result of a fix lists the problems found before the rebuild, not what remains.

## 2026-11-26#05 -- mp3val no longer passes files it could not open as clean -- redactor_common 2026-11-26-02

- **Integrity check: a file mp3val cannot open is no longer reported as clean.** mp3val 0.1.8 cannot open a path with
  letters outside the Windows code page (Polish, Czech, Cyrillic, Greek, Japanese, ...; Norwegian letters and ü are
  fine). It then prints "Cannot open input file" on stderr and exits 0 with no WARNING/ERROR line, so the file was
  stamped OK without being read. It is now TOOL ERROR (never stamped), and the message says to rename the file or
  folder. The same goes for Fix, which never touched such files.
- fpcalc 1.6.2 (Look Up by sound) was tested the same way and opens every name.

## 2026-11-26#04 -- Key detection is built in: keyfinder-cli is no longer needed -- redactor_common 2026-11-26-02

- **Detect Key works without keyfinder-cli.exe and its four FFmpeg DLLs.** The key is now found in-process by
  `core/key_detector.py`, a Python/NumPy port of libkeyfinder 2.2.8 (the engine inside keyfinder-cli), with its
  constants and steps copied from the C++. aubio decodes the audio (as for BPM); ffmpeg decodes when aubio cannot.
- **Same keys as before.** On 40 test files (real tracks and synthetic tracks in all 24 keys, MP3 and WAV, 44.1 and
  48 kHz) the port gave the same key as keyfinder-cli 1.2.0 on every one, with both decoders, at about 0.3 s per file
  against 0.8 s. `tools/compare_keyfinder.py <folder>` repeats the comparison on any music folder and writes a report.
- **Files with non-English letters in their path now get a key.** The Windows build of keyfinder-cli could not open
  any file whose path held a letter outside plain ASCII (å, ø, æ, ü, Polish, Japanese, ...): Detect Key failed on them
  with "Unable to open audio file". The built-in detector reads them (tested in tests/test_key_detector.py).
- keyfinder-cli stays as a fallback for a file the port cannot decode, if it is installed; it is optional now.
- numpy is listed in requirements.txt (it was only there through aubio before).

## 2026-11-26#03 -- Delete Files (Recycle Bin), and the Delete key asks what you mean -- redactor_common 2026-11-26-02

- **File > Delete Files (Recycle Bin)… (Shift+Delete)** sends the selected files to the Recycle Bin, after a Yes/No
  question that lists them. The files leave the list and the status bar says how many went. A file with unsaved
  changes is refused and stays (the warning names it), because trashing it would throw the edits away. If the Play
  window has the file open, it is closed first. It is also in the table's right-click menu.
- **The Delete key now asks.** Before, it only took the files off the list and left them on disk, which is not what
  most people expect from Delete. It now asks Remove from List (the default button, files stay on disk), Delete Files
  (Recycle Bin) or Cancel. Choosing Delete Files does not ask a second time. With nothing selected the status bar
  says to select tracks first. File > Remove from List has no shortcut any more; the two File menu items act at once.
- redactor_common stays on 2026-11-26-02 (the pin moved from 2026-11-26-01 in the update-framework entry below; its Delete-key question is used here for the first time).

## 2026-11-26#02 -- Check for Updates installs the new version itself; a Windows installer -- redactor_common 2026-11-26-02

- **Help > Check for Updates installs the update** instead of only opening the download page. The app is on the
  Redactor family's update framework (redactor_common docs/update-framework.md): every release carries an
  `update-manifest.json` naming each download with its size and checksum, and every copy says how it was put on the
  PC. The portable `mp3redactor.exe` replaces itself (the old one is kept as `mp3redactor.exe.old` until the next
  start) and starts again; an installed copy runs the new installer silently and starts again. When it cannot update,
  it says why, with a Copy details button, and still offers the download page.
- **A Windows installer**, `mp3redactor-setup.exe`: per user, no administrator rights, into
  `%LOCALAPPDATA%\Programs\The MP3 Redactor`, with a Start menu entry. The one-file `mp3redactor.exe` stays the
  portable download. Neither bundles mp3val or keyfinder-cli (put them in `tools\` beside the exe, or on PATH).
- **A copy on an older version must be updated by hand once**: download this release from the release page. Its
  Check for Updates cannot read the new releases' manifest (decided for the whole family: no bridge for old copies).
- The command line has `mp3redactor --check-update [--release-tag vX]` (prints what this copy would do, as JSON;
  changes nothing) and `--update` (does it without a window), for the release gate. `mp3redactor notes PATH --update`
  is still the notes command's own option.
- Releases are now made with redactor_common's release tool (`pyproject.toml`), which builds the exe, the installer
  and the manifest, publishes a pre-release, checks the update from the previous release, and only then makes it
  Latest. The GitHub workflow no longer builds the Windows exe (its upload would replace the file the manifest
  pins); it adds only the Linux download, when the release is published. The Linux build cannot replace itself: it
  says so and opens the release page.
- Shared code moved from redactor_common 2026-11-26-01 to 2026-11-26-02 (the Delete key's new question applies only
  to apps with Delete Files; here Delete still removes from the list).

## 2026-11-26#01 -- MusicBrainz finds "Bloodstains Across" compilations, online and in the local database; retries when busy -- redactor_common 2026-11-26-01

- **MusicBrainz (online), Look Up and Redact:** a "currently busy" answer (HTTP 503, frequent on 2026-11-25) is now
  retried after 2, 5 and 10 seconds instead of failing the lookup. A compilation whose Album Artist is a series name,
  such as "Bloodstains Across" with Album "Switzerland", is now also searched as one title ("Bloodstains Across
  Switzerland") and under "Various Artists"; before, the album alone found 371 other releases called "Switzerland".
  "VA" / "V/A" / "Various" are searched as "Various Artists".
- **MusicBrainz (Local Database):** the same two extra searches -- Album Artist + Album as one title, then the album
  under "Various Artists" -- before the album alone. This matters most when musicbrainz.org is down.
- Shared code moved from redactor_common 2026-11-25-04 to 2026-11-26-01 (not 2026-11-25-05: its extra MusicBrainz
  retry stacked on the band-notes flow's own, announced one and made it wait silently).

## 2026-11-25#05 -- Tidy Whitespace: find and remove stray spaces in tags

- **Edit > Tidy Whitespace…** lists every tag with stray whitespace in the selected files (or all loaded): spaces at
  the start or end, double spaces, tabs and line breaks in a one-line field, non-breaking spaces (U+00A0, U+202F)
  and zero-width characters (U+200B, U+FEFF). The hidden characters are made visible (· untidy space, → tab,
  ↵ line break, ⍽ non-breaking space, ¤ zero-width), with a tick per value. "Tidy Ticked" changes them in the list
  like Search and Replace: nothing is written until you Save, and Undo takes it back. Found on "[2005] - Bloodstains
  Across Switzerland", whose Album was "  Switzerland" on every file.
- Comment and Lyrics keep their line breaks and indentation; only spaces at the ends of lines and blank space at the
  start and end of the text go.
- **Redact** has a new first step, **Tidy whitespace in tags** (`tidy_whitespace`), on by default, so the path parse
  and the lookups after it search with clean values. A recipe saved before today gets it too, ticked and first;
  untick it in Edit > Edit Redact Recipe.

## 2026-11-25#04 -- Discogs finds compilations tagged with a series name; cleared search fields stay cleared -- redactor_common 2026-11-25-04

- **Look Up > Discogs** and the Redact step's Discogs lookup now find compilations whose Album Artist is a series
  name or a band rather than "Various", such as the "Bloodstains Across …" discs. After artist + album it searches
  both as free text, then the album under "Various", then the album alone. "VA", "V/A", "Various" and "Various
  Artists" count as one artist. A Various release found under another artist name counts as an exact match only when
  most of the files' titles are its track titles, and its album may be Album Artist + Album ("Bloodstains Across" +
  "Switzerland"). Before, "Bloodstains Across Norway" came back at 74% and never exact, and "Bloodstains Across
  Switzerland" came back as Swiss folk LPs titled "Switzerland".
- **Look Up dialogs, Search This Item:** a field you clear (a wrong Artist, a Year to drop) is now searched as blank.
  Before, a cleared field silently came back from the tags, so editing the search seemed to do nothing.
- A pasted Discogs "link" of junk digits now reads as "not a Discogs link" instead of failing.
- Shared code moved from redactor_common 2026-11-25-02 to 2026-11-25-04.

## 2026-11-25#03 -- paste an album link into the lookups; %dummy% in Parse -- redactor_common 2026-11-25-02

- **Look Up > Discogs / MusicBrainz / MusicBrainz (Local Database):** the Search Query form has a new **Link** box.
  Paste the album's link and press Search This Item: that release is used as it is, with no search, and the folder's
  files are matched to its tracks as usual. Discogs takes a release link, a master link (its main release), `[r123]`
  or a bare release number. MusicBrainz takes a release link, a bare release id, or a release group link (its
  releases are matched and the best is picked, the rest listed under Other Matches). The local database takes
  release links only. A link that matches none of the folder's files says so.
- **Metadata > Parse Filename / Field:** a new `%dummy%` placeholder skips text you don't want, and can be used
  several times in one pattern, e.g. `%track% - %dummy% - %title% [%dummy%]`. It works in folder parts too.
- Shared code moved from redactor_common 2026-11-25-01 to 2026-11-25-02, which brings the link readers and `%dummy%`.

## 2026-11-25#02 -- fill tags from another tag (Parse Filename / Field) -- redactor_common 2026-11-25-01

- **Metadata > Parse Filename / Field…** (Ctrl+I, was "Parse Filename…") has a new "Parse from" choice: Filename
  (as before), Title, Artist, Album Artist, Album, Composer or Comment. Example: Parse from Title with
  `%artist% - %title%` turns a Title of "Johnny Cash - Big River" into Artist "Johnny Cash" and Title "Big River".
  Values that don't match the pattern, and empty fields, are left alone. The preview, Undo ("Parse Field") and Save
  work as before. The dialog opens on the source you used last.
- Shared code moved from redactor_common 2026-11-21-02 to 2026-11-25-01, which brings the "Parse from" choice.

## 2026-11-25#01 -- export the cover by right-clicking it

- **Side panel cover:** right-click the cover image for "Export Cover to Image File…", the same action as the Export
  button under it (greyed out unless exactly one file with a cover is selected).
- **Export Cover** now suggests `folder.jpg` / `folder.png` (by the image's type) in the file's own folder, instead
  of "<file name> cover".

## 2026-11-21#01 -- redactor_common 2026-11-21-02

- Moved to the family's newest shared code (from 2026-11-18-01), so this app is on the same pin as its siblings. What it brings: the shared notes and folder-cover code also reads and writes folders whose names end in a dot. No other change to the app.

## 2026-11-19#01 -- redactor_common 2026-11-18-01

- Moved to the family's newest shared code (from 2026-11-06-01), so this release is built on the same pin as its siblings. Brings the shared key store's latest fixes and the column-header menu's on/off switches. No other change to the app.

## 2026-11-06#03 -- build_exe.bat builds with this repo's own .venv

- **`build_exe.bat` builds with this repo's own `.venv`** (made at the redactor_common pin by
  `..\redactor-build-tools\devenv\venv_sync.py`) instead of installing the requirements into the shared Python, which
  breaks the other Redactor apps' pins. README's setup, test and build commands say the same. No change to the app.

## 2026-11-06#02 -- no plain web address in the MusicBrainz lookup's fpcalc tip

- **Look Up > MusicBrainz:** the tip about fpcalc no longer shows "acoustid.org/chromaprint" as plain text; it points
  to Tools > External Tools, where the fpcalc download is a link that opens in your browser (every web address the
  app shows is a link).

## 2026-11-06#01 -- menu items call their action plainly

Shared part: redactor_common 2026-11-06#01 (menu items no longer pass Qt's "checked" flag into their slots).
- **Look Up > Discogs…** (menu bar and right-click) handed Qt's "checked" flag to the lookup as its "cover only"
  setting. It was False, the right value by luck, so nothing went wrong; the lookup now gets its own default.

## 2026-11-05#03 -- the release's Linux build gets past its tests

- **The read-only tests skip when run as root.** The Release workflow builds the Linux download in a Docker
  container and runs the tests there as root, and root can write a read-only file. So the two tests that expect a
  read-only song to be refused failed, and the last releases have had no Linux download. The ordinary Linux test
  run uses a normal user and still runs them. No change to the app.

## 2026-11-05#02 -- `redact --dry-run`, and Undo keeps 50 steps

Shared part: redactor_common 2026-11-05-01 (the engine's dry run, the 50-step undo history).
- **`mp3redactor redact -n` / `--dry-run`** shows what a real run would change and writes nothing: no file is saved,
  renamed, moved or sent to the Recycle Bin, no leftover scratch copy is tidied away, and the History is not
  touched. The JSON output has `"dry_run": true`.
- In a dry run the integrity check, BPM, key, loudness, deep check, tags from the folder path, the MusicBrainz and
  Discogs lookups, cover art and lyrics run as usual, on a working copy in the system temp folder instead of beside
  the song (with "Fix problems" on, mp3val fixes only that copy).
- Rename by saved pattern and Move into library folders save the file and rename or move it as they run, so a dry
  run leaves them out and the report names them.
- **Undo** now keeps the last 50 changes instead of 5 (typed edits in the tag panel each take one step, so 5 ran
  out fast).

## 2026-11-05#01 -- Tags are written through the family's one shared writer

- **redactor_common 2026-11-04-02** (was 2026-11-04-01), the tag the other Redactors use.
- **Every tag save goes through redactor_common's `save_tags`**, the one mutagen save the apps share: it keeps the
  file's ID3v2 version (2.3 stays 2.3) as before, and the M4B series tags use it too.
- **A saved copy must read back before it replaces the song.** A temp copy that mutagen can't open again is
  discarded and the save reported as failed; the original is untouched.
- `tests/test_shared_writers.py` fails if any code in the app writes tags on its own.

## 2026-11-04#03 -- Ctrl+S saves again

- **Ctrl+S** is Save All again, for good, and the menu shows it. Ctrl+Shift+A still works too. It was dropped on 2026-10-14 as an expiring alias, but that was never the intent: Ctrl+S is the key everybody presses to save.

## 2026-11-04#02 -- Typed edits in the side panel are no longer lost when you select other files

- **Selecting other files applies what you typed.** A field ticked and filled in the side panel but not Applied used to vanish the moment you clicked another row. Now it is applied to the files you had selected before the click, exactly as Apply would (one Undo entry, rows marked changed), and the status bar says "Applied pending edits to N files". Apply is still there, it is just no longer required. The same goes for a selection made from Find Duplicates or changed by Filter List.
- Nothing happens when nothing was selected before, when nothing is ticked, or when the typed value is what the files already have (no Undo entry, no message).
- **Undo, Redo and other actions that refresh the panel keep the edit pending** (still ticked, still filled in) instead of discarding it, as long as the same files stay selected.
- **Refresh List, Clear List, Open Files/Folder (which replaces the list) and closing the window ask about a typed edit too.** They used to throw it away without a word when no file was otherwise changed. Now it is applied to the selected files first, so the "You have unsaved tag changes" question comes up; answer No and the edit is kept (applied, and undoable with Undo). Remove from List drops the edit with the files it belonged to. Same behaviour as epubredactor 2026-11-04#01/#02.

## 2026-11-04#01 -- The MusicBrainz, Discogs and Wikipedia clients now come from redactor_common

Shared part: redactor_common 2026-11-04#01 (core/lookups/, core/wikipedia.py).
- No visible change. The MusicBrainz client (`core/musicbrainz_lookup.py`), the Discogs client (`core/discogs_lookup.py`), the folder-cover finder (the cover.jpg/folder.jpg part of `core/cover_art.py`) and the Wikipedia music page finder (`core/wikipedia_lookup.py`) moved to redactor_common, because the coming Folder Redactor uses them too. Look Up > MusicBrainz and Discogs, Redact and Create Notes use them from there.
- The app sets the shared clients up once in `core/__init__.py`: the same User-Agents, and the Discogs token still read from the DISCOGS_TOKEN variable, then the credential store under the same name (app "mp3redactor", entry "discogs_token"), so a stored token keeps working.

## 2026-10-30#01 -- The exe is no longer UPX-compressed

- Windows Defender flagged a UPX-packed release exe of the family (epubredactor 2026-10-18#03) as `Trojan:Win32/Yomal!rfn`, a false positive that UPX-packed, unsigned programs often draw. The build no longer runs UPX (`upx=False` in the spec, `build_exe.bat` no longer puts it on PATH). The exe grows from 62.7 MB to 77.7 MB (+24%), mostly numpy's OpenBLAS DLL, which UPX used to shrink.

## 2026-10-25#01 -- Help > Check for Updates: the program can update itself

Shared part: redactor_common 2026-10-25#01 (core/selfupdate.py, gui/update_controller.py).
- New: **Help > Check for Updates…** asks GitHub for the newest release. If there is a newer one it shows its release notes with **Update Now**, **Skip This Version** and **Not Now**. Update Now downloads the new exe next to the running one under a progress bar (with Cancel), checks it against the SHA-256 checksum GitHub lists for the file (a file that does not match is thrown away), and swaps it in. The old exe is kept as `mp3redactor.exe.old` until the next start. **Restart Now** closes the window the normal way first, so unsaved changes are still asked about.
- New: **Preferences > Updates > Check for a new version once a day** (off by default). When on, the check runs quietly at startup at most once a day and says nothing unless there is a version you have not skipped. Nothing about you or your files is sent. The switch lives in `mp3redactor_updates.json` next to the settings.
- Running from source, or on Linux, the dialog offers the download page instead of replacing anything.

## 2026-10-24#01 -- Dialogs no longer stay in memory after they are closed

Shared part: redactor_common 2026-10-24#03 (gui/owned_dialog.py).
- **A memory leak is fixed.** Every dialog was made with the main window as its parent, and Qt keeps a child alive as long as its parent, so each dialog that had been opened stayed in memory with all its widgets until the program closed: about 21 dialogs leaked (Preferences, Create Notes, Lookups and others). Now every dialog uses the shared `OwnedDialog` base, whose `exec()` frees the dialog once control is back in the event loop, so what the code reads from it right after it closes is still there. A test fails when a new dialog class is made straight from QDialog.

## 2026-10-18#02 -- The shared conversion policy: Preferences > Conversion

Shared part: redactor_common 2026-10-18#06 (core/conversion_policy.py, gui/conversion_policy_widget.py); videoredactor has it already, books and comics follow.
- New: **Tools > Preferences > Conversion**, the page every Redactor app shares: what happens when audio in another format is opened (ask / convert automatically, with a report afterwards / never offer), what becomes of the original after a verified conversion (a dated "converted originals" folder with a TSV undo log / the Recycle Bin / keep), the quarantine and undo-log folders, "leave files modified in the last N minutes", and whether the Convert box starts as a dry run.
- File > Import and Convert and the Open Folder offer follow it. The Convert to MP3 box has a new **Dry run** check box (starts as the page says): it lists what would be converted and what would happen to each original, and changes nothing. Automatic mode converts at the default bitrate (192 kbps) without asking.
- Safety: an original is moved or recycled only after its MP3 opens and has the same length (within 1.5 s); an unreadable result, an unreadable original length, a Recycle Bin that cannot be used, or an original changed in the last N minutes leaves the original where it is, and the report says so. Nothing is ever deleted.
- **Nothing changes until you press OK on the new page**: until then the app asks, keeps the original beside the new MP3 and has no dry run, exactly as before. The new core is `core/conversion_safety.py`; the policy is stored in `[conversion_policy]` of the settings file.
- Tests: the legacy defaults, each on-open value, keep / quarantine / recycle with the undo log (and undo), unverified results, the dry run changing nothing, a real ffmpeg conversion, and the page saving on OK and dropping on Cancel.

## 2026-10-18#01 -- No Remove from List in the right-click menu

- Right-click > Remove from List is gone (it sat next to commands that look destructive). File > Remove from List, the Delete key and Clear List stay. Nothing else in the menu changed.

## 2026-10-17#07 -- A visible error box and a clear result after every Save All

Shared part: redactor_common 2026-10-17#11 (gui/crash_dialog.py, core/save_report.py, run_with_progress(on_error=)); all four Redactor apps get it.
- New: **an unexpected error is shown, not just logged**: one "Something went wrong" box with the message, the full traceback under Details, Copy Details, Open Crash Log Folder and the path of the crash log. Further errors while it is open are counted in it (it never stacks), the same traceback right after is only counted, and errors raised on worker threads are shown too. The crash log is written as before.
- New: **Save All always says what it did**. The status bar gives the counts (saved N, failed N, skipped N with load errors) or the reason nothing was saved ("Nothing to save: no file has unsaved changes" / "all N changed file(s) have load errors: names"); a box lists each failed or skipped file with its reason; an unexpected exception is shown in the error box and the status bar. A file still marked unsaved after saving without an error is named in the report instead of staying silent.
- Fix: an unexpected exception while saving one file no longer ends the whole Save All: that file counts as failed (with the error text), the rest are still saved.
- Opt-in only: when History is switched on (Tools > History), one line per Save All (counts, no file names) is added to save_log.txt next to the crash log. Off by default, nothing is logged.
- Tests in the real window: all clean, load errors only, a failing file, an exception in the middle (the others still saved), an exception outside the loop, the still-unsaved check, the opt-in log.

## 2026-10-17#06 -- Drag the side-panel fields into the order you want

Shared part: redactor_common 2026-10-17#08 (core/field_order.py, gui/field_order.py); all four Redactor apps get the same facility.
- New: **reorder the fields of the Bulk Edit Tags panel**: every field has a small grip at its left (drag it; tooltip "Drag to move this field"), and Alt+Up / Alt+Down in a field moves it too (never Ctrl+Alt). A line shows where it will land. Only the grip starts a drag, so typing and selecting in the fields is unaffected.
- The order is saved by field key (setting `panel_field_order`), restored at start (a field added in a later version appears where the default order puts it) and is part of Export/Import Settings (the column layout section). Right-click a grip or an empty part of the panel > **Reset Field Order** restores the default.
- Values, the "multiple values" placeholder and the tick boxes stay with their field, not the position (tested: reorder, edit two files, Save All, read back). Tab follows the new order.

## 2026-10-17#05 -- Save from the right-click menu

Shared part: redactor_common 2026-10-17#07 (gui/context_menu.py: the optional Save Selected item); all four Redactor apps get it.
- New: **right-click > Save Selected (N)**: saves only the selected files that have unsaved changes (N counts them), with the same progress, journal and failure box as File > Save All. Greyed, with the tooltip "The selected files have no unsaved changes", when none of the selection is changed. File > Save All (Ctrl+S, Ctrl+Shift+A) is unchanged and still saves everything.
- Tests in the real window: the count, only the selected changed files are written (a third changed file stays unsaved), the greyed state, and a failing file does not block the others.

## 2026-10-17#04 -- Tools > Columns can move columns

Shared part: redactor_common 2026-10-17#06 (the Columns dialog, gui/column_order.py); all four Redactor apps get the same dialog.
- New: **Tools > Columns now reorders the table's columns**, not only shows/hides them. The list is in the table's current left-to-right order (hidden columns included, a header drag is reflected), top = leftmost. Move a row with the arrow buttons (earlier / later) or by dragging it; the checkbox still shows or hides the column. The new order is applied to the table at once (widths and hidden columns kept) and saved by column name like a header drag. It is part of Export/Import Settings.
- Tests for the dialog in the real window (header drag shown in the dialog, order restored in a second window, export/import).

## 2026-10-17#03 -- Path column: shared with the other Redactor apps

Shared part: redactor_common 2026-10-17#05 (core/path_column.py, gui/path_column.py); all four Redactor apps now use the same Path column.
- Changed: **the Path cell shows the folder** the file is in (the file name is in the Filename column), not the full path including the file name. The tooltip has the full file path. The column stays directly after Filename and visible by default.
- New: **Ctrl+C on the table copies the current column of the selected rows, the Path column as full file paths** (one per line). Sorting the column is case-insensitive natural text order.
- One-time migration (setting `path_column_seeded`): if you had a saved column order or hidden columns, Path is moved to just after Filename and un-hidden once. After that your own order and hiding win.
- The Path cell updates after Rename File, Rename / Export by Pattern, Undo Last Rename and Move into Folders (tests for rename and move).

## 2026-10-17#02 -- The Bitrate column, coloured by quality

Uses the shared quality colouring in redactor_common 2026-10-17#04 (the same as cbzredactor's Size column).
- New: a **Bitrate** column (shown by default, sorts as a number): `192 kbps`, or `VBR ~190 kbps` for a variable-bitrate file. It is **yellow** when the quality is poor (below 128 kbps; a VBR file is judged on its average, so V2 at about 190 is fine and V9 is poor; or a stereo file with a sample rate under 32 kHz), **green** when it is fine, and uncoloured when the bitrate is unknown. The tooltip says why (for example: MP3, 128 kbps, 44.1 kHz, stereo; poor below 128 kbps; good from about 192; transparent from about 256), the column header's tooltip is the legend. A stereo file under 32 kHz also gets a yellow Sample Rate cell. A file that failed to load is never painted, and the colour is drawn after the row's unsaved-changes tint.
- New: **Preferences > Table colours** with the two limits, "Poor below" (default 128 kbps) and "Good from" (default 192 kbps, which only shapes the wording), 32 to 320 kbps and poor below good (a pair that breaks this is repaired); they apply to the table at once and are part of Export/Import Settings (section "Table colours").
- New: the **Convert to MP3** question shows a hint under the bitrate choice that names the band of the chosen value by the table's colours ("128 kbps is fine by the table's colours; poor is below 128 kbps"), so the choice matches what the table will show.
- Changed: the sample rate, the channel count and the bitrate mode are now read from the file when it is loaded (they used to appear only after a deep check, and are still refreshed by it); the bitrate is rounded instead of cut (a 192 kbps file was shown as 191).
- Tests: tests/test_quality_colours.py (real files made by ffmpeg: CBR 96 and 192, VBR V2 and V9, 22.05 kHz; cell colours and tooltips, VBR average, unknown, a failed file, the dirty tint, numeric sorting, Filter List, live limits and persistence, Export/Import, the Convert hint, a real conversion).

## 2026-10-17#01 -- Created and refreshed notes can be undone from History; a refresh works on a network drive

From the 2026-10-16 independent code review (batch 4); the shared parts are in redactor_common 2026-10-17#01.
- Fixed: **a note Create Notes wrote could not be undone from Tools > History**, although the change log said it could: the Restore button stayed grey for every note. It now reads "Undo Note..." and works for a **created** note (the note goes to the Recycle Bin) and for a **refreshed** one (the refreshed note goes to the Recycle Bin and the older text is written back). Both only work while the note is exactly as it was written; a note you edited since is left alone. With History switched on, a refresh keeps the older text in a small `notes_backup` folder next to the settings file (never in your library), named after the history entry; it is kept as long as the history (90 days) and removed by Delete History. With History off nothing is stored. A refresh recorded before this version has no kept text: its undo says so and changes nothing.
- Fixed: **refreshing notes never worked on a network drive**: a network share has no Recycle Bin, so every refresh was refused. There is a new setting, Preferences > Library > "Backup folder for drives without a Recycle Bin" (also in Export Settings under "this computer only"): on such a drive the older note goes into that folder, under a dated subfolder, instead. Without it a refresh there is still refused, and the message now says plainly: "On a network drive there is no Recycle Bin: set a backup folder in Preferences or updates are refused." The same wording is on the review page and in `--update --help`, and Undo Note uses the same folder.
- Fixed: **a drive or share root (`D:` or `//server/Music`) as the chosen folder** is treated as a library root, like `Music`, instead of being offered a "genre note:" with an empty name.
- Fixed: **`--link` now needs the whole folder name**: `--link "Leningrad=..."` also applied to a folder called `1999 - Leningrad` and to a self-titled album folder inside the artist folder `Leningrad`, which then got the artist's page. A link now applies to the folder with exactly that name (case, accents and punctuation ignored) or exactly that path; a same-named folder inside it is skipped (give its path to link that one). **Behaviour change:** a link given as a short name no longer reaches a differently numbered folder.
- Fixed: the folder question started a new count walk on every tick of "Include subfolders" without waiting for the one before (threads piling up, some still running when the window closed); there is one walk at a time now and the newest choice is counted last. The evidence panel's picture cache could raise an error when two threads touched it (a stress run reproduced it); it is locked now.
- Fixed (shared): a lookup that is redirected to another host no longer carries an API key, token or cookie along; only http and https redirects are followed, never ftp or file, at most five of them; hostile JSON (nested a hundred thousand levels deep) is reported as an unreadable answer instead of crashing.
- Tests: tests/test_batch4_review_fixes.py (undo of a created and of a refreshed note through the real History dialog, a refresh on a faked network drive with and without a backup folder, the setting in Preferences and the settings bundle, drive and share roots, `--link` matching, the count walks, the cache under threads); each failed before the fix. The Recycle Bin is never touched by tests.
- Note: a note entry in History is now labelled "Note created" / "Note refreshed"; the history entry of a refresh has kind `note-update`.

## 2026-10-16#04 -- Create Notes: namesakes, generic titles, best guesses, number words and more are judged correctly

From the 2026-10-16 independent code review (the notes engine's correctness); the cache fix is in redactor_common 2026-10-16#08.
- Fixed: **two bands with the same name no longer pass as one**: `Mirage\Mirage (1985)` where two bands called Mirage both have a self-titled album came back confident and a batch `--write` wrote the first one; it is now uncertain with both listed ("two artists with this name hold the album"). The same for `Greatest Hits`, `Live`, `Demo`, and for the Discogs lookup. One band with the name is still confident, and so is a band that holds two of your albums.
- Fixed: **generic album titles no longer identify an artist**: a folder `Zyx Obscure` holding `Greatest Hits` and `Live` was turned into Queen, confident and writable, because Queen has both. `Greatest Hits`, `The Best Of`, `Live`, `Demo`, `Unplugged`, `Collection`, `Anthology`, `Singles`, `Remixes`, `Vol. 2`, `Disc 1`, `Untitled` and a self-titled album are left out of the search by album title, and an artist found only by titles needs a related name or two titles nobody else has to count as confident.
- Fixed: **"Tick best guesses" and `--include-uncertain` no longer write a note the engine had rejected**: the guess is now the engine's best candidate and only an acceptable one (an artist with at least one of your albums, an album whose title matches and scores 0.75 or more, never a tie), and it keeps every safety check. A folder whose files match none of the release's tracklist (`Ultravox\Lament`) stays uncertain instead of getting a note with the wrong tracklist; the reason says "best guess", not "chosen by you". Only a candidate you pick yourself is believed past the checks. The command line says why an item got no guess.
- Fixed: **number words no longer make different titles equal**: `Fire` matched `Four`, `Ten` matched `Ti`, `To` matched `Two`, `En Vogue` matched `1 Vogue`, `Born to Run` matched `Born 2 Run`, and `xx` matched `20`. English number words (`Seven` = `7`, `Maroon Five` = `Maroon 5`, `Three Dog Night` = `3 Dog Night`) and Roman numerals still count. **Behaviour change:** the Norwegian words that are also everyday words (`en`, `to`, `tre`, `fire`, `fem`, `ni`, `ti`) now count as numbers only when you switch on Preferences > Create Notes "Number words in Norwegian" (command line `--norwegian-numbers`); it is off by default.
- Fixed: **a genre folder such as `1.63 - Lo-Fi`, `Go-Go` or `Hi-Fi` is no longer taken for an alphabetical grouping** (and silently skipped): a range counts only for `A-C`, `0-9`, `0-F`, `10-19` and the two-letter `Aa-Az` form; `A-ha`, `AC-DC` and `Lo-Fi` are names.
- Fixed: a folder name keeps its number when the number is part of the title: `1984: For the Love of Big Brother` and `#1 Record` are no longer cut to the part after the number (`#12 - Name` and `1.61 - Ska` are still numbering).
- Fixed: **the lookup cache no longer keeps an error page for 30 days**: a Wikidata "try again later" answer (it arrives as a normal reply) or a Wi-Fi login page was stored as the real answer, so the artist had no Wikipedia introduction for a month. Only a real JSON answer is stored now, and an entry that an earlier version stored wrongly is thrown away and asked again when it is next needed. The notes preview also shows raw HTML in a note as text instead of rendering it.
- Fixed: **one network timeout no longer ends the whole run**: a failed artist lookup was remembered for the rest of the run, so with "Artists and albums" every later folder of that artist failed and the run stopped ("could not reach MusicBrainz (repeated)"). A failure is asked again, and only failures in a row stop the run.
- Fixed: an album folder given to a run for artist notes now says "This is an album folder ... add --kind album" instead of "looks like a library root"; a folder that turns out to be a collection no longer tries to replace an `about.md` that is not there; a link is checked by the same rules as in the other Redactor apps (no user name or odd port in the address, no look-alike hosts, mobile and `index.php?title=` Wikipedia links work).
- Tests: tests/test_notes_review_batch3.py (namesakes, generic titles, best guess and its vetoes, a timeout followed by recovery, the album-folder message, the collection update, the link parser, the Norwegian option), plus additions in test_notes_numbers, test_notes_grouping, test_notes_lookup_name, test_notes_sources, test_notes_pick_no_duplicate.

## 2026-10-16#03 -- Progress boxes appear in time and block the window; Cancel keeps the box up

From the 2026-10-16 independent code review (shared progress dialogs and threading); the fixes are in redactor_common 2026-10-16#07.
- Fixed: **the progress box now appears after about a third of a second** (it used to take about 4 seconds), and **the window cannot be clicked, typed in or used from a menu while a slow lookup, scan or save is running**, not even before the box shows (before, a second click could start a second, nested run). The window greys out only when the box actually appears, so quick actions do not flash. After the run the window, its keyboard focus and the cursor come back as they were, also after an error.
- Fixed: **Cancel on a counted progress box no longer hides it while the work is still running**: it stays up, reading "Cancelling...", until the work has really stopped.
- Fixed: small leaks: every progress box, filter menu and finished Create Notes page was left behind (hidden) on the window until it was closed.
- Fixed: **Create Notes: a lookup started on one row can no longer overwrite another row** if the selection changes while it runs (Look up by link, Look up again, a candidate or level pick); a second start (double click, Enter) while one runs is ignored, and so is a second "Tick best guesses".
- Tests: tests/test_busy_review_fixes.py (selection moved during a lookup, double start, best-guess run twice, no dialog left behind).

## 2026-10-16#02 -- A read-only song is refused clearly and leaves no temp copy behind

From the 2026-10-16 independent code review (data safety).
- Fixed: saving tags into a read-only MP3 failed half-way and left a hidden `.mp3redactor-*.tmp` copy of the whole song beside it (the copy inherited the read-only flag, so the cleanup was refused). A read-only file is now refused up front with "<name> is read-only, so it was not changed. Clear "Read-only" in the file's Properties ... and try again", before anything is copied; Redact skips such a file with the same message and no longer makes a working copy of it. Scratch copies are made writable as soon as they exist and are removed even when the read-only flag was set.
- Tests: tests/test_read_only_files.py (a real read-only MP3 through the real save and the Redact steps: clear message, original untouched, folder unchanged).

## 2026-10-16#01 -- Create Notes: the request cache, timing, review rules, proposal model and Wikipedia client now come from redactor_common

No change in what the app does: videoredactor is getting the same Create Notes, so the generic parts moved into redactor_common (2026-10-16#01) and this app uses them instead of its own copies.
- Changed: `ResponseCache`, `CachedFetch`, `RequestStats` (the secret-parameter filter of CachedFetch is new there, unused here), `PhaseTimer`, the duration / progress wording, `ReviewSession`, `Confidence` / `Candidate` / `Proposal` / `summarize` / `write_proposal` / `undo_note_entry` and the Wikipedia fetching (summary, search, Wikidata) are shared. What stays in this app is the music: the MusicBrainz and Discogs engines, `looks_like` for bands and albums, the level decision, the scope hint numbers and `CachedDiscogs`.
- Tests: the 1472 existing tests pass unchanged apart from where the notes cache's default instance lives (tests/conftest.py).

## 2026-10-15#26 -- Create Notes: Look up by link for genre folders, and picking a level builds at once

- New: **Look up by link** now also appears on a genre / collection row. Paste the Wikipedia article about the genre (for example https://en.wikipedia.org/wiki/Ska_punk): the note is built from that article's introduction and the credit, believed like a picked candidate ("chosen by you from a link"). Any other kind of link is refused next to the field in plain words, and nothing is fetched then. Before, the box was hidden for these rows, so there was no way to say which article a genre means when the name search did not find it.
- Changed: **choosing "Build this folder as" builds at once**, the way a pasted link does; there is no separate Build press any more. The list starts on "Choose..." (so showing a row never builds anything). Only **Skip this folder** keeps a button of its own, because a skipped row leaves the list.
- Tests: tests/test_notes_genre_link.py (the engine with a link, refused links, the genre row's link box, the level pick); the level-choice test in test_notes_pick_no_duplicate.py uses the new pick.

## 2026-10-15#25 -- Create Notes: "Local files" tab, what is in the folder (cover, tracks, tags)

To identify a folder you can now see it. Every artist and album row of the review page (list view and one-at-a-time view) has a **Local files** tab next to Preview / Raw text; a row with no note to preview (uncertain, nothing found) opens on it. No network.
- Album row: the cover as a thumbnail (about 160 px, aspect ratio kept; the embedded picture of the first files, else folder.jpg / cover.jpg beside them; "no cover" when there is none), the folder name, the album / artist / year tags, the file count and the tracks as the files carry them (number, title, artist tag, length) in their original script (Cyrillic, Greek, CJK; the system font with its fallbacks), up to 60, then "... and N more".
- Artist row: the covers of up to 6 of its albums as a strip with the album titles under them, and the albums listed (title, year, track count, tags).
- Cheap on a network share: nothing is read while the scan runs. The files are read in a background thread when the row is shown (an album: all its tags; an artist: one file per album for the first six), scaled to a small PNG and cached per folder, so the window never waits and a row seen twice is instant.

## 2026-10-15#24 -- Create Notes: 'Seven' and '7' are the same title

Madness - Seven found nothing, Madness - 7 was confident (MusicBrainz calls the 1981 album '7').
- Changed: ONE normaliser for comparing (`core/notes_numbers.compare_key`; for comparing only, never written into a note) treats number words and numerals as equal in both directions: English and Norwegian words up to twenty (one/en/ett, two/to, seven/syv/sju, eight/atte ...), ordinals (first = 1st), roman numerals II to XX as standalone tokens (the single letters I, V and X stay letters), 'No. 1' = 'Number One' = '#1', 'Part II' = 'Pt. 2' = 'Part Two', 'Vol. 1' = 'Volume One', '&' = 'and' = 'og'. It is used for local album titles against a discography (the verification evidence), track titles, artist names ('Ten Years After' = '10 Years After', 'Maroon 5' = 'Maroon Five', '10cc' stays) and the Wikipedia context terms.
- Changed: the album search fallbacks (the album row and the search by local album titles) also ask for the other spelling of a number in the title ('Seven' also searches '7' and the reverse), in the same request.

## 2026-10-15#23 -- Create Notes: a pasted link no longer follows you to the next row

- Fixed: on the review page the text typed into **Look up by link** (and the red error under it) stayed in the box when you selected another row, so a link pasted for one band was offered for the next one. Each row now starts with an empty link field and its own **Genres covered** text. Showing the same row again (after a rebuild in place) keeps what you typed.

## 2026-10-15#22 -- Create Notes: bands the name search cannot find (the Leningrad case)

A Latin folder `Leningrad` with Cyrillic tags and albums: a MusicBrainz name search for "Leningrad" returns Leningrad Cowboys first and not the band (MusicBrainz names it `Ленинград`, sort name and alias `Leningrad`); Discogs does not list it in the top 8 either.
- New: **Wikipedia first** when the name searches do not verify an artist. The article (`X (band)`, `X (musician)`, `X (singer)`, then the plain title) names the MusicBrainz and Discogs ids on Wikidata (P434, P1953); the artist is then looked up by id and checked against the local albums, in any script. Verified by at least one local album: confident, with the reason "found through Wikipedia (Wikidata links to MusicBrainz/Discogs)"; otherwise uncertain (never written in a batch without `--include-uncertain`). The footer credits Wikipedia and Wikidata (CC0).
- New: **the local album titles are searched** (MusicBrainz release groups, one request per title) and grouped by artist id; an artist who owns two or more of the local albums, or the only owner of one, becomes a candidate. Only runs when the name searches fail.
- New: the artist search asks for the **name, an alias or the sort name** (`artist:"X" OR alias:"X" OR sortname:"X"`), and the tag spelling is searched as well as the folder name.
- New: **Look up by link** on the review page (a line edit and a button under the candidates, for artist and album rows; an inline red message for a link that cannot be used, nothing is fetched then) and `notes --link "FOLDER=URL"` (repeatable). Accepts Wikipedia, MusicBrainz and Discogs links, Wikidata items and a bare MusicBrainz id. Only musicbrainz.org, discogs.com, wikipedia.org and wikidata.org are ever used (look-alike hosts such as `musicbrainz.org.evil.com` are refused). The row is rebuilt in place, confident, marked "chosen by you from a link".
- Changed: comparing names and titles keeps letters of every script (before, Cyrillic titles folded to nothing and could never match a local album). A folder named in Latin letters whose albums are all tagged in another script (`Leningrad` / `Ленинград`) is an artist folder, decided by the discography match, not "level unclear". When the folder's name is the artist's alias or sort name, it stays the note's title.

## 2026-10-15#21 -- Create Notes list: no lost selection after the filter, no moving tooltip, a troubleshooting log

Found by driving the review list on the REAL display (Windows platform, real fonts and painting, real mouse and key events; the same sequences as before: clicks on rows, hovers, keys, wheel, Use selected candidate, ticks, level, Tick best guesses, the filter, resizing, the splitter; a screenshot and a pixel comparison after each step):
- Fixed: **toggling "Only uncertain or not found" emptied the list's selection**: no row was highlighted while the panel went on showing one folder (and the panel's buttons acted on it). The row that was current stays current (or the selection moves to the first visible row when the filter hides it), and the panel always shows the highlighted row.
- Changed: the **row tooltips are gone**. A tooltip on every row popped up at the mouse each time the mouse entered a row's first column (measured on the real display: it stays put while the mouse moves inside the cell and reappears at the new mouse position on the next entry), with the long path and a last line "Not tickable: pick a candidate or a level first"; that last line is what seemed to follow the mouse around. The path and that hint are now two fixed lines under the list for the current row (they never change the list's size).
- Nothing else moved in the real run: after the in-place update the scroll value, the row positions, the splitter and the dialog were the same before and after every step, and the highlighted row was always the row the panel showed (the repaints seen in the pixel comparison were only the hover and selection highlights of the rows next to the mouse).
- New: a **troubleshooting log** for the review list, OFF by default (environment variable `MP3REDACTOR_NOTES_DEBUG=1`, or Preferences > Create Notes > "Log the Create Notes list for troubleshooting", also off). It writes `mp3redactor_notes_debug.log` next to the settings file with the step, the number of rows, the scroll values, the current row's index and the folder NAMES of the rows touched; never file contents, notes or paths. Preferences has "Delete the troubleshooting log...".

## 2026-10-15#20 -- Create Notes: a genre folder can cover several genres

- New: **genres covered** for genre / collection notes. A folder like `1.61 - Ska` that covers ska AND ska punk gets one `about.md` that merges the Wikipedia introductions: front matter `title: Ska`, `genres: [ska, ska punk]`, `links:` one Wikipedia URL per genre, then `# Ska` and one `## <Genre>` section per genre with its introduction, then ONE credit line ("Draft. Introductions from Wikipedia ([Ska](...), [Ska punk](...)), CC BY-SA 4.0."). The shape is the hand-made sample's, checked byte for byte (the stamp lines aside). A single genre keeps today's note (no repeated heading, no `genres:` line).
- The genres: given by you on the review page (a **Genres covered:** line for every genre / collection row, prefilled, comma separated, with **Look up again**, which rebuilds the row in place) or on the command line (`notes ... --genres "1.61 - Ska=Ska,Ska punk"`, repeatable; the folder by raw or cleaned name, or path); or found from the name: `Ska & Ska Punk` (also ` and `, `,`, `/`, ` + `) is split ONLY when every part verifies as its own Wikipedia genre page, so `Rock and Roll` and `Drum and Bass` stay whole. Every covered genre is verified as a music genre; if one cannot be, the row is uncertain and the reasons name which genre failed (and which were verified). Live check on the scratch tree with `--genres "1.61 - Ska=Ska,Ska punk"`: 4 Wikipedia requests, the written `about.md` is the sample.

## 2026-10-15#19 -- Create Notes: the folder you choose gets its own note

- Fixed: **choosing the genre folder itself gave nothing.** `notes "...\1.61 - Ska" --kind genre` said "no artist or album folders found", because the folder a scan starts from was always treated as the library root and never got a note. Now the chosen folder is judged like any other: when it holds artist folders and genre notes are ticked it gets its `about.md` (live check on a scratch tree: **2 Wikipedia requests, 0 tag reads, only `1.61 - Ska/about.md` written**); an artist folder you choose gets its `artist.md`, an album folder its `album.md` (when those kinds are ticked). A folder named like a generic place (Music, Bands, Artists, Media, Albums, Archive, Collection, Library, Downloads, `780 - Music`, `0 - Bands`...) or an alphabetical grouping never gets a note of its own; when that is why there is nothing to write, the message is now the plain one: "This folder looks like a library root, not a genre: nothing to write here. Choose the genre folder itself or one level lower." (on the command line, and in the app) instead of "no artist or album folders found". `notes` lists such a folder as `skipped` instead of `has-note`.
- New: under each folder of the folder question a caption says what it would get with the ticked kinds ("would get a genre note: Ska", "a library root: no note of its own here; the folders below get theirs", "already has about.md: left alone"); it follows the check boxes and is worked out off the GUI thread from the folder structure only.

## 2026-10-15#18 -- Create Notes: numbered folders ('1.61 - Ska') are looked up by their real name

- Fixed: a Dewey-style numbered folder was looked up under its numbering. `notes "780 - Music" --kind genre` searched Wikipedia for a music genre called "1.61 - Ska", found none, and so an hour-long run produced no genre note. A new `lookup_name()` takes numbering prefixes (`1.61 - `, `780 - `, `0 - `, `02. `, `[1981] - `, `[1981] `, `#12 `, `1.61. `) and a trailing year range (`Marvel (1961-2012)`, `Foo (1963-)`) off a folder name, only when a real name with a letter in it is left: `1975`, `10cc`, `311`, `2 Unlimited`, `3 Doors Down`, `5 Seconds of Summer` (no separator after the number) stay as they are. The folder keeps its own name for paths and for display; the cleaned name is what is **searched for and written**: genre / collection lookups (Wikipedia), artist searches (MusicBrainz, Discogs, Wikipedia), the artist verification, an album's title (and a leading year: `1980 - Vienna` is Vienna, 1980), the note's `title:` and its footer, the soundtrack check and the artist-tag comparison. The generic-place and alphabetical-grouping checks look at both names, so `780 - Music` and `0 - Bands` are library placeholders and `0 - D` a grouping. Live check: `notes "780 - Music" --kind genre --write` on a scratch tree wrote `1.61 - Ska/about.md` with `title: Ska` and the Wikipedia introduction (2 requests). `Bands`, `Artists`, `Media`, `Albums`, `Archive`, `Collection` are now generic place names too (a folder you choose by such a name is a library root).
  (Not done on purpose: a letter prefix such as `A. ` is not stripped: `A. R. Rahman` must stay.)

## 2026-10-15#17 -- Create Notes: "What to create" is three check boxes, genre-only is cheap

- Changed: **What to create** in the folder question is now three **check boxes** instead of three exclusive choices: *Genre / collection notes* (fast: about one Wikipedia lookup per folder), *Artist notes* (default on) and *Album notes* (default off); your last choice is remembered (the old `artist` / `both` / `all` values still read). Ticking only *Genre / collection notes* does **no artist or album lookups and no tag reading**: only the folder structure is walked, then Wikipedia is asked once per genre folder. Measured on the real engine with live Wikipedia (a `Bands\Ska\<3 artists>\<2 albums>` tree, genre only, started at `Bands`): **2 requests, 0.4 s, 0 tag reads** (before, ticking "Everything" on a real "Ska" folder with 101 folders took 886 requests and 14 minutes for that one note). Continue needs at least one box; the hint under the boxes now reflects the choice ("About 4 genre / collection folders: about 2 s (one Wikipedia lookup each, no tags read)"), and still warns about album notes for a big scope.
- Changed: `notes --kind` takes the same in combination: `--kind genre`, `--kind artist,genre`; `artist`, `album`, `genre`, `both` and `all` keep working.

## 2026-10-15#16 -- Create Notes: where the time goes, and a third less of it

The user's real run (a Discogs token, a library on a share) was "painfully slow". Measured on a scratch tree of 30 artists x 3 albums x 12 tagged files with the REAL MusicBrainz and Wikipedia, artist notes only, ten well-known bands (Discogs simulated at 0.4 s per request, one request per second):

| | before (#14) | now |
|---|---|---|
| no Discogs | 83.0 s = 8.3 s per artist; tags 0:01 (360 files), MusicBrainz 1:17 (49 requests), Wikipedia 0:04 | 51.6 s = 5.2 s per artist; tags 0:00 (90 files), MusicBrainz 0:47 (45 requests, 1 busy wait of 2 s), Wikipedia 0:05 |
| Discogs for every artist | 99.3 s = 9.9 s per artist; MusicBrainz 1:15, Discogs 0:20 (30 requests) one after the other | 55.6 s = 5.6 s per artist (`always`: Discogs side by side with MusicBrainz) |
| Discogs token, default | (asked for every artist: as the line above) | 78.4 s in the measured run, 0 Discogs requests; the run met 10 busy answers (28 s of waiting), a quiet run is about 5 s per artist |
| slow share, 5 ms per file | 101.8 s = 10.2 s per artist; tags 0:02 (360 files) | 54.2 s = 5.4 s per artist; tags 0:00 (126 -> 90 files) |
| slow share, 50 ms per file | tags 0:06 (360 files, read four at a time) | tags 0:02 (90 files) |

What the numbers say: **MusicBrainz is the time** (47 of 52 seconds): 4 to 5 requests per artist at its pace of 1.1 s, and about **every fifth request is answered "busy" (503)** whatever the pace (15 requests at 1.1 s and at 1.6 s between them gave 3 busy answers each), after which the app waited 4 s, then 10 s. Waiting 1.5 s first, then 4 s, then 10 s cut the waiting from 22 s to 4 s in a measured series of 15 requests. Discogs added about 2 s per artist when asked one after the other; the tags cost 1 to 6 seconds in all, even at 50 ms per file.

- New: **phase timing.** Every run records seconds and counts per phase: scan, tags (files read), MusicBrainz (requests, throttle and busy waits included, the busy waits named), Discogs, Wikipedia, writing. The review banner has a second line ("Time: scan 0:00, tags 0:00, MusicBrainz 0:47 (of it 0:02 waiting for a busy service, 1x), Wikipedia 0:05"), `notes` prints it and adds `phases` to its `--json` result, and it goes to the debug log (`mp3redactor.notes`). With two services side by side the phases add up to more than the wall clock.
- Changed: **MusicBrainz is asked again after 1.5 s when it says it is busy** (then 4 s, then 10 s), and the progress label says "MusicBrainz is busy, waiting 1.5 s..." instead of waiting silently.
- Changed: **Discogs is a fallback by default** (artist notes and album notes): it is asked only when MusicBrainz has no verified match, or when Wikipedia has no introduction (then for the profile and the members). New switches: Preferences > Create Notes "Also ask Discogs for every artist (slower, adds members and profile)" (off), and `notes --discogs always|fallback|never` (`--no-discogs` = never). With `always` the two services run side by side (one helper thread, results in a fixed order, the same note as run one after the other).
- Changed: **a sample of the tags.** The artist is verified from the first 3 files of the first 4 albums plus the folder names of the others (all the tags are read when the match is not verified or the level is odd, and for album notes). Reads for the ten artists: 360 -> 90 files. The tags are read by a pool of four threads.
- New: Preferences > Create Notes "Leave singles out of the artist note's discography" and `notes --no-singles`: only albums and EPs are asked for from MusicBrainz (saves requests only for artists with more than 100 release groups; it saved 3 requests in 49 here). Off by default: the note keeps its full discography.

## 2026-10-15#15 -- Create Notes: Use selected candidate updates the row in place

- Fixed: in the list view, **picking a candidate ("Use selected candidate"), choosing a level or pressing "Tick best guesses" rebuilt the whole list** (it was emptied and filled again, the scroll position put back by hand). A person saw the uncertain row stay where it was and a confident row for the same folder appear further down, "the last line follows me around". Now only the rows of the picked folders are **updated in place**: the same row objects, the same positions, the same scroll position, the same selection; nothing is added or moved, and with "Only uncertain or not found" ticked the row that became confident simply leaves. (A second session item or tree row never appeared when I drove the real dialog with the real engine, 60 rows and both sources tying at 1.00, so the rebuild itself is what was removed; the new tests assert the row objects, the order and the scroll position and fail on #14.)
- Changed: a MusicBrainz and a Discogs candidate are shown as ONE line, "musicbrainz + discogs", only when a verifiable fact agrees (a local album found in both discographies); the candidate's note says which. The same name alone proves nothing (two services may each have a "Chainfist" that are different artists): such candidates stay two lines and the match stays uncertain, now with the reason "why it is uncertain: no local album ('...') was found in either discography: the candidates of the two services may be different artists with the same name; pick the one you trust". A picked candidate is believed: the same row becomes confident ("chosen by you") and tickable.

## 2026-10-15#14 -- Create Notes: the list no longer jumps, and the lookups say how long they take

- Fixed: **rows in the Create Notes list jumped up and down a bit when you selected one** (D\DAF uncertain next to D\Daft Punk confident). Cause, reproduced on the real dialog with 60 mixed rows: the panel next to the list shows or hides boxes (candidate table, level choice, local-note button, Update badge, diff tab) and its minimum size changed with every row, which resized the whole dialog when it was shorter than the biggest panel (measured at a dialog 420 px high: the list's viewport 278 -> 306 px and the dialog 420 -> 448 px on the first uncertain row; at 330 px high: 188 -> 306 px). Now the panel sits in a scroll area (its content can never resize the list, the splitter or the dialog), both scroll bars of the list are always there (one appearing moved every row), scrolling is per pixel, and a rebuild of the list (pick a candidate, Tick all, Untick all) puts the scroll position back.
- New: the lookup **progress label** shows the elapsed time and, once three folders are done, an estimate of the time left from the average of the latest folders ("Looking up X (12 of 656)... 4 min elapsed, about 1 h 41 min left"; a folder answered from the cache counts as the fast one it is, so a resumed run's estimate falls). When it is over, the review header and the summary box say **"Looked up N folders in H:MM:SS (R requests, C from the cache)."**; `notes` prints the same on stderr and adds `elapsed_seconds`, `requests` and `from_cache` to the `--json` result.
- New: the folder question warns, as a hint that never blocks, when a scope above about 100 folders is looked up with album notes: "About 650 folders: roughly 1 h 45 min with album notes; artist notes only is about 3x faster". The estimate uses the engine's own measured request counts (an artist note 5 requests, an album note 4) at the MusicBrainz limit of 1.1 s per request; a folder that is not found takes longer, so it is a rough guess. The folders are counted off the GUI thread.
- Faster cache: SQLite in WAL mode with synchronous NORMAL, and a read no longer rewrites the entry every time. Measured per request: a store 2.9 ms -> 0.34 ms, a hit 3.3 ms -> 0.01 ms (a MusicBrainz request costs 1100 ms). A cancelled run keeps the folders it looked up (the page says "Cancelled: N of M folders were looked up"), and running it again answers those from the cache.

## 2026-10-15#13 -- Create Notes: refresh old notes, only when you ask

- New: every note the engine writes is **stamped** with three plain front matter lines (Pluteus ignores unknown keys): `generator: mp3redactor <version>`, `note-format: 2` (`CURRENT_NOTE_FORMAT` in `core/notes_render.py`; the first released shapes are format 1 and have no key) and `body-sha` (a hash of the note as written, front matter included, so changing the body or just `status: draft` counts as an edit). Shared in `redactor_common` 2026-10-15-06 (`note_status()`, `replace_note()`), pinned here.
- New: the scan has `include_outdated` (default OFF). With it, a folder whose note is OURS and **outdated-untouched** (stamped, an older format, hash matches) or **legacy** (the first versions: no stamp, our `Draft.` footer) becomes an *update* proposal that carries the old text next to the new draft. **Edited** (hash differs), **foreign** and **current** notes are never listed, never touched ("N notes were left alone: edited by a person or not ours").
- New in the folder question: the checkbox **Also review notes made by an older version** (off every time, never remembered). On the review page an update has an **Update** badge, a **Before / after** tab (a coloured diff), a warning on first-version notes ("Made by the first versions: cannot tell whether you edited it"), is **never pre-ticked** (not even when confident; "Write all remaining confident" skips it) and the button says Update note. Updating asks first, replaces through `replace_note` (checked again just before: a note edited meanwhile is left alone) and sends the old note to the Recycle Bin: you can restore it from there. Recorded in the opt-in history like other writes.
- New on the command line: `notes --update` lists the outdated notes (a report; with `--write` it replaces ONLY the outdated-untouched ones); the first versions' notes are replaced only with the extra `--update-legacy`; the summary says how many were left alone and how many are already current.

## 2026-10-15#12 -- Every column header can be dragged

- Changed (house rule, 2026-10-15): the tables of the Create Notes review page (the list and the candidate table), the M4B chapter table, the M4B batch table and the audiobook look-up results no longer use Stretch / ResizeToContents header modes; every column is draggable, the last one fills the rest, the starting widths come from the contents (one wide column takes what is left, none starts wider than about half the table). The widths are set once per full rebuild, so a width you dragged is not undone by the next refill. Pinned `redactor_common` to 2026-10-15-05 (`make_columns_resizable`, `lint_resizable_headers`); `tests/test_headers_resizable.py` runs the lint over `gui/` and checks the real dialogs.

## 2026-10-15#11 -- Create Notes: much faster (artist notes first, no duplicate requests, a disk cache)

- **What to create** in the folder question of Tools > Create Notes: *Artist notes only (recommended, fast)* is now the DEFAULT, then *Artist and album notes (slower)* and *Everything, including genre folders*; your last choice is remembered. Artist-only makes **no album lookups at all** (no album targets are even built); the albums' tags and folder names are still read locally to verify the artist. The review page header says which kinds were looked up. After an artist-only run the page offers **Create the album notes for these artists too** (a Yes at the end of the run, or the button in the list view): it looks up only the albums of the artists whose notes were just written. The command line follows: `mp3redactor notes` without `--kind` now means `--kind artist`; `--kind album|both|genre|all` are unchanged. (Right-click > Create Notes for This Folder keeps asking for the artist and album of the selection.)
- **No request twice in a run.** Every URL is remembered for the run (a fresh engine per run, nothing leaks between runs): the repeated artist search / release fetch are gone, the artist's release groups are browsed ONCE (the albums and EPs for the matching are filtered from the full list the note needs), and an album's release list is read from the release-group lookup (`inc=releases+media`, checked on the live service) instead of a separate request (the separate list stays as the fallback when a reply has no releases; MusicBrainz lists at most 25 releases there, was up to 100).
  Measured on the Ultravox test tree (2 albums, 3 folders, live MusicBrainz and Wikipedia, no Discogs): before 16 requests / 11.8 s; now 13 requests / 8.9 s for artist and albums, 5 requests / 2.9 s for the artist note alone. In the fixture tests: artist note 4 MusicBrainz + 2 Wikipedia requests -> 3 + 2; artist and two albums 10 + 7 -> 8 + 7. The 1 request per 1.1 s MusicBrainz limit is kept.
- **Disk cache and resume.** The answers of MusicBrainz, Wikipedia and Discogs (lookups and searches only; the Discogs token is a header and is never part of a key or stored) are kept in `mp3redactor_notes_cache.sqlite` next to the settings file (never in a library folder): 30 days, one day for "not found" / empty results, errors and 503s never, at most 200 MB (least recently used goes first), safe from several threads, a damaged file is dropped silently. Repeating or resuming a run is answered from the cache: the same tree again took 0 requests and 0.1 s. On by default; Preferences > Create Notes has the switch and **Clear the notes lookup cache...**; it holds only public service answers and the names looked up. The review page banner and the command line end with "N request(s), M from the cache"; `notes --no-cache` asks everything again.

## 2026-10-15#10 -- Create Notes: alphabetical grouping folders get no note

- Changed: a folder that only groups artist folders alphabetically (`Bands\D\<Band>\<Album>`: a single letter or digit, `#`, a range like `A-C`, `A - F`, `0-9`, `Aa-Az`, or `Misc` / `Other` / `Others` / `Various` above artist folders; case and trailing punctuation ignored) is no longer taken for a genre. It gets **no note and no proposal** (before: an `about.md` proposal that looked `D` up on Wikipedia) and is counted in the summary ("skipped: alphabetical grouping"). A real genre folder (`Rock`) still gets its `about.md` proposal; a band called `D` that holds albums is still an artist folder; `Various Artists` as a collection keeps its rule. `Bands`, `Music`, `Artists` stay unnamed library roots as before.

## 2026-10-15#09 -- Create Notes: more sources work (Discogs, Wikipedia, the tags)

- New: a **Discogs album candidate can now be chosen** on the review page (it said "only MusicBrainz albums can"). The album note gets the tracklist (vinyl sides A1 / B2 are numbered 1..n, durations kept), label and catalogue number, country, released date, structured credits (producer, written by, musicians, sleeve design, photography; never Discogs' free-text release notes), genres and styles, a verified Wikipedia introduction and a "Facts from Discogs" credit. A Discogs master works too (its main release is used). Needs the Discogs token: without one the Discogs candidates do not exist and the page says "Discogs token not set: add it in Tools > API Keys...".
- New: a **Discogs artist** without a MusicBrainz match now gets its profile (markup cleaned), members, real name, "also known as", links and a **discography from Discogs** (releases where the artist is the main artist, grouped by format: Studio albums, EPs, Singles, Compilations, Remixes, the rest under Releases; masters carry no format in Discogs' list and sit under Releases). When MusicBrainz also has the artist, its verified discography is used and Discogs adds members / profile only.
- New: **Wikipedia-only fallback.** When neither MusicBrainz nor Discogs has the artist / album but Wikipedia has a verified article, it is offered as a candidate; picking it builds a thin draft (introduction, what the summary says, credit). The proposal stays "uncertain": never written in a batch unless `--include-uncertain`.
- New: **Create a minimal note from the tags** (button on the review page when nothing is written yet): an album note with title, year, artist and the tracklist read from the files; an artist note with the album folder names as plain `## Releases` lines (Pluteus can still show badges). Written as a draft whose footer says "Built from the file tags only, no online source". Never automatic, never in a batch.
- Changed: the messages on the review page say which source is missing instead of a dead end.

## 2026-10-15#08 -- Create Notes: the folder question is a short list

- Changed: **Tools > Create Notes...** asks "which folder?" as a list of radio buttons, each with its full path and a plain caption: the folder you opened, the artist / album of the selected files, one level up (also the other artists next to it), the folder you used last time and the Preferences library folder, plus "Another folder..." (opens the folder picker). The first useful one is ticked (the selected files' artist folder when files are selected, else the folder you opened) and **Continue** is the default button, so Enter just works. Before, with nothing selected there was only "Choose another folder..." and Cancel. The selection is still never used without Continue.
- **Include subfolders** is now in the dialog too, with a sentence saying what it does; it is the same setting as File > Include Subfolders and the toolbar box (they stay in step). The last chosen folder is remembered.

## 2026-10-15#07 -- Album notes no longer carry the present / missing comparison

- Removed: the `## In this folder` section (present / missing / extra tracks) of an album note. It was a copy of what the folder held on the day the note was written, which goes stale; Pluteus shows what is in a folder itself. The tracklist and credits stay. (The code is still there behind `INCLUDE_FOLDER_COMPARISON` in `core/notes_render.py`, off.)

## 2026-10-15#06 -- Notes: the full discography as plain lines, no links, no baked-in library state

- Changed (the contract is Pluteus' `docs/notes-format.md`, "Discographies"): the **artist note now lists the artist's FULL MusicBrainz discography** as plain `- Title (Year)` lines under `## Studio albums`, `## Live albums`, `## Compilations`, `## EPs`, `## Singles`, `## Remixes`, `## Soundtracks` and `## Releases` (anything else), sorted by year, release titles as MusicBrainz has them. Pluteus compares the lines with the folder names next to the note and shows live "in library" / "missing" badges. Demos, mixtapes, bootlegs, interviews, audiobooks and spoken word are left out (unless nothing else exists). One extra MusicBrainz request per artist (cached per run); the matching still uses only albums and EPs and the local folders.
- Removed from artist notes: the `## In this library` section, "(in this library)" marks, the loose-track count and every `[[wiki link]]`. Genre / collection notes (`about.md`) lose their `[[links]]` and the list of artists below them: just the Wikipedia introduction and the credit footer. Album notes have no wiki links either. The credit footer and the front matter `links:` stay.
- Two things are normalised in a release title, only because Pluteus' matcher needs it: a spaced dash ("Hits - Live") is written "Hits: Live" (it cuts everything after " - " off a list line but not off a folder name), and Markdown specials (`* _ [ ] < backticks`) are escaped. Unicode hyphens ("U-Vox" with U+2010) and apostrophes are kept: the matcher treats them as spaces on both sides.
- The album note's `## In this folder` (present / missing / extra) is kept for now, behind one switch: `INCLUDE_FOLDER_COMPARISON` in `core/notes_render.py`.

## 2026-10-15#05 -- Create Notes: scope, artist notes from a file selection, bulk

- Fixed: **Tools > Create Notes** no longer silently uses the selected files (a leftover selection of the previous artist won over the folder you meant). It always asks "Create notes for which folder?" first, starting at your last notes folder, the library root or the folder above the loaded files; the artist folder of the selected files is a one-click suggestion, **Choose another folder...** browses, and the question says whether Include Subfolders is on.
- Fixed: right-click **Create Notes for This Folder...** on a file now proposes the **artist note as well as the album note** (it only looked at the album folder). For each selected file: its album folder and the artist folder above it, by the engine's own level test (never a collection, genre folder or unclear level; "Disc N" folders and tracks directly in an artist folder are handled; the artist note reads the whole artist folder).
- New: **Tick best guesses** in the review list: ticks the uncertain matches that have a candidate and a clear level, rebuilt around the top candidate (progress dialog); still drafts, nothing is written until you click Write.
- New: `mp3redactor notes ... --write --include-uncertain` also writes the uncertain matches from the engine's best candidate (drafts; never over an existing note, never for nothing found or an unclear level; the report marks them `from_uncertain`).
- New: a "Creating notes for a whole library" recipe in ABOUT.md and the README. Regression tests: leftover selection, file selection, two runs in one process, best guesses, `--include-uncertain`.

## 2026-10-15#04 -- Tools > Create Notes: the review page

- New **Tools > Create Notes...** (no shortcut) and a right-click **Create Notes for This Folder...**: drafts the folder notes (`artist.md`, `album.md`, `about.md`) for the Pluteus media server. With files selected it works on their folders; with nothing selected it asks for a library, artist or album folder (remembered, and File > Include Subfolders is honoured).
- The lookups run on a worker thread under a **cancellable progress dialog** ("Looking up <folder> (3 of 12)..."). Cancel keeps what was looked up and opens the review of that. A missing Discogs token is said once in the review page (Tools > API Keys...); network trouble is one readable message, never a traceback.
- The **review page** has two views, chosen automatically and switchable with a link: **one at a time** (one artist folder or one album: Skip, Write note (Enter), Back, Write all remaining confident) and a **list** (several artist folders: ticks, filter "only uncertain or not found", Write N ticked notes). Each proposal shows the target path, a Confident / Uncertain / Nothing found badge with the engine's reasons, the rendered note (read-only preview and raw text) and its sources.
- Confident proposals are pre-ticked. **Uncertain and nothing-found ones cannot be ticked or written** until you pick one of the engine's candidates, or a level (artist, genre or collection, album) when the level is unclear; the proposal is then rebuilt through the engine (new `NotesEngine.rebuild`, which reuses the cached lookups) and says it was chosen by you.
- Nothing is written without a click on Write. A note is never overwritten (an existing note of any of the five names blocks the write and the page says which); a summary box lists written / skipped / uncertain left / blocked / errors. After writing, Open note and Show in folder. With the opt-in History on, writes are recorded as before (History stays off by default).
- Escape closes the page; it asks first only when ticked notes are still unwritten. The page remembers its size.
- New: `core/notes_review.py` (the rules, no Qt), `gui/notes_dialog.py`. Settings: `notes_last_folder`, `notes_dialog_size` (this computer only, not exported).

## 2026-10-15#03 -- Folder notes: the engine and `mp3redactor notes`

- New command line command **`mp3redactor notes PATH... [--kind artist|album|genre|both|all] [--write] [-n] [--no-discogs] [--show-drafts] [-R]`**: drafts the Markdown notes the Pluteus media server shows beside a folder (`artist.md`, `album.md`, and `about.md` for a genre or collection folder). A report by default; `--write` writes only the CONFIDENT matches (`status: draft`), never overwrites, never touches a folder that already has a note of any of the five names in any letter case. Uncertain and unmatched folders are listed with reasons, candidates and the levels they could be. No window yet (the review page comes later).
- Sources: MusicBrainz (facts, tracklist, label, structured credits), Wikipedia (the introduction: through MusicBrainz' link or its Wikidata item, else a verified search) and, with the saved Discogs token, Discogs (profile, members, credits). A candidate is only believed when the folder's own album titles are in ITS discography (so "Cristina" is not Cristina D'Avena), and an Album beats a Single of the same title.
- The notes reflect the folder: the artist note lists the albums really there, the album note compares the files with the tracklist (present, missing, extra). Levels come from the folder depth and the albums' tags (Soundtracks / Various Artists are collections, composer-or-performer folders are "unclear" and never written in a batch run).
- With the opt-in history on, each written note is recorded and can be undone (Recycle Bin, only while unchanged). History stays off by default.
- New modules: `core/notes_flow.py` (engine), `notes_local.py`, `notes_level.py`, `notes_match.py`, `notes_render.py`, `notes_musicbrainz.py`, `notes_discogs.py`, `wikipedia_lookup.py`.
- Requires redactor_common 2026-10-15-04.

## 2026-10-15#02 -- Include Subfolders checkbox on the toolbar

- An **Include Subfolders** checkbox on the toolbar next to Open Folder (the File menu item stays, both stay in step; one saved setting).
- Help > Changelog: text with angle brackets such as `<multiple values>` no longer garbles the entries below it (redactor_common 2026-10-15-02).
- Only one player window at a time: playing another file replaces the one playing.
- Requires redactor_common 2026-10-15-02.

## 2026-10-15#01 -- Play button in the side panel

- A large **Play** button under the cover in the side panel: the same as File > Play (Ctrl+P). It is enabled only while exactly one file is selected.

## 2026-10-14#09 -- Play

- **Play** is now a real Play button on the toolbar (next to Open Folder), plus **File > Play (Ctrl+P)** and a **Play** row in the right-click menu. It opens a small player window for the one selected file and starts playing at once; it replaces the "Preview" wording. Select exactly one file, otherwise the status bar says so. Double-clicking a row is unchanged.
- Fixed a crash when playing (a file path was handed to the player in the wrong form).
- Fixed a "Scanning for MP3 files..." box that could stay on screen forever when a scan took about 0.3 s or more (shared fix in redactor_common 2026-10-14-08).
- Requires redactor_common 2026-10-14-09.

## 2026-10-14#08 -- File > Preview

- **File > Preview... (Ctrl+P)** and a **Preview** row in the right-click menu: opens a small separate player window for the one selected file (play/pause, seek bar, volume) so you can check that it plays and the tail is intact without leaving the app. Read-only: the file is only opened for playback, nothing is written. Select exactly one file, otherwise the status bar says so. The main window stays usable while the preview is open.
- Requires redactor_common 2026-10-14-07.

## 2026-10-14#07 -- Small clean-ups after redactor_common 2026-10-14-06

- **Tools > MusicBrainz Database Setup**: the free-disk-space line is back inside the "Build from the MusicBrainz core dump" box, under the build options, where it was before the shared dialog was adopted.
- **Command line**: a folder or wildcard no longer picks up the app's own leftovers (a Redact backup such as `song.redact-orig.mp3`, a hidden `.mp3redactor-redact-*.mp3` scratch copy); a leftover named explicitly is still processed.
- Requires redactor_common 2026-10-14-06.

## 2026-10-14#06 -- More shared code: lookups, key prompt, command line, folder scans, settings dialogs

This app's own copies of code the Redactor family shared are gone; it now uses redactor_common's. Almost nothing changes for you:

- **Online lookups** (MusicBrainz, AcoustID, Discogs): the request pacing, the Discogs transport (size cap, the token never carried to another host on a redirect), the HTTP 429 handling and the token scrubbing are redactor_common's `lookup_client` (Throttle, make_default_fetch, status_errors, redact_text). Error messages are the same; an API key or token never appears in one.
- **"No Secure Storage Available"** (Tools > API Keys on a computer without a credential store): the shared question; it now also names macOS Keychain and the Linux Secret Service. Your remembered answer is applied at start-up as before.
- **Command line**: field names match a little more leniently: "album-artist", "Album Artist", "album_artist" and "albumartist" all work for `--fields`, `-s` and `--clear`. The parser itself is the shared one; options and messages are unchanged.
- **Open Folder / drops / Refresh List** skip the whole family's leftover files now, not only Redact's scratch copies: `*.redact-orig.mp3` backups, `.part` copies and other apps' hidden scratch files are never listed.
- **A folder with no MP3s but convertible audio**: the offer is the shared box (same title, "No MP3 Files", and the same question); its text now says "No MP3 files found, but N audio file(s) in other formats (FLAC, WAV) ..." and **Show Details** lists the files. Family leftovers are never offered for conversion.
- **Tools > MusicBrainz Database Setup**: the status line, free-space note, Browse (a Save dialog) and the build's confirm / progress / summary are the shared dialog's. The free-space line now sits under the status line, above the build options.
- **Tools > External Tools** and Preferences > Tools: the rows are the shared ones (same labels, "✓ found" / "✗ not found", Browse now also offers All files).
- Removed: `gui/secret_prompts.py`; the throttle classes in `core/musicbrainz_lookup.py` and `core/discogs_lookup.py` (and AcoustID's use of it); Discogs' own fetch and 429 wrapper; `resolve_field`/`parse_assignment` in `mp3cli/fields.py` (now `RESOLVER`); the body of `mp3cli/main.py`; `find_importable_files` in `core/mp3_converter.py`; the folder walk in `find_mp3_files` (kept as a thin wrapper); `resolve_start_directory`/`directory_for` in `core/settings.py`; the import coercers in `core/settings_adapter.py`; the MusicBrainz dialog's browse/status/free-space/build tail; `_ToolRow` in `gui/external_tools_dialog.py`.
- Requires redactor_common 2026-10-14-05.

## 2026-10-14#05 -- History follows renamed and moved files; Delete History uses the Recycle Bin; history in Export/Import Settings

- **A renamed or moved file keeps its history.** With history on, File > Rename File, Search and Replace on the filename, Rename / Export / Move (rename and move into folders), File > Undo Last Rename, Redact's rename and move steps, and the command line's `rename`, `move` and `redact` now take the file's history entries along, so Tools > History lists them under the file's current name and Restore Old Values finds it. A Redact entry is written at the name the file had when it was saved, then follows the rename or move. A copy (Export, `move --copy`) leaves the entries with the original. With history off nothing is written.
- **Preferences > History > Delete History...** is now the shared preferences action button (same label, same question) and sends the history file to the **Recycle Bin**; before, it deleted the file outright.
- **File > Export Settings / Import Settings** now carry the history on/off switch (section "Change history on/off", `[history] enabled`). A settings file without it leaves your current choice alone; importing one with it on starts recording on this computer only because you ticked that section in the import preview, whose label says so.
- Requires redactor_common 2026-10-14-04.

## 2026-10-14#04 -- Tools > History: undo a Save after the app was closed (opt-in)

- **Opt-in, off by default**: nothing is recorded, and no history file is created, until you turn on **Tools > Preferences > History > "Keep a history of tag changes"** (or answer yes to the question Tools > History asks while it is off). The page says what is kept, how much and where, and has a **Delete History...** button. The command line follows the same setting. With history off but an older history file present, Tools > History opens it as "History (recording is off)": you can still restore, and nothing new is written.
- Once on, **Tools > History** lists every tag change the app wrote to a file, newest first: plain Save and Save All, Redact, the command line's `set`, and restores. Pick one to see the old and new value of each changed field; **Restore Old Values** writes the old values back (through the normal save path, then reads the file back to check) and is recorded in the history too. Loaded files that were restored are re-read when the window closes.
- The history is `mp3redactor_journal.jsonl` next to the settings file; it keeps the newest 50,000 changes, none older than 90 days. Covers are not kept in it (only that a cover changed); replaced or converted files are in the Recycle Bin as before. Scan stamps, BPM, key and loudness are not recorded.
- A save that changes nothing records nothing. If the history cannot be written (full disk, read-only folder) saving goes on and the status bar (or the command line's stderr) says so once.
- Requires redactor_common 2026-10-14-03.

## 2026-10-14#03 -- Filter List; Number Tracks is an Auto-Number preset; menu wording

- **Edit > Filter List (Ctrl+F)**: type a text to show only the files whose Filename, Title, Artist, Album or Path contains it (case-insensitive); an empty text shows every file again. The status bar says "Showing N of M files (filter: text)". Hidden files are never a target: selected rows the filter hides are deselected, and Select All reaches only what is shown. The filter stays through edits, sorting and Refresh List; Clear List or opening new files clears it.
- **Metadata > Number Tracks is gone**: Edit > Auto-Number now has a **Preset** choice, and its "Number Tracks" preset numbers Track 1..N in table order with no padding, exactly as Number Tracks did (you can still change the start before applying). The right-click menu's Organize > Number Tracks is now Organize > Auto-Number.
- **Ctrl+S no longer saves**: Save All is Ctrl+Shift+A only, the family shortcut.
- **Tools > MusicBrainz Database Setup** is the new name of Tools > MusicBrainz Database (Metadata > Look Up > MusicBrainz (Local Database) is unchanged).
- Messages and the Import and Convert dialog title now use the menus' own words ("Open some files first.", "Import and Convert").

## 2026-10-14#02 -- Shared progress helper

- The counted worker-thread progress dialog (Import and Convert, the Analyze checks, the M4B build) is now redactor_common's `run_work_with_progress`; this app's own copy is gone. No behaviour change.
- Requires redactor_common 2026-10-14-01.

## 2026-10-14#01 -- Redact no longer freezes the window on a slow file

- Redact now runs each file on a worker thread (redactor_common 2026-10-13-06): the window keeps painting and Cancel stays clickable while a repair, a lookup or a big save is running. Before, the window could freeze for the whole length of one slow file and the Cancel click was only seen between files.
- Requires redactor_common 2026-10-13-06.

## 2026-10-13#06 -- Help > About shows a real About page; README menus match the app

- **Help > About** now shows ABOUT.md: what the app does, how to open files (Open Files / Open Folder, File > Include Subfolders, dropping files, a folder on the command line) and the full command-line reference. It used to show the developer README.
- The README's menu and shortcut table now matches the real menus (it still named the old Operations / Import / Settings menus and wrong shortcuts), documents the Redact steps and their defaults, and no longer says duplicate detection is unbuilt (Analyze > Find Duplicates ships).

## 2026-10-13#05 -- The window stays alive during conversions and checks; fewer boxes to click away; open a folder from the command line or by dropping it

- **Import and Convert, the Analyze checks and Create M4B Audiobook run in the background** under a progress dialog with a working Cancel. Before, one long ffmpeg conversion, a key or loudness pass over a long track, an mp3val run or an M4B join froze the window until it finished, and Cancel could not even be clicked. Cancel now also stops the conversion that is running (nothing half-written is left); the checks stop after the files in progress.
- **Routine results go to the status bar** instead of a box you have to click away: Refresh List ("Found N new file(s)..."), a finished import ("Converted and loaded N file(s)"), Cover > Set from Folder Image. Boxes stay for errors and questions.
- **Actions that did nothing now say why** in the status bar: Rename File (F2) with no file or several selected, Remove Cover / Export Cover when no selected file has a cover, a MusicBrainz or Discogs lookup with nothing to apply, Refresh List with nothing loaded, a cancelled load ("Loading cancelled: 3 of 120 file(s) loaded").
- **`mp3redactor.exe D:\Music` opens that folder** (or file) at start, like File > Open Folder, following File > Include Subfolders. A path that does not exist is named in the status bar. Before, the argument was ignored.
- **Drag and drop**: files and folders dropped on the window are opened (a folder of FLAC/WAV gets the usual offer to convert). Before, dropping did nothing.
- **Redact, Integrity step**: its description and the Redact results header now say that "Fix problems" is off by default, that a fix leaves mp3val's backup beside the file as `<name>.mp3.bak` (unless Tools > Preferences > Fixing deletes them), and that leftover `.bak` / `.redact-orig.mp3` files are plain copies you can delete in Explorer.
- Requires redactor_common 2026-10-13-05 (the menu check now refuses Ctrl+Alt shortcuts, which AltGr types on European keyboards).

## 2026-10-13#04 -- Review fixes: Analyze no longer blocks Redact, integrity fix opt-in, honest Redact note

- **A scan stamp is not an edit** (A14): after Analyze (integrity, deep check, BPM...) a file is still "unsaved" because its stamp waits for Save, but Redact no longer skips it for "unsaved edits"; only real tag edits do. The row still shows the pending stamp.
- **Integrity check** (A14): "Fix problems" (mp3val -f) is now OFF by default in the Redact recipe; the check itself stays on. A file whose stamp already says OK and is still OK is no longer rewritten (and its original no longer sent to the Recycle Bin) on every Redact run.
- **Redact results note** (A12): says what really happened: the original went to the Recycle Bin, or, where the bin is not available (network share, removable drive), was kept beside the file as `<name>.redact-orig.mp3` and named in the notes. redactor_common now refuses the Recycle Bin on such drives instead of letting the shell delete permanently.
- **Lyrics dialog** (A15e): the LRCLIB search runs off the GUI thread under a cancellable busy dialog.
- **Discogs dialog** (A15a): uses redactor_common's public row/detail API instead of four private members.
- Requires redactor_common 2026-10-13-04.

## 2026-10-13#03 -- Shared Include Subfolders item; folder scans show progress

- **File > Include Subfolders** is now redactor_common's shared menu item (the same item and mnemonic in every Redactor app); the setting is unchanged and now also applies to Refresh List, which re-scans loaded folders including subfolders when it is ticked.
- The folder walks (Load Folder, the "convert FLAC/WAV..." offer, Refresh List) run in the background under a progress dialog; before, the window could look frozen on a big or networked library and the dialog never repainted.
- Requires redactor_common 2026-10-13-02.

## 2026-10-13#02 -- File > Include Subfolders

- New checkable **File > Include Subfolders** (on by default, remembered): Load Folder, a dropped folder and the offer to convert a folder with no `.mp3` search the subfolders only when it is ticked. Untick it to load just the folder itself.

## 2026-10-13#01 -- Opening a folder of FLAC (or WAV, OGG, M4A...) offers to convert it

- Load Folder / Load Files on a selection with no `.mp3` used to say only "No .mp3 files found". When the folder (and its subfolders) holds audio files the app can convert, it now says how many and which kinds, and offers to convert them to MP3 beside the originals (which are kept) and load the new files; the same bitrate question as File > Import & Convert follows. A folder with nothing convertible gives the old message.

## 2026-10-12#06 -- Redact: Discogs as a cover source, new Fetch lyrics step; Metadata > Cover > Get from MusicBrainz / Discogs; Discogs lookup saves the cover; track "9/10" no longer renames to "910"; MusicBrainz lookup crash fixed

- **Rename / Export, Redact's rename step and the `rename` / `move` commands**: a track or disc tag of the form "9/10" (number/total) now gives just "9" in the filename. The "/" used to be dropped, so the file became "910".
- **New: Metadata > Cover > Get from MusicBrainz... and Get from Discogs...** (also in the right-click Cover menu): the same album lookup, but only the found cover is saved to the matched files, no tags are touched. One Undo step.
- **Look Up via Discogs can now save the cover**: a new **Save Cover** button (on by default) embeds the found cover in the matched files of every ticked album when you press Apply (a JPEG or PNG; it replaces a cover the file already has, and File > Undo covers it). Before, the cover was shown but never saved. If the first image address Discogs gives fails, the other sizes of the same image are tried.
- **Redact's "Add missing cover art" step also asks Discogs**: after the folder image and the Cover Art Archive, the cover of the Discogs release found for the folder is used (needs a Discogs token; JPEG/PNG only; same confidence rules as the Discogs tag step). A new option "Ask Discogs" turns it off.
- **Redact has a new step, Fetch lyrics** (after Add missing cover art): looks the song up on LRCLIB and embeds the lyrics, only for a result that matches the file's artist and title. An existing lyrics tag is kept unless "Replace existing lyrics" is ticked.
- **Tools > External Tools** now has download links for fpcalc (Chromaprint), keyfinder-cli, ffmpeg and mp3val, and the MusicBrainz lookup tip says where fpcalc comes from.
- **Look Up on MusicBrainz** no longer fails with `'NoneType' object has no attribute 'casefold'` when MusicBrainz sends a release with no status (or no date, country or title).

## 2026-10-10#01 -- M4B: chapter marks, nothing overwritten; command line second review fixes

- **M4B chapter marks drifted** by about 35-45 ms per chapter (so a book of 100 chapters was several seconds off by the end): they were laid out from each piece's container duration, but the join keeps every AAC frame. They now follow the real length of each piece.
- **Nothing is overwritten for good** (window and command line): an older audiobook, `metadata.opf` or cover image that a build replaces goes to the Recycle Bin first (the command line also has `--trash-dir`). If it cannot, the old audiobook is kept beside the new one as `<Title> (previous).m4b`.
- Cancel now stops the running ffmpeg at once instead of waiting for the current encode or join; a failed or cancelled build leaves no empty author / series folders; an old `.m4b-build-*` folder from a crash is swept; the series / publisher / language tags are added to a copy that replaces the audiobook only when it reads back, so a failed save cannot leave a damaged file; an output folder that cannot be made is an error message, not a crash; a cover that is not a JPEG or PNG (a GIF or WebP) is left out with a note instead of failing the build.
- Two books that would be written to the same file (same author and title in the library layout) no longer replace each other: the second is skipped, in the window and on the command line. `m4b --sidecar --into` for several books is refused (they would share one `metadata.opf`).
- Look Up: an answer from Audible or Open Library with an unexpected shape (a `null` author list, a string runtime, an answer cut short) gives matches or a clear error instead of a crash. On the command line `m4b --lookup` now fills in only what is missing (never the files' own title, author or cover; the series and its number together; a cover only if the files have none), reports what it filled in `match.filled`, and puts a source that failed or a weak match into the row's `notes`; `--min-score` must be 0 to 4.
- `set` refuses control characters, non-ASCII digits and line breaks (except in `comment`), stores a language in lower case and checks `itunesadvisory` (0, 1 or 2). `rename` / `move` take their zero-pad and ASCII defaults from the app's saved Rename choices, refuse an unknown `%token%` and skip a file the pattern reads nothing for. Redact and `--trash-original` retry a Recycle Bin move a virus scanner blocks for a moment; a `--recipe` file that is not a recipe is refused.
- Requires redactor_common 2026-10-10-01.

## 2026-10-09#06 -- Command line: review fixes

- There is no undo for the command line: renames, moves and Redact run from it are no longer recorded in the app's rename log (File > Undo Last Rename does not see them). Preview with `--dry-run`; nothing is overwritten and nothing is deleted for good.
- A name containing `[` or `]` is taken literally (it was read as a wildcard, so `Book [2019].cbz` could select other files), a wildcard's matches are filtered by extension like a folder's files, and a folder inside a folder that is a link or junction is not followed (a file was listed twice, and a loop was walked until the path got too long).
- A change of letter case alone (`song` to `Song`) is now a rename on Windows too; a rename or a sidecar rename never replaces an existing file.
- `--json` / `--output` always leave ONE valid, ASCII-only document: if the command fails or is interrupted after it started it still holds what was done so far and an `error` entry (before, the output file was empty). The document also lists the `errors` printed on stderr.
- `--threshold` accepts `0.9`, `90` and `90%`, and refuses an ambiguous `1.5` instead of guessing. A file name with a character such as a superscript two no longer crashes the command.
- Requires redactor_common 2026-10-09-08.

## 2026-10-09#05 -- Command line

- The one exe is now also a command line: `mp3redactor info`, `set`, `rename`, `move`, `convert`, `redact`, `analyze` and `m4b` run the command and never open the window; with no command, or a file to open, the window starts as before. The same code as the window, the same settings and saved Redact recipe; `--dry-run` previews the commands that change files, `--json` prints one JSON document, `--output FILE` writes the result to a file for scripts, and the exit code says whether files failed (see the README's Command line section, which documents every option).
- `analyze` runs the Analyze menu's checks (integrity, deep decode, BPM, key, loudness) and exits 1 when a file has a problem; `--save` writes the results into the tags. `m4b` makes one audiobook per folder, with the library layout, the Audiobookshelf sidecar and an Audible lookup (`--lookup`) that is only used for a confident match.
- Nothing is overwritten and nothing is deleted for good: names that are taken get numbers, an existing `.mp3` or `.m4b` is skipped, originals go to the Recycle Bin (or `--trash-dir`), and renames and moves are recorded for File > Undo Last Rename. A file the pattern has no name for is skipped instead of being called "untitled".
- Requires redactor_common 2026-10-09-05.

## 2026-10-09#04 -- Create M4B Audiobook: Look Up

- New **Look Up...** button in the audiobook dialogs (**Look Up Selected...** in the several-folders list). It searches Audible's public catalog by title and author (no page scraping; the same search Audiobookshelf uses), and Open Library as well when Audible finds little. Results are ranked by title, author and how close the running time is to your files, so the right edition (not the abridged one) comes first. Picking one fills in the title, author, **narrator**, **series and its number**, publisher, year, language, **description** and, if ticked, the **cover**; a field the result has nothing for keeps what you had.
- The description now goes into the audiobook's tags and the metadata.opf. The Audible store (.com, .co.uk, .de, ...) is a choice in the lookup window and remembered.

## 2026-10-09#03 -- Audiobooks: one per folder, Audiobookshelf conventions

- **Create M4B Audiobook** with files from several folders now makes one audiobook per folder (a folder of chapter files is one book). A new list shows each book's title, author, series and number, filled from the folder's tags, to check or correct, plus the quality, where the audiobooks go and the sidecar option. An audiobook that already exists is skipped, never replaced.
- Where they go: beside the MP3 files, or in a library folder laid out the way Audiobookshelf documents it, `Author / Series / Title / Title.m4b` (or `Author / Title /...` without a series), a folder of its own per book.
- New tick box **Also write metadata.opf and a cover image beside the audiobook** (both dialogs, remembered): the OPF follows Audiobookshelf's documented format (author, narrator, publisher, date, language, genre, series and series number) so the library app picks the details up straight away.
- The audiobook's own tags follow Audiobookshelf's tag map too: artist/album artist = author, composer = narrator, plus series, series-part, publisher and language. The single-book dialog has fields for series, series number and publisher.

## 2026-10-09#02 -- Create M4B Audiobook

- New **File > Create M4B Audiobook...**: the selected MP3 files (all loaded files when none is selected) become one chaptered .m4b, one chapter per file, in disc / track / file-name order. The dialog sets the title, author, narrator, year and genre (filled from the first file), the cover (the first file's picture, a cover or folder image beside it, or any image), the quality (32-128 kbps AAC, 64 by default, remembered) and where to save it, and lists the chapters with editable titles and Move Up / Move Down.
- The MP3s are re-encoded to AAC (the format audiobook players expect), several at a time, to one sample rate so they can be joined; chapter marks come from the real length of each encoded piece. The result replaces the destination only when it is complete; a failure or Cancel leaves nothing behind, and the original MP3s are never touched.
- Uses the ffmpeg and ffprobe already used for the other analysis tools.

## 2026-10-09#01 -- Shared library update

- Updates the shared redactor_common library to 2026-10-08-02: the Recycle Bin move now accepts extended-length and mixed-slash paths (it failed with "[Errno 3] path not found" although the file existed), and error messages can be wrapped to fit a dialog.

## 2026-10-06#01 -- Shared library update

- No change to how the app works. Updates the shared redactor_common library to 2026-10-05-01 so all four Redactor apps ship the same version.

## 2026-10-04#01 -- Refresh drops files that are gone

- Refresh List (F5) now shows only the files that are still on disk: a file that was deleted or moved since it was loaded is removed from the list instead of staying as an error row. New files in the loaded folders are still picked up.

## 2026-10-01#10 -- Preferences moves to the shared Preferences dialog

- **Tools > Preferences now uses the family's shared Preferences dialog** (same layout and OK / Cancel / Apply / Reset to Defaults as the other Redactors). Pages: **Filenames** (ASCII-safe filenames, zero-pad numbers and width, Auto-Numbering padding -- these were previously only remembered from the Rename and Auto-Numbering dialogs and could not be edited here), **Library** (library folder), **Fixing** (delete .bak backups after a successful fix) and **Tools** (the same locate-tools rows as Tools > External Tools). Your stored settings are read and written exactly as before.
- Requires redactor_common 2026-10-01-06 (the shared Preferences framework).

## 2026-10-01#09 -- Analyze > Find Duplicates

- **New: Analyze > Find Duplicates...** (also in the Ctrl+K command palette). It compares **all loaded files**, not just the selection, and opens a review window listing groups of possible duplicates: identical audio (tags ignored), the same MusicBrainz recording, or the same artist, title and length. Each group shows how strong the match is and **why** it matched, e.g. "same track on different albums -- probably a compilation or another release". Duplicates are not errors in a music library (compilations, live and remastered versions are normal), so **nothing is selected or changed for you**.
- In the review window you can Reveal in Folder, Open, **Select These in the List** (the rows are selected in the main window), mark a group **Not Duplicates** (remembered across runs in `mp3redactor_duplicates_dismissed.json` next to the settings, even after a rename or retag; it comes back if a third copy appears), or move chosen files to the Recycle Bin after a confirmation (one file of each group must stay). A file with unsaved edits is never moved to the Recycle Bin: it is listed with a message and left alone. Files moved to the Recycle Bin leave the list.
- The "Not Duplicates" file is not part of Export/Import Settings.

## 2026-10-01#08 -- Groundwork for Find Duplicates (audio identity and tag matching)

- The matching engine behind the coming **Analyze > Find Duplicates** (no menu entry yet): it finds loaded files with identical audio (the audio is compared with all tags ignored, so retagging a file never changes it; a file whose ID3v2/ID3v1/APE tag was edited still matches its untagged twin), files carrying the same MusicBrainz recording, and files with the same artist, title and length (within 2 s). Live, remix, remaster, acoustic, demo, instrumental, edit, radio, extended and mono versions are never mixed up with the original, and "feat." guests and a leading "The" are ignored. Same track on different albums is only a weak match ("probably a compilation or another release"). Nothing is changed or deleted by it.
- Requires redactor_common 2026-10-01-05 (the shared Find Duplicates review dialog).

## 2026-10-01#07 -- Detect BPM decodes MP3 through ffmpeg when aubio can't

- **Detect BPM now works on Linux.** aubio's Linux build can't open MP3 files ("could not find RIFF header"), so BPM detection failed for every MP3 there. When aubio can't open or read a file directly, the app now has ffmpeg decode it once to a temporary mono WAV (at most the first 10 minutes, in the system temp folder, always removed afterwards) and runs aubio on that. aubio still reads the file directly first, so Windows behaviour and speed are unchanged. Without ffmpeg, or if ffmpeg fails, the result is a TOOL ERROR saying "BPM needs ffmpeg to decode this file". "Not enough beats" is still a normal result and is not retried.

## 2026-10-01#06 -- A failed lyrics fetch no longer wipes existing lyrics

- **Fixed a data-loss bug:** when Metadata > Look Up > Lyrics found nothing (or the search failed, e.g. offline) for a file that already had lyrics, the file's lyrics were blanked in memory, and the next Save of that file deleted its lyrics tag. Now only a successful fetch replaces lyrics; "not found" and search failures leave the existing text and the file's changed-state alone (the result is still shown in the cell's tooltip). Clearing the lyrics yourself in Edit Lyrics still removes them.

## 2026-10-01#05 -- Locked-file retry now uses the shared helper

- The "file briefly locked by antivirus or the indexer" retry behind Save, Redact, the converter and the settings file now comes from redactor_common instead of an app-local copy. Same 6 attempts and the same rule (only lock errors are retried, anything else fails at once with the last error unchanged), but the pauses between attempts now grow (0.15 s, 0.21 s, 0.29 s ... about 1.6 s in all) instead of staying constant, and the "locked by another program" hint text is the shared wording.
- Test-only: the lock-retry tests assert the behaviour (which errors are retried, how many attempts, the hint) rather than the old constant pauses.

## 2026-10-01#04 -- Search and Replace can rename files

- **Edit > Search and Replace now has a Filename column**, like the other Redactor apps. Pick Filename, type what to find and what to put instead (plain text or a regular expression), and the preview lists every old and new name. The extension is never searched or changed.
- **Applying renames the files on disk right away** (with a progress dialog you can cancel). A new name that is already taken, by a file in the folder or by another file in the same batch, gets a number ("Name (2).mp3") instead of overwriting anything; a name Windows would reject is listed and that file left alone; files that could not be read are skipped and mentioned. Like every rename it is not on the Undo stack, but **File > Undo Last Rename** takes it back.
- A file with unsaved edits can be renamed: the edits stay, and its next Save writes to the new name.

## 2026-10-01#03 -- TOOL ERROR for BPM, key, loudness, format probe and lyrics

- **A failing tool is no longer reported as a finding about the file.** Detect BPM, Detect Key, Measure Loudness (and the deep check's format probe and the lyrics fetch) now tell a tool failure (timeout, could not start, unreadable output, a crash with no result, the network being down) apart from a real verdict. A failure shows as an orange **TOOL ERROR** in the BPM, Key, Loudness or Lyrics cell, with the reason in the tooltip, exactly like the integrity columns already did. Real verdicts are unchanged: "no tempo found" and "no lyrics found" stay as they were, and silence still counts as OK with no key.
- **A TOOL ERROR never touches the file.** It is never written to a tag and never marks the file as changed; the value the file already had stays in memory, so a later Save keeps the existing BPM, key, loudness and lyrics tags as they were.
- **Redact:** the BPM, key and loudness steps report a TOOL ERROR as a failed step for that file and write nothing; a genuine "BPM not detected" is still just a note.

## 2026-10-01#02 -- Look up albums in the offline MusicBrainz database; Redact uses it first

- **New: Metadata > Look Up > MusicBrainz (Local Database)...** (also in the right-click Look Up menu). The same review dialog as Look Up via MusicBrainz -- one album per folder, Other Matches for other editions, a Search Query form -- answered instantly from the database you built in Tools > MusicBrainz Database, with no network and no one-request-a-second wait. Without a database it offers to open that dialog.
- **How it finds the album:** by the files' own MusicBrainz Album Id tag (the exact release), by barcode (type one into Album), by recording ids (a file's MusicBrainz Track Id tag, or AcoustID fingerprint hits -- AcoustID itself still needs the network and is simply skipped when offline), then by artist and album text (words in any order, "&" = "and", accents and punctuation ignored; "Beatles, The" and "The Beatles" are the same artist; a "Various Artists" folder is searched by album alone). Files are paired with tracks by number, title and length, exactly as online; multi-disc releases get their disc number, and vinyl sides (A1, B2...) are numbered down each disc as MusicBrainz does.
- **Fills** title, artist (each track's own credit on compilations), album artist, album, track, disc, year, MusicBrainz ids, and, new here, **Publisher (the label), Catalog Number and Release Country**. No genre and no cover: MusicBrainz tags are not part of the CC0 data, and the Cover Art Archive is online (use Set from Folder Image, or Redact's cover step).
- **Redact's "Fill missing tags (MusicBrainz / AcoustID)" step asks the local database FIRST** when one is set up, and asks online MusicBrainz and AcoustID only for what is still missing; with the network down it uses the local answer as it is (a note says AcoustID or MusicBrainz was skipped). It still fills EMPTY tags only and never overwrites (unless its option says so). Confidence: the file's own MusicBrainz Album Id naming the release is 97%; its own recording id tag on the track 95%; an AcoustID hit keeps AcoustID's score; a match by tags is title/length/track number scaled by how far album and artist agree, and reaches the default 90% only when artist and album are exact and the release has as many tracks as the folder has files (otherwise at most 85%, listed under Needs review). A single track with no album is found by title only when the database was built with the track search index, at most 80%. A configured database that can't be opened is a note, and the step carries on online. With no database set up nothing changes.
- Not yet checked against a real dump: the tests use small synthetic databases only.

## 2026-10-01#01 -- Build an offline MusicBrainz database (Tools > MusicBrainz Database)

- **New: Tools > MusicBrainz Database...** builds a compact offline database from MusicBrainz's core data dump, for the offline lookup that follows in the next release. You download `mbdump.tar.bz2` yourself from musicbrainz.org/doc/MusicBrainz_Database/Download (about 7 GB; the app never downloads it and does not need it unpacked), pick it in the dialog and click Build Database. The build streams the archive without unpacking it, shows progress, can be cancelled at any time, and replaces an existing database only once the new one is complete. It checks the dump's schema number first and says clearly if the dump is of a different layout than the app knows.
- **What is kept** (all choosable): official releases only (on), release types (Album, EP, Single, Compilation, Soundtrack and Live on; Broadcast, Other and the spoken-word and similar types off), skip undated releases (off), track titles (on; needed to match files to tracks) and an optional track search index (off; much bigger). Releases carry the artist credit with its join phrases ("Paul McCartney & Wings"), the earliest release date and country, label, catalogue number, barcode and format ("2×Vinyl"); a prebuilt full-text index makes searching by artist and album instant.
- **Licence:** only MusicBrainz's core data (CC0, public domain) is read. The derived data (tags and genres, ratings, annotations) is not CC0 and is never used, so there is no genre.
- The dialog shows the free space on the database's drive and warns if it is probably too little (a default build needs roughly 12 GB while it runs). The database and dump paths are saved in the settings and, because they belong to this computer, are exported only in the "this computer only" section of Export Settings and imported only if the file exists.
- Adopt redactor_common 2026-10-01-02 (dump readers for tar archives and PostgreSQL COPY files, the MusicBrainz table layout).
- Not yet checked against a real dump: the table layout comes from MusicBrainz's published schema and the tests use small synthetic archives only.

## 2026-09-30#21 -- Adopt redactor_common 2026-09-30-15

- Adopt redactor_common 2026-09-30-15: Redact saves retry briefly when Windows antivirus/indexer briefly locks a file (the shared rename/commit helpers now retry too).

## 2026-09-30#20 -- Saving survives a briefly locked file

- **Save and Redact no longer fail when Windows holds a file for a moment** (a virus scanner checking the fresh temporary copy, the search indexer). Copying the working file, opening it, writing the tags and swapping it in are retried a few times (6 attempts, 0.15 s apart) when the failure is a file-lock error. Other errors still fail at once, the original is untouched and the temporary copy removed, and if the lock never clears the message now says the file is locked by another program.
- The same retry protects the converter's final rename and the settings file write.
- Test-only: new tests for transient and permanent locks.

## 2026-09-30#19 -- Redact: fill missing tags from Discogs

- **New Redact step "Fill missing tags (Discogs)"**, right after the MusicBrainz / AcoustID step. It finds the file's album on Discogs (by its tags, which the MusicBrainz step may just have filled, or the folder name) and fills tags that are EMPTY only: title, artist, album artist, album, track, year, genre (Discogs genres plus styles; an option turns the styles off), label, catalogue number and country. Existing values are never replaced.
- **How sure it is:** 93% (applied at the default 90% threshold) only when the artist and album match exactly, the Discogs release has as many tracks as the folder has files, and one release clearly fits best. An exact artist and album with a different track count, or several equally good pressings, is 70%; a looser match is 60% at most; a file whose own title doesn't resemble its paired track is capped at 60% too. Below the threshold the match is listed under Needs review and nothing is written.
- **Needs a Discogs token** (Tools > API Keys). The step is on by default only when a token is stored; with none it is skipped with a note saying how to set one (not a failure). Offline is a note too. Discogs is asked about once a second, release details are fetched once per run, and if Discogs answers HTTP 429 ("too many requests") the step is skipped for the rest of the run.
- Test-only: the key-detection cancel test no longer depends on thread timing.

## 2026-09-30#18 -- Look Up via Discogs, and Tools > API Keys

- **New: Metadata > Look Up > Discogs...** (also in the right-click Look Up menu). Like the MusicBrainz lookup it finds the release each selected folder belongs to (by Artist + Album + Year from the tags, or an "Artist - Album (Year)" folder name), shows the release's cover next to your own, lists other pressings under Other Matches (label, catalogue number, year, country) and lets you correct the search and run it again. Apply is review-only: anything that would overwrite a different value goes through the per-field overwrite review first, and changes are written on Save. Files are paired with tracks by track number, then by title; vinyl positions (A1, B2...) are numbered down the release, "1-3", "2.4" and "CD1-5" carry the disc. Discogs' "Artist (2)" disambiguation numbers are dropped and "Various" becomes "Various Artists". "Add Styles to Genre" (on) writes genres then styles ("Rock; Prog Rock").
- **New fields: Publisher (the label), Catalog Number and Release Country**, read and written like any other tag (TPUB, TXXX:CATALOGNUMBER and TXXX:MusicBrainz Album Release Country, as Picard writes them) and hidden in the table until you show them (Tools > Columns).
- **New: Tools > API Keys...** holds your Discogs token (create one at discogs.com under Settings > Developers). It is stored in your computer's secure credential store (Windows Credential Manager), never in the settings file or in a log; a `DISCOGS_TOKEN` environment variable also works. Without a secure store you are asked once whether an unencrypted file may be used instead. Look Up via Discogs opens this dialog first if no token is set.
- Discogs is asked at most about once a second; on HTTP 429 ("too many requests") the lookup stops with a clear message instead of asking again. Shown data carries a "Data from Discogs" note.
- Fixed: pressing OK in Tools > Preferences reset every other preference (Redact recipe, patterns, columns, tool paths) to its default; it now changes only what that dialog edits.

## 2026-09-30#17 -- Export / Import Settings

- **File > Export Settings... and Import Settings... now work.** One file, `mp3redactor-settings.json`, carries your preferences to a fresh install or another computer. Import shows what would change, per section, and applies nothing until you confirm.
- **Ticked by default (portable):** Redact recipe; rename, move and path patterns (history and saved); column layout, visibility and order; field defaults (ASCII filenames, zero-padding, numbering, backup handling); custom genres and languages.
- **Unticked, opt-in, marked "this computer only":** external tool paths (mp3val, ffmpeg, ffprobe, keyfinder, fpcalc) and the last-used folder and library root. After an import you are offered the External Tools dialog to re-detect tools.
- **Secrets are never included** (this app stores none today; any secret-looking setting is dropped on export and import). Files from another Redactor app are rejected; unknown entries in a file are ignored.
- Column changes apply immediately; everything else is used the next time it is needed. Zoom, panel visibility and window size are not saved by this app, so they are not part of the file.

## 2026-09-30#16 -- Ctrl+S saves everything again

- **Ctrl+S saves ALL changed files again**, as it always did, and as in the other Redactor tools. This reverses the note in #13 ("Save now saves the selected files"): there is no selected-only Save any more. The single **File > Save All** (toolbar button "Save All") has Ctrl+Shift+A as its main key and Ctrl+S as a secondary key for one release (after that, Ctrl+Shift+A only).
- The toolbar has one save button instead of Save and Save All.

## 2026-09-30#15 -- Shortcut check after the menu move

- Audited every keyboard shortcut against the family standard: **none of this app's existing keys had to change** (Ctrl+O, Ctrl+Shift+O, Ctrl+S, F2, Ctrl+E, Ctrl+I, F5 / Ctrl+R, Ctrl+Z / Ctrl+Y, Ctrl+Shift+E, Ctrl++ / Ctrl+-), so no old-key aliases are needed. New standard keys: Save All Ctrl+Shift+A, Remove from List Delete, Search and Replace Ctrl+H, Apply Ctrl+Return, Reset Zoom Ctrl+0, Preferences Ctrl+, , Command Palette Ctrl+K.
- **F1 no longer opens About** (F1 is reserved for Help contents); About is reached from the Help menu.
- Tests now pin the shortcut table.

## 2026-09-30#14 -- Command palette

- **New: Ctrl+K opens a command palette** (also View > Command Palette). Type part of any menu command's name to find and run it without hunting through the menus; greyed commands are listed but cannot be run. The menu layout is also now checked automatically against the family's standard skeleton (labels, letters, shortcuts).

## 2026-09-30#13 -- New menu layout (family skeleton)

The menus now follow the same layout as the other Redactor tools: **File, Edit, View, Metadata, Analyze, Tools, Help**. Only the menus move in this release; every keyboard shortcut is unchanged (shortcut fixes follow in a later release, with the old keys kept for a while).

- **Where things went:** Load Files / Load Folder are now **Open Files / Open Folder**. Import > Parse Filename and Look Up via MusicBrainz are under **Metadata**; Fetch Lyrics is **Metadata > Look Up > Lyrics**; Edit Lyrics, Number Tracks and Cover are under Metadata too. The integrity check, Fix, Deep Check, BPM, Key and Loudness are under **Analyze** (the "for Selected Files" wording is gone; they still act on the selection). Undo, Redo, Apply, Redact, Edit Redact Recipe and Auto-Number are under **Edit**. Refresh List moved to **View**. Import & Convert is **File > Import and Convert**; Rename / Export Files is **Rename / Export / Move**. Everything from Settings is under **Tools**: Preferences, External Tools (was Locate External Tools), Columns, Genres, Languages. Help: Changelog, Credits, About.
- **New entries:** File > **Remove from List** (Delete key, asks first if a removed file has unsaved changes) and **Clear List**; Edit > **Search and Replace** (Ctrl+H) and **Change Case** on the selected files (in memory, Undo reverts, Save writes); **Save All** (Ctrl+Shift+A); View > Show Metadata Panel, Zoom In / Zoom Out / Reset Zoom (Ctrl+0); Tools > Preferences now has Ctrl+, . Export Settings / Import Settings are in the File menu but greyed out until they are wired up.
- **Save now saves the selected files** (Ctrl+S); **Save All** saves every changed file, which is what Save File(s) used to do.
- **Right-click menu is shorter:** Open in Default App, Open Containing Folder, Copy Path | Rename File | Look Up | Organize | Analyze | Cover submenus | Edit Lyrics | Redact | Remove from List.
- **Toolbar:** Open Files, Open Folder | Save, Save All | Apply | Redact | Undo, Redo | Panel, zoom.
- redactor_common pinned to 2026-09-30-13.

## 2026-09-30#12 -- Redact recipes keep their patterns

- **A saved Redact recipe keeps the pattern it was saved with.** The Rename, Move into folders and folder-path tag steps no longer drift when you later change the pattern in Rename / Export Files or Parse Filename. The first time you open Edit Redact Recipe (nothing saved yet), each pattern is pre-filled with the one currently in effect, so pressing OK pins it. A recipe saved earlier just keeps its patterns; an empty one keeps following the app's current pattern. No need to recreate anything.
- **The recipe editor shows the pattern trail:** a dropdown of recent patterns (newest first), a line "In effect: ... -- set in this recipe / follows: ...", a preview on a sample song, and a **Use fallback** button that clears the pattern so the step follows the app's current one again.
- redactor_common pinned to 2026-09-30-12.

## 2026-09-30#11 -- Read tags back out of the folder path

- **Import > Parse Filename now understands folders.** A pattern containing `/` (for example `%albumartist%/%album%/%track% - %title%`, the mirror of Move into folders) switches the dialog to path mode: the last part matches the file name, the parts before it the folders above, and a Library Root row and a confidence column appear. The library root is the same one Move into folders uses, and is remembered. Rows are ticked from 50% confidence. Filename-only patterns work as before; the starting pattern is still a filename pattern when the history has both kinds.
- **Redact gets a "Fill empty tags from the folder path" step** (on by default, runs before the online tag lookup). It fills only EMPTY tags, using a folder pattern option that starts as the most recent folder pattern in the history (else `%albumartist%/%album%/%track% - %title%`). It acts only when a library root is set and the file is under it; with no root the report notes how to set one. Matches at or above the recipe threshold (90%) are applied; weaker ones are listed under Needs review with the matched and missing parts. Files in the same folder in one run corroborate each other, which is what lifts a bare `%album%` folder over the threshold.
- redactor_common pinned to 2026-09-30-11.

## 2026-09-30#10 -- Move into folders

- **File > Rename / Export Files has a third mode, "Move into folders".** Pick a library root folder and a pattern with `/` for sub-folders (for example `%albumartist%/%album%/%track% - %title%`); the preview shows where each file will go, missing folders are created, and nothing is overwritten (a name already taken gets "(2)"). The root is remembered between runs.
- Moves are logged as one batch: **Undo Last Rename** puts the files back and offers to remove the folders the move created. After a move, the list offers to remove source folders that are now empty.
- **Redact gets a "Move into library folders" step** (off by default, runs last, after Rename) with its own folder/filename pattern option, starting as the pattern last used in Move into folders, and the same library root. Each file is saved first, then filed; a missing root is noted in the report and the file stays put.

## 2026-09-30#09 -- Redact on the improved engine

- Redact now runs on redactor_common 2026-09-30-10 (pinned). The report text is the same, with two visible differences: a file that is skipped (unsaved edits, unreadable) now appears under a **SKIPPED** heading instead of as an aborted file, and notes such as "mp3val not found" or "Tag lookup unavailable" are listed per file under **NOTES** instead of as one grouped block below the report.
- **Rename by saved pattern has its own pattern.** It is now an editable option of that step in Edit Redact Recipe, starting as the pattern last applied in Rename / Export Files. Before, it read the newest entry of the pattern history, so using Parse Filename could silently change how Redact renamed files; the history is now only the starting value the first time.
- **Fixed: a crash mid-Redact could leave a hidden scratch file (`.mp3redactor-redact-*.mp3`) that Load Folder then listed as a song.** Load Folder and Refresh ignore those files, and the next Redact removes any left in the folders it works on (the results say how many).
- PyInstaller spec names `send2trash` as a hidden import (the Recycle Bin used by Redact).

## 2026-09-30#08 -- Redact: one button to check, fix and fill in a folder

- **New: Operations > Redact (Ctrl+Shift+E, also on the toolbar)** runs a recipe on the selected files (or every loaded file, after asking, when nothing is selected) with no further questions. Each file is fixed and saved IN PLACE and the original goes to the Recycle Bin -- that copy is the undo; Redact is not on the in-app Undo stack (the stack is cleared). If the Recycle Bin can't take the original it is kept beside the new file as `<name>.redact-orig.mp3`.
- Default recipe: integrity check (mp3val, and fix what it can, on a copy), BPM, key, loudness (ReplayGain), fill MISSING tags from MusicBrainz/AcoustID, add a missing cover (folder image, or the Cover Art Archive). Off by default: deep check (slow) and rename by the saved pattern (on only once you have used Rename / Export). Scan results are stamped inside the file; a tool failure (TOOL ERROR / not installed) is never stamped and never triggers a fix.
- Guesses (tag lookup, cover) are applied only at confidence >= the threshold (default 90%); below it they are listed under **Needs review** in the results and left alone. Existing tag values are never replaced unless the recipe option says so; an existing BPM/Key tag is kept by default.
- **Operations > Edit Redact Recipe...** chooses, orders and configures the steps and sets the threshold; the recipe is stored in the settings file.
- Files with unsaved edits, or that failed to load, are skipped and named in the report. Every new file is verified (opens, same audio length, tags read back) before it replaces the original.
- Needs `send2trash` (added to requirements.txt); redactor_common pinned to 2026-09-30-06.

## 2026-09-30#07 -- A failed tool is not a bad file

- **Fixed: a timed-out or crashed mp3val/ffmpeg could stamp a false ERROR into a healthy file.** Integrity and Deep Check now show `TOOL ERROR` (orange, message in the tooltip) when the tool itself failed -- timeout, could not start, or exited with no findings -- and nothing is stamped or marked unsaved. An earlier good stamp stays as it was.
- Real findings are unchanged: mp3val ERROR/WARNING lines and ffmpeg decode errors are still ERROR/WARNING and are stamped. After a Fix that ends in TOOL ERROR the file is re-read from disk (the tool may have modified it) but not stamped.

## 2026-09-30#06 -- Scan results are remembered in the file

- **Integrity and Deep Check results now carry a timestamp that is saved in the MP3 itself** (ID3 frames `REDACTOR_INTEGRITY` and `REDACTOR_DEEP_CHECK`, value like `OK;2026-09-30T14:05:11Z`), so the record survives copying the file. Running a check (or Fix) marks the file as unsaved; Save writes the stamp.
- The Integrity and Deep Check columns show `OK · 2026-09-30 14:05` (local time) instead of "UNCHECKED" for a file scanned before; the tooltip has the full time. Files never scanned still say UNCHECKED. A stamp read from disk is the last known result and does not mark the file unsaved.
- A missing tool or a crashed check does not stamp anything. Unreadable stamp values are ignored and left untouched.

## 2026-09-30#05 -- Open in Default App

- Right-click menu gains Open in Default App (redactor_common 2026-09-30-04).

## 2026-09-30#04 -- Lyrics must match the song, sturdier settings

- **Fixed: Fetch Lyrics could write another song's lyrics.** The first LRCLIB hit was used blindly. Now a result must match the file's artist and title (ignoring case, accents and "(Remastered)" suffixes); the first matching hit is used, and if none matches the file is reported as "no lyrics found" with the closest result named.
- **Fixed: a hand-edited settings file with a bad number or yes/no value crashed startup.** Bad values now fall back to their defaults, and settings are written to a temporary file first so a crash can't truncate them.
- **Fixed: MusicBrainz lookup could write Track "0"** (or Disc "0") when a release had no usable position; those are left alone now.
- The Edit Lyrics header shows artist/title as plain text (a "<" in a tag was being read as markup).
- "Not found" messages for external tools no longer say ".exe" (the app also runs on Linux and macOS).

## 2026-09-30#03 -- Progress for scans and copies, safer imports, mp3val reload

- **Progress while scanning and copying.** Load Files/Folder and Refresh List show a progress dialog while they look for MP3 files, Export by Pattern shows progress (and can be cancelled) while it copies, and loading converted files shows progress too -- on a big or networked library the window no longer looks frozen.
- **Fixed: Import & Convert could overwrite its own output.** Two sources that map to the same name (a.flac and a.wav) now get distinct names (a.mp3, a (2).mp3) instead of the second silently replacing the first.
- **Fixed: a failed or timed-out conversion left a partial .mp3 behind.** Conversions are encoded to a temporary file and moved into place only on success.
- **Fixed: Fix Integrity left stale data in memory.** After mp3val rewrites a file, its tags, duration and bitrate are re-read (pending edits are kept), so a later Save no longer writes the old state back.

## 2026-09-30#02 -- Saving no longer damages tags

- **Fixed: Save rewrote tags you never touched.** Editing one field collapsed multi-valued frames (an artist tag holding two names became one), several comment/lyrics frames became one, and a comment's language was reset to English. Save now rewrites only the fields you actually changed; a changed comment or lyrics text keeps its language.
- **Fixed: Save upgraded ID3v2.3 files to v2.4.** The file's tag version (and an existing ID3v1 tag) is kept.
- **Safer writes.** Tags are written to a temporary copy next to the file, which then replaces it, so a crash or full disk can't leave a half-rewritten MP3.
- **Fixed: files that failed to load could be overwritten with blank tags.** They're now skipped by edits, detections and Save, and the writer refuses them.
- **Fixed: Undo.** After a rename, Undo no longer points the file back at its old name, and after a Save, Undo marks the file unsaved again so the restored values are written.
- **Fixed: one odd file could abort a whole scan.** Tool output (mp3val, keyfinder-cli, fpcalc) is decoded as UTF-8 with replacement, and a check that fails on one file is reported on that file only.
- mp3val: a non-zero exit with no WARNING/ERROR lines is now reported as an error, not "OK".
- redactor_common 2026-09-30-02 (from 2026-09-30-01).

## 2026-09-30#01 -- Zero-padding remembered, MusicBrainz in the right-click menu

- Rename / Export by Pattern remembers the zero-pad checkbox and width,
  and Auto-Numbering remembers its "Zero-pad to" width.
- Right-clicking a file now has **Look Up via MusicBrainz...**, same as
  the Import menu.
- redactor_common 2026-09-30-01 (from 2026-09-29-04): the shared dialogs
  that make the padding memory possible.

## 2026-09-29#06 -- Shared library update

- redactor_common 2026-09-29-04 (from 2026-09-29-03): a fix to the shared preview loader, which this app doesn't use -- no change in behavior here.

## 2026-09-29#05 -- Edits stay on the file you selected

- **Fixed: an edit could land on the wrong file.** After Apply (or Parse Filename, Auto-Numbering, a MusicBrainz lookup, Undo...) the table is redrawn, and the selection stayed on the same row *number* -- which, in a sorted table (the default), now held a different file. The panel then showed that other file, and the next Apply edited it. The selection now stays on the same files.
- Checked for the stale-panel bug fixed in cbzredactor 2026-09-29#05: not present here (the panel only writes fields you tick, and is reloaded after every edit); a regression test now covers it.

## 2026-09-29#04 -- Undo Last Rename

- **File > Undo Last Rename...**: renames are now logged (Rename/Export by Pattern, Rename File) and the newest one can be taken back -- even after restarting the app. It shows what will be renamed back first, and never overwrites: a file that has moved since, or whose old name is taken again, is skipped and reported. The in-app Undo still covers metadata edits only.
- redactor_common 2026-09-29-03 (from 2026-09-29-02).

## 2026-09-29#03 -- Small fixes

- Message boxes with several wide buttons keep their text next to the icon (on Linux the text could end up in a narrow strip far to the right).
- Look Up via MusicBrainz: rows are album folders, and the dialog now says so ("Folder" column, "Found something for 2 of 5 folder(s)" instead of "file(s)").
- redactor_common 2026-09-29-02 (from 2026-09-29-01).

## 2026-09-29#02 -- Identify songs by their sound

- **Look Up via MusicBrainz now also listens.** With `fpcalc` set up
  (Chromaprint's free tool -- Settings > Locate External Tools, or on
  your PATH), every file is fingerprinted and looked up on AcoustID,
  which knows the exact MusicBrainz recording: each file then pairs
  with its track for certain, and a folder with useless tags and names
  ("New Folder (3)", "Track 01") is found through the releases that
  hold its recordings. Without fpcalc it works from tags and names, as
  before.
- AcoustID is asked at most 3 times a second; each folder is
  fingerprinted once (Search This Item doesn't redo it).
- Settings > Locate External Tools: a row for fpcalc, and on Linux/Mac
  its Browse button now shows all files (it only offered .exe files).

## 2026-09-29#01 -- ASCII-safe filenames

- **Rename/Export by Pattern: "ASCII-safe filenames"** -- new names use only plain ASCII letters, digits and punctuation: accents removed (é -> e, å -> a), æ -> ae, ø -> o, ß -> ss, typographic quotes and dashes made plain, and anything with no ASCII form (other scripts, emoji, symbols) dropped. For old file systems, network shares, e-readers, car stereos and sync tools that mangle anything else. The preview updates as you tick it, and the choice is remembered.
- redactor_common 2026-09-29-01 (from 2026-09-28-07).

## 2026-09-28#04 -- Shared release notes

No change to the app. The GitHub Release notes (every CHANGELOG section since the previous release) are now built by redactor_common's shared script instead of a copy in this repo (redactor_common 2026-09-28-07, from 2026-09-28-06).

## 2026-09-28#03 -- Linux tool lookup fix

- **Linux: external tools are found again.** The first Linux release looked for `ffmpeg.exe`, `mp3val.exe` and `keyfinder-cli.exe` by their Windows names, so on Linux it found none of them on PATH -- integrity checks, loudness, conversion and key detection didn't work. They're now found as `ffmpeg`, `mp3val` and `keyfinder-cli` (redactor_common 2026-09-28-06). Windows is unchanged.

## 2026-09-28#02 -- Linux version

- **A Linux download** alongside the Windows one:
  `mp3redactor-linux-x86_64.tar.gz`, a single self-contained program for
  64-bit desktop Linux (glibc 2.35+: Ubuntu 22.04+, Debian 12+, Fedora
  36+, Mint 21+). Built with Python 3.12 like the Windows version; the
  whole test suite runs on Linux as part of every release build.
  External tools are found on your PATH, as on Windows.
- redactor_common 2026-09-28-05 (from 2026-09-28-02): on Linux the settings live in `~/.config/mp3redactor/`, the standard place, instead of next to the program (Windows unchanged).

## 2026-09-28#01 -- Look up albums on MusicBrainz

- **Import > Look Up via MusicBrainz...**: finds the MusicBrainz release
  each selected folder belongs to (one album per folder) and matches
  every file to its track -- by the folder's Artist + Album tags or its
  "Artist - Album (Year)" name, then by track number, title and length.
  Other editions of the album (other countries, remasters) are offered
  under Other Matches; Artist/Album can be corrected and searched again.
  The release's cover (Cover Art Archive) is shown next to your own for
  comparison.
- Applies title, artist, album artist, album, track, disc, year and the
  **MusicBrainz Album Id / Track Id** (new fields, hidden columns by
  default, written the way MusicBrainz Picard writes them), through the
  per-field overwrite review; one Undo step; written on Save.
- Lookups run in the background (the window stays responsive), at most
  one MusicBrainz request per second as its terms ask.
- redactor_common 2026-09-28-02 (background lookups, shared lookup and
  overwrite-review dialogs).

## 2026-09-23#03 -- resizable cover area

The cover in the side panel is now resizable: drag the divider between
the tag fields and the cover to make the image as big (or small) as you
like -- it used to be capped at a fixed 260 px. The fields scroll rather
than squash when the cover takes more room. Built on redactor_common's
shared `ImagePanelSplitter`/`ImagePreviewBox` (2026-09-23-02), the same
resizable image area cbz, epub and video now use.

## 2026-09-23#02 -- cover art (roadmap item 8)

Embedded cover art (ID3v2 `APIC`), read and written with `mutagen`:

- **Cover column** -- Yes/No plus a thumbnail. Thumbnails load lazily
  and in the background: only rows on screen ever read or decode a
  cover (the same mechanism epub/cbz use), and none at all while the
  column is hidden.
- **Cover preview** in the side panel for the selected file, read and
  downscaled off the GUI thread.
- **Set Cover from Image File...** -- JPEG/PNG embedded exactly as-is;
  WebP/BMP/GIF/TIFF converted (PNG if transparent, else JPEG).
- **Set Cover from Folder Image** -- each selected file gets the
  `cover.jpg` / `folder.jpg` / `front.jpg` (etc.) sitting next to it, so
  a selection spanning several albums gets each album's own art at once.
- **Remove Cover** and **Export Cover to Image File...**
- Operations > Cover, the table's right-click menu, and buttons under the
  panel's cover. Undoable like any edit; written on Save as a single
  front cover (replacing any existing pictures). Saving other tags never
  touches existing pictures.
- Covers are not held in memory for every loaded file -- only a pending,
  unsaved change is -- so a large library costs no extra memory.

## 2026-09-23#01 -- Shared-code consolidation

Moves onto redactor_common 2026-09-23-01 (was pinned at 2026-09-13-03,
missing ten days of shared fixes -- including the progress dialog that
jumped in size with long filenames).

- **ffprobe/ffmpeg output decoded as UTF-8** via the shared `run_tool()`
  -- the Windows locale default (cp1252) garbled non-ASCII tag text in
  ffprobe's JSON. `mp3val`/`keyfinder-cli` now also get
  `stdin=DEVNULL`.
- **Progress dialogs:** Import & Convert to MP3 and the BPM/key checks
  now use the shared fixed-width `ProgressReporter` instead of two
  hand-rolled dialogs.
- **Crash log** trims whole entries (it used to cut the oldest one off
  mid-traceback) and shows an "Unexpected Error" dialog; startup, app
  paths, pattern history, the Genre/Language list rules and the version
  bump are the shared implementations now. Language names come from the
  family's shared ISO 639 table (same codes and names as before).

## 2026-09-17#01 -- lyrics fetch + write (roadmap item 7)

Implements the long-planned "Lyrics fetch + write" roadmap item:

- **Fetch** via the `lyricy` package's LRCLIB provider
  (`core/lyrics_fetcher.py`) -- a free, keyless REST API (lrclib.net),
  no Settings/API key needed. Searches "`<artist> <title>`" from the
  file's current tags, falling back to the filename when untagged.
- **Write** to the standard ID3v2 `USLT` ("Unsynchronised lyrics/text
  transcription") frame via `mutagen` (`core/tag_writer.py`'s
  `_write_lyrics_frame()`) -- same multi-desc/lang consolidation and
  blank-to-clear convention Comment already uses for its own `COMM`
  frame. Read back on load (`core/tag_reader.py`), same round trip
  BPM/key/loudness get, so a saved fetch doesn't look like it silently
  failed the next time the file is loaded.
- **Not** a `core/fields.py` bulk-edit-panel entry -- full song lyrics
  are long, multi-line text that doesn't fit that panel's single-line
  rows (even Comment's, despite its own unused "multiline" flag).
  Instead: a dedicated **Lyrics editor dialog** (`gui/lyrics_dialog.py`)
  with a real multi-line text box and its own "Fetch from LRCLIB"
  button -- double-click a file's new **Lyrics** table column, or
  Operations menu / right-click > **Edit Lyrics...** (single file).
  A new **Lyrics** table column shows a short "Yes (N lines)"/"Not
  found"/blank indicator, not the full text.
- A bulk **Fetch Lyrics for Selected Files** (Operations menu /
  right-click) fetches for many files at once, thread-pooled across the
  selection like Detect BPM/Detect Key -- each fetch is a network round
  trip, the same "blocked on I/O" shape that already justifies a thread
  pool for those two checks.

## 2026-09-13#04 -- missing mp3tag fields: Album Artist, Disc Number, Composer, Comment, + advanced set

This app's field list was checked against mp3tag's own (the reference
point most people already know this kind of app from) and found
genuinely short -- Album Artist most visibly ("we need at least the
Album Artist, but check for other that are missing"), but several
others too. Added, all as real `core/fields.py` entries -- table
column, bulk-edit panel row, and Rename/Export + Parse Filename
`%placeholder%`, same as every existing field, no special-casing:

- **Album Artist** (`TPE2`), **Disc Number** (`TPOS`, sorts/zero-pads
  numerically like Track), **Composer** (`TCOM`), **Comment** (`COMM`)
  -- shown by default, matching mp3tag's own commonly-visible column
  set (checked against a real mp3tag column list).
- **Album Sort** (`TSOA`), **Artist Sort** (`TSOP`), **Album Artist
  Sort** (`TSO2`), **AcoustID Fingerprint** (`TXXX:Acoustid
  Fingerprint`, matching MusicBrainz Picard's own convention for
  interop), **iTunesAdvisory** (`TXXX:ITUNESADVISORY`) -- mp3tag's own
  "advanced" set: real, editable fields, just less commonly needed, so
  hidden by default (Settings > Add/Remove Columns... or right-click a
  header to show them), same convention as the Encoder/Sample Rate/
  Channels trio already gets.
- **Comment** needed its own read/write handling, not the plain-frame
  loop the others use -- ID3's `COMM` frame keys itself by
  description+language (`"COMM::eng"`), and a file can carry more than
  one from other software. This app treats Comment as a single field
  like everywhere else in the bulk-edit panel, so saving clears every
  existing `COMM` frame (any desc/lang) and writes back at most one
  (`lang="eng"`, empty description).
- **Not added: Covers/Picture.** Embedded artwork is binary image data
  that doesn't fit this plain-text-field shape at all -- it stays its
  own, separate, not-yet-built roadmap item (unchanged from before).

8 new tests in `tests/test_tag_writer.py` (real frame-id checks via
mutagen directly, not just round-tripped through this app's own reader
-- including the multi-`COMM`-frame consolidation case), plus its main
round-trip test extended to cover every new field. Verified end-to-end
via a real GUI bulk-edit Apply -> Save -> reload for Album Artist
specifically, plus confirming the advanced fields' columns exist but
start hidden. Full suite: 156 passed.

## 2026-09-13#03 -- Save now shows which file it's on

Saving Tags... already had a progress dialog; it now also shows the
current filename ("Saving: foo.mp3") via
`redactor_common.gui.run_with_progress`'s new `label_for` param, same
as epub/video's save dialogs. Bumped `redactor_common` to
`2026-09-13-03`.

## 2026-09-13#02 -- Ctrl+E/Ctrl+I export/import shortcut pairing

Rename / Export Files... moves from Ctrl+Shift+R (this morning's
choice) to **Ctrl+E**, and Parse Filename... from Ctrl+E to **Ctrl+I**
-- a deliberate export/import mnemonic pair for the two directions of
the filename<->metadata relationship, requested explicitly. Applied
family-wide via `redactor_common.gui.standard_shortcuts`.

## 2026-09-13#01 -- hotkey audit: Redo, real F2, and family-wide alignment

Full audit of keyboard shortcuts across the whole Redactor family
against Qt's own Windows-standard bindings (verified via
`QKeySequence.keyBindings()`, not assumed). Real changes here:

- **Load Files and Load Folder finally have shortcuts at all**
  (Ctrl+O / Ctrl+Shift+O) -- the single biggest gap the audit found:
  this app's most-used action had no keyboard shortcut whatsoever,
  unlike both its siblings that share this feature.
- **New Redo** (Ctrl+Y, Operations menu and toolbar, right after Undo)
  -- `redactor_common.core.undo.UndoManager` gained real redo support.
- **F2 now directly renames the one selected file** (Explorer
  convention) -- same action the right-click "Rename File..." already
  did, now also reachable by keyboard. The pattern-based batch tool
  ("Rename / Export Files...") moves to **Ctrl+Shift+R** to make room
  -- matches videoredactor's own existing convention for the same
  shape of feature.
- **Parse Filename... moves from F3 to Ctrl+E** -- F3 is
  `QKeySequence::FindNext` (search) everywhere else; a metadata tool
  had no business sitting on it.
- **About gains F1** (`QKeySequence::HelpContents`).
- **Exit's shortcut hint removed** (it never had one to begin with,
  now deliberately so) -- Alt+F4 already closes this (or any) app at
  the OS level, verified with a real launch-and-close test.

New shared `redactor_common.gui.standard_shortcuts` module is now the
source of truth for all of the above, imported instead of literal key
strings, so this doesn't drift again.

## 2026-09-12#02 -- Refresh List (F5 / Ctrl+R)

File > Refresh List (also F5/Ctrl+R) re-scans the folder(s) your
currently-loaded files live in, picks up any new .mp3 dropped there
since you loaded, and re-reads everything still present fresh from
disk. epubredactor already had this; cbzredactor independently
rewrote the same behavior from scratch; mp3redactor and videoredactor
had neither.

- Doesn't discover a brand-new subfolder you haven't loaded anything
  from yet -- only folders already represented in the current list get
  scanned, non-recursively (`core/scan_service.py`'s `find_mp3_files()`
  gained a `recursive` parameter, defaulting to `True` so Load Files/
  Folder are unaffected; Refresh passes `recursive=False`). Use Load
  Folder for an actual new subfolder.
- Discards unsaved in-memory edits (with confirmation first, same as
  Load Files/Folder) and clears the undo stack, since its entries would
  reference `MP3File` objects this replaces.
- The "what's new on disk" logic itself is
  `redactor_common.core.folder_refresh.find_new_files_in_loaded_folders()`
  -- generalized off epubredactor's own version; this project's own
  wiring is just how paths come out of `self.files` and what to do once
  the new set is known. Bumps the `redactor_common` pin to
  `2026-09-12-02`.

1 new test for `find_mp3_files(recursive=False)`. Verified end-to-end
against real files on disk (not mocked): a file dropped into an
already-loaded folder is found, a file in an unloaded subfolder is
correctly NOT found, "nothing new" produces the right message with the
list left stable, unsaved changes trigger a discard-confirmation
prompt, and both F5 and Ctrl+R fire the same action. Full suite: 139
passed, 9 skipped (environment-gated real-binary tests, unchanged).

## 2026-09-12#01 -- click a column header to sort

Click any column header to sort the table by it (click again to
reverse); epubredactor already had this, mp3redactor was missing it
entirely. Safe here specifically because row->file mapping is
`Qt.UserRole`-based, not list-index-based (see this module's own
docstring) -- native Qt sorting physically relocates rows, which is
exactly what makes it unsafe for a project like cbzredactor whose rows
are `self.books[row]`-indexed (that project's own click-to-sort is
deliberately a different, non-native implementation for that reason).

- Numeric-looking columns (Track, Year, BPM, Loudness, Sample Rate,
  Channels) sort as numbers, not text -- "2" before "9" before "10",
  not "10" before "2" before "9". Loudness ("-14.2 LUFS") and Sample
  Rate ("44100 Hz") pass their real underlying float explicitly rather
  than relying on parsing it back out of the suffixed display text.
- `_rebuild_table()` (called after every load/check/edit/save) now
  suspends sorting while it repopulates and restores it after --
  required, not just tidy: Qt re-sorts as items land when sorting is
  live, which can relocate an earlier row's cells before a later row
  is even written, silently scrambling which row ends up holding which
  file's data.
- Built on `redactor_common.gui.sortable_table`
  (`NumericTableWidgetItem` + `suspend_sorting()`), promoted from
  epubredactor's own version (nine hand-written copies of the disable/
  restore pattern there, now one shared context manager). Bumps the
  `redactor_common` pin to `2026-09-12-01`.

Verified end-to-end against real MP3 files (not mocked): a real click-
to-sort by Track producing numeric (not lexicographic) order, the same
for BPM descending, `Qt.UserRole` row->file mapping staying correct
after a real native sort, and a rebuild under an active sort neither
desyncing rows nor leaving sorting disabled afterward. Full suite: 138
passed, 9 skipped (environment-gated real-binary tests, unchanged).

## 2026-09-10#06 -- Quick "Number Tracks" on right-click

- **New "Number Tracks..." in the table's right-click menu** -- the
  quick, one-prompt version of Auto-Numbering: just asks for a
  starting Track # and numbers the selected files +1 per row, no field
  picker or preview (Operations > Auto-Numbering... is still there for
  that). Built on `redactor_common.gui.quick_series_number`, promoted
  from epub's own quick right-click Number Series. Bumped
  `redactor_common` to `2026-09-10-04`.

## 2026-09-10#05 -- Auto-Numbering

- **New "Operations > Auto-Numbering..."** -- assigns a sequential
  number to a chosen field across the selected files, in table order
  (start value, increment, zero-padding, and a separator for non-
  numeric fields, e.g. "01 - Pilot"). Only "Track" gets numeric
  (direct-write) treatment; every other field is prefixed onto its
  existing value instead. Built on
  `redactor_common.gui.auto_numbering_dialog`, promoted from video (the
  only sibling project that had a generic version of this -- epub's
  "Number Series" is narrower, single-field). Bumped `redactor_common`
  to `2026-09-10-03`.

## 2026-09-10#04 -- smaller download

No functional changes. The built .exe is now noticeably smaller
(~62.8MB -> ~50.6MB, about 20%), for two reasons:

- UPX compression -- already configured in the PyInstaller spec
  (`upx=True`) but never actually installed in the build environment,
  so it had silently done nothing on every release so far -- is now
  genuinely wired into `build_exe.bat`. Same fix applied across the
  whole Redactor family.
- BPM detection's `aubio` dependency pulls in `numpy`, whose own
  `__init__.py` unconditionally imports `numpy.linalg` (confirmed:
  blocking it makes even a plain `import numpy` fail), which is what
  actually requires numpy's ~20MB vendored OpenBLAS DLL -- not
  anything this app calls. `numpy.fft`/`polynomial`/`random`/`ma`/
  `testing` are NOT required the same way and aren't used here either,
  so they're now excluded from the build (a modest ~2MB on their own,
  confirmed safe by the same test).

## 2026-09-10#03

The quick single-file rename added in the previous release is now
built on a shared `redactor_common` function instead of a copy local
to this project -- per explicit request ("that was my intention") once
it became clear the feature would otherwise need writing a third and
fourth time for cbzredactor/videoredactor too.

- Bumps the `redactor_common` pin to `2026-09-10-01`, which adds
  `gui/rename_single_file.py` (`rename_single_file()`) -- generalized
  off this project's own `2026-09-10#02` method, the same "prompt via
  QInputDialog, delegate to `core.rename_pattern.rename_file_on_disk()`,
  report a failure via QMessageBox" flow, just parameterized via a
  `set_path` callback instead of an `MP3File` directly.
- `gui/main_window.py`'s `rename_single_file()` method is now a thin
  wrapper (imported as `prompt_rename_single_file` to avoid shadowing
  its own method name) -- same double-click/context-menu triggers,
  same "physical file operation, not pushed onto the undo stack"
  behavior, no user-visible change.

Full suite: 138 passed, 9 skipped. Re-verified end-to-end against a
real on-disk file through the new code path -- same checks as
`2026-09-10#02`'s release notes, all still passing after the swap.

## 2026-09-10#02

Quick single-file rename: double-click a Filename cell (or right-click
> Rename File... for a single selected file) to fix a typo in one
filename directly, without going through the pattern-based Rename/
Export tool added in the previous release. epubredactor already had
this (its own local, pre-`redactor_common` copy); mp3redactor, like
cbzredactor and videoredactor, never picked it up. Built entirely on
`redactor_common.core.rename_pattern.rename_file_on_disk()`, which was
already generic (works on a plain path string, no project-specific
book/file wrapper needed) -- no new core module required here.

- Prompts for a new filename (extension kept automatically, current
  name pre-filled), renames on disk immediately -- a physical file
  operation, not staged until Save, and (like Rename/Export and Fix
  Integrity) never pushed onto the in-memory undo stack.
- Refuses silently-invalid names (illegal characters, reserved Windows
  device names, trailing dot/space) and an already-existing filename
  in the same folder, both with a clear message rather than a raw
  exception or a silent overwrite.
- Right-click menu only offers it for exactly one selected file
  (renaming several files to the same name doesn't make sense) and
  never for a file that failed to load.

Verified end-to-end against a real on-disk file (not mocked): a real
double-click dispatch through a real `QInputDialog`, a real `os.rename`,
correct no-op when double-clicking any other column, a cancelled dialog
leaving the file untouched, and a collision against an existing
filename producing a warning instead of a crash or a clobber. No new
permanent test file -- this project's GUI layer, like its siblings',
has no automated test coverage (see README's Tests section); the
underlying `rename_file_on_disk()`/`validate_filename_stem()` logic is
already covered by `redactor_common`'s own test suite.

## 2026-09-10#01

Rename/Export by Metadata Pattern, and its reverse, Parse Filename ->
Metadata -- both already generic, ready-to-consume modules in
`redactor_common` (`gui/rename_pattern_dialog.py` /
`gui/parse_filename_dialog.py`, built on `core/rename_pattern.py` /
`core/filename_parser.py`) and already wired into epubredactor/
cbzredactor, but never retrofitted into this project. Same gap
`redactor_common`'s own README flags as "mandatory, not optional" for
every Redactor-family app.

- **Rename / Export Files...** (File menu, `F2`): builds a filename
  from a `%field%` pattern (Title/Artist/Album/Track/Year/Genre/
  Language -- `core/fields.py`'s own field list, so it can never drift
  out of sync with the bulk-edit panel or table columns), previews it
  for every selected file, then either renames the files in place or
  exports renamed copies to a chosen folder, originals untouched.
  Track gets an optional zero-pad-to-2-digits checkbox. A physical
  file operation, like Save/Fix Integrity -- deliberately not pushed
  onto the in-memory undo stack.
- **Parse Filename...** (Import menu, `F3`): the reverse -- extracts
  field values back out of a filename using the same pattern syntax,
  previews what would be applied to each selected file (checkbox per
  file to skip individual ones), then applies the accepted fields via
  the same `MP3File.apply_tags()` bulk-edit path already used everywhere
  else, so a parse-filename change is undoable (`Ctrl+Z`) and highlighted
  dirty exactly like typing into the tag panel.
- Both dialogs default to `%track% - %artist% - %title%` and share one
  pattern history (`core/settings.py`'s new `pattern_history`, most-
  recently-used first, capped at 15) -- describe your naming convention
  once in either dialog and it's offered back in the other.
- Both require an explicit file selection (same "No Files
  Loaded"/"No Files Selected" convention every other Operations/File
  action in this app already uses) rather than silently falling back to
  "every loaded file" the way some sibling projects' equivalent dialogs
  do -- Rename mutates files on disk, so asking for a deliberate choice
  here is the safer default, and Parse Filename stays consistent with it.

**Real bug found and fixed while adding this:** `core/settings.py`'s
`ConfigParser()` used the default interpolation mode, which treats a
bare `%` as the start of an interpolation reference -- writing a
pattern like `%artist% - %title%` to the settings file raised
`ValueError: invalid interpolation syntax` the moment a pattern was
actually saved. Both `ConfigParser()` calls now pass
`interpolation=None` (nothing else stored here ever used interpolation
either way).

6 new tests in `tests/test_settings.py` (pattern-history round-trip +
`dedupe_and_trim_pattern_history()` logic). Also verified end-to-end
against a real audio file outside the test suite: a real on-disk
rename with zero-padding, and a real parse-then-apply that landed in
`MP3File`'s actual tag attributes and set `dirty`.

## 2026-09-07#05

A cross-repo review of `redactor_common` adoption found this project
had no path-too-long protection on the one real gap that mattered:
`core/tag_writer.py`'s save failures. Fixed:

- `save_tags()`'s three failure points (opening the file, adding a tag
  header, writing tags back) now route their error message through
  `redactor_common.core.save_errors.describe_save_error()` instead of a
  bare `str(exc)`. A file whose path is over Windows' 260-character
  limit now gets a clear explanation that moving it is required
  (retrying the same save can't help), instead of a raw, confusing
  `WinError` message. Bumps the `redactor_common` pin to `2026-09-07-01`,
  which also fixes a real selection-color bug at the source (see that
  repo's own changelog).

1 new test in `tests/test_tag_writer.py`.

## 2026-09-07#04

- **Deep Check Integrity** (Operations menu/right-click) -- a real
  full ffmpeg decode (`core/ffmpeg_probe.py`), catching corrupt/
  truncated audio data mp3val's header-only scan can miss. Also grabs
  the actual encoder, sample rate, and channel count via ffprobe in
  the same pass (new Encoder/Sample Rate/Channels columns, hidden by
  default -- Settings > Add/Remove Columns... or right-click a header
  to show them). Read-only, like Check Integrity -- never marks a file
  dirty.
- **Measure Loudness** (Operations menu/right-click) -- single-pass
  ffmpeg `loudnorm` measurement, new Loudness column (LUFS). A
  successful measurement writes the ReplayGain-style track gain to
  `TXXX:REPLAYGAIN_TRACK_GAIN` on Save (relative to ReplayGain 2.0's
  -18 LUFS reference) -- any ReplayGain-aware player picks it up. Read
  back on load, same round-trip BPM/key already got in #03. Genuinely
  silent audio measures a real "-inf LUFS" result (not a failure) with
  nothing finite to write, so it's correctly left un-dirtied rather
  than writing a nonsense gain.
- **Import & Convert to MP3** (Import menu, previously empty) --
  brings a non-MP3 file (FLAC/WAV/OGG/M4A/AIFF/Opus/WMA/...) into the
  library by converting it via ffmpeg's `libmp3lame` encoder
  (`core/mp3_converter.py`) at a chosen bitrate (128/192/256/320
  kbps), same directory, same base filename, then loads the result
  alongside whatever's already loaded -- additive, unlike Load Files/
  Folder's replace-wholesale semantics. Refuses to overwrite an
  existing same-named .mp3 rather than silently clobbering it.
- **Bundles ffmpeg.exe/ffprobe.exe** (`tools\`, GPLv3, see
  `tools\NOTICE.txt`/README's licensing note) -- the same gyan.dev
  "full" build already providing keyfinder-cli.exe's FFmpeg DLLs, now
  also used directly by this app. Needs a wider DLL set than
  keyfinder-cli.exe's narrower 4 (`avdevice`/`avfilter`/`swscale` in
  addition) -- ffmpeg.exe itself links the full filter/device stack
  even for pure audio-in/audio-out work.
- **Fixed a real hang**: every ffmpeg/ffprobe `subprocess.run()` call
  now passes `stdin=subprocess.DEVNULL`. Found by actually hitting it
  during testing -- unlike mp3val/keyfinder-cli, ffmpeg can try to
  read stdin (interactive prompts, key-press handling mid-run) and
  block forever if it inherits an unreadable/absent stdin handle,
  which a `--windowed` frozen app with no console can easily hand it.
- New tests: `test_ffmpeg_probe.py`, `test_mp3_converter.py`,
  `test_scan_service_deep_check.py`, `test_scan_service_loudness.py`,
  `test_scan_service_import_conversion.py`, `test_tag_reader_loudness.py`,
  plus loudness cases added to `test_tag_writer.py`. The ffmpeg/
  ffprobe/converter tests run against the real bundled binaries (not
  mocked), auto-skipping if `tools\` doesn't have them. Also verified
  end-to-end with real `QAction.trigger()` calls against the real
  binaries: Deep Check populating probe columns, Measure Loudness
  showing the dirty highlight and surviving a simulated restart after
  Save, and a full Import & Convert flow (mocked file-picker/bitrate
  dialogs only) actually producing and loading a converted .mp3. Full
  suite: 140/140.

## 2026-09-07#03

- **Fixed: a saved BPM/key vanished from the table on reload, looking
  like the save silently failed.** `core/tag_reader.py`'s `load_tags()`
  never read an existing `TBPM`/`TKEY` frame back into `mp3.bpm`/
  `key_value` -- #01/#02 fixed *writing* those tags, but nothing read
  them back on the next load (a fresh Load Files/Folder, or just
  restarting the app), so a value that genuinely made it to disk still
  disappeared from the BPM/Key columns the moment the file was
  reloaded. It now reads both back (without marking the file dirty --
  reading back what's already on disk isn't an unsaved change).
- **Fixed: a BPM/key-only change showed no visual "unsaved" cue at
  all.** The amber dirty highlight was only ever applied to the
  Title/Artist/Album/etc. columns, never to BPM/Key -- so running
  Detect BPM/Detect Key without touching any text field left the row
  looking completely unchanged even though it genuinely needed saving,
  easy to read as "it thinks this is already applied." The BPM and Key
  cells now get the same amber tint as every other dirty field.
- **Save Tags -> Save File(s)** -- renamed per feedback that "Tags"
  undersold what the button (and Ctrl+S) actually does: open, modify,
  and re-save the real file on disk, not some separate tag store.
- New tests (`test_tag_reader_bpm_key.py`): reading an existing TBPM/
  TKEY frame back into `mp3.bpm`/`key_value` without marking dirty,
  ignoring a malformed TBPM rather than crashing the load, and a full
  detect(-or-set) -> save -> reload-in-a-brand-new-MP3File round trip
  for both fields. Also verified end-to-end with a real
  `QAction.trigger()` scenario across two separate `MainWindow`
  instances (simulating an actual app restart, not just reused
  in-memory state): Detect BPM, confirmed the BPM cell itself shows
  the dirty highlight, Save, confirmed it clears, then a fresh
  `MainWindow` + fresh `load_files()` call on the same path confirmed
  the BPM value and status survive the "restart" intact. Full suite:
  97/97, real fixture untouched throughout.
- Also independently double-checked #01/#02's actual fix reached the
  shipped exe: extracted and disassembled `core.scan_service`'s
  compiled bytecode directly out of the built `mp3redactor.exe`'s PYZ
  archive and confirmed the dirty-marking logic is genuinely there,
  then ran real (unmocked) aubio detection against a synthesized
  120 BPM click track through the full detect -> dirty -> save ->
  on-disk-TBPM pipeline -- it worked correctly. The write-side fix was
  never actually broken; this release's fixes are the read-back and
  visual-feedback gaps that made a working save look like it wasn't
  happening.

## 2026-09-07#02

- **Fixed: a detected key was never actually written to the file** --
  the same gap as #01's BPM fix, same shape of fix: Detect Key now
  marks the file dirty (including a genuine "no key" silent-audio
  result -- keyfinder-cli reports that as success, not a failure, see
  `core/keyfinder_runner.py`), and Save now writes it to the standard
  ID3v2 `TKEY` ("Initial key") frame. A pre-existing `TKEY` from other
  software is left alone unless this app's own Detect Key actually
  completed on that file.
- **The "no output at all" report turned out to be `keyfinder-cli.exe`
  simply not being bundled** -- a built exe with no `tools\` folder
  present reports TOOL MISSING for both Check Integrity and Detect Key
  (see README.md's "Building the .exe" section), which can easily read
  as "nothing happened" rather than an informative status. No code
  change for this half -- it's a distribution/packaging step, not a
  bug -- but the next released build bundles a working
  `keyfinder-cli.exe` so Detect Key works out of the box.
- New tests: `run_key_detection()` marking (and not marking) dirty --
  including the silent-but-OK case, which is dirty-worthy unlike BPM's
  equivalent "nothing detected" case -- and `save_tags()` writing/
  clearing `TKEY` and leaving a pre-existing one alone on a failed
  detection, verified via real ID3 write/independent-mutagen-read round
  trips, plus an end-to-end real-`QAction`-triggered Detect Key -> Save
  scenario against the real `keyfinder-cli.exe` binary (not mocked).

## 2026-09-07#01

- **Fixed: a detected BPM was never actually written to the file.**
  Detect BPM has always populated the table's BPM column and
  `MP3File.bpm` in memory, but `core/tag_writer.py`'s frame map never
  had a BPM entry, so Save silently had nothing to write for it --
  BPM never round-tripped to disk no matter how many times you hit
  Save. Detect BPM now marks the file dirty (same signal a manual
  bulk-edit uses), and Save writes it to the standard ID3v2 `TBPM`
  frame, rounded to the nearest whole beat per the frame's own spec
  (e.g. aubio's `127.6` -> `"128"`). A file's existing `TBPM` tag (from
  other software) is left alone until this app's own Detect BPM
  actually runs on it -- this app has never read `TBPM` on load, so
  there'd be no way to tell "never detected" apart from "detected as
  empty" otherwise.
- New tests: `run_bpm_check()` marking (and not marking) dirty,
  `save_tags()` writing/rounding `TBPM` and leaving a pre-existing one
  untouched -- verified via a real ID3 write/independent-mutagen-read
  round trip, plus an end-to-end real-`QAction`-triggered Detect BPM ->
  Save scenario confirming the row's dirty highlight and the actual
  on-disk frame.

## 2026-09-06#07

- **New "Path" column**, alongside Filename -- shows each file's full
  path, matching the sibling projects. Hideable/reorderable like any
  other column.
- Colors (unsaved-edit row tint, table selection highlight) now come
  from `redactor_common.gui.colors` -- standardized on the epub tool's
  scheme (this project's dirty-row tint already matched it; the table
  selection highlight is new here, this project had none before).
- Removed the "Uncheck All Fields" button from the bulk-edit panel --
  not needed.
- Bumped `redactor_common` to `2026-09-06-06`.

## 2026-09-06#06

- **Toolbar trimmed to the five everyday actions** -- Load Files, Load
  Folder, Save, Apply, Undo. Check Integrity, Detect BPM, and Detect
  Key stay available (unchanged) from the Operations menu and the
  table's right-click context menu, but no longer duplicate themselves
  onto the toolbar.
- **Undo** -- new, via `redactor_common.core.undo.UndoManager`. Covers
  in-memory edits only (currently just the bulk-edit Apply); never
  physical file operations (Save, mp3val Fix), same scope convention
  as the sibling projects. `Ctrl+Z` / Operations menu / toolbar button,
  label reflects what it'll undo (e.g. "Undo Bulk Edit"), bounded to
  the last 5 edits, and clears itself when Load Files/Folder replaces
  the file list wholesale (old snapshots would no longer reach
  anything on screen).
- **Table zoom** -- new "-  100%  +" toolbar control
  (`redactor_common.gui.zoom_toolbar.TableZoomController`), matching
  the epub/cbz tools. Adjusts the table's font size (and re-fits row
  heights); a this-window display preference, not persisted across
  restarts.

## 2026-09-06#05

- **Column management + Genre/Language quick-pick + management
  dialogs** -- the "columns/genres/languages" trio every other
  Redactor-family app already has, built on redactor_common the same
  way (`core/table_settings`, `gui/column_menu`,
  `gui/column_settings_dialog`, `gui/quick_pick_dialog`,
  `gui/manage_list_dialog`):
  - The table's columns are now field-key based, not fixed-index --
    drag a header to reorder, right-click for a show/hide checklist or
    "Add/Remove Columns...", both persisted across restarts
    (`core/settings.py` gained `hidden_columns`/`column_order`/
    `has_column_preference`). Nothing hidden by default -- matches
    this app's existing behavior before column management existed.
  - New **Language** field (ID3 `TLAN`, ISO 639-2 codes --
    `core/mp3_languages.py`), alongside the existing six.
  - Genre and Language each get a "+" quick-pick button next to their
    bulk-edit field: a searchable popup (not a flat menu -- doesn't
    overflow once enough custom entries pile up) over a curated
    default list (`core/mp3_genres.py`'s `COMMON_MP3_GENRES` -- the
    standard ID3v1 genre list; `core/mp3_languages.py`'s
    `DEFAULT_LANGUAGES` -- ~18 common ISO 639-2 codes) plus custom
    entries, individually hideable/restorable via Settings >
    Add/Remove Genres.../Add/Remove Languages.... Picking a value
    replaces the field -- unlike epub's/cbz's semicolon/comma-joined
    multi-value Genre, MP3's TCON is conventionally single-valued in
    practice and nothing else here treats it as a delimited list.
  - Hiding a column also hides that field's row in the bulk-edit panel
    (`TagPanel.set_visible_fields()`, new) and vice versa -- same
    lock-step convention as epub/cbz.
- New tests: `test_mp3_genres.py`, `test_mp3_languages.py`, plus
  expanded `test_settings.py` coverage for the new persisted fields.
  Verified end-to-end via real Qt-driven scenarios (not just unit
  tests): quick-pick a genre and language, Apply, Save, confirm the
  actual `TCON`/`TLAN` frames on disk via mutagen; hide/reorder columns
  and confirm both the panel sync and cross-restart persistence via a
  fresh `load_settings()` call.

## 2026-09-06#04

- Load Files/Load Folder now remember the last directory used and
  start there next time, across app restarts -- previously always
  opened wherever Qt/Windows defaulted to. `core/settings.py` gained
  `last_directory` (persisted the same way `mp3val_path`/
  `keyfinder_cli_path` already are) plus two small pure helpers,
  `resolve_start_directory()` (falls back to "" -- Qt's own default --
  if the remembered directory no longer exists, e.g. an unplugged
  removable drive) and `directory_for()` (the directory to remember
  from whatever was just picked, a file or a folder itself). Same
  semantics as the epub tool's QSettings-based equivalent, adapted to
  this project's plain-configparser persistence.

## 2026-09-06#03

- **Detect BPM now runs across multiple cores in parallel**, same as
  Detect Key already did -- was fully sequential (one file at a time)
  despite aubio's decode+tempo-detection loop being a C extension that
  releases the GIL, confirmed by measurement (~2.8x speedup on an
  8-worker/12-file benchmark of a few-second clips; longer, real-world
  tracks should do better still, since aubio's fixed per-file setup
  overhead shrinks as a fraction of the total). `core/scan_service.
  run_bpm_check()` now dispatches the whole selection to a
  `ThreadPoolExecutor`, same shape as `run_key_detection()`.
  `MainWindow`'s two now share one `_run_concurrent_check_with_progress()`
  helper instead of duplicating the progress-dialog-driving logic twice.
- Fixed a pre-existing, already-failing test found while working on the
  above (unrelated to the parallelism change itself):
  `tests/test_bpm_detector.py`'s tool-missing test relied on aubio
  genuinely not being installed in the sandbox to exercise the
  `ImportError` branch. aubio is now actually installed here, so it was
  taking a different code path entirely (a real file-not-found error
  inside the broad `except`, landing on `STATUS_ERROR` instead of the
  `STATUS_TOOL_MISSING` it asserted) -- no longer testing what it
  claimed to. Now forces the `ImportError` via
  `sys.modules["aubio"] = None` regardless of whether the real package
  happens to be installed.
- New test: `test_scan_service_bpm_check.py`.

## 2026-09-06#02

- Fixed the gap between every Bulk Edit Tags field visibly growing as
  the window is resized taller -- the fields grid had no row stretch
  set anywhere, so Qt spread the extra vertical space evenly into
  every row's gap instead of leaving it as blank space below the last
  field. Fix lives in `redactor_common` (bumped to `2026-09-06-03`) so
  the same latent issue in epub's identically-structured grid gets it
  too.

## 2026-09-06#01

- Bumped `redactor_common` to `2026-09-06-02` -- fixes a stray leading
  comma in the About dialog ("`, ver 2026-...`") caused by this
  project's empty `RELEASE_LABEL`.

## 2026-09-04#11

- `redactor_common` is now a real pip dependency
  ([Erlbon/redactor_common](https://github.com/Erlbon/redactor_common),
  pinned to tag `2026-09-04-10` in `requirements.txt`) instead of a
  vendored copy under `redactor_common/`. This is the actual fix for
  what #10's setWindowModality crash exposed: three projects each
  hand-copying the same files meant a fix in one place didn't reach
  the other two without three separate manual resyncs -- one canonical
  source now, bumped via a deliberate one-line `requirements.txt` diff
  instead. Import paths are unchanged (`from redactor_common.gui...`
  still works, just resolves from site-packages now). No code changes
  needed here beyond removing the vendored folder.

## 2026-09-04#10

- **Detect Key now runs across multiple cores in parallel** instead of
  one file at a time -- each keyfinder-cli invocation is a genuinely
  separate OS process, and it's by far the slowest of the three checks
  (full decode + FFT per file), so this is where parallelism actually
  pays off. `core/scan_service.run_key_detection()` now dispatches the
  whole selection to a `ThreadPoolExecutor` (default: one worker per
  core, capped at the number of files) instead of being called once per
  file the way the other checks are; `MainWindow.run_key_detection()`
  was rewritten to match (drives its progress dialog from
  scan_service's own progress/should_cancel callbacks rather than
  `_run_check_with_progress`'s one-item-at-a-time loop, which would
  have silently defeated the whole point). Verified with 12 real files
  against the actual keyfinder-cli.exe binary: ~7.6x wall-clock speedup
  on this machine, all results correct.
- **Fixed a real, live crash** (found while testing the above with 3+
  files, not caused by it): `redactor_common/gui/progress.py`'s
  `run_with_progress()` called `dialog.setWindowModality(True)` -- a
  bare bool, not the `Qt.WindowModality` enum PyQt6 actually requires
  -- which raised `TypeError` in this PyQt6 version the moment the
  progress dialog was ever actually shown (3+ items). This affected
  every check in this app (Integrity/BPM/Key), not just the new
  parallel path; it just happened to surface here first since it's what
  I was testing with a bigger batch. Fixed upstream in
  [Erlbon/redactor_common](https://github.com/Erlbon/redactor_common)
  and re-synced into this project's vendored copy
  (`REDACTOR_COMMON_VERSION` bumped to `2026-09-04#09`); flagged for
  the epub/video tools too, since they vendor the same file.
- New test: `test_scan_service_key_detection.py`.

## 2026-09-04#09

- Added **key detection** -- via `keyfinder-cli` (shelled out,
  `core/keyfinder_runner.py`; see
  [Erlbon/keyfinder-cli-windows](https://github.com/Erlbon/keyfinder-cli-windows)
  for how the Windows binary is built, since none exists upstream).
  "Detect Key" from the Operations menu, its toolbar button, or
  right-click -- same three places Check Integrity/Detect BPM already
  live. New Key column in the table (`MP3File.key_status/key_value/
  key_message` were already reserved fields, now actually populated).
  A silent file (genuinely no key) is reported OK with an explanatory
  tooltip, not as an error.
- Fixed `core.scan_service.save_dirty_tags()`: its docstring already
  claimed non-dirty files are skipped, but the code saved every file it
  was given regardless -- harmless today (the only caller already
  pre-filters to dirty files) but now actually does what it says.
- New test: `test_keyfinder_runner.py`.

## 2026-09-04#08

- Added **basic bulk tag editing** -- Title/Artist/Album/Track/Year/Genre
  -- the mp3tag-style workflow every sibling Redactor project uses,
  built on the same `redactor_common` pieces the epub tool's tag panel
  uses (`collapsible_splitter`, `progress`, `error_summary`,
  `action_factory`):
  - `core/fields.py`: single source of truth for the editable fields,
    same pattern as the epub tool's (trimmed down -- no covers,
    genre/language pickers, or external lookups yet).
  - `core/tag_writer.py`: writes tags back via mutagen (the write
    counterpart to `core/tag_reader.py`'s read side, same ID3 frames).
    Blanking a field and saving removes that frame entirely rather than
    writing it empty -- how you clear a tag.
  - `MP3File.apply_tags()` / `.dirty` (`core/mp3_file.py`): in-memory
    edit + dirty tracking, mirroring the epub tool's
    `EpubBook.apply_metadata()`/`.dirty`.
  - `gui/tag_panel.py`: the bulk-edit panel itself -- select rows, tick
    a field (or just start typing -- that ticks it too), Apply to the
    selection. Shows "<multiple values>" (scroll to cycle through and
    pick one) when the selection disagrees on a field.
  - `gui/main_window.py`: panel lives in a collapsible splitter next to
    the file table (Panel toolbar button to minimize/restore); table
    gained Track/Year/Genre columns so applied edits are visible, not
    just Title/Artist/Album; dirty rows highlighted amber; **Save Tags**
    (Ctrl+S, File menu) writes every dirty file to disk, reporting any
    per-file failures; confirms before discarding unsaved edits (Load
    Files/Folder, window close).
  - New tests: `test_mp3_file.py`, `test_tag_writer.py` (the latter uses
    a real tiny MP3 fixture, `tests/fixtures/tiny.mp3`, round-tripping
    through actual mutagen rather than mocking it).

## 2026-09-04#07

- **Check File Integrity** and **Detect BPM** now operate on the table's
  current **selection only**, matching Fix's existing behavior, instead
  of silently running across every loaded file. Menu/toolbar/context-menu
  labels reworded ("...Selected Files...") to make that explicit.
- The "nothing to run on" message now distinguishes no files loaded
  ("Load some files first") from files loaded but none selected
  ("Select one or more files in the table").
- `keyfinder-cli.exe` build/distribution moved out to its own repo:
  [Erlbon/keyfinder-cli-windows](https://github.com/Erlbon/keyfinder-cli-windows)
  (there's no prebuilt Windows binary upstream, and the build needs
  vcpkg + a ~120MB FFmpeg dev package -- keeping that out of this repo).
  v1.2.0 is published there as a GitHub Release with `keyfinder-cli.exe`
  + its 4 DLLs attached. README's build step 1 updated accordingly.

## 2026-09-04#06

- Added branding icon: `assets/icon.ico` / `icon.png`, turned-m glyph on
  a dark rounded square (matches "The \u026fP3 Redactor"). Set as the
  app/window icon (`main.py`, `gui/main_window.py`) and bundled into the
  build via PyInstaller's `--icon` flag.
- Fixed mp3val being able to pop up (or flash) its own console window
  even though this app is built `--windowed` -- same class of bug the
  epub tool hit with Calibre (v35). New `core/subprocess_utils.py`
  supplies Windows-only `CREATE_NO_WINDOW` kwargs, applied to every
  `subprocess.run()` call in `core/mp3val_runner.py`.
- Added a **Locate External Tools** dialog (`gui/external_tools_dialog.py`,
  Settings menu), mirroring the video tool's ffmpeg/MKVToolNix locator:
  per-tool Browse/Clear + live found/not-found indicator, auto-detect
  via PATH as the default. Covers mp3val now; keyfinder-cli's field is
  present ahead of key detection landing so the dialog doesn't need a
  second layout pass.
- `core/tool_locator.find_tool()` gained an `override` parameter (the
  user's manual path from that dialog) tried before the bundled-tools/
  PATH search; an override that doesn't exist is reported NOT FOUND
  rather than silently falling back, so the dialog's indicator stays
  honest. Threaded through `mp3val_runner` and `scan_service`'s
  integrity check/fix functions as `override_path`/`mp3val_path`.

## 2026-09-04#05

- Swapped `aubio` for `aubio-ledfx` in requirements.txt -- plain `aubio`
  is source-only on PyPI (no Windows wheels ever), so it always needed
  MSVC Build Tools to install on Windows. `aubio-ledfx` is a maintained
  fork shipping prebuilt Windows wheels (including for newer Python
  versions upstream has never built for). Same module name (`import
  aubio`), no code changes -- see `core/bpm_detector.py` and
  `README.md` for the provenance note (third-party fork, not the
  canonical aubio release).
- `build_exe.bat` ported from the working epub-tool script: step-by-step
  failure checks, `python -m PyInstaller`, no test run baked into the
  build. `mp3val.exe`/`keyfinder-cli.exe` copied into `dist\tools`
  after the PyInstaller build rather than bundled via `--add-data`,
  since `core/tool_locator.py` looks for them next to the exe, not in
  a onefile build's runtime-extracted temp folder.
- Added `bump_version.py` (same date/counter logic as the epub tool).
- `pytest` added to requirements.txt as an explicit dev dependency.

## 2026-09-04#03

- Added a **Settings** menu/dialog (`gui/settings_dialog.py`, backed by
  `core/settings.py`, persisted as `settings.ini` next to the app).
- New toggle: **delete .bak backup files after a successful fix** (mp3val's
  `-nb` flag) -- **off by default** (backups kept), opt-in via Settings.
  Threaded through `fix_integrity()` / `run_integrity_fix()`.
- The Fix confirmation dialog's wording now reflects whichever backup
  behavior is currently active.
- `core/settings.py` deliberately avoids Qt (configparser-based, `.ini`)
  so it stays unit-testable without PyQt6, same as the rest of `core/`.

## 2026-09-04#02

- Added file-integrity **fixing**, via `mp3val -f` (`core.mp3val_runner.fix_integrity`,
  `core.scan_service.run_integrity_fix`) -- a separate, deliberate action from
  Check, not folded into it, since it mutates files on disk.
- Fix operates on the table's current **selection only**, not all loaded
  files -- a targeted action, not a blanket one.
- Confirmation dialog before fixing, noting mp3val's automatic `.bak`
  backup and that not every issue is fixable (status can still come back
  WARNING/ERROR after a fix attempt).
- Available from the Checks menu and the table's right-click context menu.

## 2026-09-04#01

- Initial project scaffold.
- File table (Filename/Title/Artist/Album/Integrity/BPM) with row-to-file
  mapping via `Qt.UserRole`.
- Load Files / Load Folder (recursive, case-insensitive `.mp3` match, dedup).
- Tag reading via mutagen (title/artist/album/track/year/genre/duration/
  bitrate/cover-presence).
- File integrity check via `mp3val` (shelled out; reports OK/WARNING/ERROR,
  or TOOL MISSING when the binary isn't bundled or on PATH).
- BPM detection via `aubio`'s Python bindings (in-process; falls back to a
  median inter-beat-interval estimate if `get_bpm()` isn't reliable yet;
  reports TOOL MISSING when aubio isn't installed).
- Progress dialog for load/check operations.
- Crash logging (global excepthook + faulthandler), installed first thing
  in `main()`.
