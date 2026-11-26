"""Stack-style navigation used by every screen.

B back · H home · 0 exit · R refresh · L language (English ⇄ हिन्दी, instantly, anywhere)
N add this page/card to Notes · V view my Notes.  At free-text prompts type /l to switch language."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from . import capture, i18n
from .terminal_ui import console, error, info


class GoBack(Exception):
    pass


class GoHome(Exception):
    pass


class ExitApp(Exception):
    pass


class Refresh(Exception):
    pass


class Redisplay(Exception):
    """Language was switched: the current page is drawn again in the new language."""


HOOKS: dict[str, Callable] = {}      # set by main: language_changed(), add_note(), view_notes()


def read_line(prompt: str) -> str:          # replaced in tests
    return console.input(prompt)


def _toggle_language():
    new = i18n.toggle()
    if "language_changed" in HOOKS:
        HOOKS["language_changed"](new)
    info("भाषा: हिन्दी" if new == "hi" else "Language: English")


def ask(prompt: str, nav: bool = True) -> str:
    """Read a line. With nav=True the global shortcuts are honoured."""
    while True:
        try:
            raw = read_line(f"[bold cyan]{i18n.tr(prompt)}[/] ").strip()
        except (EOFError, KeyboardInterrupt):
            console.print()
            raise ExitApp()
        k = raw.lower()
        if not nav:
            if k in ("/l", "/lang"):
                _toggle_language()
                continue
            return raw
        if k == "0":
            raise ExitApp()
        if k == "h":
            raise GoHome()
        if k == "b":
            raise GoBack()
        if k == "r":
            raise Refresh()
        if k == "l":
            _toggle_language()
            raise Redisplay()
        if k == "n":
            if "add_note" in HOOKS:
                HOOKS["add_note"]()
            continue
        if k == "v":
            if "view_notes" in HOOKS:
                HOOKS["view_notes"]()
            continue
        return raw


def ask_default(prompt: str, default: str) -> str:
    raw = ask(f"{prompt} [{default}]")
    return raw or default


def pause() -> None:
    capture.set_focus(None)
    ask("[dim]" + i18n.L("Enter = continue · N = add this page to Notes · L = हिन्दी · V = my Notes · B = back",
                         "Enter = आगे · N = यह पृष्ठ नोट्स में जोड़ें · L = English · V = मेरे नोट्स · B = वापस") + "[/]")


@dataclass
class MenuItem:
    key: str
    label: str
    action: Callable[[], None]


class Menu:
    def __init__(self, title: str, items: list, header: Callable[[], object] | None = None,
                 is_home: bool = False, on_refresh: Callable[[], None] | None = None):
        self.title, self.items, self.header = title, items, header
        self.is_home, self.on_refresh = is_home, on_refresh

    def _footer(self) -> Text:
        foot = Text(justify="center")
        def key(k, label):
            foot.append(f"[{k}] ", style="bold yellow"); foot.append(label + "   ")
        if not self.is_home:
            key("B", i18n.t("Back")); key("H", i18n.t("Home"))
        key("0", i18n.t("Exit")); key("R", i18n.t("Refresh"))
        key("L", "English" if i18n.is_hi() else "हिन्दी"); key("N", i18n.L("Add to Notes", "नोट्स में जोड़ें")); key("V", i18n.L("My Notes", "मेरे नोट्स"))
        return foot

    def render(self) -> None:
        console.print()
        if self.header:
            console.print(self.header())
        if len(self.items) > 9:
            half = (len(self.items) + 1) // 2
            cols = Table.grid(padding=(0, 4))
            cols.add_column(); cols.add_column()
            cell = lambda it: Text.assemble((f"[{it.key}] ".ljust(6), "bold yellow"), i18n.t(it.label)) if it else Text("")
            for a, b in zip(self.items[:half], (self.items[half:] + [None])[:half]):
                cols.add_row(cell(a), cell(b))
            body = cols
        else:
            body = Text()
            for it in self.items:
                body.append(f"  [{it.key}] ", style="bold yellow")
                body.append(f"{i18n.t(it.label)}\n")
        console.print(Panel(body, title=f"☸ {i18n.t(self.title)} ☸", border_style="yellow", padding=(1, 3)))
        console.print(self._footer())

    def _run_action(self, item: MenuItem) -> None:
        while True:
            capture.start(i18n.t(item.label))
            try:
                item.action()
                return
            except Redisplay:
                continue                      # language changed: draw this page again

    def run(self) -> None:
        while True:
            self.render()
            try:
                choice = ask(i18n.t("Choose your option") + ":").lower()
            except GoBack:
                if self.is_home:
                    continue
                return
            except GoHome:
                if self.is_home:
                    continue
                raise
            except Redisplay:
                continue
            except Refresh:
                if self.on_refresh:
                    self.on_refresh()
                continue
            item = next((i for i in self.items if i.key.lower() == choice), None)
            if item is None:
                error(i18n.t("Invalid option") + f": '{choice}'")
                continue
            try:
                self._run_action(item)
            except GoBack:
                pass
            except GoHome:
                if not self.is_home:
                    raise
            except Refresh:
                if self.on_refresh:
                    self.on_refresh()
