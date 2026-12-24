# The ɯP3 Redactor (MP3 Redactor)

The MP3 Redactor is a desktop program for Windows and Linux. It edits the tags of many MP3 files at the same time,
checks the files for damage and fills in missing tags. It works like mp3tag: open a folder, select files and change them
together.

Screenshots: [erlbon.github.io/mp3redactor](https://erlbon.github.io/mp3redactor/). The changes in each version are in
[CHANGELOG.md](CHANGELOG.md).

## Download

Get the files from the [latest release](https://github.com/Erlbon/mp3redactor/releases/latest):

| File | What it is |
| --- | --- |
| `mp3redactor-setup.exe` | The Windows installer. It installs the program for you alone and needs no administrator rights. |
| `mp3redactor.exe` | The program as one Windows file. It runs from any folder. |
| `mp3redactor-linux-x86_64.tar.gz` | The Linux program (x86_64). Unpack it, then run `mp3redactor`. |

## What it can do

- Edit the tags and covers of many files at the same time.
- Check and fix MP3 files, and measure tempo, musical key and loudness.
- Look up tags on MusicBrainz and Discogs, and get lyrics and covers.
- Find duplicates.
- Rename files and move them into folders from their tags, or read tags from file and folder names.
- Convert FLAC, WAV, OGG, M4A and other audio files to MP3.
- Make M4B audiobooks with chapters.
- Write folder notes for the Pluteus media server.
- **Redact**: do a saved list of checks, lookups and fixes in one step.
- Do most of this from the command line too.

[ABOUT.md](ABOUT.md) describes each function, all the menus and the command line. The program shows the same page in
**Help > About**.

## What you need

- Windows or Linux on a 64-bit PC (x86_64).
- ffmpeg and ffprobe for **Deep Check Integrity**, **Measure Loudness**, conversion to MP3 and audiobooks.
- (Optional) fpcalc, to identify songs by their sound.
- (Optional) A free Discogs token, for lookups on Discogs.

The program does not include ffmpeg, ffprobe or fpcalc. **Tools > External Tools** has the download links, and you can set
the path of each tool there.

> [!WARNING]
> Make a backup copy of your music first. **Save All** and **Redact** change your files on disk.
>
> - **Save All** keeps no copy of the old file. See [How to go back after a save](#how-to-go-back-after-a-save).
> - **Redact** sends the original of each changed file to the Recycle Bin (Trash on Linux). **Undo** does not reverse
>   **Redact**.

## Edit tags

1. Select **File > Open Folder** (Ctrl+Shift+O). The program also opens the subfolders.
2. Select the files in the table.
3. Type the new values in the side panel. The program ticks each field that you change.
4. Press **Apply to N Selected** (Ctrl+Enter). Nothing is on disk yet, and **Edit > Undo** (Ctrl+Z) still works.
5. Select **File > Save All** (Ctrl+S). This writes the changes to your files (see the warning above).

### How to go back after a save

- While the same files stay in the list: select **Edit > Undo**, then **File > Save All**. This brings back the text
  tags, but not a cover that you saved.
- Later: use **Tools > History**. It works only if you switched it on before the save, and it keeps no covers.

## Redact

> [!WARNING]
> Look at the steps before you start. **Redact** starts at once when files are selected, and it saves each changed file in
> place. To go back, restore the original from the Recycle Bin. On a drive without a
> Recycle Bin (a network share or a removable drive), the original stays beside the new file as
> `<name>.redact-orig.mp3`.

1. Select **Edit > Edit Redact Recipe** and tick the steps that you want.
2. Save the files that you changed. **Redact** skips files with unsaved changes.
3. Select the files in the table.
4. Select **Edit > Redact** (Ctrl+Shift+E).
5. Read the report. It lists the guesses that the program did not apply under **Needs review**.

## Command line

The same program is also a command-line tool: `mp3redactor info`, `set`, `rename`, `move`, `convert`, `redact`,
`analyze`, `m4b` and `notes`. All the commands and options are in [ABOUT.md](ABOUT.md#command-line).

> [!WARNING]
> Preview a command with `--dry-run` before you run it on your files. The command line asks no questions, and it has no
> **Undo**. `set` and `analyze --save` change your files in place and keep no copy.

## Help and contact

- Questions, bugs and ideas: [open an issue](https://github.com/Erlbon/mp3redactor/issues).
- To run the program from source or to work on the code: [docs/DEVELOPING.md](docs/DEVELOPING.md).

## Licence

[GNU General Public License v3.0 or later](LICENSE). [CREDITS.md](CREDITS.md) names the projects that this program uses.
