"""Lists the Fill the Blank questions most likely to have more than one right answer, for a person to review.

The game makes each Fill the Blank question from one of a word's example sentences (the first is kept for the
word card) and takes the three wrong options from other words of the same kind (noun, verb ...) in that grade.
This script cannot judge meaning. It flags a question when both of these are true:
  rivals     the word's own unit has 2 or more other words of the same kind (units are themed: colours, feelings ...)
  few clues  the sentence has 3 or fewer other meaningful words to pin the answer down
So it is a reading list for a content pass, not a verdict: some flagged questions are fine, some unflagged are not.
Long sentences (the higher grades) escape the second test even when several options still fit, so the count of
questions with rivals is printed too.

    python check_blanks.py           counts per grade
    python check_blanks.py --list    every flagged question, most rivals first
"""
import json
import re
import sys
from pathlib import Path

SMALL = set("a an the i you he she it we they my your his her its our their me him us them is am are was were be been "
            "to of in on at by for with and or but so as that this these those there here not no do does did have has "
            "had will would can could very too when then than from up down out into over after before".split())


def flagged(grade):
    """-> (questions in all, how many have rivals, [(rivals, clues, unit title, word, sentence)]) for one grade."""
    total, rivalled, out = 0, 0, []
    close = [set(p) for p in grade.get("too_close", [])]   # pairs the game never offers together: not rivals
    for unit in grade["units"]:
        for w, _, sentences, pos in unit.get("words", []):
            rivals = [x[0] for x in unit["words"] if x[0] != w and pos and x[3] == pos and {w, x[0]} not in close]
            for s in sentences[1:] or sentences:
                total += 1
                rivalled += len(rivals) >= 2
                clues = [t for t in re.findall(r"[a-z']+", s.lower()) if t not in SMALL and t != w.lower()]
                if len(rivals) >= 2 and len(clues) <= 3:
                    out.append((len(rivals), len(clues), unit["title"], w, s))
    return total, rivalled, sorted(out, key=lambda r: (-r[0], r[1]))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for f in sorted((Path(__file__).parent / "curriculum").glob("grade_*.json")):
        grade = json.loads(f.read_text(encoding="utf-8"))
        total, rivalled, rows = flagged(grade)
        print(f"Grade {grade['grade']}: {len(rows)} of {total} Fill the Blank questions to review first "
              f"({rivalled} have rivals, whatever the sentence length)")
        if "--list" in sys.argv:
            for rivals, clues, unit, w, s in rows:
                print(f"    [{unit}] {s}  (answer: {w}; {rivals} rivals, {clues} clue words)")
