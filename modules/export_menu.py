"""Full report export: builds every explanation block for the active chart and uses the same
normal / structured and English / Hindi / both export flow as Notes."""
from __future__ import annotations

from core.i18n import L
from core.navigation import Menu, MenuItem
from core.terminal_ui import console
from reports import document as D
from reports import kundli_report
from . import notes_menu


def _pages(app):
    with console.status(L("[cyan]Preparing every explanation in both languages...[/]", "[cyan]दोनों भाषाओं में हर व्याख्या तैयार हो रही है...[/]")):
        return [{"payload": D.snapshot_page(title, items)} for title, items in kundli_report.collect(app)]


def _export(app):
    notes_menu.export_flow(app, _pages(app), app.birth.name)


def _preview(app):
    text = D.build(_pages(app), "structured", "hi" if __import__("core.i18n", fromlist=["x"]).is_hi() else "en", "txt", app.birth.name)
    with console.pager(styles=False):
        console.print(text, markup=False, highlight=False)


def menu(app) -> Menu:
    return Menu("Save / Export Report", [
        MenuItem("1", "📤 Export full report (normal / structured · English / Hindi)", lambda: _export(app)),
        MenuItem("2", "👁 Preview structured report in terminal", lambda: _preview(app)),
        MenuItem("3", "📝 Open My Notes (read / export my saved notes)", lambda: notes_menu.menu(app).run()),
    ])
