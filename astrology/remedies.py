"""Traditional remedies, presented as cultural/spiritual practice - never as guaranteed outcomes."""
from __future__ import annotations

from . import dasha as dasha_mod
from core.i18n import Bi, L
from .constants import SIGN_LORDS
from .interpret import planet_score
from .models import Chart

_DISC_EN = ("These are traditional devotional and cultural practices. They are not medical, legal or financial "
              "advice and carry no guaranteed results. Consult a qualified professional for health or money decisions.")

REMEDY = {
    "Sun": dict(deity="Surya", day="Sunday", mantra="Om Hraam Hreem Hraum Sah Suryaya Namah", gem="Ruby (Manik)", rudraksha="1 Mukhi / 12 Mukhi", charity="wheat, jaggery, copper", fast="Sundays"),
    "Moon": dict(deity="Shiva / Parvati", day="Monday", mantra="Om Shraam Shreem Shraum Sah Chandraya Namah", gem="Pearl (Moti)", rudraksha="2 Mukhi", charity="rice, milk, white cloth", fast="Mondays"),
    "Mars": dict(deity="Hanuman / Kartikeya", day="Tuesday", mantra="Om Kraam Kreem Kraum Sah Bhaumaya Namah", gem="Red Coral (Moonga)", rudraksha="3 Mukhi", charity="red lentils, jaggery", fast="Tuesdays"),
    "Mercury": dict(deity="Vishnu / Ganesha", day="Wednesday", mantra="Om Braam Breem Braum Sah Budhaya Namah", gem="Emerald (Panna)", rudraksha="4 Mukhi", charity="green moong, green cloth", fast="Wednesdays"),
    "Jupiter": dict(deity="Brihaspati / Vishnu", day="Thursday", mantra="Om Graam Greem Graum Sah Gurave Namah", gem="Yellow Sapphire (Pukhraj)", rudraksha="5 Mukhi", charity="chana dal, turmeric, yellow cloth", fast="Thursdays"),
    "Venus": dict(deity="Lakshmi", day="Friday", mantra="Om Draam Dreem Draum Sah Shukraya Namah", gem="Diamond / White Sapphire", rudraksha="6 Mukhi", charity="rice, sugar, white cloth", fast="Fridays"),
    "Saturn": dict(deity="Shani Dev / Hanuman", day="Saturday", mantra="Om Praam Preem Praum Sah Shanaishcharaya Namah", gem="Blue Sapphire (Neelam) - traditionally tested carefully first", rudraksha="7 Mukhi", charity="black sesame, mustard oil, urad", fast="Saturdays"),
    "Rahu": dict(deity="Durga", day="Saturday", mantra="Om Bhraam Bhreem Bhraum Sah Rahave Namah", gem="Hessonite (Gomed)", rudraksha="8 Mukhi", charity="black sesame, blankets", fast="Saturdays"),
    "Ketu": dict(deity="Ganesha", day="Tuesday", mantra="Om Sraam Sreem Sraum Sah Ketave Namah", gem="Cat's Eye (Lehsunia)", rudraksha="9 Mukhi", charity="blankets, feeding dogs", fast="Tuesdays"),
}

def disclaimer() -> str:
    return L(_DISC_EN, "ये पारंपरिक भक्ति और सांस्कृतिक साधनाएँ हैं। ये चिकित्सकीय, कानूनी या वित्तीय सलाह नहीं हैं और इनके परिणाम की कोई गारंटी नहीं। स्वास्थ्य या धन के निर्णयों के लिए योग्य विशेषज्ञ से परामर्श लें।")


REMEDY = Bi(REMEDY, "REMEDY")


def focus_planets(chart: Chart) -> list[tuple[str, str]]:
    """Planets worth attention and why: lagna lord, running dasha lords, and challenged planets."""
    out: list[tuple[str, str]] = [(SIGN_LORDS[chart.lagna_sign], L("Lagna lord (your core energy)", "लग्नेश (आपकी मूल ऊर्जा)"))]
    for p in dasha_mod.current_periods(chart)[:2]:
        out.append((p.lord, L("Running Mahadasha", "चल रही महादशा") if p.level == 0 else L("Running Antardasha", "चल रही अंतर्दशा")))
    for p in ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"):
        if planet_score(chart, p) <= -1:
            out.append((p, L("Challenged placement in your chart", "आपकी कुंडली में कमज़ोर स्थिति")))
    seen, uniq = set(), []
    for p, why in out:
        if p not in seen:
            seen.add(p)
            uniq.append((p, why))
    return uniq

