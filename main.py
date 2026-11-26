#!/usr/bin/env python3
"""VEDIC ASTRA - terminal Vedic astrology engine.  Run:  python main.py"""
from __future__ import annotations

import argparse
import sys

from rich.panel import Panel

import config
from core import i18n
from core.animation import play_intro
from core.app import App
from core import navigation
from core.navigation import ExitApp, GoBack, GoHome, Menu, MenuItem
from core.terminal_ui import console, error, warn
from astrology.interpret import caveat
from modules import (birth_input, career, dasha_menu, export_menu, general, health, kundli_menu, marriage,
                     learn_menu, life_menu, matching, notes_menu, numerology_menu, panchang_menu, planets, predictions, profiles, remedies_menu,
                     search_menu, settings_menu, today_menu, yogas_doshas)


def header(app: App):
    b = app.birth
    rows = "\n".join(f"  [bold cyan]{i18n.t(k):<14}[/]: {v}" for k, v in app.summary_rows())
    L = i18n.L
    text = (f"[bold]{i18n.t('NAMASTE')}, {b.name.upper()}[/]\n\n[bold yellow]{i18n.t('Birth Details')}[/]\n"
            f"  {L('DOB   ', 'जन्म तिथि')} : {i18n.hdate(b.pretty_date())}\n  {L('Time  ', 'समय     ')} : {b.pretty_time()}\n  {L('Place ', 'स्थान    ')} : {b.place}\n\n"
            f"[bold yellow]{L('ASTROLOGICAL PROFILE', 'ज्योतिषीय प्रोफ़ाइल')}[/]\n{rows}\n\n[dim]{app.settings_line()}[/]")
    if caveat(app.chart):
        text += f"\n\n[yellow]{caveat(app.chart)}[/]"
    return Panel(text, title=f"☸ {config.APP_NAME} ☸", border_style="yellow", padding=(1, 3))


def dashboard(app: App) -> Menu:
    items = [
        MenuItem("1", "Complete Kundli", lambda: kundli_menu.menu(app).run()),
        MenuItem("2", "General Astrology", lambda: general.run(app)),
        MenuItem("3", "Career & Finance", lambda: career.menu(app).run()),
        MenuItem("4", "Health & Wellness", lambda: health.menu(app).run()),
        MenuItem("5", "Love & Marriage", lambda: marriage.menu(app).run()),
        MenuItem("6", "Dasha & Antardasha", lambda: dasha_menu.menu(app).run()),
        MenuItem("7", "Planetary Positions", lambda: planets.run(app)),
        MenuItem("8", "Yogas & Doshas", lambda: yogas_doshas.menu(app).run()),
        MenuItem("9", "Predictions & Transits", lambda: predictions.menu(app).run()),
        MenuItem("10", "Remedies & Recommendations", lambda: remedies_menu.menu(app).run()),
        MenuItem("11", "Compatibility Analysis", lambda: matching.menu(app).run()),
        MenuItem("12", "Panchang", lambda: panchang_menu.menu(app).run()),
        MenuItem("13", "Numerology", lambda: numerology_menu.menu(app).run()),
        MenuItem("14", "Save / Export Report", lambda: export_menu.menu(app).run()),
        MenuItem("15", "⭐ Life Report & Guidance", lambda: life_menu.menu(app).run()),
        MenuItem("16", "📚 Learn: Explain Everything", lambda: learn_menu.menu(app).run()),
        MenuItem("17", "Profiles", lambda: profiles.menu(app).run()),
        MenuItem("18", "Search Astrology", lambda: search_menu.run(app)),
        MenuItem("19", "Settings", lambda: settings_menu.menu(app).run()),
        MenuItem("20", "🕉 Today's Guide & Muhurat", lambda: today_menu.run(app)),
        MenuItem("21", "📝 My Notes", lambda: notes_menu.menu(app).run()),
    ]
    return Menu("Main Menu", items, header=lambda: header(app), is_home=True, on_refresh=app.refresh)


def parse_args(argv=None):
    ap = argparse.ArgumentParser(description="VEDIC ASTRA - Vedic astrology in your terminal")
    ap.add_argument("--no-anim", action="store_true", help="skip the animated intro")
    ap.add_argument("--provider", choices=["local", "prokerala"], help="override the astrology provider")
    return ap.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    app = App()
    if args.provider:
        app.settings.provider = args.provider
    from modules import common
    common._APP[0] = app

    def language_changed(lang):
        app.settings.language = lang
        app.save_settings()
    navigation.HOOKS.update(language_changed=language_changed, add_note=lambda: notes_menu.add_current(app) if app.chart else None,
                            view_notes=lambda: notes_menu.open_notes(app) if app.chart else None)
    try:
        play_intro(fast=args.no_anim)
        app.ensure_consent_asked()
        if not birth_input.birth_screen(app):
            return 0
        dashboard(app).run()
    except ExitApp:
        pass
    console.print("\n[bold yellow]ॐ नमः शिवाय  -  Thank you for using VEDIC ASTRA. Goodbye![/]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
