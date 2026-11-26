"""Vimshottari dasha: Mahadasha > Antardasha > Pratyantardasha, from the Moon's nakshatra."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


def utcnow() -> datetime:
    """Naive UTC 'now' (all dasha dates are naive UTC)."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


from .constants import DASHA_ORDER, DASHA_YEARS, NAK_SPAN, YEAR_DAYS
from .models import Chart

LEVELS = ["Mahadasha", "Antardasha", "Pratyantardasha"]


@dataclass
class Period:
    lord: str
    start: datetime
    end: datetime
    level: int = 0           # 0 maha, 1 antar, 2 pratyantar
    parent: str = ""         # e.g. "Venus-Sun"

    @property
    def label(self) -> str:
        from core.i18n import loc
        raw = f"{self.parent}-{self.lord}" if self.parent else self.lord
        return "-".join(loc(x) for x in raw.split("-"))

    @property
    def days(self) -> float:
        return (self.end - self.start).total_seconds() / 86400

    def contains(self, when: datetime) -> bool:
        return self.start <= when < self.end


def mahadashas(moon_lon: float, birth_utc: datetime) -> list[Period]:
    """Nine mahadashas starting with the (partly elapsed) dasha of the Moon-nakshatra lord.
    The first period's `start` lies BEFORE birth by the already-elapsed fraction."""
    birth = birth_utc.replace(tzinfo=None)
    idx = int((moon_lon % 360) // NAK_SPAN)
    elapsed_frac = ((moon_lon % 360) % NAK_SPAN) / NAK_SPAN
    first = DASHA_ORDER[idx % 9]
    start = birth - timedelta(days=elapsed_frac * DASHA_YEARS[first] * YEAR_DAYS)
    out, cursor = [], start
    for i in range(9):
        lord = DASHA_ORDER[(DASHA_ORDER.index(first) + i) % 9]
        end = cursor + timedelta(days=DASHA_YEARS[lord] * YEAR_DAYS)
        out.append(Period(lord, cursor, end, 0))
        cursor = end
    return out


def sub_periods(period: Period) -> list[Period]:
    """Antardashas of a mahadasha, or pratyantardashas of an antardasha (same proportional rule)."""
    if period.level >= 2:
        return []
    out, cursor = [], period.start
    first = DASHA_ORDER.index(period.lord)
    for i in range(9):
        lord = DASHA_ORDER[(first + i) % 9]
        end = cursor + timedelta(days=period.days * DASHA_YEARS[lord] / 120)
        out.append(Period(lord, cursor, end, period.level + 1, period.label))
        cursor = end
    return out


def timeline(chart: Chart) -> list[Period]:
    return mahadashas(chart.moon.longitude, chart.birth.utc_dt())


def balance_at_birth(chart: Chart) -> tuple[str, float]:
    first = timeline(chart)[0]
    birth = chart.birth.utc_dt().replace(tzinfo=None)
    return first.lord, (first.end - birth).days / YEAR_DAYS


def current_periods(chart: Chart, now: datetime | None = None) -> list[Period]:
    """[mahadasha, antardasha, pratyantardasha] running at `now` (UTC-naive)."""
    now = now or utcnow()
    chain: list[Period] = []
    level_periods = timeline(chart)
    while level_periods:
        hit = next((p for p in level_periods if p.contains(now)), None)
        if hit is None:
            break
        chain.append(hit)
        level_periods = sub_periods(hit)
    return chain


def previous_next_mahadasha(chart: Chart, now: datetime | None = None):
    now = now or utcnow()
    tl = timeline(chart)
    cur = next((i for i, p in enumerate(tl) if p.contains(now)), None)
    if cur is None:
        return None, None, None
    return (tl[cur - 1] if cur > 0 else None), tl[cur], (tl[cur + 1] if cur < len(tl) - 1 else None)
