"""Today's Guide: one screen that combines Panchang, Moon transit (Chandra/Tara bala), weekday guidance and best time slots."""
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from rich.panel import Panel
from rich.text import Text

from astrology import insights as I, muhurta, panchang as P, transit as T
from astrology.knowledge2 import WEEKDAY_GUIDE
from astrology.remedies import REMEDY
from core.navigation import pause
from core.terminal_ui import console, error
from .common import insight_panel


def run(app):
    b, c = app.birth, app.chart
    now = datetime.now(ZoneInfo(b.tz))
    pg = P.compute(app.provider(), now, b.lat, b.lon)
    daily = T.daily(c, app.provider(), now.astimezone(timezone.utc))
    dt = muhurta.day_times(now, b.lat, b.lon)
    wk = WEEKDAY_GUIDE[pg.weekday]
    r = REMEDY[wk[0]]
    t = Text()
    t.append(f"{now:%A, %d %B %Y}\n\n", style="bold")
    t.append("Panchang: ", style="bold cyan"); t.append(f"{pg.tithi} ({pg.paksha}), Nakshatra {pg.nakshatra}, Yoga {pg.yoga}, Karana {pg.karana}\n")
    t.append("Your day (from your Moon): ", style="bold cyan"); t.append("\n  " + "\n  ".join(daily) + "\n")
    t.append(f"\n{pg.weekday} ({wk[0]}) is good for: ", style="bold green"); t.append(wk[1] + "\n")
    t.append("Avoid today: ", style="bold red"); t.append(wk[2] + "\n")
    if dt:
        t.append("\nAvoid starting things during: ", style="bold red")
        t.append(f"Rahu Kaal {dt.rahu[0]:%I:%M %p}-{dt.rahu[1]:%I:%M %p}, Yamaganda {dt.yama[0]:%I:%M %p}-{dt.yama[1]:%I:%M %p}, Gulika {dt.gulika[0]:%I:%M %p}-{dt.gulika[1]:%I:%M %p}\n")
        best = muhurta.best_slots(dt, "Business / money matters", now)
        if best:
            t.append("Best slots for important work: ", style="bold green"); t.append("; ".join(f"{s.fmt()} ({n})" for s, n in best[:3]) + "\n")
    else:
        error("Sunrise/sunset unavailable - timing windows skipped.")
    t.append(f"\nMantra of the day ({wk[0]}): ", style="bold magenta"); t.append(f"{r['mantra']}  |  Prayer: {r['deity']}  |  Charity: {r['charity']}\n")
    console.print(Panel(t, title="☸ TODAY'S GUIDE ☸", border_style="yellow", padding=(1, 2)))
    console.print(insight_panel(I.panchang_insight(pg)))
    pause()
