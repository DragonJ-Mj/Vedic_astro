from __future__ import annotations

from .constants import ASPECTS
from .models import Chart


def aspected_houses(chart: Chart, planet: str) -> list[int]:
    h = chart.planets[planet].house
    return [(h + n - 2) % 12 + 1 for n in ASPECTS[planet]]


def aspects_on_house(chart: Chart, house: int) -> list[str]:
    return [p for p in chart.planets if house in aspected_houses(chart, p) and chart.planets[p].house != house]


def aspects_on_planet(chart: Chart, planet: str) -> list[str]:
    h = chart.planets[planet].house
    return [p for p in chart.planets if p != planet and h in aspected_houses(chart, p)]


def conjunct(chart: Chart, a: str, b: str) -> bool:
    return chart.planets[a].sign == chart.planets[b].sign


def mutual_aspect(chart: Chart, a: str, b: str) -> bool:
    return chart.planets[b].house in aspected_houses(chart, a) and chart.planets[a].house in aspected_houses(chart, b)
