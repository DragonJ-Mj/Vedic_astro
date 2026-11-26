from datetime import date, datetime
from zoneinfo import ZoneInfo

from astrology import insights as I, muhurta, numerology as N, transit
from astrology.constants import PLANETS
from astrology.models import BirthDetails, Settings
from astrology.numerology_kb import NUM_KB
from astrology.providers import get_provider

B = BirthDetails("A", "2001-01-13", "10:30", "Indore", 22.7196, 75.8577, "Asia/Kolkata")
C = get_provider(Settings()).calculate_chart(B)


def complete(i):
    assert i.title and i.good and i.bad and (i.precautions or i.improve)


def test_every_chart_element_has_good_bad_and_advice():
    for p in PLANETS:
        i = I.planet_insight(C, p); complete(i); assert i.remedies and i.example
    for h in range(1, 13):
        i = I.house_insight(C, h); complete(i); assert i.improve
    for k in ("career", "job_gov", "job_private", "business", "finance", "education", "foreign", "growth", "health", "marriage"):
        complete(I.topic_insight(C, k))
    for k in ("d1", "d9", "bhava"):
        complete(I.chart_reading_insight(C, k))
    for p in PLANETS:
        complete(I.health_planet_insight(C, p))
    for i in range(27):
        complete(I.nakshatra_insight(C, i, "x"))


def test_numerology_insights_for_every_number():
    for n in NUM_KB:
        i = I.number_insight(n, "x"); complete(i); assert i.remedies and i.improve
    complete(I.grid_insight(date(2001, 1, 13)))
    for p in N.pinnacles(date(2001, 1, 13)):
        complete(I.pinnacle_insight(p))


def test_numerology_values():
    d = date(2001, 1, 13)
    assert N.destiny_number(d) == 8 and N.birth_number(d) == 4
    g = N.lo_shu(d)
    assert g["counts"][1] == 3 and 5 in g["missing"]
    assert N.harmony(1, 1)[0] == "same" and N.harmony(1, 8)[0] == "tense"


def test_muhurta_choghadiya_matches_published_tables():
    dt = muhurta.day_times(datetime(2026, 11, 23, 9, tzinfo=ZoneInfo("Asia/Kolkata")), 18.52, 73.86)   # a Monday
    assert [s.name for s in dt.chog_day] == ["Amrit", "Kaal", "Shubh", "Rog", "Udveg", "Char", "Labh", "Amrit"]
    assert [s.name for s in dt.chog_night] == ["Char", "Labh", "Amrit", "Kaal", "Shubh", "Rog", "Udveg", "Char"]
    assert dt.rahu[0] > dt.sunrise and dt.rahu[1] < dt.sunset
    assert len(dt.horas) == 24 and dt.horas[0].name == "Moon"
    for act in muhurta.ACTIVITIES:
        for s, _ in muhurta.best_slots(dt, act):
            assert not muhurta.overlaps(s, dt.rahu)


def test_sade_sati_timeline_cycles():
    rows = transit.merged_sade_sati(C)
    sade = [r for r in rows if r["label"].startswith("Sade")]
    assert sade and all(6 <= (r["end"] - r["start"]).days / 365.25 <= 8.6 for r in sade)


def test_life_helpers():
    complete(I.lucky_insight(C)); complete(I.career_fields_insight(C)); complete(I.partner_insight(C))
    complete(I.sade_sati_insight()); complete(I.timing_insight())
