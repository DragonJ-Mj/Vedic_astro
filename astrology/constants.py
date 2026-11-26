"""Static Jyotish tables. Each sign/planet/nakshatra carries English, Sanskrit and Hindi names."""

# (English, Sanskrit, Hindi)
SIGNS = [
    ("Aries", "Mesha", "मेष"), ("Taurus", "Vrishabha", "वृषभ"), ("Gemini", "Mithuna", "मिथुन"),
    ("Cancer", "Karka", "कर्क"), ("Leo", "Simha", "सिंह"), ("Virgo", "Kanya", "कन्या"),
    ("Libra", "Tula", "तुला"), ("Scorpio", "Vrishchika", "वृश्चिक"), ("Sagittarius", "Dhanu", "धनु"),
    ("Capricorn", "Makara", "मकर"), ("Aquarius", "Kumbha", "कुंभ"), ("Pisces", "Meena", "मीन"),
]
SIGN_SYMBOLS = "♈♉♊♋♌♍♎♏♐♑♒♓"
SIGN_LORDS = ["Mars", "Venus", "Mercury", "Moon", "Sun", "Mercury",
              "Venus", "Mars", "Jupiter", "Saturn", "Saturn", "Jupiter"]

PLANETS = ["Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu"]
# name -> (Sanskrit, Hindi, abbreviation, symbol)
PLANET_INFO = {
    "Sun": ("Surya", "सूर्य", "Su", "☉"), "Moon": ("Chandra", "चंद्र", "Mo", "☽"),
    "Mars": ("Mangal", "मंगल", "Ma", "♂"), "Mercury": ("Budh", "बुध", "Me", "☿"),
    "Jupiter": ("Guru", "गुरु", "Ju", "♃"), "Venus": ("Shukra", "शुक्र", "Ve", "♀"),
    "Saturn": ("Shani", "शनि", "Sa", "♄"), "Rahu": ("Rahu", "राहु", "Ra", "☊"),
    "Ketu": ("Ketu", "केतु", "Ke", "☋"),
}
BENEFICS = {"Jupiter", "Venus", "Mercury", "Moon"}
MALEFICS = {"Sun", "Mars", "Saturn", "Rahu", "Ketu"}

EXALTATION = {"Sun": 0, "Moon": 1, "Mars": 9, "Mercury": 5, "Jupiter": 3, "Venus": 11, "Saturn": 6}
DEBILITATION = {p: (s + 6) % 12 for p, s in EXALTATION.items()}
OWN_SIGNS = {"Sun": [4], "Moon": [3], "Mars": [0, 7], "Mercury": [2, 5],
             "Jupiter": [8, 11], "Venus": [1, 6], "Saturn": [9, 10]}
# Combustion orbs in degrees from the Sun (retrograde orbs for Mercury/Venus are smaller)
COMBUST_ORB = {"Moon": 12, "Mars": 17, "Mercury": 14, "Jupiter": 11, "Venus": 10, "Saturn": 15}
COMBUST_ORB_RETRO = {"Mercury": 12, "Venus": 8}

# Parashari natural friendships
FRIENDS = {
    "Sun": {"Moon", "Mars", "Jupiter"}, "Moon": {"Sun", "Mercury"},
    "Mars": {"Sun", "Moon", "Jupiter"}, "Mercury": {"Sun", "Venus"},
    "Jupiter": {"Sun", "Moon", "Mars"}, "Venus": {"Mercury", "Saturn"},
    "Saturn": {"Mercury", "Venus"},
}
ENEMIES = {
    "Sun": {"Venus", "Saturn"}, "Moon": set(), "Mars": {"Mercury"},
    "Mercury": {"Moon"}, "Jupiter": {"Mercury", "Venus"},
    "Venus": {"Sun", "Moon"}, "Saturn": {"Sun", "Moon", "Mars"},
}

# Graha drishti: houses counted from the planet (7th for all, plus special aspects)
ASPECTS = {"Sun": [7], "Moon": [7], "Mercury": [7], "Venus": [7],
           "Mars": [4, 7, 8], "Jupiter": [5, 7, 9], "Saturn": [3, 7, 10],
           "Rahu": [5, 7, 9], "Ketu": [5, 7, 9]}

NAKSHATRAS = [  # (English, Hindi)
    ("Ashwini", "अश्विनी"), ("Bharani", "भरणी"), ("Krittika", "कृत्तिका"), ("Rohini", "रोहिणी"),
    ("Mrigashira", "मृगशिरा"), ("Ardra", "आर्द्रा"), ("Punarvasu", "पुनर्वसु"), ("Pushya", "पुष्य"),
    ("Ashlesha", "आश्लेषा"), ("Magha", "मघा"), ("Purva Phalguni", "पूर्वा फाल्गुनी"),
    ("Uttara Phalguni", "उत्तरा फाल्गुनी"), ("Hasta", "हस्त"), ("Chitra", "चित्रा"),
    ("Swati", "स्वाति"), ("Vishakha", "विशाखा"), ("Anuradha", "अनुराधा"), ("Jyeshtha", "ज्येष्ठा"),
    ("Mula", "मूल"), ("Purva Ashadha", "पूर्वाषाढ़ा"), ("Uttara Ashadha", "उत्तराषाढ़ा"),
    ("Shravana", "श्रवण"), ("Dhanishta", "धनिष्ठा"), ("Shatabhisha", "शतभिषा"),
    ("Purva Bhadrapada", "पूर्व भाद्रपद"), ("Uttara Bhadrapada", "उत्तर भाद्रपद"), ("Revati", "रेवती"),
]
NAK_SPAN = 360 / 27
PADA_SPAN = NAK_SPAN / 4

# Vimshottari
DASHA_ORDER = ["Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"]
DASHA_YEARS = {"Ketu": 7, "Venus": 20, "Sun": 6, "Moon": 10, "Mars": 7,
               "Rahu": 18, "Jupiter": 16, "Saturn": 19, "Mercury": 17}
YEAR_DAYS = 365.2425

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
WEEKDAY_LORDS = ["Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Sun"]

HOUSE_NAMES = {
    1: "Tanu (self, body, personality)", 2: "Dhana (wealth, speech, family)",
    3: "Sahaja (courage, siblings, effort)", 4: "Sukha (home, mother, peace of mind)",
    5: "Putra (intellect, children, creativity)", 6: "Ripu (service, debts, health issues)",
    7: "Kalatra (marriage, partnerships)", 8: "Ayu (transformation, longevity, obstacles)",
    9: "Dharma (fortune, father, higher learning)", 10: "Karma (career, status, public life)",
    11: "Labha (gains, networks, fulfilment)", 12: "Vyaya (expenses, foreign lands, moksha)",
}
KENDRA = {1, 4, 7, 10}
TRIKONA = {1, 5, 9}
DUSTHANA = {6, 8, 12}
