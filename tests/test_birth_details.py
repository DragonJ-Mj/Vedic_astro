import pytest

from core import validators as V


def test_date_parsing():
    assert V.parse_date("13/01/2001").isoformat() == "2001-01-13"
    assert V.parse_date("13-01-2001").isoformat() == "2001-01-13"


@pytest.mark.parametrize("bad", ["2001/01/13", "31/02/2000", "", "01/01/3000", "01/01/1850"])
def test_bad_dates(bad):
    with pytest.raises(V.ValidationError):
        V.parse_date(bad)


@pytest.mark.parametrize("raw,expected", [("10:30 AM", "10:30"), ("10:30pm", "22:30"), ("22:15", "22:15"), ("12:00 AM", "00:00")])
def test_time_parsing(raw, expected):
    assert V.parse_time(raw) == expected


def test_bad_time():
    with pytest.raises(V.ValidationError):
        V.parse_time("25:99")


def test_name_and_accuracy():
    assert V.parse_name("  Monish   Namdeo ") == "Monish Namdeo"
    with pytest.raises(V.ValidationError):
        V.parse_name("")
    assert V.parse_accuracy("3") == "unknown"


def test_manual_location():
    assert V.parse_latlon_tz("18.52, 73.86, Asia/Kolkata") == (18.52, 73.86, "Asia/Kolkata")
    with pytest.raises(V.ValidationError):
        V.parse_latlon_tz("999, 0, Asia/Kolkata")


def test_offline_city_lookup():
    from core.location import resolve
    p = resolve("Pune")
    assert p.tz == "Asia/Kolkata" and abs(p.lat - 18.52) < 0.1
