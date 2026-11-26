from rich.panel import Panel
from rich.table import Table

from astrology import birth_chart as bc, divisional
from astrology.constants import HOUSE_NAMES, NAKSHATRAS, SIGNS
from astrology.nakshatra import nakshatra_lord
from astrology.interpret import house_report, caveat
from core.navigation import Menu, MenuItem, pause
from core.terminal_ui import console, warn, kv_table
from astrology import insights as I
from astrology.constants import PLANETS
from .common import planet_table, show_insights


def _chart_screen(app, kind: str):
    c = app.chart
    if caveat(c):
        warn(caveat(c))
    if kind == "d1":
        title = "Lagna Chart (D1 - Rashi)"
        if app.settings.chart_style == "north":
            body = bc.north_from_chart(c)
        else:
            body = bc.south_indian(c.lagna_sign, {p: x.sign for p, x in c.planets.items()}, c)
    elif kind == "d9":
        lag9, d9 = divisional.navamsa_chart(c)
        title = "Navamsa Chart (D9)"
        body = bc.north_from_signs(lag9, d9) if app.settings.chart_style == "north" else bc.south_indian(lag9, d9)
    else:
        title = "Bhava Chalit (equal-house)"
        body = bc.north_from_chart(c, divisional.bhava_chalit(c))
    console.print(Panel(body, title=title, subtitle="numbers = sign (1=Aries ... 12=Pisces); ᴿ = retrograde", border_style="cyan", expand=False))
    console.print(f"[dim]{app.settings_line()}[/]")
    ins = [I.chart_reading_insight(c, kind)]
    if kind == "d1":
        ins.append(I.sign_insight(c, c.lagna_sign, "Your Lagna (rising sign)"))
    console.print("[bold yellow]▼ How to read this chart: good points, bad points, precautions & remedies ▼[/]")
    show_insights(ins)
    pause()


def _positions(app):
    console.print(planet_table(app.chart))
    console.print("[bold yellow]▼ Planet-by-planet: good points, bad points, precautions & remedies ▼[/]")
    show_insights([I.planet_insight(app.chart, p) for p in PLANETS])
    pause()


def _houses(app):
    t = Table(title="The 12 Houses (Whole Sign)", header_style="bold yellow")
    for col in ("House", "Sign", "Lord", "Lord in", "Occupants", "Meaning"):
        t.add_column(col)
    for h in range(1, 13):
        r = house_report(app.chart, h)
        t.add_row(str(h), SIGNS[r["sign"]][0], r["lord"], f"H{app.chart.planets[r['lord']].house}",
                  ", ".join(app.chart.in_house(h)) or "-", HOUSE_NAMES[h].split(" (")[1].rstrip(")"))
    console.print(t)
    console.print("[bold yellow]▼ House-by-house: good points, bad points, precautions & remedies ▼[/]")
    show_insights([I.house_insight(app.chart, h) for h in range(1, 13)])
    pause()


def _nakshatra(app):
    c = app.chart
    t = Table(title="Nakshatra Details", header_style="bold yellow")
    for col in ("Body", "Nakshatra", "Pada", "Ruler", "Degrees in sign"):
        t.add_column(col)
    for name, lon, nak, pada, deg in [("Lagna", c.lagna_lon, int(c.lagna_lon // (360 / 27)), int((c.lagna_lon % (360 / 27)) // (360 / 108)) + 1, c.lagna_lon % 30)] + \
            [(p, x.longitude, x.nakshatra, x.pada, x.deg_in_sign) for p, x in c.planets.items()]:
        t.add_row(name, NAKSHATRAS[nak][0], str(pada), nakshatra_lord(nak), f"{deg:.2f}°")
    console.print(t)
    lag_nak = int(c.lagna_lon // (360 / 27))
    console.print("[bold yellow]▼ Your key nakshatras and signs explained ▼[/]")
    show_insights([I.nakshatra_insight(c, c.moon.nakshatra, "Your Moon nakshatra (birth star)"), I.nakshatra_insight(c, lag_nak, "Your Lagna nakshatra"),
                   I.nakshatra_insight(c, c.sun.nakshatra, "Your Sun nakshatra"), I.sign_insight(c, c.moon.sign, "Your Moon sign (mind)"),
                   I.sign_insight(c, c.sun.sign, "Your Sun sign (soul)")])
    pause()


def menu(app) -> Menu:
    return Menu("Complete Kundli", [
        MenuItem("1", "View Lagna Chart", lambda: _chart_screen(app, "d1")),
        MenuItem("2", "View Navamsa Chart", lambda: _chart_screen(app, "d9")),
        MenuItem("3", "View Bhava Chart", lambda: _chart_screen(app, "bhava")),
        MenuItem("4", "View Planetary Positions", lambda: _positions(app)),
        MenuItem("5", "View 12 Houses", lambda: _houses(app)),
        MenuItem("6", "View Nakshatra Details", lambda: _nakshatra(app)),
    ])
