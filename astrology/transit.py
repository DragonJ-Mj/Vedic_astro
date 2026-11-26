"""Gochar (transits) and rule-based predictions.

Predictions here come from classical transit rules (favourable houses counted from the natal
Moon, Tara Bala) applied to REAL current planetary positions - not from random text.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

from .constants import NAKSHATRAS, SIGNS
from core.i18n import Bi, L, T, hdate, loc
from .models import Chart, PlanetPosition


def ordinal(n: int) -> str:
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"

# Classical favourable houses from the natal Moon (Vedha/obstruction rules are not applied)
FAVOURABLE = {
    "Sun": {3, 6, 10, 11}, "Moon": {1, 3, 6, 7, 10, 11}, "Mars": {3, 6, 11},
    "Mercury": {2, 4, 6, 8, 10, 11}, "Jupiter": {2, 5, 7, 9, 11},
    "Venus": {1, 2, 3, 4, 5, 8, 9, 11, 12}, "Saturn": {3, 6, 11}, "Rahu": {3, 6, 10, 11}, "Ketu": {3, 6, 11},
}
TARA_NAMES = ["Janma", "Sampat", "Vipat", "Kshema", "Pratyak", "Sadhana", "Naidhana", "Mitra", "Parama Mitra"]
TARA_GOOD = {1, 3, 5, 7, 8, 0}   # indices into TARA_NAMES: Sampat, Kshema, Sadhana, Mitra, Parama Mitra (+Janma neutral)

AREA_NOTES = {
    "Sun": "authority, vitality, dealings with officials", "Moon": "mood, mind, daily comfort",
    "Mars": "energy, courage, conflicts", "Mercury": "communication, trade, learning",
    "Jupiter": "growth, wisdom, finances, guidance", "Venus": "relationships, comfort, creativity",
    "Saturn": "discipline, workload, delays", "Rahu": "ambition, unusual events", "Ketu": "detachment, withdrawal",
}


@dataclass
class Gochar:
    planet: str
    sign: int
    house_from_moon: int
    house_from_lagna: int
    favourable: bool
    retrograde: bool


def now_utc() -> datetime:
    return datetime.now(timezone.utc)


def gochar(chart: Chart, current: dict[str, PlanetPosition]) -> list[Gochar]:
    out = []
    for p, pos in current.items():
        from_moon = (pos.sign - chart.moon.sign) % 12 + 1
        out.append(Gochar(p, pos.sign, from_moon, chart.house_of_sign(pos.sign),
                          from_moon in FAVOURABLE[p], pos.retrograde))
    return out


def sade_sati(chart: Chart, current: dict[str, PlanetPosition]) -> dict:
    d = (current["Saturn"].sign - chart.moon.sign) % 12
    phase = {11: L("Rising phase (Saturn in 12th from Moon)", "आरोही चरण (चंद्र से 12वें में शनि)"), 0: L("Peak phase (Saturn over natal Moon sign)", "चरम चरण (जन्म चंद्र राशि पर शनि)"),
             1: L("Setting phase (Saturn in 2nd from Moon)", "अवरोही चरण (चंद्र से 2रे में शनि)")}.get(d)
    dhaiya = {3: L("Kantaka Shani / Dhaiya (Saturn in 4th from Moon)", "कंटक शनि / ढैया (चंद्र से 4थे में शनि)"),
              7: L("Ashtama Shani / Dhaiya (Saturn in 8th from Moon)", "अष्टम शनि / ढैया (चंद्र से 8वें में शनि)")}.get(d)
    return {"sade_sati": phase, "dhaiya": dhaiya, "saturn_sign": SIGNS[current["Saturn"].sign][0], "moon_sign": SIGNS[chart.moon.sign][0]}


def tara_bala(birth_nak: int, transit_nak: int) -> tuple[str, bool]:
    n = (transit_nak - birth_nak) % 27 % 9
    return TARA_NAMES[n], n in TARA_GOOD


def rate(count_good: int, total: int) -> str:
    r = count_good / total if total else 0
    return "favourable" if r >= 0.67 else "mixed" if r >= 0.34 else "challenging"


def _planet_lines(chart, current, planets):
    gs = {g.planet: g for g in gochar(chart, current)}
    lines, good = [], 0
    for p in planets:
        g = gs[p]
        good += g.favourable
        lines.append(T("{p} in {s} ({h_o} from Moon): {e} for {a}{r}.", "{p} {s} में (चंद्र से भाव {h}): {a} के लिए {e}{r}।", p=p, s=SIGNS[g.sign][0], h=g.house_from_moon,
                       e="supportive" if g.favourable else "testing", a=AREA_NOTES[p], r=L(" [retrograde]", " [वक्री]") if g.retrograde else ""))
    return lines, good


def _day(chart: Chart, provider, when: datetime):
    cur = provider.transit_positions(when, chart.birth.lat, chart.birth.lon)
    moon = cur["Moon"]
    h = (moon.sign - chart.moon.sign) % 12 + 1
    tara, tara_ok = tara_bala(chart.moon.nakshatra, moon.nakshatra)
    score = int(h in FAVOURABLE["Moon"]) + int(tara_ok)
    return moon, h, tara, tara_ok, ["challenging", "mixed", "favourable"][score]


def daily(chart: Chart, provider, when: datetime) -> list[str]:
    moon, h, tara, tara_ok, tone = _day(chart, provider, when)
    return [T("Moon transits {s} / {n} - {h_o} house from your natal Moon.", "चंद्र {s} / {n} में गोचर - आपके जन्म चंद्र से भाव {h}।", s=SIGNS[moon.sign][0], n=NAKSHATRAS[moon.nakshatra][0], h=h),
            T("Chandra Bala: {a}.  Tara Bala: {t} ({g}).", "चंद्र बल: {a}।  तारा बल: {t} ({g})।", a=L("favourable", "अनुकूल") if h in FAVOURABLE["Moon"] else L("weak", "कमज़ोर"), t=tara,
              g=L("good", "अच्छा") if tara_ok else L("avoid risks", "जोखिम से बचें")),
            T("Overall tone for the day: {t}.", "दिन का समग्र स्वर: {t}।", t=tone)]


def weekly(chart: Chart, provider, start: datetime) -> list[str]:
    out = []
    for i in range(7):
        day = start + timedelta(days=i)
        moon, h, tara, tara_ok, tone = _day(chart, provider, day)
        out.append(hdate(f"{day.astimezone(timezone.utc):%a %d %b}") + T(": {t} (Moon in {s})", ": {t} (चंद्र {s} में)", t=tone, s=SIGNS[moon.sign][0]))
    return out


def monthly(chart: Chart, provider, when: datetime) -> list[str]:
    cur = provider.transit_positions(when, chart.birth.lat, chart.birth.lon)
    lines, good = _planet_lines(chart, cur, ["Sun", "Mars", "Mercury", "Venus"])
    return lines + [T("Fast-planet overall: {r}.", "तेज़ ग्रहों का समग्र: {r}।", r=rate(good, 4))]


def yearly(chart: Chart, provider, when: datetime) -> list[str]:
    cur = provider.transit_positions(when, chart.birth.lat, chart.birth.lon)
    lines, good = _planet_lines(chart, cur, ["Jupiter", "Saturn", "Rahu", "Ketu"])
    ss = sade_sati(chart, cur)
    if ss["sade_sati"]:
        lines.append(L("Sade Sati: ", "साढ़े साती: ") + ss["sade_sati"])
    if ss["dhaiya"]:
        lines.append(L("Dhaiya: ", "ढैया: ") + ss["dhaiya"])
    return lines + [T("Slow-planet overall: {r} (combine with the running dasha).", "धीमे ग्रहों का समग्र: {r} (चल रही दशा के साथ देखें)।", r=rate(good, 4))]


def upcoming_sign_changes(provider, chart: Chart, start: datetime, planets=("Jupiter", "Saturn", "Rahu"),
                          days: int = 900, step: int = 15) -> list[str]:
    """Scan forward and report when slow planets change sign (approximate to the step size)."""
    out, prev = [], provider.transit_positions(start, chart.birth.lat, chart.birth.lon)
    for i in range(1, days // step + 1):
        t = start + timedelta(days=i * step)
        cur = provider.transit_positions(t, chart.birth.lat, chart.birth.lon)
        for p in planets:
            if cur[p].sign != prev[p].sign:
                out.append(T("{p}: {a} -> {b} around {d}", "{p}: {a} -> {b} लगभग {d}", p=p, a=SIGNS[prev[p].sign][0], b=SIGNS[cur[p].sign][0], d=hdate(f"{t:%b %Y}")))
        prev = cur
    return out


def sade_sati_timeline(chart: Chart, years_back: int = 0, years_ahead: int = 90) -> list[dict]:
    """Phases of Sade Sati / Dhaiya across life (local Swiss Ephemeris, scanned every 20 days)."""
    from . import ephem
    if not ephem.available():
        return []
    b = chart.birth.utc_dt()
    out, cur = [], None
    step = timedelta(days=20)
    t, end = b, b + timedelta(days=365.25 * years_ahead)
    names = {11: "Sade Sati - rising phase", 0: "Sade Sati - peak phase", 1: "Sade Sati - setting phase", 3: "Dhaiya - Kantaka Shani", 7: "Dhaiya - Ashtama Shani"}
    while t < end:
        sat = ephem.sidereal_positions(t, chart.ayanamsa, chart.node)["Saturn"][0]
        d = (int(sat // 30) - chart.moon.sign) % 12
        label = names.get(d)
        if label != (cur["label"] if cur else None):
            if cur:
                cur["end"] = t
                out.append(cur)
            cur = {"label": label, "start": t} if label else None
        t += step
    if cur:
        cur["end"] = end
        out.append(cur)
    return out


def merged_sade_sati(chart: Chart, **kw) -> list[dict]:
    """Merge Saturn's retrograde re-entries into one block per cycle."""
    rows = sade_sati_timeline(chart, **kw)
    def fam(r):
        return L("Sade Sati (full 7.5-year cycle)", "साढ़े साती (पूरा 7.5 वर्ष का चक्र)") if r["label"].startswith("Sade") else \
            (L("Dhaiya - Kantaka Shani", "ढैया - कंटक शनि") if "Kantaka" in r["label"] else L("Dhaiya - Ashtama Shani", "ढैया - अष्टम शनि"))
    out = []
    for r in rows:
        f = fam(r)
        if out and out[-1]["label"] == f and (r["start"] - out[-1]["end"]).days < 400:
            out[-1]["end"] = r["end"]
        else:
            out.append({"label": f, "start": r["start"], "end": r["end"]})
    return out

AREA_NOTES = Bi(AREA_NOTES, "AREA_NOTES")
