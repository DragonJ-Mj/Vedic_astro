from core.i18n import Bi
"""Numerology knowledge: each number explained with good/bad points, example, precautions and improvements."""

def _n(planet, title, traits, good, bad, example, careers, prec, improve, colour, day, gem, direction, metal):
    return dict(planet=planet, title=title, traits=traits, good=good, bad=bad, example=example, careers=careers,
                precautions=prec, improve=improve, colour=colour, day=day, gem=gem, direction=direction, metal=metal)

NUM_KB = {
    1: _n("Sun", "The Leader", "Independent, original, determined, a natural starter.",
          ["Natural leader and initiator", "Independent and determined", "Original thinker"], ["Ego and stubbornness", "Finds it hard to take advice", "Can be domineering or lonely"],
          "A 1 starts the company, but may struggle when a partner disagrees.", "management, entrepreneurship, government, leadership roles",
          ["Don't make big decisions just to prove a point", "Avoid dismissing others' input"], ["Practise listening before deciding", "Share credit openly", "Morning sunlight and a fixed routine"],
          "gold, orange, yellow", "Sunday", "Ruby", "East", "Gold"),
    2: _n("Moon", "The Peacemaker", "Sensitive, cooperative, intuitive, a natural diplomat.",
          ["Diplomatic and cooperative", "Intuitive and caring", "Good partner and team player"], ["Oversensitive and moody", "Indecisive, needs approval", "Avoids conflict until it explodes"],
          "A 2 mediates a team conflict, but may stay silent when hurt and resent it later.", "counselling, HR, hospitality, arts, caregiving",
          ["Don't suppress feelings to keep peace", "Avoid depending on one person for emotional support"], ["Practise saying no kindly", "Keep a regular sleep routine", "Spend time near water or nature"],
          "white, cream, silver", "Monday", "Pearl", "North-West", "Silver"),
    3: _n("Jupiter", "The Communicator", "Creative, expressive, optimistic and wise.",
          ["Creative and expressive", "Optimistic and inspiring", "Generous and wise"], ["Scattered energy", "Exaggeration and overconfidence", "Superficiality"],
          "A 3 is the life of the team and writes great copy, but may leave projects half-done.", "teaching, writing, law, advisory, media, creative fields",
          ["Don't overpromise", "Avoid spreading yourself too thin"], ["Finish one thing before starting another", "Learn from a mentor", "Teach or donate on Thursdays"],
          "yellow, saffron", "Thursday", "Yellow Sapphire", "North-East", "Gold"),
    4: _n("Rahu", "The Builder", "Practical, systematic, hard-working, unconventional streak.",
          ["Practical and hard-working", "Systematic and loyal", "Strong with technology and structure"], ["Rigid and stubborn", "Feels misunderstood, rebellious streak", "Sudden ups and downs"],
          "A 4 builds the reliable system everyone depends on, but may clash with authority or switch fields abruptly.", "engineering, IT, construction, research, accounting",
          ["Avoid get-rich-quick plans", "Don't isolate when frustrated"], ["Keep a structured routine", "Welcome feedback", "Ground yourself with regular exercise"],
          "blue, grey, electric shades", "Saturday", "Hessonite", "South-West", "Silver"),
    5: _n("Mercury", "The Adventurer", "Versatile, quick, communicative, freedom-loving.",
          ["Versatile, quick learner", "Great communicator and salesperson", "Loves freedom and travel"], ["Restless and inconsistent", "Impulsive risk-taking", "Over-indulgence"],
          "A 5 adapts to any job and talks to anyone, but may change plans before results arrive.", "sales, marketing, media, travel, trading, technology",
          ["Avoid impulsive commitments", "Watch nervous energy and sleep"], ["Commit to one goal per quarter", "Read or write daily", "Mindful breathing"],
          "green", "Wednesday", "Emerald", "North", "Bronze/Gold"),
    6: _n("Venus", "The Nurturer", "Caring, responsible, artistic, family-oriented.",
          ["Caring and responsible", "Artistic and harmonious", "Loyal family person"], ["Over-giving and controlling", "Perfectionism about people and home", "Indulgence in comfort"],
          "A 6 is the dependable family anchor, but may carry everyone's burdens and resent it.", "design, healthcare, teaching, hospitality, fashion, counselling",
          ["Don't enable others' bad habits", "Avoid overspending on comfort"], ["Set boundaries", "Make time for your own needs", "Take up a creative hobby"],
          "white, pink, pastel", "Friday", "Diamond / White Sapphire", "South-East", "Silver"),
    7: _n("Ketu", "The Seeker", "Analytical, intuitive, spiritual, private.",
          ["Analytical and wise", "Spiritual and intuitive", "Excellent researcher"], ["Aloof and secretive", "Pessimism and overthinking", "Social isolation"],
          "A 7 solves the hardest research problem but may skip social events and feel misunderstood.", "research, analysis, spirituality, science, writing, technology",
          ["Avoid long isolation", "Don't distrust everyone"], ["Meditation plus one regular social activity", "Share your findings with others", "Time in nature"],
          "white, light green, grey", "Monday", "Cat's Eye", "West", "Silver"),
    8: _n("Saturn", "The Achiever", "Disciplined, persistent, power- and money-minded.",
          ["Disciplined and persistent", "Strong sense of money and power", "Resilient through hardship"], ["Workaholic and cold", "Delays and heavy responsibilities", "Fear of failure, harsh with others"],
          "An 8 builds wealth slowly through consistency but may feel life is unfair for years.", "management, finance, law, real estate, industry, administration",
          ["Don't chase status at the cost of health and relationships", "Avoid unethical shortcuts - consequences return strongly"], ["Serve elders and workers", "Build rest into your schedule", "Practise patience and fairness"],
          "dark blue, black, navy", "Saturday", "Blue Sapphire (test carefully)", "West", "Iron"),
    9: _n("Mars", "The Humanitarian", "Compassionate, courageous, idealistic, energetic.",
          ["Compassionate and generous", "Courageous and idealistic", "Strong drive to help"], ["Anger and impatience", "Emotional intensity and burnout", "Finds it hard to let go"],
          "A 9 leads a charity drive tirelessly but may explode when others don't match the effort.", "social work, medicine, military, sports, activism, arts",
          ["Avoid heated arguments", "Watch accidents and overexertion"], ["Exercise daily", "Channel anger into service", "Practise forgiveness"],
          "red, maroon", "Tuesday", "Red Coral", "South", "Copper"),
    11: _n("Moon", "The Illuminator (master 11)", "Intuitive, visionary, inspiring - a heightened 2.",
           ["Strong intuition and inspiration", "Visionary and idealistic", "Charismatic teacher"], ["Nervous tension", "High expectations and self-doubt", "Can feel overwhelmed"],
           "An 11 inspires a group with a vision but may burn out from nervous energy.", "teaching, counselling, spiritual work, arts, innovation",
           ["Protect sleep and calm", "Ground ideas in action"], ["Meditate daily", "Take practical steps weekly", "Limit overstimulation"],
           "silver, white", "Monday", "Pearl", "North-West", "Silver"),
    22: _n("Rahu", "The Master Builder (master 22)", "Practical visionary who builds large, lasting things.",
           ["Practical visionary", "Builds large, lasting projects", "Highly disciplined"], ["Pressure and self-imposed burden", "Perfectionism", "May fall back into rigid '4' behaviour"],
           "A 22 plans an institution or large business and sees it through - but may exhaust themselves.", "architecture, large business, engineering, institutions, politics",
           ["Don't carry everything alone", "Avoid all-or-nothing thinking"], ["Break big goals into steps", "Build a reliable team", "Rest and exercise regularly"],
           "smoky blue, grey, cream", "Saturday", "Hessonite", "South-West", "Silver"),
    33: _n("Jupiter", "The Master Teacher (master 33)", "Selfless healer and guide - a heightened 6.",
           ["Selfless, healing presence", "Compassionate leadership", "Nurturing teacher"], ["Martyrdom and self-neglect", "Overburdened by others' needs", "Hard to say no"],
           "A 33 mentors many people but forgets their own health and finances.", "teaching, healing, counselling, community and spiritual leadership",
           ["Don't neglect your own needs", "Avoid taking on others' problems as yours"], ["Set firm boundaries", "Schedule personal time", "Ask for help"],
           "yellow, white, pink", "Thursday", "Yellow Sapphire", "North-East", "Gold"),
}

GRID_KB = {
    1: ("clear self-expression and identity", "difficulty asserting yourself", "strong ego or dominance (3+)", "Practise speaking up in small ways; set a morning routine; use Sun-day habits."),
    2: ("sensitivity and intuition", "less tuned in to others' feelings", "oversensitivity and moodiness", "Spend quiet time, keep sleep regular, practise empathy."),
    3: ("imagination and creativity", "low imagination or difficulty expressing ideas", "overthinking and worry", "Write or draw daily; try a creative hobby; limit rumination."),
    4: ("practicality and organisation", "disorganisation and weak structure", "stubbornness and rigidity", "Use checklists and calendars; build one daily system."),
    5: ("balance, courage and stability", "emotional imbalance or fear", "recklessness and impulsiveness", "Daily breathing/yoga; make decisions with a pause rule."),
    6: ("home harmony and responsibility", "difficulty with family duties or domestic balance", "over-worry and clinginess", "Create a home routine; spend consistent family time."),
    7: ("analysis and spiritual depth", "learning mostly through experience", "withdrawal and isolation", "Study or meditate regularly; reflect after setbacks."),
    8: ("money sense and discipline", "weak money management", "workaholism and greed", "Track expenses, automate savings, learn basics of finance."),
    9: ("idealism, compassion and good memory", "difficulty finishing things or holding ideals", "emotional extremes", "Practise completing tasks; volunteer; keep a journal."),
}

LO_SHU = [[4, 9, 2], [3, 5, 7], [8, 1, 6]]
PLANES = {
    "Mental plane (4-9-2)": ((4, 9, 2), "thinking, memory, planning", "scattered thinking, poor memory/planning", "Study, read, plan weekly."),
    "Emotional plane (3-5-7)": ((3, 5, 7), "emotional balance and intuition", "emotional ups and downs, difficulty expressing feelings", "Journal, therapy-style reflection, creative expression."),
    "Practical plane (8-1-6)": ((8, 1, 6), "action and material success", "difficulty turning ideas into results", "Set small daily targets; build habits."),
    "Thought line (4-3-8)": ((4, 3, 8), "imagination into concrete form", "ideas that never materialise", "Write ideas down and schedule first steps."),
    "Will line (9-5-1)": ((9, 5, 1), "willpower and determination", "wavering willpower", "Commit to one goal; use accountability."),
    "Action line (2-7-6)": ((2, 7, 6), "execution and consistency", "starts but doesn't sustain", "Build routines and track streaks."),
    "Determination (4-5-6)": ((4, 5, 6), "firm resolve", "yields under pressure", "Practise finishing hard tasks."),
    "Compassion (2-5-8)": ((2, 5, 8), "balanced sensitivity and practicality", "difficulty balancing heart and head", "Pause, then act with both."),
}


NUM_KB = Bi(NUM_KB, "NUM_KB")
GRID_KB = Bi(GRID_KB, "GRID_KB")
PLANES = Bi(PLANES, "PLANES")
