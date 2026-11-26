from astrology import insights as I, interpret
from .common import view


def run(app):
    c = app.chart
    view(app, interpret.general_sections(c), insights=[
        I.sign_insight(c, c.lagna_sign, "Your Lagna (personality)"), I.sign_insight(c, c.moon.sign, "Your Moon sign (mind)"),
        I.nakshatra_insight(c, c.moon.nakshatra, "Your birth star")])
