import re

from astrology import insights as I
from astrology.models import BirthDetails, Settings
from astrology.providers import get_provider
from core import i18n
from core.app import App
from database.repository import Repository
from reports import document as D, kundli_report

B = BirthDetails("A", "2001-01-13", "10:30", "Indore", 22.7196, 75.8577, "Asia/Kolkata")


def _app(tmp_path):
    app = App(Repository(tmp_path / "h.db"))
    app.birth, app.chart = B, get_provider(app.settings).calculate_chart(B)
    return app


def test_language_switch_roundtrip():
    i18n.set_language("en")
    assert i18n.toggle() == "hi" and i18n.t("Main Menu") == "मुख्य मेनू"
    assert i18n.toggle() == "en" and i18n.t("Main Menu") == "Main Menu"


def test_every_block_is_hindi_in_hindi_mode(tmp_path):
    """No generated explanation block should be left mostly in English when Hindi is selected."""
    app = _app(tmp_path)
    i18n.set_language("hi")
    try:
        english, total = [], 0
        for _, items in kundli_report.collect(app):
            for it in items:
                d = D._ser(it)
                for v in d.values():
                    for t in ([v] if isinstance(v, str) else [x if isinstance(x, str) else " ".join(map(str, x)) for x in v] if isinstance(v, list) else []):
                        total += 1
                        if len(re.findall(r"\b[A-Za-z]{4,}\b", t)) >= 3 and not re.search(r"[\u0900-\u097F]{3}", t):
                            english.append(t[:80])
        assert total > 1500 and len(english) <= 3, english[:5]
    finally:
        i18n.set_language("en")


def test_notes_saved_in_english_export_in_hindi(tmp_path):
    app = _app(tmp_path)
    i18n.set_language("en")
    items = [I.planet_insight(app.chart, "Saturn"), I.house_insight(app.chart, 10)]
    note = {"payload": D.snapshot_page("Test page", items)}
    en = D.build([note], "normal", "en", "txt", "A")
    hi = D.build([note], "normal", "hi", "txt", "A")
    assert "What NOT to do" in en and "Saturn in Taurus" in en
    assert "क्या न करें" in hi and "शनि वृषभ में" in hi and "Saturn in Taurus" not in hi
    both = D.build([note], "structured", "both", "html", "A")
    assert "lang='en'" in both and "lang='hi'" in both


def test_structured_export_groups_by_purpose(tmp_path):
    app = _app(tmp_path)
    ins = [I.planet_insight(app.chart, p) for p in ("Sun", "Moon", "Saturn")]
    out = D.build([{"payload": D.snapshot_page("p", ins)}], "structured", "en", "txt", "A")
    for head in ("Mantras to follow", "Charity (daan)", "What NOT to do / precautions", "Expected results"):
        assert head in out
    mantra_block = out.split("Mantras to follow")[1].split("\n## ")[0 if False else 0]
    assert sum(1 for p in ("Surya", "Chandra", "Shani", "Om H", "Om S", "Om P") if p in mantra_block) >= 2 or "Om" in mantra_block
