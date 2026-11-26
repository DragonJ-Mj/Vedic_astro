"""Remembers what the current page displayed so the N key can save it to Notes.

Insights and Sections carry a `rebuild` callable, so a saved item can be regenerated in BOTH
languages later. Tables are saved as plain-text snapshots in the language they were shown in."""
from __future__ import annotations

from dataclasses import dataclass

PAGE: list = []
PAGE_TITLE: str = ""
FOCUS: list | None = None        # when set (card pager), N saves only these items


@dataclass
class Static:
    title: str
    text: str
    lang: str = "en"
    rebuild: object = None


def start(title: str = "") -> None:
    global PAGE_TITLE, FOCUS
    PAGE.clear()
    PAGE_TITLE = title
    FOCUS = None


def record(item) -> None:
    PAGE.append(item)


def set_focus(items) -> None:
    global FOCUS
    FOCUS = items


def current_items() -> list:
    return list(FOCUS) if FOCUS else list(PAGE)
