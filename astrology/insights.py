"""Universal 'Insight' cards: what it is, your placement, good points, bad points, example,
WHAT TO DO, WHAT NOT TO DO, remedies, expected results and how it was worked out - all
computed from the chart and available in English and Hindi."""
from __future__ import annotations

from dataclasses import dataclass, field

from core.i18n import L, T, loc, HOUSE_NAMES_HI, is_hi

from . import aspects as A
from .constants import (BENEFICS, DUSTHANA, HOUSE_NAMES, KENDRA, MALEFICS, NAKSHATRAS, PLANETS, SIGNS, SIGN_LORDS, TRIKONA)
from .interpret import house_report, planet_score, strength_label
from .knowledge import AREA_ADVICE, DASHA_KB, DOS_DONTS, HOUSE_KB, NAK_KB, PLANET_KB, SIGN_KB, YOGA_KB
from .knowledge2 import (CAREER_BY_PLANET, DOSHA_REM, HOUSE_ADVICE, KOOT_KB, NAK_GB, REMEDY_GUIDE, SETTINGS_KB, SIGN_ADVICE,
                         TITHI_CLASS, BAD_YOGAS, TRANSIT_KB, WEEKDAY_GUIDE)
from .models import Chart
from .rebuild import rebuildable
from .remedies import REMEDY

REMEDY_CATS = ["mantra", "prayer", "fasting", "charity", "gem", "rudraksha", "practice", "other"]


@dataclass
class Insight:
    title: str
    what: str = ""
    yours: str = ""
    good: list = field(default_factory=list)
    bad: list = field(default_factory=list)
    example: str = ""
    precautions: list = field(default_factory=list)   # WHAT NOT TO DO / precautions
    remedies: list = field(default_factory=list)      # [(category, text)]
    improve: list = field(default_factory=list)       # WHAT TO DO (practical)
    results: list = field(default_factory=list)       # expected results if followed / ignored
    how: str = ""                                     # how this was worked out
    takeaway: str = ""
    rebuild: object = field(default=None, repr=False, compare=False)

    def __post_init__(self):
        self.remedies = [r if isinstance(r, tuple) else ("other", r) for r in self.remedies if r]
        self.good = [x for x in self.good if x]; self.bad = [x for x in self.bad if x]
        self.precautions = [x for x in self.precautions if x]; self.improve = [x for x in self.improve if x]
        if not self.takeaway:
            self.takeaway = _take(len(self.good), len(self.bad))

    def to_dict(self) -> dict:
        d = {k: getattr(self, k) for k in ("title", "what", "yours", "good", "bad", "example", "precautions", "improve", "results", "how", "takeaway")}
        d["remedies"] = [list(r) for r in self.remedies]
        return d

    @classmethod
    def from_dict(cls, d: dict) -> "Insight":
        d = dict(d)
        d["remedies"] = [tuple(r) for r in d.get("remedies", [])]
        return cls(**d)


def _take(g: int, b: int) -> str:
    lean = "favourable" if g > b + 1 else "needs care" if b > g + 1 else "mixed"
    return T("Overall: {g} good point(s) and {b} point(s) needing care - leaning {lean}.", "सार: {g} शुभ बिंदु और {b} ध्यान देने योग्य बिंदु - झुकाव {lean}।", g=g, b=b, lean=lean)


def _res(benefit: str, drawback: str) -> list:
    return [T("If you follow the steps above: {x}", "यदि आप ऊपर के कदम अपनाते हैं: {x}", x=benefit),
            T("If you ignore them: {x}", "यदि आप इन्हें अनदेखा करते हैं: {x}", x=drawback)]


def hname(h: int, short: bool = False) -> str:
    n = HOUSE_NAMES_HI[h] if is_hi() else HOUSE_NAMES[h]
    return n.split(" (")[0] if short else n


def ordinal(n: int) -> str:
    from core.i18n import ordinal_en
    return f"भाव {n}" if is_hi() else ordinal_en(n)


# ------------------------------------------------------------------ remedies
def planet_remedy_lines(p: str, chart: Chart | None = None) -> list:
    r = REMEDY[p]
    out = [("mantra", T("{m} (chant on {day}s, 108 times)", "{m} ({day} को, 108 बार जपें)", m=r["mantra"], day=r["day"])),
           ("prayer", T("Worship {d}", "{d} की उपासना", d=r["deity"])),
           ("charity", T("{c} - donate on {day}s", "{c} - {day} को दान करें", day=r["day"], c=r["charity"])),
           ("fasting", T("{f} (light, only if medically fine)", "{f} (हल्का, केवल चिकित्सकीय रूप से ठीक हों तो)", f=r["fast"]))]
    if chart and p not in ("Rahu", "Ketu"):
        from .life import functional_nature
        nat = functional_nature(chart, p)[0]
        if nat == "benefic":
            out.append(("gem", T("{g} (tradition) - {p} is a functional benefic for your Lagna; test and take a second opinion first",
                                 "{g} (परंपरा) - आपके लग्न के लिए {p} शुभ कारक है; पहले परखें और दूसरी राय लें", g=r["gem"], p=p)))
        else:
            out.append(("gem", T("{g} is NOT advised by default - {p} is {nat} for your Lagna (see Gemstone guide)",
                                 "{g} सामान्यतः अनुशंसित नहीं - आपके लग्न के लिए {p} {nat} है (रत्न मार्गदर्शन देखें)", g=r["gem"], p=p, nat=nat)))
    return out


# ------------------------------------------------------------------ planets
@rebuildable
def planet_insight(chart: Chart, p: str) -> Insight:
    pos, kb = chart.planets[p], PLANET_KB[p]
    good, bad = [], []
    sign, d, h = SIGNS[pos.sign][0], pos.dignity, pos.house
    if d == "exalted": good.append(T("Exalted in {sign}: {p}'s strengths come naturally and powerfully.", "{sign} में उच्च: {p} की खूबियाँ स्वाभाविक और प्रबल रूप से मिलती हैं।", sign=sign, p=p))
    elif d == "own": good.append(T("In its own sign {sign}: stable, dependable results.", "अपनी राशि {sign} में: स्थिर और भरोसेमंद फल।", sign=sign))
    elif d == "friend": good.append(T("In a friendly sign ({sign}): supported and comfortable.", "मित्र राशि ({sign}) में: सहयोग और सहजता।", sign=sign))
    elif d == "enemy": bad.append(T("In an enemy's sign ({sign}): {p} works with friction; results need more effort.", "शत्रु राशि ({sign}) में: {p} को घर्षण मिलता है; फल के लिए अधिक प्रयास चाहिए।", sign=sign, p=p))
    elif d == "debilitated": bad.append(T("Debilitated in {sign}: {p}'s weaknesses show: {x}", "{sign} में नीच: {p} की कमज़ोरियाँ दिखती हैं: {x}", sign=sign, p=p, x=kb["drawback"]))
    area = HOUSE_KB[h]["meaning"].split(",")[0].split("，")[0]
    if h in KENDRA: good.append(T("In the {h_o} house (a kendra): visible, active results in {a}.", "भाव {h} (केंद्र) में: {a} में सक्रिय और दिखने वाले फल।", h=h, a=area))
    elif h in TRIKONA: good.append(T("In the {h_o} house (a trikona): supported by luck and merit.", "भाव {h} (त्रिकोण) में: भाग्य और पुण्य का सहारा।", h=h))
    elif h in (3, 11): good.append(T("In the {h_o} house: improves steadily with age and effort.", "भाव {h} में: उम्र और प्रयास के साथ धीरे-धीरे सुधार।", h=h))
    elif h in DUSTHANA: bad.append(T("In the {h_o} house (a dusthana): its results are tied to struggle, health or loss themes.", "भाव {h} (दुःस्थान) में: फल संघर्ष, स्वास्थ्य या हानि के विषयों से जुड़े रहते हैं।", h=h))
    if pos.combust: bad.append(T("Combust (very close to the Sun): its qualities are overshadowed by the Sun's ego.", "अस्त (सूर्य के बहुत निकट): इसके गुण सूर्य के अहं से दब जाते हैं।"))
    if pos.retrograde and p not in ("Rahu", "Ketu", "Sun", "Moon"):
        good.append(T("Retrograde: gives depth and inner focus.", "वक्री: गहराई और आंतरिक एकाग्रता देता है।"))
        bad.append(T("Retrograde: results can come late or require revisiting old matters.", "वक्री: फल देर से मिल सकते हैं या पुराने विषयों पर लौटना पड़ता है।"))
    asp = A.aspects_on_planet(chart, p)
    ben = [x for x in asp if x in BENEFICS]; mal = [x for x in asp if x in MALEFICS]
    if ben: good.append(T("Aspected by {w}: protective, helpful influence.", "{w} की दृष्टि: रक्षक और सहायक प्रभाव।", w=ben))
    if mal: bad.append(T("Aspected by {w}: added pressure or friction.", "{w} की दृष्टि: अतिरिक्त दबाव या घर्षण।", w=mal))
    with_ = [x for x in chart.in_sign(pos.sign) if x != p]
    wb = [x for x in with_ if x in BENEFICS]; wm = [x for x in with_ if x in MALEFICS]
    if wb: good.append(T("Joined by {w} in the same sign: supportive company.", "{w} के साथ एक ही राशि में: सहायक संगति।", w=wb))
    if wm: bad.append(T("Joined by {w} in the same sign: mixed or pressured results.", "{w} के साथ एक ही राशि में: मिश्रित या दबाव वाले फल।", w=wm))
    owned = chart.houses_owned(p) if p not in ("Rahu", "Ketu") else []
    if owned:
        dus = [x for x in owned if x in DUSTHANA]
        core = sorted(set(owned) & (KENDRA | TRIKONA))
        if dus: bad.append(T("Also rules house {hs}: mixed results because of a difficult house.", "भाव {hs} का भी स्वामी: कठिन भाव के कारण मिश्रित फल।", hs="/".join(map(str, dus))))
        if core: good.append(T("Rules house {hs}: contributes to your core life areas.", "भाव {hs} का स्वामी: आपके मुख्य जीवन क्षेत्रों में योगदान।", hs="/".join(map(str, core))))
    if not good: good.append(T("No special strength - an average, neutral placement; results depend on effort and the running dasha.", "कोई विशेष बल नहीं - सामान्य स्थिति; फल प्रयास और चल रही दशा पर निर्भर।"))
    if not bad: bad.append(T("No major weakness found - keep its habits steady so it stays strong.", "कोई बड़ी कमज़ोरी नहीं - इसकी आदतें स्थिर रखें ताकि यह मजबूत बना रहे।"))
    prec = list(DOS_DONTS[p]["dont"])
    if h in DUSTHANA or d in ("enemy", "debilitated") or pos.combust:
        prec.insert(0, T("Be extra careful in {p}'s areas: {m}.", "{p} से जुड़े क्षेत्रों में अतिरिक्त सावधानी रखें: {m}।", p=p, m=kb["meaning"].split(".")[0].split("।")[0]))
    sc = strength_label(planet_score(chart, p)) if p not in ("Rahu", "Ketu") else "node"
    return Insight(T("{p} in {sign}, {h_o} house ({sc})", "{p} {sign} में, भाव {h} ({sc})", p=p, sign=sign, h=h, sc=sc), kb["meaning"],
                   T("{p} at {deg}° {sign}, {nak} pada {pada}; {d}.", "{p} {sign} में {deg}° पर, {nak} नक्षत्र पद {pada}; {d}।", p=p, sign=sign, deg=f"{pos.deg_in_sign:.1f}",
                     nak=NAKSHATRAS[pos.nakshatra][0], pada=pos.pada, d=d if d != "-" else "node"),
                   good, bad, kb["example"], prec, planet_remedy_lines(p, chart), [kb["improve"]] + list(DOS_DONTS[p]["do"]), _res(kb["benefit"], kb["drawback"]),
                   L("We read it from: sign dignity (own/exalted/friend/enemy/debilitated), house type (kendra/trikona/dusthana), combustion, retrograde motion, aspects, conjunctions and the houses it rules. Each factor adds one good or bad point.",
                     "हम इसे इन आधारों पर पढ़ते हैं: राशि की स्थिति (स्वराशि/उच्च/मित्र/शत्रु/नीच), भाव का प्रकार (केंद्र/त्रिकोण/दुःस्थान), अस्त, वक्री गति, दृष्टियाँ, युति और जिन भावों का यह स्वामी है। हर कारक एक शुभ या अशुभ बिंदु जोड़ता है।"))


# ------------------------------------------------------------------ houses
@rebuildable
def house_insight(chart: Chart, h: int) -> Insight:
    r = house_report(chart, h)
    lord = r["lord"]; lp = chart.planets[lord]
    kb = HOUSE_KB[h]
    good, bad = [], []
    if lp.house in KENDRA | TRIKONA: good.append(T("Lord {l} sits in the {x_o} house (kendra/trikona): this house is well supported.", "स्वामी {l} भाव {x} (केंद्र/त्रिकोण) में है: यह भाव अच्छी तरह सहारा पाता है।", l=lord, x=lp.house))
    if lp.dignity in ("exalted", "own"): good.append(T("Lord {l} is {d}: strong delivery of this house's results.", "स्वामी {l} {d} है: इस भाव के फल मज़बूती से मिलते हैं।", l=lord, d=lp.dignity))
    if lp.house in DUSTHANA and h not in DUSTHANA: bad.append(T("Lord {l} sits in the {x_o} house (dusthana): this house's matters face struggle or delay.", "स्वामी {l} भाव {x} (दुःस्थान) में है: इस भाव के विषयों में संघर्ष या देरी।", l=lord, x=lp.house))
    if lp.dignity == "debilitated": bad.append(T("Lord {l} is debilitated: this house is weakened.", "स्वामी {l} नीच है: यह भाव कमज़ोर होता है।", l=lord))
    if lp.combust: bad.append(T("Lord {l} is combust: overshadowed results.", "स्वामी {l} अस्त है: फल दब जाते हैं।", l=lord))
    occ = chart.in_house(h)
    for p in occ:
        if p in BENEFICS: good.append(T("{p} in this house: a supportive influence.", "{p} इस भाव में: सहायक प्रभाव।", p=p))
        else: bad.append(T("{p} in this house: a pressuring influence.", "{p} इस भाव में: दबाव डालने वाला प्रभाव।", p=p))
    for p in A.aspects_on_house(chart, h):
        if p in BENEFICS: good.append(T("Aspect of {p}: helpful.", "{p} की दृष्टि: सहायक।", p=p))
        else: bad.append(T("Aspect of {p}: tension or demand.", "{p} की दृष्टि: तनाव या माँग।", p=p))
    if not occ: good.append(T("Empty house: its results depend mainly on the lord - neither crowded nor disturbed.", "खाली भाव: फल मुख्यतः स्वामी पर निर्भर - न भीड़, न बाधा।"))
    if not good: good.append(T("No special support shown: results here come mainly from your effort and the lord's dasha.", "कोई विशेष सहारा नहीं: यहाँ के फल मुख्यतः आपके प्रयास और स्वामी की दशा से आते हैं।"))
    if not bad: bad.append(T("No major affliction found.", "कोई बड़ी पीड़ा नहीं मिली।"))
    return Insight(T("House {h}: {n} - {s}", "भाव {h}: {n} - {s}", h=h, n=hname(h, True), s=SIGNS[r["sign"]][0]), kb["meaning"], r["text"], good, bad, kb["example"],
                   [HOUSE_ADVICE[h][0]], planet_remedy_lines(lord, chart)[:4], [HOUSE_ADVICE[h][1]], _res(kb["benefit"], kb["drawback"]),
                   L("We read it from: the house sign, its lord's placement and strength, planets sitting in it and aspects falling on it. Benefics add support, malefics add pressure.",
                     "हम इसे इन आधारों पर पढ़ते हैं: भाव की राशि, उसके स्वामी की स्थिति और बल, उसमें बैठे ग्रह और उस पर पड़ने वाली दृष्टियाँ। शुभ ग्रह सहारा देते हैं, अशुभ ग्रह दबाव।"))


# ------------------------------------------------------------------ signs / lagna
@rebuildable
def sign_insight(chart: Chart, sign: int, who: str = "Lagna") -> Insight:
    k = SIGN_KB[sign]; lord = SIGN_LORDS[sign]
    sc = strength_label(planet_score(chart, lord)) if lord in chart.planets and lord not in ("Rahu", "Ketu") else ""
    return Insight(f"{loc(who)}: {SIGNS[sign][0] if not is_hi() else SIGNS[sign][2]}", T("{e} sign ruled by {l}.", "{e} राशि, स्वामी {l}।", e=k[0], l=lord),
                   T("Ruling planet {l}: {sc}.", "स्वामी ग्रह {l}: {sc}।", l=lord, sc=sc), [k[1]], [k[2]], k[3], [SIGN_ADVICE[sign][0]],
                   planet_remedy_lines(lord, chart)[:3], [SIGN_ADVICE[sign][1]], _res(k[1], k[2]),
                   L("A sign shows the style of its ruling planet: strengths are the sign's natural gifts, weaknesses are what happens when those gifts are overused.",
                     "राशि अपने स्वामी ग्रह की शैली दिखाती है: शक्तियाँ राशि के स्वाभाविक उपहार हैं, और कमज़ोरियाँ तब दिखती हैं जब इन उपहारों का अति-प्रयोग हो।"))


# ------------------------------------------------------------------ nakshatra
@rebuildable
def nakshatra_insight(chart: Chart, idx: int, who: str) -> Insight:
    g, b = NAK_GB[idx]
    from .nakshatra import nakshatra_lord
    lord = nakshatra_lord(idx)
    ls = strength_label(planet_score(chart, lord)) if lord not in ("Rahu", "Ketu") else "node"
    nm = NAKSHATRAS[idx][1] if is_hi() else NAKSHATRAS[idx][0]
    return Insight(f"{loc(who)}: {nm}", T("Nakshatra ruled by {l}; nature: {n}.", "नक्षत्र स्वामी {l}; स्वभाव: {n}।", l=lord, n=NAK_KB[idx]),
                   T("Ruling planet {l} is {s} in your chart.", "आपकी कुंडली में स्वामी ग्रह {l} {s} है।", l=lord, s=ls), [g], [b],
                   T("People of this nakshatra are often {n}.", "इस नक्षत्र के लोग प्रायः {n} होते हैं।", n=NAK_KB[idx]),
                   [T("Watch the tendency toward: {b}.", "इस प्रवृत्ति पर ध्यान रखें: {b}।", b=b)], planet_remedy_lines(lord, chart)[:3], [PLANET_KB[lord]["improve"]],
                   _res(g, b), L("The nakshatra of a planet (especially the Moon) adds a finer layer of nature on top of its sign; its ruling planet colours the results.",
                                 "किसी ग्रह (विशेषकर चंद्रमा) का नक्षत्र राशि के ऊपर सूक्ष्म स्वभाव जोड़ता है; उसका स्वामी ग्रह फलों को रंग देता है।"))


# ------------------------------------------------------------------ dasha periods
@rebuildable
def period_insight(chart: Chart, lord: str, label: str) -> Insight:
    k = DASHA_KB[lord]
    good, bad = [k["benefit"]], [k["drawback"]]
    from .life import functional_nature
    nat, why = functional_nature(chart, lord)
    if lord not in ("Rahu", "Ketu"):
        sc = planet_score(chart, lord)
        if sc >= 1: good.append(T("Your {l} is {s} ({w}) - this period tends to deliver.", "आपका {l} {s} है ({w}) - यह काल फल देने वाला रहता है।", l=lord, s=strength_label(sc), w=why))
        else: bad.append(T("Your {l} is {s} ({w}) - results need extra effort.", "आपका {l} {s} है ({w}) - फल के लिए अधिक प्रयास चाहिए।", l=lord, s=strength_label(sc), w=why))
    return Insight(f"{loc(label)}: {lord}", k["theme"], T("{l} is placed in the {h_o} house, {s}.", "{l} भाव {h} में, {s} राशि में है।", l=lord, h=chart.planets[lord].house, s=SIGNS[chart.planets[lord].sign][0]),
                   good, bad, k["example"], list(DOS_DONTS[lord]["dont"]), planet_remedy_lines(lord, chart), [k["advice"]] + list(DOS_DONTS[lord]["do"]), _res(k["benefit"], k["drawback"]),
                   L("Vimshottari dasha divides life into planetary periods from the Moon's nakshatra. The period lord's strength, houses owned and placement decide what the period brings.",
                     "विंशोत्तरी दशा चंद्र नक्षत्र से जीवन को ग्रह-कालों में बाँटती है। काल के स्वामी का बल, उसके भाव और स्थिति तय करते हैं कि वह काल क्या लाएगा।"))


# ------------------------------------------------------------------ yogas / doshas
@rebuildable
def finding_insight(chart: Chart, f) -> Insight:
    from . import dosha as _d, yoga as _y
    f = next((x for x in _y.all_yogas(chart) + _d.all_doshas(chart) if x.name == f.name), f)   # re-evaluate in the current language
    key = next((k for k in YOGA_KB if k in f.name), None)
    kb = YOGA_KB.get(key) if key else {}
    rem_key = next((k for k in DOSHA_REM if k in f.name), None)
    good = [kb.get("benefit", f.reading)] if f.present or not rem_key else [T("Not present - no concern.", "उपस्थित नहीं - कोई चिंता नहीं।")]
    bad = [kb.get("drawback", "")] if f.present else [T("Not present.", "उपस्थित नहीं।")]
    if f.cancellation:
        cl = f.cancellation.lower()
        (good if any(w in cl for w in ("cancel", "mitigat", "protective")) else bad).append(f.cancellation)
    rem = DOSHA_REM[rem_key] if rem_key else [T("Strengthen the planets involved through their day's practices", "संबंधित ग्रहों को उनके दिन की साधना से बल दें")]
    tip = kb.get("tip", "")
    return Insight(loc(f.name), kb.get("what", f.rule), (T("PRESENT - {r}", "उपस्थित - {r}", r=f.rule)) if f.present else T("Not present in your chart.", "आपकी कुंडली में उपस्थित नहीं।"),
                   good, bad, kb.get("example", ""), [tip] if tip else [], list(rem), [tip] if tip else [],
                   _res(kb.get("benefit", ""), kb.get("drawback", "")) if kb else [],
                   L("We check the classical rule for this combination (planets, houses, signs) and then look for the usual cancellations; a combination is never declared from one bare condition.",
                     "हम इस संयोग का शास्त्रीय नियम (ग्रह, भाव, राशि) जाँचते हैं और फिर सामान्य परिहार देखते हैं; किसी एक शर्त मात्र से संयोग घोषित नहीं किया जाता।"))


# ------------------------------------------------------------------ topics (career, health, marriage...)
TOPIC_AREA = {"career": "Career & Status", "job_gov": "Career & Status", "job_private": "Career & Status", "business": "Wealth & Savings",
              "finance": "Wealth & Savings", "education": "Education & Intellect", "foreign": "Courage & Effort", "growth": "Career & Status",
              "health": "Health & Vitality", "marriage": "Love & Marriage"}


@rebuildable
def topic_insight(chart: Chart, key: str) -> Insight:
    from .interpret import FOCUS
    title, houses, karakas, intro = FOCUS[key]
    good, bad = [], []
    for h in houses:
        r = house_report(chart, h)
        m = HOUSE_KB[h]["meaning"].split(",")[0]
        if r["label"] == "supported": good.append(T("House {h} is supported: {m}.", "भाव {h} सहायक है: {m}।", h=h, m=m))
        elif r["label"] == "needs care": bad.append(T("House {h} needs care: {m}.", "भाव {h} को ध्यान चाहिए: {m}।", h=h, m=m))
    for k in karakas:
        s = planet_score(chart, k)
        txt = T("{k} is {s} ({d}, house {h}).", "{k} {s} है ({d}, भाव {h})।", k=k, s=strength_label(s), d=chart.planets[k].dignity, h=chart.planets[k].house)
        if s >= 2: good.append(txt)
        elif s <= -1: bad.append(txt)
    if not good: good.append(T("No standout strengths here - progress comes mainly from steady effort.", "यहाँ कोई विशेष बल नहीं - प्रगति मुख्यतः लगातार प्रयास से आती है।"))
    if not bad: bad.append(T("No major weaknesses found here.", "यहाँ कोई बड़ी कमज़ोरी नहीं मिली।"))
    area = TOPIC_AREA.get(key, "Career & Status")
    weakest = min(karakas, key=lambda k: planet_score(chart, k))
    adv = AREA_ADVICE[area]
    return Insight(title, intro, T("Weakest significator: {w}; houses checked: {hs}.", "सबसे कमज़ोर कारक: {w}; जाँचे गए भाव: {hs}।", w=weakest, hs=", ".join(map(str, houses))), good, bad,
                   HOUSE_KB[houses[0]]["example"], list(adv["avoid"]) + list(DOS_DONTS[weakest]["dont"][:1]), planet_remedy_lines(weakest, chart), list(adv["practical"]),
                   _res(HOUSE_KB[houses[0]]["benefit"], HOUSE_KB[houses[0]]["drawback"]),
                   L("We check the key houses and significators (karakas) for this topic. Supported houses and strong karakas are good points; houses needing care and weak karakas are bad points.",
                     "हम इस विषय के प्रमुख भाव और कारक ग्रह जाँचते हैं। सहायक भाव और मजबूत कारक शुभ बिंदु हैं; ध्यान माँगते भाव और कमज़ोर कारक अशुभ बिंदु।"))


# ------------------------------------------------------------------ transits
@rebuildable
def transit_insight(chart: Chart, planet: str, g) -> Insight:
    k = TRANSIT_KB[planet]
    state = "supportive" if g.favourable else "testing"
    return Insight(T("{p} transit: {s} ({h_o} from Moon)", "{p} गोचर: {s} (चंद्र से भाव {h})", p=planet, s=SIGNS[g.sign][0], h=g.house_from_moon), k["what"],
                   T("Currently {st} for you (counted from your Moon, classical gochar rule).", "अभी आपके लिए {st} (आपके चंद्र से गिनती, शास्त्रीय गोचर नियम)।", st=state),
                   [k["good"]] if g.favourable else [T("Not the strongest phase, but it passes.", "सबसे मज़बूत चरण नहीं, पर यह बीत जाता है।")],
                   [k["bad"]] if not g.favourable else [T("Few troubles now; stay disciplined.", "अभी कम परेशानियाँ; अनुशासित रहें।")],
                   k["example"], [k["prec"]], [("practice", k["rem"])], [PLANET_KB[planet]["improve"]], _res(k["good"], k["bad"]),
                   L("Gochar counts the house of the planet's current sign from your natal Moon. Each planet has classical favourable houses; outside them the phase is 'testing'.",
                     "गोचर में ग्रह की वर्तमान राशि को आपके जन्म चंद्र से गिना जाता है। हर ग्रह के शास्त्रीय अनुकूल भाव होते हैं; उनसे बाहर चरण 'परीक्षा वाला' माना जाता है।"))


# ------------------------------------------------------------------ panchang
@rebuildable
def panchang_insight(pg) -> Insight:
    from .panchang import TITHIS
    good, bad = [], []
    if pg.tithi in TITHIS:
        cls = TITHI_CLASS[TITHIS.index(pg.tithi) % 5]
    elif pg.tithi == "Purnima":
        cls = (L("Purna (complete)", "पूर्ण"), L("Full moon: spiritually potent; good for prayer, charity, completion.", "पूर्णिमा: आध्यात्मिक रूप से शक्तिशाली; पूजा, दान और समापन के लिए अच्छी।"), L("Avoid emotional extremes.", "भावनात्मक अतियों से बचें।"))
    else:
        cls = (L("Amavasya (new moon)", "अमावस्या"), L("Good for introspection, ancestors' prayers, rest.", "आत्मचिंतन, पितृ-प्रार्थना और विश्राम के लिए अच्छी।"), L("Avoid new beginnings and big purchases.", "नई शुरुआत और बड़ी खरीद से बचें।"))
    good.append(T("Tithi {t} - {c}: {g}", "तिथि {t} - {c}: {g}", t=pg.tithi, c=cls[0], g=cls[1]))
    bad.append(T("Watch: {w}", "ध्यान दें: {w}", w=cls[2]))
    if pg.yoga in BAD_YOGAS: bad.append(T("Yoga {y} is considered inauspicious: avoid starting important things in its span.", "योग {y} अशुभ माना जाता है: इसकी अवधि में महत्वपूर्ण कार्य शुरू न करें।", y=pg.yoga))
    else: good.append(T("Yoga {y} is not among the inauspicious yogas.", "योग {y} अशुभ योगों में नहीं है।", y=pg.yoga))
    if "Vishti" in pg.karana: bad.append(T("Karana Vishti (Bhadra) is traditionally avoided for auspicious work.", "विष्टि (भद्रा) करण शुभ कार्यों के लिए परंपरागत रूप से वर्जित है।"))
    else: good.append(T("Karana {k} is fine for normal work.", "करण {k} सामान्य कार्य के लिए ठीक है।", k=pg.karana))
    wk = WEEKDAY_GUIDE[pg.weekday]
    good.append(T("{d} ({p}): good for {g}.", "{d} ({p}): {g} के लिए अच्छा।", d=pg.weekday, p=wk[0], g=wk[1]))
    bad.append(T("{d}: avoid {a}.", "{d}: {a} से बचें।", d=pg.weekday, a=wk[2]))
    return Insight(L("How to use today's Panchang", "आज के पंचांग का उपयोग कैसे करें"),
                   L("The five limbs: tithi (lunar day), vara (weekday), nakshatra, yoga and karana, plus daily timings.", "पाँच अंग: तिथि, वार, नक्षत्र, योग और करण, साथ में दैनिक समय।"), "",
                   good + [L("Abhijit Muhurat (midday) is traditionally favourable for starting things.", "अभिजीत मुहूर्त (मध्याह्न) कार्य आरंभ के लिए परंपरागत रूप से शुभ है।")], bad,
                   L("If Rahu Kaal is 4:30-6 PM, schedule signing/launching earlier in the day.", "यदि राहु काल शाम 4:30-6 है, तो हस्ताक्षर/शुभारंभ दिन में पहले करें।"),
                   [L("Avoid starting new ventures or signing deals during Rahu Kaal.", "राहु काल में नए कार्य या अनुबंध शुरू न करें।")],
                   [("practice", L("Chant the weekday planet's mantra", "वार के ग्रह का मंत्र जपें"))],
                   [L("Do the day's key task in Abhijit Muhurat or a good choghadiya", "दिन का मुख्य कार्य अभिजीत मुहूर्त या शुभ चौघड़िये में करें"), L("Plan important tasks with the Muhurat helper instead of guessing.", "महत्वपूर्ण कार्य मुहूर्त सहायक से तय करें, अंदाज़े से नहीं।")],
                   _res(L("smoother starts and fewer obstacles", "बेहतर शुरुआत और कम बाधाएँ"), L("avoidable delays and friction", "टाली जा सकने वाली देरी और घर्षण")),
                   L("Panchang is computed from the Sun and Moon longitudes at the chosen moment plus sunrise/sunset for the place.", "पंचांग चुने हुए क्षण के सूर्य-चंद्र भोगांश और स्थान के सूर्योदय/सूर्यास्त से निकाला जाता है।"))


# ------------------------------------------------------------------ compatibility
@rebuildable
def koot_insight(k) -> Insight:
    what, good, bad, example, improve = KOOT_KB[k.name]
    ok = k.score >= 0.6 * k.maximum
    return Insight(f"{loc(k.name)}: {k.score:g} / {k.maximum:g}", what, k.note, [good] if ok else [T("Partial support only.", "केवल आंशिक सहयोग।")],
                   [bad] if not ok else [T("No major issue in this area.", "इस क्षेत्र में कोई बड़ी समस्या नहीं।")], example,
                   [] if ok else [T("Pay attention to: {b}", "इस पर ध्यान दें: {b}", b=bad)], [] if ok else [("practice", L("Traditional shanti/charity as per family tradition (optional)", "पारिवारिक परंपरा अनुसार शांति/दान (वैकल्पिक)"))], [improve],
                   _res(good, bad), L("Each koot scores one aspect of compatibility from the two Moon positions; 60% or more of its maximum is treated as supportive.", "हर कूट दोनों के चंद्र स्थान से मिलान का एक पक्ष अंकित करता है; अधिकतम के 60% या अधिक को सहायक माना जाता है।"))


# ------------------------------------------------------------------ chart reading
@rebuildable
def chart_reading_insight(chart: Chart, kind: str) -> Insight:
    from .constants import EXALTATION
    from .divisional import bhava_chalit, navamsa_chart, vargottama
    good, bad = [], []
    if kind == "d1":
        what = L("The Rashi (D1) chart is your main birth chart: houses count from the Lagna and show life areas; planets show the energies working there.",
                 "राशि (D1) कुंडली आपकी मुख्य जन्म कुंडली है: भाव लग्न से गिने जाते हैं और जीवन क्षेत्र दिखाते हैं; ग्रह वहाँ काम करती ऊर्जाएँ दिखाते हैं।")
        kend = [p for p, x in chart.planets.items() if x.house in KENDRA]; dus = [p for p, x in chart.planets.items() if x.house in DUSTHANA]
        tri = [p for p, x in chart.planets.items() if x.house in TRIKONA]
        none = L("none", "कोई नहीं")
        good.append(T("Planets in kendras (1/4/7/10): {x} - drive visible results.", "केंद्र (1/4/7/10) में ग्रह: {x} - दिखने वाले फल देते हैं।", x=", ".join(map(loc, kend)) or none))
        good.append(T("Planets in trikonas (1/5/9): {x} - bring luck and merit.", "त्रिकोण (1/5/9) में ग्रह: {x} - भाग्य और पुण्य लाते हैं।", x=", ".join(map(loc, tri)) or none))
        bad.append(T("Planets in dusthanas (6/8/12): {x} - themes of struggle, transformation or expense.", "दुःस्थान (6/8/12) में ग्रह: {x} - संघर्ष, परिवर्तन या खर्च के विषय।", x=", ".join(map(loc, dus)) or none))
        ex = L("A chart with Jupiter in the 10th often shows career built on guidance/ethics; Saturn in the 6th shows success via hard service.", "दशम भाव में गुरु अक्सर मार्गदर्शन/नैतिकता पर बना करियर दिखाता है; छठे भाव में शनि कठिन सेवा से सफलता दिखाता है।")
        title = L("Reading your Lagna (D1) chart", "आपकी लग्न (D1) कुंडली कैसे पढ़ें")
    elif kind == "d9":
        what = L("The Navamsa (D9) shows the deeper strength of each planet and the quality of marriage and dharma; read it together with D1.",
                 "नवांश (D9) हर ग्रह का गहरा बल और विवाह व धर्म की गुणवत्ता दिखाता है; इसे D1 के साथ पढ़ें।")
        lag9, d9 = navamsa_chart(chart); vg = vargottama(chart)
        good.append(T("Vargottama planets (same sign in D1 and D9): {x} - reliably strong.", "वर्गोत्तम ग्रह (D1 और D9 में एक ही राशि): {x} - भरोसेमंद रूप से मजबूत।", x=", ".join(map(loc, vg)) or L("none", "कोई नहीं")))
        ex9 = [p for p, s in d9.items() if p in EXALTATION and s == EXALTATION[p]]
        if ex9: good.append(T("Exalted in D9: {x} - hidden strength.", "D9 में उच्च: {x} - छिपा हुआ बल।", x=ex9))
        bad.append(T("A planet strong in D1 but weak in D9 may promise more than it delivers in the long run.", "D1 में मजबूत पर D9 में कमज़ोर ग्रह लंबे समय में वादे से कम दे सकता है।"))
        ex = L("A person with Venus vargottama usually enjoys steady, harmonious relationships.", "वर्गोत्तम शुक्र वाले व्यक्ति को प्रायः स्थिर और सामंजस्यपूर्ण संबंध मिलते हैं।")
        title = L("Reading your Navamsa (D9) chart", "आपकी नवांश (D9) कुंडली कैसे पढ़ें")
    else:
        what = L("Bhava Chalit shifts planets between houses when they sit near a house boundary, showing where their results are actually felt.",
                 "भाव चलित में भाव की सीमा के पास बैठे ग्रह अगले/पिछले भाव में खिसकते हैं, जिससे पता चलता है कि उनके फल वास्तव में कहाँ महसूस होंगे।")
        bc = bhava_chalit(chart); moved = [p for p in bc if bc[p] != chart.planets[p].house]
        good.append(T("Unshifted planets keep their D1 house results.", "जो ग्रह नहीं खिसके, उनके D1 भाव के फल बने रहते हैं।"))
        if moved: bad.append(T("Shifted planets: {x} - their results fall in the new house.", "खिसके ग्रह: {x} - उनके फल नए भाव में मिलते हैं।", x=", ".join(f"{loc(p)} ({chart.planets[p].house}→{bc[p]})" for p in moved)))
        ex = L("A planet at the very end of the 7th house may behave like an 8th-house planet in Bhava Chalit.", "सप्तम भाव के बिल्कुल अंत में बैठा ग्रह भाव चलित में अष्टम भाव के ग्रह जैसा व्यवहार कर सकता है।")
        title = L("Reading your Bhava Chalit", "आपका भाव चलित कैसे पढ़ें")
    return Insight(title, what, "", good, bad or [L("No major issue.", "कोई बड़ी समस्या नहीं।")], ex,
                   [L("Never judge by one planet; combine chart, dasha and transit.", "एक ग्रह से निर्णय न करें; कुंडली, दशा और गोचर को साथ देखें।"), L("Birth-time errors shift the Lagna and houses.", "जन्म-समय की गलती लग्न और भावों को बदल देती है।")],
                   [("practice", L("Strengthen planets in dusthanas via their day's practices", "दुःस्थान के ग्रहों को उनके दिन की साधना से बल दें"))],
                   [L("Read D1 for events, D9 for inner strength, dasha for timing.", "घटनाओं के लिए D1, भीतरी बल के लिए D9 और समय के लिए दशा पढ़ें।")],
                   _res(L("a balanced, accurate reading of your life areas", "आपके जीवन क्षेत्रों की संतुलित और सटीक समझ"), L("over-reading a single planet and drawing wrong conclusions", "एक ग्रह को ज़्यादा पढ़कर गलत निष्कर्ष")),
                   L("We count planets in kendras, trikonas and dusthanas, compare D1 with D9 (vargottama, exaltation) and check house-boundary shifts.", "हम केंद्र, त्रिकोण और दुःस्थान के ग्रह गिनते हैं, D1 की D9 से तुलना (वर्गोत्तम, उच्च) करते हैं और भाव-सीमा के बदलाव जाँचते हैं।"))


# ------------------------------------------------------------------ settings
@rebuildable
def setting_insight(field_name: str, value: str) -> Insight:
    kb = SETTINGS_KB[field_name]
    g, b = kb["opts"].get(value, ("", ""))
    return Insight(T("Setting: {f} = {v}", "सेटिंग: {f} = {v}", f=field_name, v=value), kb["what"], "", [g] if g else [], [b] if b and b != "-" else [], kb["example"], [], [], [],
                   [], L("Settings change how calculations are made or shown; the chart itself stays the same unless a calculation setting (provider, ayanamsa, node) is changed.",
                         "सेटिंग्स गणना या प्रदर्शन का तरीका बदलती हैं; गणना सेटिंग (प्रदाता, अयनांश, नोड) बदले बिना कुंडली वही रहती है।"))


from .insights2 import *  # noqa: E402,F401,F403  (health, remedy types, partner, careers, lucky, numerology insights)
