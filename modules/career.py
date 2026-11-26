from astrology import dasha as D, insights as I, interpret
from core.navigation import Menu, MenuItem
from .common import view


def _dasha(app):
    c = app.chart
    cur = D.current_periods(c)
    ins = [I.period_insight(c, p.lord, D.LEVELS[p.level]) for p in cur[:2]]
    view(app, [interpret.dasha_career_section(c)], insights=ins)


def _fields(app):
    view(app, [], insights=[I.career_fields_insight(app.chart)])


def menu(app) -> Menu:
    def f(key):
        return lambda: view(app, interpret.career_sections(app.chart, key), insights=[I.topic_insight(app.chart, key)])
    return Menu("Career & Finance", [
        MenuItem("1", "Career prospects", f("career")),
        MenuItem("2", "Job opportunities (private sector)", f("job_private")),
        MenuItem("3", "Government / institutional work", f("job_gov")),
        MenuItem("4", "Business prospects", f("business")),
        MenuItem("5", "Financial stability", f("finance")),
        MenuItem("6", "Education", f("education")),
        MenuItem("7", "Foreign opportunities", f("foreign")),
        MenuItem("8", "Professional growth", f("growth")),
        MenuItem("9", "Career-related Dasha", lambda: _dasha(app)),
        MenuItem("10", "Suitable career fields for me", lambda: _fields(app)),
    ])
