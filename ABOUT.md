# The ɯP3 Redactor (MP3 Redactor)

The MP3 Redactor is a desktop program for Windows and Linux. It edits the tags of many MP3 files at the same time,
checks the files for damage and fills in missing tags. It works like mp3tag: open a folder, select files and change them
together.

The first letter of the name is "ɯ", a turned "m". The sister programs also turn a letter: The ƎPUB Redactor and The
Ʌideo Redactor.

## What it can do

- **Edit tags and covers** of many files from one side panel.
- **Check files**: damage (with a fix), tempo (BPM), musical key and loudness.
- **Look up** tags on MusicBrainz and Discogs, lyrics on LRCLIB, and covers.
- **Find duplicates** in the open files.
- **Rename and move** files from their tags, or read tags from file and folder names.
- **Redact**: do a saved list of checks, lookups and fixes in one step.
- **Convert** other audio formats to MP3.
- **Make M4B audiobooks** with chapters.
- **Create notes** for the Pluteus media server.
- **Keep a history** of tag changes, so that you can restore old values.

## What you need

Some functions use separate programs. The MP3 Redactor does not include them. **Tools > External Tools** has the
download links, and you can set the path of each program there.

| Program | Needed for |
| --- | --- |
| ffmpeg, ffprobe | Deep check, loudness, conversion to MP3, M4B audiobooks. |
| fpcalc (Chromaprint) | (Optional) To identify songs by their sound. |
| mp3val, keyfinder-cli | (Optional) The checks are built in. The program uses these two only if its own version fails. |

If a program is missing, the check shows TOOL MISSING. Lookups on Discogs need your own Discogs token (**Tools > API
Keys**).

## Opening files

You can open files in four ways:

- **File > Open Files** (Ctrl+O).
- **File > Open Folder** (Ctrl+Shift+O).
- By dropping files or folders on the window.
- By naming them when you start the program: `mp3redactor.exe D:\Music`.

Each way replaces the list with the files that you opened. **File > Include Subfolders** is on by default. Switch it off
to open only the folder itself. **View > Refresh List** (F5) finds files that are new in the folder.

If a folder has no MP3 at all but has other audio files, the program offers to convert them.

**Edit > Filter List** (Ctrl+F) shows only the files whose name, title, artist, album or path contains a text. Actions then
use only the files that show. An empty text shows all the files again.

## Editing and saving tags

The side panel has the tag fields: title, artist, album artist, album, track, disc, year, genre, composer, comment and
language. It also has the "advanced" fields of mp3tag, such as sort names, MusicBrainz ids, publisher, catalogue number and
release country.

> **Warning:** Check your changes before you save. **Save All** writes them into your files at once and keeps no copy of
> the old files. A cover that you saved cannot come back.
>
> There are two ways to get old text tags back:
>
> - While the same files stay in the list, select **Edit > Undo**, then **File > Save All**. **Undo** stops working when you
>   open other files, refresh the list, remove files from it or use **Redact**.
> - Use **Tools > History**, if you switched it on before the save.

1. Select the files in the table.
2. Type the new values in the side panel. The program ticks each field that you change.
3. Press **Apply to N Selected** (Ctrl+Enter). The changed rows get a colour.
4. (Optional) Select **Edit > Undo** (Ctrl+Z) to go back.
5. Select **File > Save All** (Ctrl+S).

If you click other files before you press **Apply to N Selected**, the program does not lose what you typed. It applies the
values to the files that you were editing, as one **Undo** step. The program asks before it discards changes that you did
not save.

These functions also change the list only, until you save:

- **Search and Replace** and **Change Case**. Search and Replace on the file name is different: it renames the files on disk
  at once.
- **Auto-Number**. Its preset **Number Tracks** numbers the tracks from 1 in table order.
- **Tidy Whitespace**. It finds spaces at the start or end, double spaces, tabs, line breaks and invisible characters in
  the tags. It shows them with visible marks and changes only the values that you tick. Comment and Lyrics keep their line
  breaks.

### Covers

The Cover column shows small pictures, and the side panel shows a larger one. With **Metadata > Cover** you can set a cover
from an image file, or from the `cover.jpg`, `folder.jpg` or `front.jpg` beside each file. You can also remove or export a
cover.

## Checking files

| Check | What it does |
| --- | --- |
| **Check Integrity** | Finds errors in the MP3 data, with the same checks as mp3val. |
| **Deep Check Integrity** | Decodes the whole file with ffmpeg to find damage. This is slow. |
| **Detect BPM** | Measures the tempo. |
| **Detect Key** | Finds the musical key, with the same method as keyfinder-cli. |
| **Measure Loudness** | Measures the loudness. The program saves it as ReplayGain, for a target of -18 LUFS. |

The results go into the files when you save. A later check then shows when the file was last checked. The new BPM, key and
loudness replace the values that the file had, and **Undo** does not bring those back.

### Fixing damage

> **Warning:** Look at **Tools > Preferences > Fixing** before you fix files. **Fix Integrity Issues** changes the files on
> disk at once, and **Undo** does not reverse it.
>
> - By default, the program keeps the original beside the new file as `<name>.mp3.bak`. To go back, delete the new file and
>   remove `.bak` from the name of the original.
> - If you tick **Delete .bak backup files automatically after a successful fix**, the program deletes the original for good.
>   It does not go to the Recycle Bin, and you cannot get it back.

Select the files, then **Analyze > Fix Integrity Issues**. Some problems have no fix, and those files still show WARNING or
ERROR after it.

### The colours of the Bitrate column

- **Yellow** is poor quality: below 128 kbps, or a stereo file under 32 kHz.
- **Green** is good enough.
- **No colour** means that the quality is unknown.

For a file with a variable bitrate, the program uses the average. Point at a cell to see the reason. You can change the
limit in **Tools > Preferences > Table colours**. **Convert to MP3** tells you which colour your bitrate gets.

### Duplicates

**Analyze > Find Duplicates** compares all the open files. It finds three kinds:

- the same audio (the tags do not count);
- the same MusicBrainz recording;
- the same artist, title and length.

Each group shows why the files match. The program selects nothing for you, and it remembers **Not Duplicates**. The files
that you delete there go to the Recycle Bin (Trash on Linux).

## Looking up tags, lyrics and covers

The lookups are in **Metadata > Look Up**:

- **MusicBrainz**, online. With fpcalc, it also identifies songs by their sound (AcoustID).
- **MusicBrainz (Local Database)**, offline. You build the database from the free MusicBrainz data in **Tools > MusicBrainz
  Database Setup**.
- **Discogs**, with your own token.
- **Lyrics**, from LRCLIB.

If you know the album, paste its link into the **Link** box. The program then uses that release. MusicBrainz links (release
or release group) and Discogs links (release or master) work.

For MusicBrainz and Discogs you see each match before the program applies it. If a new value would replace an old one, the
program asks. Two results replace the old value without this question:

- **Lyrics** replaces the lyrics that a file has. **Undo** does not bring them back.
- **Save Cover**, in the lookup window, replaces the cover that a file has. Switch it off to keep your covers.

Nothing is on disk until you save. To drop these results, open the files again and do not save.

## Redact

**Redact** does a saved list of steps, the recipe, on your files. It uses the selected files. If you selected none, it asks,
and then it uses all the files that show in the list.

> **Warning:** Look at the recipe before you start. If files are selected, **Redact** starts at once and saves each changed
> file in place. **Undo** does not reverse it.
>
> - To go back, restore the original from the Recycle Bin.
> - On a drive without a Recycle Bin (a network share or a removable drive), the original stays beside the new file as
>   `<name>.redact-orig.mp3`.

1. Select **Edit > Edit Redact Recipe** and tick the steps that you want.
2. Save the files that you changed. **Redact** skips files with unsaved changes.
3. Select the files in the table.
4. Select **Edit > Redact** (Ctrl+Shift+E).
5. Read the report.

The program applies a guess only if it is certain enough. You set this limit in the recipe (90% by default). The report
lists the weaker guesses under **Needs review**, and the program does not apply them.

| Step | On by default | What it does |
| --- | --- | --- |
| Tidy whitespace in tags | Yes | Removes stray spaces and invisible characters. |
| Integrity check (mp3val) | Yes | Checks the file. **Fix problems** is on by default. |
| Detect BPM | Yes | Writes the tempo. It keeps a BPM that the file has, unless you tick **Replace an existing BPM tag**. |
| Detect key | Yes | Writes the musical key. It keeps a key that the file has, unless you tick **Replace an existing Key tag**. |
| Measure loudness (ReplayGain) | Yes | Writes the gain for -18 LUFS. |
| Deep check (ffmpeg full decode) | No | Decodes the whole file to find damage that mp3val misses. |
| Fill empty tags from the folder path | Yes | Reads tags from the folder names, for files under your library folder. |
| Fill missing tags (MusicBrainz / AcoustID) | Yes | Looks up the album, and the sound if you have fpcalc. |
| Fill missing tags (Discogs) | Only with a saved token | Looks up the album on Discogs. |
| Add missing cover art | Yes | Tries an image in the folder, then the Cover Art Archive, then Discogs. |
| Fetch lyrics | Yes | Uses LRCLIB, and only a result with the same artist and title. |
| Rename by saved pattern | Only after you used a pattern | Renames the file with your last rename pattern. |
| Move into library folders | No | Moves the file into your library folder. |

When the integrity step fixes a file, it also leaves mp3val's backup beside it as `<name>.mp3.bak`. The automatic delete
option in **Tools > Preferences > Fixing** stops this. The `.redact-orig.mp3` and `.bak` files are copies of your originals.
Delete them yourself when the result is correct. The program never shows them in the list.

**File > Undo Last Rename** reverses the renames and moves that **Redact** made.

## Renaming, moving and deleting files

**File > Rename / Export / Move** (Ctrl+E) makes names from the tags, with a pattern such as `%track% - %artist% - %title%`. It
can do three things:

- rename the files in their folder;
- copy them, with new names, to another folder;
- move them into folders under your library folder.

> **Warning:** Look at the preview of the new names before you continue. The program renames or moves the files on disk at
> once, and **Edit > Undo** does not reverse it. To go back, select **File > Undo Last Rename**.

A name that is taken gets a number, such as `(2)`. **Metadata > Parse Filename / Field** (Ctrl+I) does the opposite: it reads
tags from the names of files and folders, or from another tag.

> **Warning:** Check the list of files before you delete. **File > Delete Files (Recycle Bin)** (Shift+Del) removes the
> selected files from the disk. To get them back, restore them from the Recycle Bin. On a drive without a Recycle Bin, the
> program deletes nothing and tells you why.

The program does not delete a file with unsaved changes. The Del key asks what you want: **Remove from List** (the files stay
on disk), **Delete Files (Recycle Bin)** or **Cancel**.

## Converting to MP3

**File > Import and Convert** makes MP3 files from FLAC, WAV, OGG, M4A, AAC, WMA, Opus and AIFF files. Each new file goes
beside its original. If an MP3 with that name exists, the program skips the file.

> **Warning:** Look at **Tools > Preferences > Conversion** before you convert. This page decides what happens to your
> originals. By default they stay where they are. If you choose the Recycle Bin, restore them from there to go back. If you
> choose the quarantine folder, move them back from there. By default it is
> the folder `converted originals <date>` beside the originals.

The page has these choices:

- What the program does when you open such files: ask, convert automatically with a report, or never convert.
- What happens to the original: it stays, it goes to a quarantine folder with an undo log, or it goes to the Recycle Bin.
- If the conversion starts as a dry run. A dry run lists what would happen and changes nothing.

The program moves an original only after a check: the MP3 must open, and its length must be the same within 1.5 seconds. It
does not move an original that changed in the last 10 minutes. You can change this time on the same page.

## M4B audiobooks

**File > Create M4B Audiobook** joins the selected MP3 files into one `.m4b` file with a chapter for each file. Files from
several folders make one book for each folder. The program can look up the book on Audible and Open Library, and it can use
the folder layout of Audiobookshelf. The MP3 files do not change.

> **Warning:** Check the name of the audiobook before you answer **Yes** to "Replace it?". The new audiobook takes the place of
> the old one. The old one goes to the Recycle Bin. If that fails, it stays beside the new one as
> `<Title> (previous).m4b`.

## Create Notes

**Tools > Create Notes** writes short drafts of the Markdown notes that the Pluteus media server shows beside a folder:

| Note | For |
| --- | --- |
| `artist.md` | An artist folder. |
| `album.md` | An album folder. |
| `about.md` | A genre or collection folder. |

1. Select **Tools > Create Notes**.
2. Choose the folder in the list. The first choice is ticked.
3. Tick what to create: *Genre / collection notes*, *Artist notes* (the default) or *Album notes*. Artist notes need no
   album lookups. Album notes are slower.
4. Wait for the lookups. If you press **Cancel**, you can still look at the results so far.
5. Look at each note on the review page.
6. Click **Write note**, or **Write N ticked notes** in the list view.

You can also right-click files and select **Create Notes for This Folder**. It uses the album folder and the artist folder of
each selected file.

The lookups use MusicBrainz, Wikipedia and, with a saved token, Discogs. The review page works like this:

- It shows one note at a time, or a list with tick boxes. You can switch between the two.
- The certain matches are ticked.
- You cannot tick an uncertain match until you choose one of its candidates, or the kind of folder.
- After you write artist notes, it offers **Create the album notes for these artists too**.

Nothing is on disk until you click a write button. The program never replaces a note that you edited or that another person
wrote. Each new note is a draft (`status: draft`).

> **Warning:** Compare the old and the new text before you update notes. **Also review notes made by an older version** offers
> new text for notes that this program wrote before. The old note goes to the Recycle Bin, and you can restore it from
> there. A network drive has no Recycle Bin, so the program refuses the update there. To permit it, set a backup folder in
> **Tools > Preferences > Library**.

## History

**Tools > History** shows the tag changes that the program wrote to your files, with the old and the new values. You can
restore the old values even after you closed the program.

History is off by default. The program records nothing until you switch it on. Do this in **Tools > Preferences > History**,
or answer **Yes** when you open **Tools > History** the first time.

To go back: select the change, then click **Restore Old Values**.

| Question | Answer |
| --- | --- |
| What does it record? | The text tags that **Save All**, **Redact**, a restore and the command line's `set` change. Also the notes that you write. |
| What does it not record? | The old covers, and the old BPM, key and loudness. It does not record converted files. |
| How long does it keep them? | 90 days, and at most 50,000 changes. |
| Where is it? | In `mp3redactor_journal.jsonl`, beside the settings file. The settings file is beside the program. |
| What if I rename or move a file? | The history follows the file, if this program renames or moves it. |
| How do I undo a note? | Select it and click **Undo Note**. A new note goes to the Recycle Bin. An updated note gets its old text back. This works only if nobody changed the note. |

**File > Export Settings** and **Import Settings** also carry the on/off switch. If you import a file with history on, the
program starts to record on this computer.

> **Warning:** Make sure that you do not need the old values before you select **Delete History** in **Tools > Preferences >
> History**. You cannot restore old tags without it. The history file goes to the Recycle Bin.

## Menus and shortcuts

**View > Command Palette** (Ctrl+K) finds each menu item by its name.

| Menu | Item | Shortcut | Notes |
| --- | --- | --- | --- |
| File | Open Files… | Ctrl+O | |
| File | Open Folder… | Ctrl+Shift+O | |
| File | Include Subfolders | | Also a box on the toolbar. |
| File | Import and Convert… | | |
| File | Create M4B Audiobook… | | |
| File | Play | Ctrl+P | Plays the one selected file. Also a button on the toolbar and in the side panel. |
| File | Save All | Ctrl+S or Ctrl+Shift+A | |
| File | Rename File… | F2 | Renames the one selected file. |
| File | Undo Last Rename | | |
| File | Rename / Export / Move… | Ctrl+E | |
| File | Export Settings…, Import Settings… | | |
| File | Remove from List, Clear List | | The files stay on disk. |
| File | Delete Files (Recycle Bin)… | Shift+Del | Asks first. |
| (Delete key) | Remove from List or Delete Files (Recycle Bin) | Del | Asks which one you want. |
| File | Exit | Alt+F4 | |
| Edit | Undo, Redo | Ctrl+Z, Ctrl+Y | |
| Edit | Apply to N Selected | Ctrl+Enter (the menu shows Ctrl+Return) | |
| Edit | Redact | Ctrl+Shift+E | |
| Edit | Edit Redact Recipe… | | |
| Edit | Search and Replace… | Ctrl+H | |
| Edit | Change Case… | | |
| Edit | Auto-Number… | | |
| Edit | Filter List | Ctrl+F | |
| Edit | Tidy Whitespace… | | |
| View | Show Metadata Panel | | |
| View | Zoom In, Zoom Out, Reset Zoom | Ctrl++, Ctrl+-, Ctrl+0 | |
| View | Refresh List | F5, Ctrl+R | |
| View | Command Palette… | Ctrl+K | |
| Metadata | Parse Filename / Field… | Ctrl+I | |
| Metadata | Look Up > MusicBrainz…, MusicBrainz (Local Database)…, Discogs…, Lyrics | | |
| Metadata | Edit Lyrics… | | For the one selected file. |
| Metadata | Cover > Set from Image File…, Set from Folder Image | | |
| Metadata | Cover > Get from MusicBrainz…, Get from Discogs… | | |
| Metadata | Cover > Remove Cover, Export Cover to Image File… | | |
| Analyze | Check Integrity, Fix Integrity Issues…, Deep Check Integrity… | | |
| Analyze | Detect BPM, Detect Key, Measure Loudness | | |
| Analyze | Find Duplicates… | | Compares all the open files. |
| Tools | Create Notes… | | |
| Tools | Preferences… | Ctrl+, | |
| Tools | API Keys…, External Tools…, MusicBrainz Database Setup… | | |
| Tools | Columns…, Genres…, Languages… | | |
| Tools | History… | | |
| Help | Changelog…, Credits…, Check for Updates…, About The ɯP3 Redactor | | |

In the table you can also:

- right-click files for the most common items, and for **Open in Default App**, **Open Containing Folder** and **Copy Path**;
- double-click a file name to rename the file, or a Lyrics cell to edit the lyrics;
- click a column header to sort, drag it to move the column, or right-click it to show and hide columns.

## Command line

The program file (`mp3redactor.exe`, or `python main.py` from source) is also the command line:

- If the first word after it is a command name, the program runs that command and opens no window.
- With no command, the window opens as usual.
- With a file or folder (`mp3redactor.exe D:\Music`), the window opens and shows it, like **File > Open Folder**.

`mp3redactor --help` lists the commands. `mp3redactor COMMAND --help` lists the options of one command.

> **Warning:** Preview each command with `--dry-run` before you run it on your files. The commands ask no questions and have no
> **Undo**. `set` and `analyze --save` change your files in place and keep no copy of the old files. `analyze` has no
> `--dry-run`: run it without `--save` to see the results first.

```
mp3redactor info     PATH...  [--fields LIST | --all]
mp3redactor set      PATH...  -s FIELD=VALUE ... [--clear FIELD ...] [-n]
mp3redactor rename   PATH...  [-p PATTERN] [--zero-pad N] [--ascii] [-n]
mp3redactor move     PATH...  -p PATTERN [--root FOLDER] [--copy] [--zero-pad N] [--ascii] [-n]
mp3redactor convert  PATH...  [--bitrate KBPS] [--trash-original] [-n]
mp3redactor redact   [PATH...] [-n] [--recipe FILE] [--enable STEP] [--disable STEP] [--threshold N]
                               [--trash-dir FOLDER] [--list-steps]
mp3redactor analyze  PATH...  [--integrity] [--deep] [--bpm] [--key] [--loudness] [--save]
mp3redactor m4b      PATH...  [--into FOLDER | --library FOLDER | --file FILE] [--bitrate KBPS] [--sidecar]
                               [--replace] [--title T] [--author A] [--narrator N] [--series S] [--series-number N]
                               [--year Y] [--publisher P] [--language L] [--description D] [--cover IMAGE]
                               [--lookup] [--region STORE] [--min-score N] [-n]
mp3redactor notes    PATH...  [--kind artist|album|genre|both|all] [--write] [--include-uncertain] [-n] [--discogs always|fallback|never] [--no-discogs] [--no-singles] [--norwegian-numbers] [--genres FOLDER=GENRE,GENRE] [--link FOLDER=URL] [--no-cache] [--update] [--update-legacy] [--show-drafts] [-R]
```

The command line uses the same code as the window, so the results are the same. It also uses the same settings:

- the settings file, `mp3redactor_settings.ini` beside the program. It holds the saved Redact recipe, the library folder,
  the paths of the tools and the M4B quality;
- the same secure store for the API keys.

The command line does not have every function of the window. It has only the commands on this page.

### Options every command has

| Option | Meaning |
| --- | --- |
| `PATH...` | One or more MP3 files, folders or wildcards (`D:\Music\Queen*.mp3`). See the list under this table. |
| `-R`, `--no-recurse` | For a folder, use only the files directly in it. |
| `--json` | Print one JSON document on stdout, not text (see "JSON output"). Nothing else goes to stdout. |
| `-q`, `--quiet` | Show no progress lines and no warnings on stderr. Errors still show. |
| `-o FILE`, `--output FILE` | Write the result to FILE, not to stdout: the text, or with `--json` the JSON document. The file is complete when the program ends. This is the reliable way for a script to read a result. |
| `-n`, `--dry-run` | Show what would happen and change nothing. The commands that change files have it: `set`, `rename`, `move`, `convert`, `redact`, `m4b` and `notes`. |
| `-h`, `--help` | Help for the program or for one command. |
| `--version` | The version. Use it without a command. |

How the program reads `PATH`:

- In a folder, it searches all the subfolders for `.mp3` files. `convert` searches for the other audio formats.
- It always uses a file that you name.
- It reports a path that matches nothing. If no path matches, the command stops with exit code 2.
- A name with `[` or `]` is a normal name, not a wildcard.
- A wildcard finds only files with the correct extension, like a folder.
- It does not follow a link or junction inside a folder.

If there is more than one file, progress lines (`[3/20] name.mp3`) go to stderr.

### info

`mp3redactor info PATH... [--fields LIST | --all]`

Shows the length, the bitrate and the tags of each file, and whether it has a cover. It changes nothing.

| Option | Meaning |
| --- | --- |
| `--fields LIST` | The tag fields to show, with commas between them: `--fields artist,album,year`. Default: `title, artist, album, track, year`. |
| `--all` | Show every tag field that has a value. |

The list has only fields with a value. The exit code is 1 if the program could not read a file.

### set

`mp3redactor set PATH... -s FIELD=VALUE [-s ...] [--clear FIELD ...] [-n]`

Sets or empties tag fields and saves each file in place. An empty value removes the tag.

> **Warning:** Run the command with `-n` first. It replaces the old values in your files and keeps no copy. You can restore
> them only with **Tools > History**, and only if history was on before (**Tools > Preferences > History**).

| Option | Meaning |
| --- | --- |
| `-s FIELD=VALUE`, `--set FIELD=VALUE` | Set a field. Repeat it for more fields. |
| `--clear FIELD` | Empty a field. Repeat it for more fields. |
| `-n`, `--dry-run` | Show the old and the new value of each field, and save nothing. |

The fields are: title, artist, albumartist, album, track, discnumber, year, genre, composer, comment, language, albumsort,
artistsort, albumartistsort, acoustid_fingerprint, itunesadvisory, musicbrainz_albumid, musicbrainz_trackid, publisher,
catalognumber, releasecountry.

Capital letters do not matter. You can write a name in four ways: `albumartist`, `Album Artist`, `album_artist` or
`album-artist`.

The program checks the fields and values before it changes a file. A bad one stops the command with exit code 2:

- `track` and `discnumber`: a number, or number/total (`3`, `3/12`), with the digits 0-9.
- `year`: `YYYY`, `YYYY-MM` or `YYYY-MM-DD`.
- `language`: a code of three letters (`eng`, `nor`, `deu`). The program saves it in small letters.
- `itunesadvisory`: `0` (none), `1` (explicit) or `2` (clean).
- No value can hold a control character. Only `comment` can hold a line break or a tab.

If you give the same field to `-s` and `--clear`, `--clear` wins.

The result of each file is `changed`, `unchanged` (it had these values), `planned` (dry run) or `failed`.

### rename

`mp3redactor rename PATH... [-p PATTERN] [--zero-pad N] [--ascii] [-n]`

Gives each MP3 file a new name from its tags, in the same folder. It never replaces another file: a name that is taken gets
`(2)`, `(3)` and so on. A change of capital letters only (`song` to `Song`) counts as a rename.

> **Warning:** Run the command with `-n` first. The command line has no undo for a rename, and **File > Undo Last Rename** in
> the window does not know about it.

| Option | Meaning |
| --- | --- |
| `-p PATTERN`, `--pattern PATTERN` | The new name without `.mp3`, with `%field%` tokens. Default: `"%track% - %artist% - %title%"`. Put it in quotes, so that the shell does not change the `%` signs. |
| `--zero-pad N` | Write the track number with N digits (`--zero-pad 2` gives `03`). `--zero-pad 0` switches it off. Default: the choice saved in the Rename window. |
| `--ascii` | Use only plain letters: é becomes e, æ becomes ae, and other symbols go away. It is also on if the Rename window has it saved. |
| `-n`, `--dry-run` | Show the new names, and rename nothing. |

About the pattern:

- The tokens are the field names of `set`: `%artist%`, `%album%`, `%title%`, `%track%`, `%year%` and so on.
- A token that is not a field name (such as `%tittle%`) stops the command with exit code 2.
- A rename pattern cannot contain `/` or `\`. Use `move` to make folders.
- If all the fields of the pattern are empty, the file is `skipped`. If it already has the name, it is `unchanged`.
- In a batch file, write `%%` for each `%`: `-p "%%track%% - %%title%%"`. If not, cmd replaces `%name%` itself, and the file is
  `skipped` if the pattern is then empty.

### move

`mp3redactor move PATH... -p PATTERN [--root FOLDER] [--copy] [--zero-pad N] [--ascii] [-n]`

Moves (or copies) each MP3 file into folders under a library folder. The pattern can contain `/` to make folders:
`"%albumartist%/%album%/%track% - %title%"`. The program makes the folders that are missing. It never replaces a file: a name
that is taken gets `(2)`. It refuses a destination outside the library folder, or one that is too long.

> **Warning:** Run the command with `-n` first. The command line has no undo for a move. Between two drives, the program makes a
> checked copy and then sends the original to the Recycle Bin.

| Option | Meaning |
| --- | --- |
| `-p PATTERN`, `--pattern PATTERN` | (Must be there) The path under the library folder, with `%field%` tokens. |
| `--root FOLDER` | The library folder. It must exist. Default: the one saved in the Rename / Export / Move window. |
| `--copy` | Copy the files, and leave the originals where they are. |
| `--zero-pad N`, `--ascii` | The same as for `rename`. |
| `-n`, `--dry-run` | Show where each file would go, and change nothing. |

If the pattern gives no name for a file, the file is `skipped`.

### convert

`mp3redactor convert PATH... [--bitrate KBPS] [--trash-original] [-n]`

Makes MP3 files from FLAC, WAV, OGG, M4A and the other audio formats that the program can import. It uses ffmpeg. The new file
goes beside the original, with the same name and `.mp3`. If that `.mp3` exists, the file is `skipped`. An MP3 file is also
`skipped`.

> **Warning:** Use `--trash-original` only if you want the originals to go. It sends each original to the Recycle Bin after the
> program checked the new MP3. To go back, restore it from the Recycle Bin. MP3 has less quality than a FLAC or WAV original.

| Option | Meaning |
| --- | --- |
| `--bitrate KBPS` | The MP3 bitrate: 128, 192, 256 or 320 (default 192). |
| `--trash-original` | Send the original to the Recycle Bin after the check of the new MP3. If the check or the Recycle Bin fails, the original stays and a warning says so. |
| `-n`, `--dry-run` | Show what would be converted, and change nothing. |

The results are `converted`, `skipped`, `planned` and `failed`. The new path is in `new_path`. A file that ffmpeg cannot read
is `failed` and leaves nothing behind.

### redact

`mp3redactor redact [PATH...] [-n] [--recipe FILE] [--enable STEP] [--disable STEP] [--threshold N] [--trash-dir FOLDER] [--list-steps]`

Does the same steps as **Edit > Redact**. The section "Redact" on this page describes them.

> **Warning:** Run the command with `-n` first. It saves each changed file in place and sends the original to the Recycle Bin, or
> to the folder of `--trash-dir`. To go back, restore the original from there. On a drive without a Recycle Bin, the original
> stays beside the new file as `<name>.redact-orig.mp3`.

| Option | Meaning |
| --- | --- |
| `-n`, `--dry-run` | Show what a real run would change, and write nothing. See the list under this table. |
| `--recipe FILE` | Use this recipe, not the saved one. It is a JSON file in the format that the program saves. |
| `--enable STEP` | Switch a step on for this run. Repeat it for more steps. |
| `--disable STEP` | Switch a step off for this run. Repeat it for more steps. |
| `--threshold N` | How certain a guess must be: a fraction from `0` to `1` (`0.9`), or a percentage with two digits or more (`90`, `90%`, `100`). The program refuses a number between 1 and 5 such as `1.5`, because it is not clear. |
| `--trash-dir FOLDER` | Move the originals into this folder, not to the Recycle Bin. The program makes the folder. |
| `--list-steps` | Show the steps, and which are on, then stop. It needs no `PATH`. |

The steps are: `tidy_whitespace`, `integrity`, `bpm`, `key`, `loudness`, `deep_check`, `path_tags`, `tags`, `discogs`, `cover`,
`lyrics`, `rename`, `move_into_folders`.

A dry run:

- saves, renames and moves no file, sends nothing to the Recycle Bin, and records no history;
- does the checks and lookups on a working copy in the temporary folder of the system;
- still asks MusicBrainz, AcoustID, Discogs, the Cover Art Archive and LRCLIB;
- leaves out `rename` and `move_into_folders`, and names them in the report.

More about `redact`:

- Without `--recipe`, the program uses the saved recipe, or the default steps if you saved none.
- If the `--recipe` file is not a valid recipe, the command stops with exit code 2.
- The Discogs token comes from the environment variable `DISCOGS_TOKEN`, or from the saved token.
- The library folder and the paths of the tools come from the saved settings.
- The report lists weak guesses under "needs review". The program does not apply them, and they are not failures.
- The exit code is 1 if a file failed.

### analyze

`mp3redactor analyze PATH... [--integrity] [--deep] [--bpm] [--key] [--loudness] [--save]`

Does the checks of the Analyze menu and shows the results. If you give no check option, it does the integrity check. It
changes your files only with `--save`.

> **Warning:** Run the command without `--save` first. `--save` replaces the BPM, key and loudness in your files. It keeps no copy,
> and you cannot restore the old values.

| Option | Meaning |
| --- | --- |
| `--integrity` | The mp3val integrity check. This is the default. |
| `--deep` | Decode the whole file with ffmpeg. It also shows the encoder, the sample rate and the number of channels. |
| `--bpm` | Detect the tempo. |
| `--key` | Detect the musical key. |
| `--loudness` | Measure the loudness (LUFS) and the gain to the target. |
| `--save` | Write the results into the tags: BPM, key, loudness (as ReplayGain) and the date of the checks. |

The exit code is 1 if a check found a problem (WARNING or ERROR), or if it could not run because a tool is missing or fails. In
the JSON, `problem` is then `true` for that file.

### m4b

`mp3redactor m4b PATH... [--into FOLDER | --library FOLDER | --file FILE] [--bitrate KBPS] [--sidecar] [--replace] [book options] [--lookup] [-n]`

Makes one `.m4b` audiobook from each folder of MP3 files, like **File > Create M4B Audiobook**. Each file becomes a chapter, in the
order of disc, track and file name. The sound is encoded again to AAC. The MP3 files do not change.

> **Warning:** Use `--replace` only if you want new audiobooks in the place of the old ones. The old audiobook goes to the
> Recycle Bin, or to `--trash-dir`. If that fails, it stays as `<Title> (previous).m4b`, and a note says so. With `--sidecar`, an
> old `metadata.opf` or cover image goes the same way, even without `--replace`.

| Option | Meaning |
| --- | --- |
| `--into FOLDER` | Put all the audiobooks in this folder, as `<Title>.m4b`. Default: beside the MP3 files. |
| `--library FOLDER` | Use the folder layout of Audiobookshelf: `<FOLDER>/<Author>/[<Series>/]<Title>/<Title>.m4b`. |
| `--file FILE` | The exact `.m4b` file to write, for one book only. The program adds `.m4b` if it is missing. |
| `--bitrate KBPS` | The AAC bitrate: 32, 48, 64, 96 or 128. Default: the saved one (64). |
| `--sidecar` | Also write `metadata.opf` and a cover image beside each audiobook, for Audiobookshelf and Calibre. Default: the saved choice. You cannot use it with `--into` for several books, because they would share one `metadata.opf`. |
| `--replace` | Replace an audiobook that exists. Without it, the program skips that book. |
| `--trash-dir FOLDER` | Move replaced files into this folder, not to the Recycle Bin. The program makes the folder. |
| `--title`, `--author`, `--narrator`, `--series`, `--series-number`, `--year`, `--publisher`, `--language`, `--description` | Set this detail. It applies to every book, so use it with one book. |
| `--cover IMAGE` | Use this JPEG or PNG cover, not the cover of the files. |
| `--lookup` | Look up the book on Audible, then on Open Library, and fill in the details that are empty. |
| `--region STORE` | The Audible store for `--lookup`: com, co.uk, de, fr, it, es, ca, com.au, in or co.jp. Default: the saved one (com). |
| `--min-score N` | How good a match of `--lookup` must be, from 0 to 4. Default: 2.8. The title counts most, then the author, then the running time. |
| `-n`, `--dry-run` | Show the audiobooks, and make nothing. |

More about `m4b`:

- Without the detail options, the details and the cover come from the tags of the first file.
- The program leaves out a cover in the files that is not a JPEG or PNG, and a note says so.
- `--lookup` never replaces a detail or a cover that the files have. What you give on the command line wins.
- `--lookup` can fill the author, narrator, series with its number, publisher, year, language, description and cover.
- The `notes` of each book say what happened in the lookup: a source did not answer, no match, or a match below
  `--min-score`.
- If two folders give the same output file, the program makes one book and the other is `skipped`.
- A run that failed or that you stopped leaves no half-written file and no empty folders.

The result of each book is `created`, `skipped`, `planned` or `failed`. The JSON also has the output path, the number of
chapters, the length in minutes and the `notes`. With `--lookup` it has the match, and `filled`: the names of the details that
the lookup filled.

### JSON output

`--json` prints one document: `{"results": [...], <summary fields>, "warnings": [...], "errors": [...]}`.

- It has only ASCII characters. Other characters in a path are `\uXXXX` codes, which each JSON reader understands.
- If a command fails or stops after it started, the program still prints the document. It holds what was done so far and an
  `error` entry. So a script never finds an empty or half-written `--output` file.

| Command | Each entry in `results` | Summary fields |
| --- | --- | --- |
| `info` | `path`, `status`, `duration_seconds`, `bitrate_kbps`, `has_cover`, `fields` (name to value) | `files`, `failed` |
| `set` | `path`, `status`, `changes` (field to `{old, new}`), `message` | `files`, `failed`, `dry_run` |
| `rename`, `move` | `path`, `status`, `new_path`, `message` | `files`, `failed`, `dry_run`, and `pattern` or `root` |
| `convert` | `path`, `status`, `new_path`, `message` | `files`, `failed`, `dry_run`, `bitrate_kbps` |
| `redact` | `file`, `path`, `status`, `applied`, `needs_review` (step, value, confidence, reason), `failures`, `notes`, `skipped`, `not_saved` | `files`, `failed`, `needs_review`, `cancelled`, `confidence_threshold`, `run_notes`, `dry_run` |
| `redact --list-steps` | `step`, `label`, `enabled` | `confidence_threshold` |
| `analyze` | `path`, `status`, `problem`, `checks` (per check: `status`, `message` and its values), `save_error` | `files`, `problems`, `checks`, `saved` |
| `notes` | `folder`, `kind`, `note`, `status` (`would-write`, `written`, `review`, `no-match`, `has-note`, `failed`), `message`, `confidence`, `level`, `level_reasons`, `suggested_levels`, `title`, `reasons`, `sources`, `candidates`, `problems`, `draft` (with `--show-drafts`) | `total`, `confident`, `uncertain`, `none`, `written`, `would_write`, `has_note`, `failed`, `dry_run`, `cancelled`, `requests`, `from_cache`, `elapsed_seconds` |
| `m4b` | `folder`, `title`, `output`, `status`, `message`, `chapters`, `minutes`, `match`, `notes` | `books`, `failed`, `dry_run`, `bitrate_kbps` |

### notes

`mp3redactor notes PATH... [--kind KIND] [--write] [--include-uncertain] [-n] [--discogs always|fallback|never] [--no-discogs] [--no-singles] [--norwegian-numbers] [--genres FOLDER=GENRE,GENRE] [--link FOLDER=URL] [--no-cache] [--update] [--update-legacy] [--show-drafts] [-R]`

Makes drafts of the Markdown notes that the Pluteus media server shows beside a folder. The normal folder layout is
`Music/Genre/Artist/Album (Year)/01 Song.mp3`:

- `artist.md` in an artist folder;
- `album.md` in an album folder;
- `about.md` in a genre or collection folder (with `--kind genre` or `--kind all`).

**By default the command only makes a report.** It looks up each folder and shows how certain the match is. With `--write`, it
writes the notes of the **confident** matches.

> **Warning:** Run the command without `--write` first. `--write` alone only adds new notes. With `--update`, it replaces old notes
> that this program wrote. The old note goes to the Recycle Bin, and you can restore it from there. On a network drive without
> a Recycle Bin, the program refuses the update until you set a backup folder in **Tools > Preferences > Library**.

| Option | Meaning |
| --- | --- |
| `--kind KIND` | Which notes: `artist`, `album`, `genre`, `both` (artist and album) or `all`. You can join kinds with commas (`artist,genre`). Default: `artist`, which is fast and looks up no albums. |
| `--write` | Write the confident drafts. Without it, the command only reports. |
| `--include-uncertain` | With `--write`: also write the uncertain matches, from the best candidate. These notes can describe the wrong artist. The report marks them (`from_uncertain`). |
| `-n`, `--dry-run` | Write nothing, even with `--write`. Show what the command would write. |
| `--discogs MODE` | When to ask Discogs. See the list under this table. |
| `--no-discogs` | Do not use Discogs. It is the same as `--discogs never`. |
| `--no-singles` | Leave the singles out of the artist note. This is faster only for an artist with more than 100 releases. |
| `--norwegian-numbers` | Also read `en`, `to`, `tre`, `fire`, `fem`, `ni` and `ti` as numbers when titles are compared (`Fire` = `4`). |
| `--update` | Also list the notes that an older version of this program wrote and nobody edited. With `--write`, replace only those. |
| `--update-legacy` | With `--update --write`: also replace the notes of the first versions. The program cannot know if somebody edited those. |
| `--genres FOLDER=GENRE,GENRE` | The genres of a genre folder, if its name does not say so: `--genres "1.61 - Ska=Ska,Ska punk"`. Repeat it for more folders. |
| `--link FOLDER=URL` | The correct page for a folder that the search does not find: `--link "Leningrad=https://en.wikipedia.org/wiki/Leningrad_(band)"`. Repeat it for more folders. |
| `--no-cache` | Do not use the saved answers of earlier lookups. Ask the services again. |
| `--show-drafts` | Print each draft note. With `--json`, put it in the entry. |
| `-R`, `--no-recurse` | Use only the folders that you name, not the folders below them. |

How the program decides:

- A match is confident when the artist has one or more of the album titles in the folder, and no other artist fits as well. So
  "Cristina" is not Cristina D'Avena.
- The program never writes an uncertain match without `--include-uncertain`. It never writes a note if it found nothing or if
  the kind of folder is not clear. The report lists the reasons, the candidates and the possible kinds (`artist`,
  `genre-collection`, `skip`). You can decide on these folders in **Tools > Create Notes**.
- It never replaces a note with `--write` alone. It leaves a folder alone if the folder has `artist.md`, `author.md`,
  `series.md`, `album.md` or `about.md`, in capital or small letters.
- A folder with audio files is an album, its parent is an artist, and a folder of artists is a genre.
- A folder with albums by different artists (such as Soundtracks) is a collection, not an artist.
- A folder with a general name (such as Music, Bands or Artists) or an alphabetical group gets no note.

What is in the notes:

- Each new note is a draft (`status: draft` at the top of the file).
- The album note has the track list and the credits.
- The artist note lists all the releases of the artist on MusicBrainz, not only the ones in your folder. The lines are
  `- Title (Year)`, in groups such as Studio albums, Live albums, Compilations, EPs and Singles. Demos and mixtapes are left
  out. Pluteus compares the lines with your folders and shows which ones you have.
- The notes have no `[[wiki links]]` and no list of the files in your library.

The values of `--discogs` (they need a token under **Tools > API Keys** or in `DISCOGS_TOKEN`):

- `fallback` (the default): only when MusicBrainz has no certain match, or when Wikipedia has no introduction.
- `always`: for every artist. This is slower, with about 3 more requests for each artist.
- `never`: do not use Discogs.

More about `--genres` and `--link`:

- FOLDER is the name of the folder or its path. For `--genres` you can leave out a number at the start of the name.
- The program checks each genre on Wikipedia. The `about.md` gets one section for each genre.
- It splits a name such as `Ska & Ska Punk` itself, if each part is a genre. `Rock and Roll` stays whole.
- A link must be from musicbrainz.org, discogs.com, wikipedia.org or wikidata.org. You can also give a MusicBrainz id. The
  program refuses all other links before it sends a request.

English number words always count as numbers when titles are compared (`Seven` = `7`). The Norwegian words are off by default,
because `Fire` would then match `Four`. **Preferences > Create Notes** has the same switch.

**How the program knows its own notes.** Each note has three extra lines at the top: `generator: mp3redactor <version>`,
`note-format: 2` and `body-sha: <hash of the note as written>`. Pluteus ignores them. With them the program knows these four kinds:

| Note | What `--update --write` does |
| --- | --- |
| An older format, and nobody edited it | Replaces it. |
| You edited it, or you changed `status: draft` | Leaves it alone. |
| From the first versions, without these lines | Replaces it only with `--update-legacy`. |
| Another person or program wrote it | Leaves it alone. |

**The saved answers.** The program keeps the answers of MusicBrainz, Wikipedia and Discogs in `mp3redactor_notes_cache.sqlite`,
beside the settings file. So a second run is fast.

- The file holds only public data and the names that were looked up. It is at most 200 MB.
- An answer stays for 30 days, and a "not found" answer for one day. The program does not keep errors.
- In **Preferences > Create Notes** you can switch this off or empty it.

> **Warning:** Read the question before you answer it. **Clear the notes lookup cache** deletes the saved answers for good.
> **Delete the troubleshooting log**, on the same page, deletes the log at once and asks no question. Neither goes to the
> Recycle Bin. Your music and your notes do not change.

The last line of a run shows the time and the number of requests. In the JSON these are `elapsed_seconds`, `requests` and
`from_cache`.

The exit code is 0 when the run is complete, 1 when a note or a lookup failed, and 130 when you stopped it. The notes that are
already written stay. If history is on, you can undo each written note in **Tools > History**.

### Creating notes for a whole library

In the window:

1. Select **Tools > Create Notes**.
2. Choose the top folder of your library, or **Another folder…**.
3. Tick **Include subfolders** and only *Artist notes*, for a fast first run.
4. Switch the review page to the list view.
5. Check the ticked notes.
6. (Optional) Press **Tick best guesses**. This also ticks uncertain matches, and they can be wrong.
7. Press **Write N ticked notes**.

On the command line, `mp3redactor notes <library folder> --kind artist --write` writes the confident artist notes. Add
`--include-uncertain` to write the uncertain ones too. Then check the notes that the report marks as uncertain.

### Exit codes

| Code | Meaning |
| --- | --- |
| 0 | Done. Files that were skipped or unchanged are not failures. |
| 1 | The command ran, but some files failed. For `analyze`: some files have problems. |
| 2 | Wrong options, an unknown field or step, or no files found. The reason is on stderr. |
| 70 | An internal error in the program. The details are on stderr. |
| 130 | You stopped it with Ctrl+C. |

### Using it from scripts and scheduled tasks (Windows)

`mp3redactor.exe` is a program with a window, and Windows shells do not wait for such a program. If you type a command in a
terminal, the output shows there, and `>` and `|` work. But the prompt can come back before the output. A script cannot read
the output unless you redirect it.

So in a script:

1. Write the result to a file with `--output`.
2. Wait for the program to end.
3. Read the exit code.

```
:: batch file (cmd waits for the program in a batch file; %errorlevel% is the exit code)
mp3redactor.exe analyze "D:\Music" --deep --json --output "%TEMP%\check.json"
if errorlevel 1 echo some files have problems

:: interactive cmd: start /wait waits and keeps the exit code
start /wait mp3redactor.exe redact "D:\Incoming" --quiet --trash-dir "D:\Trash"

# PowerShell: wait with Start-Process, read .ExitCode
$p = Start-Process mp3redactor.exe -ArgumentList 'analyze','D:\Music','--json','-o','C:\Temp\check.json' -Wait -PassThru
$p.ExitCode
(Get-Content C:\Temp\check.json -Raw | ConvertFrom-Json).results | Where-Object problem

# PowerShell: piping to Out-Null also waits
mp3redactor.exe convert "D:\Incoming" --trash-original | Out-Null; $LASTEXITCODE
```

Task Scheduler waits for the program and records its exit code. On Linux, the output goes to the terminal and through pipes as
usual.

### Examples

```
mp3redactor info "D:\Music\Queen" --all                                   what is in a folder
mp3redactor set "D:\Music\Queen" -s AlbumArtist=Queen -n                   preview a bulk edit, then run it without -n
mp3redactor rename "D:\Music\Queen" -p "%track% - %title%" --zero-pad 2 -n
mp3redactor move "D:\Incoming" -p "%albumartist%/%album%/%track% - %title%" --root "D:\Library"
mp3redactor convert "D:\Rips" --bitrate 256 --trash-original              FLAC to MP3, recycle the FLACs
mp3redactor analyze "D:\Music" --deep --bpm --save --json -o report.json  check, tag the tempo, report
mp3redactor redact "D:\Incoming" --disable discogs --trash-dir "D:\Trash"
mp3redactor m4b "D:\Audiobooks" --library "D:\Library" --lookup --sidecar one audiobook per folder, tagged from Audible
mp3redactor m4b "D:\Books\Dune" --title "Dune" --author "Frank Herbert" --cover cover.jpg
```

The commands never replace another file unless you ask for it (`--replace`, `--update`). They ask no questions. If the window would
ask something, the command line has an option for it, or it skips the file and says so in the report.

## Licence

The program has the [GNU General Public License v3.0 or later](https://github.com/Erlbon/mp3redactor/blob/main/LICENSE). Its window
uses PyQt6, which Riverbank Computing licenses under GPL v3 (or a paid commercial licence).

Questions, bugs and ideas: [open an issue](https://github.com/Erlbon/mp3redactor/issues).
