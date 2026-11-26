from astrology import insights as I, remedies as R
from astrology.models import Section
from core.i18n import L, loc as i18n_loc
from core.navigation import Menu, MenuItem
from core.terminal_ui import disclaimer
from .common import view


def _show(app, kind, fmt):
    disclaimer(R.disclaimer())
    secs, ins = [], []
    for planet, why in R.focus_planets(app.chart):
        r = R.REMEDY[planet]
        secs.append(Section(f"{planet} - {why}", fmt(planet, r), "", "interpretation"))
    ins = [I.remedy_type_insight(kind, "Your planets needing attention: " + ", ".join(p for p, _ in R.focus_planets(app.chart)))]
    view(app, secs, insights=ins)


def menu(app) -> Menu:
    def m(kind, fmt):
        return lambda: _show(app, kind, fmt)
    return Menu("Remedies & Recommendations", [
        MenuItem("1", "Mantra recommendations", m("Mantra", lambda p, r: L("Beeja mantra: ", "बीज मंत्र: ") + r["mantra"] + L(" (traditionally chanted on ", " (परंपरा से जपा जाता है ") + r["day"] + L("s)", " को)"))),
        MenuItem("2", "Traditional prayers & deities", m("Prayer", lambda p, r: L("Worship of ", "उपासना: ") + r["deity"] + L(" on ", " - ") + r["day"])),
        MenuItem("3", "Fasting recommendations", m("Fasting", lambda p, r: L("Traditional observance: ", "पारंपरिक नियम: ") + r["fast"] + L(" (light or partial fast; skip fasting if medically unwise).", " (हल्का या आंशिक व्रत; चिकित्सकीय रूप से अनुचित हो तो न रखें)।"))),
        MenuItem("4", "Charity suggestions", m("Charity", lambda p, r: L("Donating ", "दान: ") + r["charity"] + L(" on ", " - ") + r["day"] + L("s is the traditional offering.", " को पारंपरिक अर्पण है।"))),
        MenuItem("5", "Gemstone traditions", m("Gemstone", lambda p, r: L("Traditional gem: ", "पारंपरिक रत्न: ") + r["gem"] + L(". See the Gemstone guide in Life Report for which stones suit YOUR chart and which to avoid.", "। आपकी कुंडली के लिए कौन से रत्न उचित हैं और किनसे बचें - यह जानने के लिए जीवन रिपोर्ट का रत्न मार्गदर्शन देखें।"))),
        MenuItem("6", "Auspicious days", m("Auspicious days", lambda p, r: r["day"] + L(" is the day of ", " ") + i18n_loc(p) + L("; begin devotional practices for it on this day.", " का दिन है; इसकी साधनाएँ इसी दिन आरंभ करें।"))),
        MenuItem("7", "Rudraksha information", m("Rudraksha", lambda p, r: L("Traditional bead: ", "पारंपरिक मनका: ") + r["rudraksha"])),
    ])
