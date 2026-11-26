from rich.table import Table

from astrology import ephem, insights as I
from astrology.knowledge2 import SETTINGS_KB
from astrology.constants import SIGNS
from astrology.models import Settings
from astrology.providers import PROVIDERS, ProviderError, get_provider
from astrology.chart_builder import angular_distance
from core.navigation import Menu, MenuItem, ask, pause
from core.terminal_ui import console, error, info, warn
from .common import show_insights


def _cycle(app, field, options, label):
    cur = getattr(app.settings, field)
    nxt = options[(options.index(cur) + 1) % len(options)] if cur in options else options[0]
    setattr(app.settings, field, nxt)
    app.save_settings()
    info(f"{label}: {nxt}")
    if field in SETTINGS_KB:
        show_insights([I.setting_insight(field, nxt)])
    if field in ("ayanamsa", "node", "provider") and app.birth:
        app.refresh()


def _compare(app):
    """Run every configured provider on the active birth data and show the differences -
    the blueprint's 'choose the API after testing real results' step."""
    if not app.birth:
        error("Generate a chart first."); return
    results = {}
    for name, cls in PROVIDERS.items():
        s = Settings(**{**app.settings.__dict__, "provider": name})
        try:
            with console.status(f"[cyan]Testing {name}...[/]"):
                results[name] = cls(s).calculate_chart(app.birth)
        except ProviderError as exc:
            warn(f"{name}: {exc}")
    if len(results) < 1:
        return
    t = Table(title="Provider comparison (sidereal longitude, degrees)", header_style="bold yellow")
    t.add_column("Body")
    for n in results:
        t.add_column(n)
    if len(results) > 1:
        t.add_column("max diff")
    rows = [("Lagna", {n: c.lagna_lon for n, c in results.items()})] + \
           [(p, {n: c.planets[p].longitude for n, c in results.items()}) for p in app.chart.planets]
    for label, vals in rows:
        diff = ""
        if len(vals) > 1:
            v = list(vals.values())
            diff = f"{max(angular_distance(a, b) for a in v for b in v):.4f}°"
        t.add_row(label, *[f"{x:.4f}" for x in vals.values()], *([diff] if diff else []))
    console.print(t)
    console.print("[dim]Differences above ~0.01° usually mean different ayanamsa/node settings or a different time base.[/]")
    pause()


def _explain(app):
    """Explain every setting and every option, with good/bad points and an example."""
    ins = []
    for field_name, kb in SETTINGS_KB.items():
        cur = getattr(app.settings, field_name, None) if hasattr(app.settings, field_name) else ("on" if app.consent else "off")
        for opt in kb["opts"]:
            x = I.setting_insight(field_name, opt)
            x.yours = "<- your current choice" if str(cur) == opt else ""
            ins.append(x)
    show_insights(ins, 3); pause()


def _consent(app):
    new = "no" if app.consent else "yes"
    app.repo.set_setting("consent", new)
    info(f"Local saving of profiles/charts is now {'ON' if new == 'yes' else 'OFF'}.")


def _wipe(app):
    if ask("Delete ALL saved profiles and cached charts? Type DELETE to confirm", nav=False) == "DELETE":
        app.repo.delete_all(); app.profile_id = None
        info("All saved profiles and charts deleted.")


def _show(app):
    console.print(f"\n[bold]Current:[/] {app.settings_line()}\nLanguage: {app.settings.language} · View: {app.settings.view_mode} · "
                  f"Local saving: {'on' if app.consent else 'off'}")
    pause()


def menu(app) -> Menu:
    return Menu("Settings", [
        MenuItem("1", "Show current calculation settings", lambda: _show(app)),
        MenuItem("2", "Switch provider (local / prokerala)", lambda: _cycle(app, "provider", list(PROVIDERS), "Provider")),
        MenuItem("3", "Switch ayanamsa (lahiri / raman / krishnamurti)", lambda: _cycle(app, "ayanamsa", ["lahiri", "raman", "krishnamurti"], "Ayanamsa")),
        MenuItem("4", "Switch lunar node (mean / true)", lambda: _cycle(app, "node", ["mean", "true"], "Node")),
        MenuItem("5", "Switch chart style (north / south)", lambda: _cycle(app, "chart_style", ["north", "south"], "Chart")),
        MenuItem("6", "Switch language (English / Hindi)", lambda: _cycle(app, "language", ["en", "hi"], "Language")),
        MenuItem("7", "Switch view (quick / detailed)", lambda: _cycle(app, "view_mode", ["quick", "detailed"], "View")),
        MenuItem("8", "Compare providers on this chart", lambda: _compare(app)),
        MenuItem("9", "Toggle local saving of profiles", lambda: _consent(app)),
        MenuItem("10", "Delete all saved data", lambda: _wipe(app)),
        MenuItem("11", "Explain every setting (good/bad, examples)", lambda: _explain(app)),
    ])
