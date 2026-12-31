"""Validates curriculum/grade_*.json. Run: python validate_content.py [file ...]  (no args = all grades)"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")   # unit icons are emoji
from pathlib import Path

GRADES = ["K", "1", "2", "3", "4", "5", "6", "7"]
STRANDS = {"phonics", "vocab", "wordparts", "spelling", "grammar", "sentences", "reading", "writing", "media"}
POS = {"noun", "verb", "adjective", "adverb", "other"}
PASSAGE_WORDS = {"K": (40, 90), "1": (60, 130), "2": (100, 190), "3": (150, 290), "4": (250, 420), "5": (300, 480),
                 "6": (350, 580), "7": (450, 750)}   # grade-level story length, in words
MIN_READING, MIN_VOCAB_WORDS, EXAMPLES = 6, 40, 4
RANK_MAX = {3: 0.45, 4: 0.37}   # chance is 33% / 25%; ties count as the longer rank
LONGEST_MAX = 0.35   # share of questions whose right answer is the one longest option: above this, kids can guess by length


def check(path):
    errs = []
    e = lambda msg: errs.append(f"{path.name}: {msg}")
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
    except Exception as x:
        return [f"{path.name}: not valid JSON ({x})"]
    s = lambda v: isinstance(v, str) and v.strip() != ""
    if str(d.get("grade")) not in GRADES:
        e("grade must be one of " + ", ".join(GRADES))
    if not s(d.get("title")):
        e("missing title")
    units = d.get("units")
    if not isinstance(units, list) or not 8 <= len(units) <= 24:
        return errs + [f"{path.name}: units must be a list of 8-24"]
    g = str(d.get("grade"))
    if sum(u.get("strand") == "reading" and bool(u.get("passage")) for u in units) < MIN_READING:
        e(f"needs >= {MIN_READING} reading units with a passage")
    if sum(len(u.get("words", [])) for u in units if u.get("strand") == "vocab") < MIN_VOCAB_WORDS:
        e(f"needs >= {MIN_VOCAB_WORDS} vocabulary words")
    # too_close: pairs of taught words that overlap in real use, so the game never offers one as a wrong option for the other
    taught = {w[0] for u in units if u.get("strand") == "vocab" for w in u.get("words", []) if isinstance(w, list) and w and s(w[0])}
    close = d.get("too_close", [])
    if not isinstance(close, list) or not all(isinstance(p, list) and len(p) == 2 and s(p[0]) and s(p[1]) and p[0] != p[1]
                                              and set(p) <= taught for p in close):
        e("too_close must be a list of [word, word] pairs of two different words taught in this grade")
    else:
        for w in sorted(taught):
            if len(taught - {w} - {x for p in close if w in p for x in p}) < 3:
                e(f"too_close leaves '{w}' with fewer than 3 possible wrong options")
    longest = [it for u in units for top in u.get("items", []) for it in [top] + top.get("alts", [])
               if isinstance(it, dict) and it.get("type") == "mcq" and len(it.get("options", [])) >= 3
               and [len(o) for o in it["options"]].count(max(len(o) for o in it["options"])) == 1]
    biased = [it for it in longest if max(range(len(it["options"])), key=lambda i: len(it["options"][i])) == it["answer"]]
    for k, cap in RANK_MAX.items():   # no length pattern either: "pick the 2nd-longest" mustn't work better than chance
        ranks = [sorted(map(len, it["options"]), reverse=True).index(len(it["options"][it["answer"]]))
                 for u in units for top in u.get("items", []) for it in [top] + top.get("alts", [])
                 if isinstance(it, dict) and it.get("type") == "mcq" and len(it.get("options", [])) == k
                 and isinstance(it.get("answer"), int) and 0 <= it["answer"] < k]
        for r in range(k):
            if len(ranks) >= 20 and ranks.count(r) / len(ranks) > cap:
                e(f"{k}-option questions: the right answer is the {['longest', '2nd-longest', '3rd-longest', 'shortest'][r] if k == 4 else ['longest', 'middle-length', 'shortest'][r]} "
                  f"option in {ranks.count(r)}/{len(ranks)} (max {cap:.0%}): spread it evenly across lengths")
    if longest and len(biased) / len(longest) > LONGEST_MAX:
        e(f"right answer is the longest option in {len(biased)}/{len(longest)} questions (max {LONGEST_MAX:.0%}): "
          f"make wrong options as long and as believable as the right one")
    titles = [u.get("title") for u in units]
    if len(set(titles)) != len(titles):
        e("unit titles must be unique")
    strands = {u.get("strand") for u in units}
    need = {"vocab", "grammar", "reading", "writing"} | ({"phonics"} if str(d.get("grade")) in ("K", "1") else set())
    if need - strands:
        e(f"missing strands: {sorted(need - strands)}")
    for n, u in enumerate(units):
        where = f"unit {n} '{u.get('title')}'"
        if not s(u.get("title")) or not s(u.get("icon")) or u.get("strand") not in STRANDS:
            e(f"{where}: needs title, icon, strand in {sorted(STRANDS)}")
        teach = u.get("teach")
        if not isinstance(teach, list) or not teach or not all(
                isinstance(t, dict) and s(t.get("title")) and s(t.get("body")) and isinstance(t.get("examples"), list)
                for t in teach):
            e(f"{where}: teach must be a non-empty list of {{title, body, examples[]}}")
        if "passage" in u and not s(u["passage"]):
            e(f"{where}: passage must be a non-empty string if present")
        elif u.get("strand") == "reading" and g in PASSAGE_WORDS:
            lo, hi = PASSAGE_WORDS[g]
            if not lo <= len(u.get("passage", "").split()) <= hi:
                e(f"{where}: passage is {len(u.get('passage', '').split())} words; Grade {g} needs {lo}-{hi}")
            if len(u.get("write", [])) < 1 or len(u.get("talk", [])) < 1:
                e(f"{where}: reading units need >= 1 write task and >= 1 talk task (retell, summary, why with evidence)")
        for i, w in enumerate(u.get("talk", [])):
            if not (isinstance(w, dict) and s(w.get("instruction")) and isinstance(w.get("text"), str)
                    and isinstance(w.get("note"), str) and s(w.get("judge"))):
                e(f"{where} talk {i}: needs instruction, text, note (may be empty), judge")
        if u.get("strand") == "vocab":
            words = u.get("words")
            if not isinstance(words, list) or len(words) < 6:
                e(f"{where}: vocab units need >= 6 words")
                words = []
            for w in words:
                if not (isinstance(w, list) and len(w) == 4 and s(w[0]) and s(w[1]) and isinstance(w[2], list) and w[3] in POS):
                    e(f"{where}: word must be [word, meaning, [examples], part of speech in {sorted(POS)}]: {w}")
                elif len(set(w[2])) < EXAMPLES or not all(s(x) for x in w[2]):
                    e(f"{where}: '{w[0]}' needs >= {EXAMPLES} different example sentences, in different situations")
                else:
                    for x in w[2]:
                        if not re.search(rf"\b{re.escape(w[0])}\b", x, re.I):
                            e(f"{where}: example must contain the exact word '{w[0]}': {x}")
        else:
            items = u.get("items")
            if not isinstance(items, list) or len(items) < 12:
                e(f"{where}: needs >= 12 items")
                items = []
            for i, top in enumerate(items):
                # every primary question needs >= 3 backups that test the same idea in a new way
                alts = top.get("alts") if isinstance(top, dict) else None
                if not isinstance(alts, list) or len(alts) < 3:
                    e(f"{where} item {i}: needs 'alts' with >= 3 backup questions")
                    alts = []
                same = [json.dumps({k: v for k, v in x.items() if k != "alts"}, sort_keys=True) for x in [top] + alts if isinstance(x, dict)]
                if len(same) != len(set(same)):
                    e(f"{where} item {i}: backups must all be different from each other")
                for j, it in enumerate([top] + alts):
                    at = f"{where} item {i}" + (f" alt {j - 1}" if j else "")
                    if j and isinstance(it, dict) and {k: v for k, v in it.items() if k != "alts"} == {k: v for k, v in top.items() if k != "alts"}:
                        e(f"{at}: backup is identical to the primary question")
                    check_item(it, at, e, s)
        for i, w in enumerate(u.get("write", [])):
            if not (isinstance(w, dict) and s(w.get("instruction")) and isinstance(w.get("text"), str)
                    and isinstance(w.get("note"), str) and s(w.get("judge"))):
                e(f"{where} write {i}: needs instruction, text, note (may be empty), judge")
        if u.get("strand") == "writing" and len(u.get("write", [])) < 3:
            e(f"{where}: writing units need >= 3 write tasks")
    return errs


def check_item(it, at, e, s):
    t = it.get("type") if isinstance(it, dict) else None
    if t == "mcq":
        o = it.get("options")
        if not s(it.get("prompt")) or not s(it.get("explain")) or not isinstance(o, list) \
                or not 3 <= len(o) <= 4 or not all(s(x) for x in o) or len(set(o)) != len(o) \
                or not isinstance(it.get("answer"), int) or not 0 <= it["answer"] < len(o):
            e(f"{at}: mcq needs prompt, 3-4 unique options, answer index, explain")
    elif t == "spell":
        w = it.get("word")
        if not s(w) or not re.fullmatch(r"[A-Za-z']+", w) or not s(it.get("sentence")) \
                or not re.search(rf"\b{re.escape(w)}\b", it["sentence"], re.I):
            e(f"{at}: spell needs a single word and a sentence containing it")
    elif t == "order":
        if not s(it.get("sentence")) or not 3 <= len(it["sentence"].split()) <= 14:
            e(f"{at}: order needs a sentence of 3-14 words")
    else:
        e(f"{at}: type must be mcq, spell or order")


def check_lang(path):
    """curriculum/language.json: one drill unit per writing habit the grader tracks (see HABITS in server.py)."""
    errs, s = [], (lambda v: isinstance(v, str) and v.strip() != "")
    e = lambda msg: errs.append(f"{path.name}: {msg}")
    units = json.loads(path.read_text(encoding="utf-8")).get("units", {})
    for k in ["articles", "tense", "agreement", "plurals", "pronouns", "capitals", "sentences"]:
        u = units.get(k)
        if not isinstance(u, dict) or not s(u.get("title")) or not u.get("teach") or len(u.get("items", [])) < 12:
            e(f"{k}: needs title, teach and >= 12 items")
            continue
        for i, top in enumerate(u["items"]):
            alts = top.get("alts") or []
            if len(alts) < 3:
                e(f"{k} item {i}: needs 'alts' with >= 3 backup questions")
            for j, it in enumerate([top] + alts):
                check_item(it, f"{k} item {i}" + (f" alt {j - 1}" if j else ""), e, s)
    return errs


def check_across(paths):
    """A word is taught in one grade only."""
    errs, seen = [], {}
    for p in paths:
        if p.name.startswith("grade_"):
            for u in json.loads(p.read_text(encoding="utf-8"))["units"]:
                for w in u.get("words", []):
                    k = str(w[0]).lower()
                    if k in seen and seen[k] != p.name:
                        errs.append(f"{p.name}: '{w[0]}' is already taught in {seen[k]}")
                    seen.setdefault(k, p.name)
    return errs


if __name__ == "__main__":
    files = [Path(a) for a in sys.argv[1:]] or sorted((Path(__file__).parent / "curriculum").glob("grade_*.json"))
    problems = [x for f in files for x in (check_lang(f) if f.name == "language.json" else check(f))] + check_across(files)
    lang = Path(__file__).parent / "curriculum" / "language.json"
    if not sys.argv[1:] and lang.exists():
        problems += check_lang(lang)
    print("\n".join(problems) or f"OK: {len(files)} file(s) valid")
    sys.exit(1 if problems else 0)
