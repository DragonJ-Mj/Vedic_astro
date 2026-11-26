from core import i18n
from astrology import insights as I, transit as T
from astrology.constants import SIGNS
from astrology.models import Section
from core.navigation import Menu, MenuItem, pause
from core.terminal_ui import console, kv_table, disclaimer
from rich.table import Table
from .common import view, show_insights

NOTE = "Predictions are rule-based readings of real transit positions against your natal Moon - tendencies, not certainties."


def _wrap(app, title, lines, planets=()):
    cur = _positions(app) if planets else None
    ins = []
    if planets:
        gs = {g.planet: g for g in T.gochar(app.chart, cur)}
        ins = [I.transit_insight(app.chart, p, gs[p]) for p in planets]
    view(app, [Section(title, "\n".join(lines), "Method: classical gochar (favourable houses from natal Moon) and Tara Bala. Vedha not applied.")], False, insights=ins)


def _positions(app):
    return app.provider().transit_positions(app.now(), app.chart.birth.lat, app.chart.birth.lon)


def _current(app):
    cur = _positions(app)
    t = Table(title=f"Current transits (Gochar) - {app.now():%d %b %Y}", header_style="bold yellow")
    for col in ("Planet", "Sign", "From Moon", "From Lagna", "Effect", "Retro"):
        t.add_column(col)
    for g in T.gochar(app.chart, cur):
        t.add_row(g.planet, SIGNS[g.sign][0], T.ordinal(g.house_from_moon), T.ordinal(g.house_from_lagna),
                  "[green]supportive[/]" if g.favourable else "[yellow]testing[/]", "R" if g.retrograde else "")
    console.print(t)
    console.print("[bold yellow]▼ Each transit explained: good, bad, precautions & remedies ▼[/]")
    gs = {g.planet: g for g in T.gochar(app.chart, cur)}
    show_insights([I.transit_insight(app.chart, p, gs[p]) for p in T.FAVOURABLE])
    pause()


def _planet_transit(app, planet):
    cur = _positions(app)
    g = next(x for x in T.gochar(app.chart, cur) if x.planet == planet)
    extra = ""
    if planet == "Saturn":
        ss = T.sade_sati(app.chart, cur)
        extra = "\n" + (f"Sade Sati: {ss['sade_sati']}" if ss["sade_sati"] else "Sade Sati: not running.") + "\n" + \
                (f"Dhaiya: {ss['dhaiya']}" if ss["dhaiya"] else "Dhaiya: not running.")
    _wrap(app, i18n.T("{p} transit", "{p} गोचर", p=planet), [i18n.T("{p} is in {s}: {a_o} from natal Moon, {b_o} from Lagna - {st} for {n}.", "{p} {s} में है: जन्म चंद्र से भाव {a}, लग्न से भाव {b} - {n} के लिए {st}।", p=planet, s=SIGNS[g.sign][0], a=g.house_from_moon, b=g.house_from_lagna, st="supportive" if g.favourable else "testing", n=T.AREA_NOTES[planet]) + (i18n.L(" (retrograde)", " (वक्री)") if g.retrograde else "") + extra], (planet,))


def _sade(app):
    ss = T.sade_sati(app.chart, _positions(app))
    _wrap(app, "Sade Sati & Dhaiya", [f"Saturn in {ss['saturn_sign']}; natal Moon in {ss['moon_sign']}.",
                                      "Sade Sati: " + (ss["sade_sati"] or "not running now."),
                                      "Dhaiya: " + (ss["dhaiya"] or "not running now.")], ("Saturn",))
    show_insights([I.sade_sati_insight()])


def _upcoming(app):
    with console.status("[cyan]Scanning upcoming movements...[/]"):
        ch = T.upcoming_sign_changes(app.provider(), app.chart, app.now())
    _wrap(app, "Upcoming planetary movements (next ~30 months, +/- 15 days)", ch or ["No sign changes of Jupiter/Saturn/Rahu found."], ("Jupiter", "Saturn", "Rahu"))


def _timeline(app):
    with console.status("[cyan]Scanning Saturn across your whole life...[/]"):
        rows = T.merged_sade_sati(app.chart)
    if not rows:
        console.print("[yellow]Needs the local Swiss Ephemeris engine.[/]"); return
    t = Table(title="Sade Sati & Dhaiya through life", header_style="bold yellow")
    for c in ("Phase", "From", "To", "Your age"):
        t.add_column(c)
    by = int(app.chart.birth.date[:4])
    now = app.now()
    for r in rows:
        run = r["start"] <= now <= r["end"]
        t.add_row(r["label"] + ("  ◄ NOW" if run else ""), f"{r['start']:%b %Y}", f"{r['end']:%b %Y}", f"{r['start'].year - by} - {r['end'].year - by}", style="bold yellow" if run else "")
    console.print(t)
    show_insights([I.sade_sati_insight()]); pause()


def menu(app) -> Menu:
    c, n = app.chart, app.now
    p = app.provider
    return Menu("Predictions & Transits", [
        MenuItem("1", "Daily prediction", lambda: _wrap(app, "Today", T.daily(c, p(), n()), ("Moon",))),
        MenuItem("2", "Weekly prediction", lambda: _wrap(app, "Next 7 days", T.weekly(c, p(), n()), ("Moon", "Mars"))),
        MenuItem("3", "Monthly prediction", lambda: _wrap(app, "This month (Sun/Mars/Mercury/Venus)", T.monthly(c, p(), n()), ("Sun", "Mars", "Mercury", "Venus"))),
        MenuItem("4", "Yearly prediction", lambda: _wrap(app, "This year (Jupiter/Saturn/Nodes)", T.yearly(c, p(), n()), ("Jupiter", "Saturn", "Rahu", "Ketu"))),
        MenuItem("5", "Current planetary transits (Gochar)", lambda: _current(app)),
        MenuItem("6", "Saturn transit", lambda: _planet_transit(app, "Saturn")),
        MenuItem("7", "Jupiter transit", lambda: _planet_transit(app, "Jupiter")),
        MenuItem("8", "Rahu-Ketu transit", lambda: (_planet_transit(app, "Rahu"), _planet_transit(app, "Ketu"))),
        MenuItem("9", "Sade Sati & Dhaiya", lambda: _sade(app)),
        MenuItem("10", "Upcoming planetary movements", lambda: _upcoming(app)),
        MenuItem("11", "Sade Sati / Dhaiya life timeline", lambda: _timeline(app)),
    ], header=lambda: disclaimer(NOTE) or "")
