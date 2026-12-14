#!/usr/bin/env python3
"""Build a lesson game page: python build_game.py lesson.json out.html [--template path]
The template is fixed; only the lesson data changes. Validates the data first."""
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
    story = [c for c in L["phases"][-1].get("challenges", []) if c.get("type") == "story"]
    if len(story) != 1:
        errors.append("the last phase must hold exactly one 'story' challenge")
    if not L["song"].get("theme") or not L["song"].get("styles"):
        errors.append("song needs a theme and at least one style")
    return errors

def main():
    args = sys.argv[1:]
    template = Path(__file__).resolve().parent.parent / "assets" / "game_template.html"
    if "--template" in args:
        i = args.index("--template"); template = Path(args[i + 1]); del args[i:i + 2]
    if len(args) != 2:
        sys.exit(__doc__)
    L = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    errors = check(L)
    if errors:
        sys.exit("Lesson data problems:\n- " + "\n- ".join(errors))
    title = re.sub(r"[<>&]", "", L["title"])
    data = json.dumps(L, ensure_ascii=False).replace("<", "\\u003c")
    html = template.read_text(encoding="utf-8").replace("{{TITLE}}", title, 1).replace("{{LESSON}}", data, 1)
    Path(args[1]).write_text(html, encoding="utf-8")
    print(f"built {args[1]} ({len(html)} bytes)")

if __name__ == "__main__":
    main()
