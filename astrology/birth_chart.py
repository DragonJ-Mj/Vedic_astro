"""Plain-text renderers for the North Indian (diamond) and South Indian (grid) charts."""
from __future__ import annotations

from .constants import PLANET_INFO, SIGNS
from .models import Chart

W, H = 57, 29
# (centre x, centre y) of each house's text area in the North-Indian diamond
NORTH_CENTRES = {1: (28, 7), 2: (14, 2), 3: (5, 7), 4: (14, 14), 5: (5, 21), 6: (14, 26),
                 7: (28, 21), 8: (42, 26), 9: (52, 21), 10: (42, 14), 11: (52, 7), 12: (42, 2)}


def abbr(planet: str, chart: Chart | None = None) -> str:
    a = PLANET_INFO[planet][2]
    if chart and chart.planets[planet].retrograde and planet not in ("Rahu", "Ketu"):
        a += "ᴿ"
    return a


def _frame() -> list[list[str]]:
    g = [[" "] * W for _ in range(H)]
    for x in range(W):
        g[0][x] = g[H - 1][x] = "─"
    for y in range(H):
        g[y][0] = g[y][W - 1] = "│"
    for ch, (x, y) in zip("┌┐└┘", [(0, 0), (W - 1, 0), (0, H - 1), (W - 1, H - 1)]):
        g[y][x] = ch
    for y in range(1, H - 1):                       # corner-to-corner diagonals
        for x, ch in ((2 * y, "╲"), (W - 1 - 2 * y, "╱")):
            if 0 < x < W - 1:
                g[y][x] = ch
    for y in range(1, H - 1):                       # inner diamond
        if y <= 14:
            xs = [(28 + 2 * y, "╲"), (28 - 2 * y, "╱")]
        else:
            xs = [(56 - 2 * (y - 14), "╱"), (2 * (y - 14), "╲")]
        for x, ch in xs:
            if 0 < x < W - 1:
                g[y][x] = "╳" if g[y][x] in "╲╱" and g[y][x] != ch else ch
    return g


def _put(g, cx, cy, lines):
    top = cy - len(lines) // 2
    for i, text in enumerate(lines):
        y = top + i
        x0 = max(1, cx - len(text) // 2)
        for j, ch in enumerate(text):
            if 0 < x0 + j < W - 1 and 0 < y < H - 1:
                g[y][x0 + j] = ch


def north_indian(sign_by_house: dict[int, int], planets_by_house: dict[int, list[str]], title: str = "") -> str:
    g = _frame()
    for h, (cx, cy) in NORTH_CENTRES.items():
        items = planets_by_house.get(h, [])
        rows = [" ".join(items[i:i + 2]) for i in range(0, len(items), 2)]
        _put(g, cx, cy, [str(sign_by_house[h] + 1)] + rows if rows else [str(sign_by_house[h] + 1)])
    body = "\n".join("".join(r) for r in g)
    return (title + "\n" if title else "") + body


def north_from_chart(chart: Chart, house_map: dict[str, int] | None = None) -> str:
    planets = {h: [] for h in range(1, 13)}
    for p, pos in chart.planets.items():
        planets[(house_map or {}).get(p, pos.house)].append(abbr(p, chart))
    planets[1].insert(0, "Asc")
    return north_indian({h: chart.house_sign(h) for h in range(1, 13)}, planets)


def north_from_signs(lagna_sign: int, sign_of: dict[str, int]) -> str:
    """Used for the Navamsa (D9) chart."""
    planets = {h: [] for h in range(1, 13)}
    for p, s in sign_of.items():
        planets[(s - lagna_sign) % 12 + 1].append(abbr(p))
    planets[1].insert(0, "Asc")
    return north_indian({h: (lagna_sign + h - 1) % 12 for h in range(1, 13)}, planets)


SOUTH_LAYOUT = [[11, 0, 1, 2], [10, None, None, 3], [9, None, None, 4], [8, 7, 6, 5]]   # sign index per cell


def south_indian(lagna_sign: int, sign_of: dict[str, int], chart: Chart | None = None) -> str:
    cell_w, cell_h = 14, 5
    by_sign: dict[int, list[str]] = {i: [] for i in range(12)}
    for p, s in sign_of.items():
        by_sign[s].append(abbr(p, chart))
    by_sign[lagna_sign].insert(0, "Asc")
    rows = []
    sep = "├" + "┼".join(["─" * cell_w] * 4) + "┤"
    rows.append("┌" + "┬".join(["─" * cell_w] * 4) + "┐")
    for r, row in enumerate(SOUTH_LAYOUT):
        lines = [[] for _ in range(cell_h)]
        for sign in row:
            if sign is None:
                for i in range(cell_h):
                    lines[i].append(" " * cell_w)
                continue
            items = by_sign[sign]
            texts = [f"{SIGNS[sign][0][:3]} {sign + 1}"] + [" ".join(items[i:i + 3]) for i in range(0, len(items), 3)]
            texts += [""] * (cell_h - len(texts))
            for i in range(cell_h):
                lines[i].append(texts[i][:cell_w].ljust(cell_w))
        for ln in lines:
            rows.append("│" + "│".join(ln) + "│")
        rows.append(sep if r < 3 else "└" + "┴".join(["─" * cell_w] * 4) + "┘")
    return "\n".join(rows)
