from datetime import datetime
from zoneinfo import ZoneInfo

from core.i18n import loc
from astrology import insights as I, muhurta, panchang as P
from core import validators as V
from core.location import LocationError, resolve
from core.navigation import Menu, MenuItem, ask, pause
from core.terminal_ui import console, error, kv_table
from rich.table import Table
from .common import show_insights


def _t(dt): return dt.strftime("%I:%M %p") if dt else "n/a"


def _show(app, when_local, lat, lon, place):
    pg = P.compute(app.provider(), when_local, lat, lon)
    rows = [("Place", place), ("Date", pg.date), ("Vara (weekday)", f"{pg.weekday} (ruled by {pg.weekday_lord})"),
            ("Tithi", f"{pg.tithi} - {pg.paksha}"), ("Nakshatra", pg.nakshatra), ("Yoga", pg.yoga), ("Karana", pg.karana),
            ("Sunrise", _t(pg.sunrise)), ("Sunset", _t(pg.sunset)),
            ("Rahu Kaal", f"{_t(pg.rahu_kaal[0])} - {_t(pg.rahu_kaal[1])}" if pg.rahu_kaal else "n/a"),
            ("Abhijit Muhurat", f"{_t(pg.abhijit[0])} - {_t(pg.abhijit[1])}" if pg.abhijit else "n/a")]
    console.print(kv_table(rows, "PANCHANG"))
    console.print("[dim]Times are local to the place shown. Tithi/yoga/karana are for the instant shown.[/]")
    console.print("[bold yellow]▼ How to use this Panchang: good points, bad points, precautions ▼[/]")
    show_insights([I.panchang_insight(pg)])
    pause()


def _today(app):
    b = app.birth
    _show(app, datetime.now(ZoneInfo(b.tz)), b.lat, b.lon, f"{b.place} (birth place)")


def _date(app):
    b = app.birth
    try:
        d = V.parse_date(ask("Date DD/MM/YYYY", nav=False))
    except V.ValidationError as exc:
        error(str(exc)); return
    when = datetime(d.year, d.month, d.day, 12, 0, tzinfo=ZoneInfo(b.tz))
    _show(app, when, b.lat, b.lon, f"{b.place} (birth place), noon")


def _city(app):
    try:
        p = resolve(ask("City", nav=False))
    except LocationError as exc:
        error(str(exc)); return
    _show(app, datetime.now(ZoneInfo(p.tz)), p.lat, p.lon, p.label)


def day_times_for(app):
    b = app.birth
    dt = muhurta.day_times(datetime.now(ZoneInfo(b.tz)), b.lat, b.lon)
    if dt is None:
        error("Sunrise/sunset unavailable (polar day/night or missing local engine)."); return None
    return dt


def _chog(app):
    dt = day_times_for(app)
    if not dt: return
    now = datetime.now(ZoneInfo(app.birth.tz))
    for title, slots in (("Day choghadiya", dt.chog_day), ("Night choghadiya", dt.chog_night)):
        t = Table(title=title, header_style="bold yellow")
        for c in ("Time", "Choghadiya", "Quality"):
            t.add_column(c)
        for s in slots:
            good = s.name in muhurta.CHOG_GOOD
            now_mark = " ◄ now" if s.start <= now < s.end else ""
            t.add_row(s.fmt(), s.name + now_mark, f"[{'green' if good else 'red'}]{s.nature}[/]")
        console.print(t)
    console.print("[dim]Choghadiya divides day and night into 8 slots each. Amrit/Shubh/Labh are favourable; Kaal/Rog/Udveg are avoided for new starts. "
                  "Precaution: it is a guide for timing, not a rule - urgent or ethical needs matter more. Improve: do routine tasks in neutral slots; "
                  "reserve good slots for important starts.[/]")
    pause()


def _hora(app):
    dt = day_times_for(app)
    if not dt: return
    now = datetime.now(ZoneInfo(app.birth.tz))
    t = Table(title="Planetary hours (Hora)", header_style="bold yellow")
    for c in ("Time", "Hora lord", "Good for"):
        t.add_column(c)
    use = {"Sun": "authority, government, health", "Moon": "family, travel, emotional matters", "Mars": "action, sport, property", "Mercury": "study, trade, communication",
           "Jupiter": "learning, finance, advice", "Venus": "relationships, art, comfort", "Saturn": "hard/disciplined work, long-term tasks"}
    for h in dt.horas:
        t.add_row(h.fmt() + (" ◄ now" if h.start <= now < h.end else ""), h.name, use[h.name])
    console.print(t)
    console.print("[dim]Each hora is ruled by one planet; use it to match the task to the planet's nature. Precaution: avoid starting important contracts in Mars/Saturn hora unless the task suits them.[/]")
    pause()


def _avoid(app):
    dt = day_times_for(app)
    if not dt: return
    rows = [("Rahu Kaal", f"{_t(dt.rahu[0])} - {_t(dt.rahu[1])}  (avoid starting new ventures/signing)"),
            ("Yamaganda", f"{_t(dt.yama[0])} - {_t(dt.yama[1])}  (avoid important beginnings)"),
            ("Gulika Kaal", f"{_t(dt.gulika[0])} - {_t(dt.gulika[1])}  (events repeat; avoid for new starts, fine for finishing/repeating work)")]
    console.print(kv_table(rows, "Inauspicious windows today"))
    pause()


def _muhurat(app):
    dt = day_times_for(app)
    if not dt: return
    acts = list(muhurta.ACTIVITIES)
    for i, a in enumerate(acts, 1):
        console.print(f"  [bold yellow][{i}][/] {loc(a)}")
    raw = ask("Choose an activity", nav=True)
    if not (raw.isdigit() and 1 <= int(raw) <= len(acts)):
        return
    act = acts[int(raw) - 1]
    now = datetime.now(ZoneInfo(app.birth.tz))
    slots = muhurta.best_slots(dt, act, now)
    t = Table(title=f"Best remaining slots today for: {loc(act)}", header_style="bold yellow")
    for c in ("Time", "Why"):
        t.add_column(c)
    for s, note in slots:
        t.add_row(s.fmt(), note)
    console.print(t if slots else "[yellow]No clean slot is left today - try tomorrow's early morning.[/]")
    console.print("[dim]Slots avoid Rahu Kaal, Yamaganda and Gulika, and prefer a matching planetary hora. Treat it as a gentle guide, not a guarantee.[/]")
    pause()


def menu(app) -> Menu:
    return Menu("Panchang", [
        MenuItem("1", "Today's Panchang (birth place)", lambda: _today(app)),
        MenuItem("2", "Panchang for another date (noon, birth place)", lambda: _date(app)),
        MenuItem("3", "Today's Panchang for another city", lambda: _city(app)),
        MenuItem("4", "Choghadiya (day & night)", lambda: _chog(app)),
        MenuItem("5", "Planetary hours (Hora)", lambda: _hora(app)),
        MenuItem("6", "Rahu Kaal / Yamaganda / Gulika", lambda: _avoid(app)),
        MenuItem("7", "Muhurat helper: best time for an activity", lambda: _muhurat(app)),
    ])
