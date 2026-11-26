"""Plain-language Jyotish knowledge base: meaning, benefits, drawbacks, examples.
All of this is traditional interpretation, written to be understood by a beginner."""
from __future__ import annotations

from core.i18n import Bi

PLANET_KB = {
    "Sun": dict(
        meaning="The soul, ego, vitality and authority. Rules father figures, government, leadership, confidence, the heart and bones.",
        benefit="Natural leadership, self-respect, a clear sense of purpose, good vitality, respect from seniors.",
        drawback="Low confidence, or the opposite - an inflated ego; friction with bosses or father; low vitality.",
        example="Strong Sun: the person a team naturally looks to for decisions. Weak Sun: someone who is capable but keeps getting overlooked, or who clashes with every boss.",
        improve="Rise early and take morning sunlight, own your decisions honestly, respect father/mentors, avoid arrogance."),
    "Moon": dict(
        meaning="The mind, emotions, mother, home comfort and public popularity. Sets your emotional temperament and daily moods.",
        benefit="Emotional balance, empathy, strong memory, popularity, a settled home life.",
        drawback="Mood swings, over-thinking, anxiety, insecurity, dependence on others' approval.",
        example="Strong Moon: calm under pressure, people confide in you. Weak Moon: you replay conversations at night and a small comment can ruin the day.",
        improve="Regular sleep and routine, time near water or in nature, talk to your mother/elders, limit late-night screen time."),
    "Mars": dict(
        meaning="Energy, courage, drive, property, siblings and competitiveness.",
        benefit="Courage, stamina, decisiveness, success in sport, engineering, defence, property.",
        drawback="Anger, impatience, accidents, conflicts, rash decisions.",
        example="Strong Mars: starts the hard project others fear. Weak Mars: procrastinates on action, or explodes in arguments and regrets it.",
        improve="Daily physical exercise, channel anger into work, think 10 seconds before reacting, drive carefully."),
    "Mercury": dict(
        meaning="Intellect, speech, learning, trade, analysis and skills.",
        benefit="Sharp mind, communication skill, business sense, adaptability, good with numbers/technology.",
        drawback="Nervousness, scattered focus, overthinking, communication misunderstandings, dishonest shortcuts.",
        example="Strong Mercury: explains complex things simply and learns fast. Weak Mercury: knows a lot but struggles to express it, or starts many courses and finishes none.",
        improve="Read and write daily, learn one skill at a time, keep promises in speech, avoid gossip and half-truths."),
    "Jupiter": dict(
        meaning="Wisdom, growth, teachers, wealth, children, ethics and good fortune.",
        benefit="Good judgement, mentors and luck, financial growth, optimism, moral compass.",
        drawback="Over-optimism, weight gain, poor guidance, missed opportunities, preaching without practising.",
        example="Strong Jupiter: the right teacher appears at the right time. Weak Jupiter: you take advice from the wrong people or overspend on hope.",
        improve="Respect teachers, study scriptures or philosophy, donate on Thursdays, avoid blind risks and overpromising."),
    "Venus": dict(
        meaning="Love, marriage, beauty, art, comfort, money for pleasure and vehicles.",
        benefit="Charm, harmonious relationships, artistic talent, comforts and luxury, diplomacy.",
        drawback="Over-indulgence, relationship drama, laziness, overspending on comfort.",
        example="Strong Venus: attracts supportive partners and enjoys life without guilt. Weak Venus: confusion in relationships, or money slips away on luxuries.",
        improve="Keep your living space clean and pleasant, respect women/partner, appreciate art/music, avoid excess."),
    "Saturn": dict(
        meaning="Discipline, hard work, time, karma, service, longevity and delays.",
        benefit="Patience, endurance, mastery through effort, stable late-life success, strong work ethic.",
        drawback="Delays, loneliness, pessimism, heavy responsibility early in life, chronic fatigue.",
        example="Strong Saturn: slow, steady rise that no one can take away. Weak Saturn: efforts feel unrewarded for years and you doubt yourself.",
        improve="Be punctual and consistent, serve the elderly/workers, accept responsibility without complaining, keep a strict routine."),
    "Rahu": dict(
        meaning="Ambition, obsession, foreign matters, technology, sudden rise and illusion.",
        benefit="Rapid, unconventional success; foreign opportunities; skill in tech, media, politics.",
        drawback="Restlessness, confusion, addictions, shortcuts, over-ambition that ignores ethics.",
        example="Strong Rahu: a sudden jump in career through a new field or country. Weak Rahu: chasing trends, anxiety and unstable decisions.",
        improve="Stay grounded with routine, avoid intoxicants and get-rich-quick schemes, verify everything before committing."),
    "Ketu": dict(
        meaning="Detachment, spirituality, research, past-life skill and sudden endings.",
        benefit="Intuition, spiritual depth, research ability, freedom from material pull.",
        drawback="Isolation, confusion about goals, lack of interest in worldly success, sudden losses.",
        example="Strong Ketu: finds peace in meditation or deep research. Weak Ketu: feels directionless and drifts away from people.",
        improve="Meditation, time alone with a purpose, charity, keep one worldly goal so detachment doesn't become drifting."),
}

HOUSE_KB = {
    1: dict(meaning="Self, body, personality and overall direction of life.", benefit="Strong 1st house: confident personality, good health, clear identity.", drawback="Weak: low self-image, frequent health dips, unclear direction.", example="Someone with a strong 1st house walks into a room and is taken seriously."),
    2: dict(meaning="Money you earn and save, speech, food habits, family values.", benefit="Steady savings, pleasant speech, family support.", drawback="Cash-flow problems, harsh speech, family disputes about money.", example="Weak 2nd house: income arrives but never accumulates."),
    3: dict(meaning="Courage, effort, siblings, communication and skills.", benefit="Bold initiative, good siblings, writing/communication talent.", drawback="Laziness, fear of starting, sibling friction.", example="Strong 3rd house: launches a side business or channel without waiting for permission."),
    4: dict(meaning="Home, mother, property, vehicles, inner peace and early education.", benefit="Peaceful home, property/vehicle gains, emotional security.", drawback="Restless mind, domestic tension, delays in owning a home.", example="Weak 4th house: changing homes often and rarely feeling settled."),
    5: dict(meaning="Intelligence, creativity, children, romance and speculation.", benefit="Creative talent, good decisions, joy in children and romance.", drawback="Poor judgement in speculation, romantic disappointments, creative blocks.", example="Strong 5th house: ideas turn into recognised work."),
    6: dict(meaning="Daily work, service, competition, debts and health maintenance.", benefit="Wins over rivals, strong immunity, success in service jobs.", drawback="Constant conflicts, debts, recurring minor illnesses.", example="Well-placed 6th: handles competition and office politics calmly."),
    7: dict(meaning="Marriage, partnerships, business partners and public dealings.", benefit="Supportive spouse/partners, successful collaborations.", drawback="Delays or friction in marriage, unreliable partners.", example="Weak 7th: the same partnership problems repeat with different people."),
    8: dict(meaning="Sudden change, research, inheritance, secrets and longevity.", benefit="Depth, research ability, resilience, hidden gains.", drawback="Sudden upheavals, stress, obstacles, secrecy.", example="Strong 8th: recovers strongly after setbacks; weak 8th: life seems to bring unexpected shocks."),
    9: dict(meaning="Luck, father, mentors, dharma, higher education and long journeys.", benefit="Good fortune, guidance, higher studies, ethics.", drawback="Missed chances, conflict with mentors/father, doubt in beliefs.", example="Strong 9th: help arrives 'by chance' from a mentor."),
    10: dict(meaning="Career, status, achievements and public reputation.", benefit="Recognised career, authority, steady rise.", drawback="Career instability, lack of recognition, frequent job changes.", example="Strong 10th: a visible, respected position built over time."),
    11: dict(meaning="Gains, income streams, friends, networks and fulfilment of desires.", benefit="Multiple income sources, helpful network, wishes fulfilled.", drawback="Unfulfilled goals, unreliable friends, irregular gains.", example="Strong 11th: a friend's referral becomes a major opportunity."),
    12: dict(meaning="Expenses, rest, foreign lands, losses, isolation and spirituality.", benefit="Spiritual growth, success abroad, restful sleep.", drawback="Overspending, insomnia, hidden enemies, isolation.", example="Active 12th: money flows out through travel/medical bills - or a life settled abroad."),
}

SIGN_KB = [
    ("Fire, movable", "Initiative, courage, quick starts.", "Impatience, burnout, leaves things unfinished.", "Aries energy launches the project; it needs a partner to finish it."),
    ("Earth, fixed", "Stability, patience, practical comfort.", "Stubbornness, resistance to change, over-attachment.", "Taurus keeps a steady job for years but may refuse a better move."),
    ("Air, dual", "Curiosity, communication, versatility.", "Scattered focus, nervous energy, inconsistency.", "Gemini can talk to anyone but may juggle too many plans."),
    ("Water, movable", "Care, intuition, protectiveness.", "Moodiness, clinging, taking things personally.", "Cancer remembers every birthday but may sulk instead of speaking up."),
    ("Fire, fixed", "Confidence, generosity, leadership.", "Pride, need for applause, bossiness.", "Leo leads proudly but may struggle when not praised."),
    ("Earth, dual", "Analysis, service, attention to detail.", "Over-criticism, worry, perfectionism.", "Virgo improves every system but may nag themselves and others."),
    ("Air, movable", "Balance, diplomacy, aesthetics.", "Indecision, people-pleasing, avoiding conflict.", "Libra weighs every option so long the chance passes."),
    ("Water, fixed", "Intensity, focus, resilience.", "Jealousy, secrecy, holding grudges.", "Scorpio researches deeply but struggles to forgive."),
    ("Fire, dual", "Optimism, wisdom-seeking, freedom.", "Preachiness, restlessness, overpromising.", "Sagittarius inspires others but may skip the fine print."),
    ("Earth, movable", "Discipline, ambition, responsibility.", "Coldness, workaholism, pessimism.", "Capricorn climbs steadily but may forget to enjoy the view."),
    ("Air, fixed", "Originality, humanitarian thinking, independence.", "Detachment, stubborn ideas, aloofness.", "Aquarius sees the future but may feel distant from people."),
    ("Water, dual", "Compassion, imagination, spiritual sensitivity.", "Escapism, confusion, absorbing others' moods.", "Pisces heals others but may avoid practical decisions."),
]

NAK_KB = [
    "quick starter and healer, restless energy", "intense and responsible, carries heavy burdens", "sharp and critical, a purifier with a fiery temper",
    "charming, creative, loves comfort and beauty", "curious seeker with a restless searching mind", "stormy intellect, grows through upheaval",
    "optimistic, recovers and renews after setbacks", "nurturing, disciplined, steady and dependable", "perceptive and guarded, can be secretive or manipulative",
    "regal, proud of heritage, authority-minded", "pleasure-loving, creative and generous", "principled helper, success through service",
    "skilful with hands, witty and resourceful", "artistic perfectionist and builder", "independent like the wind, business-minded",
    "goal-driven and determined, highly competitive", "loyal and devoted, good in teams and abroad", "protective senior, powerful but can feel lonely at the top",
    "investigative, digs to the root, dramatic life changes", "enthusiastic, persuasive, invincible spirit", "principled and enduring, lasting late success",
    "great listener and learner, strong communicator", "rhythmic, ambitious, wealth and group-oriented", "independent healer-researcher, secretive",
    "intense idealist, transformative and unconventional", "deep, calm and wise, compassionate endurance", "gentle protector and guide, creative or spiritual",
]

YOGA_KB = {
    "Raj Yoga": dict(what="A link between a kendra lord (4/7/10) and a trikona lord (5/9).", benefit="Authority, recognition, rise in status.", drawback="Results appear mostly in the dashas of the planets involved; if they are weak the effect is muted.", example="A person gets steady promotions and leadership roles during the Mahadasha of one of the yoga planets.", tip="Use the yoga's dasha periods for big career moves."),
    "Dhan Yoga": dict(what="Lords of the 2nd/11th connected with each other or with the 5th/9th lords.", benefit="Capacity to earn and accumulate wealth.", drawback="Wealth must still be managed - the yoga gives potential, not automatic riches.", example="Income grows after age ~30 and savings build when spending is disciplined.", tip="Invest in the periods of the yoga planets; keep spending in check."),
    "Gajakesari Yoga": dict(what="Jupiter in a kendra from the Moon.", benefit="Good reputation, wisdom, lasting influence, resilience.", drawback="Weak if Jupiter is debilitated or combust.", example="A respected adviser others turn to in difficult times.", tip="Cultivate learning and teaching; share knowledge."),
    "Budhaditya Yoga": dict(what="Sun and Mercury in the same sign.", benefit="Sharp intellect, communication, analytical skill.", drawback="Mercury too close to the Sun (combust) weakens it and can make you opinionated.", example="A strong presenter and problem-solver.", tip="Write and speak - put the mind to visible use."),
    "Ruchaka": dict(what="Mars in own/exalted sign in a kendra.", benefit="Courage, leadership, physical strength.", drawback="Temper and aggression if unchecked.", example="A commander-type personality in sport or defence.", tip="Channel energy into discipline."),
    "Bhadra": dict(what="Mercury in own/exalted sign in a kendra.", benefit="Brilliant intellect, business and speech skill.", drawback="Over-analysis, nervousness.", example="A natural trader or writer.", tip="Choose focus over variety."),
    "Hamsa": dict(what="Jupiter in own/exalted sign in a kendra.", benefit="Wisdom, ethics, respected position.", drawback="Complacency or preaching.", example="A teacher/mentor figure.", tip="Practise what you teach."),
    "Malavya": dict(what="Venus in own/exalted sign in a kendra.", benefit="Beauty, comfort, charm, success in arts/luxury.", drawback="Indulgence.", example="Attractive lifestyle and good relationships.", tip="Balance comfort with discipline."),
    "Shasha": dict(what="Saturn in own/exalted sign in a kendra.", benefit="Authority through discipline, stability, command over workers.", drawback="Coldness, heavy responsibility.", example="A slow but powerful rise in organisations.", tip="Stay humble and fair."),
    "Vipreet Raj Yoga": dict(what="A 6th/8th/12th lord placed in another dusthana.", benefit="Gains after difficulty; reversals turn into advantages.", drawback="Success often arrives after a struggle.", example="A setback (job loss, failure) later becomes the reason for a better position.", tip="Don't quit at the low point."),
    "Neecha Bhanga": dict(what="Cancellation of a planet's debilitation.", benefit="A weak planet becomes a source of late strength.", drawback="Early struggle in that planet's area.", example="Difficult start in studies/career, strong rise later.", tip="Persist - the rise is delayed, not denied."),
    "Mangal": dict(what="Mars in 1/2/4/7/8/12 (from Lagna/Moon).", benefit="Strong drive and passion; many cases are cancelled.", drawback="Friction/intensity in marriage if unmanaged.", example="Arguments in marriage over small matters - or a partner who is equally strong-willed.", tip="Check cancellations; match with a similar chart; practise patience."),
    "Kaal Sarp": dict(what="All planets between Rahu and Ketu.", benefit="Intense focus and late, strong success in many charts.", drawback="Delays, ups and downs, a sense of being 'stuck'.", example="Years of effort before a breakthrough, then fast progress.", tip="Stay consistent; avoid shortcuts."),
    "Pitra": dict(what="Sun with a node, or a node in the 9th house.", benefit="Awareness of duty to family and ancestors.", drawback="Obstacles related to father, luck or family patterns.", example="Delays in luck or tension with father until duties are honoured.", tip="Charity, respect for elders, tarpan if traditional."),
    "Guru Chandal": dict(what="Jupiter with Rahu.", benefit="Out-of-the-box thinking, worldly success.", drawback="Questioning of tradition, poor advice, ethical tests.", example="Following a fashionable but risky guru or scheme.", tip="Verify advisers; keep ethics non-negotiable."),
    "Vish": dict(what="Saturn with the Moon.", benefit="Maturity and endurance.", drawback="Mental heaviness, pessimism, early emotional strain.", example="A serious child who later becomes highly reliable.", tip="Build joy into routine; seek supportive company."),
}

DASHA_KB = {
    "Sun": dict(theme="Identity, authority, career visibility (6 yrs).", benefit="Recognition, leadership, government/authority links.", drawback="Ego clashes, health strain on heart/eyes, conflict with seniors.", example="Promotion to a leadership role - or a dispute with the boss.", advice="Lead with humility; take morning sunlight; avoid ego battles."),
    "Moon": dict(theme="Mind, home, emotions, public (10 yrs).", benefit="Emotional growth, home/property comfort, popularity.", drawback="Mood swings, anxiety, dependence on others.", example="Buying a home - or sleeplessness from overthinking.", advice="Protect sleep and routine; stay close to supportive family."),
    "Mars": dict(theme="Action, energy, property, competition (7 yrs).", benefit="Courage, property gains, victory over rivals.", drawback="Anger, accidents, conflicts.", example="Starting a bold venture - or a heated argument that costs a relationship.", advice="Exercise daily; pause before reacting; drive carefully."),
    "Rahu": dict(theme="Ambition, foreign, technology, sudden change (18 yrs).", benefit="Rapid rise, foreign/tech opportunities, unconventional success.", drawback="Confusion, shortcuts, anxiety, scams.", example="A sudden move abroad or viral rise - or a risky investment gone wrong.", advice="Verify everything; stay ethical and grounded."),
    "Jupiter": dict(theme="Wisdom, growth, wealth, marriage/children (16 yrs).", benefit="Good fortune, mentors, financial growth, family expansion.", drawback="Over-optimism, weight gain, poor judgement from complacency.", example="A mentor opens a door - or you overspend on a big plan.", advice="Learn, teach and invest wisely."),
    "Saturn": dict(theme="Discipline, responsibility, karma (19 yrs).", benefit="Lasting achievement through hard work; maturity.", drawback="Delays, fatigue, loneliness, heavy duties.", example="A slow-built career - or years of effort with little acknowledgment.", advice="Be consistent; serve others; avoid shortcuts and complaining."),
    "Mercury": dict(theme="Learning, business, communication (17 yrs).", benefit="Skills, trade profits, networking, education.", drawback="Anxiety, scattered focus, communication errors.", example="Launching a business or learning a new skill - or contract disputes from careless wording.", advice="Document agreements; learn steadily."),
    "Ketu": dict(theme="Detachment, spirituality, endings (7 yrs).", benefit="Spiritual growth, research, freedom from attachments.", drawback="Isolation, sudden losses, lack of direction.", example="Leaving a job to pursue deeper work - or drifting without a plan.", advice="Meditate; keep one practical goal."),
    "Venus": dict(theme="Love, comfort, art, wealth (20 yrs).", benefit="Relationships, luxury, creative success, vehicles.", drawback="Indulgence, relationship drama, overspending.", example="Marriage or a creative breakthrough - or comfort turning into laziness.", advice="Enjoy in moderation; stay disciplined."),
}

GEM_KB = {
    "Sun": dict(gem="Ruby (Manik)", sub="Red garnet / red spinel", metal="Gold or copper", finger="Ring finger", day="Sunday morning", why="Strengthens solar qualities: confidence, vitality, authority."),
    "Moon": dict(gem="Pearl (Moti)", sub="Moonstone", metal="Silver", finger="Little or ring finger", day="Monday evening", why="Calms and strengthens the mind and emotions."),
    "Mars": dict(gem="Red Coral (Moonga)", sub="Red carnelian", metal="Copper or gold", finger="Ring finger", day="Tuesday morning", why="Boosts courage, drive and stamina."),
    "Mercury": dict(gem="Emerald (Panna)", sub="Green aventurine / peridot", metal="Gold", finger="Little finger", day="Wednesday morning", why="Sharpens intellect, speech and business skill."),
    "Jupiter": dict(gem="Yellow Sapphire (Pukhraj)", sub="Citrine / yellow topaz", metal="Gold", finger="Index finger", day="Thursday morning", why="Supports wisdom, fortune, finances and guidance."),
    "Venus": dict(gem="Diamond (Heera)", sub="White sapphire / zircon", metal="Silver or platinum", finger="Middle or ring finger", day="Friday morning", why="Enhances relationships, comfort and artistic talent."),
    "Saturn": dict(gem="Blue Sapphire (Neelam)", sub="Amethyst / lapis", metal="Silver or iron", finger="Middle finger", day="Saturday evening", why="Builds discipline and endurance - but is considered very powerful."),
    "Rahu": dict(gem="Hessonite (Gomed)", sub="Orange zircon", metal="Silver", finger="Middle finger", day="Saturday evening", why="Steadies ambition and confusion."),
    "Ketu": dict(gem="Cat's Eye (Lehsunia)", sub="Tiger's eye", metal="Silver", finger="Middle finger", day="Tuesday/Saturday", why="Supports intuition and focus."),
}

DOS_DONTS = {
    "Sun": dict(do=["Wake early and spend 10 minutes in morning sun", "Take responsibility openly; lead by example", "Respect father/mentors"], dont=["Avoid ego fights with seniors", "Don't take credit for others' work", "Avoid skipping meals and sunlight for long periods"]),
    "Moon": dict(do=["Keep a fixed sleep time", "Spend time near water/green spaces", "Talk to mother/elders regularly"], dont=["Avoid late-night overthinking and scrolling", "Don't make big decisions when emotional", "Avoid isolating when sad"]),
    "Mars": dict(do=["Exercise 30 minutes daily", "Channel anger into work or sport", "Complete tasks you start"], dont=["Avoid arguments when angry", "Don't drive/ride rashly", "Avoid risky physical shortcuts"]),
    "Mercury": dict(do=["Read/write daily", "Finish one skill before starting another", "Keep promises in speech"], dont=["Avoid gossip and half-truths", "Don't sign documents unread", "Avoid multitasking overload"]),
    "Jupiter": dict(do=["Respect teachers; keep learning", "Donate or share knowledge on Thursdays", "Plan finances with a long view"], dont=["Avoid overpromising", "Don't follow advice blindly", "Avoid overeating/sugar"]),
    "Venus": dict(do=["Keep home/workspace clean and pleasant", "Respect women and your partner", "Enjoy art/music in moderation"], dont=["Avoid impulsive luxury spending", "Don't drift into drama in relationships", "Avoid laziness"]),
    "Saturn": dict(do=["Follow a strict daily routine", "Serve elders/workers", "Be punctual and patient"], dont=["Avoid shortcuts and complaining", "Don't delay responsibilities", "Avoid isolating yourself"]),
    "Rahu": dict(do=["Stay grounded with routine", "Verify facts before committing", "Limit screen/online obsession"], dont=["Avoid intoxicants and get-rich-quick schemes", "Don't act on rumours", "Avoid lying to get ahead"]),
    "Ketu": dict(do=["Meditate daily (even 10 minutes)", "Keep one concrete worldly goal", "Help others quietly"], dont=["Avoid withdrawing from loved ones", "Don't make life-altering exits in anger", "Avoid aimless drifting"]),
}

AREA_ADVICE = {
    "Career & Status": dict(practical=["Build a visible portfolio of results", "Find a mentor in your field", "Avoid switching jobs in impulsive bursts", "Document achievements each quarter"], avoid=["Quitting during frustration", "Office politics and gossip"]),
    "Wealth & Savings": dict(practical=["Automate savings the day income arrives", "Track expenses monthly", "Build 6 months of emergency funds", "Learn before investing"], avoid=["Get-rich-quick schemes", "Lending without written terms"]),
    "Love & Marriage": dict(practical=["Practise clear, calm communication", "Invest time before expecting commitment", "Work on your own emotional habits first", "Discuss money and family expectations early"], avoid=["Rushing commitment due to pressure", "Ignoring repeated red flags"]),
    "Health & Vitality": dict(practical=["Fix sleep schedule", "Walk or exercise daily", "Get regular check-ups", "Eat on time, reduce sugar and junk"], avoid=["Ignoring symptoms", "Skipping meals/sleep for work"]),
    "Education & Intellect": dict(practical=["Study in fixed short blocks", "Teach what you learn", "Keep one primary subject at a time", "Review weekly"], avoid=["Multitasking among many courses", "Cramming at night"]),
    "Home & Family": dict(practical=["Spend regular quality time with family", "Keep the home organised and calm", "Resolve conflicts promptly and kindly", "Plan property decisions carefully"], avoid=["Bringing office stress home", "Silent resentment"]),
    "Mind & Spirituality": dict(practical=["10 minutes of meditation or prayer daily", "Journal your thoughts", "Spend time in nature", "Limit news/social media"], avoid=["Escaping into distractions", "Making decisions when anxious"]),
    "Courage & Effort": dict(practical=["Start tasks before you feel ready", "Set small daily targets", "Exercise to build confidence", "Take calculated risks"], avoid=["Procrastination", "Impulsive aggression"]),
}


# bilingual wrappers (Hindi lives in hindi_kb*.py)
PLANET_KB = Bi(PLANET_KB, "PLANET_KB")
HOUSE_KB = Bi(HOUSE_KB, "HOUSE_KB")
SIGN_KB = Bi(SIGN_KB, "SIGN_KB")
NAK_KB = Bi(NAK_KB, "NAK_KB")
YOGA_KB = Bi(YOGA_KB, "YOGA_KB")
DASHA_KB = Bi(DASHA_KB, "DASHA_KB")
GEM_KB = Bi(GEM_KB, "GEM_KB")
DOS_DONTS = Bi(DOS_DONTS, "DOS_DONTS")
AREA_ADVICE = Bi(AREA_ADVICE, "AREA_ADVICE")
