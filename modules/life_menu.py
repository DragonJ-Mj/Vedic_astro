"""Life Report & Guidance: strengths, weaknesses, improvement plan, gemstones, do's/don'ts, forecasts."""
from __future__ import annotations

from rich.panel import Panel
from rich.text import Text

from astrology import dasha as D, insights as I, life
from astrology.constants import SIGNS
from astrology.interpret import caveat, ordinal
from astrology.knowledge import DASHA_KB, GEM_KB
from core.navigation import Menu, MenuItem, ask, pause
from core.terminal_ui import console, disclaimer, warn
from . import visuals
from .common import show_insights

NOTE = ("Everything here is traditional astrology turned into practical guidance: indicators and tendencies, not guarantees. "
        "It cannot replace medical, legal, financial or professional advice.")


def _guard(app):
    if caveat(app.chart):
        warn(caveat(app.chart))


def _item_panel(it: life.Item, style: str) -> Panel:
    t = Text()
    t.append("Why (from your chart): ", style="bold cyan"); t.append(it.why + "\n\n")
    t.append("What it means: ", style="bold yellow"); t.append(it.meaning + "\n\n")
    t.append("Example: ", style="bold magenta"); t.append(it.example)
    if it.action:
        t.append("\n\nWhat you can do: ", style="bold green"); t.append(it.action)
    return Panel(t, title=f"[bold]{it.title}[/]", border_style=style, padding=(1, 2))


def _show_items(items, style, per_page=3):
    for i, it in enumerate(items, 1):
        console.print(_item_panel(it, style))
        if i % per_page == 0 and i < len(items):
            ask(f"[dim]{i}/{len(items)} shown - Enter for more[/]", nav=True)
    pause()


def _summary(app):
    _guard(app)
    console.print(visuals.area_panel(app.chart))
    console.print(visuals.planet_panel(app.chart))
    console.print(visuals.dasha_panel(app.chart))
    console.print("[dim]These are relative indicators built from house lords, dignity, aspects and combustion - "
                  "use them to see where you are naturally strong and where effort is needed.[/]")
    pause()


def _strengths(app):
    _guard(app)
    items = life.strengths(app.chart)
    console.print(Panel(f"[bold green]{len(items)} strengths found.[/] Each card shows why it appears in your chart, "
                        "what it means for you, a real-life example, and how to use it.", border_style="green"))
    _show_items(items, "green")


def _weak(app):
    _guard(app)
    items = life.weaknesses(app.chart)
    console.print(Panel(f"[bold red]{len(items)} areas needing attention.[/] These are not 'bad luck' - they show where "
                        "conscious effort pays off most. Each card ends with what you can do.", border_style="red"))
    _show_items(items, "red")


def _plan_area(app, area):
    p = life.improvement_plan(app.chart, area)
    pl, why, dos, donts = p["planet_support"]
    console.print(Panel(visuals.bar(p["score"], 30), title=f"{area} - current indicator", border_style=visuals.colour(p["score"])))
    t = Text()
    t.append("Chart facts\n", style="bold cyan"); t.append("\n".join("• " + f for f in p["facts"]) + "\n\n")
    t.append("Focus: ", style="bold yellow"); t.append(p["focus_house"] + "\n\n")
    t.append("Practical steps\n", style="bold green"); t.append("\n".join("✓ " + x for x in p["practical"]) + "\n\n")
    t.append(f"Traditional support (weakest significator: {pl})\n", style="bold magenta")
    t.append(why + "\n" + "\n".join("✓ " + x for x in dos) + "\n\n")
    t.append("Avoid\n", style="bold red"); t.append("\n".join("✗ " + x for x in p["avoid"] + donts))
    t.append("\n\nBest upcoming windows for this area\n", style="bold yellow")
    t.append("\n".join("★ " + w for w in p["best_windows"]) if p["best_windows"] else "No standout window in the next 10 years - steady effort matters more than timing.")
    console.print(Panel(t, title=f"[bold]Improvement plan: {area}[/]", border_style="green", padding=(1, 2)))
    pause()


def _plan(app):
    _guard(app)
    areas = list(life.AREAS)
    sub = Menu("Improvement plan by area", [MenuItem(str(i), a, (lambda a=a: _plan_area(app, a))) for i, a in enumerate(areas, 1)]
               + [MenuItem("A", "All areas, weakest first", lambda: [_plan_area(app, a) for a, _ in sorted(life.all_area_scores(app.chart).items(), key=lambda x: x[1])])])
    sub.run()


def _gems(app):
    _guard(app)
    disclaimer("Gemstones are a cultural/spiritual tradition, not a guaranteed remedy. They can be expensive and, by tradition, "
               "a wrongly chosen stone is said to backfire - so many astrologers advise a trial and a second opinion before buying.")
    g = life.gem_advice(app.chart)
    for p, why, nat in g["recommended"]:
        k = GEM_KB[p]
        t = Text()
        t.append("Why this stone: ", style="bold cyan"); t.append(why + "\n")
        t.append("What it does (tradition): ", style="bold yellow"); t.append(k["why"] + "\n")
        t.append("How it's traditionally worn: ", style="bold magenta"); t.append(f"{k['metal']}, {k['finger']}, begin on {k['day']}.\n")
        t.append("Lower-cost substitute (upratna): ", style="bold green"); t.append(k["sub"] + "\n")
        t.append("Drawback to know: ", style="bold red"); t.append("results are not guaranteed; poor quality or wrong stone is traditionally said to aggravate the planet's negative side.")
        console.print(Panel(t, title=f"[bold]💎 {k['gem']}  ({p})[/]", border_style="green", padding=(1, 2)))
    if g["avoid"]:
        t = Text()
        for p, why in g["avoid"]:
            t.append(f"✗ {GEM_KB[p]['gem']} ({p}): ", style="bold red"); t.append(why + "\n")
        console.print(Panel(t, title="Stones to avoid or use only with expert advice", border_style="red", padding=(1, 2)))
    if g["dasha_note"]:
        console.print(Panel(g["dasha_note"], title="About your running dasha", border_style="yellow"))
    pause()


def _dos(app):
    _guard(app)
    blocks = life.do_dont(app.chart)
    for b in blocks:
        t = Text()
        t.append("FOLLOW\n", style="bold green"); t.append("\n".join("✓ " + x for x in b["do"]) + "\n\n")
        t.append("AVOID\n", style="bold red"); t.append("\n".join("✗ " + x for x in b["dont"]))
        console.print(Panel(t, title=f"[bold]{b['planet']}[/] - {b['why']}", border_style="cyan", padding=(1, 2)))
    gen = Text()
    gen.append("Every day\n", style="bold yellow")
    gen.append("✓ Keep a fixed sleep and wake time\n✓ Begin important work in the first half of the day, outside Rahu Kaal\n✓ Practise honesty in speech and money\n"
               "✗ Avoid decisions made in anger or exhaustion\n✗ Avoid intoxicants and risky shortcuts")
    console.print(Panel(gen, title="General guidance", border_style="yellow", padding=(1, 2)))
    pause()


def _months(app):
    _guard(app)
    console.print(visuals.month_table(app.chart))
    rows = life.forecast_months(app.chart, 12)
    for r in rows[:3]:
        t = f"{r['month']}  ({r['chain']}): " + "; ".join(r["notes"]) + f". Advice: {r['advice']}"
        console.print(Panel(t, border_style="cyan", title=r["month"]))
    console.print("[dim]Method: running Mahadasha-Antardasha-Pratyantardasha lords scored for each life area + Jupiter/Saturn transit from your Moon.[/]")
    pause()


def _years(app):
    _guard(app)
    console.print(visuals.heatmap(app.chart))
    rows = life.forecast_years(app.chart)
    if rows:
        best = max(rows, key=lambda r: r["overall"]); worst = min(rows, key=lambda r: r["overall"])
        for lbl, r, style in (("Most supportive year", best, "green"), ("Year needing most care", worst, "red")):
            k = DASHA_KB[r["md"]]
            kk = DASHA_KB[r["ad"]]
            t = Text()
            t.append(f"Dasha: {r['md']} / {r['ad']}  (age ≈ {r['age']})\n\n", style="bold")
            t.append(f"{r['md']} Mahadasha - {k['theme']}\n  Benefit: {k['benefit']}\n  Drawback: {k['drawback']}\n  Example: {k['example']}\n\n")
            t.append(f"{r['ad']} Antardasha adds: {kk['theme']}\n  Advice: {kk['advice']}")
            console.print(Panel(t, title=f"[bold]{lbl}: {r['year']}[/]", border_style=style, padding=(1, 2)))
    pause()


def _dasha_story(app):
    _guard(app)
    now = D.utcnow()
    shown = 0
    for p in D.timeline(app.chart):
        if p.end < now or shown >= 4:
            continue
        shown += 1
        k = DASHA_KB[p.lord]
        t = Text()
        t.append(f"{p.start:%b %Y} → {p.end:%b %Y}" + ("   ◄ RUNNING NOW" if p.contains(now) else "") + "\n\n", style="bold")
        t.append("Theme: ", style="bold cyan"); t.append(k["theme"] + "\n")
        t.append("Benefits: ", style="bold green"); t.append(k["benefit"] + "\n")
        t.append("Drawbacks: ", style="bold red"); t.append(k["drawback"] + "\n")
        t.append("Example: ", style="bold magenta"); t.append(k["example"] + "\n")
        t.append("Advice: ", style="bold yellow"); t.append(k["advice"])
        console.print(Panel(t, title=f"[bold]{p.lord} Mahadasha[/]", border_style="yellow", padding=(1, 2)))
    pause()


def _lucky(app):
    show_insights([I.lucky_insight(app.chart)], 1); pause()


def _careers(app):
    show_insights([I.career_fields_insight(app.chart)], 1); pause()


def _partner(app):
    show_insights([I.partner_insight(app.chart)], 1); pause()


def menu(app) -> Menu:
    def header():
        disclaimer(NOTE)
        return ""
    return Menu("Life Report & Guidance", [
        MenuItem("1", "📊 Visual summary (charts)", lambda: _summary(app)),
        MenuItem("2", "💪 What is STRONG in me", lambda: _strengths(app)),
        MenuItem("3", "⚠ What is WEAK in me", lambda: _weak(app)),
        MenuItem("4", "🛠 How to improve (by life area)", lambda: _plan(app)),
        MenuItem("5", "💎 Gemstone guide - what to wear & why", lambda: _gems(app)),
        MenuItem("6", "✅ Do's & Don'ts - what to follow / avoid", lambda: _dos(app)),
        MenuItem("7", "🔮 Future: next 12 months", lambda: _months(app)),
        MenuItem("8", "🔭 Future: next 10 years (heat-map)", lambda: _years(app)),
        MenuItem("9", "📖 My dasha story (benefits, drawbacks, examples)", lambda: _dasha_story(app)),
        MenuItem("10", "🍀 Lucky guide: colours, days, directions, metals", lambda: _lucky(app)),
        MenuItem("11", "💼 Suitable career fields", lambda: _careers(app)),
        MenuItem("12", "❤ Ideal partner profile", lambda: _partner(app)),
    ], header=header)
