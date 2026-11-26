from datetime import date, datetime

import pytest

from astrology import compatibility as C, dasha, dosha, numerology, panchang, yoga
from astrology.constants import DASHA_YEARS
from astrology.models import BirthDetails, Settings
from astrology.providers import get_provider

B1 = BirthDetails("A", "2001-01-13", "10:30", "Indore", 22.7196, 75.8577, "Asia/Kolkata")
B2 = BirthDetails("B", "1999-05-02", "06:15", "Pune", 18.52, 73.86, "Asia/Kolkata")
P = get_provider(Settings())
C1, C2 = P.calculate_chart(B1), P.calculate_chart(B2)


def test_dasha_balance_and_cycle():
    tl = dasha.timeline(C1)
    assert [p.lord for p in tl][:2] == ["Venus", "Sun"]
    total_years = sum((p.end - p.start).days for p in tl) / 365.2425
    assert total_years == pytest.approx(120, abs=0.05)
    for md in tl:
        subs = dasha.sub_periods(md)
        assert subs[0].start == md.start and subs[-1].end == md.end
        assert len(subs) == 9
    # antardasha length rule: md_years * ad_years / 120
    venus = tl[0]
    assert dasha.sub_periods(venus)[0].days / 365.2425 == pytest.approx(DASHA_YEARS["Venus"] * DASHA_YEARS["Venus"] / 120, abs=0.01)


def test_current_period_chain():
    chain = dasha.current_periods(C1, datetime(2026, 11, 22))
    assert [p.level for p in chain] == [0, 1, 2]
    assert chain[0].lord == "Moon" and chain[1].lord == "Saturn"


def test_panchang_tithi_and_karana():
    assert panchang.tithi_info(0, 0)[0] == "Pratipada"
    assert panchang.tithi_info(0, 180)[0] == "Purnima" or panchang.tithi_info(0, 175)[0] == "Purnima"
    assert panchang.tithi_info(0, 359)[0] == "Amavasya"
    assert panchang.karana_name(0) == "Kimstughna" and panchang.karana_name(59) == "Naga"
    assert panchang.yoga_name(0, 0) == "Vishkambha"


def test_panchang_compute_has_sun_times():
    from zoneinfo import ZoneInfo
    pg = panchang.compute(P, datetime(2026, 11, 22, 10, tzinfo=ZoneInfo("Asia/Kolkata")), 18.52, 73.86)
    assert pg.sunrise < pg.abhijit[0] < pg.abhijit[1] < pg.sunset and pg.rahu_kaal[1] <= pg.sunset
    assert pg.weekday == "Sunday"


def test_numerology():
    assert numerology.reduce(29) == 11 and numerology.reduce(38) == 11 and numerology.reduce(39) == 3
    assert numerology.birth_number(date(2001, 1, 13)) == 4
    assert numerology.name_number("a") == 1


def test_ashtakoota_bounds_and_symmetry_of_nadi():
    koots = C.ashtakoota(C1, C2)
    assert sum(k.maximum for k in koots) == 36
    assert all(0 <= k.score <= k.maximum for k in koots)
    same = C.ashtakoota(C1, C1)
    assert next(k for k in same if k.name == "Nadi").score == 0       # same nadi -> dosha
    assert next(k for k in same if k.name == "Gana").score == 6


def test_findings_have_required_fields():
    for f in yoga.all_yogas(C1) + dosha.all_doshas(C1):
        assert f.name and f.rule and isinstance(f.present, bool)


def test_unknown_time_flag_roundtrip():
    b = BirthDetails("U", "2001-01-13", "12:00", "Indore", 22.7, 75.8, "Asia/Kolkata", "unknown")
    c = P.calculate_chart(b)
    assert not c.time_reliable
    from astrology.interpret import caveat
    assert "unknown" in caveat(c).lower()


def test_chart_serialisation_roundtrip():
    from astrology.models import Chart
    c = Chart.from_dict(C1.to_dict())
    assert c.lagna_lon == C1.lagna_lon and c.planets["Moon"].nakshatra == C1.planets["Moon"].nakshatra
