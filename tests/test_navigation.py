"""Drives the real menus with scripted keystrokes."""
import pytest

from core import navigation as nav
from core.navigation import ExitApp, Menu, MenuItem


def script(monkeypatch, keys):
    it = iter(keys)
    monkeypatch.setattr(nav, "read_line", lambda prompt: next(it))


def test_back_home_exit(monkeypatch):
    log = []
    inner = Menu("Inner", [MenuItem("1", "x", lambda: log.append("inner-action"))])
    outer = Menu("Outer", [MenuItem("1", "go", inner.run)])
    home = Menu("Home", [MenuItem("1", "go", outer.run)], is_home=True)
    # 1 -> outer, 1 -> inner, action, B back to outer, 1 -> inner again, H -> home, junk, then exit
    script(monkeypatch, ["1", "1", "1", "b", "1", "h", "zzz", "0"])
    with pytest.raises(ExitApp):
        home.run()
    assert log == ["inner-action"]


def test_invalid_input_does_not_crash(monkeypatch, capsys):
    home = Menu("Home", [MenuItem("1", "x", lambda: None)], is_home=True)
    script(monkeypatch, ["", "99", "x", "0"])
    with pytest.raises(ExitApp):
        home.run()
    assert capsys.readouterr().out.count("Invalid option") == 3


def test_refresh_hook(monkeypatch):
    calls = []
    home = Menu("Home", [], is_home=True, on_refresh=lambda: calls.append(1))
    script(monkeypatch, ["r", "R", "0"])
    with pytest.raises(ExitApp):
        home.run()
    assert len(calls) == 2


def test_eof_exits_cleanly(monkeypatch):
    def boom(prompt):
        raise EOFError
    monkeypatch.setattr(nav, "read_line", boom)
    with pytest.raises(ExitApp):
        Menu("Home", [], is_home=True).run()


def test_full_app_walkthrough(monkeypatch, tmp_path):
    """Every dashboard screen driven with scripted keystrokes. Paging/pause prompts are auto-answered."""
    from database.repository import Repository
    from core.app import App
    import main
    from modules import birth_input
    keys = ["y", "Test User", "13/01/2001", "10:30 AM", "", "pune", "", "5",
            "1", "1", "2", "3", "4", "5", "6", "b",
            "2", "3", *[str(i) for i in range(1, 11)], "b",
            "4", *[str(i) for i in range(1, 7)], "b",
            "5", *[str(i) for i in range(1, 7)], "b",
            "6", "1", "2", "Venus", "3", "4", "5", "6", "b",
            "7", "8", "1", "2", "3", "4", "b",
            "9", *[str(i) for i in range(1, 12)], "b",
            "10", *[str(i) for i in range(1, 8)], "b",
            "12", "1", "2", "01/01/2026", "4", "5", "6", "7", "1", "b",
            "13", "1", "2", "3", "4", "5", "6", "7", "8", "9", "Test User", "Tess User", "", "10", "a", "11", "05/05/1995", "b",
            "14", "1", "2", "3", "b",
            "15", "1", "2", "3", "4", "1", "b", "5", "6", "7", "8", "9", "10", "11", "12", "b",
            "16", "1", "2", "3", "1", "4", "1", "5", "1", "6", "1", "7", "1", "8", "1", "9", "10", "11", "x", "x", "x", "x", "x", "b",
            "17", "3", "b", "18", "saturn", "19", "1", "3", "5", "7", "11", "b", "20", "21", "1", "b", "0"]
    it = iter(keys)
    auto = ("Enter = continue", "Enter next", "Enter = next", "done - Enter", "shown - Enter")
    def fake(prompt):
        if any(a in prompt for a in auto):
            return ""
        return next(it)
    monkeypatch.setattr(nav, "read_line", fake)
    app = App(Repository(tmp_path / "t.db"))
    app.ensure_consent_asked()
    assert birth_input.birth_screen(app)
    with pytest.raises(ExitApp):
        main.dashboard(app).run()
    assert next(it, None) is None           # every scripted key was consumed -> no screen was skipped or crashed


def test_wizard_preview_clear_and_back(monkeypatch, tmp_path, capsys):
    from database.repository import Repository
    from core.app import App
    from modules import birth_input
    E = ""
    # name, then '<' goes back from DOB to name step again, then fill everything, clear all, refill, generate
    keys = ["n", "Asha Rao", "<", "Asha Rao", "05/05/1995", "06:30 AM", "2", "pune", E,
            "6", "1", "7", "y",                         # clear name, then clear ALL (restarts wizard)
            "Asha Rao", "05/05/1995", "unknown", "pune", E, "5"]
    script(monkeypatch, ["y"] + keys)
    app = App(Repository(tmp_path / "w.db"))
    app.ensure_consent_asked()
    # first key 'n' is an invalid name? 'n' is valid -> will be overwritten by '<' flow; keep simple:
    assert birth_input.birth_screen(app)
    out = capsys.readouterr().out
    assert "YOUR ENTRIES (preview)" in out and "Entry cleared" in out and "All entries cleared" in out
    assert app.birth.time_accuracy == "unknown" and app.birth.name == "Asha Rao"


def test_hotkeys_language_notes_and_export(monkeypatch, tmp_path):
    """L switches language and redraws the page; N saves the page to Notes; V opens notes; export in both layouts/languages."""
    from database.repository import Repository
    from core.app import App
    from core import capture, i18n
    from modules import birth_input, notes_menu
    import main
    from reports import document as D
    keys = ["y", "Test User", "13/01/2001", "10:30 AM", "", "pune", "", "5"]
    script(monkeypatch, keys)
    app = App(Repository(tmp_path / "h.db"))
    app.ensure_consent_asked()
    assert birth_input.birth_screen(app)
    from modules import common
    common._APP[0] = app
    nav.HOOKS.update(language_changed=lambda l: setattr(app.settings, "language", l), add_note=lambda: notes_menu.add_current(app))
    # open "Planetary Positions" (menu 7): at the first pause press N (save), then L (switch, page redraws), then Enter, Enter...
    seq = iter(["7", "n", "l", "", "", "", "", "", "", "", "", "", "0"])
    def fake(prompt):
        if "Enter next" in prompt or "Enter = next" in prompt:
            return ""
        return next(seq)
    monkeypatch.setattr(nav, "read_line", fake)
    with pytest.raises(ExitApp):
        main.dashboard(app).run()
    assert i18n.language() == "hi"                          # L switched the language mid-page
    notes = app.repo.list_notes(app.profile_id)
    assert len(notes) == 1 and len(notes[0]["payload"]["items"]) >= 9
    # the saved note exports in Hindi and English, normal and structured
    for mode in ("normal", "structured"):
        for lang in ("en", "hi", "both"):
            out = D.build(notes, mode, lang, "txt", "Test")
            assert ("क्या करें" in out) if lang != "en" else ("What to DO" in out)
    i18n.set_language("en")
