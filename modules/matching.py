from rich.table import Table

from astrology import compatibility as C, dosha
from astrology.constants import NAKSHATRAS, SIGNS
from astrology.models import Section
from core.navigation import Menu, MenuItem, ask, pause, GoBack
from core.terminal_ui import console, error, warn
from astrology import insights as I
from . import birth_input, profiles
from .common import view, show_insights


def _second(app, state):
    if state.get("chart"):
        return state["chart"]
    console.print("[bold]Second person[/]  [1] saved profile  [2] enter new details")
    ch = ask("Choose")
    b = profiles.pick_profile(app) if ch == "1" else birth_input.collect_full()
    if not b:
        raise GoBack()
    state["chart"] = app.chart_for(b)
    return state["chart"]


def _roles(app, state):
    if "role" not in state:
        r = ask(f"Is {app.birth.name} the [g]room or the [b]ride? (g/b)", nav=False).lower()
        state["role"] = "bride" if r.startswith("b") else "groom"
    return state["role"]


def _guna(app, state):
    other = _second(app, state)
    role = _roles(app, state)
    groom, bride = (app.chart, other) if role == "groom" else (other, app.chart)
    koots = C.ashtakoota(groom, bride)
    t = Table(title=f"Ashtakoota - Groom: {groom.birth.name} / Bride: {bride.birth.name}", header_style="bold yellow")
    for col in ("Koot", "Score", "Max", "Detail"):
        t.add_column(col)
    for k in koots:
        t.add_row(k.name, f"{k.score:g}", f"{k.maximum:g}", k.note)
    total = sum(k.score for k in koots)
    t.add_section(); t.add_row("[bold]TOTAL", f"[bold]{total:g}", "[bold]36", C.verdict(total))
    console.print(t)
    warn("Yoni and Vashya use simplified scoring (see README). Verify with a full table before any real decision. "
         "Compatibility scores are tradition, not a verdict on a relationship.")
    console.print("[bold yellow]▼ Each koot explained: good, bad, precautions & how to improve ▼[/]")
    show_insights([I.overall_match_insight(total)] + [I.koot_insight(k) for k in koots])
    pause()


def _manglik(app, state):
    other = _second(app, state)
    a, b = dosha.mangal_dosha(app.chart), dosha.mangal_dosha(other)
    def st(f): return f"{'Manglik' if f.present else 'Not Manglik'}" + (f" ({f.strength})" if f.strength else "")
    text = f"{app.chart.birth.name}: {st(a)}\n{other.birth.name}: {st(b)}\n"
    if a.present and b.present:
        text += "Both are Manglik - traditionally this is considered to balance the dosha."
    elif a.present or b.present:
        text += "Only one is Manglik - traditionally flagged for closer examination (cancellations listed in the Yogas & Doshas menu)."
    else:
        text += "Neither is Manglik - no Manglik concern in matching."
    view(app, [Section("Manglik compatibility", text, f"{a.rule}\n{b.rule}", "calculation")], False,
         insights=[I.finding_insight(app.chart, a), I.finding_insight(other, b)])


def _compare(app, state):
    other = _second(app, state)
    t = Table(title="Chart comparison", header_style="bold yellow")
    for col in ("", app.chart.birth.name, other.birth.name):
        t.add_column(col)
    for label, fn in (("Lagna", lambda c: SIGNS[c.lagna_sign][0]), ("Moon sign", lambda c: SIGNS[c.moon.sign][0]),
                      ("Sun sign", lambda c: SIGNS[c.sun.sign][0]), ("Nakshatra", lambda c: NAKSHATRAS[c.moon.nakshatra][0]),
                      ("Venus sign", lambda c: SIGNS[c.planets['Venus'].sign][0]), ("Mars sign", lambda c: SIGNS[c.planets['Mars'].sign][0])):
        t.add_row(label, fn(app.chart), fn(other))
    dist = (other.moon.sign - app.chart.moon.sign) % 12 + 1
    console.print(t)
    console.print(f"Moon signs are {dist} apart (counted from {app.chart.birth.name}'s Moon).")
    pause()


def run_match(app):
    menu(app).run()


def menu(app) -> Menu:
    state: dict = {}
    def change():
        state.pop("chart", None); _second(app, state)
    return Menu("Compatibility Analysis", [
        MenuItem("1", "Guna Milan (Ashtakoota, 36 points)", lambda: _guna(app, state)),
        MenuItem("2", "Manglik compatibility", lambda: _manglik(app, state)),
        MenuItem("3", "Compare two charts", lambda: _compare(app, state)),
        MenuItem("4", "Change second person", change),
    ])
