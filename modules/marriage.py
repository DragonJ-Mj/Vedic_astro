from astrology import dosha, insights as I, interpret
from astrology.models import Section
from core.navigation import Menu, MenuItem
from .common import view


def _manglik(app):
    f = dosha.mangal_dosha(app.chart)
    view(app, [Section("Manglik Dosha", f"{'Present' if f.present else 'Not present'} ({f.strength or 'n/a'}). {f.cancellation}",
                       f"Rule: {f.rule}\nReading: {f.reading}", "calculation")], insights=[I.finding_insight(app.chart, f)])


def menu(app) -> Menu:
    c = app.chart
    def m(key, ins):
        return lambda: view(app, interpret.marriage_sections(c, key), insights=ins())
    return Menu("Love & Marriage", [
        MenuItem("1", "Seventh house analysis", m("house7", lambda: [I.topic_insight(c, "marriage"), I.house_insight(c, 7)])),
        MenuItem("2", "Venus & Jupiter analysis", m("venus_jupiter", lambda: [I.planet_insight(c, "Venus"), I.planet_insight(c, "Jupiter")])),
        MenuItem("3", "Manglik Dosha", lambda: _manglik(app)),
        MenuItem("4", "Navamsa interpretation", m("navamsa", lambda: [I.chart_reading_insight(c, "d9")])),
        MenuItem("5", "Traditional marriage timing", m("timing", lambda: [I.timing_insight()])),
        MenuItem("6", "Ideal partner profile & relationship style", lambda: view(app, [], insights=[I.partner_insight(c), I.house_insight(c, 5)])),
        MenuItem("7", "Relationship compatibility (second person)", lambda: __import__("modules.matching", fromlist=["x"]).run_match(app)),
    ])
