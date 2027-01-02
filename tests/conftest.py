"""Shared test setup."""

import pytest
from PyQt6.QtCore import QEvent
from PyQt6.QtWidgets import QApplication


@pytest.fixture(autouse=True)
def _delete_main_windows():
    """A closed main window stays in memory until Python's garbage collection finds it. When that happened while Qt was
    laying out a later test's window, the whole test run crashed. So each test's windows are deleted here, when it ends."""
    yield
    if QApplication.instance() is None:
        return
    from gui.main_window import MainWindow

    for widget in QApplication.topLevelWidgets():
        if isinstance(widget, MainWindow):
            widget.deleteLater()
    QApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete.value)


@pytest.fixture(autouse=True)
def _isolated_update_settings(monkeypatch, tmp_path):
    """Help > Check for Updates keeps its switch in mp3redactor_updates.json next to the settings; tests use a
    temporary one, so the daily check is off in every test and nothing is written to the project folder."""
    from core import app_paths
    monkeypatch.setattr(app_paths, "updates_json_path", lambda: tmp_path / "mp3redactor_updates.json")


@pytest.fixture(autouse=True)
def _isolated_save_log(monkeypatch, tmp_path):
    """With History on, Save All appends one line to save_log.txt next to the crash log (the project folder when
    running from source): tests point the crash log at a temporary folder so no test writes there."""
    import gui.main_window as main_window
    monkeypatch.setattr(main_window, "crash_log_path", lambda: tmp_path / "logs" / "mp3redactor_crash.log")


@pytest.fixture(autouse=True)
def _isolated_rename_log(monkeypatch, tmp_path):
    """File > Undo Last Rename's log (redactor_common's RenameLog) lives
    next to the settings -- the project folder when running from source.
    Tests that rename files point it at a temporary folder instead (built
    like the app's: with the journal's on_move hook). Returns the app's real
    _rename_log, for a test that checks how the app builds it."""
    import gui.main_window as main_window
    from core.history import make_rename_log

    real = main_window._rename_log
    log = make_rename_log(str(tmp_path / "rename_log.json"))
    monkeypatch.setattr(main_window, "_rename_log", lambda: log)
    return real


@pytest.fixture(autouse=True)
def _isolated_duplicates_store(monkeypatch, tmp_path):
    """Find Duplicates' "Not duplicates" file lives next to the settings;
    tests get a temporary one (a new store object per call, like the app)."""
    import gui.main_window as main_window
    from redactor_common.core.duplicates import JsonDismissStore

    monkeypatch.setattr(
        main_window, "_duplicates_store", lambda: JsonDismissStore(str(tmp_path / "duplicates_dismissed.json"))
    )


@pytest.fixture(autouse=True)
def journal(tmp_path_factory):
    """The operations journal (core/history.py) lives next to the settings;
    every test gets its own in a separate temporary folder (not tmp_path,
    whose contents some tests list), so no test writes the real one."""
    from core import history
    from redactor_common.core.journal import Journal

    test_journal = Journal(str(tmp_path_factory.mktemp("journal") / "mp3redactor_journal.jsonl"))
    history.set_journal_for_tests(test_journal, enabled=False)  # opt-in: off unless a test turns it on
    yield test_journal
    history.set_journal_for_tests(None)


class FakeRecycleBin:
    """Stands in for the Recycle Bin in Redact tests: moves the file to a
    folder and remembers it, so nothing real is ever trashed."""

    def __init__(self, folder):
        self.folder = folder
        self.trashed: list[str] = []
        self.fail_with: Exception | None = None

    def __call__(self, path: str, fallback_folder: str | None = None) -> None:
        import os
        import shutil

        if self.fail_with is not None:
            raise self.fail_with
        self.folder.mkdir(exist_ok=True)
        shutil.move(path, str(self.folder / f"{len(self.trashed)}-{os.path.basename(path)}"))
        self.trashed.append(path)


@pytest.fixture(autouse=True)
def recycle_bin(monkeypatch, tmp_path):
    """Redact's default trash function is the real Recycle Bin; tests get
    the fake one (RedactEnv(trash=None) looks move_to_trash up at call time)."""
    import core.redact_steps as redact_steps

    bin_ = FakeRecycleBin(tmp_path / "_recycle_bin")
    monkeypatch.setattr(redact_steps, "move_to_trash", bin_)
    from mp3cli import cmd_m4b  # the command line's m4b --replace sends the old audiobook to the bin too

    monkeypatch.setattr(cmd_m4b, "move_to_trash", bin_)
    from core import history  # Preferences > History > Delete History... sends the journal to the bin

    monkeypatch.setattr(history, "_trash", bin_)
    from redactor_common.core import trash  # replacing an older note (replace_note) trashes the old one through here

    monkeypatch.setattr(trash, "move_to_trash", bin_)
    return bin_


class FakeKeyring:
    """In-memory stand-in for keyring's get/set/delete_password API."""

    def __init__(self):
        self.items = {}

    def get_password(self, service, name):
        return self.items.get((service, name))

    def set_password(self, service, name, value):
        self.items[(service, name)] = value

    def delete_password(self, service, name):
        self.items.pop((service, name), None)


@pytest.fixture(autouse=True)
def fake_keyring(tmp_path, monkeypatch):
    """No test may touch the real Windows Credential Manager (or write a
    real fallback file): the secret store gets an in-memory backend and a
    temporary fallback folder, both reset afterwards. A DISCOGS_TOKEN in the
    developer's own environment must not leak into a test either."""
    from redactor_common.core import secret_store

    monkeypatch.delenv("DISCOGS_TOKEN", raising=False)
    backend = FakeKeyring()
    secret_store.set_backend(backend)
    secret_store.set_fallback_dir(tmp_path / "secret_fallback")
    secret_store.set_allow_unencrypted_fallback(False)
    yield backend
    secret_store.set_backend(None)
    secret_store.set_fallback_dir(None)
    secret_store.set_allow_unencrypted_fallback(False)


@pytest.fixture(autouse=True)
def _isolated_notes_cache(monkeypatch, tmp_path_factory):
    """The notes lookup cache (core/notes_cache.py) lives next to the settings; every test gets its own file in a
    separate temporary folder, so no test reads or writes the real one."""
    from core import notes_cache
    from redactor_common.core import notes_cache as shared_cache

    folder = tmp_path_factory.mktemp("notes_cache")
    monkeypatch.setattr(notes_cache, "cache_path", lambda: folder / notes_cache.CACHE_FILE_NAME)
    monkeypatch.setattr(shared_cache, "_default", None)
