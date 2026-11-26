"""Dosha checks with the usual exceptions. Nothing is declared from a single bare condition."""
from __future__ import annotations

from .aspects import aspects_on_planet, conjunct
from core.i18n import L, T
from .models import Chart
from .yoga import Finding

MANGAL_HOUSES = {1, 2, 4, 7, 8, 12}


def mangal_dosha(chart: Chart) -> Finding:
    mars = chart.planets["Mars"]
    from_lagna = mars.house in MANGAL_HOUSES
    moon_h = (mars.sign - chart.moon.sign) % 12 + 1
    venus_h = (mars.sign - chart.planets["Venus"].sign) % 12 + 1
    from_moon, from_venus = moon_h in MANGAL_HOUSES, venus_h in MANGAL_HOUSES
    present = from_lagna or from_moon
    f = Finding("Mangal (Kuja) Dosha", present, ["Mars"], [mars.house],
                T("Mars in 1/2/4/7/8/12 from Lagna (house {a}: {ya}), from Moon (house {b}: {yb}); from Venus (house {c}) is {al} counted by some schools.",
                  "लग्न से 1/2/4/7/8/12 में मंगल (भाव {a}: {ya}), चंद्र से (भाव {b}: {yb}); शुक्र से (भाव {c}) कुछ मत गिनते हैं - {al}।",
                  a=mars.house, b=moon_h, c=venus_h, ya=L("yes", "हाँ") if from_lagna else L("no", "नहीं"), yb=L("yes", "हाँ") if from_moon else L("no", "नहीं"),
                  al=L("also", "भी") if from_venus else L("not", "नहीं")),
                L("Traditionally: friction/intensity in partnership; usually considered in marriage matching.", "परंपरा: साझेदारी में घर्षण/तीव्रता; प्रायः विवाह-मिलान में देखा जाता है।"))
    if not present:
        return f
    cancels = []
    if mars.sign in (0, 7, 9):
        cancels.append(L("Mars is in its own/exalted sign (Aries, Scorpio or Capricorn)", "मंगल स्व/उच्च राशि (मेष, वृश्चिक या मकर) में है"))
    if "Jupiter" in aspects_on_planet(chart, "Mars") or conjunct(chart, "Mars", "Jupiter"):
        cancels.append(L("Jupiter aspects or joins Mars", "गुरु की मंगल पर दृष्टि या युति है"))
    if conjunct(chart, "Mars", "Moon"):
        cancels.append(L("Mars is conjunct the Moon", "मंगल की चंद्र से युति है"))
    if mars.house == 2 and mars.sign in (2, 5):
        cancels.append(L("Mars in the 2nd house in Gemini/Virgo", "मंगल द्वितीय भाव में मिथुन/कन्या में"))
    if mars.house == 4 and mars.sign in (0, 7):
        cancels.append(L("Mars in the 4th house in Aries/Scorpio", "मंगल चतुर्थ भाव में मेष/वृश्चिक में"))
    if mars.house == 7 and mars.sign in (3, 9):
        cancels.append(L("Mars in the 7th house in Cancer/Capricorn", "मंगल सप्तम भाव में कर्क/मकर में"))
    if mars.house == 8 and mars.sign == 11:
        cancels.append(L("Mars in the 8th house in Pisces", "मंगल अष्टम भाव में मीन में"))
    if mars.house == 12 and mars.sign in (1, 6):
        cancels.append(L("Mars in the 12th house in Taurus/Libra", "मंगल द्वादश भाव में वृषभ/तुला में"))
    if cancels:
        f.cancellation = L("Cancellation / mitigation: ", "परिहार / शमन: ") + "; ".join(cancels) + "."
        f.strength = "mitigated"
    else:
        f.strength = "full"
    return f


def kaal_sarp(chart: Chart) -> Finding:
    rahu = chart.planets["Rahu"].longitude
    others = [p for p in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn")]
    # all seven planets lie on the arc going forward from Rahu to Ketu (or all on the other arc)
    arc = [((chart.planets[p].longitude - rahu) % 360) for p in others]
    in_first = [a < 180 for a in arc]
    full = all(in_first) or not any(in_first)
    partial = (not full) and (sum(in_first) in (1, 6))
    f = Finding("Kaal Sarp Dosha", full, ["Rahu", "Ketu"], [chart.planets["Rahu"].house, chart.planets["Ketu"].house],
                L("All seven planets (Sun-Saturn) lie within the arc between Rahu and Ketu.", "सातों ग्रह (सूर्य-शनि) राहु और केतु के बीच के चाप में हैं।"),
                L("Traditionally: periods of delay and intense effort followed by gains; interpreted via the Rahu house.", "परंपरा: देरी और तीव्र प्रयास के काल, फिर लाभ; राहु के भाव से व्याख्या होती है।"))
    if full:
        hemmed_conj = [p for p in others if chart.planets[p].sign in (chart.planets["Rahu"].sign, chart.planets["Ketu"].sign)]
        f.cancellation = L("Many astrologers treat it as weak when a planet is conjunct Rahu/Ketu in the same sign", "कई ज्योतिषी तब इसे कमज़ोर मानते हैं जब कोई ग्रह राहु/केतु के साथ एक ही राशि में हो") + \
            ((L(" (here: ", " (यहाँ: ") + ", ".join(hemmed_conj) + ").") if hemmed_conj else L("; none here.", "; यहाँ कोई नहीं।")) + \
            L(" Strength is also judged by the Rahu house and the running dasha.", " बल का आकलन राहु के भाव और चल रही दशा से भी किया जाता है।")
        f.strength = "partial" if hemmed_conj else "full"
    elif partial:
        f.cancellation = L("One planet lies outside the Rahu-Ketu axis: a 'partial' Kaal Sarp, not counted as the full dosha.", "एक ग्रह राहु-केतु अक्ष के बाहर है: 'आंशिक' काल सर्प, पूर्ण दोष नहीं गिना जाता।")
        f.strength = "partial"
    return f


def pitra_dosha(chart: Chart) -> Finding:
    indicators = []
    sun = chart.planets["Sun"]
    if conjunct(chart, "Sun", "Rahu"):
        indicators.append(L("Sun conjunct Rahu", "सूर्य की राहु से युति"))
    if conjunct(chart, "Sun", "Ketu"):
        indicators.append(L("Sun conjunct Ketu", "सूर्य की केतु से युति"))
    if any(p in chart.in_house(9) for p in ("Rahu", "Ketu")):
        indicators.append(L("Rahu/Ketu in the 9th house", "नवम भाव में राहु/केतु"))
    if "Saturn" in chart.in_house(9) and conjunct(chart, "Sun", "Saturn"):
        indicators.append(L("Sun and Saturn together in the 9th house", "नवम भाव में सूर्य और शनि साथ"))
    present = len(indicators) > 0
    f = Finding("Pitra Dosha (indications)", present, ["Sun", "Rahu", "Ketu"], [sun.house, 9],
                L("Sun joined to a node, or a node (or Sun+Saturn) in the 9th house. Schools differ widely on the exact rule.", "सूर्य के साथ कोई छाया ग्रह, या नवम भाव में छाया ग्रह (या सूर्य+शनि)। सटीक नियम पर मत भिन्न हैं।"),
                L("Traditionally linked to ancestral karma; remedies are devotional (tarpan, charity), not predictions.", "परंपरा से पूर्वज-कर्म से जुड़ा; उपाय भक्ति-आधारित (तर्पण, दान) हैं, भविष्यवाणी नहीं।"))
    if present:
        f.rule += L(" Found: ", " मिला: ") + "; ".join(indicators) + "."
        if "Jupiter" in aspects_on_planet(chart, "Sun") or chart.planets["Jupiter"].house == 9:
            f.cancellation = L("Jupiter's influence on the Sun/9th house is traditionally protective.", "सूर्य/नवम भाव पर गुरु का प्रभाव परंपरा से रक्षक माना जाता है।")
            f.strength = "mitigated"
        else:
            f.strength = "full"
    return f


def guru_chandal(chart: Chart) -> Finding:
    ok = conjunct(chart, "Jupiter", "Rahu")
    f = Finding("Guru Chandal Yoga", ok, ["Jupiter", "Rahu"], [chart.planets["Jupiter"].house],
                L("Jupiter conjunct Rahu in the same sign.", "गुरु की राहु से एक ही राशि में युति।"),
                L("Traditionally: unconventional beliefs, questioning of tradition; can give worldly success with moral tests.", "परंपरा: अपरंपरागत विश्वास, परंपरा पर प्रश्न; नैतिक परीक्षाओं के साथ सांसारिक सफलता दे सकता है।"))
    if ok:
        j = chart.planets["Jupiter"]
        f.strength = "mitigated" if j.dignity in ("own", "exalted") else "full"
        if f.strength == "mitigated":
            f.cancellation = L("Jupiter is in own/exalted sign, which reduces the affliction.", "गुरु स्व/उच्च राशि में है, जिससे पीड़ा घटती है।")
    return f


def shani_combos(chart: Chart) -> list[Finding]:
    out = []
    ok = conjunct(chart, "Saturn", "Moon")
    out.append(Finding("Vish Yoga (Saturn-Moon)", ok, ["Saturn", "Moon"], [chart.moon.house],
                       L("Saturn conjunct the Moon in one sign (some also include mutual aspect).", "शनि की चंद्र से एक राशि में युति (कुछ परस्पर दृष्टि भी गिनते हैं)।"),
                       L("Traditionally: seriousness, mental heaviness early in life, maturity and endurance later.", "परंपरा: गंभीरता, जीवन के शुरू में मानसिक भारीपन, बाद में परिपक्वता और सहनशक्ति।")))
    sat = chart.planets["Saturn"]
    ok2 = sat.house in (1, 7, 8) and sat.dignity in ("debilitated", "enemy")
    out.append(Finding("Afflicted Saturn in 1/7/8", ok2, ["Saturn"], [sat.house],
                       L("Saturn in a sensitive house (1/7/8) while debilitated or in an enemy sign.", "शनि संवेदनशील भाव (1/7/8) में नीच या शत्रु राशि में।"),
                       L("Traditionally: delays and lessons in the areas of those houses.", "परंपरा: उन भावों के क्षेत्रों में देरी और सीख।")))
    return out


def all_doshas(chart: Chart) -> list[Finding]:
    return [mangal_dosha(chart), kaal_sarp(chart), pitra_dosha(chart), guru_chandal(chart)] + shani_combos(chart)
