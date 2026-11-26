"""Daily timing tools: Choghadiya, Hora, Rahu Kaal / Yamaganda / Gulika and a simple activity-timing helper."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta

from core.i18n import L, loc
from . import ephem

CHOG_ORDER = ["Udveg", "Char", "Labh", "Amrit", "Kaal", "Shubh", "Rog"]     # cyclic order
DAY_START = {6: "Udveg", 0: "Amrit", 1: "Rog", 2: "Labh", 3: "Shubh", 4: "Char", 5: "Kaal"}   # weekday(): Mon=0..Sun=6
CHOG_NATURE = {"Amrit": "excellent", "Shubh": "good", "Labh": "good (gains)", "Char": "neutral (movement, travel)",
               "Udveg": "avoid (anxiety, authority)", "Kaal": "avoid (obstacles)", "Rog": "avoid (health/conflict)"}
CHOG_GOOD = {"Amrit", "Shubh", "Labh", "Char"}
HORA_ORDER = ["Saturn", "Jupiter", "Mars", "Sun", "Venus", "Mercury", "Moon"]   # Chaldean
WEEKDAY_RULER = {0: "Moon", 1: "Mars", 2: "Mercury", 3: "Jupiter", 4: "Venus", 5: "Saturn", 6: "Sun"}
YAMA_PART = {6: 5, 0: 4, 1: 3, 2: 2, 3: 1, 4: 7, 5: 6}      # Yamaganda eighth by weekday
GULIKA_PART = {6: 7, 0: 6, 1: 5, 2: 4, 3: 3, 4: 2, 5: 1}

ACTIVITIES = {
    "Business / money matters": ({"Labh", "Amrit", "Shubh"}, {"Mercury", "Jupiter", "Venus"}),
    "Study / exams / learning": ({"Amrit", "Shubh", "Labh"}, {"Mercury", "Jupiter", "Moon"}),
    "Travel / journey": ({"Char", "Labh", "Amrit"}, {"Moon", "Mercury", "Jupiter", "Venus"}),
    "Marriage talk / relationships": ({"Shubh", "Amrit", "Labh"}, {"Venus", "Jupiter", "Moon"}),
    "Medical / health start": ({"Amrit", "Shubh"}, {"Sun", "Moon", "Jupiter"}),
    "Prayer / spiritual practice": ({"Amrit", "Shubh", "Char"}, {"Jupiter", "Sun", "Moon"}),
    "Hard work / discipline tasks": ({"Char", "Labh", "Shubh", "Amrit"}, {"Saturn", "Mars", "Mercury"}),
}


@dataclass
class Slot:
    start: datetime
    end: datetime
    name: str
    nature: str = ""

    def fmt(self) -> str:
        return f"{self.start:%I:%M %p} - {self.end:%I:%M %p}"


def _day_night(sunrise, sunset, next_sunrise):
    return sunrise, sunset, next_sunrise


_NAT_HI = {"excellent": "उत्कृष्ट", "good": "अच्छा", "good (gains)": "अच्छा (लाभ)", "neutral (movement, travel)": "सम (गति, यात्रा)", "avoid (anxiety, authority)": "टालें (चिंता, अधिकारी)",
           "avoid (obstacles)": "टालें (बाधाएँ)", "avoid (health/conflict)": "टालें (स्वास्थ्य/विवाद)"}


def nature(name: str) -> str:
    return L(CHOG_NATURE[name], _NAT_HI[CHOG_NATURE[name]])


def choghadiya(sunrise: datetime, sunset: datetime, next_sunrise: datetime, weekday: int) -> tuple[list[Slot], list[Slot]]:
    start = CHOG_ORDER.index(DAY_START[weekday])
    d_len = (sunset - sunrise) / 8
    day = [Slot(sunrise + d_len * i, sunrise + d_len * (i + 1), CHOG_ORDER[(start + i) % 7], nature(CHOG_ORDER[(start + i) % 7])) for i in range(8)]
    n_start = (start + 5) % 7
    n_len = (next_sunrise - sunset) / 8
    night = [Slot(sunset + n_len * i, sunset + n_len * (i + 1), CHOG_ORDER[(n_start + i) % 7], nature(CHOG_ORDER[(n_start + i) % 7])) for i in range(8)]
    return day, night


def hora(sunrise: datetime, sunset: datetime, next_sunrise: datetime, weekday: int) -> list[Slot]:
    first = HORA_ORDER.index(WEEKDAY_RULER[weekday])
    out = []
    d_len = (sunset - sunrise) / 12
    n_len = (next_sunrise - sunset) / 12
    for i in range(24):
        planet = HORA_ORDER[(first + i) % 7]
        if i < 12:
            s = sunrise + d_len * i; e = s + d_len
        else:
            s = sunset + n_len * (i - 12); e = s + n_len
        out.append(Slot(s, e, planet))
    return out


def eighth(sunrise: datetime, sunset: datetime, part: int) -> tuple[datetime, datetime]:
    L = (sunset - sunrise) / 8
    return sunrise + L * (part - 1), sunrise + L * part


@dataclass
class DayTimes:
    sunrise: datetime
    sunset: datetime
    chog_day: list[Slot]
    chog_night: list[Slot]
    horas: list[Slot]
    rahu: tuple[datetime, datetime]
    yama: tuple[datetime, datetime]
    gulika: tuple[datetime, datetime]
    weekday: int


def day_times(when_local: datetime, lat: float, lon: float) -> DayTimes | None:
    from .panchang import RAHU_KAAL_PART
    midnight = when_local.replace(hour=0, minute=0, second=0, microsecond=0)
    sr, ss = ephem.sun_rise_set(midnight, lat, lon)
    nsr, _ = ephem.sun_rise_set(midnight + timedelta(days=1), lat, lon)
    if not (sr and ss and nsr):
        return None
    wd = when_local.weekday()
    cd, cn = choghadiya(sr, ss, nsr, wd)
    return DayTimes(sr, ss, cd, cn, hora(sr, ss, nsr, wd), eighth(sr, ss, RAHU_KAAL_PART[wd]),
                    eighth(sr, ss, YAMA_PART[wd]), eighth(sr, ss, GULIKA_PART[wd]), wd)


def overlaps(a: Slot, rng: tuple[datetime, datetime]) -> bool:
    return a.start < rng[1] and rng[0] < a.end


def best_slots(dt: DayTimes, activity: str, now: datetime | None = None) -> list[tuple[Slot, str]]:
    """Choghadiya slots that are good for the activity, outside Rahu Kaal/Yamaganda/Gulika,
    ranked higher when the matching hora planet also overlaps."""
    good_chog, good_hora = ACTIVITIES[activity]
    out = []
    for s in dt.chog_day + dt.chog_night:
        if s.name not in good_chog:
            continue
        if now and s.end < now:
            continue
        if any(overlaps(s, r) for r in (dt.rahu, dt.yama, dt.gulika)):
            continue
        hr = next((h.name for h in dt.horas if h.start <= s.start + (s.end - s.start) / 2 < h.end), "")
        score = (2 if s.name in ("Amrit", "Shubh") else 1) + (1 if hr in good_hora else 0)
        out.append((score, s, L(f"{s.name} choghadiya, {hr} hora", f"{loc(s.name)} चौघड़िया, {loc(hr)} होरा")))
    out.sort(key=lambda x: (-x[0], x[1].start))
    return [(s, note) for _, s, note in out[:4]]
