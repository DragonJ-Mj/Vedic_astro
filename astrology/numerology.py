"""Pythagorean numerology (A=1 ... I=9, J=1 ...). Master numbers 11, 22, 33 are kept."""
from __future__ import annotations

from datetime import date

MASTER = {11, 22, 33}
MEANINGS = {
    1: "Leadership, independence, initiative, originality.", 2: "Cooperation, diplomacy, sensitivity, partnership.",
    3: "Creativity, expression, optimism, sociability.", 4: "Discipline, structure, reliability, hard work.",
    5: "Freedom, curiosity, adaptability, change.", 6: "Care, responsibility, harmony, family orientation.",
    7: "Analysis, introspection, spiritual seeking, depth.", 8: "Ambition, authority, material mastery, resilience.",
    9: "Compassion, idealism, completion, humanitarian outlook.",
    11: "Master number: intuition, inspiration, heightened sensitivity.",
    22: "Master number: the master builder - large-scale practical vision.",
    33: "Master number: the master teacher - service and uplifting others.",
}


def reduce(n: int, keep_master: bool = True) -> int:
    while n > 9 and not (keep_master and n in MASTER):
        n = sum(int(c) for c in str(n))
    return n


def letter_value(ch: str) -> int:
    return (ord(ch) - ord("a")) % 9 + 1


def name_number(name: str) -> int:
    return reduce(sum(letter_value(c) for c in name.lower() if "a" <= c <= "z"))


def birth_number(dob: date) -> int:
    return reduce(dob.day)


def destiny_number(dob: date) -> int:
    """Life-path style: reduce day, month and year separately, then add."""
    return reduce(reduce(dob.day) + reduce(dob.month) + reduce(sum(int(c) for c in str(dob.year))))


def personal_year(dob: date, year: int) -> int:
    return reduce(reduce(dob.day) + reduce(dob.month) + reduce(sum(int(c) for c in str(year))), keep_master=False)


def report(name: str, dob: date, year: int | None = None) -> dict:
    year = year or date.today().year
    out = {"Birth number": birth_number(dob), "Destiny number": destiny_number(dob),
           "Name number": name_number(name), f"Personal year ({year})": personal_year(dob, year)}
    return {k: (v, MEANINGS.get(v, "")) for k, v in out.items()}


# ======================================================================
# Extended suite
# ======================================================================
from .numerology_kb import GRID_KB, LO_SHU, NUM_KB, PLANES  # noqa: E402

VOWELS = set("aeiou")
NUM_PLANET = {1: "Sun", 2: "Moon", 3: "Jupiter", 4: "Rahu", 5: "Mercury", 6: "Venus", 7: "Ketu", 8: "Saturn", 9: "Mars", 11: "Moon", 22: "Rahu", 33: "Jupiter"}
FRIEND_MAP = {  # simplified planetary friendships used to judge number harmony
    "Sun": {"Moon", "Mars", "Jupiter"}, "Moon": {"Sun", "Mercury"}, "Mars": {"Sun", "Moon", "Jupiter"}, "Mercury": {"Sun", "Venus", "Rahu"},
    "Jupiter": {"Sun", "Moon", "Mars"}, "Venus": {"Mercury", "Saturn", "Rahu"}, "Saturn": {"Mercury", "Venus", "Rahu"},
    "Rahu": {"Mercury", "Venus", "Saturn"}, "Ketu": {"Mars", "Venus", "Saturn"},
}
ENEMY_MAP = {
    "Sun": {"Venus", "Saturn"}, "Moon": {"Rahu", "Ketu"}, "Mars": {"Mercury", "Rahu"}, "Mercury": {"Moon"}, "Jupiter": {"Mercury", "Venus"},
    "Venus": {"Sun", "Moon"}, "Saturn": {"Sun", "Moon", "Mars"}, "Rahu": {"Sun", "Moon", "Mars"}, "Ketu": {"Sun", "Moon"},
}


def _digits_sum(n: int) -> int:
    return sum(int(c) for c in str(n))


def soul_urge(name: str) -> int:
    return reduce(sum(letter_value(c) for c in name.lower() if c in VOWELS))


def personality_number(name: str) -> int:
    return reduce(sum(letter_value(c) for c in name.lower() if "a" <= c <= "z" and c not in VOWELS))


def expression_number(name: str) -> int:
    return name_number(name)


def maturity_number(dob: date, name: str) -> int:
    return reduce(destiny_number(dob) + expression_number(name))


def personal_month(dob: date, year: int, month: int) -> int:
    return reduce(personal_year(dob, year) + month, keep_master=False)


def personal_day(dob: date, year: int, month: int, day: int) -> int:
    return reduce(personal_month(dob, year, month) + day, keep_master=False)


def pinnacles(dob: date) -> list[dict]:
    m, d, y = reduce(dob.month, False), reduce(dob.day, False), reduce(_digits_sum(dob.year), False)
    p1, p2 = reduce(m + d, True), reduce(d + y, True)
    p3, p4 = reduce(p1 + p2, True), reduce(m + y, True)
    lp = reduce(destiny_number(dob), keep_master=False)
    end1 = 36 - lp
    spans = [(0, end1), (end1 + 1, end1 + 9), (end1 + 10, end1 + 18), (end1 + 19, None)]
    c1, c2 = abs(m - d), abs(d - y)
    c3, c4 = abs(c1 - c2), abs(m - y)
    out = []
    for i, (p, c, (a, b)) in enumerate(zip((p1, p2, p3, p4), (c1, c2, c3, c4), spans), 1):
        out.append(dict(stage=i, pinnacle=p, challenge=c, age_from=a, age_to=b, year_from=dob.year + a, year_to=(dob.year + b) if b is not None else None))
    return out


def lo_shu(dob: date) -> dict:
    digits = [int(c) for c in f"{dob.day:02d}{dob.month:02d}{dob.year}" if c != "0"]
    driver, conductor = birth_number(dob), destiny_number(dob)
    extra = [x for x in (reduce(driver, False), reduce(conductor, False)) if x]
    allv = digits + extra
    counts = {n: allv.count(n) for n in range(1, 10)}
    present = [n for n, c in counts.items() if c]
    missing = [n for n, c in counts.items() if not c]
    repeated = [n for n, c in counts.items() if c >= 3]
    lines = {k: all(counts[n] for n in v[0]) for k, v in PLANES.items()}
    empty = {k: not any(counts[n] for n in v[0]) for k, v in PLANES.items()}
    return dict(counts=counts, missing=missing, repeated=repeated, present=present, lines=lines, empty=empty, driver=driver, conductor=conductor)


def harmony(a: int, b: int) -> tuple[str, str]:
    from core.i18n import L, T
    pa, pb = NUM_PLANET[a], NUM_PLANET[b]
    if reduce(a, False) == reduce(b, False):
        return "same", L("Same ruling number: strong, natural alignment.", "समान स्वामी अंक: प्रबल, स्वाभाविक तालमेल।")
    if pb in FRIEND_MAP.get(pa, set()) or pa in FRIEND_MAP.get(pb, set()):
        return "friendly", T("{a} and {b} are friendly planets: supportive combination.", "{a} और {b} मित्र ग्रह हैं: सहायक संयोग।", a=pa, b=pb)
    if pb in ENEMY_MAP.get(pa, set()) or pa in ENEMY_MAP.get(pb, set()):
        return "tense", T("{a} and {b} are traditionally at odds: some friction.", "{a} और {b} परंपरा से विरोधी हैं: कुछ घर्षण।", a=pa, b=pb)
    return "neutral", T("{a} and {b} are neutral to each other.", "{a} और {b} एक-दूसरे के प्रति सम हैं।", a=pa, b=pb)


def name_variants_report(variants: list[str], dob: date) -> list[dict]:
    lp, bn = destiny_number(dob), birth_number(dob)
    out = []
    for v in variants:
        e = expression_number(v)
        h1, _ = harmony(e, lp)
        h2, _ = harmony(e, bn)
        score = {"same": 3, "friendly": 2, "neutral": 1, "tense": 0}
        out.append(dict(name=v, expression=e, vs_life=h1, vs_birth=h2, score=score[h1] + score[h2]))
    return sorted(out, key=lambda r: -r["score"])
