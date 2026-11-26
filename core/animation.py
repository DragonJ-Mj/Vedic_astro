"""Animated start-up screen built from terminal frames (Rich Live) - no images, no browser."""
from __future__ import annotations

import random
import time

from rich.align import Align
from rich.console import Group
from rich.live import Live
from rich.panel import Panel
from rich.text import Text

import config
from astrology.constants import SIGN_SYMBOLS
from .terminal_ui import console

try:
    import pyfiglet
except ImportError:  # pragma: no cover
    pyfiglet = None

LOGO_FALLBACK = "VEDIC ASTRA"


def logo_text() -> str:
    if pyfiglet:
        return pyfiglet.figlet_format("VEDIC ASTRA", font="standard").rstrip()
    return LOGO_FALLBACK


def _stars(width: int, rows: int, rnd: random.Random) -> Text:
    t = Text()
    for _ in range(rows):
        line = "".join(rnd.choice(" " * 9 + "✦✧·.*") for _ in range(width))
        t.append(line + "\n", style="grey62")
    return t


def _zodiac_ring(step: int) -> Text:
    t = Text(justify="center")
    for i, ch in enumerate(SIGN_SYMBOLS):
        t.append(f" {ch} ", style="bold yellow reverse" if i == step % 12 else "yellow")
    return t


def static_logo() -> None:
    console.print(Align.center(Text(logo_text(), style="bold yellow")))
    console.print(Align.center(Text("☸ THE INDIAN ASTROLOGY ENGINE ☸", style="bold")))
    console.print(Align.center(Text("ॐ नमः शिवाय", style="bold magenta")))


def play_intro(fast: bool = False) -> None:
    if fast or not console.is_terminal:
        static_logo()
        console.print(Align.center(f"v{config.VERSION}"))
        return
    rnd = random.Random()
    width = min(console.width, 80)
    frames = 36
    with Live(console=console, refresh_per_second=15, transient=True) as live:
        for f in range(frames):
            pct = int((f + 1) / frames * 100)
            bar = "█" * (pct * 24 // 100) + "░" * (24 - pct * 24 // 100)
            live.update(Group(
                Align.center(_stars(width, 3, rnd)),
                Align.center(_zodiac_ring(f)),
                Align.center(Text(logo_text(), style="bold yellow")),
                Align.center(Text("VEDIC WISDOM • COSMIC CALCULATIONS • PERSONAL INSIGHTS", style="bold")),
                Align.center(Text(f"Initializing Cosmic Engine...  [{bar}] {pct}%", style="cyan")),
                Align.center(_stars(width, 2, rnd))))
            time.sleep(0.07)
    static_logo()
    console.print(Align.center(Panel(f"Welcome to {config.APP_NAME}  •  v{config.VERSION}", border_style="yellow")))
