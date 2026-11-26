"""Learn: every concept explained with meaning, benefits, drawbacks, an example - and how it shows up in YOUR chart."""
from __future__ import annotations

from rich.panel import Panel
from rich.text import Text

from astrology.constants import HOUSE_NAMES, NAKSHATRAS, PLANETS, PLANET_INFO, SIGNS
from astrology.interpret import ordinal, planet_line
from astrology.knowledge import (DASHA_KB, HOUSE_KB, NAK_KB, PLANET_KB, SIGN_KB, YOGA_KB)
from core import i18n
from astrology import insights as I
from astrology.knowledge2 import REMEDY_GUIDE
from astrology.numerology_kb import NUM_KB
from core.navigation import Menu, MenuItem, ask, pause
from .common import show_insights
from core.terminal_ui import console


def _card(title, rows, border="yellow", personal=""):
    t = Text()
    for label, body, style in rows:
        t.append(f"{label}: ", style=f"bold {style}"); t.append(body + "\n\n")
    if personal:
        t.append("In YOUR chart: ", style="bold white on blue"); t.append(" " + personal)
    console.print(Panel(t, title=f"[bold]{title}[/]", border_style=border, padding=(1, 2)))


def planet_card(app, p, personal=True):
    kb = PLANET_KB[p]
    sk = PLANET_INFO[p][0]
    pers = ""
    if personal:
        pos = app.chart.planets[p]
        pers = (planet_line(app.chart, p) + f"\n   In {SIGNS[pos.sign][0]}: {SIGN_KB[pos.sign][1]} (watch: {SIGN_KB[pos.sign][2].lower()})"
                f"\n   In the {ordinal(pos.house)} house: {HOUSE_KB[pos.house]['meaning']}")
    _card(f"{p} ({sk})", [("Meaning", kb["meaning"], "cyan"), ("Benefits when strong", kb["benefit"], "green"),
                          ("Drawbacks when weak", kb["drawback"], "red"), ("Example", kb["example"], "magenta"),
                          ("How to improve", kb["improve"], "yellow")], personal=pers)


def house_card(app, h):
    kb = HOUSE_KB[h]
    from astrology.interpret import house_report
    r = house_report(app.chart, h)
    _card(f"House {h}: {HOUSE_NAMES[h]}", [("Meaning", kb["meaning"], "cyan"), ("Benefit when supported", kb["benefit"], "green"),
                                          ("Drawback when afflicted", kb["drawback"], "red"), ("Example", kb["example"], "magenta")],
          personal=r["text"])


def _pick(title, names, fn):
    for i, n in enumerate(names, 1):
        console.print(f"  [bold yellow][{i}][/] {i18n.loc(n)}")
    raw = ask(f"{title} - number (or A for all)", nav=True)
    if raw.lower() == "a":
        for i in range(len(names)):
            fn(i)
        pause()
    elif raw.isdigit() and 1 <= int(raw) <= len(names):
        fn(int(raw) - 1)
        pause()


def _planets(app): _pick("Planet", PLANETS, lambda i: planet_card(app, PLANETS[i]))
def _houses(app): _pick("House", [f"House {h}: {HOUSE_NAMES[h]}" for h in range(1, 13)], lambda i: house_card(app, i + 1))


def _signs(app):
    def f(i):
        k = SIGN_KB[i]
        mine = [p for p, x in app.chart.planets.items() if x.sign == i]
        _card(f"{SIGNS[i][0]} ({SIGNS[i][1]})", [("Nature", k[0], "cyan"), ("Strengths", k[1], "green"), ("Weaknesses", k[2], "red"), ("Example", k[3], "magenta")],
              personal=("Your planets here: " + ", ".join(mine)) if mine else ("Your Lagna is here." if app.chart.lagna_sign == i else "No planets here."))
    _pick("Sign", [s[0] for s in SIGNS], f)


def _naks(app):
    c = app.chart
    mine = {c.moon.nakshatra: "Moon (your birth star)"}
    def f(i):
        _card(f"{NAKSHATRAS[i][0]} nakshatra", [("Nature", NAK_KB[i], "cyan")],
              personal=("Your " + mine[i]) if i in mine else ("Held by: " + ", ".join(p for p, x in c.planets.items() if x.nakshatra == i) if any(x.nakshatra == i for x in c.planets.values()) else ""))
    _pick("Nakshatra", [n[0] for n in NAKSHATRAS], f)


def _yogas(app):
    from astrology import dosha, yoga
    present = {f.name for f in yoga.all_yogas(app.chart) + dosha.all_doshas(app.chart) if f.present}
    names = list(YOGA_KB)
    def f(i):
        k = YOGA_KB[names[i]]
        have = any(n.startswith(names[i]) or names[i] in n for n in present)
        _card(names[i], [("What it is", k["what"], "cyan"), ("Benefit", k["benefit"], "green"), ("Drawback", k["drawback"], "red"),
                         ("Example", k["example"], "magenta"), ("Tip", k["tip"], "yellow")],
              personal="PRESENT in your chart." if have else "Not present in your chart.")
    _pick("Yoga/Dosha", names, f)


def _dashas(app):
    def f(i):
        p = list(DASHA_KB)[i]
        k = DASHA_KB[p]
        _card(f"{p} Mahadasha", [("Theme", k["theme"], "cyan"), ("Benefits", k["benefit"], "green"), ("Drawbacks", k["drawback"], "red"),
                                 ("Example", k["example"], "magenta"), ("Advice", k["advice"], "yellow")], personal=planet_line(app.chart, p))
    _pick("Dasha", [f"{p}" for p in DASHA_KB], f)


def _my_planets(app):
    for p in PLANETS:
        planet_card(app, p)
        ask(f"[dim]{p} done - Enter for next[/]", nav=True)


def _my_houses(app):
    for h in range(1, 13):
        house_card(app, h)
        ask(f"[dim]House {h} done - Enter for next[/]", nav=True)


def _numbers(app):
    show_insights([I.number_insight(n, "Number") for n in NUM_KB], 1); pause()


def _remedies(app):
    show_insights([I.remedy_type_insight(k) for k in REMEDY_GUIDE], 2); pause()


def _quiz(app):
    import random
    from astrology.knowledge import PLANET_KB, HOUSE_KB
    qs = [(f"Which planet is described as: '{PLANET_KB[p]['meaning'].split('.')[0]}'?", p) for p in PLANETS]
    random.shuffle(qs)
    score = 0
    for q, a in qs[:5]:
        ans = ask(q + " (type the planet; 0 to quit)", nav=False)
        if ans.lower() == a.lower():
            score += 1; console.print("[green]Correct![/]")
        else:
            console.print(f"[red]Not quite - it's {a}.[/]")
    console.print(f"[bold yellow]Score: {score}/5[/]"); pause()


def menu(app) -> Menu:
    return Menu("Learn: Explain Everything", [
        MenuItem("1", "🪐 My planets, one by one (full explanation)", lambda: _my_planets(app)),
        MenuItem("2", "🏠 My 12 houses, one by one", lambda: _my_houses(app)),
        MenuItem("3", "Planets - benefits, drawbacks, examples", lambda: _planets(app)),
        MenuItem("4", "Houses - what each one rules", lambda: _houses(app)),
        MenuItem("5", "Zodiac signs", lambda: _signs(app)),
        MenuItem("6", "27 Nakshatras", lambda: _naks(app)),
        MenuItem("7", "Yogas & Doshas explained", lambda: _yogas(app)),
        MenuItem("8", "Dasha periods explained", lambda: _dashas(app)),
        MenuItem("9", "🔢 Numbers 1-9, 11, 22, 33 explained", lambda: _numbers(app)),
        MenuItem("10", "🙏 Remedy types explained (benefits, drawbacks, precautions)", lambda: _remedies(app)),
        MenuItem("11", "🎯 Quick quiz: planets", lambda: _quiz(app)),
    ])
