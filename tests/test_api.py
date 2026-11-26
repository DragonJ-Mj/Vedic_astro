"""Provider-layer tests. The Prokerala test uses a fake response: it checks OUR parsing and
error handling, it does not prove the live API matches (see README)."""
from datetime import datetime, timezone

import pytest

from astrology.models import BirthDetails, Settings
from astrology.providers import ProviderError, get_provider
from astrology.providers.prokerala import PlanetPositionResponse, ProkeralaProvider

BIRTH = BirthDetails("T", "2001-01-13", "10:30", "Indore", 22.7196, 75.8577, "Asia/Kolkata")


def test_local_matches_known_sun_position():
    raw, _ = get_provider(Settings()).raw_positions(datetime(2000, 1, 1, 12, tzinfo=timezone.utc), 0, 0)
    assert 256.0 < raw["Sun"][0] < 257.0        # tropical 280.4 minus Lahiri ayanamsa ~23.9


def test_chart_is_consistent():
    c = get_provider(Settings()).calculate_chart(BIRTH)
    assert c.planets["Ketu"].longitude == pytest.approx((c.planets["Rahu"].longitude + 180) % 360)
    assert c.lagna_sign == 10 and c.moon.sign == 4 and c.sun.sign == 8   # Aquarius / Leo / Sagittarius
    assert sorted(p.house for p in c.planets.values() if p.name == "Sun") == [11]


def test_ayanamsa_setting_changes_result():
    a = get_provider(Settings(ayanamsa="lahiri")).calculate_chart(BIRTH)
    b = get_provider(Settings(ayanamsa="raman")).calculate_chart(BIRTH)
    assert abs(a.sun.longitude - b.sun.longitude) > 0.5


def test_unknown_provider():
    with pytest.raises(ProviderError):
        get_provider(Settings(provider="nope"))


def test_prokerala_requires_credentials(monkeypatch):
    import config
    monkeypatch.setattr(config, "PROKERALA_CLIENT_ID", "")
    ProkeralaProvider._token = None
    with pytest.raises(ProviderError, match="credentials"):
        ProkeralaProvider(Settings(provider="prokerala")).raw_positions(datetime.now(timezone.utc), 0, 0)


def _fake(names, asc=True):
    items = [{"name": n, "longitude": 10.0 * i, "is_retrograde": n == "Saturn"} for i, n in enumerate(names)]
    if asc:
        items.append({"name": "Ascendant", "longitude": 123.4})
    return PlanetPositionResponse.model_validate({"status": "ok", "data": {"planet_position": items}})


NINE = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]


def test_prokerala_parse_ok():
    raw, asc = ProkeralaProvider._parse(_fake(NINE))
    assert asc == pytest.approx(123.4) and raw["Saturn"][1] < 0 and raw["Sun"][0] == 0


def test_prokerala_missing_planet_is_not_invented():
    with pytest.raises(ProviderError, match="missing"):
        ProkeralaProvider._parse(_fake(NINE[:-1]))
    with pytest.raises(ProviderError, match="Ascendant"):
        ProkeralaProvider._parse(_fake(NINE, asc=False))
