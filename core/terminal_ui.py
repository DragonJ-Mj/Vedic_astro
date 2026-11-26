from __future__ import annotations

import io

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

def _localise(o):
    """Hindi mode: translate static phrases in strings, table titles/headers/cells and panel titles."""
    from . import i18n
    if not i18n.is_hi():
        return o
    if isinstance(o, str):
        return i18n.tr(o)
    if isinstance(o, Table):
        o.title = i18n.tr(i18n.tr_exact(o.title)) if isinstance(o.title, str) else o.title
        o.caption = i18n.tr(o.caption) if isinstance(o.caption, str) else o.caption
        for col in o.columns:
            if isinstance(col.header, str):
                col.header = i18n.tr(i18n.tr_exact(col.header))
            col._cells = [i18n.tr_exact(c) if isinstance(c, str) else c for c in col._cells]
        return o
    if isinstance(o, Panel):
        for attr in ("title", "subtitle"):
            v = getattr(o, attr, None)
            if isinstance(v, str):
                setattr(o, attr, i18n.tr(v))
        if isinstance(o.renderable, str):
            o.renderable = i18n.tr(o.renderable)
        return o
    return o


class RecConsole(Console):
    """Console that remembers tables shown on the current page (for the Notes feature)."""

    def print(self, *objects, **kw):
        from . import capture, i18n
        objects = [_localise(o) for o in objects]
        for o in objects:
            if isinstance(o, Table):
                buf = io.StringIO()
                Console(file=buf, width=100, record=False, color_system=None).print(o)
                capture.record(capture.Static(str(o.title or ""), buf.getvalue().rstrip(), i18n.language()))
        return super().print(*objects, **kw)


console = RecConsole()

_orig_append = Text.append


def _append(self, text, style=None):
    """Hindi mode: translate static phrases appended to rich Text objects."""
    from . import i18n
    if i18n.is_hi() and isinstance(text, str):
        text = i18n.tr(i18n.tr_exact(text))
    return _orig_append(self, text, style)


Text.append = _append

CALC_STYLE = "cyan"        # calculated data
INTERP_STYLE = "magenta"   # interpretive text


def error(msg: str) -> None:
    console.print(f"[bold red]✗ {msg}[/]")


def info(msg: str) -> None:
    console.print(f"[green]✓ {msg}[/]")


def warn(msg: str) -> None:
    console.print(f"[yellow]⚠ {msg}[/]")


def title_panel(title: str, subtitle: str = "") -> None:
    console.print(Panel(Text(title, justify="center", style="bold yellow"), subtitle=subtitle,
                        border_style="yellow", padding=(0, 4)))


def kv_table(rows: list[tuple[str, str]], title: str = "", style: str = CALC_STYLE) -> Table:
    t = Table(title=title or None, show_header=False, box=None, padding=(0, 2))
    t.add_column(style="bold " + style)
    t.add_column()
    for k, v in rows:
        t.add_row(k, v)
    return t


def show_sections(sections, mode: str) -> None:
    """quick = summary only; detailed = summary + calculation trail. Calculated vs interpretive
    blocks use different colours and labels so the two are never confused."""
    from . import capture
    from .i18n import L
    for s in sections:
        capture.record(s)
        tag = L("CALCULATED", "गणना") if s.kind == "calculation" else L("TRADITIONAL INTERPRETATION", "पारंपरिक व्याख्या")
        style = CALC_STYLE if s.kind == "calculation" else INTERP_STYLE
        body = Text(s.quick)
        if mode == "detailed" and s.detail:
            body.append("\n\n")
            body.append(s.detail, style="dim")
        console.print(Panel(body, title=f"[bold]{s.title}[/]", subtitle=f"[{style}]{tag}[/]",
                            border_style=style, padding=(1, 2)))


def disclaimer(text: str) -> None:
    from .i18n import L
    console.print(Panel(text, border_style="red", title=L("Please note", "कृपया ध्यान दें"), padding=(0, 2)))
