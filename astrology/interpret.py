"""Rule-based interpretation (bilingual). Every statement is derived from the calculated chart via
transparent classical rules (house lordship, dignity, aspects, dasha lords). Output is always
labelled as traditional interpretation - it is NOT a calculation and NOT a guarantee."""
from __future__ import annotations

from datetime import datetime, timedelta

from core.i18n import Bi, L, T, hdate, loc, is_hi, HOUSE_NAMES_HI

from . import dasha as dasha_mod
from .aspects import aspects_on_house
from .constants import (BENEFICS, DUSTHANA, HOUSE_NAMES, KENDRA, MALEFICS, NAKSHATRAS, PLANETS, SIGNS, SIGN_LORDS, TRIKONA)
from .divisional import navamsa_chart, vargottama
from .models import Chart, Section
from .rebuild import rebuildable
from .yoga import dhan_yoga

LAGNA_TRAITS = [
    "energetic, direct, pioneering; acts first and refines later",
    "steady, sensual, practical; values security and comfort",
    "curious, verbal, adaptable; thrives on information and variety",
    "protective, emotional, nurturing; strongly tied to home and memory",
    "confident, warm, dignified; seeks recognition and creative expression",
    "analytical, service-minded, detail-oriented; improves whatever it touches",
    "diplomatic, balanced, aesthetic; seeks harmony and fairness",
    "intense, private, resourceful; investigates beneath the surface",
    "optimistic, philosophical, freedom-loving; seeks meaning and growth",
    "disciplined, ambitious, patient; builds slowly toward lasting status",
    "independent, humanitarian, unconventional; thinks in systems and ideals",
    "imaginative, compassionate, intuitive; absorbs the mood of surroundings",
]
MOON_TRAITS = [
    "quick emotional reactions, courage under stress", "emotional steadiness, need for comfort and routine",
    "restless, curious mind that processes feelings by talking", "deep sensitivity, strong attachment to family",
    "pride and warmth, a need to feel valued", "careful, self-critical mind that seeks order",
    "needs harmony; dislikes conflict, weighs every side", "intense feelings kept private, strong willpower",
    "optimistic, needs freedom and a larger purpose", "reserved, responsible, emotionally self-controlled",
    "detached, idealistic, needs space to think", "empathic, dreamy, easily affected by atmosphere",
]
KARAKA = {
    "Sun": "authority, vitality, father, government", "Moon": "mind, mother, emotional well-being",
    "Mars": "energy, courage, property, siblings", "Mercury": "intellect, speech, trade, skills",
    "Jupiter": "wisdom, wealth, teachers, children, fortune", "Venus": "relationships, comfort, arts, marriage",
    "Saturn": "discipline, work, longevity, delays", "Rahu": "ambition, foreign, unconventional paths",
    "Ketu": "detachment, spirituality, research",
}

LAGNA_TRAITS = Bi(LAGNA_TRAITS, "LAGNA_TRAITS")
MOON_TRAITS = Bi(MOON_TRAITS, "MOON_TRAITS")
KARAKA = Bi(KARAKA, "KARAKA")

_FOCUS = {
    "career": ("Career prospects", [10, 6, 2, 11], ["Sun", "Saturn", "Mercury"], "The 10th house shows profession and status, the 6th service and daily work, the 2nd/11th income."),
    "job_gov": ("Government / institutional work", [10, 6, 1], ["Sun", "Saturn", "Mars"], "Sun and the 10th house indicate ease with authority, rank and institutions."),
    "job_private": ("Private-sector jobs", [6, 10, 11], ["Mercury", "Saturn", "Venus"], "The 6th house governs employment; Mercury and Saturn show skills and sustained effort."),
    "business": ("Business & entrepreneurship", [7, 10, 11, 3], ["Mercury", "Mars", "Venus"], "The 7th shows trade and partnerships, the 3rd initiative, the 10th/11th results and gains."),
    "finance": ("Financial stability", [2, 11, 8, 12], ["Jupiter", "Venus"], "The 2nd is savings, the 11th gains, the 8th sudden changes and the 12th expenses."),
    "education": ("Education & higher studies", [4, 5, 9, 2], ["Mercury", "Jupiter"], "The 4th shows foundational schooling, the 5th intellect, the 9th higher learning."),
    "foreign": ("Foreign opportunities", [9, 12, 7, 3], ["Rahu", "Saturn"], "The 9th and 12th houses, Rahu and watery/movable signs are classical indicators of life abroad."),
    "growth": ("Professional growth", [10, 11, 3, 5], ["Sun", "Jupiter", "Saturn"], "The 10th/11th show rise and recognition; the 3rd and 5th show initiative and skill."),
    "health": ("Constitution & vitality", [1, 6, 8, 12], ["Sun", "Moon", "Saturn", "Mars"], "The 1st house and Sun show vitality; the 6th/8th/12th are the traditional houses of strain and recovery."),
    "marriage": ("Marriage & partnership", [7, 2, 5, 11], ["Venus", "Jupiter"], "The 7th house is the spouse and partnerships; Venus and Jupiter are the classical significators."),
}
FOCUS = Bi(_FOCUS, "FOCUS")


def ordinal(n: int) -> str:
    from core.i18n import ordinal_en
    return f"भाव {n}" if is_hi() else ordinal_en(n)


def _hn(h: int, short: bool = False) -> str:
    n = HOUSE_NAMES_HI[h] if is_hi() else HOUSE_NAMES[h]
    return n.split(" (")[0] if short else n


def caveat(chart: Chart) -> str:
    if chart.birth.time_accuracy == "unknown":
        return L("⚠ Birth time is unknown: the Lagna, houses and dasha timing below are NOT reliable (noon was used only as a placeholder). Planet signs are still approximately right; the Moon can be off by up to ±3°.",
                 "⚠ जन्म समय अज्ञात है: नीचे लग्न, भाव और दशा का समय विश्वसनीय नहीं हैं (दोपहर केवल अस्थायी मान है)। ग्रहों की राशियाँ लगभग सही हैं; चंद्रमा ±3° तक भिन्न हो सकता है।")
    if chart.birth.time_accuracy == "approximate":
        return L("Note: birth time is approximate; the Lagna may shift by a sign if the time is off by more than ~1-2 hours, and house-based readings would change with it.",
                 "ध्यान दें: जन्म समय अनुमानित है; समय 1-2 घंटे से अधिक गलत हो तो लग्न एक राशि बदल सकता है और भाव-आधारित फल भी बदलेंगे।")
    return ""


def sign_name(i: int) -> str:
    return SIGNS[i][2] if is_hi() else SIGNS[i][0]


def planet_score(chart: Chart, planet: str) -> int:
    """Simple transparent strength indicator (NOT Shadbala): dignity + house + combust."""
    pos = chart.planets[planet]
    s = {"exalted": 2, "own": 2, "friend": 1, "neutral": 0, "enemy": -1, "debilitated": -2, "-": 0}[pos.dignity]
    s += 1 if pos.house in KENDRA | TRIKONA else (-1 if pos.house in DUSTHANA else 0)
    s -= 1 if pos.combust else 0
    return s


def strength_label(score: int) -> str:
    return "strong" if score >= 2 else "moderate" if score >= 0 else "challenged"


def house_report(chart: Chart, h: int) -> dict:
    sign, lord = chart.house_sign(h), chart.house_lord(h)
    lp = chart.planets[lord]
    occ = chart.in_house(h)
    asp = aspects_on_house(chart, h)
    score = 0
    score += 1 if lp.house in KENDRA | TRIKONA else (-1 if lp.house in DUSTHANA and h not in DUSTHANA else 0)
    score += {"exalted": 1, "own": 1, "debilitated": -1}.get(lp.dignity, 0)
    score += sum(0.5 for p in occ + asp if p in BENEFICS) - sum(0.5 for p in occ + asp if p in MALEFICS and h not in {3, 6, 10, 11})
    label = "supported" if score >= 1 else "mixed" if score > -1 else "needs care"
    none = L("none", "कोई नहीं")
    text = T("{h_o} house {s} - {n}. Lord {l} sits in the {x_o} house ({ls}, {d}{c}). Occupants: {o}. Aspects received from: {a}. Indicator: {lab}.",
             "भाव {h} {s} - {n}। स्वामी {l} भाव {x} में है ({ls}, {d}{c})। उपस्थित ग्रह: {o}। प्राप्त दृष्टियाँ: {a}। संकेतक: {lab}।",
             h=h, s=SIGNS[sign][0], n=_hn(h), l=lord, x=lp.house, ls=SIGNS[lp.sign][0], d=lp.dignity,
             c=(", " + L("combust", "अस्त")) if lp.combust else "", o=", ".join(map(loc, occ)) or none, a=", ".join(map(loc, asp)) or none, lab=label)
    return {"house": h, "sign": sign, "lord": lord, "label": label, "score": score, "text": text}


def planet_line(chart: Chart, p: str) -> str:
    pos = chart.planets[p]
    extra = [loc(pos.dignity)] if pos.dignity != "-" else []
    if pos.retrograde and p not in ("Rahu", "Ketu"):
        extra.append(L("retrograde", "वक्री"))
    if pos.combust:
        extra.append(L("combust", "अस्त"))
    return T("{p} ({k}): {s}, {h_o} house, {e}; owns houses {o}; strength {st}.", "{p} ({k}): {s}, भाव {h}, {e}; स्वामी भाव {o}; बल {st}।",
             p=p, k=KARAKA[p], s=SIGNS[pos.sign][0], h=pos.house, e=", ".join(extra) or L("neutral", "सम"), o=", ".join(map(str, chart.houses_owned(p))) or "-", st=strength_label(planet_score(chart, p)))


def focus_section(chart: Chart, title: str, houses: list, karakas: list, intro: str) -> Section:
    reps = [house_report(chart, h) for h in houses]
    quick = T("{i} Houses: {hs}. Significators: {ks}.", "{i} भाव: {hs}। कारक: {ks}।", i=intro,
              hs="; ".join(T("{h_o} {l}", "भाव {h} {l}", h=r["house"], l=r["label"]) for r in reps),
              ks="; ".join(f"{loc(k)} {loc(strength_label(planet_score(chart, k)))}" for k in karakas))
    detail = "\n".join(r["text"] for r in reps) + "\n" + "\n".join(planet_line(chart, k) for k in karakas)
    return Section(title, quick, detail)


@rebuildable
def career_sections(chart: Chart, key: str) -> list:
    title, houses, karakas, intro = FOCUS[key]
    out = [focus_section(chart, title, houses, karakas, intro)]
    if key == "foreign":
        hits = [p for p in ("Rahu", "Ketu", "Saturn", "Jupiter") if chart.planets[p].house in (9, 12, 7)]
        out.append(Section(L("Travel/abroad markers", "विदेश/यात्रा संकेत"), T("Planets in 7/9/12: {x}.", "7/9/12 भाव में ग्रह: {x}।", x=", ".join(map(loc, hits)) or L("none", "कोई नहीं")),
                           L("Traditional: Rahu/Saturn in 9/12 and dashas of the 9th/12th lords commonly accompany foreign residence.", "परंपरा: 9/12 में राहु/शनि और 9वें/12वें स्वामी की दशाएँ प्रायः विदेश-वास के साथ आती हैं।")))
    if key == "finance":
        y = dhan_yoga(chart)
        out.append(Section(L("Wealth combination check", "धन योग जाँच"), T("Dhan Yoga: {x}.", "धन योग: {x}।", x=L("present", "उपस्थित") if y.present else L("not found", "नहीं मिला")), y.rule, "calculation"))
    return out


@rebuildable
def dasha_career_section(chart: Chart, now: datetime | None = None) -> Section:
    cur = dasha_mod.current_periods(chart, now)
    if len(cur) < 2:
        return Section(L("Career & dasha", "करियर और दशा"), L("Running period could not be determined.", "चल रही दशा निर्धारित नहीं हो सकी।"))
    md, ad = cur[0].lord, cur[1].lord
    key_houses = {10, 2, 11, 6}
    parts, heads = [], []
    for p in (md, ad):
        owned = sorted(set(chart.houses_owned(p)) & key_houses)
        in_h = chart.planets[p].house in key_houses
        owns = T("owns house {o}", "भाव {o} का स्वामी", o="/".join(map(str, owned))) if owned else L("owns no career house", "कोई करियर भाव नहीं")
        heads.append(f"{loc(p)}: {owns}")
        parts.append(T("{p}: {o}; placed in {h_o} ({k}); strength {s}", "{p}: {o}; भाव {h} में ({k}); बल {s}", p=p, o=owns, h=chart.planets[p].house,
                       k=L("career house", "करियर भाव") if in_h else L("non-career house", "गैर-करियर भाव"), s=strength_label(planet_score(chart, p))))
    return Section(L("Career-related dasha", "करियर से जुड़ी दशा"), T("Running {a}-{b} (until {e}). {x} / {y}.", "चल रही {a}-{b} ({e} तक)। {x} / {y}।", a=md, b=ad, e=hdate(f"{cur[1].end:%d %b %Y}"), x=heads[0], y=heads[1]),
                   "\n".join(parts) + "\n" + T("Current period: {a} -> {b} -> {c}", "वर्तमान काल: {a} -> {b} -> {c}", a=cur[0].label, b=cur[1].label, c=cur[-1].label))


@rebuildable
def general_sections(chart: Chart) -> list:
    lagna, moon = chart.lagna_sign, chart.moon
    lord = SIGN_LORDS[lagna]
    lp = chart.planets[lord]
    nm = NAKSHATRAS[moon.nakshatra][1] if is_hi() else NAKSHATRAS[moon.nakshatra][0]
    out = [Section(L("Personality (Lagna)", "व्यक्तित्व (लग्न)"), T("{s} Lagna: {t}.", "{s} लग्न: {t}।", s=sign_name(lagna), t=LAGNA_TRAITS[lagna]),
                   T("Lagna lord {l} is in the {h_o} house ({s}, {d}); strength {st}. Planets in the 1st: {o}.", "लग्नेश {l} भाव {h} में है ({s}, {d}); बल {st}। प्रथम भाव में ग्रह: {o}।",
                     l=lord, h=lp.house, s=SIGNS[lp.sign][0], d=lp.dignity, st=strength_label(planet_score(chart, lord)), o=", ".join(map(loc, chart.in_house(1))) or L("none", "कोई नहीं"))),
           Section(L("Mind & emotions (Moon)", "मन और भावनाएँ (चंद्र)"), T("{s} Moon in {n}: {t}.", "{s} में चंद्र, {n} नक्षत्र: {t}।", s=sign_name(moon.sign), n=nm, t=MOON_TRAITS[moon.sign]),
                   planet_line(chart, "Moon") + T(" Nakshatra pada {p}.", " नक्षत्र पद {p}।", p=moon.pada))]
    scores = {p: planet_score(chart, p) for p in PLANETS if p not in ("Rahu", "Ketu")}
    strong = [p for p, s in scores.items() if s >= 2]
    weak = [p for p, s in scores.items() if s <= -1]
    out.append(Section(L("Strengths & challenges", "शक्तियाँ और चुनौतियाँ"), T("Stronger planets: {a}. Planets needing care: {b}.", "अधिक मजबूत ग्रह: {a}। ध्यान चाहने वाले ग्रह: {b}।",
                       a=", ".join(map(loc, strong)) or L("none stand out", "कोई विशेष नहीं"), b=", ".join(map(loc, weak)) or L("none stand out", "कोई विशेष नहीं")), "\n".join(planet_line(chart, p) for p in PLANETS)))
    key_houses = {h: house_report(chart, h) for h in (1, 5, 9, 10)}
    top = max(key_houses.values(), key=lambda r: r["score"])
    out.append(Section(L("Life direction", "जीवन की दिशा"), T("The best-supported of the 1st/5th/9th/10th is the {h_o} house ({n}). Rahu in house {r} / Ketu in house {k} marks the growth/release axis.",
                       "1/5/9/10 में सबसे अधिक सहायक भाव {h} ({n}) है। राहु भाव {r} / केतु भाव {k} विकास/मुक्ति की धुरी है।", h=top["house"], n=_hn(top["house"], True), r=chart.planets["Rahu"].house, k=chart.planets["Ketu"].house),
                       "\n".join(r["text"] for r in key_houses.values())))
    out.append(period_overview(chart))
    vg = vargottama(chart)
    out.append(Section(L("Navamsa note", "नवांश टिप्पणी"), T("Vargottama (same sign in D1 and D9): {x}.", "वर्गोत्तम (D1 और D9 में एक राशि): {x}।", x=", ".join(map(loc, vg)) or L("none", "कोई नहीं")),
                       L("Vargottama planets are traditionally considered to give stronger, more reliable results.", "वर्गोत्तम ग्रह परंपरा से अधिक मजबूत और भरोसेमंद फल देने वाले माने जाते हैं।")))
    return out


def period_overview(chart: Chart) -> Section:
    tl = dasha_mod.timeline(chart)
    now = dasha_mod.utcnow()
    rows, quick = [], []
    for p in tl:
        s = planet_score(chart, p.lord)
        tag = "favourable" if s >= 2 else "mixed" if s >= 0 else "demanding"
        mark = L(" <- running", " <- चल रही") if p.contains(now) else ""
        rows.append(T("{l} {a}-{b}: {t} (lord strength {s}){m}", "{l} {a}-{b}: {t} (स्वामी बल {s}){m}", l=p.lord, a=f"{p.start:%Y}", b=f"{p.end:%Y}", t=tag, s=f"{s:+d}", m=mark))
        if p.end > now and len(quick) < 3:
            quick.append(f"{loc(p.lord)} {p.start:%Y}-{p.end:%Y} ({loc(tag)})")
    return Section(L("Favourable & challenging periods", "अनुकूल और चुनौतीपूर्ण काल"), T("Now/next mahadashas: {x}.", "अभी/अगली महादशाएँ: {x}।", x="; ".join(quick)), "\n".join(rows))


@rebuildable
def marriage_sections(chart: Chart, key: str) -> list:
    if key == "house7":
        t, hs, ks, intro = FOCUS["marriage"]
        return [focus_section(chart, t, hs, ks, intro)]
    if key == "venus_jupiter":
        v, j = chart.planets["Venus"], chart.planets["Jupiter"]
        return [Section(L("Venus & Jupiter", "शुक्र और गुरु"), T("Venus: {a} ({b}, {c_o} house). Jupiter: {d} ({e}, {f_o} house).", "शुक्र: {a} ({b}, भाव {c})। गुरु: {d} ({e}, भाव {f})।",
                        a=SIGNS[v.sign][0], b=v.dignity, c=v.house, d=SIGNS[j.sign][0], e=j.dignity, f=j.house), planet_line(chart, "Venus") + "\n" + planet_line(chart, "Jupiter"))]
    if key == "navamsa":
        lag9, d9 = navamsa_chart(chart)
        seventh = (lag9 + 6) % 12
        occ = [p for p, s in d9.items() if s == seventh]
        return [Section(L("Navamsa (D9) reading", "नवांश (D9) फल"), T("D9 Lagna {a}; D9 7th house is {b} (lord {c}); Venus in D9: {d}.", "D9 लग्न {a}; D9 सप्तम भाव {b} (स्वामी {c}); D9 में शुक्र: {d}।",
                        a=SIGNS[lag9][0], b=SIGNS[seventh][0], c=SIGN_LORDS[seventh], d=SIGNS[d9["Venus"]][0]),
                        T("Planets in D9 7th: {x}. D9 is read as the 'inner strength' of the marriage promise.", "D9 सप्तम में ग्रह: {x}। D9 को विवाह-वचन की 'भीतरी शक्ति' माना जाता है।", x=", ".join(map(loc, occ)) or L("none", "कोई नहीं")))]
    if key == "timing":
        wins = marriage_windows(chart)
        return [Section(L("Traditional marriage-timing windows", "विवाह के पारंपरिक समय-अवसर"), "; ".join(wins[:4]) if wins else L("No clear window in the next 15 years by this rule.", "इस नियम से अगले 15 वर्षों में कोई स्पष्ट अवसर नहीं।"),
                        L("Rule: periods where both Mahadasha and Antardasha lords are marriage significators (7th lord, 2nd lord, Venus, Jupiter, 7th occupants).", "नियम: वे काल जहाँ महादशा और अंतर्दशा दोनों के स्वामी विवाह कारक हों (सप्तमेश, द्वितीयेश, शुक्र, गुरु, सप्तम के ग्रह)।") + "\n" + "\n".join(wins))]
    return []


def marriage_windows(chart: Chart, years: int = 15) -> list:
    sig = {chart.house_lord(7), chart.house_lord(2), "Venus", "Jupiter", *chart.in_house(7)}
    now = dasha_mod.utcnow()
    out = []
    for md in dasha_mod.timeline(chart):
        if md.end < now or md.start > now + timedelta(days=365.25 * years) or md.lord not in sig:
            continue
        for ad in dasha_mod.sub_periods(md):
            if ad.lord in sig and ad.end > now and ad.start < now + timedelta(days=365.25 * years):
                out.append(hdate(f"{ad.label}: {max(ad.start, now):%b %Y} - {ad.end:%b %Y}"))
    return out
