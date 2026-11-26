"""English / Hindi engine.

* t("Label")            - UI labels via the HI table below
* L("English", "हिंदी") - inline bilingual text at the call site
* T("tpl", "टेम्पलेट", **kw) - bilingual template; names (planets, signs...) are localised automatically,
                          integer kwargs also get an English-ordinal twin `{k_o}`
* Bi(en, "NAME")        - bilingual knowledge tables (Hindi lives in astrology/hindi_kb*.py, merged leaf-by-leaf
                          over the English so any missing Hindi falls back to English instead of crashing)
Switch language anywhere with the L key (see core/navigation.py)."""
from __future__ import annotations

import importlib

from astrology.constants import NAKSHATRAS, PLANET_INFO, SIGNS

_lang = "en"


def set_language(lang: str) -> None:
    global _lang
    _lang = lang if lang in ("en", "hi") else "en"


def language() -> str:
    return _lang


def is_hi() -> bool:
    return _lang == "hi"


def toggle() -> str:
    set_language("hi" if _lang == "en" else "en")
    return _lang


# ---------------------------------------------------------------- names
NAMES_HI: dict[str, str] = {
    **{p: v[1] for p, v in PLANET_INFO.items()},
    **{s[0]: s[2] for s in SIGNS}, **{n[0]: n[1] for n in NAKSHATRAS},
    "exalted": "उच्च", "debilitated": "नीच", "own": "स्वराशि", "friend": "मित्र राशि", "enemy": "शत्रु राशि", "neutral": "सम", "-": "-", "node": "छाया ग्रह",
    "strong": "मजबूत", "moderate": "मध्यम", "challenged": "कमज़ोर", "supported": "सहायक", "mixed": "मिश्रित", "needs care": "ध्यान की ज़रूरत",
    "good": "अच्छा", "tough": "कठिन", "benefic": "शुभ", "malefic": "अशुभ", "mild malefic": "हल्का अशुभ",
    "favourable": "अनुकूल", "demanding": "कठिन", "supportive": "सहायक", "testing": "परीक्षा वाला",
    "Monday": "सोमवार", "Tuesday": "मंगलवार", "Wednesday": "बुधवार", "Thursday": "गुरुवार", "Friday": "शुक्रवार", "Saturday": "शनिवार", "Sunday": "रविवार",
    "Mahadasha": "महादशा", "Antardasha": "अंतर्दशा", "Pratyantardasha": "प्रत्यंतर दशा", "Lagna": "लग्न",
    "Career & Status": "करियर और प्रतिष्ठा", "Wealth & Savings": "धन और बचत", "Love & Marriage": "प्रेम और विवाह", "Health & Vitality": "स्वास्थ्य और ऊर्जा",
    "Education & Intellect": "शिक्षा और बुद्धि", "Home & Family": "घर और परिवार", "Mind & Spirituality": "मन और अध्यात्म", "Courage & Effort": "साहस और प्रयास",
    "Pratipada": "प्रतिपदा", "Dwitiya": "द्वितीया", "Tritiya": "तृतीया", "Chaturthi": "चतुर्थी", "Panchami": "पंचमी", "Shashthi": "षष्ठी", "Saptami": "सप्तमी",
    "Ashtami": "अष्टमी", "Navami": "नवमी", "Dashami": "दशमी", "Ekadashi": "एकादशी", "Dwadashi": "द्वादशी", "Trayodashi": "त्रयोदशी", "Chaturdashi": "चतुर्दशी",
    "Purnima": "पूर्णिमा", "Amavasya": "अमावस्या", "Shukla (waxing)": "शुक्ल (बढ़ता)", "Krishna (waning)": "कृष्ण (घटता)",
    "Vishkambha": "विष्कम्भ", "Priti": "प्रीति", "Ayushman": "आयुष्मान", "Saubhagya": "सौभाग्य", "Shobhana": "शोभन", "Atiganda": "अतिगण्ड", "Sukarma": "सुकर्मा",
    "Dhriti": "धृति", "Shula": "शूल", "Ganda": "गण्ड", "Vriddhi": "वृद्धि", "Dhruva": "ध्रुव", "Vyaghata": "व्याघात", "Harshana": "हर्षण", "Vajra": "वज्र",
    "Siddhi": "सिद्धि", "Vyatipata": "व्यतीपात", "Variyana": "वरीयान", "Parigha": "परिघ", "Shiva": "शिव", "Siddha": "सिद्ध", "Sadhya": "साध्य", "Shubha": "शुभ",
    "Shukla": "शुक्ल", "Brahma": "ब्रह्म", "Indra": "इन्द्र", "Vaidhriti": "वैधृति",
    "Bava": "बव", "Balava": "बालव", "Kaulava": "कौलव", "Taitila": "तैतिल", "Gara": "गर", "Vanija": "वणिज", "Vishti (Bhadra)": "विष्टि (भद्रा)",
    "Kimstughna": "किंस्तुघ्न", "Shakuni": "शकुनि", "Chatushpada": "चतुष्पद", "Naga": "नाग",
    "Udveg": "उद्वेग", "Char": "चर", "Labh": "लाभ", "Amrit": "अमृत", "Kaal": "काल", "Rog": "रोग",
    "Deva": "देव", "Manushya": "मनुष्य", "Rakshasa": "राक्षस", "Adi": "आदि", "Madhya": "मध्य", "Antya": "अन्त्य",
    "Brahmin": "ब्राह्मण", "Kshatriya": "क्षत्रिय", "Vaishya": "वैश्य", "Shudra": "शूद्र",
    "Jalachara": "जलचर", "Manava": "मानव", "Vanachara": "वनचर", "Keeta": "कीट",
    "Mental plane": "मानसिक तल", "Emotional plane": "भावनात्मक तल", "Practical plane": "व्यावहारिक तल", "Thought line": "विचार रेखा", "Will line": "इच्छा रेखा", "Action line": "कर्म रेखा", "Determination": "दृढ़ता", "Compassion": "करुणा",
    "Raj Yoga": "राज योग", "Dhan Yoga": "धन योग", "Gajakesari Yoga": "गजकेसरी योग", "Budhaditya Yoga": "बुधादित्य योग", "Ruchaka Yoga (Pancha Mahapurusha)": "रुचक योग (पंच महापुरुष)",
    "Bhadra Yoga (Pancha Mahapurusha)": "भद्र योग (पंच महापुरुष)", "Hamsa Yoga (Pancha Mahapurusha)": "हंस योग (पंच महापुरुष)", "Malavya Yoga (Pancha Mahapurusha)": "मालव्य योग (पंच महापुरुष)",
    "Shasha Yoga (Pancha Mahapurusha)": "शश योग (पंच महापुरुष)", "Vipreet Raj Yoga": "विपरीत राज योग", "Neecha Bhanga Raj Yoga": "नीच भंग राज योग", "Mangal (Kuja) Dosha": "मंगल (कुज) दोष",
    "Kaal Sarp Dosha": "काल सर्प दोष", "Pitra Dosha (indications)": "पितृ दोष (संकेत)", "Guru Chandal Yoga": "गुरु चांडाल योग", "Vish Yoga (Saturn-Moon)": "विष योग (शनि-चंद्र)", "Afflicted Saturn in 1/7/8": "1/7/8 में पीड़ित शनि",
    "Your Lagna (personality)": "आपका लग्न (व्यक्तित्व)", "Your Moon sign (mind)": "आपकी चंद्र राशि (मन)", "Your birth star": "आपका जन्म नक्षत्र", "Your Lagna (rising sign)": "आपका लग्न (उदय राशि)",
    "Your Moon nakshatra (birth star)": "आपका चंद्र नक्षत्र (जन्म तारा)", "Your Lagna nakshatra": "आपका लग्न नक्षत्र", "Your Sun nakshatra": "आपका सूर्य नक्षत्र", "Your Sun sign (soul)": "आपकी सूर्य राशि (आत्मा)",
    "Previous Mahadasha (lessons you carry)": "पिछली महादशा (जो सीख आप साथ ले चलते हैं)", "Next Mahadasha (prepare now)": "अगली महादशा (अभी तैयारी करें)", "Sign": "राशि", "Number": "अंक", "Birth number": "मूलांक", "Life Path": "भाग्यांक",
    "Expression": "अभिव्यक्ति अंक", "Soul Urge": "आत्मा की इच्छा अंक", "Personality": "व्यक्तित्व अंक", "Maturity": "परिपक्वता अंक",
    "full": "पूर्ण", "partial": "आंशिक", "mitigated": "शमित", "Mantra": "मंत्र", "Fasting": "व्रत", "Charity": "दान", "Gemstone": "रत्न", "Rudraksha": "रुद्राक्ष", "Prayer": "प्रार्थना", "Auspicious days": "शुभ दिन",
    "Janma": "जन्म", "Sampat": "संपत", "Vipat": "विपत", "Kshema": "क्षेम", "Pratyak": "प्रत्यक", "Sadhana": "साधना", "Naidhana": "नैधन", "Mitra": "मित्र", "Parama Mitra": "परम मित्र", "challenging": "चुनौतीपूर्ण", "weak": "कमज़ोर",
    "Business / money matters": "व्यापार / धन संबंधी कार्य", "Study / exams / learning": "पढ़ाई / परीक्षा / सीखना", "Travel / journey": "यात्रा", "Marriage talk / relationships": "विवाह-वार्ता / संबंध",
    "Medical / health start": "चिकित्सा / स्वास्थ्य आरंभ", "Prayer / spiritual practice": "प्रार्थना / आध्यात्मिक साधना", "Hard work / discipline tasks": "कठिन परिश्रम / अनुशासन के कार्य",
    "Neecha Bhanga": "नीच भंग", "Kaal Sarp": "काल सर्प", "Pitra": "पितृ", "Guru Chandal": "गुरु चांडाल", "Vish": "विष", "Mangal": "मांगलिक", "Ruchaka": "रुचक", "Bhadra": "भद्र", "Hamsa": "हंस", "Malavya": "मालव्य", "Shasha": "शश",
    "Rahu Kaal": "राहु काल", "Yamaganda": "यमगण्ड", "Gulika Kaal": "गुलिक काल", "Abhijit Muhurat": "अभिजीत मुहूर्त",
}


HOUSE_NAMES_HI = {
    1: "तनु (स्वयं, शरीर, व्यक्तित्व)", 2: "धन (कमाई, वाणी, परिवार)", 3: "सहज (साहस, भाई-बहन, प्रयास)", 4: "सुख (घर, माता, मन की शांति)",
    5: "पुत्र (बुद्धि, संतान, रचनात्मकता)", 6: "रिपु (सेवा, ऋण, स्वास्थ्य समस्याएँ)", 7: "कलत्र (विवाह, साझेदारी)", 8: "आयु (परिवर्तन, दीर्घायु, बाधाएँ)",
    9: "धर्म (भाग्य, पिता, उच्च शिक्षा)", 10: "कर्म (करियर, प्रतिष्ठा, सार्वजनिक जीवन)", 11: "लाभ (आय, मित्र, इच्छापूर्ति)", 12: "व्यय (खर्च, विदेश, मोक्ष)",
}


def loc(v):
    """Localise a name-like value (planet, sign, nakshatra, dignity ...); anything else is returned unchanged."""
    if _lang == "hi" and isinstance(v, str):
        return NAMES_HI.get(v, v)
    return v


def ordinal_en(n: int) -> str:
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def L(en: str, hi: str) -> str:
    return hi if _lang == "hi" and hi else en


def T(en: str, hi: str = "", **kw) -> str:
    tpl = hi if (_lang == "hi" and hi) else en
    args = {}
    for k, v in kw.items():
        if isinstance(v, bool):
            args[k] = v
        elif isinstance(v, int):
            args[k] = v
            args[k + "_o"] = ordinal_en(v)
        elif isinstance(v, str):
            args[k] = loc(v)
        elif isinstance(v, (list, tuple)) and all(isinstance(x, str) for x in v):
            args[k] = ", ".join(loc(x) for x in v)
        else:
            args[k] = v
    try:
        return tpl.format(**args)
    except (KeyError, IndexError):
        return en.format(**{**args})


# ---------------------------------------------------------------- central phrase translation
_ORDER = None


def tr(text: str) -> str:
    """Translate static phrases inside a string (Hindi mode only). Longest phrase first."""
    global _ORDER
    if _lang != "hi" or not isinstance(text, str) or not text:
        return text
    from .phrases import PHRASES
    import re
    if _ORDER is None:
        keys = sorted((k for k in PHRASES if len(k) >= 10 or " " in k), key=len, reverse=True)
        _ORDER = re.compile("(?<![A-Za-z])(?:" + "|".join(re.escape(k) for k in keys) + ")(?![A-Za-z])")
    return _ORDER.sub(lambda m: PHRASES[m.group(0)], text)


MONTHS_HI = {"Jan": "जन", "Feb": "फ़र", "Mar": "मार्च", "Apr": "अप्रैल", "May": "मई", "Jun": "जून", "Jul": "जुलाई", "Aug": "अग", "Sep": "सित", "Oct": "अक्टू", "Nov": "नव", "Dec": "दिस",
             "January": "जनवरी", "February": "फ़रवरी", "March": "मार्च", "April": "अप्रैल", "June": "जून", "July": "जुलाई", "August": "अगस्त", "September": "सितंबर", "October": "अक्टूबर", "November": "नवंबर", "December": "दिसंबर"}


def hdate(text: str) -> str:
    """Hindi mode: localise English month names in a formatted date string."""
    if _lang != "hi" or not isinstance(text, str):
        return text
    import re
    return re.sub(r"\b(" + "|".join(sorted(MONTHS_HI, key=len, reverse=True)) + r")\b", lambda m: MONTHS_HI[m.group(1)], text)


def tr_exact(text):
    if _lang == "hi" and isinstance(text, str):
        from .phrases import PHRASES
        return NAMES_HI.get(text) or PHRASES.get(text) or text
    return text


# ---------------------------------------------------------------- UI label table
HI = {
    "NAMASTE": "नमस्ते", "Birth Details": "जन्म विवरण", "Main Menu": "मुख्य मेनू", "Exit": "बाहर निकलें", "Back": "वापस", "Home": "होम", "Refresh": "रीफ्रेश",
    "Choose your option": "अपना विकल्प चुनें", "Invalid option": "अमान्य विकल्प", "Language": "भाषा", "Notes": "नोट्स",
    "Complete Kundli": "संपूर्ण कुंडली", "General Astrology": "सामान्य ज्योतिष", "Career & Finance": "करियर और धन",
    "Health & Wellness": "स्वास्थ्य", "Love & Marriage": "प्रेम और विवाह", "Dasha & Antardasha": "दशा और अंतर्दशा",
    "Planetary Positions": "ग्रह स्थिति", "Yogas & Doshas": "योग और दोष", "Predictions & Transits": "भविष्यफल और गोचर",
    "Remedies & Recommendations": "उपाय और सुझाव", "Compatibility Analysis": "कुंडली मिलान", "Panchang": "पंचांग",
    "Numerology": "अंक ज्योतिष", "Save / Export Report": "रिपोर्ट सहेजें / निर्यात", "Profiles": "प्रोफ़ाइल",
    "Search Astrology": "ज्योतिष खोजें", "Settings": "सेटिंग्स", "Compare Charts": "कुंडलियों की तुलना",
    "⭐ Life Report & Guidance": "⭐ जीवन रिपोर्ट और मार्गदर्शन", "📚 Learn: Explain Everything": "📚 सीखें: सब कुछ समझें",
    "🕉 Today's Guide & Muhurat": "🕉 आज का मार्गदर्शन और मुहूर्त", "📝 My Notes": "📝 मेरे नोट्स",
    "View Lagna Chart": "लग्न कुंडली देखें", "View Navamsa Chart": "नवांश कुंडली देखें", "View Bhava Chart": "भाव चलित देखें",
    "View Planetary Positions": "ग्रह स्थिति देखें", "View 12 Houses": "12 भाव देखें", "View Nakshatra Details": "नक्षत्र विवरण देखें",
    "Career prospects": "करियर की संभावनाएँ", "Job opportunities (private sector)": "नौकरी के अवसर (निजी)", "Government / institutional work": "सरकारी / संस्थागत कार्य",
    "Business prospects": "व्यापार की संभावनाएँ", "Financial stability": "आर्थिक स्थिरता", "Education": "शिक्षा", "Foreign opportunities": "विदेश के अवसर",
    "Professional growth": "व्यावसायिक उन्नति", "Career-related Dasha": "करियर से जुड़ी दशा", "Suitable career fields for me": "मेरे लिए उपयुक्त करियर क्षेत्र",
    "Constitution & vitality overview": "स्वास्थ्य और ऊर्जा का सार", "Sixth house (strain, routine health)": "छठा भाव (तनाव, दैनिक स्वास्थ्य)",
    "Eighth house (chronic themes, transformation)": "आठवाँ भाव (दीर्घकालिक विषय, परिवर्तन)", "Twelfth house (rest, expenses, retreat)": "बारहवाँ भाव (विश्राम, खर्च)",
    "Planetary influences on wellness (all 9)": "स्वास्थ्य पर ग्रहों का प्रभाव (सभी 9)", "Traditional wellness practices": "पारंपरिक स्वास्थ्य उपाय",
    "Seventh house analysis": "सप्तम भाव विश्लेषण", "Venus & Jupiter analysis": "शुक्र और गुरु विश्लेषण", "Manglik Dosha": "मांगलिक दोष",
    "Navamsa interpretation": "नवांश फल", "Traditional marriage timing": "विवाह का पारंपरिक समय", "Ideal partner profile & relationship style": "आदर्श जीवनसाथी और संबंध शैली",
    "Relationship compatibility (second person)": "संबंध मिलान (दूसरा व्यक्ति)",
    "Current Dasha": "वर्तमान दशा", "View Complete Dasha Timeline": "संपूर्ण दशा समयरेखा", "Previous Dasha": "पिछली दशा", "Next Dasha": "अगली दशा",
    "Pratyantardasha (running antardasha)": "प्रत्यंतर दशा", "Dasha Interpretation": "दशा फल",
    "Yogas": "योग", "Doshas": "दोष", "Full rules for every combination checked": "हर संयोग के पूरे नियम", "Explain every combination (even if absent)": "हर संयोग समझाएँ (अनुपस्थित भी)",
    "Daily prediction": "दैनिक भविष्यफल", "Weekly prediction": "साप्ताहिक भविष्यफल", "Monthly prediction": "मासिक भविष्यफल", "Yearly prediction": "वार्षिक भविष्यफल",
    "Current planetary transits (Gochar)": "वर्तमान गोचर", "Saturn transit": "शनि गोचर", "Jupiter transit": "गुरु गोचर", "Rahu-Ketu transit": "राहु-केतु गोचर",
    "Sade Sati & Dhaiya": "साढ़े साती और ढैया", "Upcoming planetary movements": "आगामी ग्रह परिवर्तन", "Sade Sati / Dhaiya life timeline": "साढ़े साती / ढैया जीवन समयरेखा",
    "Mantra recommendations": "मंत्र सुझाव", "Traditional prayers & deities": "पारंपरिक प्रार्थना और देवता", "Fasting recommendations": "व्रत सुझाव",
    "Charity suggestions": "दान सुझाव", "Gemstone traditions": "रत्न परंपरा", "Auspicious days": "शुभ दिन", "Rudraksha information": "रुद्राक्ष जानकारी",
    "Guna Milan (Ashtakoota, 36 points)": "गुण मिलान (अष्टकूट, 36 अंक)", "Manglik compatibility": "मांगलिक मिलान", "Compare two charts": "दो कुंडलियों की तुलना", "Change second person": "दूसरा व्यक्ति बदलें",
    "Today's Panchang (birth place)": "आज का पंचांग (जन्म स्थान)", "Panchang for another date (noon, birth place)": "किसी अन्य तिथि का पंचांग", "Today's Panchang for another city": "किसी अन्य शहर का आज का पंचांग",
    "Choghadiya (day & night)": "चौघड़िया (दिन और रात)", "Planetary hours (Hora)": "ग्रह होरा", "Rahu Kaal / Yamaganda / Gulika": "राहु काल / यमगण्ड / गुलिक",
    "Muhurat helper: best time for an activity": "मुहूर्त सहायक: कार्य के लिए श्रेष्ठ समय",
    "🔢 Overview of all my numbers": "🔢 मेरे सभी अंकों का सार", "Birth (Psychic) number explained": "जन्मांक (मूलांक) की व्याख्या", "Life Path (Destiny) number explained": "भाग्यांक की व्याख्या",
    "Name numbers: Expression, Soul Urge, Personality, Maturity": "नामांक: अभिव्यक्ति, आत्मा की इच्छा, व्यक्तित्व, परिपक्वता", "Personal year / month / day cycles": "व्यक्तिगत वर्ष / माह / दिन",
    "Pinnacles & Challenges (life stages)": "शिखर और चुनौतियाँ (जीवन चरण)", "Lo Shu Grid (strengths & missing numbers)": "लो शू ग्रिड (शक्तियाँ और अनुपस्थित अंक)",
    "Lucky numbers, dates, colours": "शुभ अंक, तिथियाँ, रंग", "Name tester (compare spellings)": "नाम परीक्षक (वर्तनी की तुलना)", "Read any number 1-9, 11, 22, 33": "कोई भी अंक पढ़ें 1-9, 11, 22, 33",
    "Number compatibility with another person": "दूसरे व्यक्ति से अंक मिलान",
    "📊 Visual summary (charts)": "📊 चित्रात्मक सार (चार्ट)", "💪 What is STRONG in me": "💪 मुझमें क्या मजबूत है", "⚠ What is WEAK in me": "⚠ मुझमें क्या कमज़ोर है",
    "🛠 How to improve (by life area)": "🛠 सुधार कैसे करें (जीवन क्षेत्र अनुसार)", "💎 Gemstone guide - what to wear & why": "💎 रत्न मार्गदर्शन - क्या पहनें और क्यों",
    "✅ Do's & Don'ts - what to follow / avoid": "✅ क्या करें और क्या न करें", "🔮 Future: next 12 months": "🔮 भविष्य: अगले 12 महीने", "🔭 Future: next 10 years (heat-map)": "🔭 भविष्य: अगले 10 वर्ष (हीट-मैप)",
    "📖 My dasha story (benefits, drawbacks, examples)": "📖 मेरी दशा कथा (लाभ, हानि, उदाहरण)", "🍀 Lucky guide: colours, days, directions, metals": "🍀 शुभ मार्गदर्शन: रंग, दिन, दिशा, धातु",
    "💼 Suitable career fields": "💼 उपयुक्त करियर क्षेत्र", "❤ Ideal partner profile": "❤ आदर्श जीवनसाथी",
    "🪐 My planets, one by one (full explanation)": "🪐 मेरे ग्रह, एक-एक करके (पूर्ण व्याख्या)", "🏠 My 12 houses, one by one": "🏠 मेरे 12 भाव, एक-एक करके",
    "Planets - benefits, drawbacks, examples": "ग्रह - लाभ, हानि, उदाहरण", "Houses - what each one rules": "भाव - हर भाव क्या दर्शाता है", "Zodiac signs": "राशियाँ", "27 Nakshatras": "27 नक्षत्र",
    "Yogas & Doshas explained": "योग और दोष की व्याख्या", "Dasha periods explained": "दशा काल की व्याख्या", "🔢 Numbers 1-9, 11, 22, 33 explained": "🔢 अंक 1-9, 11, 22, 33 की व्याख्या",
    "🙏 Remedy types explained (benefits, drawbacks, precautions)": "🙏 उपाय के प्रकार (लाभ, हानि, सावधानी)", "🎯 Quick quiz: planets": "🎯 त्वरित प्रश्नोत्तरी: ग्रह",
    "Preview & switch to a saved profile": "सहेजी प्रोफ़ाइल देखें और चुनें", "Enter a new person": "नया व्यक्ति जोड़ें", "List saved profiles / history": "सहेजी प्रोफ़ाइल सूची / इतिहास", "Delete a profile": "प्रोफ़ाइल हटाएँ",
    "Show current calculation settings": "वर्तमान गणना सेटिंग्स", "Delete all saved data": "सारा सहेजा डेटा हटाएँ", "Explain every setting (good/bad, examples)": "हर सेटिंग समझाएँ",
    "📤 Export full report (normal / structured · English / Hindi)": "📤 पूरी रिपोर्ट निर्यात करें (सामान्य / संरचित · English / हिन्दी)", "👁 Preview structured report in terminal": "👁 संरचित रिपोर्ट टर्मिनल में देखें",
    "📝 Open My Notes (read / export my saved notes)": "📝 मेरे नोट्स खोलें (पढ़ें / निर्यात करें)", "Learn: Explain Everything": "सीखें: सब कुछ समझें", "Improvement plan by area": "क्षेत्र अनुसार सुधार योजना", "Life Report & Guidance": "जीवन रिपोर्ट और मार्गदर्शन",
    "All areas, weakest first": "सभी क्षेत्र, सबसे कमज़ोर पहले", "Switch provider (local / prokerala)": "प्रदाता बदलें (local / prokerala)", "Switch ayanamsa (lahiri / raman / krishnamurti)": "अयनांश बदलें (lahiri / raman / krishnamurti)",
    "Switch lunar node (mean / true)": "चंद्र नोड बदलें (mean / true)", "Switch chart style (north / south)": "कुंडली शैली बदलें (उत्तर / दक्षिण)", "Switch language (English / Hindi)": "भाषा बदलें (English / हिन्दी)",
    "Switch view (quick / detailed)": "दृश्य बदलें (संक्षिप्त / विस्तृत)", "Compare providers on this chart": "इस कुंडली पर प्रदाताओं की तुलना", "Toggle local saving of profiles": "प्रोफ़ाइल का स्थानीय सहेजना चालू/बंद",
    "📖 Read my notes": "📖 मेरे नोट्स पढ़ें", "📤 Export my notes (normal / structured · English / Hindi)": "📤 नोट्स निर्यात करें (सामान्य / संरचित · English / हिन्दी)",
    "✍ Write my own note": "✍ अपना नोट लिखें", "🗑 Delete a note": "🗑 नोट हटाएँ", "🧹 Clear all notes": "🧹 सारे नोट्स हटाएँ",
}


def t(text: str) -> str:
    if _lang != "hi":
        return text
    if text in HI:
        return HI[text]
    return NAMES_HI.get(text) or tr_exact(text) if tr_exact(text) != text or text in NAMES_HI else tr(text)


def sign(i: int) -> str:
    return SIGNS[i][2] if _lang == "hi" else SIGNS[i][0]


def planet(name: str) -> str:
    return PLANET_INFO[name][1] if _lang == "hi" else name


def nak(i: int) -> str:
    return NAKSHATRAS[i][1] if _lang == "hi" else NAKSHATRAS[i][0]


# ---------------------------------------------------------------- bilingual knowledge tables
def _merge(en, hi):
    if isinstance(en, dict) and isinstance(hi, dict):
        out = dict(en)
        for k, v in hi.items():
            out[k] = _merge(en[k], v) if k in en else v
        return out
    if isinstance(en, (list, tuple)) and isinstance(hi, (list, tuple)):
        n = max(len(en), len(hi))
        merged = [_merge(en[i], hi[i]) if i < len(en) and i < len(hi) else (en[i] if i < len(en) else hi[i]) for i in range(n)]
        return tuple(merged) if isinstance(en, tuple) else merged
    return hi if hi not in (None, "") else en


class Bi:
    """Read-only mapping/sequence that serves Hindi when the UI language is Hindi."""

    def __init__(self, en, hi_name: str):
        self._en, self._hi_name, self._cache = en, hi_name, None

    def _src(self):
        if _lang != "hi":
            return self._en
        if self._cache is None:
            hi = {}
            for mod in ("astrology.hindi_kb", "astrology.hindi_kb2", "astrology.hindi_num"):
                try:
                    hi = getattr(importlib.import_module(mod), self._hi_name, None) or hi
                except ImportError:
                    continue
            self._cache = _merge(self._en, hi) if hi else self._en
        return self._cache

    def __getitem__(self, k):
        return self._src()[k]

    def __iter__(self):
        return iter(self._en) if isinstance(self._en, dict) else (self[i] for i in range(len(self._en)))

    def __len__(self):
        return len(self._en)

    def __contains__(self, k):
        return k in self._en

    def keys(self):
        return self._en.keys()

    def values(self):
        return self._src().values()

    def items(self):
        return self._src().items()

    def get(self, k, default=None):
        try:
            return self[k]
        except (KeyError, IndexError):
            return default
