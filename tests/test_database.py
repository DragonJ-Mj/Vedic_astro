from astrology.models import BirthDetails, Settings
from astrology.providers import get_provider
from database.repository import Repository

B = BirthDetails("A", "2001-01-13", "10:30", "Indore", 22.7, 75.8, "Asia/Kolkata")


def test_profiles_cache_settings_and_delete(tmp_path):
    repo = Repository(tmp_path / "x.db")
    pid = repo.save_profile(B)
    assert repo.save_profile(B) == pid                       # no duplicates
    chart = get_provider(Settings()).calculate_chart(B)
    repo.cache_chart(pid, "k", chart)
    assert repo.cached_chart(pid, "k").moon.nakshatra == chart.moon.nakshatra
    assert repo.cached_chart(pid, "other") is None
    s = Settings(ayanamsa="raman", language="hi")
    repo.save_settings(s)
    loaded = repo.load_settings({})
    assert loaded.ayanamsa == "raman" and loaded.language == "hi"
    repo.delete_profile(pid)
    assert repo.list_profiles() == [] and repo.cached_chart(pid, "k") is None


def test_report_and_exports(tmp_path):
    from core import i18n
    from core.app import App
    from reports import document as D, kundli_report
    app = App(Repository(tmp_path / "y.db"))
    app.birth = B
    app.chart = get_provider(app.settings).calculate_chart(B)
    pages = [{"payload": D.snapshot_page(t, items)} for t, items in kundli_report.collect(app)]
    assert len(pages) >= 15
    for mode in ("normal", "structured"):
        for lang in ("en", "hi", "both"):
            for fmt in ("txt", "html"):
                text = D.build(pages, mode, lang, fmt, "A B")
                assert len(text) > 5000
                p = D.save(text, "A B", mode, lang, fmt, tmp_path)
                assert p.read_text(encoding="utf-8").strip()
    s_en = D.build(pages, "structured", "en", "txt", "A B")
    for head in ("Good points", "Bad points", "What to DO", "What NOT to do", "Remedies (traditional)", "Mantras to follow", "Charity (daan)", "Expected results"):
        assert head in s_en
    s_hi = D.build(pages, "structured", "hi", "txt", "A B")
    for head in ("क्या करें", "क्या न करें", "जपने योग्य मंत्र", "दान", "अपेक्षित परिणाम"):
        assert head in s_hi
    assert i18n.language() == "en"            # snapshotting restores the language


def test_notes_store_and_session_notes(tmp_path):
    repo = Repository(tmp_path / "n.db")
    pid = repo.save_profile(B)
    repo.add_note(pid, {"page": "x", "items": []})
    repo.add_note(pid, {"page": "y", "items": []})
    assert [n["payload"]["page"] for n in repo.list_notes(pid)] == ["x", "y"]       # appended in order
    repo.delete_note(pid, repo.list_notes(pid)[0]["id"])
    assert len(repo.list_notes(pid)) == 1
    repo.add_note(None, {"page": "s", "items": []})
    assert len(repo.list_notes(None)) == 1
    repo.clear_notes(None); repo.clear_notes(pid)
    assert repo.list_notes(pid) == [] and repo.list_notes(None) == []
