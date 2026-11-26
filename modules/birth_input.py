"""Screen 2 - guided birth-details wizard: Name -> DOB -> Time -> City, then a live preview
where every entry can be edited or cleared before the Kundli is generated."""
from __future__ import annotations

from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from astrology.models import BirthDetails
from core import validators as V
from core.location import LocationError, resolve
from core.navigation import ExitApp, Refresh, GoBack, GoHome, ask
from core.terminal_ui import console, error, info, warn

BACK = object()          # sentinel: user typed "<" in the wizard
LOAD = object()          # sentinel: user typed "L" to load a saved profile
HINT = "[dim](0 = exit, < = previous step)[/]"


def _read(prompt: str, wizard: bool):
    raw = ask(prompt, nav=False)
    if wizard:
        if raw == "0":
            raise ExitApp()
        if raw == "<":
            return BACK
    return raw


def ask_name(wizard: bool = False):
    while True:
        extra = "  [dim](L = load saved profile)[/]" if wizard else ""
        raw = _read("Full name" + (" ›" if wizard else " (Enter to cancel)"), wizard)
        if raw is BACK:
            return BACK
        if wizard and raw.lower() == "l":
            return LOAD
        if not raw:
            if wizard:
                error("Name is required."); continue
            return None
        try:
            return V.parse_name(raw)
        except V.ValidationError as exc:
            error(str(exc))


def ask_dob(wizard: bool = False):
    while True:
        raw = _read("Date of birth (DD/MM/YYYY)" + (" ›" if wizard else " (Enter to cancel)"), wizard)
        if raw is BACK:
            return BACK
        if not raw:
            if wizard:
                error("Date of birth is required."); continue
            return None
        try:
            return V.parse_date(raw).strftime("%Y-%m-%d")
        except V.ValidationError as exc:
            error(str(exc))


def ask_time(wizard: bool = False):
    """Returns (HH:MM, accuracy). Unknown time is stored explicitly - never silently assumed."""
    while True:
        raw = _read("Birth time (HH:MM AM/PM, or type 'unknown')" + (" ›" if wizard else " (Enter to cancel)"), wizard)
        if raw is BACK:
            return BACK
        if not raw:
            if wizard:
                error("Birth time is required (type 'unknown' if you don't know it)."); continue
            return None
        if raw.lower() in ("unknown", "?", "u"):
            warn("Without a birth time the Lagna, houses and dasha timing cannot be calculated reliably. "
                 "12:00 is used only as a placeholder and house-based results will carry a warning.")
            return "12:00", "unknown"
        try:
            t = V.parse_time(raw)
        except V.ValidationError as exc:
            error(str(exc)); continue
        while True:
            acc = ask("How accurate is this time?  [1] exact  [2] approximate (±1-2 h)  (Enter = 1)", nav=False) or "1"
            try:
                return t, V.parse_accuracy(acc if acc in ("1", "2") else "1")
            except V.ValidationError as exc:
                error(str(exc))


def ask_place(wizard: bool = False):
    while True:
        raw = _read("Birth city (e.g. Pune, or 'Nagpur, India')" + (" ›" if wizard else " (Enter to cancel)"), wizard)
        if raw is BACK:
            return BACK
        if not raw:
            if wizard:
                error("Birth city is required."); continue
            return None
        try:
            with console.status("[cyan]Looking up location...[/]"):
                p = resolve(raw)
            info(f"{p.label}  |  lat {p.lat:.4f}, lon {p.lon:.4f}  |  timezone {p.tz}")
            if ask("Is this correct? [Y/n]", nav=False).lower() in ("", "y", "yes"):
                return p.label, p.lat, p.lon, p.tz
        except LocationError as exc:
            error(str(exc))
            manual = ask("Enter 'lat, lon, timezone' manually (e.g. 18.52, 73.86, Asia/Kolkata), or press Enter to retry", nav=False)
            if manual:
                try:
                    lat, lon, tz = V.parse_latlon_tz(manual)
                    return raw, lat, lon, tz
                except V.ValidationError as exc2:
                    error(str(exc2))


def collect_full() -> BirthDetails | None:
    """Ask for everything in order (used for a second person). Enter on any prompt cancels."""
    name = ask_name()
    dob = ask_dob() if name else None
    tm = ask_time() if dob else None
    pl = ask_place() if tm else None
    if not pl:
        return None
    return BirthDetails(name, dob, tm[0], pl[0], pl[1], pl[2], tm[1])


# ------------------------------------------------------------------ preview
def _pretty_dob(iso):
    return f"{iso[8:]}/{iso[5:7]}/{iso[:4]}" if iso else None


def preview_panel(d: dict) -> Panel:
    t = Table.grid(padding=(0, 2))
    t.add_column(style="bold yellow"); t.add_column(style="bold cyan"); t.add_column()
    def row(n, label, val, extra=""):
        t.add_row(f"[{n}]", label, Text(val, style="green") if val else Text("— not entered —", style="dim red"))
        if extra:
            t.add_row("", "", Text(extra, style="dim"))
    row(1, "Full Name", d["name"])
    row(2, "Date of Birth", _pretty_dob(d["dob"]))
    tm = f"{d['time']}  ({d['acc']})" if d["time"] else None
    row(3, "Birth Time", tm, "⚠ time unknown: Lagna/houses will be marked unreliable" if d["acc"] == "unknown" and d["time"] else "")
    pl = d["place"]
    row(4, "Birth City", pl[0] if pl else None, f"lat {pl[1]:.4f}, lon {pl[2]:.4f}, timezone {pl[3]}" if pl else "")
    ready = all([d["name"], d["dob"], d["time"], d["place"]])
    status = "[green]✓ Ready to generate[/]" if ready else "[yellow]Complete all four entries to continue[/]"
    return Panel(Group_(t, Text.from_markup("\n" + status)), title="☸ YOUR ENTRIES (preview) ☸", border_style="yellow", padding=(1, 3))


def Group_(*r):
    from rich.console import Group
    return Group(*r)


def _empty() -> dict:
    return {"name": None, "dob": None, "time": None, "acc": "exact", "place": None}


FIELD_FN = {"name": ask_name, "dob": ask_dob, "time": ask_time, "place": ask_place}


def _set(d: dict, key: str, val) -> None:
    if key == "time":
        d["time"], d["acc"] = val
    else:
        d[key] = val


def _wizard(d: dict, app) -> bool:
    """Sequential prompts. Returns False if the user loaded a saved profile instead."""
    from . import profiles
    console.print(Panel("Answer each question and press Enter. Use  <  to go back a step,  0  to exit.",
                        title="☸ BIRTH INFORMATION ☸", border_style="yellow"))
    steps = ["name", "dob", "time", "place"]
    i = 0
    while i < len(steps):
        key = steps[i]
        console.print(f"[bold yellow]Step {i + 1} of 4[/]")
        val = FIELD_FN[key](wizard=True)
        if val is BACK:
            i = max(0, i - 1); continue
        if val is LOAD:
            b = profiles.pick_profile(app)
            if b:
                app.build_chart(b)
                return False
            continue
        _set(d, key, val)
        if key == "dob":
            info(f"Got it: {_pretty_dob(val)}")
        i += 1
    return True


def birth_screen(app) -> bool:
    """Returns True when a chart was generated, False when the user exits."""
    from . import profiles
    d = _empty()
    if not _wizard(d, app):
        return True
    while True:
        console.print()
        console.print(preview_panel(d))
        console.print("  [bold yellow][5][/] Generate My Kundli        [bold yellow][6][/] Clear ONE entry\n"
                      "  [bold yellow][7][/] Clear ALL entries         [bold yellow][8][/] Load saved profile\n"
                      "  [bold yellow][1-4][/] Edit that entry         [bold yellow][0][/] Exit")
        try:
            choice = ask("Select option:")
        except (GoBack, GoHome, Refresh):
            continue
        if choice in ("1", "2", "3", "4"):
            key = steps_for[int(choice) - 1]
            val = FIELD_FN[key]()
            if val is not None and val is not BACK:
                _set(d, key, val)
        elif choice == "6":
            which = ask("Which entry to clear? 1 name, 2 date, 3 time, 4 city", nav=False)
            if which in ("1", "2", "3", "4"):
                key = steps_for[int(which) - 1]
                _set(d, key, ("", "exact") if key == "time" else None)
                if key == "time":
                    d["time"] = None
                info("Entry cleared.")
            else:
                error("Choose 1-4.")
        elif choice == "7":
            if ask("Clear ALL entries and start again? [y/N]", nav=False).lower() == "y":
                d = _empty()
                info("All entries cleared.")
                if not _wizard(d, app):
                    return True
        elif choice == "8":
            b = profiles.pick_profile(app)
            if b:
                app.build_chart(b)
                return True
        elif choice == "5":
            missing = [n for n, k in (("name", "name"), ("date", "dob"), ("time", "time"), ("city", "place")) if not d[k]]
            if missing:
                error("Still needed: " + ", ".join(missing)); continue
            b = BirthDetails(d["name"], d["dob"], d["time"], d["place"][0], d["place"][1], d["place"][2], d["place"][3], d["acc"])
            try:
                app.build_chart(b)
                return True
            except GoBack:
                continue
        else:
            error("Invalid option.")


steps_for = ["name", "dob", "time", "place"]
