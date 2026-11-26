from astrology import insights as I
from astrology.constants import PLANETS
from core.navigation import pause
from core.terminal_ui import console
from .common import planet_table, show_insights


def run(app):
    console.print(planet_table(app.chart))
    console.print("[dim]R = retrograde. Aspects are sign-based graha drishti (houses counted from the planet). "
                  "Strength is a simple indicator (dignity + house + combustion), not Shadbala.[/]")
    console.print("[bold yellow]▼ Planet-by-planet: good points, bad points, precautions & remedies ▼[/]")
    show_insights([I.planet_insight(app.chart, p) for p in PLANETS])
    pause()
