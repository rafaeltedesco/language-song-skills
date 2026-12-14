#!/usr/bin/env python3
"""Build the study journal: python build_game.py lessons.json outdir [--keep ID ...] [--library library.json]
lessons.json is one chapter or a list. Writes outdir/index.html and outdir/chapters/<id>.js.
--keep lists chapter ids already published (from the artifact's file list); their files stay as they are.
A review chapter needs id, date, title, review:true, language, explainIn, speech, script, words.
The template is fixed."""
import json, re, sys
from pathlib import Path

TYPES = {"choice", "type", "tiles", "write", "story"}

def check(L):
    errors = []
    for k in ("id", "language", "explainIn", "speech", "script", "title", "subtitle", "learner", "known", "words", "phases", "song", "theme"):
        if not L.get(k):
            errors.append(f"missing '{k}'")
    if errors:
        return errors
    th = L["theme"]
    for k in ("icon", "unit", "place", "you", "other", "otherLabel", "accent"):
        if not th.get(k):
            errors.append(f"theme: missing '{k}'")
    a = str(th.get("accent", ""))
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", a):
        errors.append("theme: accent must be a #rrggbb colour")
    else:
        r, g, bl = (int(a[i:i + 2], 16) / 255 for i in (1, 3, 5))
        if 0.299 * r + 0.587 * g + 0.114 * bl < 0.55:
            errors.append("theme: accent must be light enough for dark text on it")
    ids = {w.get("id") for w in L["words"]}
    for w in L["words"]:
        for k in ("id", "term", "meaning", "pic", "native", "example", "exampleMeaning"):
            if not w.get(k):
                errors.append(f"word {w.get('id')}: missing '{k}'")
    keys = [p["key"] for p in L["phases"]]
    if len(keys) != len(set(keys)):
        errors.append("phase keys must be unique")
    qids = []
    for p in L["phases"]:
        for i in p.get("learn", []) + p.get("auto", {}).get("words", []):
            if i not in ids:
                errors.append(f"{p['key']}: unknown word '{i}'")
        if not p.get("auto") and not p.get("challenges"):
            errors.append(f"{p['key']}: no challenges")
        for n, c in enumerate(p.get("challenges", [])):
            where = f"{p['key']}[{n}]"
            qids.append(c.get("id") or f"{p['key']}:{n}")
            t = c.get("type")
            if t not in TYPES or not c.get("task"):
                errors.append(f"{where}: needs a task and a type in {sorted(TYPES)}")
                continue
            if t == "choice" and c.get("answer") not in c.get("options", []):
                errors.append(f"{where}: answer is not among the options")
            if t == "type" and not (c.get("accept") and c.get("answer")):
                errors.append(f"{where}: needs 'answer' and 'accept'")
            if t == "tiles":
                pool = list(c.get("tiles", []))
                for piece in str(c.get("answer", "")).replace(",", "").replace(".", "").split():
                    if piece in pool:
                        pool.remove(piece)
                    else:
                        errors.append(f"{where}: tile '{piece}' is missing")
    if len(qids) != len(set(qids)):
        errors.append("challenge ids must be unique")
    for w in L["words"]:
        term, count = str(w.get("term", "")).lower(), 0
        for p in L["phases"]:
            auto = p.get("auto", {})
            if w.get("id") in auto.get("words", []) and "type" in auto.get("types", []):
                count += 1
            for c in p.get("challenges", []):
                if c.get("type") in ("type", "tiles") and term in str(c.get("answer", "")).lower():
                    count += 1
        if count < 3:
            errors.append(f"word {w.get('id')}: produced only {count} time(s); needs 3 type/tiles answers")
    if len(L["phases"]) > 5:
        errors.append("too long: at most 5 floors before the song")
    if len({i for p in L["phases"] for i in p.get("learn", [])}) > 6:
        errors.append("too many new words: keep a class to 3, never more than 5 (plus one phrase)")
    if any(c.get("min", 1) > 4 for p in L["phases"] for c in p.get("challenges", [])):
        errors.append("written answers ask at most 4 sentences")
    story = [c for c in L["phases"][-1].get("challenges", []) if c.get("type") == "story"]
    if len(story) != 1:
        errors.append("the last phase must hold exactly one 'story' challenge")
    if not L["song"].get("theme") or not L["song"].get("styles"):
        errors.append("song needs a theme and at least one style")
    return errors

def review(c):
    words, size = c["words"], 6
    groups = [words[i:i + size] for i in range(0, len(words), size)]
    if len(groups) > 1 and len(groups[-1]) < 2:
        last = groups.pop()
        groups[-1] += last
    phases = [dict(key=f"r{n}", n=f"{n}F", name=f"Words {n}", sub=", ".join(w["term"] for w in g[:3]) + "…",
                   learn=[w["id"] for w in g], auto=dict(words=[w["id"] for w in g], types=["match", "meaning", "script", "type"]))
              for n, g in enumerate(groups, 1)]
    theme = dict(icon=c.get("icon", "📘"), unit="floor", place="chapter", climb=False, you="🙂", other="🙂", otherLabel="FRIEND", accent="#ffc43d")
    missing = [k for k in ("language", "explainIn", "speech", "script") if not c.get(k)]
    if missing:
        sys.exit(f"review chapter {c.get('id')}: missing {', '.join(missing)}")
    return dict(dict(subtitle="review", learner="Adult beginner.", known="", phases=phases, song={}, theme=theme), **c)

def main():
    args = sys.argv[1:]
    template = Path(__file__).resolve().parent.parent / "assets" / "game_template.html"
    keep, library = [], {}
    if "--template" in args:
        i = args.index("--template"); template = Path(args[i + 1]); del args[i:i + 2]
    if "--library" in args:
        i = args.index("--library"); library = json.loads(Path(args[i + 1]).read_text(encoding="utf-8")); del args[i:i + 2]
    if "--keep" in args:
        i = args.index("--keep"); keep = args[i + 1:]; del args[i:]
    if len(args) != 2:
        sys.exit(__doc__)
    data = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    out = Path(args[1]); (out / "chapters").mkdir(parents=True, exist_ok=True)
    ids, language = list(keep), ""
    for c in data if isinstance(data, list) else [data]:
        if not c.get("date"):
            sys.exit(f"chapter {c.get('id')}: missing 'date' (YYYY-MM-DD)")
        if not re.fullmatch(r"[A-Za-z0-9-]+", str(c.get("id", ""))):
            sys.exit("chapter id may use only letters, digits and hyphens")
        if c.get("review"):
            c = review(c)
        else:
            errors = check(c)
            if errors:
                sys.exit("Lesson data problems:\n- " + "\n- ".join(errors))
        language = c["language"]
        body = json.dumps(c, ensure_ascii=False).replace("<", "\\u003c")
        (out / "chapters" / f"{c['id']}.js").write_text(f"(window.CHAPTERS=window.CHAPTERS||[]).push({body});\n", encoding="utf-8")
        if c["id"] not in ids:
            ids.append(c["id"])
    tags = "\n".join(f'<script src="chapters/{i}.js"></script>' for i in ids)
    (out / "library.js").write_text("window.LIBRARY=" + json.dumps(library, ensure_ascii=False).replace("<", "\\u003c") + ";\n", encoding="utf-8")
    tags += '\n<script src="library.js"></script>'
    html = template.read_text(encoding="utf-8").replace("{{TITLE}}", re.sub(r"[<>&]", "", f"{language} Study Journal"), 1).replace("{{CHAPTERS}}", tags, 1)
    (out / "index.html").write_text(html, encoding="utf-8")
    print(f"built {out}/index.html with {len(ids)} chapters: {' '.join(ids)}")

if __name__ == "__main__":
    main()
