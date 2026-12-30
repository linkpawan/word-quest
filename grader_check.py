"""Check the AI grader against a person's grading. Run: python grader_check.py export   (writes grader_check.csv)
Then fill the teacher_score column (0-100) for 20+ rows and run: python grader_check.py compare"""
import csv, sqlite3, sys
from pathlib import Path

DATA = Path(__file__).parent / "data"
DB, CSV = DATA / "wordquest.db", DATA / "grader_check.csv"


def export():
    with sqlite3.connect(DB) as con:
        rows = con.execute("SELECT id, created, lesson_id, prompt, answer, score, feedback FROM writings ORDER BY id").fetchall()
    with open(CSV, "w", newline="", encoding="utf-8-sig") as f:   # utf-8-sig: Excel opens it right
        w = csv.writer(f)
        w.writerow(["id", "created", "task", "prompt", "answer", "ai_score", "ai_feedback", "teacher_score"])
        w.writerows([*r, ""] for r in rows)
    print(f"Wrote {len(rows)} answers to {CSV}. Fill in teacher_score, then run: python grader_check.py compare")


def compare():
    pairs = [(int(r["ai_score"]), int(r["teacher_score"])) for r in csv.DictReader(open(CSV, encoding="utf-8-sig"))
             if r["teacher_score"].strip().isdigit() and r["ai_score"].strip().isdigit()]
    if len(pairs) < 2:
        sys.exit("Fill in teacher_score for at least a few rows first.")
    n, diff = len(pairs), [a - t for a, t in pairs]
    near = sum(abs(d) <= 10 for d in diff)
    band = lambda x: 0 if x < 50 else 1 if x < 80 else 2   # the game's pass / good / great bands
    same = sum(band(a) == band(t) for a, t in pairs)
    print(f"{n} answers graded by both")
    print(f"average difference: {sum(abs(d) for d in diff) / n:.1f} points (AI is {sum(diff) / n:+.1f} on average)")
    print(f"within 10 points: {near}/{n} ({near / n:.0%})   same band (<50, 50-79, 80+): {same}/{n} ({same / n:.0%})")


if __name__ == "__main__":
    {"export": export, "compare": compare}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: sys.exit(__doc__))()
