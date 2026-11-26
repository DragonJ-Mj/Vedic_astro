"""Document model + writers shared by Notes export and full-report export.

Items are bilingual snapshots (en + hi) taken by regenerating each block in both languages, so the
same note can be exported in English, Hindi or both. Two layouts:
  * normal      - blocks in the order you saved them
  * structured  - everything combined by purpose: all remedies in one place, all 'what NOT to do'
                  in one place, all mantras in one place, and so on."""
from __future__ import annotations

import html
import re
from datetime import datetime
from pathlib import Path

import config
from astrology.insights import Insight
from astrology.models import Section
from core import capture, i18n

LABELS = {
    "title": ("VEDIC ASTRA", "वैदिक अस्त्र"), "page": ("Section", "खंड"), "what": ("What it is", "यह क्या है"), "yours": ("In your chart", "आपकी कुंडली में"),
    "takeaway": ("Key takeaway", "मुख्य सार"), "good": ("Good points", "शुभ बिंदु"), "bad": ("Bad points / needs care", "अशुभ / ध्यान देने योग्य बिंदु"),
    "improve": ("What to DO", "क्या करें"), "precautions": ("What NOT to do / precautions", "क्या न करें / सावधानियाँ"), "remedies": ("Remedies (traditional)", "उपाय (पारंपरिक)"),
    "results": ("Expected results", "अपेक्षित परिणाम"), "example": ("Examples", "उदाहरण"), "how": ("How this was worked out", "यह कैसे निकाला गया"),
    "mantra": ("Mantras to follow", "जपने योग्य मंत्र"), "prayer": ("Prayers & deities", "प्रार्थना और देवता"), "fasting": ("Fasting / observances", "व्रत / नियम"),
    "charity": ("Charity (daan)", "दान"), "gem": ("Gemstones", "रत्न"), "rudraksha": ("Rudraksha", "रुद्राक्ष"), "practice": ("Practices & lifestyle remedies", "साधना और जीवनशैली उपाय"),
    "other": ("Other remedies", "अन्य उपाय"), "notes": ("Notes & readings", "नोट्स और व्याख्याएँ"), "tables": ("Tables & data", "तालिकाएँ और आँकड़े"),
    "structured": ("Structured summary - everything combined by purpose", "संरचित सार - उद्देश्य अनुसार सब कुछ एक साथ"),
    "normal": ("Notes in the order saved", "नोट्स - सहेजे गए क्रम में"), "generated": ("Generated", "तैयार किया गया"), "for": ("For", "व्यक्ति"),
    "disclaimer": ("Astrology and numerology are traditional belief systems. Nothing here is medical, legal or financial advice, and no remedy guarantees results.",
                   "ज्योतिष और अंक ज्योतिष पारंपरिक विश्वास-पद्धतियाँ हैं। यहाँ कुछ भी चिकित्सकीय, कानूनी या वित्तीय सलाह नहीं है, और कोई उपाय परिणाम की गारंटी नहीं देता।"),
    "saved_in": ("(saved in English only)", "(केवल हिन्दी में सहेजा गया)"),
}
REMEDY_ORDER = ["mantra", "prayer", "fasting", "charity", "gem", "rudraksha", "practice", "other"]


def lab(key: str, lang: str) -> str:
    return LABELS[key][1 if lang == "hi" else 0]


# ------------------------------------------------------------------ snapshots
def _ser(obj) -> dict | None:
    if isinstance(obj, Insight):
        return {"type": "insight", **obj.to_dict()}
    if isinstance(obj, Section):
        return {"type": "section", "title": obj.title, "quick": obj.quick, "detail": obj.detail, "kind": obj.kind}
    if isinstance(obj, capture.Static):
        return {"type": "static", "title": obj.title, "text": obj.text}
    return None


def snapshot(item) -> dict:
    """Serialise one displayed block in both languages (regenerated via .rebuild when possible)."""
    cur = i18n.language()
    out = {"en": None, "hi": None, "only": None}
    rebuild = getattr(item, "rebuild", None)
    try:
        if rebuild:
            for lang in ("en", "hi"):
                i18n.set_language(lang)
                out[lang] = _ser(rebuild())
        else:
            out[cur] = _ser(item)
            out["only"] = cur
    except Exception:       # a block that cannot be rebuilt falls back to what is on screen
        out = {"en": None, "hi": None, "only": cur}
        out[cur] = _ser(item)
    finally:
        i18n.set_language(cur)
    return out


def snapshot_page(title: str, items: list) -> dict:
    return {"page": title, "saved_at": datetime.now().strftime("%Y-%m-%d %H:%M"), "items": [snapshot(i) for i in items]}


def custom_note(text: str) -> dict:
    blk = {"type": "static", "title": "", "text": text}
    return {"page": "", "saved_at": datetime.now().strftime("%Y-%m-%d %H:%M"), "items": [{"en": blk, "hi": blk, "only": None}]}


def pick(block: dict, lang: str):
    """Return (data, fell_back). Falls back to the language the block was saved in."""
    d = block.get(lang)
    if d:
        return d, False
    other = block.get("en") or block.get("hi")
    return other, True


# ------------------------------------------------------------------ rendering model
def _clean(s: str) -> str:
    return re.sub(r"\s+", " ", str(s)).strip()


def _insight_lines(d: dict, lang: str) -> list[tuple[str, object]]:
    out = [("what", d.get("what")), ("yours", d.get("yours")), ("takeaway", d.get("takeaway"))]
    for k in ("good", "bad", "improve", "precautions"):
        out.append((k, d.get(k) or []))
    out.append(("remedies", d.get("remedies") or []))
    out += [("results", d.get("results") or []), ("example", d.get("example")), ("how", d.get("how"))]
    return out


def render_normal(notes: list[dict], lang: str, fmt: str, who: str) -> str:
    L = lambda k: lab(k, lang)
    lines = Doc(fmt)
    lines.title(f"{L('title')} - {L('normal')}", f"{L('for')}: {who} · {L('generated')}: {datetime.now():%d %b %Y %H:%M}")
    for n, note in enumerate(notes, 1):
        pl = note["payload"] if "payload" in note else note
        if pl.get("page"):
            lines.h2(f"{n}. {pl['page']}  ({pl.get('saved_at', '')})")
        for block in pl["items"]:
            d, fell = pick(block, lang)
            if not d:
                continue
            t = d.get("title") or ""
            if d["type"] == "insight":
                lines.h3(t + (f"  {L('saved_in')}" if fell and block.get('only') == 'en' and lang == 'hi' else ""))
                for key, val in _insight_lines(d, lang):
                    if key == "remedies" and val:
                        lines.label(L("remedies"))
                        lines.bullets([f"{lab(c, lang)}: {x}" for c, x in val])
                    elif isinstance(val, list) and val:
                        lines.label(L(key)); lines.bullets(val)
                    elif isinstance(val, str) and val:
                        lines.para(L(key), val)
            elif d["type"] == "section":
                lines.h3(t); lines.text(d["quick"])
                if d.get("detail"):
                    lines.pre(d["detail"])
            else:
                if t:
                    lines.h3(t)
                lines.pre(d["text"])
    lines.foot(L("disclaimer"))
    return lines.out()


def render_structured(notes: list[dict], lang: str, fmt: str, who: str) -> str:
    """Combine every saved block by purpose across all notes."""
    L = lambda k: lab(k, lang)
    buckets: dict[str, dict[str, list]] = {k: {} for k in ("takeaway", "good", "bad", "improve", "precautions", "results", "example")}
    rem: dict[str, dict[str, list]] = {c: {} for c in REMEDY_ORDER}
    narrative, tables = [], []
    for note in notes:
        pl = note["payload"] if "payload" in note else note
        for block in pl["items"]:
            d, _ = pick(block, lang)
            if not d:
                continue
            src = _clean(d.get("title", ""))
            if d["type"] == "insight":
                for k in buckets:
                    vals = d.get(k) or []
                    vals = [vals] if isinstance(vals, str) else vals
                    for v in vals:
                        if v:
                            buckets[k].setdefault(_clean(v), []).append(src)
                for c, x in d.get("remedies") or []:
                    rem.setdefault(c if c in rem else "other", {}).setdefault(_clean(x), []).append(src)
            elif d["type"] == "section":
                narrative.append((src, d["quick"], d.get("detail", "")))
            else:
                (tables if d.get("title") else narrative).append((src, d["text"], ""))
    doc = Doc(fmt)
    doc.title(f"{L('title')} - {L('structured')}", f"{L('for')}: {who} · {L('generated')}: {datetime.now():%d %b %Y %H:%M}")

    def group(title, mapping):
        if not mapping:
            return
        doc.h2(title)
        doc.bullets([f"{txt}" + (f"   [{', '.join(dict.fromkeys(s for s in srcs if s))}]" if any(srcs) else "") for txt, srcs in mapping.items()])

    group("★ " + L("takeaway"), buckets["takeaway"])
    group("✓ " + L("good"), buckets["good"])
    group("✗ " + L("bad"), buckets["bad"])
    group("✅ " + L("improve"), buckets["improve"])
    group("🚫 " + L("precautions"), buckets["precautions"])
    if any(rem.values()):
        doc.h2("🙏 " + L("remedies"))
        for c in REMEDY_ORDER:
            if rem.get(c):
                doc.h3(L(c))
                doc.bullets([f"{txt}" + (f"   [{', '.join(dict.fromkeys(s for s in srcs if s))}]" if any(srcs) else "") for txt, srcs in rem[c].items()])
    group("🎯 " + L("results"), buckets["results"])
    group("📌 " + L("example"), buckets["example"])
    if narrative:
        doc.h2("📝 " + L("notes"))
        for s, q, dt in narrative:
            doc.h3(s) if s else None
            doc.text(q)
            if dt:
                doc.pre(dt)
    for s, txt, _ in tables:
        doc.h3(s); doc.pre(txt)
    doc.foot(L("disclaimer"))
    return doc.out()


class Doc:
    """Tiny writer producing either plain text or HTML."""

    def __init__(self, fmt: str):
        self.fmt, self.buf = fmt, []

    def _a(self, txt_line: str, html_line: str):
        self.buf.append(html_line if self.fmt == "html" else txt_line)

    def title(self, t, sub):
        e = html.escape
        self._a(f"{'=' * 72}\n{t}\n{sub}\n{'=' * 72}\n", f"<h1>{e(t)}</h1><p class='sub'>{e(sub)}</p>")

    def h2(self, t):
        self._a(f"\n{'-' * 72}\n{t}\n{'-' * 72}", f"<h2>{html.escape(t)}</h2>")

    def h3(self, t):
        self._a(f"\n## {t}", f"<h3>{html.escape(t)}</h3>")

    def label(self, t):
        self._a(f"{t}:", f"<h4>{html.escape(t)}</h4>")

    def bullets(self, items):
        self._a("\n".join(f"  - {i}" for i in items), "<ul>" + "".join(f"<li>{html.escape(str(i))}</li>" for i in items) + "</ul>")

    def para(self, label, text):
        self._a(f"{label}: {text}", f"<p><b>{html.escape(label)}:</b> {html.escape(str(text))}</p>")

    def text(self, t):
        self._a(str(t), f"<p>{html.escape(str(t))}</p>")

    def pre(self, t):
        self._a(str(t), f"<pre>{html.escape(str(t))}</pre>")

    def foot(self, t):
        self._a(f"\n{'=' * 72}\n{t}", f"<hr><p class='foot'>{html.escape(t)}</p>")

    def out(self) -> str:
        return "\n".join(self.buf)


HTML_WRAP = """<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title>
<style>body{{font-family:'Noto Sans Devanagari','Segoe UI',Arial,sans-serif;max-width:900px;margin:2em auto;padding:0 1em;line-height:1.55;color:#222}}
h1{{color:#8a5a00}}h2{{border-bottom:2px solid #e0b040;padding-bottom:4px;color:#8a5a00}}h3{{color:#124e78}}h4{{margin:.6em 0 0;color:#444}}
ul{{margin:.2em 0 1em 1.2em}}pre{{background:#f6f3ea;padding:.6em;overflow:auto;font-size:.85em}}.sub{{color:#666}}.foot{{font-size:.85em;color:#a00}}
.lang{{margin-top:3em;border-top:4px double #8a5a00}}@media print{{.lang{{page-break-before:always}}}}</style></head><body>{body}</body></html>"""


def build(notes: list[dict], mode: str, lang: str, fmt: str, who: str) -> str:
    """lang: en | hi | both."""
    render = render_structured if mode == "structured" else render_normal
    langs = ["en", "hi"] if lang == "both" else [lang]
    chunks = []
    for lg in langs:
        body = render(notes, lg, fmt, who)
        chunks.append(f"<div class='lang' lang='{lg}'>{body}</div>" if fmt == "html" else body)
    text = ("\n\n" + "#" * 72 + "\n\n").join(chunks) if fmt != "html" else "".join(chunks)
    if fmt == "html":
        return HTML_WRAP.format(lang="hi" if lang == "hi" else "en", title=lab("title", "hi" if lang == "hi" else "en"), body=text)
    return text


def save(text: str, who: str, mode: str, lang: str, fmt: str, directory: Path | None = None) -> Path:
    d = directory or config.EXPORT_DIR
    d.mkdir(parents=True, exist_ok=True)
    slug = re.sub(r"[^A-Za-z0-9]+", "_", who).strip("_") or "notes"
    path = d / f"vedic_astra_{slug}_{mode}_{lang}.{'html' if fmt == 'html' else 'txt'}"
    path.write_text(text, encoding="utf-8")
    return path
