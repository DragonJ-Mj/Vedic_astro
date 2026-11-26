"""Yoga detection. Every result carries the rule used, the planets/houses involved, the
traditional reading and any cancellation, so the user can check it against a text."""
from __future__ import annotations

from dataclasses import dataclass, field

from .aspects import aspects_on_planet, conjunct, mutual_aspect
from .constants import (DEBILITATION, DUSTHANA, EXALTATION, KENDRA, OWN_SIGNS, SIGNS, SIGN_LORDS,
                        TRIKONA)
from core.i18n import L, T
from .models import Chart


@dataclass
class Finding:
    name: str
    present: bool
    planets: list[str] = field(default_factory=list)
    houses: list[int] = field(default_factory=list)
    rule: str = ""
    reading: str = ""
    cancellation: str = ""
    strength: str = ""          # "full" | "partial" | ""

    def summary(self) -> str:
        return f"{'YES' if self.present else 'no '}  {self.name}"


def _kendra_from(chart: Chart, ref_sign: int, planet: str) -> bool:
    return (chart.planets[planet].sign - ref_sign) % 12 in (0, 3, 6, 9)


def gajakesari(chart: Chart) -> Finding:
    ok = _kendra_from(chart, chart.moon.sign, "Jupiter")
    f = Finding("Gajakesari Yoga", ok, ["Jupiter", "Moon"],
                [chart.planets["Jupiter"].house, chart.moon.house],
                L("Jupiter in a kendra (1/4/7/10) from the Moon.", "चंद्रमा से केंद्र (1/4/7/10) में गुरु।"),
                L("Traditionally: good reputation, learning, lasting influence, resilience.", "परंपरा: अच्छी प्रतिष्ठा, विद्या, स्थायी प्रभाव, लचीलापन।"))
    if ok:
        j = chart.planets["Jupiter"]
        if j.dignity == "debilitated" or j.combust:
            f.cancellation = L("Weakened: Jupiter is debilitated/combust, so the results are reduced.", "कमज़ोर: गुरु नीच/अस्त है, इसलिए फल घटते हैं।")
            f.strength = "partial"
        else:
            f.strength = "full"
    return f


def budhaditya(chart: Chart) -> Finding:
    ok = conjunct(chart, "Sun", "Mercury")
    f = Finding("Budhaditya Yoga", ok, ["Sun", "Mercury"], [chart.planets["Sun"].house],
                L("Sun and Mercury in the same sign.", "सूर्य और बुध एक ही राशि में।"),
                L("Traditionally: sharp intellect, communication skill, analytical ability.", "परंपरा: तेज़ बुद्धि, संवाद-कौशल, विश्लेषण-क्षमता।"))
    if ok:
        if chart.planets["Mercury"].combust:
            f.cancellation = (L("Mercury is combust (very close to the Sun); many authorities count the yoga as weak or only partly effective in that case.", "बुध अस्त है (सूर्य के बहुत निकट); कई आचार्य ऐसी स्थिति में योग को कमज़ोर या आंशिक प्रभावी मानते हैं।"))
            f.strength = "partial"
        else:
            f.strength = "full"
    return f


MAHAPURUSHA = {"Mars": "Ruchaka", "Mercury": "Bhadra", "Jupiter": "Hamsa", "Venus": "Malavya", "Saturn": "Shasha"}


def pancha_mahapurusha(chart: Chart) -> list[Finding]:
    out = []
    for planet, yname in MAHAPURUSHA.items():
        p = chart.planets[planet]
        own_or_exalt = p.sign in OWN_SIGNS[planet] or p.sign == EXALTATION[planet]
        in_kendra = p.house in KENDRA
        f = Finding(f"{yname} Yoga (Pancha Mahapurusha)", own_or_exalt and in_kendra, [planet], [p.house],
                    T("{p} in its own/exalted sign AND in a kendra from the Lagna.", "{p} स्वराशि/उच्च राशि में और लग्न से केंद्र में।", p=planet),
                    T("{p}'s significations are strongly expressed in the personality and life path.", "{p} के कारकत्व व्यक्तित्व और जीवन-पथ में प्रबल रूप से व्यक्त होते हैं।", p=planet))
        if f.present and p.combust:
            f.cancellation = T("{p} is combust, which dilutes the yoga.", "{p} अस्त है, जिससे योग कमज़ोर होता है।", p=planet)
            f.strength = "partial"
        elif f.present:
            f.strength = "full"
        out.append(f)
    return out


def vipreet_raj(chart: Chart) -> Finding:
    found = []
    for h in (6, 8, 12):
        lord = chart.house_lord(h)
        if chart.planets[lord].house in DUSTHANA and chart.planets[lord].house != h:
            found.append((h, lord))
    # classical Harsha/Sarala/Vimala: the dusthana lord sits in another dusthana
    ok = bool(found)
    return Finding("Vipreet Raj Yoga", ok, [l for _, l in found], [h for h, _ in found],
                   L("Lord of the 6th, 8th or 12th placed in another dusthana (6/8/12).", "6/8/12 का स्वामी किसी अन्य दुःस्थान (6/8/12) में।"),
                   L("Traditionally: gain after difficulty; reversals turn into advantages.", "परंपरा: कठिनाई के बाद लाभ; उलटफेर फ़ायदे में बदलते हैं।"),
                   L("Weak if the lord is also afflicted by malefics or conjunct a lord of a kendra/trikona.", "कमज़ोर यदि स्वामी पर पाप-प्रभाव हो या केंद्र/त्रिकोण स्वामी से युति हो।")
                   if ok else "", "full" if ok else "")


def raj_yoga(chart: Chart) -> Finding:
    kendra_lords = {chart.house_lord(h) for h in (4, 7, 10)}
    trikona_lords = {chart.house_lord(h) for h in (5, 9)}
    pairs = []
    for k in kendra_lords:
        for t in trikona_lords:
            if k == t:
                continue
            exchange = (chart.planets[k].sign in [s for s in range(12) if SIGN_LORDS[s] == t] and
                        chart.planets[t].sign in [s for s in range(12) if SIGN_LORDS[s] == k])
            if conjunct(chart, k, t) or exchange or mutual_aspect(chart, k, t):
                pairs.append((k, t))
    # a single planet that rules both a kendra and a trikona (Yogakaraka) also gives Raj Yoga
    for p in chart.planets:
        owned = chart.houses_owned(p) if p in OWN_SIGNS else []
        if set(owned) & {4, 7, 10} and set(owned) & {5, 9}:
            pairs.append((p, p))
    ok = bool(pairs)
    return Finding("Raj Yoga", ok, sorted({x for pr in pairs for x in pr}), [],
                   L("A kendra lord (4/7/10) linked with a trikona lord (5/9) by conjunction, sign exchange, mutual aspect, or one planet ruling both (yogakaraka).", "केंद्र स्वामी (4/7/10) का त्रिकोण स्वामी (5/9) से युति, राशि-परिवर्तन, परस्पर दृष्टि, या एक ही ग्रह दोनों का स्वामी (योगकारक)।"),
                   L("Traditionally: authority, recognition, rise in status - especially during the dashas of the planets involved.", "परंपरा: अधिकार, मान्यता, प्रतिष्ठा में वृद्धि - विशेषकर संबंधित ग्रहों की दशाओं में।"),
                   L("Weakened if the planets are debilitated, combust or placed in dusthanas.", "ग्रह नीच, अस्त या दुःस्थान में हों तो कमज़ोर।") if ok else "",
                   "full" if ok else "")


def dhan_yoga(chart: Chart) -> Finding:
    wealth = {chart.house_lord(2), chart.house_lord(11)}
    support = {chart.house_lord(5), chart.house_lord(9)}
    pairs = [(a, b) for a in wealth for b in wealth | support if a != b and conjunct(chart, a, b)]
    ok = bool(pairs)
    return Finding("Dhan Yoga", ok, sorted({x for pr in pairs for x in pr}), [],
                   L("Lords of the 2nd/11th conjunct each other or the lords of the 5th/9th.", "2रे/11वें के स्वामी आपस में या 5वें/9वें के स्वामियों से युति में।"),
                   L("Traditionally: capacity to accumulate wealth and resources.", "परंपरा: धन और साधन जोड़ने की क्षमता।"),
                   L("Weak when these lords are debilitated or in the 6th/8th/12th.", "ये स्वामी नीच हों या 6/8/12 में हों तो कमज़ोर।") if ok else "")


def neecha_bhanga(chart: Chart) -> Finding:
    hits = []
    for p, pos in chart.planets.items():
        if pos.dignity != "debilitated":
            continue
        dispositor = SIGN_LORDS[pos.sign]
        exalt_lord = SIGN_LORDS[EXALTATION[p]]
        reasons = []
        for ref, ref_name in ((chart.lagna_sign, "Lagna"), (chart.moon.sign, "Moon")):
            for who in (dispositor, exalt_lord):
                if _kendra_from(chart, ref, who):
                    reasons.append(T("{w} is in a kendra from the {r}", "{w} {r} से केंद्र में है", w=who, r=ref_name))
        if reasons:
            hits.append((p, "; ".join(sorted(set(reasons)))))
    return Finding("Neecha Bhanga Raj Yoga", bool(hits), [p for p, _ in hits],
                   [chart.planets[p].house for p, _ in hits],
                   L("A debilitated planet whose dispositor or exaltation-lord stands in a kendra from the Lagna or Moon (the most common of several cancellation rules).", "नीच ग्रह जिसका राशि-स्वामी या उच्च-राशि स्वामी लग्न या चंद्र से केंद्र में हो (कई परिहार नियमों में सबसे सामान्य)।"),
                   L("Traditionally: the debility is cancelled and can convert into a rise after early struggle.", "परंपरा: नीचता भंग होती है और शुरुआती संघर्ष के बाद उदय में बदल सकती है।"),
                   "; ".join(f"{p}: {r}" for p, r in hits))


def all_yogas(chart: Chart) -> list[Finding]:
    return ([raj_yoga(chart), dhan_yoga(chart), gajakesari(chart), budhaditya(chart)]
            + pancha_mahapurusha(chart) + [vipreet_raj(chart), neecha_bhanga(chart)])
