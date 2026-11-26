"""Turns raw sidereal longitudes (from ANY provider) into a fully annotated Chart.

Providers only have to supply longitudes + speeds + ascendant. Signs, nakshatras, houses,
dignity, combustion and so on are derived here, so results are consistent across providers.
"""
from __future__ import annotations

from .constants import (COMBUST_ORB, COMBUST_ORB_RETRO, DEBILITATION, ENEMIES, EXALTATION,
                        FRIENDS, NAK_SPAN, OWN_SIGNS, PADA_SPAN, PLANETS, SIGN_LORDS)
from .models import BirthDetails, Chart, PlanetPosition, Settings


def angular_distance(a: float, b: float) -> float:
    d = abs(a - b) % 360
    return min(d, 360 - d)


def dignity_of(planet: str, sign: int) -> str:
    if planet in ("Rahu", "Ketu"):
        return "-"
    if EXALTATION.get(planet) == sign:
        return "exalted"
    if DEBILITATION.get(planet) == sign:
        return "debilitated"
    if sign in OWN_SIGNS.get(planet, []):
        return "own"
    lord = SIGN_LORDS[sign]
    if lord in FRIENDS.get(planet, set()):
        return "friend"
    if lord in ENEMIES.get(planet, set()):
        return "enemy"
    return "neutral"


def build_position(name: str, lon: float, speed: float, lagna_sign: int) -> PlanetPosition:
    lon %= 360
    sign = int(lon // 30)
    nak = int(lon // NAK_SPAN)
    pada = int((lon % NAK_SPAN) // PADA_SPAN) + 1
    retro = speed < 0 if name not in ("Rahu", "Ketu", "Sun", "Moon") else name in ("Rahu", "Ketu")
    return PlanetPosition(
        name=name, longitude=lon, speed=speed, sign=sign, deg_in_sign=lon % 30,
        nakshatra=nak, pada=pada, house=(sign - lagna_sign) % 12 + 1,
        retrograde=retro, dignity=dignity_of(name, sign),
    )


def build_chart(birth: BirthDetails, raw: dict[str, tuple[float, float]], asc_lon: float,
                settings: Settings, provider_name: str) -> Chart:
    lagna_sign = int(asc_lon % 360 // 30)
    planets = {p: build_position(p, *raw[p], lagna_sign) for p in PLANETS}
    sun = planets["Sun"]
    for p, pos in planets.items():
        orb_table = COMBUST_ORB_RETRO if (pos.retrograde and p in COMBUST_ORB_RETRO) else COMBUST_ORB
        if p in orb_table:
            pos.combust = angular_distance(pos.longitude, sun.longitude) <= orb_table[p]
    return Chart(birth=birth, lagna_lon=asc_lon % 360, planets=planets, provider=provider_name,
                 ayanamsa=settings.ayanamsa, house_system=settings.house_system, node=settings.node)


def positions_at(raw: dict[str, tuple[float, float]], lagna_sign: int = 0) -> dict[str, PlanetPosition]:
    """Transit positions: houses are counted from Aries unless a lagna sign is given."""
    return {p: build_position(p, *raw[p], lagna_sign) for p in PLANETS}
