"""Application state shared by all screens."""
from __future__ import annotations

from datetime import datetime, timezone

import config
from astrology import dasha as dasha_mod
from astrology.constants import NAKSHATRAS, SIGNS
from astrology.models import BirthDetails, Chart, Settings
from astrology.providers import ProviderError, get_provider
from database.repository import Repository
from . import i18n
from .navigation import ask, GoBack
from .terminal_ui import console, error, info, warn


class App:
    def __init__(self, repo: Repository | None = None):
        self.repo = repo or Repository(config.DB_PATH)
        self.settings: Settings = self.repo.load_settings(config.DEFAULT_SETTINGS)
        i18n.set_language(self.settings.language)
        self.birth: BirthDetails | None = None
        self.chart: Chart | None = None
        self.profile_id: int | None = None

    # ---- consent / persistence ---------------------------------------------------
    @property
    def consent(self) -> bool:
        return self.repo.get_setting("consent", "") == "yes"

    def ensure_consent_asked(self) -> None:
        if self.repo.get_setting("consent") is not None:
            return
        console.print("\n[bold]Privacy:[/] VEDIC ASTRA can store birth details and computed charts in a local SQLite "
                      f"file ({config.DB_PATH}). Nothing is uploaded unless you select the Prokerala provider, "
                      "which receives date/time/coordinates. You can delete everything at any time (Profiles menu).")
        ans = ask("Save profiles locally? [y/N]", nav=False).lower()
        self.repo.set_setting("consent", "yes" if ans in ("y", "yes") else "no")

    def save_settings(self) -> None:
        self.repo.save_settings(self.settings)
        i18n.set_language(self.settings.language)

    # ---- chart creation -----------------------------------------------------------
    def provider(self):
        return get_provider(self.settings)

    def build_chart(self, birth: BirthDetails, save: bool = True) -> Chart:
        pid = self.repo.save_profile(birth) if (save and self.consent) else None
        key = self.settings.cache_key()
        if pid:
            cached = self.repo.cached_chart(pid, key)
            if cached:
                info("Loaded saved chart (no new calculation needed).")
                return self._activate(birth, cached, pid)
        while True:
            try:
                with console.status("[cyan]Calculating planetary positions...[/]", spinner="moon"):
                    chart = self.provider().calculate_chart(birth)
                break
            except ProviderError as exc:
                error(str(exc))
                ans = ask("[R] Retry   [L] Use local engine   [any other key] Cancel", nav=False).lower()
                if ans == "l":
                    self.settings.provider = "local"
                elif ans != "r":
                    raise GoBack()
        if pid:
            self.repo.cache_chart(pid, key, chart)
        return self._activate(birth, chart, pid)

    def chart_for(self, birth: BirthDetails) -> Chart:
        """Chart for another person (compatibility) without changing the active chart.
        Cached only if the user consented to local storage."""
        pid = self.repo.save_profile(birth) if self.consent else None
        key = self.settings.cache_key()
        if pid and (c := self.repo.cached_chart(pid, key)):
            return c
        chart = self.provider().calculate_chart(birth)
        if pid:
            self.repo.cache_chart(pid, key, chart)
        return chart

    def _activate(self, birth, chart, pid) -> Chart:
        self.birth, self.chart, self.profile_id = birth, chart, pid
        return chart

    def refresh(self) -> None:
        """R key: recompute the active chart with current settings (bypasses the cache)."""
        if not self.birth:
            return
        try:
            with console.status("[cyan]Recalculating...[/]"):
                chart = self.provider().calculate_chart(self.birth)
            if self.profile_id:
                self.repo.cache_chart(self.profile_id, self.settings.cache_key(), chart)
            self.chart = chart
            info("Chart recalculated.")
        except ProviderError as exc:
            error(str(exc))

    # ---- summary helpers -----------------------------------------------------------
    def summary_rows(self) -> list[tuple[str, str]]:
        c = self.chart
        cur = dasha_mod.current_periods(c)
        lagna = i18n.sign(c.lagna_sign) + ("" if c.time_reliable else i18n.L(" (unreliable)", " (अविश्वसनीय)"))
        return [
            ("Lagna", lagna), ("Moon Sign", i18n.sign(c.moon.sign)), ("Sun Sign", i18n.sign(c.sun.sign)),
            ("Nakshatra", i18n.nak(c.moon.nakshatra)), ("Pada", str(c.moon.pada)),
            ("Current Dasha", f"{i18n.planet(cur[0].lord)} / {i18n.planet(cur[1].lord)}" if len(cur) > 1 else "-"),
        ]

    def settings_line(self) -> str:
        s = self.settings
        return i18n.T("Engine: {a} · Zodiac: sidereal · Ayanamsa: {b} · Houses: {c} · Dasha: {d} · Nodes: {e} · Chart: {f}",
                      "इंजन: {a} · राशिचक्र: निरयन · अयनांश: {b} · भाव: {c} · दशा: {d} · नोड: {e} · कुंडली: {f}",
                      a=s.provider, b=s.ayanamsa.title(), c=i18n.L(s.house_system.replace('_', ' ').title(), "संपूर्ण राशि"), d=i18n.L(s.dasha_system.title(), "विंशोत्तरी"),
                      e=i18n.L(s.node.title(), "मध्य" if s.node == "mean" else "सत्य"), f=i18n.L(s.chart_style.title(), "उत्तर भारतीय" if s.chart_style == "north" else "दक्षिण भारतीय"))

    def now(self) -> datetime:
        return datetime.now(timezone.utc)
