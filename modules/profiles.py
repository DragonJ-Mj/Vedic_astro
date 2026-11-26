from rich.panel import Panel
from rich.table import Table

from astrology.constants import NAKSHATRAS, SIGNS
from astrology.models import BirthDetails
from core.navigation import Menu, MenuItem, ask, pause, GoBack
from core.terminal_ui import console, error, info, warn
from . import birth_input


def _chart_summary(app, pid):
    c = app.repo.cached_chart(pid, app.settings.cache_key())
    if not c:
        return None
    return c


def _table(app, rows) -> Table:
    t = Table(title="Saved profiles (preview)", header_style="bold yellow", show_lines=True)
    for col in ("#", "Name", "Born", "Place", "Time", "Lagna / Moon / Nakshatra"):
        t.add_column(col)
    for pid, b in rows:
        c = _chart_summary(app, pid)
        astro = f"{SIGNS[c.lagna_sign][0]} / {SIGNS[c.moon.sign][0]} / {NAKSHATRAS[c.moon.nakshatra][0]}" if c else "[dim]not calculated yet[/]"
        t.add_row(str(pid), b.name, f"{b.date[8:]}/{b.date[5:7]}/{b.date[:4]}", b.place, f"{b.time} ({b.time_accuracy})", astro)
    return t


def preview_card(app, pid: int, b: BirthDetails) -> str:
    """Shows full details of one saved profile; returns 'load', 'delete' or 'back'."""
    c = _chart_summary(app, pid)
    lines = (f"[bold cyan]Name[/]        : {b.name}\n[bold cyan]Date of birth[/]: {b.pretty_date()}\n[bold cyan]Birth time[/]   : {b.pretty_time()}\n"
             f"[bold cyan]Place[/]        : {b.place}\n[bold cyan]Coordinates[/]  : {b.lat:.4f}, {b.lon:.4f}   [bold cyan]Timezone[/]: {b.tz}\n")
    if c:
        lines += (f"\n[bold yellow]Saved chart[/]  : Lagna {SIGNS[c.lagna_sign][0]}, Moon {SIGNS[c.moon.sign][0]}, "
                  f"Sun {SIGNS[c.sun.sign][0]}, Nakshatra {NAKSHATRAS[c.moon.nakshatra][0]} (pada {c.moon.pada})")
    else:
        lines += "\n[dim]No chart saved yet for the current settings - it will be calculated on load.[/]"
    console.print(Panel(lines, title=f"☸ PROFILE #{pid} PREVIEW ☸", border_style="yellow", padding=(1, 3)))
    ans = ask("[Enter] Load this profile   [D] Delete it   [B] Back", nav=False).lower()
    return "delete" if ans == "d" else "back" if ans == "b" else "load"


def pick_profile(app) -> BirthDetails | None:
    while True:
        rows = app.repo.list_profiles()
        if not rows:
            warn("No saved profiles yet." + ("" if app.consent else " (Local saving is switched off in Settings.)"))
            return None
        console.print(_table(app, rows))
        raw = ask("Profile # to preview (Enter to cancel)", nav=False)
        if not raw.isdigit():
            return None
        b = app.repo.get_profile(int(raw))
        if not b:
            error("No such profile."); continue
        action = preview_card(app, int(raw), b)
        if action == "load":
            return b
        if action == "delete":
            if ask("Delete permanently? [y/N]", nav=False).lower() == "y":
                app.repo.delete_profile(int(raw))
                info("Profile and its cached charts deleted.")


def _switch(app):
    b = pick_profile(app)
    if b:
        app.build_chart(b)
        info(f"Active profile: {b.name}")


def _new(app):
    b = birth_input.collect_full()
    if b:
        app.build_chart(b)
        info(f"Active profile: {b.name}")


def _list(app):
    rows = app.repo.list_profiles()
    console.print(_table(app, rows) if rows else "[dim]No saved profiles.[/]")
    pause()


def _delete(app):
    rows = app.repo.list_profiles()
    if not rows:
        warn("Nothing to delete."); return
    console.print(_table(app, rows))
    raw = ask("Profile # to delete (Enter to cancel)", nav=False)
    if raw.isdigit() and app.repo.get_profile(int(raw)):
        if ask("Delete permanently? [y/N]", nav=False).lower() == "y":
            app.repo.delete_profile(int(raw))
            if app.profile_id == int(raw):
                app.profile_id = None
            info("Profile and its cached charts deleted.")


def menu(app) -> Menu:
    return Menu("Profiles", [
        MenuItem("1", "Preview & switch to a saved profile", lambda: _switch(app)),
        MenuItem("2", "Enter a new person", lambda: _new(app)),
        MenuItem("3", "List saved profiles / history", lambda: _list(app)),
        MenuItem("4", "Delete a profile", lambda: _delete(app)),
    ])
