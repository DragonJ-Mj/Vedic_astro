"""Ashtakoota (Guna Milan), 36 points. Groom/bride roles matter for some koots.

Simplified tables (marked below) are documented in README 'Known limitations'.
"""
from __future__ import annotations

from dataclasses import dataclass

from .constants import ENEMIES, FRIENDS, NAKSHATRAS, SIGN_LORDS, SIGNS
from .models import Chart

VARNA = {3: 4, 7: 4, 11: 4, 0: 3, 4: 3, 8: 3, 1: 2, 5: 2, 9: 2, 2: 1, 6: 1, 10: 1}  # sign -> rank
VARNA_NAME = {4: "Brahmin", 3: "Kshatriya", 2: "Vaishya", 1: "Shudra"}

# sign -> vashya group (Sagittarius & Capricorn are split by degree)
def vashya_group(sign: int, deg: float) -> str:
    if sign in (0, 1):
        return "Chatushpada"
    if sign == 8:
        return "Manava" if deg < 15 else "Chatushpada"
    if sign == 9:
        return "Chatushpada" if deg < 15 else "Jalachara"
    if sign in (2, 5, 6, 10):
        return "Manava"
    if sign in (3, 11):
        return "Jalachara"
    return "Vanachara" if sign == 4 else "Keeta"

YONI = ["Horse", "Elephant", "Sheep", "Serpent", "Serpent", "Dog", "Cat", "Sheep", "Cat", "Rat",
        "Rat", "Cow", "Buffalo", "Tiger", "Buffalo", "Tiger", "Deer", "Deer", "Dog", "Monkey",
        "Mongoose", "Monkey", "Lion", "Horse", "Lion", "Cow", "Elephant"]
YONI_ENEMIES = [{"Cow", "Tiger"}, {"Elephant", "Lion"}, {"Horse", "Buffalo"}, {"Dog", "Deer"},
                {"Serpent", "Mongoose"}, {"Monkey", "Sheep"}, {"Cat", "Rat"}]

GANA = {}
for _i in (0, 4, 6, 7, 12, 14, 16, 21, 26):
    GANA[_i] = "Deva"
for _i in (1, 3, 5, 10, 11, 19, 20, 24, 25):
    GANA[_i] = "Manushya"
for _i in (2, 8, 9, 13, 15, 17, 18, 22, 23):
    GANA[_i] = "Rakshasa"
GANA_SCORE = {("Deva", "Deva"): 6, ("Manushya", "Manushya"): 6, ("Rakshasa", "Rakshasa"): 6,
              ("Deva", "Manushya"): 6, ("Manushya", "Deva"): 5, ("Deva", "Rakshasa"): 1,
              ("Rakshasa", "Deva"): 0, ("Manushya", "Rakshasa"): 0, ("Rakshasa", "Manushya"): 0}

def nadi(nak: int) -> str:
    return ["Adi", "Madhya", "Antya"][{0: 0, 5: 0, 1: 1, 4: 1, 2: 2, 3: 2}[nak % 6]]


def _relation(a: str, b: str) -> int:
    """+1 friend/same, 0 neutral, -1 enemy (a's view of b)."""
    if a == b or b in FRIENDS.get(a, set()):
        return 1
    return -1 if b in ENEMIES.get(a, set()) else 0


@dataclass
class Koot:
    name: str
    score: float
    maximum: float
    note: str


def ashtakoota(groom: Chart, bride: Chart) -> list[Koot]:
    gm, bm = groom.moon, bride.moon
    g_nak, b_nak = gm.nakshatra, bm.nakshatra
    koots: list[Koot] = []

    gv, bv = VARNA[gm.sign], VARNA[bm.sign]
    koots.append(Koot("Varna", 1 if gv >= bv else 0, 1, f"Groom {VARNA_NAME[gv]} / Bride {VARNA_NAME[bv]}"))

    gg, bg = vashya_group(gm.sign, gm.deg_in_sign), vashya_group(bm.sign, bm.deg_in_sign)
    friendly = {frozenset({"Manava", "Chatushpada"}), frozenset({"Manava", "Jalachara"}),
                frozenset({"Chatushpada", "Jalachara"})}
    vs = 2 if gg == bg else (1 if frozenset({gg, bg}) in friendly else 0)
    koots.append(Koot("Vashya", vs, 2, f"{gg} / {bg} (simplified scoring)"))

    def tara_ok(frm: int, to: int) -> bool:
        return ((to - frm) % 27 + 1) % 9 not in (3, 5, 7)
    t = 3.0 if tara_ok(b_nak, g_nak) and tara_ok(g_nak, b_nak) else (1.5 if tara_ok(b_nak, g_nak) or tara_ok(g_nak, b_nak) else 0.0)
    koots.append(Koot("Tara", t, 3, f"{NAKSHATRAS[g_nak][0]} / {NAKSHATRAS[b_nak][0]}"))

    ga, ba = YONI[g_nak], YONI[b_nak]
    ys = 4 if ga == ba else (0 if {ga, ba} in YONI_ENEMIES else 2)
    koots.append(Koot("Yoni", ys, 4, f"{ga} / {ba} (simplified: same 4, enemy 0, else 2)"))

    gl, bl = SIGN_LORDS[gm.sign], SIGN_LORDS[bm.sign]
    r = (_relation(gl, bl), _relation(bl, gl))
    table = {(1, 1): 5, (1, 0): 4, (0, 1): 4, (0, 0): 3, (1, -1): 1, (-1, 1): 1, (0, -1): 0.5, (-1, 0): 0.5, (-1, -1): 0}
    koots.append(Koot("Graha Maitri", table[r], 5, f"Moon-sign lords {gl} / {bl}"))

    gn, bn = GANA[g_nak], GANA[b_nak]
    koots.append(Koot("Gana", GANA_SCORE[(gn, bn)], 6, f"{gn} / {bn}"))

    dist = (bm.sign - gm.sign) % 12 + 1
    bad = dist in (2, 12, 5, 9, 6, 8)      # 2/12, 5/9 and 6/8 axes are the bhakoot doshas
    koots.append(Koot("Bhakoot", 0 if bad else 7, 7,
                      f"{SIGNS[gm.sign][0]} / {SIGNS[bm.sign][0]} (moon signs {dist} apart: "
                      f"{'dosha' if bad else 'no dosha'})"))

    gd, bd = nadi(g_nak), nadi(b_nak)
    koots.append(Koot("Nadi", 0 if gd == bd else 8, 8, f"{gd} / {bd}" + (" (same nadi - dosha)" if gd == bd else "")))
    return koots


def verdict(total: float) -> str:
    if total >= 32:
        return "Excellent match"
    if total >= 25:
        return "Very good match"
    if total >= 18:
        return "Acceptable match (18+ is the traditional minimum)"
    return "Below the traditional minimum of 18 - needs careful consideration"
