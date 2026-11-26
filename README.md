# ☸ VEDIC ASTRA ☸ — The Indian Astrology Engine

A 100% terminal Vedic (Jyotish) astrology application in Python. Animated start-up, interactive
menus, North/South Indian charts, Vimshottari dasha, Yogas & Doshas, transits, Panchang,
Ashtakoota matching, numerology, SQLite profiles and TXT/PDF reports. English + Hindi UI,
quick and detailed views.

## Run
```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # optional: only needed for Prokerala
python main.py                    # add --no-anim to skip the intro
pytest                            # 55 tests
```
Navigation everywhere: `B` back · `H` home · `0` exit · `R` refresh/recalculate.

## What's new in v1.3 - Hindi everywhere, Notes, structured export
- **Hindi + English, switch anytime, anywhere**: press **L** on any menu, page, pager or prompt (or type `/l` at a typing prompt). The page redraws instantly in the other language and your choice is remembered. Hindi covers menus, tables, every explanation card, yogas/doshas, transits, panchang, numerology and exports.
- **Richer cards on every page**: What it is · In your chart · ★ takeaway · Good / Bad side by side · **What to DO** · **What NOT to do** · Remedies (grouped: mantra, prayer, fasting, charity, gem...) · **Expected results (if followed / if ignored)** · Example · How it was worked out. Detailed view is now the default.
- **📝 Notes**: press **N** on any page to add that page (or at a card pager, just that card) to your notes; each new N appends below the previous. Press **V** anywhere (or menu 21) to read, write your own note, delete or export. Notes are saved as bilingual snapshots, so a note saved in English can be exported in Hindi.
- **Export** (Notes and Full Report): choose **1 Normal** (in the order saved) or **2 Structured** (everything combined by purpose: all remedies/mantras/charity/gems in one place, all "what NOT to do" in one place, all good points, bad points, what to do, expected results...), then **English / हिन्दी / Both**, then **.txt or .html** (open the HTML in a browser and Print → Save as PDF for correct Hindi PDF).
- Dev tool: `python tools_check_hindi.py` lists any text still English in Hindi mode.

## What's new in v1.2 - explanations on EVERY page
Every screen now ends with **Good points · Bad points · Precautions · Remedies (traditional) · How to improve (practical) · Example**, computed from *your* chart:
- Charts (D1/D9/Bhava), planet table, 12 houses, nakshatras, Lagna/Moon/Sun signs
- General, Career (10 topics + suitable fields), Health (all 9 planets, with medical disclaimer), Marriage (+ ideal-partner profile)
- Dasha (current, previous, next, timeline), Yogas & Doshas (each with remedies), Transits (each planet), Sade Sati/Dhaiya **life timeline**
- Remedies (what each remedy type is, how to do it, benefit, drawback, precautions), Compatibility (every koot explained + overall), Panchang, Settings (every option explained)
- **Numerology suite [13]**: Birth, Life Path, Expression, Soul Urge, Personality, Maturity, Personal year/month/day, Pinnacles & Challenges, Lo Shu grid (strengths/missing numbers), lucky numbers/dates/colours, name-spelling tester, number compatibility; all of 1-9 + 11/22/33 explained
- **[20] Today's Guide & Muhurat**: Panchang + your Moon-based day rating + Choghadiya + Hora + Rahu Kaal/Yamaganda/Gulika + best slot for an activity
- Life Report adds Lucky guide, Suitable careers, Ideal partner; Learn adds numbers, remedy types, quiz
- Full report export includes planet-by-planet, house-by-house, numerology and lucky guide

## What's new in v1.1
- **Guided entry wizard**: Name → Enter → DOB → Enter → Time → Enter → City, with a live **preview** of your entries, edit-one, **clear-one / clear-all**, `<` to step back, `L` to load a saved profile.
- **Saved-profile previews**: table with Lagna/Moon/Nakshatra, then a full detail card (Load / Delete / Back).
- **[15] Life Report & Guidance**: visual charts · what is STRONG · what is WEAK · improvement plan by 8 life areas · gemstone guide (what to wear, why, what to avoid, substitutes) · do's & don'ts · next 12 months · 10-year heat-map · dasha story. Each item shows *why (from your chart) → meaning → example → what to do*.
- **[16] Learn: Explain Everything**: planets, houses, signs, nakshatras, yogas/doshas, dashas — meaning, benefits, drawbacks, examples, and how each shows up in *your* chart.
- Full report export now includes all of the above.

## How calculations work (read this)
Providers only supply **sidereal longitudes, speeds and the ascendant**. Everything else
(rashi, nakshatra/pada, whole-sign houses, dignity, combustion, aspects, dasha, yogas…) is derived
by one shared engine, so every provider gives comparable results.

| Provider | Needs | Status |
|---|---|---|
| `local` (default) | nothing — Swiss Ephemeris (Moshier) via `pyswisseph`, offline | **Tested** (Sun/Moon/Lagna sanity-checked, panchang cross-checked) |
| `prokerala` | `PROKERALA_CLIENT_ID/SECRET` in `.env` | **Written to Prokerala's docs, NOT tested against a live account.** Parsing/error handling is unit-tested with fake responses. |

`Settings → Compare providers on this chart` runs all providers on your data and prints the
longitude differences — use it to decide which provider to trust (your blueprint's
"choose after testing" step). Add a new API by writing one class with `raw_positions()` in
`astrology/providers/` and registering it in `providers/__init__.py`.

Defaults: Sidereal · Lahiri · Whole Sign · Vimshottari · Mean node · North chart. All visible on the
dashboard, in reports, and switchable in Settings.

## Calculated vs interpretive
Panels are labelled **CALCULATED** (cyan) or **TRADITIONAL INTERPRETATION** (magenta). Interpretations are
rule-based from the chart (house lords, dignity, aspects, dasha lords, transit rules) — not random text —
but they are still tradition, not fact. If data is missing the app says so instead of inventing it.

## Safeguards from the blueprint
- Birth time: exact / approximate / **unknown** (noon is a flagged placeholder; house-based results carry warnings)
- Historical timezone via `zoneinfo` for the actual birth date
- Provider failures show a clear error with Retry / switch-to-local
- Charts cached in SQLite (saves API credits, offline history)
- Local saving is opt-in (asked on first run); profile delete + "delete all data" in Settings
- Health/gemstone/remedy content shown as tradition with disclaimers

## Known limitations (be aware)
- Numerology uses the Pythagorean system; number "harmony" uses simplified planetary friendships (traditions differ). Choghadiya/Hora use the standard cyclic tables; verify against a local panchang for ritual use.
- Good/bad lists are rule-based readings of your chart plus traditional meanings - useful for reflection, not proof of outcomes.
- Life-area scores, forecasts and gem advice are **transparent rule-based indicators** (house lords, dignity, functional nature, dasha lords, Jupiter/Saturn transit from the Moon), not predictions of fact. Gem logic follows the common classical rule (Lagna/5th/9th lords supportive; 6th/8th/12th lords cautioned) — astrologers differ.
- **Ashtakoota**: Varna, Tara, Graha Maitri, Gana, Bhakoot, Nadi follow the standard rules; **Yoni (4/0/2) and Vashya scoring are simplified** — verify against a full table for real decisions.
- Planet "strength" is a simple indicator (dignity + house + combustion), **not Shadbala**.
- Dosha/yoga rules are the common classical ones with the usual exceptions; schools differ.
- Transit predictions apply classical favourable-house rules from the Moon; Vedha is not applied.
- Hindi text was written by an AI assistant: please have a native speaker review it (especially remedies and classical terms). Rare dynamic strings may still show English - run `python tools_check_hindi.py`. Rich draws Devanagari conjuncts correctly in modern terminals but box borders can look slightly uneven in some fonts.
- PDF export was replaced by HTML (print to PDF from a browser) because plain PDF libraries cannot shape Hindi conjuncts.
- Birthplace lookup outside the built-in Indian city list needs internet (Nominatim) or manual `lat, lon, timezone`.
- Astrology is a traditional belief system; nothing here is medical, legal or financial advice.

## Layout
`main.py` · `config.py` · `core/` (UI, navigation, animation, location, i18n, app state) ·
`astrology/` (engine, providers, dasha, yoga, dosha, panchang, transit, compatibility, numerology) ·
`modules/` (one file per menu) · `database/` · `reports/` · `tests/`
