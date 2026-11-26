from astrology import glossary, insights as I
from astrology.constants import SIGNS
from astrology.constants import PLANETS
from astrology.interpret import planet_line
from core.navigation import ask, pause
from core.terminal_ui import console
from .common import show_insights


def run(app):
    term = ask("Search a planet, yoga, house or nakshatra")
    hits = glossary.search(term)
    if not hits:
        console.print("[yellow]No matches.[/]")
    for k, v in hits[:15]:
        console.print(f"[bold yellow]{k}[/]: {v}")
    t = term.strip().lower()
    ins = []
    for p in PLANETS:
        if t == p.lower():
            ins.append(I.planet_insight(app.chart, p))
    if t.isdigit() and 1 <= int(t) <= 12:
        ins.append(I.house_insight(app.chart, int(t)))
    for i, sgn in enumerate(SIGNS):
        if t in (sgn[0].lower(), sgn[1].lower()):
            ins.append(I.sign_insight(app.chart, i, "Sign"))
    if ins:
        console.print("[bold yellow]▼ In your chart: good points, bad points, precautions & remedies ▼[/]")
        show_insights(ins)
    pause()
