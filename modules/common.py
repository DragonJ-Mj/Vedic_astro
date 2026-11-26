from __future__ import annotations

from rich.table import Table

from astrology.constants import NAKSHATRAS, PLANETS, SIGNS
from astrology.aspects import aspected_houses
from astrology.nakshatra import dms_in_sign, nakshatra_lord
from astrology.interpret import caveat, strength_label, planet_score
from core import i18n
from rich.panel import Panel
from rich.console import Group
from rich.table import Table
from rich.text import Text
from core import i18n
from core.navigation import pause, ask
from core.terminal_ui import console, show_sections, warn


def _bullets(items, style="") -> Text:
    t = Text()
    for x in items:
        t.append("• ", style=style or "bold"); t.append(str(x) + "\n")
    t.rstrip()
    return t


def _box(title, items, border, bullet=""):
    return Panel(_bullets(items, bullet), title=f"[bold {border}]{title}[/]", border_style=border, padding=(0, 1))


def _pair(a, b) -> Table:
    g = Table.grid(expand=True, padding=(0, 1))
    g.add_column(ratio=1); g.add_column(ratio=1)
    g.add_row(a, b)
    return g


REMEDY_LABELS = {"mantra": ("Mantra", "मंत्र"), "prayer": ("Prayer / deity", "प्रार्थना / देवता"), "fasting": ("Fasting / observance", "व्रत / नियम"), "charity": ("Charity", "दान"),
                 "gem": ("Gemstone", "रत्न"), "rudraksha": ("Rudraksha", "रुद्राक्ष"), "practice": ("Practice", "साधना"), "other": ("Other", "अन्य")}


def insight_panel(ins, mode: str = "detailed") -> Panel:
    L = i18n.L
    wide = console.width >= 100
    parts = []
    head = Text()
    if ins.what:
        head.append(L("What it is: ", "यह क्या है: "), style="bold cyan"); head.append(ins.what + "\n")
    if ins.yours:
        head.append(L("In your chart: ", "आपकी कुंडली में: "), style="bold white on blue"); head.append(" " + ins.yours + "\n")
    if ins.takeaway:
        head.append("★ " + ins.takeaway, style="bold yellow")
    parts.append(head)
    good = _box(L("✓ GOOD POINTS", "✓ शुभ बिंदु"), ins.good, "green")
    bad = _box(L("✗ BAD POINTS", "✗ अशुभ / ध्यान देने योग्य बिंदु"), ins.bad, "red")
    todo = _box(L("✅ WHAT TO DO", "✅ क्या करें"), ins.improve, "cyan") if ins.improve else None
    dont = _box(L("🚫 WHAT NOT TO DO / PRECAUTIONS", "🚫 क्या न करें / सावधानियाँ"), ins.precautions, "yellow") if ins.precautions else None
    if wide:
        parts.append(_pair(good, bad))
        if todo or dont:
            parts.append(_pair(todo or Text(""), dont or Text("")))
    else:
        parts += [good, bad] + [x for x in (todo, dont) if x]
    if ins.remedies:
        rt = Text()
        for cat, txt in ins.remedies:
            lab = REMEDY_LABELS.get(cat, REMEDY_LABELS["other"])
            rt.append(f"{L(*lab)}: ", style="bold magenta"); rt.append(str(txt) + "\n")
        rt.rstrip()
        parts.append(Panel(rt, title=f"[bold magenta]{L('🙏 REMEDIES (traditional)', '🙏 उपाय (पारंपरिक)')}[/]", border_style="magenta", padding=(0, 1)))
    if ins.results:
        parts.append(Panel(_bullets(ins.results, "bold green"), title=f"[bold green]{L('🎯 EXPECTED RESULTS', '🎯 अपेक्षित परिणाम')}[/]", border_style="green", padding=(0, 1)))
    if mode == "detailed":
        tail = Text()
        if ins.example:
            tail.append(L("Example: ", "उदाहरण: "), style="bold magenta"); tail.append(ins.example + "\n")
        if ins.how:
            tail.append(L("How this is worked out: ", "यह कैसे निकाला गया: "), style="bold cyan"); tail.append(ins.how, style="dim")
        if tail.plain:
            parts.append(tail)
    return Panel(Group(*parts), title=f"[bold]{ins.title}[/]", border_style="cyan", padding=(1, 2))


def show_insights(insights, per_page: int = 2, mode: str | None = None) -> None:
    """Print insight cards a couple at a time; N saves the card just shown, L switches language."""
    from core import capture
    insights = [i for i in insights if i]
    if mode is None:
        mode = getattr(_APP[0], "settings", None) and _APP[0].settings.view_mode or "detailed"
    for n, ins in enumerate(insights, 1):
        capture.record(ins)
        console.print(insight_panel(ins, mode))
        if n % per_page == 0 and n < len(insights):
            capture.set_focus([ins])
            msg = i18n.L(f"{n}/{len(insights)} · Enter next · S skip rest · N save THIS card · L हिन्दी · V notes",
                         f"{n}/{len(insights)} · Enter = अगला · S = बाकी छोड़ें · N = यह कार्ड सहेजें · L English · V नोट्स")
            ans = ask(f"[dim]{msg}[/]", nav=True)
            capture.set_focus(None)
            if ans.lower() == "s":
                break


_APP: list = [None]       # main sets this so helpers can read view_mode


def view(app, sections, intro_caveat: bool = True, insights=None) -> None:
    if intro_caveat and app.chart and caveat(app.chart):
        warn(caveat(app.chart))
    show_sections(sections, app.settings.view_mode)
    if insights:
        console.print("[bold yellow]▼ Good points, bad points, precautions & remedies for this page ▼[/]")
        show_insights(insights)
    pause()


def planet_table(chart, detailed: bool | None = None) -> Table:
    detailed = console.width >= 112 if detailed is None else detailed
    t = Table(title="Planetary Positions (sidereal)", header_style="bold yellow")
    for col in ("Planet", "Sign", "Degree", "H", "Nakshatra", "Pd", "Status", "Dignity") + (("Drishti→H", "Strength") if detailed else ()):
        t.add_column(col, no_wrap=col in ("Planet", "Sign", "Degree", "Status", "Dignity", "H", "Pd"))
    for p in PLANETS:
        pos = chart.planets[p]
        status = " ".join(x for x in ("R" if pos.retrograde and p not in ("Rahu", "Ketu") else "",
                                      "Combust" if pos.combust else "") if x) or "-"
        row = [i18n.planet(p), i18n.sign(pos.sign), dms_in_sign(pos.longitude),
               str(pos.house), i18n.nak(pos.nakshatra), str(pos.pada), status, pos.dignity]
        if detailed:
            row += [", ".join(map(str, aspected_houses(chart, p))), strength_label(planet_score(chart, p)) if p not in ("Rahu", "Ketu") else "-"]
        t.add_row(*row)
    return t
