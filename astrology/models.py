"""Data models. Everything the UI shows is derived from these plain dataclasses."""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from .constants import SIGN_LORDS


@dataclass
class BirthDetails:
    name: str
    date: str                 # YYYY-MM-DD
    time: str                 # HH:MM (24h)
    place: str
    lat: float
    lon: float
    tz: str                   # IANA timezone, e.g. Asia/Kolkata
    time_accuracy: str = "exact"   # exact | approximate | unknown
    gender: str = ""          # optional: male | female | other (used for compatibility roles)

    def local_dt(self) -> datetime:
        y, m, d = map(int, self.date.split("-"))
        hh, mm = map(int, self.time.split(":"))
        # zoneinfo applies the UTC offset that was valid on that historical date
        return datetime(y, m, d, hh, mm, tzinfo=ZoneInfo(self.tz))

    def utc_dt(self) -> datetime:
        return self.local_dt().astimezone(timezone.utc)

    def pretty_date(self) -> str:
        return self.local_dt().strftime("%d %B %Y")

    def pretty_time(self) -> str:
        t = self.local_dt().strftime("%I:%M %p")
        return t + (" (unknown - noon assumed)" if self.time_accuracy == "unknown"
                    else " (approx.)" if self.time_accuracy == "approximate" else "")


@dataclass
class PlanetPosition:
    name: str
    longitude: float          # sidereal, 0-360
    speed: float = 0.0        # deg/day, negative = retrograde
    sign: int = 0             # 0..11
    deg_in_sign: float = 0.0
    nakshatra: int = 0        # 0..26
    pada: int = 1
    house: int = 1            # whole-sign house from lagna
    retrograde: bool = False
    combust: bool = False
    dignity: str = "-"        # exalted | debilitated | own | friend | neutral | enemy | -


@dataclass
class Chart:
    birth: BirthDetails
    lagna_lon: float
    planets: dict[str, PlanetPosition]
    provider: str = "local"
    ayanamsa: str = "lahiri"
    house_system: str = "whole_sign"
    node: str = "mean"

    # ---- helpers -------------------------------------------------------
    @property
    def lagna_sign(self) -> int:
        return int(self.lagna_lon // 30) % 12

    @property
    def moon(self) -> PlanetPosition:
        return self.planets["Moon"]

    @property
    def sun(self) -> PlanetPosition:
        return self.planets["Sun"]

    def house_sign(self, house: int) -> int:
        return (self.lagna_sign + house - 1) % 12

    def house_lord(self, house: int) -> str:
        return SIGN_LORDS[self.house_sign(house)]

    def house_of_sign(self, sign: int) -> int:
        return (sign - self.lagna_sign) % 12 + 1

    def in_house(self, house: int) -> list[str]:
        return [p for p, pos in self.planets.items() if pos.house == house]

    def in_sign(self, sign: int) -> list[str]:
        return [p for p, pos in self.planets.items() if pos.sign == sign]

    def houses_owned(self, planet: str) -> list[int]:
        return [h for h in range(1, 13) if self.house_lord(h) == planet]

    @property
    def time_reliable(self) -> bool:
        return self.birth.time_accuracy == "exact"

    # ---- (de)serialisation for the SQLite cache ---------------------------
    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict) -> "Chart":
        return cls(
            birth=BirthDetails(**d["birth"]), lagna_lon=d["lagna_lon"],
            planets={k: PlanetPosition(**v) for k, v in d["planets"].items()},
            provider=d.get("provider", "local"), ayanamsa=d.get("ayanamsa", "lahiri"),
            house_system=d.get("house_system", "whole_sign"), node=d.get("node", "mean"),
        )


@dataclass
class Section:
    """One block of interpretive text: a short summary plus optional detail (calculation trail)."""
    title: str
    quick: str
    detail: str = ""
    kind: str = "interpretation"   # 'calculation' or 'interpretation' - kept visibly separate
    rebuild: object = field(default=None, repr=False, compare=False)   # zero-arg callable that regenerates this block in the current language


@dataclass
class Settings:
    provider: str = "local"
    ayanamsa: str = "lahiri"
    house_system: str = "whole_sign"
    dasha_system: str = "vimshottari"
    node: str = "mean"
    chart_style: str = "north"
    language: str = "en"
    view_mode: str = "detailed"

    def cache_key(self) -> str:
        return f"{self.provider}|{self.ayanamsa}|{self.house_system}|{self.node}"
