"""
gui/musicbrainz_lookup_dialog.py

Import > Look Up via MusicBrainz...: finds the release each selected
folder of MP3s belongs to (redactor_common core/lookups/musicbrainz.py) -- one row per
folder, since an album is one folder. Built on redactor_common's shared
review dialog (LookupDialogBase): the release's cover (Cover Art
Archive) next to the files' own, other editions of the album under
Other Matches, and a Search Query form to correct the artist/album and
search again. Searches run in the background, paced at MusicBrainz's
one request per second.

A row's "fields" are a summary of the release for review; what's
actually applied is per file (title, track, recording id...), built by
file_changes() from the match remembered for that folder.

With fpcalc available (Tools > External Tools), each folder is
also identified by SOUND (core/acoustid_lookup.py, stage 2): every file
is fingerprinted once, its AcoustID recordings make its track pairing
certain on any release, and when the text search doesn't place every
file -- junk tags, no usable names -- the releases AcoustID found for
the folder are tried too.
"""

from __future__ import annotations

import threading
from dataclasses import dataclass, field
from pathlib import Path

from redactor_common.gui.lookup_dialog import LookupAlternative, LookupDialogBase, LookupResult

from gui.lookup_covers import CoverSaveMixin
from core.acoustid_lookup import AcoustIdError, candidate_releases, identify_files
from core.cover_art import read_cover
from core.mp3_file import MP3File
from core.redact_steps import COVER_ART_SIZE as EMBED_COVER_SIZE  # what Redact embeds (500 px)
from redactor_common.core.lookups.musicbrainz import (
    AlbumQuery,
    MusicBrainzError,
    ReleaseMatch,
    album_query,
    facts_from_tags,
    fetch_front_cover,
    fields_for,
    find_album,
    find_album_by_recordings,
    rank_matches,
    release_ids_from_link,
)
from gui.lookup_link import LINK_FIELD, LINK_TIP, link_from, no_tracks_matched


@dataclass
class AlbumFolder:
    folder: Path
    files: list[MP3File] = field(default_factory=list)


def group_by_folder(files: list[MP3File]) -> list[AlbumFolder]:
    albums: dict[Path, AlbumFolder] = {}
    for mp3 in files:
        folder = Path(mp3.path).parent
        albums.setdefault(folder, AlbumFolder(folder)).files.append(mp3)
    for album in albums.values():
        album.files.sort(key=lambda m: Path(m.path).name.casefold())
    return list(albums.values())


def _summary_fields(match: ReleaseMatch) -> dict[str, str]:
    release = match.release
    fields = {
        "album": release.title,
        "album artist": release.artist,
        "released": " ".join(b for b in (release.date, release.country) if b),
        # only the local database's releases know their label (core/musicbrainz_local.py)
        "label": " ".join(b for b in (getattr(release, "label_name", ""), getattr(release, "catno", "")) if b),
        "format": release.media_formats,
        "tracks": str(release.track_count),
        "match": match.summary(),
    }
    return {k: v for k, v in fields.items() if v}


class MusicBrainzLookupDialog(CoverSaveMixin, LookupDialogBase):
    # What the offline twin (gui/musicbrainz_local_dialog.py) changes: its texts, the search form,
    # the cover (the Cover Art Archive is online) and the field mapping.
    window_title = "Look Up via MusicBrainz"
    search_label = "Searching MusicBrainz…"
    query_fields = [("artist", "Artist"), ("album", "Album"), LINK_FIELD]

    def __init__(self, albums: list[AlbumFolder], parent=None, fetch=None, fpcalc: Path | None = None, post=None,
                 cover_only: bool = False):
        self._fetch = fetch
        self._fpcalc = fpcalc  # None: identify by tags/names only
        self._post = post  # AcoustID transport (tests)
        self._cancel_event = threading.Event()  # the running search's Cancel (a fresh one per search): the fingerprint pass stops on it
        self._matches: dict[int, ReleaseMatch] = {}  # id(album) -> the chosen match
        self._fingerprint_problem: dict[int, str] = {}  # id(album) -> the first AcoustID problem of the last pass
        self._fingerprints: dict[int, list] = {}  # id(album) -> AcoustID hits per file (computed once)
        super().__init__(
            albums,
            parent,
            window_title=self.window_title,
            info_text=self._info_text(albums),
            search_label=self.search_label,
            item_label=lambda album: f"{album.folder.name}  ({len(album.files)} file(s))",
            search_one=self._search_one,
            query_fields=self.query_fields,
            get_local_cover=self._local_cover,
            resolve_alternative=self._resolve,
            item_noun="folder",
        )
        self._setup_cover_save(cover_only)

    def _info_text(self, albums: list[AlbumFolder]) -> str:
        by_sound = (
            " Each file is also identified by its sound (AcoustID fingerprints), which finds the album "
            "even when tags and names are missing."
            if self._fpcalc else
            # no web address here: this label is plain text, and Tools > External Tools has fpcalc's download link
            " Tip: with fpcalc (Chromaprint, a free download linked under Tools > External Tools) set up there, files are also identified "
            "by their sound, even when tags and names are missing."
        )
        return (
            f"Finding the MusicBrainz release for {len(albums)} folder(s) -- one album per folder -- "
            "by Artist + Album (from the tags, or an 'Artist - Album' folder name), then matching "
            "each file to its track by number, title and length. Other editions of the album are "
            "listed under Other Matches. Untick each match that is not correct, then Apply; changes are "
            "written on Save. MusicBrainz is queried at most once per second, so this takes a few "
            "seconds per album." + by_sound + LINK_TIP
        )

    def _cancel_signal(self, reporter):
        """The base class hands the progress dialog's `canceled` signal to the background call, which only stops
        WAITING for the worker. Also set this search's own event, which the fingerprint pass checks per file
        (review card 37), so a Cancel stops the pass and a second Search does not run beside it."""
        signal = super()._cancel_signal(reporter)
        self._cancel_event = event = threading.Event()
        if signal is not None:
            signal.connect(event.set)
        return signal

    def _cover(self, release):
        return fetch_front_cover(release.id, size=EMBED_COVER_SIZE)  # the image that gets embedded, not the 250 px preview

    def _fields_for(self, release, track) -> dict[str, str]:
        return fields_for(release, track)

    @staticmethod
    def _local_cover(album: AlbumFolder):
        for mp3 in album.files:
            cover = read_cover(mp3.path)
            if cover:
                return cover[0]
        return None

    def _search_one(self, album: AlbumFolder, override: dict) -> LookupResult:
        default = album_query(
            [m.album for m in album.files], [m.albumartist or m.artist for m in album.files], album.folder,
        )
        query = AlbumQuery(
            artist=override.get("artist", default.artist) if override else default.artist,
            album=override.get("album", default.album) if override else default.album,
        )
        used = {"artist": query.artist, "album": query.album}
        facts = [facts_from_tags(m.title, m.track, m.discnumber, m.duration_seconds) for m in album.files]
        link = link_from(override)
        if link:  # a pasted release (or release group) link: those releases, no search
            used["link"] = link
            try:
                matches = find_album_by_recordings(facts, release_ids_from_link(link, self._fetch), self._fetch)
            except MusicBrainzError as exc:
                return LookupResult(error=str(exc), used_query=used)
            return self._link_result(album, facts, matches, used)
        try:
            hits = self._fingerprint(album)
        except AcoustIdError as exc:
            return LookupResult(error=str(exc), used_query=used)
        for fact, file_hits in zip(facts, hits):
            fact.recordings = {h.recording_id: h.score for h in file_hits}
        try:
            matches = []
            if query.artist or query.album:
                matches = find_album(facts, query, self._fetch) if self._fetch else find_album(facts, query)
            if any(hits) and (not matches or matches[0].matched < len(facts)):
                seen = {m.release.id for m in matches}
                ids = [rid for rid in candidate_releases(hits, limit=5) if rid not in seen]
                if ids:
                    matches = rank_matches(matches + find_album_by_recordings(facts, ids, self._fetch), len(facts))
        except MusicBrainzError as exc:
            return LookupResult(error=str(exc), used_query=used)
        if not matches or matches[0].matched == 0:
            self._matches.pop(id(album), None)
            problem = self._fingerprint_problem.get(id(album), "")
            if problem:  # nothing matched and the sound lookup failed: say so instead of "nothing matched"
                return LookupResult(error=f"no match; the sound lookup failed ({problem})", used_query=used)
            return LookupResult(used_query=used)
        best = matches[0]
        self._matches[id(album)] = best
        return LookupResult(
            fields=_summary_fields(best),
            cover_bytes=self._cover(best.release),
            used_query=used,
            alternatives=[
                LookupAlternative(label=f"{m.release.label()}  -- {m.summary()}", data=m) for m in matches[1:]
            ],
        )

    def _link_result(self, album: AlbumFolder, facts: list, matches: list, used: dict) -> LookupResult:
        """The release(s) a pasted link named, as one row: the best as the match, the rest
        of a release group under Other Matches; an error if no file fits any track."""
        if not matches or not matches[0].matched:
            self._matches.pop(id(album), None)
            release = matches[0].release if matches else None
            return LookupResult(
                error=no_tracks_matched(len(facts), release.title if release else "?",
                                        release.track_count if release else 0),
                used_query=used,
            )
        best = matches[0]
        self._matches[id(album)] = best
        return LookupResult(
            fields=_summary_fields(best),
            cover_bytes=self._cover(best.release),
            used_query=used,
            alternatives=[
                LookupAlternative(label=f"{m.release.label()}  -- {m.summary()}", data=m)
                for m in matches[1:] if m.matched
            ],
        )

    def _fingerprint(self, album: AlbumFolder) -> list:
        """AcoustID hits for each of the folder's files (fingerprinted
        once, kept for Search This Item); [[]...] without fpcalc."""
        if not self._fpcalc:
            return [[] for _ in album.files]
        key = id(album)
        if key not in self._fingerprints:
            cancelled = self._cancel_event  # this search's own event: a later search makes a new one
            hits, problems = identify_files(
                [m.path for m in album.files], self._fpcalc, self._post, should_cancel=cancelled.is_set)
            self._fingerprint_problem[key] = problems[0] if problems else ""
            if problems or cancelled.is_set():  # a dropped connection or a Cancel is not an answer: do not keep it
                return hits
            self._fingerprints[key] = hits
        return self._fingerprints[key]

    def _resolve(self, album: AlbumFolder, match: ReleaseMatch) -> LookupResult:
        self._matches[id(album)] = match
        return LookupResult(fields=_summary_fields(match), cover_bytes=self._cover(match.release))

    def file_changes(self) -> list[tuple[MP3File, dict[str, str]]]:
        """(file, {field: value}) for every file of every ticked album
        that was matched to a track. Unmatched files are left alone."""
        changes = []
        for row in [] if self.cover_only else self.accepted_rows():
            album = self.items[row]
            match = self._matches.get(id(album))
            if match is None:
                continue
            for index, track in match.assignment.items():
                changes.append((album.files[index], self._fields_for(match.release, track)))
        return changes
