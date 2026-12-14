#!/usr/bin/env python3
"""Fixed layout for lesson PDFs. Content comes from a JSON file; never restyle per class.

  make_pdfs.py report data.json out.pdf
  make_pdfs.py album  data.json out.pdf      (the data is also stored inside the PDF)
  make_pdfs.py extract album.pdf data.json   (read it back before adding a track)
"""
import json, os, re, sys
from xml.sax.saxutils import escape
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Table, TableStyle, Spacer, PageBreak)
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Circle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

FONTS = ["/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf",
         "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf",
         "/usr/share/fonts/truetype/fonts-japanese-gothic.ttf"]
pdfmetrics.registerFont(TTFont("JP", next(f for f in FONTS if os.path.exists(f))))
BLUE, ORANGE = colors.HexColor("#2a78d6"), colors.HexColor("#eb6834")
RED, GREY = colors.HexColor("#8b1a1a"), colors.HexColor("#666666")
HEAD, TILE, GRID = colors.HexColor("#eeeeee"), colors.HexColor("#f3f2ee"), colors.HexColor("#cccccc")
WIDTH = A4[0] - 80

def S(name, **kw):
    base = dict(fontName="Helvetica", fontSize=10, leading=13, spaceAfter=4)
    base.update(kw)
    return ParagraphStyle(name, **base)

TITLE = S("title", fontName="Helvetica-Bold", fontSize=18, leading=22, alignment=1, spaceAfter=8)
SUB = S("sub", alignment=1, spaceAfter=10)
H2 = S("h2", fontName="Helvetica-Bold", fontSize=14, leading=18, spaceBefore=10, spaceAfter=6)
H3 = S("h3", fontName="Helvetica-BoldOblique", fontSize=12, leading=15, spaceBefore=8, spaceAfter=3)
SEC = S("sec", fontName="Helvetica-Bold", textColor=RED, spaceBefore=6, spaceAfter=2)
BODY = S("body")
META = S("meta", fontName="Helvetica-Oblique", fontSize=9, textColor=GREY)
KANA = S("kana", fontSize=11, leading=14, spaceAfter=0)
ROMA = S("roma", fontName="Helvetica-Oblique", fontSize=8.5, leading=11, textColor=GREY)
CELL = S("cell", fontSize=8.5, leading=11, spaceAfter=0)
MONO = S("mono", fontName="Courier", fontSize=8, leading=10, spaceAfter=0)
JAPANESE = re.compile(r"([　-ヿ㐀-鿿＀-￯]+)")

def mix(text):
    """Latin stays in Helvetica, Japanese switches to the embedded font. **x** is bold."""
    out = JAPANESE.sub(r'<font name="JP">\1</font>', escape(str(text)))
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", out)

def P(text, style=BODY):
    return Paragraph(mix(text), style)

def table(rows, widths):
    t = Table([[c if hasattr(c, "wrap") else P(c, CELL) for c in r] for r in rows],
              colWidths=[w * WIDTH for w in widths], repeatRows=1)
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), .5, GRID), ("BACKGROUND", (0, 0), (-1, 0), HEAD),
                           ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    return t

def build(path, story, footer, title):
    def foot(c, doc):
        c.setFont("Helvetica", 8); c.setFillColor(GREY)
        c.drawCentredString(A4[0] / 2, 24, f"{footer} | page {doc.page}")
    SimpleDocTemplate(path, pagesize=A4, leftMargin=40, rightMargin=40, topMargin=40,
                      bottomMargin=40, title=title).build(story, onFirstPage=foot, onLaterPages=foot)

# ---------------------------------------------------------------- daily report
def tiles(items):
    t = Table([[P(v, S("v", fontName="Helvetica-Bold", fontSize=20, leading=24, alignment=1)) for v, _ in items],
               [P(k, S("k", fontSize=8, textColor=GREY, alignment=1)) for _, k in items]],
              colWidths=[WIDTH / 4] * 4)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), TILE), ("LINEAFTER", (0, 0), (-2, -1), 6, colors.white)]))
    return t

def trends(history):
    d = Drawing(WIDTH, 105)
    panels = [("Accuracy, first try", "accuracy", "%"), ("New words", "new_words", ""), ("Strong + mastered", "strong", "")]
    pw = WIDTH / 3
    for n, (name, key, suffix) in enumerate(panels):
        x0 = n * pw
        d.add(String(x0, 93, name, fontName="Helvetica-Bold", fontSize=9))
        d.add(Line(x0, 15, x0 + pw - 20, 15, strokeColor=GRID))
        values = [h[key] for h in history]
        top = max(values) or 1
        step = (pw - 70) / max(len(values) - 1, 1)
        points = [(x0 + 20 + i * step, 22 + 52 * v / top) for i, v in enumerate(values)]
        for a, b in zip(points, points[1:]):
            d.add(Line(*a, *b, strokeColor=BLUE, strokeWidth=1.5))
        for (x, y), v, h in zip(points, values, history):
            d.add(Circle(x, y, 2.5, fillColor=BLUE, strokeColor=BLUE))
            d.add(String(x, y + 6, f"{v}{suffix}", fontName="Helvetica", fontSize=8, textAnchor="middle"))
            d.add(String(x, 4, h["label"], fontName="Helvetica", fontSize=8, textAnchor="middle", fillColor=GREY))
    return d

def bars(rows, label_width=130):
    """rows: (label, blue value, orange value, text at the end of the bar)."""
    h = 16
    d = Drawing(WIDTH, h * len(rows) + 4)
    scale = (WIDTH - label_width - 130) / (max(a + b for _, a, b, _ in rows) or 1)
    for i, (label, a, b, note) in enumerate(rows):
        y = h * (len(rows) - 1 - i) + 4
        d.add(String(label_width - 8, y + 2, label, fontName="Helvetica", fontSize=8, textAnchor="end", fillColor=GREY))
        d.add(Rect(label_width, y, a * scale, 10, fillColor=BLUE, strokeColor=None))
        d.add(Rect(label_width + a * scale, y, b * scale, 10, fillColor=ORANGE, strokeColor=None))
        d.add(String(label_width + (a + b) * scale + 6, y + 2, note, fontName="Helvetica", fontSize=8))
    return d

def legend():
    d = Drawing(WIDTH, 14)
    for x, color, text in ((110, BLUE, "words practised in class"), (300, ORANGE, "song words, seen (not tested yet)")):
        d.add(Rect(x, 3, 7, 7, fillColor=color, strokeColor=None))
        d.add(String(x + 12, 3, text, fontName="Helvetica", fontSize=8))
    return d

def report(data, path):
    title = f"{data.get('language', 'Japanese')} Daily Report"
    levels, songs = data["levels"], data["untested_song_words"]
    names = ["L1 seen", "L2 practicing", "L3 practicing", "L4 practicing", "L5 mastered"]
    rows = []
    for i, (name, n) in enumerate(zip(names, levels)):
        extra = songs if i == 0 else 0
        rows.append((name, n, extra, f"{n + extra}  ({n} class + {extra} song)" if extra else str(n)))
    right, answers = data["right_first_try"], data["answers"]
    mistakes = sorted(data["mistakes"], key=lambda m: -m[1])
    story = [P(title, TITLE), P(f"{data['date_long']} | Theme: {data['theme']} | {data['classes']}", SUB),
             tiles([(levels[4], "vocabulary (mastered)"), (len(data["new_words"]), "new words today"),
                    (f"{round(100 * right / answers)}%", f"right first try ({right} of {answers})"),
                    (data["level_ups"], "level-ups today")]),
             tiles([(levels[0] + songs, "seen"), (sum(levels[1:4]), "practicing"), (levels[4], "mastered"), (sum(levels) + songs, "total tracked")]),
             P("Progress over time", H2), trends(data["history"]), P(data["history_note"], CELL),
             P("Words by level", H2), legend(), bars(rows),
             P("New words today", H2),
             table([["Word", "Meaning", "Level"]] + data["new_words"], [.42, .45, .13]),
             Spacer(1, 4), P(f"New grammar: {data['new_grammar']}", CELL), PageBreak(),
             P(f"Mistakes by type ({sum(n for _, n in mistakes)} {data['mistakes_scope']})", H2),
             bars([(k, n, 0, str(n)) for k, n in mistakes]),
             P("Review next", H2), table([["You said", "Say", "Why"]] + data["review"], [.27, .35, .38]),
             P("Wins and next steps", H2), P(f"Wins: {data['wins']}", CELL),
             P(f"Homework: {data['homework']}", CELL), P(f"Song of the day: {data['song']}", CELL)]
    build(path, story, f"{title} | {data['date']}", title)

# ---------------------------------------------------------------- album study guide
def link(url, text, style=BODY):
    return Paragraph(f'<a href="{escape(url)}" color="blue"><u>{mix(text)}</u></a>', style)

def album(data, path):
    name, tracks = data["album"], data["tracks"]
    index, total = [["Track", "Song", "Level", "New items", "Total up to this level"]], 0
    for n, t in enumerate(tracks, 1):
        total += len(t["words"])
        t["total"] = total
        index.append([str(n), Paragraph(f'<a href="#t{n}" color="blue">{mix(t["title"])}</a>', CELL),
                      f"{t['level']}. {t['level_name']}", str(len(t["words"])), str(total)])
    order = sorted(enumerate(tracks, 1), key=lambda x: x[1]["level"])
    story = [P(f"{name}: Study Guide", TITLE),
             P(f"Theme: {data['theme']}. {data['about']} Each class on this theme adds a track. Follow the study path "
               "from level 1 up: each level recycles earlier words and adds a few new ones. For each song: story, "
               "curiosity, grammar spotlight, new words with memory tricks, the song line by line (kana, romaji, "
               "English) and the two Suno prompts."),
             P("How to study each song: 1) read the new words, 2) listen once without reading, 3) listen reading "
               "the romaji, 4) sing the chorus, 5) cover the English and translate each line."),
             P("Index", H2), table(index, [.08, .38, .34, .09, .11]),
             P("Study path (easiest to hardest)", H2),
             table([["Level", "Track", "Song"]] + [[str(t["level"]), str(n), Paragraph(
                 f'<a href="#t{n}" color="blue">{mix(t["title"])}</a>', CELL)] for n, t in order], [.1, .1, .8])]
    for n, t in enumerate(tracks, 1):
        story += [PageBreak(), Paragraph(f'<a name="t{n}"/>' + mix(f"Track {n}: {t['title']}"), TITLE),
                  P(f"Level {t['level']}: {t['level_name']} | Band: {t['band']} | Place: {t['place']} | "
                    f"New items up to this level: {t['total']}", META),
                  P("Story", H3), P(t["story"]), P("Curiosity", H3), P(t["curiosity"]),
                  P("Grammar spotlight", H3), P(t["grammar"]), P("New words and expressions", H3),
                  table([["Word", "Romaji = meaning", "Memory trick", "Picture it"]] +
                        [[w["kana"], f"**{w['romaji']}** = {w['meaning']}", w["trick"], w["picture"]]
                         for w in t["words"]], [.2, .24, .41, .15]),
                  P("Song line by line", H3)]
        if t.get("url"):
            story.append(link(t["url"], "Listen to the chosen version in Suno"))
        for section in t["sections"]:
            story.append(P(section["name"], SEC))
            for kana, romaji, english in section["lines"]:
                story.append(P(kana or romaji, KANA))
                story.append(P(f"{romaji} = {english}" if english else " ", ROMA))
        story.append(P("Suno lyrics prompt", H3))
        story += [Paragraph(mix(line) or "&nbsp;", MONO) for line in t["lyrics_prompt"].split("\n")]
        story += [P("Suno style prompt", H3), P(t["style_prompt"])]
    build(path, story, name, f"{name}: Study Guide")
    from pypdf import PdfReader, PdfWriter
    writer = PdfWriter(clone_from=PdfReader(path))
    writer.add_attachment("album.json", json.dumps(data, ensure_ascii=False).encode())
    writer.write(path)

if __name__ == "__main__":
    command, source, out = sys.argv[1:4]
    if command == "extract":
        from pypdf import PdfReader
        found = PdfReader(source).attachments.get("album.json")
        if not found:
            sys.exit("No album data in this PDF: render only the new track and append its pages with pypdf.")
        open(out, "wb").write(found[0])
    else:
        with open(source, encoding="utf-8") as f:
            {"report": report, "album": album}[command](json.load(f), out)
