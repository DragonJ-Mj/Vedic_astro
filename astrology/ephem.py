"""Thin wrapper around Swiss Ephemeris (pyswisseph). Uses the built-in Moshier ephemeris,
so no external data files are required (accuracy ~1 arc-second for the planets)."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

try:
    import swisseph as swe
except ImportError:  # pragma: no cover
    swe = None

AYANAMSAS = {}
if swe:
    AYANAMSAS = {"lahiri": swe.SIDM_LAHIRI, "raman": swe.SIDM_RAMAN,
                 "krishnamurti": swe.SIDM_KRISHNAMURTI}

_BODIES = None


def available() -> bool:
    return swe is not None


def julian_day(dt_utc: datetime) -> float:
    dt = dt_utc.astimezone(timezone.utc)
    return swe.julday(dt.year, dt.month, dt.day, dt.hour + dt.minute / 60 + dt.second / 3600)


def sidereal_positions(dt_utc: datetime, ayanamsa: str = "lahiri", node: str = "mean"):
    swe.set_sid_mode(AYANAMSAS.get(ayanamsa, swe.SIDM_LAHIRI))
    jd = julian_day(dt_utc)
    flags = swe.FLG_MOSEPH | swe.FLG_SIDEREAL | swe.FLG_SPEED
    bodies = {"Sun": swe.SUN, "Moon": swe.MOON, "Mars": swe.MARS, "Mercury": swe.MERCURY,
              "Jupiter": swe.JUPITER, "Venus": swe.VENUS, "Saturn": swe.SATURN,
              "Rahu": swe.MEAN_NODE if node == "mean" else swe.TRUE_NODE}
    raw = {}
    for name, body in bodies.items():
        res, _ = swe.calc_ut(jd, body, flags)
        raw[name] = (res[0] % 360, res[3])
    rahu_lon, rahu_speed = raw["Rahu"]
    raw["Ketu"] = ((rahu_lon + 180) % 360, rahu_speed)
    return raw


def sidereal_ascendant(dt_utc: datetime, lat: float, lon: float, ayanamsa: str = "lahiri") -> float:
    swe.set_sid_mode(AYANAMSAS.get(ayanamsa, swe.SIDM_LAHIRI))
    _, ascmc = swe.houses_ex(julian_day(dt_utc), lat, lon, b"W", swe.FLG_SIDEREAL)
    return ascmc[0] % 360


def ayanamsa_value(dt_utc: datetime, ayanamsa: str = "lahiri") -> float:
    swe.set_sid_mode(AYANAMSAS.get(ayanamsa, swe.SIDM_LAHIRI))
    return swe.get_ayanamsa_ut(julian_day(dt_utc))


def sun_rise_set(local_midnight: datetime, lat: float, lon: float):
    """Sunrise & sunset (aware datetimes, local tz) for the civil day that starts at local_midnight."""
    jd0 = julian_day(local_midnight)
    out = []
    for flag in (swe.CALC_RISE, swe.CALC_SET):
        res, tret = swe.rise_trans(jd0, swe.SUN, flag | swe.BIT_DISC_CENTER,
                                   (lon, lat, 0.0), 1013.25, 15.0, swe.FLG_MOSEPH)
        if res != 0:
            return None, None  # circumpolar
        y, m, d, h = swe.revjul(tret[0])
        dt = datetime(y, m, d, tzinfo=timezone.utc) + timedelta(hours=h)
        out.append(dt.astimezone(local_midnight.tzinfo))
    return out[0], out[1]
