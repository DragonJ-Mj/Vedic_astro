from .constants import HOUSE_NAMES, NAKSHATRAS, PLANET_INFO, SIGNS
from .interpret import KARAKA

ENTRIES: dict[str, str] = {}
for p, (sk, hi, ab, sym) in PLANET_INFO.items():
    ENTRIES[f"{p} ({sk})"] = f"{sym} Graha. Significations: {KARAKA[p]}."
for h, t in HOUSE_NAMES.items():
    ENTRIES[f"House {h}"] = t
for i, (en, sk, hi) in enumerate(SIGNS):
    ENTRIES[f"{en} ({sk})"] = f"Rashi {i + 1}."
for i, (en, hi) in enumerate(NAKSHATRAS):
    ENTRIES[f"{en} nakshatra"] = f"Nakshatra {i + 1} of 27; spans {i * 360 / 27:.2f}° - {(i + 1) * 360 / 27:.2f}° sidereal."
ENTRIES.update({
    "Raj Yoga": "Kendra lord linked with trikona lord.", "Dhan Yoga": "2nd/11th lords linked with 5th/9th lords.",
    "Gajakesari Yoga": "Jupiter in a kendra from the Moon.", "Budhaditya Yoga": "Sun and Mercury in the same sign.",
    "Pancha Mahapurusha": "Mars, Mercury, Jupiter, Venus or Saturn in own/exalted sign in a kendra.",
    "Vipreet Raj Yoga": "Dusthana lord placed in another dusthana.", "Neecha Bhanga": "Cancellation of a planet's debilitation.",
    "Mangal Dosha": "Mars in 1/2/4/7/8/12; has several cancellation rules.", "Kaal Sarp Dosha": "All planets hemmed between Rahu and Ketu.",
    "Sade Sati": "Saturn transiting the 12th, 1st and 2nd from the natal Moon (about 7.5 years).",
    "Vimshottari Dasha": "120-year planetary period system keyed to the Moon's nakshatra.",
    "Ayanamsa": "Offset between tropical and sidereal zodiacs (Lahiri ≈ 24° today).",
    "Whole Sign houses": "Each sign is one house; the Lagna sign is house 1.",
    "Combustion": "A planet too close to the Sun, traditionally weakened.", "Vargottama": "Planet in the same sign in D1 and D9.",
})


def search(term: str) -> list[tuple[str, str]]:
    t = term.lower().strip()
    return [(k, v) for k, v in ENTRIES.items() if t and (t in k.lower() or t in v.lower())]
