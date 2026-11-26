from __future__ import annotations

from .models import Chart


def navamsa_sign(lon: float) -> int:
    """D9: each sign is cut into nine 3°20' parts; counting is continuous from Aries."""
    return int((lon % 360) // (30 / 9)) % 12


def navamsa_chart(chart: Chart) -> tuple[int, dict[str, int]]:
    return navamsa_sign(chart.lagna_lon), {p: navamsa_sign(pos.longitude) for p, pos in chart.planets.items()}


def vargottama(chart: Chart) -> list[str]:
    _, d9 = navamsa_chart(chart)
    return [p for p, pos in chart.planets.items() if pos.sign == d9[p]]


def bhava_chalit(chart: Chart) -> dict[str, int]:
    """Equal-house bhava chalit: each house spans lagna-degree +/- 15 degrees around its mid-point."""
    return {p: int(((pos.longitude - chart.lagna_lon + 15) % 360) // 30) + 1 for p, pos in chart.planets.items()}
