"""Panchang: tithi, vara, nakshatra, yoga, karana + sunrise/sunset, Rahu Kaal, Abhijit Muhurat."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from . import ephem
from .constants import NAKSHATRAS, WEEKDAYS, WEEKDAY_LORDS
from .nakshatra import nakshatra_of

TITHIS = ["Pratipada", "Dwitiya", "Tritiya", "Chaturthi", "Panchami", "Shashthi", "Saptami",
          "Ashtami", "Navami", "Dashami", "Ekadashi", "Dwadashi", "Trayodashi", "Chaturdashi"]
YOGAS = ["Vishkambha", "Priti", "Ayushman", "Saubhagya", "Shobhana", "Atiganda", "Sukarma",
         "Dhriti", "Shula", "Ganda", "Vriddhi", "Dhruva", "Vyaghata", "Harshana", "Vajra",
         "Siddhi", "Vyatipata", "Variyana", "Parigha", "Shiva", "Siddha", "Sadhya", "Shubha",
         "Shukla", "Brahma", "Indra", "Vaidhriti"]
MOVABLE_KARANAS = ["Bava", "Balava", "Kaulava", "Taitila", "Gara", "Vanija", "Vishti (Bhadra)"]
# Rahu Kaal = this (1-based) eighth of the daytime, by weekday Mon..Sun
RAHU_KAAL_PART = [2, 7, 5, 6, 4, 3, 8]


@dataclass
class Panchang:
    date: str
    weekday: str
    weekday_lord: str
    tithi: str
    paksha: str
    nakshatra: str
    yoga: str
    karana: str
    sunrise: datetime | None
    sunset: datetime | None
    rahu_kaal: tuple[datetime, datetime] | None
    abhijit: tuple[datetime, datetime] | None
    moon_lon: float
    sun_lon: float


def tithi_info(sun_lon: float, moon_lon: float) -> tuple[str, str, int]:
    diff = (moon_lon - sun_lon) % 360
    n = int(diff // 12)                       # 0..29
    paksha = "Shukla (waxing)" if n < 15 else "Krishna (waning)"
    if n == 14:
        name = "Purnima"
    elif n == 29:
        name = "Amavasya"
    else:
        name = TITHIS[n % 15]
    return name, paksha, int(diff // 6)       # last value = half-tithi index for karana


def karana_name(half_tithi: int) -> str:
    if half_tithi == 0:
        return "Kimstughna"
    if half_tithi >= 57:
        return ["Shakuni", "Chatushpada", "Naga"][half_tithi - 57]
    return MOVABLE_KARANAS[(half_tithi - 1) % 7]


def yoga_name(sun_lon: float, moon_lon: float) -> str:
    return YOGAS[int(((sun_lon + moon_lon) % 360) // (360 / 27))]


def compute(provider, when_local: datetime, lat: float, lon: float) -> Panchang:
    """`when_local` must be timezone-aware."""
    raw, _ = provider.raw_positions(when_local.astimezone(timezone.utc), lat, lon)
    sun, moon = raw["Sun"][0], raw["Moon"][0]
    tithi, paksha, half = tithi_info(sun, moon)

    midnight = when_local.replace(hour=0, minute=0, second=0, microsecond=0)
    sunrise = sunset = rahu = abhijit = None
    if ephem.available():
        sunrise, sunset = ephem.sun_rise_set(midnight, lat, lon)
    # Vara runs sunrise to sunrise: before sunrise it is still the previous weekday.
    weekday_idx = when_local.weekday()
    if sunrise and when_local < sunrise:
        weekday_idx = (weekday_idx - 1) % 7
    if sunrise and sunset:
        eighth = (sunset - sunrise) / 8
        part = RAHU_KAAL_PART[when_local.weekday()]
        rahu = (sunrise + eighth * (part - 1), sunrise + eighth * part)
        fifteenth = (sunset - sunrise) / 15       # Abhijit = 8th of the 15 daytime muhurtas
        abhijit = (sunrise + fifteenth * 7, sunrise + fifteenth * 8)
    nak_idx, pada = nakshatra_of(moon)
    return Panchang(
        date=when_local.strftime("%d %b %Y"), weekday=WEEKDAYS[weekday_idx],
        weekday_lord=WEEKDAY_LORDS[weekday_idx], tithi=tithi, paksha=paksha,
        nakshatra=f"{NAKSHATRAS[nak_idx][0]} (pada {pada})", yoga=yoga_name(sun, moon),
        karana=karana_name(half), sunrise=sunrise, sunset=sunset, rahu_kaal=rahu,
        abhijit=abhijit, moon_lon=moon, sun_lon=sun)
