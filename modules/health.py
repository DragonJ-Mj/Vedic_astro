from core.i18n import L, T
from astrology import insights as I, interpret
from astrology.interpret import house_report
from astrology.models import Section
from core.navigation import Menu, MenuItem
from core.terminal_ui import disclaimer
from .common import view

NOTE = ("Astrology cannot diagnose disease or predict medical outcomes. Everything here is traditional "
        "symbolism only. For any health concern, please consult a qualified medical professional.")


def _wrap(fn):
    def go():
        disclaimer(NOTE)
        fn()
    return go


def _house(app, h, meaning):
    r = house_report(app.chart, h)
    view(app, [Section(T("House {h} - {m}", "भाव {h} - {m}", h=h, m=meaning), r["text"], "", "interpretation")], insights=[I.house_insight(app.chart, h)])


def menu(app) -> Menu:
    c = app.chart
    return Menu("Health & Wellness", [
        MenuItem("1", "Constitution & vitality overview", _wrap(lambda: view(app, interpret.career_sections(c, "health"), insights=[I.topic_insight(c, "health")]))),
        MenuItem("2", "Sixth house (strain, routine health)", _wrap(lambda: _house(app, 6, L("daily strain & recovery", "दैनिक तनाव और स्वास्थ्य-लाभ")))),
        MenuItem("3", "Eighth house (chronic themes, transformation)", _wrap(lambda: _house(app, 8, L("long-term themes", "दीर्घकालिक विषय")))),
        MenuItem("4", "Twelfth house (rest, expenses, retreat)", _wrap(lambda: _house(app, 12, L("rest & recovery", "विश्राम और स्वास्थ्य-लाभ")))),
        MenuItem("5", "Planetary influences on wellness (all 9)", _wrap(lambda: view(app, [], insights=[I.health_planet_insight(c, p) for p in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu")]))),
        MenuItem("6", "Traditional wellness practices", _wrap(lambda: view(app, [], insights=[I.remedy_type_insight("Mantra"), I.remedy_type_insight("Fasting"), I.remedy_type_insight("Prayer")]))),
    ])
