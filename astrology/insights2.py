"""Second batch of insight builders (bilingual): health, remedy types, relationships, careers, lucky guide, numerology."""
from __future__ import annotations

from core.i18n import L, T, loc, is_hi

from .constants import BENEFICS, DUSTHANA, PLANETS, SIGNS, SIGN_LORDS
from .insights import Insight, _res, hname, ordinal, planet_insight, planet_remedy_lines, house_insight
from .interpret import house_report, planet_score, strength_label
from .knowledge import SIGN_KB, PLANET_KB
from .knowledge2 import CAREER_BY_PLANET, HOUSE_ADVICE, PLANET_HEALTH, REMEDY_GUIDE, SIGN_ADVICE
from .models import Chart
from .rebuild import rebuildable
from .remedies import REMEDY


@rebuildable
def health_planet_insight(chart: Chart, p: str) -> Insight:
    body, risk, care = PLANET_HEALTH[p]
    base = planet_insight(chart, p)
    weak = planet_score(chart, p) <= -1 or chart.planets[p].house in DUSTHANA or chart.planets[p].combust
    return Insight(T("{p} - body areas & wellness tendencies", "{p} - शरीर के क्षेत्र और स्वास्थ्य प्रवृत्तियाँ", p=p), T("Traditionally linked with: {b}.", "परंपरागत रूप से जुड़ा: {b}।", b=body), base.yours,
                   [L("Placement is supportive, so this area tends to stay robust with normal care.", "स्थिति सहायक है, इसलिए सामान्य देखभाल से यह क्षेत्र मजबूत रहता है।")] if not weak else [L("Awareness helps: you know where to be careful.", "जागरूकता मदद करती है: आप जानते हैं कहाँ सावधानी रखनी है।")],
                   [T("Tendency when stressed or weak: {r}.", "तनाव या कमज़ोरी में प्रवृत्ति: {r}।", r=risk)] if weak else [L("No special weakness shown - lifestyle matters more than the chart.", "कोई विशेष कमज़ोरी नहीं - कुंडली से अधिक जीवनशैली मायने रखती है।")],
                   L("Example: weak Saturn people often notice stiff joints or fatigue first when overworked.", "उदाहरण: कमज़ोर शनि वाले लोग अधिक काम करने पर पहले जोड़ों की जकड़न या थकान महसूस करते हैं।"),
                   [L("This is a tendency, not a diagnosis. See a doctor for any symptom.", "यह प्रवृत्ति है, निदान नहीं। किसी भी लक्षण पर डॉक्टर से मिलें।")], planet_remedy_lines(p, chart)[:3], [care],
                   _res(L("steadier energy and fewer avoidable health dips", "स्थिर ऊर्जा और कम टाले जा सकने वाले स्वास्थ्य उतार-चढ़ाव"), L("stress showing up first in this body area", "तनाव सबसे पहले इसी शरीर क्षेत्र में दिखना")),
                   L("Each planet traditionally rules body areas; we mark a planet 'weak' when it is challenged, in a dusthana or combust. Never a medical diagnosis.", "हर ग्रह परंपरा से शरीर के क्षेत्रों का कारक है; ग्रह के कमज़ोर, दुःस्थान में या अस्त होने पर उसे 'कमज़ोर' माना जाता है। यह चिकित्सकीय निदान नहीं है।"))


@rebuildable
def remedy_type_insight(kind: str, detail: str = "") -> Insight:
    g = REMEDY_GUIDE[kind]
    return Insight(T("About this remedy: {k}", "इस उपाय के बारे में: {k}", k=kind), g["what"], detail, [g["benefit"]], [g["drawback"]], g["example"], [g["precautions"]], [("practice", g["how"])],
                   [L("Combine any remedy with practical action - it works best as discipline, not as a substitute.", "किसी भी उपाय को व्यावहारिक कर्म के साथ जोड़ें - यह अनुशासन के रूप में सबसे अच्छा काम करता है, विकल्प के रूप में नहीं।")],
                   _res(g["benefit"], g["drawback"]), L("A remedy is a traditional practice linked to a planet; its value is mostly discipline, faith and calm.", "उपाय किसी ग्रह से जुड़ी पारंपरिक साधना है; इसका मूल्य मुख्यतः अनुशासन, श्रद्धा और शांति में है।"))


@rebuildable
def sade_sati_insight() -> Insight:
    return Insight(L("Understanding Sade Sati & Dhaiya", "साढ़े साती और ढैया को समझें"),
                   L("Sade Sati is Saturn's ~7.5-year transit over the 12th, 1st and 2nd signs from your natal Moon; Dhaiya (Kantaka/Ashtama) is Saturn in the 4th or 8th from the Moon (~2.5 years).",
                     "साढ़े साती शनि का आपके जन्म चंद्र से 12वीं, 1ली और 2री राशि पर लगभग 7.5 वर्ष का गोचर है; ढैया (कंटक/अष्टम) चंद्र से 4थी या 8वीं राशि में शनि (~2.5 वर्ष) है।"), "",
                   [L("Builds discipline, maturity and long-term strength", "अनुशासन, परिपक्वता और दीर्घकालिक शक्ति बनाती है"), L("Many people achieve lasting growth after it", "कई लोग इसके बाद स्थायी उन्नति पाते हैं")],
                   [L("Delays, fatigue, expenses and heavy responsibilities", "देरी, थकान, खर्च और भारी ज़िम्मेदारियाँ"), L("Emotional strain, especially in the peak phase", "भावनात्मक तनाव, विशेषकर चरम चरण में")],
                   L("A person in Sade Sati may feel work is slow and relationships need patience - but those who stay consistent often emerge with a stronger career.", "साढ़े साती में काम धीमा और संबंधों में धैर्य की ज़रूरत लग सकती है - पर जो निरंतर रहते हैं वे अक्सर मजबूत करियर के साथ निकलते हैं।"),
                   [L("Avoid shortcuts, ego fights and big risks", "शॉर्टकट, अहं के झगड़े और बड़े जोखिम से बचें"), L("Protect sleep, joints and finances", "नींद, जोड़ों और धन की रक्षा करें")],
                   [("prayer", L("Saturday Hanuman/Shani prayers", "शनिवार को हनुमान/शनि प्रार्थना")), ("charity", L("Donate black sesame, oil or blankets", "काले तिल, तेल या कंबल दान करें")), ("practice", L("Serve elders/workers", "बुज़ुर्गों/कामगारों की सेवा करें")),
                    ("mantra", "ॐ प्रां प्रीं प्रौं सः शनैश्चराय नमः" if is_hi() else "Om Praam Preem Praum Sah Shanaishcharaya Namah")],
                   [L("Keep promises and be punctual", "वादे निभाएँ और समय के पाबंद रहें"), L("Strict routine, savings buffer, steady skill-building", "सख़्त दिनचर्या, बचत का भंडार और लगातार कौशल-विकास")],
                   _res(L("a calmer, more disciplined phase and lasting growth afterwards", "शांत, अनुशासित चरण और उसके बाद स्थायी उन्नति"), L("delays and stress feeling heavier than necessary", "देरी और तनाव ज़रूरत से भारी लगना")),
                   L("We scan Saturn's sign against your natal Moon sign across your whole life and merge the retrograde re-entries into single cycles.", "हम पूरे जीवन में शनि की राशि को आपकी जन्म चंद्र राशि से मिलाते हैं और वक्री पुनः-प्रवेश को एक चक्र में जोड़ देते हैं।"))


@rebuildable
def timing_insight() -> Insight:
    return Insight(L("How traditional marriage timing works", "विवाह का पारंपरिक समय कैसे देखा जाता है"),
                   L("Marriage windows are periods where both Mahadasha and Antardasha lords relate to the 7th house, 2nd house, Venus or Jupiter.", "विवाह के अवसर वे काल हैं जहाँ महादशा और अंतर्दशा दोनों के स्वामी सप्तम, द्वितीय भाव, शुक्र या गुरु से जुड़े हों।"), "",
                   [L("Gives a structured way to see favourable periods", "अनुकूल कालों को देखने का व्यवस्थित तरीका देता है")], [L("Timing rules cannot guarantee events", "समय के नियम घटनाओं की गारंटी नहीं दे सकते"), L("Birth-time errors shift all dates", "जन्म-समय की गलती सभी तिथियाँ बदल देती है")],
                   L("A Venus-Jupiter period often coincides with serious relationship decisions.", "शुक्र-गुरु काल अक्सर संबंधों के गंभीर निर्णयों के साथ आता है।"),
                   [L("Don't rush into marriage only because a window is open", "केवल अवसर खुला होने से विवाह में जल्दबाज़ी न करें"), L("Match character, values and health first", "पहले स्वभाव, मूल्य और स्वास्थ्य का मिलान करें")],
                   [("prayer", L("Venus prayers on Fridays; Jupiter on Thursdays", "शुक्रवार को शुक्र, गुरुवार को गुरु की प्रार्थना"))], [L("Use windows as a planning hint, not a deadline", "अवसरों को योजना का संकेत मानें, समय-सीमा नहीं")],
                   _res(L("calm, well-considered decisions", "शांत और सोच-समझकर लिए निर्णय"), L("pressure-driven choices you may regret", "दबाव में लिए निर्णय जिन पर पछतावा हो")),
                   L("We list dasha-antardasha periods where both lords are marriage significators in the next 15 years.", "हम अगले 15 वर्षों में वे दशा-अंतर्दशा काल गिनते हैं जिनके दोनों स्वामी विवाह कारक हों।"))


@rebuildable
def partner_insight(chart: Chart) -> Insight:
    s7 = chart.house_sign(7); lord = chart.house_lord(7); lp = chart.planets[lord]
    k = SIGN_KB[s7]
    good = [T("Partner qualities suggested by {s}: {q}", "{s} से सुझाए जीवनसाथी के गुण: {q}", s=SIGNS[s7][0], q=k[1]), T("7th lord {l} in house {h} ({d})", "सप्तमेश {l} भाव {h} में ({d})", l=lord, h=lp.house, d=lp.dignity if lp.dignity != "-" else "node")]
    bad = [T("Possible challenges: {c}", "संभावित चुनौतियाँ: {c}", c=k[2])]
    if house_report(chart, 7)["label"] == "needs care": bad.append(L("7th house needs care: relationships need patience and clear communication.", "सप्तम भाव को ध्यान चाहिए: संबंधों में धैर्य और स्पष्ट संवाद ज़रूरी है।"))
    if lp.house in DUSTHANA: bad.append(L("7th lord in a dusthana: delays or friction in partnership; slow, mature bonding often works better.", "सप्तमेश दुःस्थान में: साझेदारी में देरी या घर्षण; धीमा, परिपक्व जुड़ाव अक्सर बेहतर रहता है।"))
    for p in chart.in_house(7):
        if p in BENEFICS: good.append(T("{p} in the 7th house: a supportive influence on the partner/partnership.", "{p} सप्तम भाव में: साथी/साझेदारी पर सहायक प्रभाव।", p=p))
        else: bad.append(T("{p} in the 7th house: an intense or demanding influence on the partner/partnership.", "{p} सप्तम भाव में: साथी/साझेदारी पर तीव्र या माँग वाला प्रभाव।", p=p))
    return Insight(L("Ideal partner profile & relationship style", "आदर्श जीवनसाथी और संबंध शैली"), L("The 7th house sign, its lord, Venus and Jupiter describe the partner's likely nature and how you relate.", "सप्तम भाव की राशि, उसका स्वामी, शुक्र और गुरु साथी का संभावित स्वभाव और आपके संबंध का ढंग बताते हैं।"),
                   T("7th house {s}, lord {l}.", "सप्तम भाव {s}, स्वामी {l}।", s=SIGNS[s7][0], l=lord), good, bad, k[3],
                   [L("Judge character over chemistry; don't ignore repeated red flags.", "आकर्षण से अधिक चरित्र परखें; बार-बार दिखते चेतावनी संकेतों को अनदेखा न करें।"), SIGN_ADVICE[s7][0]], planet_remedy_lines("Venus", chart)[:3], [HOUSE_ADVICE[7][1], SIGN_ADVICE[s7][1]],
                   _res(L("a more compatible, steadier partnership", "अधिक अनुकूल और स्थिर साझेदारी"), L("repeating the same relationship patterns", "वही संबंध-पैटर्न दोहराना")),
                   L("We read the 7th house sign and lord, planets in the 7th, and Venus/Jupiter as relationship significators.", "हम सप्तम भाव की राशि और स्वामी, सप्तम में ग्रह तथा संबंध-कारक शुक्र/गुरु को पढ़ते हैं।"))


@rebuildable
def career_fields_insight(chart: Chart) -> Insight:
    s10 = chart.house_sign(10); lord10 = SIGN_LORDS[s10]
    cands = [(lord10, T("10th lord {p}", "दशमेश {p}", p=lord10))]
    cands += [(p, T("{p} in the 10th house", "{p} दशम भाव में", p=p)) for p in chart.in_house(10) if p in CAREER_BY_PLANET]
    strong = sorted((p for p in CAREER_BY_PLANET if p in chart.planets and planet_score(chart, p) >= 2), key=lambda p: -planet_score(chart, p))[:2]
    cands += [(p, T("strong {p}", "मजबूत {p}", p=p)) for p in strong]
    seen, good = set(), []
    for p, why in cands:
        if p in seen: continue
        seen.add(p); good.append(f"{CAREER_BY_PLANET[p]} ({why})")
    weak = [p for p in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn") if planet_score(chart, p) <= -1]
    bad = [T("Fields tied to a challenged {p} (e.g. {f}) need extra skill-building and patience.", "कमज़ोर {p} से जुड़े क्षेत्रों (जैसे {f}) में अतिरिक्त कौशल और धैर्य चाहिए।", p=p, f=CAREER_BY_PLANET[p].split(",")[0]) for p in weak[:3]] or [L("No field is strongly blocked.", "कोई क्षेत्र पूरी तरह अवरुद्ध नहीं है।")]
    return Insight(L("Suitable career fields", "उपयुक्त करियर क्षेत्र"), L("The 10th house sign, its lord, planets in the 10th and your strongest planets point to natural fields.", "दशम भाव की राशि, उसका स्वामी, दशम के ग्रह और आपके सबसे मजबूत ग्रह स्वाभाविक क्षेत्र बताते हैं।"),
                   T("10th house {s}, lord {l}.", "दशम भाव {s}, स्वामी {l}।", s=SIGNS[s10][0], l=lord10), good, bad,
                   L("A strong Mercury + 10th lord in Gemini/Virgo often fits business, analytics or writing; a strong Mars fits engineering, sport or defence.", "मिथुन/कन्या में मजबूत बुध + दशमेश अक्सर व्यापार, विश्लेषण या लेखन के अनुकूल होता है; मजबूत मंगल इंजीनियरिंग, खेल या रक्षा के अनुकूल।"),
                   [L("Chart suggests aptitude, not destiny - skills and market matter more.", "कुंडली रुझान बताती है, भाग्य नहीं - कौशल और बाज़ार अधिक मायने रखते हैं।"), L("Avoid switching fields repeatedly in a short period.", "कम समय में बार-बार क्षेत्र न बदलें।")],
                   planet_remedy_lines(lord10, chart)[:3], [L("Build one strong skill in the best-fit field; add a second after 2-3 years.", "सबसे उपयुक्त क्षेत्र में एक मजबूत कौशल बनाएँ; 2-3 वर्ष बाद दूसरा जोड़ें।")],
                   _res(L("faster growth by working with your natural strengths", "अपनी स्वाभाविक शक्तियों के साथ काम करके तेज़ उन्नति"), L("slower progress when fighting your natural grain", "स्वभाव के विरुद्ध चलने पर धीमी प्रगति")),
                   L("We combine the 10th sign/lord, planets in the 10th and your strongest planets, mapped to traditional fields of each planet.", "हम दशम राशि/स्वामी, दशम के ग्रह और सबसे मजबूत ग्रहों को उनके पारंपरिक क्षेत्रों से मिलाते हैं।"))


@rebuildable
def lucky_insight(chart: Chart) -> Insight:
    from .life import functional_nature
    from .knowledge2 import PLANET_LUCK
    lag, moon = SIGN_LORDS[chart.lagna_sign], SIGN_LORDS[chart.moon.sign]
    helpers = [p for p in dict.fromkeys([lag, moon] + [q for q in PLANETS if q not in ("Rahu", "Ketu") and functional_nature(chart, q)[0] == "benefic"]) if p in PLANET_LUCK]
    avoid = [q for q in PLANETS if q in PLANET_LUCK and q not in ("Rahu", "Ketu") and functional_nature(chart, q)[0] == "malefic"]
    good = [T("{p}: colours {c}; numbers {n}; direction {d}; metal {m}; day {day}", "{p}: रंग {c}; अंक {n}; दिशा {d}; धातु {m}; दिन {day}", p=p, c=PLANET_LUCK[p]["colour"], n=PLANET_LUCK[p]["numbers"], d=PLANET_LUCK[p]["direction"], m=PLANET_LUCK[p]["metal"], day=REMEDY[p]["day"]) for p in helpers[:4]]
    bad = [T("Use sparingly: {c} ({p} rules only difficult houses for your Lagna)", "कम उपयोग करें: {c} ({p} आपके लग्न के लिए केवल कठिन भावों का स्वामी है)", c=PLANET_LUCK[p]["colour"], p=p) for p in avoid[:3]] or [L("No colour needs avoiding strictly.", "किसी रंग से सख़्ती से बचने की ज़रूरत नहीं।")]
    return Insight(L("Lucky guide: colours, numbers, days, directions", "शुभ मार्गदर्शन: रंग, अंक, दिन, दिशाएँ"), L("Derived from your Lagna lord, Moon-sign lord and functional benefics - supportive planets' tokens.", "आपके लग्नेश, चंद्र-राशि स्वामी और शुभ कारक ग्रहों से - सहायक ग्रहों के प्रतीक।"),
                   T("Lagna lord {a}; Moon-sign lord {b}.", "लग्नेश {a}; चंद्र-राशि स्वामी {b}।", a=lag, b=moon), good, bad,
                   L("Wearing or using a helpful colour (e.g. yellow for Jupiter) is a gentle habit that reminds you of that planet's discipline.", "सहायक रंग (जैसे गुरु के लिए पीला) पहनना या उपयोग करना उस ग्रह के अनुशासन की याद दिलाने वाली सौम्य आदत है।"),
                   [L("Colours/numbers are cultural tools, not guarantees; never spend heavily on them.", "रंग/अंक सांस्कृतिक साधन हैं, गारंटी नहीं; इन पर भारी खर्च न करें।")],
                   [("practice", L("Wear the colour on its day", "उस दिन वही रंग पहनें")), ("practice", L("Place a small item in the matching direction", "संबंधित दिशा में एक छोटी वस्तु रखें"))],
                   [L("Choose habits (not purchases) first - routine matters more than colour.", "पहले आदतें चुनें (खरीदारी नहीं) - रंग से अधिक दिनचर्या मायने रखती है।")],
                   _res(L("a small daily reminder that keeps you disciplined", "अनुशासित रखने वाली छोटी दैनिक याद"), L("spending on tokens without changing habits gives little", "आदतें बदले बिना प्रतीकों पर खर्च का लाभ कम है")),
                   L("We take your Lagna lord, Moon-sign lord and functional benefics and list their traditional colour, number, direction, metal and day.", "हम आपके लग्नेश, चंद्र-राशि स्वामी और शुभ कारकों का पारंपरिक रंग, अंक, दिशा, धातु और दिन सूचीबद्ध करते हैं।"))


@rebuildable
def number_insight(n: int, label: str, extra: str = "") -> Insight:
    from .numerology_kb import NUM_KB
    k = NUM_KB.get(n) if n in NUM_KB else NUM_KB[n % 9 or 9]
    planet = k["planet"]
    rem = planet_remedy_lines(planet)[:4]
    lucky = T("Lucky: colours {c}; day {d}; direction {dr}; metal {m}; gem (tradition) {g}", "शुभ: रंग {c}; दिन {d}; दिशा {dr}; धातु {m}; रत्न (परंपरा) {g}", c=k["colour"], d=k["day"], dr=k["direction"], m=k["metal"], g=k["gem"])
    return Insight(f"{loc(label)}: {n} - {k['title']}", k["traits"], T("Ruled by {p}. {e}", "स्वामी {p}। {e}", p=planet, e=extra).strip(), k["good"], k["bad"], k["example"], k["precautions"],
                   rem + [("practice", lucky)], list(k["improve"]) + [T("Suitable fields: {c}", "उपयुक्त क्षेत्र: {c}", c=k["careers"])], _res(k["good"][0], k["bad"][0]),
                   L("Numbers 1-9 are reduced sums (master numbers 11/22/33 are kept). Each number is linked to a ruling planet, which gives its traits and remedies.", "अंक 1-9 जोड़कर घटाए जाते हैं (11/22/33 मास्टर अंक रखे जाते हैं)। हर अंक एक स्वामी ग्रह से जुड़ा है, जो उसके गुण और उपाय देता है।"))


@rebuildable
def grid_insight(dob) -> Insight:
    from .numerology import lo_shu
    from .numerology_kb import GRID_KB, PLANES
    g = lo_shu(dob)
    good = [T("{n} (x{c}): {m}", "{n} (x{c}): {m}", n=n, c=g["counts"][n], m=GRID_KB[n][0]) for n in g["present"]]
    good += [T("Complete line - {k}: strength in {s}", "पूरी रेखा - {k}: {s} में शक्ति", k=loc(k.split(" (")[0]), s=PLANES[k][1]) for k, v in g["lines"].items() if v]
    bad = [T("Missing {n}: {m}", "अनुपस्थित {n}: {m}", n=n, m=GRID_KB[n][1]) for n in g["missing"]] + [T("{n} repeated 3+ times: {m}", "{n} 3+ बार: {m}", n=n, m=GRID_KB[n][2]) for n in g["repeated"]]
    bad += [T("Empty line - {k}: {m}", "खाली रेखा - {k}: {m}", k=loc(k.split(" (")[0]), m=PLANES[k][2] + ". " + PLANES[k][3]) for k, v in g["empty"].items() if v]
    none = L("none", "कोई नहीं")
    return Insight(L("Lo Shu Grid (from your date of birth)", "लो शू ग्रिड (आपकी जन्म तिथि से)"),
                   L("The Lo Shu grid places the digits of your birth date (plus driver and conductor numbers) in a 3x3 magic square. Present numbers show strengths, missing numbers show areas to develop.",
                     "लो शू ग्रिड आपकी जन्म तिथि के अंकों (साथ में मूलांक और भाग्यांक) को 3x3 जादुई वर्ग में रखता है। उपस्थित अंक शक्तियाँ और अनुपस्थित अंक विकसित करने योग्य क्षेत्र बताते हैं।"),
                   T("Driver {d}, conductor {c}; missing: {m}.", "मूलांक {d}, भाग्यांक {c}; अनुपस्थित: {m}।", d=g["driver"], c=g["conductor"], m=", ".join(map(str, g["missing"])) or none), good, bad or [L("No missing numbers.", "कोई अंक अनुपस्थित नहीं।")],
                   L("Missing 5 often shows up as emotional imbalance under pressure; a repeated 1 shows a strong, sometimes dominant, identity.", "5 की कमी अक्सर दबाव में भावनात्मक असंतुलन के रूप में दिखती है; 1 का दोहराव मज़बूत, कभी-कभी हावी पहचान दिखाता है।"),
                   [T("Repeated numbers amplify traits - watch: {w}", "दोहराए अंक गुणों को बढ़ाते हैं - ध्यान दें: {w}", w="; ".join(GRID_KB[n][2] for n in g["repeated"])) if g["repeated"] else L("Keep balance; no number is overloaded.", "संतुलन रखें; कोई अंक अधिक नहीं है।")],
                   [("practice", T("For missing {n}: {m}", "अनुपस्थित {n} के लिए: {m}", n=n, m=GRID_KB[n][3])) for n in g["missing"]][:4], [L("Build habits for each missing number - small daily practices work best.", "हर अनुपस्थित अंक के लिए आदतें बनाएँ - छोटी दैनिक साधनाएँ सबसे अच्छी रहती हैं।")],
                   _res(L("balanced strengths and fewer blind spots", "संतुलित शक्तियाँ और कम अंध-बिंदु"), L("blind spots staying unaddressed", "अंध-बिंदु अनदेखे रह जाना")),
                   L("We count the digits of DOB (ignoring zeros) plus driver and conductor numbers and place them in the 3x3 Lo Shu square; lines are checked for completeness.", "हम जन्म तिथि के अंक (शून्य छोड़कर) और मूलांक-भाग्यांक गिनकर 3x3 लो शू वर्ग में रखते हैं; रेखाओं की पूर्णता जाँची जाती है।"))


@rebuildable
def pinnacle_insight(p: dict) -> Insight:
    from .numerology_kb import NUM_KB
    k = number_insight(p["pinnacle"], T("Stage {s} pinnacle", "चरण {s} शिखर", s=p["stage"]))
    ch = p["challenge"]
    span = T("age {a}-{b}", "आयु {a}-{b}", a=p["age_from"], b=p["age_to"]) if p["age_to"] is not None else T("age {a} onwards", "आयु {a} से आगे", a=p["age_from"])
    chk = NUM_KB.get(ch or 9)
    k.yours = T("{sp} ({y1}{y2}). Challenge number {c}: lesson around {t}.", "{sp} ({y1}{y2})। चुनौती अंक {c}: सीख - {t}।", sp=span, y1=p["year_from"], y2=("-" + str(p["year_to"])) if p["year_to"] else "+", c=ch, t=chk["title"].lower() if ch else L("balance", "संतुलन"))
    k.bad = k.bad + [T("Challenge {c}: {b}", "चुनौती {c}: {b}", c=ch, b=chk["bad"][0] if ch else L("none - smoother stage", "कोई नहीं - सहज चरण"))]
    return k


@rebuildable
def overall_match_insight(total: float) -> Insight:
    from .compatibility import verdict
    ok = total >= 18
    return Insight(T("Overall matching: {t}/36", "कुल मिलान: {t}/36", t=f"{total:g}"), L(verdict(total), {"Excellent match": "उत्कृष्ट मिलान", "Very good match": "बहुत अच्छा मिलान", "Acceptable match (18+ is the traditional minimum)": "स्वीकार्य मिलान (परंपरागत न्यूनतम 18)",
                   "Below the traditional minimum of 18 - needs careful consideration": "परंपरागत न्यूनतम 18 से कम - सावधानी से विचार करें"}.get(verdict(total), "")), "",
                   [L("Compatible on many traditional factors", "कई पारंपरिक कारकों पर अनुकूल")] if ok else [L("Some strengths exist even if total is lower", "कुल कम होने पर भी कुछ शक्तियाँ हैं")],
                   [L("Lower scores point to areas needing conscious work", "कम अंक सचेत प्रयास वाले क्षेत्र दिखाते हैं")] if total < 25 else [L("No major red flag by score alone", "केवल अंकों से कोई बड़ा खतरा नहीं")],
                   L("A 28/36 couple with a Nadi dosha may still need medical compatibility checks; a 20/36 couple with great communication may do very well.", "नाड़ी दोष वाले 28/36 जोड़े को भी स्वास्थ्य संबंधी जाँच की ज़रूरत हो सकती है; अच्छे संवाद वाला 20/36 जोड़ा बहुत अच्छा कर सकता है।"),
                   [L("Never decide a relationship by score alone", "केवल अंकों से संबंध का निर्णय न करें"), L("Check values, health, finances and family compatibility", "मूल्य, स्वास्थ्य, आर्थिक स्थिति और पारिवारिक अनुकूलता जाँचें")],
                   [("practice", L("Traditional shanti rituals only if your family follows them", "पारंपरिक शांति अनुष्ठान केवल यदि आपका परिवार मानता हो"))],
                   [L("Regular honest conversations", "नियमित ईमानदार बातचीत"), L("Shared goals and routines", "साझा लक्ष्य और दिनचर्या"), L("Premarital counselling if useful", "उपयोगी हो तो विवाह-पूर्व परामर्श")],
                   _res(L("a relationship built on understanding, not just points", "अंकों से नहीं, समझ पर बना संबंध"), L("relying on the score and missing real incompatibilities", "अंकों पर निर्भर रहकर वास्तविक असंगतियाँ चूक जाना")),
                   L("The eight koots add up to 36 points; 18 is the traditional minimum.", "आठ कूट मिलकर 36 अंक बनाते हैं; 18 परंपरागत न्यूनतम है।"))
