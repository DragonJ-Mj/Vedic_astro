from astrology import life
from astrology.knowledge import DASHA_KB, GEM_KB, PLANET_KB
from astrology.models import BirthDetails, Settings
from astrology.providers import get_provider

C = get_provider(Settings()).calculate_chart(BirthDetails("A", "2001-01-13", "10:30", "Indore", 22.7196, 75.8577, "Asia/Kolkata"))


def test_scores_in_range_and_cover_all_areas():
    s = life.all_area_scores(C)
    assert set(s) == set(life.AREAS) and all(5 <= v <= 95 for v in s.values())
    assert all(0 <= v <= 100 for v in life.planet_strengths(C).values())


def test_items_are_complete():
    for it in life.strengths(C) + life.weaknesses(C):
        assert it.title and it.why and it.meaning and it.example


def test_improvement_plan_and_forecasts():
    for a in life.AREAS:
        p = life.improvement_plan(C, a)
        assert p["practical"] and p["facts"]
    yrs = life.forecast_years(C)
    assert len(yrs) == 10 and all(set(r["ratings"].values()) <= {"good", "mixed", "tough"} for r in yrs)
    months = life.forecast_months(C, 12)
    assert len(months) == 12 and months[0]["advice"]


def test_gem_advice_follows_classical_rules():
    g = life.gem_advice(C)
    names = [p for p, _, _ in g["recommended"]]
    assert "Saturn" in names                       # Aquarius Lagna -> Saturn is the Lagna lord
    avoid = [p for p, _ in g["avoid"]]
    assert "Moon" in avoid                         # Moon rules only the 6th for Aquarius Lagna
    assert not set(names) & set(avoid)
    assert all(p in GEM_KB for p in names + avoid)


def test_knowledge_base_complete():
    for p in PLANET_KB.values():
        assert all(p[k] for k in ("meaning", "benefit", "drawback", "example", "improve"))
    assert len(DASHA_KB) == 9
