"""My Notes: N adds the current page/card, V opens this menu. Notes are bilingual snapshots, so they can be read
and exported in English or Hindi. Export offers a normal layout or a structured layout that merges everything by purpose."""
from __future__ import annotations

from rich.panel import Panel
from rich.text import Text

from astrology.insights import Insight
from core import capture, i18n
from core.i18n import L
from core.navigation import Menu, MenuItem, ask, pause
from core.terminal_ui import console, error, info, warn
from reports import document as D
from .common import insight_panel


def _key(app):
    return app.profile_id if app.consent else None


def add_current(app) -> None:
    items = capture.current_items()
    if not items:
        warn(L("Nothing on this page to save yet.", "इस पृष्ठ पर अभी सहेजने के लिए कुछ नहीं है।"))
        return
    payload = D.snapshot_page(capture.PAGE_TITLE or L("Note", "नोट"), items)
    app.repo.add_note(_key(app), payload)
    n = len(app.repo.list_notes(_key(app)))
    info(L(f"Added {len(items)} block(s) to your notes (now {n} saved). Press V to read or export them.",
           f"{len(items)} खंड आपके नोट्स में जुड़ गए (कुल {n})। पढ़ने या निर्यात के लिए V दबाएँ।"))
    if _key(app) is None:
        warn(L("Local saving is OFF or no profile is active: notes live only for this session - export them before exiting.",
               "स्थानीय सहेजना बंद है या कोई प्रोफ़ाइल सक्रिय नहीं: नोट्स केवल इस सत्र में रहेंगे - बाहर निकलने से पहले निर्यात करें।"))


def open_notes(app) -> None:
    """V hotkey: open the notes menu without losing the page the user was on."""
    saved = (list(capture.PAGE), capture.PAGE_TITLE, capture.FOCUS)
    try:
        menu(app).run()
    finally:
        capture.PAGE[:] = saved[0]
        capture.PAGE_TITLE, capture.FOCUS = saved[1], saved[2]


def _render_note(note: dict, lang: str) -> None:
    pl = note["payload"]
    console.print(Panel(f"[bold]{pl.get('page') or L('Note', 'नोट')}[/]  [dim]{pl.get('saved_at', '')}[/]", border_style="yellow"))
    for block in pl["items"]:
        d, fell = D.pick(block, lang)
        if not d:
            continue
        if d["type"] == "insight":
            console.print(insight_panel(Insight.from_dict({k: v for k, v in d.items() if k != "type"}), "detailed"))
        elif d["type"] == "section":
            body = Text(d["quick"])
            if d.get("detail"):
                body.append("\n\n" + d["detail"], style="dim")
            console.print(Panel(body, title=f"[bold]{d['title']}[/]", border_style="magenta"))
        else:
            console.print(Panel(Text(d["text"]), title=d.get("title") or L("My note", "मेरा नोट"), border_style="cyan"))


def _read(app) -> None:
    notes = app.repo.list_notes(_key(app))
    if not notes:
        warn(L("No notes yet. Press N on any page to add it here.", "अभी कोई नोट नहीं। किसी भी पृष्ठ पर N दबाकर यहाँ जोड़ें।"))
        return
    for i, note in enumerate(notes, 1):
        console.print(f"[bold yellow]━━ {L('Note', 'नोट')} {i}/{len(notes)} ━━[/]")
        _render_note(note, i18n.language())
        if i < len(notes):
            ask(L("Enter = next note · B = back", "Enter = अगला नोट · B = वापस"))


def export_flow(app, notes: list, who: str) -> None:
    """Ask: layout (normal / structured), language (English / Hindi / both), file type; then write the file."""
    if not notes:
        warn(L("Nothing to export yet.", "निर्यात के लिए अभी कुछ नहीं है।")); return
    console.print(Panel(L("[bold]1  Normal export[/] - blocks exactly as you saved them, in order.\n"
                          "[bold]2  Structured export[/] - everything combined by purpose: all remedies in one place, all 'what NOT to do' in one place, "
                          "all mantras in one place, all good points, bad points, what to do, expected results...",
                          "[bold]1  सामान्य निर्यात[/] - जैसा आपने सहेजा, उसी क्रम में।\n"
                          "[bold]2  संरचित निर्यात[/] - उद्देश्य अनुसार सब एक साथ: सारे उपाय एक जगह, सारे 'क्या न करें' एक जगह, सारे मंत्र एक जगह, "
                          "सभी शुभ/अशुभ बिंदु, क्या करें, अपेक्षित परिणाम..."), title=L("Export layout", "निर्यात का प्रारूप"), border_style="yellow"))
    mode = {"1": "normal", "2": "structured"}.get(ask(L("Layout [1/2]", "प्रारूप [1/2]")))
    if not mode:
        error(L("Choose 1 or 2.", "1 या 2 चुनें।")); return
    lang = {"1": "en", "2": "hi", "3": "both"}.get(ask(L("Language: 1 English · 2 हिन्दी · 3 Both", "भाषा: 1 English · 2 हिन्दी · 3 दोनों")))
    if not lang:
        error(L("Choose 1, 2 or 3.", "1, 2 या 3 चुनें।")); return
    fmt = {"1": "txt", "2": "html"}.get(ask(L("File type: 1 Text (.txt) · 2 Web page (.html - best for Hindi, print to PDF)", "फ़ाइल: 1 टेक्स्ट (.txt) · 2 वेब पेज (.html - हिन्दी के लिए सर्वश्रेष्ठ, PDF में प्रिंट करें)")))
    if not fmt:
        error(L("Choose 1 or 2.", "1 या 2 चुनें।")); return
    text = D.build(notes, mode, lang, fmt, who)
    path = D.save(text, who, mode, lang, fmt)
    info(L(f"Saved: {path}", f"सहेजा गया: {path}"))
    if fmt == "html":
        console.print(L("[dim]Tip: open this file in a browser and use Print → Save as PDF for a PDF with correct Hindi.[/]", "[dim]सुझाव: इस फ़ाइल को ब्राउज़र में खोलें और सही हिन्दी वाले PDF के लिए Print → Save as PDF चुनें।[/]"))


def _export(app) -> None:
    export_flow(app, app.repo.list_notes(_key(app)), app.birth.name if app.birth else "notes")


def _own(app) -> None:
    txt = ask(L("Type your note (Enter to cancel)", "अपना नोट लिखें (रद्द करने के लिए Enter)"), nav=False)
    if txt:
        app.repo.add_note(_key(app), D.custom_note(txt))
        info(L("Your note was added.", "आपका नोट जुड़ गया।"))


def _delete(app) -> None:
    notes = app.repo.list_notes(_key(app))
    for i, n in enumerate(notes, 1):
        console.print(f"  [bold yellow][{i}][/] {n['payload'].get('page') or L('Note', 'नोट')}  [dim]{n['payload'].get('saved_at', '')} · {len(n['payload']['items'])} block(s)[/]")
    raw = ask(L("Note number to delete (Enter to cancel)", "हटाने के लिए नोट संख्या (रद्द करने के लिए Enter)"), nav=False)
    if raw.isdigit() and 1 <= int(raw) <= len(notes):
        app.repo.delete_note(_key(app), notes[int(raw) - 1]["id"])
        info(L("Deleted.", "हटा दिया।"))


def _clear(app) -> None:
    if ask(L("Delete ALL notes? Type YES", "सारे नोट्स हटाएँ? YES लिखें"), nav=False) == "YES":
        app.repo.clear_notes(_key(app))
        info(L("All notes deleted.", "सारे नोट्स हटा दिए।"))


def menu(app) -> Menu:
    def header():
        n = len(app.repo.list_notes(_key(app)))
        return Panel(L(f"{n} saved note(s). Press N on any page to add it here.", f"{n} नोट सहेजे हैं। किसी भी पृष्ठ पर N दबाकर यहाँ जोड़ें।"), border_style="yellow")
    return Menu("📝 My Notes", [
        MenuItem("1", "📖 Read my notes", lambda: _read(app)),
        MenuItem("2", "📤 Export my notes (normal / structured · English / Hindi)", lambda: _export(app)),
        MenuItem("3", "✍ Write my own note", lambda: _own(app)),
        MenuItem("4", "🗑 Delete a note", lambda: _delete(app)),
        MenuItem("5", "🧹 Clear all notes", lambda: _clear(app)),
    ], header=header)
