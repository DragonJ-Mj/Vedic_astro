"""Terminal charts: score bars, planet strength bars, dasha timeline bar, forecast heat-map."""
from __future__ import annotations

from datetime import datetime

from rich.console import Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from astrology import dasha as D, life
from astrology.constants import PLANETS

PLANET_COLOURS = {"Sun": "orange1", "Moon": "bright_white", "Mars": "red", "Mercury": "green", "Jupiter": "yellow",
                  "Venus": "magenta", "Saturn": "blue", "Rahu": "grey58", "Ketu": "dark_orange3"}


def colour(score: int) -> str:
    return "green" if score >= 62 else "yellow" if score >= 45 else "red"


def bar(score: int, width: int = 24) -> Text:
    n = round(score / 100 * width)
    t = Text()
    t.append("█" * n, style=colour(score))
    t.append("░" * (width - n), style="grey37")
    t.append(f" {score:>3}", style="bold " + colour(score))
    return t


def area_panel(chart) -> Panel:
    rows = Text()
    scores = life.all_area_scores(chart)
    for area, sc in sorted(scores.items(), key=lambda x: -x[1]):
        rows.append(f"{area:<24}", style="bold")
        rows.append_text(bar(sc))
        rows.append("   " + ("strong" if sc >= 62 else "moderate" if sc >= 45 else "needs effort") + "\n", style="dim")
    return Panel(rows, title="Life-area strength (relative indicator, 0-100)", border_style="cyan", padding=(1, 2))


def planet_panel(chart) -> Panel:
    rows = Text()
    for p, sc in life.planet_strengths(chart).items():
        rows.append(f"{p:<9}", style="bold " + PLANET_COLOURS[p])
        rows.append_text(bar(sc))
        pos = chart.planets[p]
        rows.append(f"   {pos.dignity if pos.dignity != '-' else 'node'}, house {pos.house}\n", style="dim")
    return Panel(rows, title="Planet strength (dignity + house + combustion)", border_style="magenta", padding=(1, 2))


def dasha_panel(chart, width: int = 66) -> Panel:
    tl = D.timeline(chart)
    total = sum(p.days for p in tl)
    now = D.utcnow()
    bar_t, marker = Text(), Text()
    for p in tl:
        w = max(2, round(p.days / total * width))
        label = p.lord[:w - 1].ljust(w)
        run = p.contains(now)
        bar_t.append(label, style=f"bold black on {PLANET_COLOURS[p.lord]}" + (" underline" if run else ""))
        marker.append(("▲ now".ljust(w) if run else " " * w), style="bold white")
    legend = Text("\n".join(f"{p.lord:<8} {p.start:%Y} - {p.end:%Y}" + ("   ◄ running" if p.contains(now) else "") for p in tl), style="dim")
    return Panel(Group(bar_t, marker, Text(""), legend), title="Vimshottari life timeline (120 years)", border_style="yellow", padding=(1, 2))


def heatmap(chart, years: int = 10) -> Table:
    rows = life.forecast_years(chart, years)
    t = Table(title="10-year forecast heat-map (green = supportive, yellow = mixed, red = needs care)", header_style="bold yellow")
    t.caption = "Columns: Car=Career Wlt=Wealth Lov=Love Hlt=Health Edu=Education Hom=Home Mnd=Mind Cor=Courage"
    t.add_column("Year"); t.add_column("Age"); t.add_column("Dasha", no_wrap=True)
    for a in ("Car", "Wlt", "Lov", "Hlt", "Edu", "Hom", "Mnd", "Cor"):
        t.add_column(a, justify="center", no_wrap=True)
    style = {"good": "bold green", "mixed": "yellow", "tough": "bold red"}
    sym = {"good": "██", "mixed": "▒▒", "tough": "░░"}
    for r in rows:
        t.add_row(str(r["year"]), str(r["age"]), f"{r['md'][:3]}-{r['ad'][:3]}",
                  *[Text(sym[r["ratings"][a]], style=style[r["ratings"][a]]) for a in life.AREAS])
    return t


def month_table(chart, months: int = 12) -> Table:
    t = Table(title="Next 12 months", header_style="bold yellow")
    for c in ("Month", "Dasha chain", "Tone", "Best area", "Care area"):
        t.add_column(c)
    style = {"good": "bold green", "mixed": "yellow", "tough": "bold red"}
    for r in life.forecast_months(chart, months):
        t.add_row(r["month"], r["chain"], Text({"good": "Favourable", "mixed": "Mixed", "tough": "Demanding"}[r["tone"]], style=style[r["tone"]]),
                  r["best"], r["worst"])
    return t
