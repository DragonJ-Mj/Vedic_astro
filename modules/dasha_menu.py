from rich.table import Table

from astrology import dasha as D, insights as I
from astrology.constants import DASHA_YEARS
from astrology.interpret import planet_score, strength_label, KARAKA
from astrology.models import Section
from core.navigation import Menu, MenuItem, pause, ask
from core.terminal_ui import console, kv_table, warn
from astrology.interpret import caveat
from .common import view, show_insights


def _fmt(p): return f"{p.start:%d %b %Y} - {p.end:%d %b %Y}"


def _current(app):
    c = app.chart
    if caveat(c): warn(caveat(c))
    cur = D.current_periods(c)
    lord, bal = D.balance_at_birth(c)
    rows = [("Balance at birth", f"{lord} dasha, {bal:.2f} years remaining")]
    for p in cur:
        rows.append((D.LEVELS[p.level], f"{p.label}   {_fmt(p)}"))
    console.print(kv_table(rows, "CURRENT DASHA INFORMATION"))
    console.print("[bold yellow]▼ What your running periods mean: good, bad, precautions & remedies ▼[/]")
    show_insights([I.period_insight(c, p.lord, D.LEVELS[p.level]) for p in cur])
    pause()


def _timeline(app):
    t = Table(title="Vimshottari Mahadasha timeline", header_style="bold yellow")
    for col in ("Mahadasha", "Start", "End", "Years", "Lord strength"):
        t.add_column(col)
    now = D.utcnow()
    for p in D.timeline(app.chart):
        mark = " ◄ running" if p.contains(now) else ""
        t.add_row(p.lord + mark, f"{p.start:%d %b %Y}", f"{p.end:%d %b %Y}", f"{DASHA_YEARS[p.lord]}", strength_label(planet_score(app.chart, p.lord)) if p.lord not in ("Rahu", "Ketu") else "-")
    console.print(t)
    ans = ask("Enter a mahadasha lord (e.g. Venus) to see its antardashas, or Enter to go back", nav=True)
    md = next((p for p in D.timeline(app.chart) if p.lord.lower() == ans.lower()), None)
    if md:
        _sub_table(md)
        show_insights([I.period_insight(app.chart, md.lord, "Mahadasha")]); pause()


def _sub_table(md, level_title="Antardasha"):
    t = Table(title=f"{md.label} - {level_title}s", header_style="bold yellow")
    for col in (level_title, "Start", "End"):
        t.add_column(col)
    now = D.utcnow()
    for a in D.sub_periods(md):
        t.add_row(a.label + (" ◄ running" if a.contains(now) else ""), f"{a.start:%d %b %Y}", f"{a.end:%d %b %Y}")
    console.print(t); pause()


def _pratyantar(app):
    cur = D.current_periods(app.chart)
    if len(cur) >= 2:
        _sub_table(cur[1], "Pratyantardasha")


def _prev(app):
    prev, cur, nxt = D.previous_next_mahadasha(app.chart)
    console.print(kv_table([("Previous", f"{prev.lord}  {_fmt(prev)}" if prev else "none (born during the first dasha shown)"),
                            ("Current", f"{cur.lord}  {_fmt(cur)}")], "PREVIOUS DASHA"))
    if prev:
        show_insights([I.period_insight(app.chart, prev.lord, "Previous Mahadasha (lessons you carry)")])
    pause()


def _next(app):
    prev, cur, nxt = D.previous_next_mahadasha(app.chart)
    rows = [("Current", f"{cur.lord}  {_fmt(cur)}"), ("Next", f"{nxt.lord}  {_fmt(nxt)}" if nxt else "beyond the 120-year cycle")]
    ads = [a for a in D.sub_periods(cur) if a.end > D.utcnow()][:3]
    rows += [(f"Upcoming antardasha", f"{a.label}  {_fmt(a)}") for a in ads]
    console.print(kv_table(rows, "NEXT DASHA"))
    if nxt:
        show_insights([I.period_insight(app.chart, nxt.lord, "Next Mahadasha (prepare now)")])
    pause()


def _interp(app):
    cur = D.current_periods(app.chart)
    secs = []
    for p in cur[:2]:
        from astrology.interpret import planet_line
        secs.append(Section(f"{D.LEVELS[p.level]}: {p.lord}", f"Themes of {p.lord}: {KARAKA[p.lord]}. {_fmt(p)}.", planet_line(app.chart, p.lord)))
    view(app, secs, insights=[I.period_insight(app.chart, p.lord, D.LEVELS[p.level]) for p in cur[:2]])


def menu(app) -> Menu:
    return Menu("Dasha & Antardasha", [
        MenuItem("1", "Current Dasha", lambda: _current(app)),
        MenuItem("2", "View Complete Dasha Timeline", lambda: _timeline(app)),
        MenuItem("3", "Previous Dasha", lambda: _prev(app)),
        MenuItem("4", "Next Dasha", lambda: _next(app)),
        MenuItem("5", "Pratyantardasha (running antardasha)", lambda: _pratyantar(app)),
        MenuItem("6", "Dasha Interpretation", lambda: _interp(app)),
    ])
