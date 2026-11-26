from core import i18n
from astrology import dosha, yoga
from astrology.models import Section
from astrology.knowledge import YOGA_KB
from core.navigation import Menu, MenuItem, ask
from core.terminal_ui import console
from rich.table import Table
from astrology import insights as I
from .common import view


def _sections(findings):
    out = []
    for f in findings:
        L = i18n.L
        quick = (L("PRESENT", "उपस्थित") if f.present else L("Not present", "उपस्थित नहीं")) + (f" ({i18n.loc(f.strength)})" if f.strength else "") \
            + (L(" - planets: ", " - ग्रह: ") + ", ".join(map(i18n.loc, f.planets)) + L("; houses: ", "; भाव: ") + ", ".join(map(str, f.houses)) if f.present else "")
        detail = L("Rule: ", "नियम: ") + f.rule + L("\nReading: ", "\nफल: ") + f.reading + ((L("\nCancellation / caution: ", "\nपरिहार / सावधानी: ") + f.cancellation) if f.cancellation else "")
        key = next((k for k in YOGA_KB if k in f.name), None)
        if key:
            kb = YOGA_KB[key]
            detail += L("\nBenefit: ", "\nलाभ: ") + kb['benefit'] + L("\nDrawback: ", "\nहानि: ") + kb['drawback'] + L("\nExample: ", "\nउदाहरण: ") + kb['example'] + L("\nTip: ", "\nसुझाव: ") + kb['tip']
        out.append(Section(i18n.loc(f.name), quick, detail, "calculation"))
    return out


def _list(app, title, findings):
    t = Table(title=title, header_style="bold yellow")
    for col in ("Combination", "Found", "Planets", "Houses", "Strength"):
        t.add_column(col)
    for f in findings:
        t.add_row(i18n.loc(f.name), "[green]" + i18n.L("YES", "हाँ") + "[/]" if f.present else i18n.L("no", "नहीं"), ", ".join(f.planets) if f.present else "-",
                  ", ".join(map(str, f.houses)) if f.present else "-", f.strength or "-")
    console.print(t)
    present = [f for f in findings if f.present]
    view(app, [s for s, f in zip(_sections(findings), findings) if f.present] or
         [Section(title, "None of the checked combinations are present.", "", "calculation")],
         insights=[I.finding_insight(app.chart, f) for f in present] or [I.finding_insight(app.chart, findings[0])])


def menu(app) -> Menu:
    return Menu("Yogas & Doshas", [
        MenuItem("1", "Yogas", lambda: _list(app, "Yogas", yoga.all_yogas(app.chart))),
        MenuItem("2", "Doshas", lambda: _list(app, "Doshas", dosha.all_doshas(app.chart))),
        MenuItem("3", "Full rules for every combination checked", lambda: view(app, _sections(yoga.all_yogas(app.chart) + dosha.all_doshas(app.chart)))),
        MenuItem("4", "Explain every combination (even if absent)", lambda: view(app, [], insights=[I.finding_insight(app.chart, f) for f in yoga.all_yogas(app.chart) + dosha.all_doshas(app.chart)])),
    ])
