"""Life report engine (bilingual): area scores, strengths/weaknesses, improvement plans, gemstone advice,
and dasha+transit forecasts. All rule-based and transparent (indicators, not predictions of fact)."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone

from core.i18n import L, T, hdate, loc, is_hi

from . import dasha as D
from . import ephem
from .constants import DUSTHANA, KENDRA, SIGN_LORDS, SIGNS
from .interpret import house_report, ordinal, planet_line, planet_score, strength_label
from .knowledge import AREA_ADVICE, DASHA_KB, DOS_DONTS, GEM_KB, NAK_KB, PLANET_KB, SIGN_KB, YOGA_KB
from .models import Chart
from .rebuild import rebuildable
from .transit import FAVOURABLE
from . import dosha as dosha_mod, yoga as yoga_mod

AREAS = {
    "Career & Status": ([10, 6, 11], ["Sun", "Saturn", "Mercury"]),
    "Wealth & Savings": ([2, 11, 9], ["Jupiter", "Venus"]),
    "Love & Marriage": ([7, 5, 2], ["Venus", "Jupiter"]),
    "Health & Vitality": ([1, 6, 8], ["Sun", "Moon"]),
    "Education & Intellect": ([4, 5, 9], ["Mercury", "Jupiter"]),
    "Home & Family": ([4, 2, 3], ["Moon", "Venus"]),
    "Mind & Spirituality": ([5, 9, 12], ["Moon", "Jupiter", "Ketu"]),
    "Courage & Effort": ([3, 1, 10], ["Mars"]),
}
NODES = ("Rahu", "Ketu")


@dataclass
class Item:
    title: str
    why: str            # chart facts behind it
    meaning: str        # benefit or drawback explained
    example: str
    action: str = ""
    rebuild: object = field(default=None, repr=False, compare=False)


# ---------------------------------------------------------------- scores
def functional_nature(chart: Chart, planet: str) -> tuple[str, str]:
    if planet in NODES:
        return "node", L("Rahu/Ketu act through the sign lord they sit with and the house they occupy.", "राहु/केतु उस राशि के स्वामी और जिस भाव में हैं उसके माध्यम से फल देते हैं।")
    owned = chart.houses_owned(planet)
    hs = " & ".join(map(str, owned))
    if set(owned) & {1, 5, 9}:
        return "benefic", T("{p} owns house(s) {h} (includes a Lagna/trikona house)", "{p} भाव {h} का स्वामी है (लग्न/त्रिकोण भाव सहित)", p=planet, h=hs)
    if owned and set(owned) <= DUSTHANA:
        return "malefic", T("{p} owns house(s) {h} (only dusthana houses 6/8/12)", "{p} भाव {h} का स्वामी है (केवल दुःस्थान 6/8/12)", p=planet, h=hs)
    if set(owned) & {3, 6, 11} and not set(owned) & KENDRA:
        return "mild malefic", T("{p} owns house(s) {h} (3/6/11 are tough-but-growth houses)", "{p} भाव {h} का स्वामी है (3/6/11 कठिन पर विकास वाले भाव हैं)", p=planet, h=hs)
    if set(owned) & KENDRA:
        return "neutral", T("{p} owns house(s) {h} (kendra lord - neutral, gains strength by placement)", "{p} भाव {h} का स्वामी है (केंद्रेश - सम, स्थिति से बल पाता है)", p=planet, h=hs)
    return "mixed", T("{p} owns house(s) {h}", "{p} भाव {h} का स्वामी है", p=planet, h=hs)


def _eff_score(chart: Chart, planet: str) -> float:
    if planet in NODES:
        disp = SIGN_LORDS[chart.planets[planet].sign]
        return (planet_score(chart, planet) + planet_score(chart, disp)) / 2
    q = planet_score(chart, planet)
    nat = functional_nature(chart, planet)[0]
    return q + (1 if nat == "benefic" else -1 if nat == "malefic" else 0)


def area_score(chart: Chart, area: str) -> int:
    houses, karakas = AREAS[area]
    hs = [house_report(chart, h)["score"] for h in houses]
    ks = [planet_score(chart, k) for k in karakas]
    s = 50 + 10 * sum(hs) / len(hs) + 5 * sum(ks) / len(ks)
    return int(max(5, min(95, round(s))))


def all_area_scores(chart: Chart) -> dict:
    return {a: area_score(chart, a) for a in AREAS}


def planet_strengths(chart: Chart) -> dict:
    return {p: int((max(-4, min(4, planet_score(chart, p))) + 4) / 8 * 100) for p in chart.planets}


# ---------------------------------------------------------------- strengths / weaknesses
def _planet_item(chart: Chart, p: str, strong: bool) -> Item:
    kb = PLANET_KB[p]
    return Item(T("{p}: strong", "{p}: मजबूत", p=p) if strong else T("{p}: needs support", "{p}: सहारे की ज़रूरत", p=p), planet_line(chart, p),
                kb["benefit"] if strong else kb["drawback"], kb["example"], "" if strong else kb["improve"])


def _area_why(chart, area, sc):
    houses, _ = AREAS[area]
    return "; ".join(T("{h_o} house {l}", "भाव {h} {l}", h=h, l=house_report(chart, h)["label"]) for h in houses) + T(" (indicator {s}/100)", " (संकेतक {s}/100)", s=sc)


@rebuildable
def strengths(chart: Chart) -> list:
    items: list[Item] = []
    scores = all_area_scores(chart)
    for area, sc in sorted(scores.items(), key=lambda x: -x[1])[:3]:
        adv = AREA_ADVICE[area]
        items.append(Item(T("{a} is one of your stronger areas", "{a} आपके अधिक मजबूत क्षेत्रों में से एक है", a=area), _area_why(chart, area, sc),
                          T("Relative to your other areas, the houses and planets for this area are better supported, so effort here tends to pay off more easily.",
                            "आपके अन्य क्षेत्रों की तुलना में इस क्षेत्र के भाव और ग्रह अधिक सहायक हैं, इसलिए यहाँ प्रयास का फल अपेक्षाकृत आसानी से मिलता है।"),
                          T("{x} - this plays to a natural advantage.", "{x} - यह आपके स्वाभाविक लाभ का उपयोग है।", x=adv["practical"][0]),
                          T("Build on it: {x}", "इसे आगे बढ़ाएँ: {x}", x=adv["practical"][1])))
    for p in chart.planets:
        if p not in NODES and planet_score(chart, p) >= 2:
            items.append(_planet_item(chart, p, True))
    for f in yoga_mod.all_yogas(chart):
        if f.present and f.strength != "partial":
            key = next((k for k in YOGA_KB if f.name.startswith(k) or k in f.name), None)
            if key:
                kb = YOGA_KB[key]
                items.append(Item(T("{n} in your chart", "आपकी कुंडली में {n}", n=f.name), T("{r} Planets: {p}.", "{r} ग्रह: {p}।", r=f.rule, p=f.planets), kb["benefit"], kb["example"], kb["tip"]))
    lag = SIGNS[chart.lagna_sign][0]
    lord = SIGN_LORDS[chart.lagna_sign]
    items.append(Item(T("{l} rising: natural strengths", "{l} लग्न: स्वाभाविक शक्तियाँ", l=lag), T("Lagna {l}, lord {o} ({s})", "लग्न {l}, स्वामी {o} ({s})", l=lag, o=lord, s=strength_label(planet_score(chart, lord))),
                      SIGN_KB[chart.lagna_sign][1], SIGN_KB[chart.lagna_sign][3]))
    return items


@rebuildable
def weaknesses(chart: Chart) -> list:
    items: list[Item] = []
    scores = all_area_scores(chart)
    for area, sc in sorted(scores.items(), key=lambda x: x[1])[:3]:
        adv = AREA_ADVICE[area]
        items.append(Item(T("{a} needs the most conscious effort", "{a} में सबसे अधिक सचेत प्रयास चाहिए", a=area), _area_why(chart, area, sc),
                          T("Relative to your other areas, the supporting houses/planets are weaker, so progress here can be slower or need more deliberate effort.",
                            "आपके अन्य क्षेत्रों की तुलना में यहाँ सहायक भाव/ग्रह कमज़ोर हैं, इसलिए प्रगति धीमी हो सकती है या अधिक सोचे-समझे प्रयास की ज़रूरत है।"),
                          T("if you change nothing, this area may feel like 'two steps forward, one back' - small consistent habits fix this.",
                            "यदि आप कुछ नहीं बदलते, तो यह क्षेत्र 'दो कदम आगे, एक पीछे' जैसा लग सकता है - छोटी निरंतर आदतें इसे ठीक करती हैं।"),
                          "; ".join(adv["practical"][:2]) + T(". Avoid: {x}.", "। बचें: {x}।", x=adv["avoid"][0].lower())))
    for p, pos in chart.planets.items():
        if p not in NODES and planet_score(chart, p) <= -1:
            items.append(_planet_item(chart, p, False))
    for f in dosha_mod.all_doshas(chart):
        if f.present:
            key = next((k for k in YOGA_KB if k in f.name), None)
            if key:
                kb = YOGA_KB[key]
                note = f" ({loc(f.strength)})" if f.strength else ""
                items.append(Item(f"{loc(f.name)}{note}", f.rule + (f" {f.cancellation}" if f.cancellation else ""), kb["drawback"], kb["example"], kb["tip"]))
    for n in NODES:
        h = chart.planets[n].house
        items.append(Item(T("{n} in house {h}: watch-out area", "{n} भाव {h} में: सावधानी का क्षेत्र", n=n, h=h), planet_line(chart, n), PLANET_KB[n]["drawback"], PLANET_KB[n]["example"], PLANET_KB[n]["improve"]))
    return items


def _item_insight(it: Item, good: bool):
    from .insights import Insight, _res
    return Insight(it.title, "", it.why, [it.meaning] if good else [], [] if good else [it.meaning], it.example, [], [], [it.action] if it.action else [],
                   [])


@rebuildable
def strengths_insights(chart: Chart) -> list:
    return [_item_insight(i, True) for i in strengths(chart)]


@rebuildable
def weaknesses_insights(chart: Chart) -> list:
    return [_item_insight(i, False) for i in weaknesses(chart)]


# ---------------------------------------------------------------- improvement plan
HOUSE_SHORT = {1: ("self-image and health", "स्व-छवि और स्वास्थ्य"), 2: ("money habits and speech", "धन की आदतें और वाणी"), 3: ("initiative and skills", "पहल और कौशल"),
               4: ("home and inner peace", "घर और मन की शांति"), 5: ("creativity and judgement", "रचनात्मकता और विवेक"), 6: ("routine, debts and competition", "दिनचर्या, ऋण और प्रतिस्पर्धा"),
               7: ("partnerships", "साझेदारी"), 8: ("stress and sudden change", "तनाव और अचानक बदलाव"), 9: ("luck and mentors", "भाग्य और मार्गदर्शक"),
               10: ("career visibility", "करियर की पहचान"), 11: ("income streams and network", "आय के स्रोत और नेटवर्क"), 12: ("expenses and rest", "खर्च और विश्राम")}


def improvement_plan(chart: Chart, area: str, now: datetime | None = None) -> dict:
    houses, karakas = AREAS[area]
    weakest = min(karakas, key=lambda k: planet_score(chart, k))
    wh = sorted(houses, key=lambda h: house_report(chart, h)["score"])[0]
    adv = AREA_ADVICE[area]
    return {
        "score": area_score(chart, area),
        "facts": [house_report(chart, h)["text"] for h in houses] + [planet_line(chart, k) for k in karakas],
        "practical": list(adv["practical"]), "avoid": list(adv["avoid"]),
        "planet_support": (weakest, PLANET_KB[weakest]["improve"], list(DOS_DONTS[weakest]["do"]), list(DOS_DONTS[weakest]["dont"])),
        "focus_house": T("Pay particular attention to the {h_o} house themes: {t}", "भाव {h} के विषयों पर विशेष ध्यान दें: {t}", h=wh, t=HOUSE_SHORT[wh][1 if is_hi() else 0]),
        "best_windows": best_windows(chart, area, now),
    }


@rebuildable
def improvement_insight(chart: Chart, area: str):
    from .insights import Insight, _res, planet_remedy_lines
    p = improvement_plan(chart, area)
    pl, why, dos, donts = p["planet_support"]
    windows = [T("Best window: {w}", "श्रेष्ठ अवसर: {w}", w=w) for w in p["best_windows"]] or [T("No standout window in the next 10 years - steady effort matters more than timing.", "अगले 10 वर्षों में कोई विशेष अवसर नहीं - समय से अधिक लगातार प्रयास मायने रखता है।")]
    return Insight(T("Improvement plan: {a} ({s}/100)", "सुधार योजना: {a} ({s}/100)", a=area, s=p["score"]), p["focus_house"], T("Weakest significator: {w}", "सबसे कमज़ोर कारक: {w}", w=pl),
                   windows, [], "", p["avoid"] + donts, planet_remedy_lines(pl, chart)[:4], p["practical"] + dos + [why],
                   [T("If you follow the steps above: steadier progress in this area over the next 6-12 months.", "यदि आप ऊपर के कदम अपनाते हैं: अगले 6-12 महीनों में इस क्षेत्र में स्थिर प्रगति।"),
                    T("If you ignore them: the area keeps feeling slow or inconsistent.", "यदि आप इन्हें अनदेखा करते हैं: यह क्षेत्र धीमा या अस्थिर लगता रहेगा।")],
                   "\n".join(p["facts"]))


def best_windows(chart: Chart, area: str, now: datetime | None = None, years: int = 10) -> list:
    now = now or D.utcnow()
    out = []
    for md in D.timeline(chart):
        if md.end < now or md.start > now + timedelta(days=365.25 * years):
            continue
        for ad in D.sub_periods(md):
            if ad.end < now or ad.start > now + timedelta(days=365.25 * years):
                continue
            e = 0.6 * period_effect(chart, md.lord, area) + 0.4 * period_effect(chart, ad.lord, area)
            if e >= 0.7:
                out.append((e, hdate(f"{ad.label}: {max(ad.start, now):%b %Y} - {ad.end:%b %Y}")))
    return [t for _, t in sorted(out, key=lambda x: -x[0])[:3]]


# ---------------------------------------------------------------- forecast
def period_effect(chart: Chart, lord: str, area: str) -> float:
    houses, karakas = AREAS[area]
    S = set(houses)
    pos = chart.planets[lord]
    if lord in NODES:
        disp = SIGN_LORDS[pos.sign]
        rel = 0.5 * (len(set(chart.houses_owned(disp)) & S) + (1 if chart.planets[disp].house in S else 0)) + (1 if pos.house in S else 0)
    else:
        rel = len(set(chart.houses_owned(lord)) & S) + (1 if pos.house in S else 0) + (1 if lord in karakas else 0)
    rel = min(3, rel)
    return _eff_score(chart, lord) * (0.15 + 0.35 * rel)


def rating(effect: float) -> str:
    return "good" if effect >= 0.7 else "mixed" if effect >= -0.5 else "tough"


def forecast_years(chart: Chart, years: int = 10, now: datetime | None = None) -> list:
    now = now or D.utcnow()
    rows = []
    for i in range(years):
        mid = now + timedelta(days=365.25 * i + 182)
        chain = D.current_periods(chart, mid)
        if len(chain) < 2:
            continue
        md, ad = chain[0].lord, chain[1].lord
        eff = {a: 0.6 * period_effect(chart, md, a) + 0.4 * period_effect(chart, ad, a) for a in AREAS}
        rows.append(dict(year=mid.year, age=mid.year - int(chart.birth.date[:4]), md=md, ad=ad, effects=eff, ratings={a: rating(e) for a, e in eff.items()}, overall=sum(eff.values()) / len(eff)))
    return rows


def _transit_bits(chart: Chart, when: datetime) -> tuple:
    if not ephem.available():
        return 0.0, []
    raw = ephem.sidereal_positions(when, chart.ayanamsa, chart.node)
    bonus, notes = 0.0, []
    for p in ("Jupiter", "Saturn"):
        sign = int(raw[p][0] // 30)
        h = (sign - chart.moon.sign) % 12 + 1
        fav = h in FAVOURABLE[p]
        bonus += 0.5 if fav else -0.3
        notes.append(T("{p} {h_o} from Moon ({s})", "{p} चंद्र से भाव {h} ({s})", p=p, h=h, s="supportive" if fav else "testing"))
    sat_d = (int(raw["Saturn"][0] // 30) - chart.moon.sign) % 12
    if sat_d in (11, 0, 1):
        bonus -= 0.3
        notes.append(L("Sade Sati phase", "साढ़े साती चरण"))
    return bonus, notes


def forecast_months(chart: Chart, months: int = 12, now: datetime | None = None) -> list:
    now = now or D.utcnow()
    rows = []
    for i in range(months):
        when = now + timedelta(days=30.44 * i + 15)
        chain = D.current_periods(chart, when)
        if len(chain) < 3:
            continue
        md, ad, pd = (c.lord for c in chain)
        eff = {a: 0.5 * period_effect(chart, md, a) + 0.3 * period_effect(chart, ad, a) + 0.2 * period_effect(chart, pd, a) for a in AREAS}
        bonus, notes = _transit_bits(chart, when.replace(tzinfo=timezone.utc))
        overall = sum(eff.values()) / len(eff) + bonus
        rows.append(dict(month=hdate(when.strftime("%b %Y")), chain="-".join(loc(x) for x in (md, ad, pd)), overall=overall, tone=rating(overall), best=max(eff, key=eff.get), worst=min(eff, key=eff.get), notes=notes, advice=DASHA_KB[ad]["advice"]))
    return rows


@rebuildable
def forecast_sections(chart: Chart) -> list:
    from .models import Section
    tone = {"good": L("Favourable", "अनुकूल"), "mixed": L("Mixed", "मिश्रित"), "tough": L("Demanding", "कठिन")}
    yrs = "\n".join(f"{r['year']} ({L('age', 'आयु')} {r['age']}) {loc(r['md'])}-{loc(r['ad'])}: " + ", ".join(f"{loc(a)}={loc(r['ratings'][a])}" for a in AREAS) for r in forecast_years(chart))
    mon = "\n".join(f"{r['month']} {r['chain']}: {tone[r['tone']]} ({L('best', 'श्रेष्ठ')}: {loc(r['best'])}; {L('care', 'ध्यान')}: {loc(r['worst'])})" for r in forecast_months(chart))
    return [Section(L("10-year forecast", "10 वर्ष का पूर्वानुमान"), yrs), Section(L("Next 12 months", "अगले 12 महीने"), mon)]


# ---------------------------------------------------------------- gemstones
@rebuildable
def gem_advice(chart: Chart) -> dict:
    lagna_lord = SIGN_LORDS[chart.lagna_sign]
    recommended, avoid, seen = [], [], set()

    def add(p, role):
        if p in seen or p in NODES:
            return
        seen.add(p)
        nat, why = functional_nature(chart, p)
        pos = chart.planets[p]
        extra = []
        if pos.dignity == "debilitated":
            extra.append(L("it is debilitated, so the gem is debated - get a second opinion", "यह नीच है, इसलिए रत्न पर मतभेद है - दूसरी राय लें"))
        if pos.combust:
            extra.append(L("it is combust (close to the Sun), which is traditionally a reason to strengthen it", "यह अस्त है (सूर्य के निकट), जो परंपरा से इसे बल देने का कारण माना जाता है"))
        if p == "Saturn":
            extra.append(L("Blue Sapphire is very powerful: traditionally tested for a few days before committing", "नीलम बहुत प्रभावशाली माना जाता है: परंपरा से कुछ दिन परखकर ही पहना जाता है"))
        recommended.append((p, f"{role}. {why}." + (L(" Note: ", " ध्यान दें: ") + "; ".join(extra) + "." if extra else ""), nat))

    add(lagna_lord, L("Lagna lord - supports your whole personality and health", "लग्नेश - आपके पूरे व्यक्तित्व और स्वास्थ्य को सहारा देता है"))
    for h, lbl in ((5, L("5th lord - supports intellect, creativity and luck", "पंचमेश - बुद्धि, रचनात्मकता और भाग्य को सहारा देता है")), (9, L("9th lord - supports fortune and guidance", "नवमेश - भाग्य और मार्गदर्शन को सहारा देता है"))):
        lord = chart.house_lord(h)
        if lord != lagna_lord:
            add(lord, lbl)
    for p in chart.planets:
        if p in NODES or p in seen:
            continue
        nat, why = functional_nature(chart, p)
        if nat == "malefic":
            avoid.append((p, f"{why}. " + L("Strengthening it can amplify 6th/8th/12th-house themes (debts, obstacles, losses).", "इसे बल देने से 6/8/12 भाव के विषय (ऋण, बाधाएँ, हानि) बढ़ सकते हैं।")))
        elif nat == "mild malefic":
            avoid.append((p, f"{why}. " + L("Use caution; usually not needed.", "सावधानी रखें; प्रायः आवश्यक नहीं।")))
    md = D.current_periods(chart)[:1]
    dasha_note = ""
    if md:
        lord = md[0].lord
        nat = functional_nature(chart, lord)[0]
        if lord in NODES:
            dasha_note = T("You are running {l} Mahadasha. {l}'s gems are strong and are usually advised only after consulting an experienced astrologer.", "आप {l} महादशा में हैं। {l} के रत्न प्रबल माने जाते हैं और प्रायः अनुभवी ज्योतिषी से परामर्श के बाद ही सुझाए जाते हैं।", l=lord)
        elif nat == "benefic":
            dasha_note = T("Your running Mahadasha lord {l} is a functional benefic for you, so its gem ({g}) is a reasonable support during this period.", "आपकी चल रही महादशा का स्वामी {l} आपके लिए शुभ कारक है, इसलिए इस काल में उसका रत्न ({g}) उचित सहारा है।", l=lord, g=GEM_KB[lord]["gem"])
        else:
            dasha_note = T("Your running Mahadasha lord {l} is {n} for you - being the dasha lord alone is NOT a reason to wear its gem.", "आपकी चल रही महादशा का स्वामी {l} आपके लिए {n} है - केवल दशा का स्वामी होना उसका रत्न पहनने का कारण नहीं है।", l=lord, n=nat)
    return dict(recommended=recommended, avoid=avoid, dasha_note=dasha_note)


@rebuildable
def gem_insights(chart: Chart) -> list:
    """Gem guide as Insight cards (used by Notes/Export)."""
    from .insights import Insight, _res
    g = gem_advice(chart)
    out = []
    for p, why, nat in g["recommended"]:
        k = GEM_KB[p]
        out.append(Insight(f"💎 {k['gem']} ({loc(p)})", k["why"], why, [T("Supports: {w}", "सहारा देता है: {w}", w=k["why"])],
                           [L("Results are not guaranteed; poor quality or a wrong stone is traditionally said to aggravate the planet's negative side.", "परिणाम की गारंटी नहीं; खराब गुणवत्ता या गलत रत्न परंपरा से ग्रह के नकारात्मक पक्ष को बढ़ाने वाला माना जाता है।")], "",
                           [L("Take a second opinion and try for a few days before committing", "प्रतिबद्ध होने से पहले दूसरी राय लें और कुछ दिन परखें")], [("gem", T("{m}, {f}, begin on {d}. Substitute (upratna): {s}", "{m}, {f}, {d} को आरंभ करें। विकल्प (उपरत्न): {s}", m=k["metal"], f=k["finger"], d=k["day"], s=k["sub"]))], [], []))
    for p, why in g["avoid"]:
        out.append(Insight(f"🚫 {GEM_KB[p]['gem']} ({loc(p)})", "", why, [], [why], "", [L("Avoid or use only with expert advice", "टालें या केवल विशेषज्ञ सलाह से पहनें")], [], [], []))
    if g["dasha_note"]:
        out.append(Insight(L("About your running dasha", "आपकी चल रही दशा के बारे में"), "", g["dasha_note"], [], [], "", [], [], [], []))
    return out


# ---------------------------------------------------------------- do / don't
def do_dont(chart: Chart) -> list:
    from .remedies import focus_planets
    return [dict(planet=p, why=why, do=list(DOS_DONTS[p]["do"]), dont=list(DOS_DONTS[p]["dont"])) for p, why in focus_planets(chart) if p in DOS_DONTS]


@rebuildable
def do_dont_insights(chart: Chart) -> list:
    from .insights import Insight, planet_remedy_lines
    return [Insight(T("{p} - {w}", "{p} - {w}", p=b["planet"], w=b["why"]), "", "", [], [], "", b["dont"], planet_remedy_lines(b["planet"], chart)[:2], b["do"], []) for b in do_dont(chart)]
