"""Collects every explanation block for the active chart (each block can be regenerated in English or Hindi)."""
from __future__ import annotations

from datetime import date

from astrology import dasha as D, dosha, insights as I, interpret, life, numerology as N, transit, yoga
from astrology.constants import PLANETS
from astrology.knowledge2 import REMEDY_GUIDE
from core.i18n import L


def collect(app) -> list:
    c, b = app.chart, app.birth
    pages = []
    add = lambda title, items: pages.append((title, [i for i in items if i is not None]))
    add(L("General astrology", "सामान्य ज्योतिष"), interpret.general_sections(c) + [I.sign_insight(c, c.lagna_sign, "Your Lagna (personality)"), I.sign_insight(c, c.moon.sign, "Your Moon sign (mind)"),
                                                                                     I.nakshatra_insight(c, c.moon.nakshatra, "Your birth star")])
    add(L("Planets", "ग्रह"), [I.planet_insight(c, p) for p in PLANETS])
    add(L("Houses", "भाव"), [I.house_insight(c, h) for h in range(1, 13)])
    add(L("Reading the charts", "कुंडलियाँ कैसे पढ़ें"), [I.chart_reading_insight(c, k) for k in ("d1", "d9", "bhava")])
    cur = D.current_periods(c)
    add(L("Running dasha", "चल रही दशा"), [I.period_insight(c, p.lord, D.LEVELS[p.level]) for p in cur])
    add(L("Yogas & Doshas", "योग और दोष"), [I.finding_insight(c, f) for f in yoga.all_yogas(c) + dosha.all_doshas(c)])
    career = []
    for key in ("career", "job_private", "job_gov", "business", "finance", "education", "foreign", "growth"):
        career += interpret.career_sections(c, key) + [I.topic_insight(c, key)]
    add(L("Career, finance & education", "करियर, धन और शिक्षा"), career + [interpret.dasha_career_section(c), I.career_fields_insight(c)])
    add(L("Health & wellness", "स्वास्थ्य"), interpret.career_sections(c, "health") + [I.topic_insight(c, "health")] + [I.health_planet_insight(c, p) for p in PLANETS])
    add(L("Love & marriage", "प्रेम और विवाह"), interpret.marriage_sections(c, "house7") + interpret.marriage_sections(c, "timing") + [I.topic_insight(c, "marriage"), I.house_insight(c, 7), I.partner_insight(c), I.timing_insight()])
    try:
        cur_pos = app.provider().transit_positions(app.now(), b.lat, b.lon)
        gs = {g.planet: g for g in transit.gochar(c, cur_pos)}
        add(L("Current transits", "वर्तमान गोचर"), [I.transit_insight(c, p, gs[p]) for p in gs] + [I.sade_sati_insight()])
    except Exception:
        pass
    add(L("Strengths", "शक्तियाँ"), life.strengths_insights(c))
    add(L("Weak areas & precautions", "कमज़ोर क्षेत्र और सावधानियाँ"), life.weaknesses_insights(c))
    add(L("Improvement plan by life area", "जीवन क्षेत्र अनुसार सुधार योजना"), [life.improvement_insight(c, a) for a in life.AREAS])
    add(L("Gemstone guide", "रत्न मार्गदर्शन"), life.gem_insights(c))
    add(L("Do's & Don'ts", "क्या करें और क्या न करें"), life.do_dont_insights(c))
    add(L("Forecast", "पूर्वानुमान"), life.forecast_sections(c) + [I.lucky_insight(c)])
    add(L("Remedy types explained", "उपायों के प्रकार"), [I.remedy_type_insight(k) for k in REMEDY_GUIDE])
    dob = date.fromisoformat(b.date)
    nums = [("Birth number", N.birth_number(dob)), ("Life Path", N.destiny_number(dob)), ("Expression", N.expression_number(b.name)),
            ("Soul Urge", N.soul_urge(b.name)), ("Personality", N.personality_number(b.name)), ("Maturity", N.maturity_number(dob, b.name))]
    add(L("Numerology", "अंक ज्योतिष"), [I.number_insight(n, lbl) for lbl, n in nums] + [I.grid_insight(dob)] + [I.pinnacle_insight(p) for p in N.pinnacles(dob)])
    return pages
