"""Second knowledge layer: advice per house/sign/nakshatra, transits, panchang, matching,
dosha remedies, careers, settings, health tendencies, remedy how-tos."""
from __future__ import annotations

from core.i18n import Bi

HOUSE_ADVICE = {
    1: ("Don't neglect health and sleep; avoid acting purely on impulse.", "Build a daily exercise and self-care habit; invest in confidence and presentation."),
    2: ("Avoid harsh speech and impulsive spending; never lend without a record.", "Automate savings; speak kindly and clearly; eat regular home-cooked meals."),
    3: ("Avoid rash risks and sibling arguments; don't give up midway.", "Start small projects daily; practise writing/speaking; keep in touch with siblings."),
    4: ("Don't bring work stress home; avoid hasty property decisions.", "Keep the home calm and organised; spend time with mother/family; build a wind-down routine."),
    5: ("Avoid speculation and impulsive romance; don't overrate quick ideas.", "Study or create regularly; mentor juniors/children; decide on investments slowly."),
    6: ("Avoid debts, workplace feuds and ignoring minor health issues.", "Keep a strict routine, pay dues on time, do regular check-ups, serve others."),
    7: ("Don't rush into partnerships; don't ignore red flags; keep agreements written.", "Practise listening; clarify expectations early; choose partners by character."),
    8: ("Avoid risky ventures, secrecy and crash dieting; keep insurance and an emergency fund.", "Learn research/meditation; build resilience; plan for emergencies."),
    9: ("Avoid blind belief and arrogance with mentors; don't skip duties to elders.", "Find a mentor; study philosophy or advanced skills; respect father/teachers."),
    10: ("Avoid job-hopping in anger and ego clashes with seniors; shortcuts hurt reputation.", "Build skills and a track record; take ownership; stay consistent for years."),
    11: ("Avoid unreliable networks and chasing quick gains.", "Cultivate dependable friends; diversify income slowly; review goals monthly."),
    12: ("Avoid overspending, late nights and isolation; watch for hidden opponents.", "Keep a sleep routine; budget travel/medical costs; meditate and donate regularly."),
}

SIGN_ADVICE = [
    ("Watch impatience and accidents; finish what you start.", "Slow down before reacting; channel energy into sport; use checklists."),
    ("Watch stubbornness and overspending on comforts.", "Practise flexibility; set a comfort budget; try one new thing a month."),
    ("Watch scattered focus and nervous overthinking.", "Single-task in blocks; breathing exercises; commit to one project at a time."),
    ("Watch mood swings and emotional eating.", "Name your feelings; keep a steady routine; share worries instead of suppressing them."),
    ("Watch pride and need for applause.", "Give credit generously; lead by serving; accept feedback without defensiveness."),
    ("Watch over-criticism and health anxiety.", "Set 'good enough' limits; praise effort; take regular walks and breaks."),
    ("Watch indecision and people-pleasing.", "Set decision deadlines; say no politely; value your own needs."),
    ("Watch jealousy, secrecy and grudges.", "Talk things out; practise forgiveness; use intensity for research or healing work."),
    ("Watch overpromising and careless details.", "Read the fine print; promise less; ground big ideas with timelines."),
    ("Watch workaholism and coldness.", "Schedule rest and fun; express appreciation; delegate."),
    ("Watch detachment and stubborn ideas.", "Reach out regularly; test ideas with others; join group service."),
    ("Watch escapism and absorbing others' moods.", "Keep a routine; set boundaries; turn imagination into a creative outlet."),
]

NAK_GB = [
    ("fast learner, healer, energetic", "impulsive, restless"), ("strong willpower, responsible", "intense, stubborn, guarded"),
    ("sharp mind, honest, courageous", "critical and quick-tempered"), ("attractive, creative, nurturing", "possessive, indulgent"),
    ("curious, adaptable", "indecisive, restless searching"), ("analytic, resilient after crises", "mood storms, harshness"),
    ("optimistic, forgiving", "too trusting, scattered"), ("dependable, nurturing, disciplined", "rigid, over-serious"),
    ("perceptive, strategic", "secretive, suspicious or manipulative"), ("dignified, natural leader", "pride and entitlement"),
    ("generous, creative, fun-loving", "laziness, vanity"), ("principled helper", "over-dutiful, gets taken advantage of"),
    ("skilful, witty", "over-clever, nervous energy"), ("artistic, charismatic", "perfectionism, vanity"),
    ("independent, diplomatic", "aloof, indecisive"), ("determined, goal-driven", "jealous, overly competitive"),
    ("loyal, organised", "moody, suppresses feelings"), ("protective, capable", "proud, lonely, domineering"),
    ("truth-seeker, investigator", "upheavals, destructive when frustrated"), ("enthusiastic, persuasive", "arrogance, overconfidence"),
    ("principled, enduring", "rigid, slow starter"), ("good listener and learner", "gossip, over-sensitivity to opinions"),
    ("ambitious, rhythmic, resourceful", "impulsive, materialistic"), ("healer-researcher, independent", "isolated, secretive"),
    ("idealistic, intense", "extreme views, anxiety"), ("calm, wise, compassionate", "withdrawn, lazy when overwhelmed"),
    ("kind, protective, guiding", "naive, overly selfless"),
]

TRANSIT_KB = {
    "Sun": dict(what="The Sun changes sign about monthly and sets the month's focus on authority, vitality and recognition.", good="Support from seniors, confidence, recognition.", bad="Ego clashes, heat/eye/heart strain, friction with authority.", prec="Avoid arguing with bosses; protect sleep and eyes.", rem="Offer water to the rising Sun, Surya Namaskar, Aditya Hridayam; respect father/mentors.", example="A favourable Sun month: a boss notices your work. A testing one: you clash over credit."),
    "Moon": dict(what="The Moon changes sign every ~2.25 days and sets the day's emotional tone.", good="Calm mind, easy social flow, good for starting routines.", bad="Moodiness, overthinking, tiredness.", prec="Avoid big emotional decisions on 'weak Moon' days.", rem="Chant 'Om Chandraya Namah', keep sleep regular, drink water, spend quiet time.", example="Weak-Moon day: a small comment ruins your mood; favourable day: you stay composed in a tense meeting."),
    "Mars": dict(what="Mars stays ~1.5 months per sign and drives energy, courage and conflict.", good="Energy, courage, wins in competition, property progress.", bad="Anger, accidents, arguments, inflammation.", prec="Drive carefully; avoid arguments and risky sport when angry.", rem="Hanuman Chalisa on Tuesdays, exercise, donate red lentils/jaggery.", example="Supportive Mars: you finish a hard task. Testing Mars: you snap at a friend."),
    "Mercury": dict(what="Mercury changes sign ~every 3-4 weeks and governs communication, trade and learning.", good="Clear thinking, good deals, learning and networking.", bad="Miscommunication, contract errors, nervous overthinking.", prec="Read documents twice; avoid hasty messages.", rem="Chant 'Om Budhaya Namah', read/write daily, donate green moong on Wednesdays.", example="Good Mercury: a negotiation goes smoothly. Testing: an email is misread."),
    "Jupiter": dict(what="Jupiter stays ~1 year per sign: the main transit for growth, luck, wisdom and money.", good="Opportunities, mentors, financial growth, family blessings.", bad="Over-optimism, weight gain, careless spending, missed details.", prec="Don't overextend or trust blindly just because things look lucky.", rem="Respect teachers, donate on Thursdays, Guru mantra, study something meaningful.", example="Supportive Jupiter year: a promotion or a mentor appears. Testing: growth is slow and advice is unreliable."),
    "Venus": dict(what="Venus changes sign every ~4 weeks; it shows the climate for love, comfort and money for pleasure.", good="Harmony, romance, artistic inspiration, comforts.", bad="Overspending, relationship drama, laziness.", prec="Avoid impulse luxury buys and emotional promises.", rem="Chant 'Om Shukraya Namah', keep surroundings clean, donate on Fridays.", example="Good Venus: a warm family function. Testing: a misunderstanding with a partner."),
    "Saturn": dict(what="Saturn stays ~2.5 years per sign; it tests discipline, responsibility and patience.", good="Steady progress through hard work, lasting results, maturity.", bad="Delays, fatigue, loneliness, heavy workload.", prec="Don't take shortcuts; protect joints, sleep and routine; avoid blaming others.", rem="Serve elders/workers, Hanuman or Shani prayers on Saturdays, donate black sesame/oil, keep strict routine.", example="Supportive Saturn: slow but sure career rise. Testing Saturn: a project drags for months."),
    "Rahu": dict(what="Rahu stays ~1.5 years per sign and amplifies ambition, foreign matters and confusion.", good="Sudden opportunities, tech/foreign gains, bold moves.", bad="Confusion, anxiety, scams, over-ambition.", prec="Verify everything; avoid get-rich-quick offers and intoxicants.", rem="Durga prayers, Rahu mantra on Saturdays, donate blankets, stay grounded with routine.", example="Supportive Rahu: an overseas offer. Testing: chasing a trend that fizzles."),
    "Ketu": dict(what="Ketu moves with Rahu (opposite sign) and brings detachment, research and endings.", good="Spiritual insight, focus on research, release of old burdens.", bad="Isolation, confusion about goals, sudden losses.", prec="Don't withdraw from people; avoid abrupt life exits in anger.", rem="Ganesha prayers, meditation, feed dogs/donate blankets, keep one practical goal.", example="Supportive Ketu: deep focus on a study. Testing: you feel directionless."),
}

TITHI_CLASS = {
    0: ("Nanda (joyful)", "Good for celebrations, arts, starting creative or social activities.", "Avoid heavy, serious negotiations if mood-driven."),
    1: ("Bhadra (steady)", "Good for health matters, routine work and stable progress.", "Avoid hasty risks."),
    2: ("Jaya (victory)", "Good for competitions, tests, decisive action.", "Avoid arrogance after wins."),
    3: ("Rikta (empty)", "Good for rest, clearing, finishing old work.", "Avoid starting new ventures, buying big, launching."),
    4: ("Purna (complete)", "Good for completion, auspicious and spiritual acts.", "Avoid overindulgence."),
}

BAD_YOGAS = {"Vishkambha", "Atiganda", "Shula", "Ganda", "Vyaghata", "Vajra", "Vyatipata", "Parigha", "Vaidhriti"}

WEEKDAY_GUIDE = {
    "Sunday": ("Sun", "authority matters, health routines, government work, leadership tasks", "ego battles; heavy meat/alcohol; neglecting father/elders"),
    "Monday": ("Moon", "family, mind care, travel by water, beginnings of calm routines", "emotional decisions; late-night overthinking"),
    "Tuesday": ("Mars", "exercise, property, courage, competitive tasks", "arguments, risky driving, surgery for convenience"),
    "Wednesday": ("Mercury", "study, trade, writing, contracts, communication", "gossip, hasty signatures"),
    "Thursday": ("Jupiter", "learning, advice, finance planning, religious/ethical acts", "overpromising; ignoring teachers"),
    "Friday": ("Venus", "relationships, art, shopping for comfort, social events", "overspending; relationship drama"),
    "Saturday": ("Saturn", "hard work, service, discipline, long-term planning", "shortcuts, complaining, starting festivities late into night"),
}

KOOT_KB = {
    "Varna": ("Spiritual/ego compatibility and attitude toward duty (1 point).", "Similar outlook on duty and ego; fewer power struggles.", "Ego mismatches; one partner feeling 'above' the other.", "One partner insists on being the final decision-maker in every matter.", "Practise equal decision-making and mutual respect; share responsibilities openly."),
    "Vashya": ("Mutual attraction and influence (2 points).", "Natural ease in influencing and understanding each other.", "One dominates or the other resists influence.", "One partner constantly overrides the other's plans.", "Agree on decision rules; protect each other's independence."),
    "Tara": ("Birth-star harmony; health and well-being together (3 points).", "Shared good fortune and health compatibility.", "Recurring health or luck dips together.", "Both fall ill or stressed in the same periods.", "Healthy joint routine; regular check-ups; Tara-shanti rituals if your tradition uses them."),
    "Yoni": ("Physical and instinctive compatibility (4 points; simplified here).", "Comfort and natural intimacy.", "Mismatch in temperament and physical needs.", "One partner wants closeness while the other needs space.", "Talk openly about needs and boundaries; seek counselling if friction persists."),
    "Graha Maitri": ("Mental compatibility via Moon-sign lords (5 points).", "Easy understanding; similar thinking.", "Different wavelengths; frequent misunderstandings.", "You mean one thing, they hear another.", "Practise active listening; schedule regular honest conversations."),
    "Gana": ("Temperament: Deva (gentle), Manushya (balanced), Rakshasa (intense) (6 points).", "Matching temperaments; fewer clashes.", "Different temperaments cause friction (e.g., gentle vs intense).", "One is calm and avoids conflict, the other is outspoken and confrontational.", "Respect different styles; agree on how to argue: calmly, with breaks."),
    "Bhakoot": ("Emotional bond, family prosperity and financial harmony (7 points).", "Emotional closeness and shared prosperity.", "Bhakoot dosha (2/12, 5/9, 6/8 axes): traditional concern about finances, health or emotional distance.", "Money disagreements and emotional distance after the first years.", "Joint financial planning; transparent budgeting; traditional shanti/charity if your family follows it."),
    "Nadi": ("Health/genetic compatibility and progeny (8 points - the highest weight).", "Complementary constitutions; healthy family continuity.", "Same Nadi: traditional concern about health compatibility and progeny.", "Same Nadi is traditionally flagged even if other points are high.", "Consider medical compatibility check-ups; traditional donation/pooja; many consider cancellations - consult a qualified astrologer."),
}

DOSHA_REM = {
    "Mangal": ["Worship Hanuman on Tuesdays (Hanuman Chalisa)", "Donate red lentils/jaggery on Tuesdays", "If your family tradition uses it: Kumbh Vivah/Mangal shanti pooja for strong cases", "Practical: manage anger, communicate calmly, prefer a compatible chart for matching"],
    "Kaal Sarp": ["Shiva worship on Mondays ('Om Namah Shivaya')", "Rudrabhishek / Nag Panchami prayers if traditional", "Practical: steady routine, avoid shortcuts, be patient with delays"],
    "Pitra": ["Tarpan/Shraddha during Pitru Paksha as per family tradition", "Feed the needy, cows or birds on Amavasya", "Respect elders and honour family duties"],
    "Guru Chandal": ["Worship Vishnu/Brihaspati on Thursdays", "Respect teachers; verify gurus and advisers carefully", "Donate yellow items or books"],
    "Vish": ["Shiva abhishek on Mondays/Saturdays", "Daily meditation and routine", "Serve elders or workers"],
    "Afflicted Saturn": ["Hanuman/Shani prayers on Saturdays", "Serve the elderly/workers", "Keep strict routine and patience"],
}

CAREER_BY_PLANET = {
    "Sun": "government/administration, leadership roles, medicine, politics", "Moon": "caregiving, hospitality, public relations, nursing, shipping, psychology",
    "Mars": "engineering, defence/police, sports, surgery, real estate, manufacturing", "Mercury": "business, IT, writing, accounting, teaching, analytics",
    "Jupiter": "teaching, law, finance/banking, advisory, counselling, research", "Venus": "arts, design, fashion, hospitality, media, luxury trade",
    "Saturn": "operations, construction, mining, law enforcement, large organisations, service work", "Rahu": "technology, aviation, foreign trade, media, politics, startups",
    "Ketu": "research, healing, spirituality, coding/analysis, investigation",
}

PLANET_HEALTH = {
    "Sun": ("heart, spine, eyes, bones, vitality", "low vitality, eye strain, blood-pressure tendencies, back stiffness", "Morning sunlight, posture, regular meals, heart-healthy habits"),
    "Moon": ("mind, sleep, fluids, digestion, hormones", "anxiety, sleep problems, fluid retention, digestive sensitivity", "Fixed sleep time, hydration, limit late screens, emotional outlets"),
    "Mars": ("blood, muscles, energy, injuries, inflammation", "accidents, fevers/inflammation, anger-driven stress", "Regular exercise, safe driving, cooling foods, anger management"),
    "Mercury": ("nerves, skin, respiratory, speech", "nervousness, skin/allergy sensitivity, breathing issues", "Breathing exercises, less caffeine, digital breaks"),
    "Jupiter": ("liver, fat metabolism, thighs, weight", "weight gain, sugar/fat imbalance, over-indulgence", "Portion control, less sugar, regular walking"),
    "Venus": ("kidneys, reproductive system, skin, hormones", "hormonal/kidney sensitivity, indulgence-related issues", "Hydration, balanced diet, moderation"),
    "Saturn": ("joints, bones, teeth, chronic fatigue", "joint stiffness, dental/bone issues, fatigue, low mood", "Stretching, calcium/vitamin D check-ups, regular rest"),
    "Rahu": ("allergies, toxins, anxiety, addictions", "allergy/toxin sensitivity, anxiety, unusual symptoms", "Avoid intoxicants, clean diet, grounding routine"),
    "Ketu": ("immunity, digestion, nervous system", "vague/hard-to-diagnose symptoms, low immunity, withdrawal", "Meditation, regular check-ups, balanced routine"),
}

REMEDY_GUIDE = {
    "Mantra": dict(what="Repeating a sacred sound (e.g. beeja mantra) a fixed number of times.", how="Sit calmly, face east, chant 108 times on the planet's day, ideally morning; use a mala.", benefit="Calms the mind, builds discipline and focus; tradition says it strengthens the planet.", drawback="No proof it changes planetary effects; can become mechanical if done without attention.", precautions="Pronounce with care; don't chant while distracted or fearful; skip if it causes anxiety.", example="Chanting the Saturn mantra every Saturday often brings a calm routine that itself reduces Saturn-type stress."),
    "Fasting": dict(what="Light or partial fast on the planet's weekday.", how="Eat one simple meal or fruits; stay hydrated; break fast after sunset prayers.", benefit="Builds self-control and focus.", drawback="Unsafe if you have medical conditions, are pregnant, or underweight.", precautions="Never fast against medical advice; keep it gentle.", example="A Monday fast for Moon may just mean a light diet and early sleep."),
    "Charity": dict(what="Donating items linked to the planet.", how="Donate on the planet's day to someone genuinely needing it; do it quietly.", benefit="Builds humility and reduces attachment; helps others.", drawback="Not a way to 'buy off' consequences.", precautions="Donate within means; avoid showing off; verify the charity.", example="Donating food or warm blankets on Saturday is a Saturn tradition and also real help."),
    "Gemstone": dict(what="Wearing a gem associated with a planet.", how="Chosen via Lagna/5th/9th lords; set in the traditional metal and finger; begin on the planet's day.", benefit="Psychological reassurance, traditional belief in strengthening the planet.", drawback="Expensive; no scientific evidence; a wrong stone is traditionally said to amplify problems.", precautions="Take a second opinion; try for a few days; buy a certified natural stone only; don't wear Blue Sapphire without testing.", example="Many wear Yellow Sapphire for Jupiter - good if Jupiter supports your Lagna, risky if it rules 6/8/12."),
    "Rudraksha": dict(what="Sacred beads of the Elaeocarpus tree linked to deities/planets.", how="Wear threaded in silk/cotton after a simple purification ritual.", benefit="Used for focus and calm in many traditions.", drawback="Scientific benefit unproven; fake beads are common.", precautions="Buy from a trusted seller; remove during unhygienic activities.", example="A 5-Mukhi bead is commonly used for general calm and Jupiter."),
    "Prayer": dict(what="Worship of the planet's deity.", how="A short daily prayer or temple visit on the planet's day.", benefit="Faith, routine and calm.", drawback="Not a substitute for practical effort.", precautions="Don't skip real-world actions (health, finances) in hope of prayer alone.", example="Hanuman prayers on Tuesday give courage and a steady habit."),
    "Auspicious days": dict(what="Using the planet's weekday for its practices.", how="Begin new routines or prayers on that day.", benefit="A consistent weekly rhythm.", drawback="Rigid superstition can limit practical timing.", precautions="Use as a guide, not a rule.", example="Start a study habit on Wednesday for Mercury."),
}

PLANET_LUCK = {
    "Sun": dict(colour="gold, orange, red", numbers="1, 4", direction="East", metal="Gold/copper", food="wheat, jaggery"),
    "Moon": dict(colour="white, cream, silver", numbers="2, 7", direction="North-West", metal="Silver", food="rice, milk"),
    "Mars": dict(colour="red, maroon", numbers="9", direction="South", metal="Copper", food="red lentils"),
    "Mercury": dict(colour="green", numbers="5", direction="North", metal="Bronze/gold", food="green moong"),
    "Jupiter": dict(colour="yellow, saffron", numbers="3", direction="North-East", metal="Gold", food="chana dal, turmeric"),
    "Venus": dict(colour="white, pink, pastel", numbers="6", direction="South-East", metal="Silver/platinum", food="rice, sugar"),
    "Saturn": dict(colour="dark blue, black, grey", numbers="8", direction="West", metal="Iron", food="black sesame, urad"),
    "Rahu": dict(colour="smoky blue, grey", numbers="4", direction="South-West", metal="Silver/iron", food="black sesame"),
    "Ketu": dict(colour="grey, multi-colour", numbers="7", direction="South-West", metal="Silver", food="blankets, sesame"),
}

SETTINGS_KB = {
    "provider": dict(what="The engine that supplies planetary longitudes.", opts={
        "local": ("Offline, free, fast, tested in this project.", "No independent second opinion unless you compare with another provider."),
        "prokerala": ("Independent API you can cross-check against.", "Needs internet, API key and credits; the code here is untested against a live account.")},
        example="Use 'local' for daily use; run 'Compare providers' once with Prokerala to validate."),
    "ayanamsa": dict(what="The offset between the tropical and sidereal zodiacs; decides which sign/nakshatra a planet is in.", opts={
        "lahiri": ("Official standard in India and the most widely used; safest default.", "Differs slightly from other systems, so borderline degrees can change sign."),
        "raman": ("Preferred by followers of B.V. Raman's school.", "About 1.4° from Lahiri: planets near sign edges may shift sign/nakshatra."),
        "krishnamurti": ("Used for KP astrology; very close to Lahiri.", "Only advisable if you follow KP methods.")},
        example="If your Moon is at 29°50' in Lahiri, a different ayanamsa can push it into the next sign - and change your dasha."),
    "node": dict(what="Rahu/Ketu are calculated as 'mean' (smooth) or 'true' (actual wobbling) nodes.", opts={
        "mean": ("Smooth, traditional and most common.", "Can differ from true position by up to ~1.5°."),
        "true": ("Astronomically exact moment-to-moment.", "Wobbles, which can make Rahu/Ketu appear to jump or flip retrograde briefly.")},
        example="Mean nodes are always retrograde; true nodes sometimes briefly move forward."),
    "chart_style": dict(what="How the birth chart is drawn.", opts={
        "north": ("Houses stay fixed; signs move - great for reading houses at a glance.", "Sign positions are less obvious."),
        "south": ("Signs stay fixed; easy to spot signs and transits.", "House numbers must be counted from the Lagna.")},
        example="The same chart looks different in the two styles, but the information is identical."),
    "view_mode": dict(what="How much detail is shown in interpretation panels.", opts={
        "quick": ("Short summaries - fast to read.", "Hides the calculation trail."),
        "detailed": ("Shows the full calculation trail and reasons.", "Long; can feel overwhelming at first.")},
        example="Start in quick mode, switch to detailed when a result puzzles you."),
    "language": dict(what="UI language for menus and astrological names.", opts={
        "en": ("Full English explanations.", "-"), "hi": ("Hindi menu and astrological names.", "Long explanation text remains in English.")},
        example="Hindi mode shows 'मेष' instead of 'Aries' in tables."),
    "consent": dict(what="Whether profiles and charts are saved locally in SQLite.", opts={
        "on": ("History, saved charts and quick reloads.", "Birth details are stored on this computer."),
        "off": ("Nothing is stored.", "You re-enter details every time.")},
        example="Turn it off on shared computers."),
}


# bilingual wrappers (Hindi lives in hindi_kb*.py)
HOUSE_ADVICE = Bi(HOUSE_ADVICE, "HOUSE_ADVICE")
SIGN_ADVICE = Bi(SIGN_ADVICE, "SIGN_ADVICE")
NAK_GB = Bi(NAK_GB, "NAK_GB")
TRANSIT_KB = Bi(TRANSIT_KB, "TRANSIT_KB")
TITHI_CLASS = Bi(TITHI_CLASS, "TITHI_CLASS")
WEEKDAY_GUIDE = Bi(WEEKDAY_GUIDE, "WEEKDAY_GUIDE")
KOOT_KB = Bi(KOOT_KB, "KOOT_KB")
DOSHA_REM = Bi(DOSHA_REM, "DOSHA_REM")
CAREER_BY_PLANET = Bi(CAREER_BY_PLANET, "CAREER_BY_PLANET")
PLANET_HEALTH = Bi(PLANET_HEALTH, "PLANET_HEALTH")
REMEDY_GUIDE = Bi(REMEDY_GUIDE, "REMEDY_GUIDE")
PLANET_LUCK = Bi(PLANET_LUCK, "PLANET_LUCK")
SETTINGS_KB = Bi(SETTINGS_KB, "SETTINGS_KB")
