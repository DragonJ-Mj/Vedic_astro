"""Numerology suite - every number explained with good/bad points, an example, precautions and ways to improve."""
from __future__ import annotations

from datetime import date

from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from astrology import insights as I, numerology as N
from astrology.numerology_kb import LO_SHU, NUM_KB
from core.navigation import Menu, MenuItem, ask, pause
from core.terminal_ui import console, disclaimer
from .common import show_insights

NOTE = ("Numerology is a separate traditional system from astrology and is interpretive only. Name numbers depend on the exact spelling used (Pythagorean system, A=1 ... I=9, J=1 ...). "
        "Use it for self-reflection, not for decisions about health, money or relationships.")


def _dob(app): return date.fromisoformat(app.birth.date)


def _overview(app):
    b, d = app.birth, _dob(app)
    disclaimer(NOTE)
    rep = N.report(b.name, d, date.today().year)
    t = Table(title=f"Numerology overview - {b.name}", header_style="bold yellow")
    for col in ("Number", "Value", "Ruled by", "Meaning"):
        t.add_column(col)
    extra = {"Soul urge (vowels)": N.soul_urge(b.name), "Personality (consonants)": N.personality_number(b.name), "Maturity number": N.maturity_number(d, b.name)}
    for k, (v, m) in rep.items():
        t.add_row(k, str(v), N.NUM_PLANET[v], NUM_KB[v]["traits"])
    for k, v in extra.items():
        t.add_row(k, str(v), N.NUM_PLANET[v], NUM_KB[v]["traits"])
    console.print(t)
    console.print("[dim]Open the other options for a full explanation of each number.[/]")
    pause()


def _single(app, label, n, extra=""):
    show_insights([I.number_insight(n, label, extra)], 1); pause()


def _birth(app):
    d = _dob(app)
    _single(app, "Birth (Psychic) number - your day of birth, the 'public you'", N.birth_number(d), f"Born on day {d.day}.")


def _life(app):
    d = _dob(app)
    _single(app, "Life Path (Destiny) number - your life's lessons and direction", N.destiny_number(d), f"From {d:%d/%m/%Y}.")


def _name(app):
    b = app.birth
    show_insights([I.number_insight(N.expression_number(b.name), "Expression (Name) number - your talents and how you express them", f"Name: {b.name}"),
                   I.number_insight(N.soul_urge(b.name), "Soul Urge (vowels) - what you truly desire inside"),
                   I.number_insight(N.personality_number(b.name), "Personality (consonants) - how others see you"),
                   I.number_insight(N.maturity_number(_dob(app), b.name), "Maturity number - who you grow into after ~35")], 1)
    pause()


def _personal(app):
    d, today = _dob(app), date.today()
    py, pm, pd = N.personal_year(d, today.year), N.personal_month(d, today.year, today.month), N.personal_day(d, today.year, today.month, today.day)
    t = Table(title="Personal cycles", header_style="bold yellow")
    for c in ("Cycle", "Number", "Theme"):
        t.add_column(c)
    for lbl, n in ((f"Personal year {today.year}", py), (f"Personal month {today:%b %Y}", pm), (f"Personal day {today:%d %b}", pd)):
        t.add_row(lbl, str(n), NUM_KB[n]["traits"])
    console.print(t)
    months = Table(title=f"Your personal months in {today.year}", header_style="bold yellow")
    for c in ("Month", "No.", "Focus"):
        months.add_column(c)
    for m in range(1, 13):
        n = N.personal_month(d, today.year, m)
        months.add_row(date(today.year, m, 1).strftime("%B"), str(n), NUM_KB[n]["traits"].split(",")[0])
    console.print(months)
    show_insights([I.number_insight(py, f"Personal year {today.year}", "A 9-year cycle: 1 = new beginnings ... 9 = completion."),
                   I.number_insight(pm, f"This month ({today:%B})")], 1)
    pause()


def _pinnacles(app):
    d = _dob(app)
    ps = N.pinnacles(d)
    t = Table(title="Pinnacles & Challenges (life stages)", header_style="bold yellow")
    for c in ("Stage", "Ages", "Years", "Pinnacle", "Challenge"):
        t.add_column(c)
    for p in ps:
        t.add_row(str(p["stage"]), f"{p['age_from']}-{p['age_to'] or '…'}", f"{p['year_from']}-{p['year_to'] or '…'}", str(p["pinnacle"]), str(p["challenge"]))
    console.print(t)
    show_insights([I.pinnacle_insight(p) for p in ps], 1)
    pause()


def _grid(app):
    d = _dob(app)
    g = N.lo_shu(d)
    cell = lambda n: (str(n) * g["counts"][n]).center(7) if g["counts"][n] else "   ·   "
    body = "\n".join("│".join(cell(n) for n in row) + ("\n" + "───────┼───────┼───────" if i < 2 else "") for i, row in enumerate(LO_SHU))
    console.print(Panel(body, title="Lo Shu Grid (digits of your DOB + driver + conductor)", border_style="yellow", expand=False))
    console.print(f"Missing numbers: {g['missing'] or 'none'}   Repeated 3+: {g['repeated'] or 'none'}")
    show_insights([I.grid_insight(d)], 1)
    pause()


def _lucky(app):
    d = _dob(app)
    bn, lp = N.birth_number(d), N.destiny_number(d)
    dates = [x for x in range(1, 32) if N.reduce(x, False) == N.reduce(bn, False)]
    k = NUM_KB[bn if bn in NUM_KB else bn % 9 or 9]
    t = Text()
    t.append("Lucky numbers: ", style="bold green"); t.append(f"{bn}, {lp}, and friendly numbers of their planets\n")
    t.append("Lucky dates of the month: ", style="bold green"); t.append(", ".join(map(str, dates)) + "\n")
    t.append("Lucky colours: ", style="bold green"); t.append(k["colour"] + "\n")
    t.append("Lucky day / direction / metal / gem (tradition): ", style="bold green"); t.append(f"{k['day']} / {k['direction']} / {k['metal']} / {k['gem']}\n")
    console.print(Panel(t, title="Numerology lucky guide", border_style="green", padding=(1, 2)))
    console.print("[dim]Precaution: lucky items are gentle reminders, never guarantees; don't spend heavily on them. "
                  "Improve: use the colour in clothing/workspace on the lucky day and practise the number's strengths.[/]")
    pause()


def _tester(app):
    d = _dob(app)
    console.print("Enter name spellings to compare (e.g. your current name and variants). Empty line to finish.")
    variants = []
    while True:
        v = ask("Name variant", nav=False)
        if not v:
            break
        variants.append(v)
    if not variants:
        return
    rows = N.name_variants_report(variants, d)
    t = Table(title="Name-number harmony with your Life Path and Birth number", header_style="bold yellow")
    for c in ("Name", "Expression", "vs Life Path", "vs Birth no.", "Harmony score"):
        t.add_column(c)
    for r in rows:
        t.add_row(r["name"], str(r["expression"]), r["vs_life"], r["vs_birth"], str(r["score"]))
    console.print(t)
    console.print("[dim]Good: a friendly/same expression number supports your core numbers. Bad: tense combinations feel like friction. "
                  "Precaution: don't legally change your name for numerology alone; consider adding only a small spelling variant for signatures. "
                  "Higher score = more harmonious, not 'luckier'.[/]")
    pause()


def _all_numbers(app):
    nums = list(NUM_KB)
    for i, n in enumerate(nums, 1):
        console.print(f"  [bold yellow][{i}][/] {n} - {NUM_KB[n]['title']}")
    raw = ask("Pick a number to read (or A for all)", nav=True)
    if raw.lower() == "a":
        show_insights([I.number_insight(n, "Number") for n in nums], 1)
    elif raw.isdigit() and 1 <= int(raw) <= len(nums):
        show_insights([I.number_insight(nums[int(raw) - 1], "Number")], 1)
    pause()


def _compat(app):
    d = _dob(app)
    raw = ask("Other person's date of birth DD/MM/YYYY", nav=False)
    try:
        from core import validators as V
        d2 = V.parse_date(raw)
    except Exception as exc:
        console.print(f"[red]{exc}[/]"); return
    a, b = N.destiny_number(d), N.destiny_number(d2)
    kind, why = N.harmony(a, b)
    ba, bb = N.birth_number(d), N.birth_number(d2)
    kind2, why2 = N.harmony(ba, bb)
    t = Table(title="Number compatibility", header_style="bold yellow")
    for c in ("", "You", "Other", "Harmony"):
        t.add_column(c)
    t.add_row("Life Path", str(a), str(b), f"{kind}: {why}")
    t.add_row("Birth number", str(ba), str(bb), f"{kind2}: {why2}")
    console.print(t)
    console.print("[dim]Good: friendly/same numbers support easy understanding. Bad: 'tense' pairs need patience. Improve: learn the other number's strengths, "
                  "use direct, kind communication. Simplified planetary friendships are used here; real relationships depend on far more.[/]")
    pause()


def menu(app) -> Menu:
    return Menu("Numerology", [
        MenuItem("1", "🔢 Overview of all my numbers", lambda: _overview(app)),
        MenuItem("2", "Birth (Psychic) number explained", lambda: _birth(app)),
        MenuItem("3", "Life Path (Destiny) number explained", lambda: _life(app)),
        MenuItem("4", "Name numbers: Expression, Soul Urge, Personality, Maturity", lambda: _name(app)),
        MenuItem("5", "Personal year / month / day cycles", lambda: _personal(app)),
        MenuItem("6", "Pinnacles & Challenges (life stages)", lambda: _pinnacles(app)),
        MenuItem("7", "Lo Shu Grid (strengths & missing numbers)", lambda: _grid(app)),
        MenuItem("8", "Lucky numbers, dates, colours", lambda: _lucky(app)),
        MenuItem("9", "Name tester (compare spellings)", lambda: _tester(app)),
        MenuItem("10", "Read any number 1-9, 11, 22, 33", lambda: _all_numbers(app)),
        MenuItem("11", "Number compatibility with another person", lambda: _compat(app)),
    ])
