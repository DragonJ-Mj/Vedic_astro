"""Developer tool: lists strings that are still mostly English when the app is in Hindi.
Run:  python tools_check_hindi.py"""
import re, sys
from collections import Counter
from astrology.models import BirthDetails, Settings
from astrology.providers import get_provider
from core import i18n
from core.app import App
from database.repository import Repository
from reports import document as D, kundli_report

def english_words(s):
    return re.findall(r"\b[A-Za-z]{4,}\b", s)

def main():
    app = App(Repository(":memory:"))
    app.birth = BirthDetails("Test User", "2001-01-13", "10:30", "Indore", 22.7196, 75.8577, "Asia/Kolkata")
    app.chart = get_provider(app.settings).calculate_chart(app.birth)
    i18n.set_language("hi")
    bad = Counter(); total = 0
    for title, items in kundli_report.collect(app):
        for it in items:
            d = D._ser(it)
            if not d: continue
            texts = []
            for k, v in d.items():
                if isinstance(v, str): texts.append(v)
                elif isinstance(v, list):
                    for x in v: texts.append(x if isinstance(x, str) else " ".join(map(str, x)))
            for t in texts:
                total += 1
                ew = [w for w in english_words(t) if w.lower() not in {"yoga","dosha","dasha","mantra","lagna","tithi","kaal","sarp","pitra","guru","chandal","navamsa","vimshottari","sade","sati","dhaiya"}]
                if len(ew) >= 2:
                    bad[t[:140]] += 1
    print(f"{total} text fields checked; {len(bad)} unique fields still mostly English")
    for t, n in bad.most_common(60):
        print(" -", t)

if __name__ == "__main__":
    main()
