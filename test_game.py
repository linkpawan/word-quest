"""Self-check for game logic, using the real curriculum, with Ollama stubbed out. Run: python test_game.py"""
import math, os, tempfile
from pathlib import Path
os.environ["WORDQUEST_DATA"] = tempfile.mkdtemp()   # tests never touch a family's data folder
import server, validate_content

server.DB_PATH = Path(tempfile.mkdtemp()) / "test.db"
server.init_db()
grades = []
server.ollama = lambda prompt, temp, **k: grades.pop(0)
server.ollama_unload = lambda model=None: None
heard = []
def fake_ear(audio, keep=None):   # stand-in for whisper.cpp: clear words, 2 a second
    t = heard.pop(0)
    return {"text": t, "words": [{"w": w, "start": i * 0.5, "end": i * 0.5 + 0.4, "p": 0.95} for i, w in enumerate(t.split())],
            "secs": len(t.split()) * 0.5}


server.transcribe_detailed = fake_ear
server.transcribe = lambda audio: fake_ear(audio)["text"]
S = server


def raises(fn, *a):
    try:
        fn(*a)
    except S.GameError:
        return True
    return False


def answer(run_id, i, right):
    it = S.RUNS[run_id]["items"][i]
    if it["type"] == "mcq":
        return S.check(run_id, i, it["key"] if right else (it["key"] + 1) % len(it["options"]), 1000)
    if it["type"] == "listen":   # several questions about one story, answered together
        return S.check(run_id, i, [q["key"] if right else (q["key"] + 1) % len(q["options"]) for q in it["questions"]], 1000, 1)
    if it["type"] in ("spell", "order", "dictate"):
        return S.check(run_id, i, it["key"] if right else "nope", 1000)
    if it["type"] == "write":
        grades.append({"score": 90 if right else 10, "feedback": "ok", "example": ""})
        return S.check(run_id, i, (it["must_use"] or "my") + " answer is a nice long sentence", 0)
    if it["type"] == "speak":
        heard.append(it["key"] if right else "um")
        return S.check(run_id, i, "data:audio/webm;base64,AAAA", 0)
    if it["type"] == "talk":
        heard.append("I like dogs because they are fun"); grades.append({"score": 90 if right else 10, "feedback": "ok", "example": ""})
        return S.check(run_id, i, "data:audio/webm;base64,AAAA", 0)


def play(pid, lid, right=True):
    run = S.start(pid, lid)
    for i, it in enumerate(run["items"]):
        if it["type"] not in ("teach", "card"):
            answer(run["run_id"], i, right if not callable(right) else right(i))
    return S.finish(run["run_id"])


# every curriculum file is valid and every lesson builds
files = sorted((S.ROOT / "curriculum").glob("grade_*.json"))
assert files and not [e for f in files for e in validate_content.check(f)]
for gk in S.grade_keys():
    for lid in S.lessons(gk):
        g, u, step = S.parse(lid)
        items = S.build(g, u, step)
        assert items, lid
        for it in items:
            pub = S.public(it)
            assert "key" not in pub and "explain" not in pub
            assert all("key" not in q and "explain" not in q for q in pub.get("questions", []))
            if it["type"] == "order":
                assert sorted(it["tiles"]) == sorted(it["key"].split())
            for q in it.get("questions", []):
                assert q["audio"] == it["audio"]                     # every question is about the story that was played
            if it["type"] == "mcq":   # the right answer comes from the question shown (the original or a backup)
                shown = [v for v in [it["src"]] + it["src"].get("alts", []) if v.get("prompt") == it["prompt"]]
                assert any(v["options"][v["answer"]] == it["options"][it["key"]] for v in shown), it["prompt"]

gk = S.grade_keys()[0]
assert raises(S.create_profile, "", 8, "🦊")
pid = S.create_profile("Ana", 5, "🦊")                      # age 5 -> Kindergarten
with S.db() as con:
    con.execute("UPDATE profiles SET start_grade='K' WHERE id=?", (pid,))
p = S.plan(pid)
first = p["grades"][0]["units"][0]["lessons"]
assert first[0]["status"] == "open" and first[1]["status"] == "locked"
assert p["grades"][0]["boss"]["status"] == "open"          # test-out always available
assert raises(S.start, pid, first[1]["id"])
assert raises(S.start, pid, "9-boss") and raises(S.start, pid, "review")

r = play(pid, first[0]["id"])
assert r["passed"] and r["badges"][0]["key"] == "first", r
r = play(pid, first[1]["id"])                                 # all right -> 3 stars
assert r["stars"] == 3, r

# failing a lesson: items go to review, skill becomes weak after enough misses
lid = S.plan(pid)["grades"][0]["units"][1]["lessons"][0]["id"]
play(pid, lid)
weak_lesson = S.plan(pid)["grades"][0]["units"][1]["lessons"][1]["id"]
r = play(pid, weak_lesson, right=False)
assert not r["passed"]
p = S.plan(pid)
assert p["review_due"] == 0                                   # review comes back tomorrow, not today
with S.db() as con:
    assert con.execute("SELECT COUNT(*) FROM review WHERE profile_id=?", (pid,)).fetchone()[0] >= 6   # K lessons are 6 questions
    con.execute("UPDATE review SET due=? WHERE profile_id=?", (S.today(), pid))
assert p["focus"]["weak"] == 1 and p["learner"]["skills"][0]["status"] == "weak", p["learner"]

# focus practice targets the weak skill; getting it right lifts mastery
run = S.start(pid, "focus")
assert {S.RUNS[run["run_id"]]["items"][i]["skill"] for i in range(len(run["items"]))} == {f"{gk}-1"}
rounds = 0
while S.plan(pid)["focus"]["weak"] and rounds < 5:
    play(pid, "focus"); rounds += 1
assert S.plan(pid)["focus"]["weak"] == 0 and rounds <= 2, rounds   # recovers after a couple of good sessions

# review: correct answers move items up the boxes, then they're mastered
r = play(pid, "review")
assert r["passed"]
with S.db() as con:
    assert con.execute("SELECT MIN(box) FROM review WHERE profile_id=?", (pid,)).fetchone()[0] == 1
    # strong skill unseen for 14+ days -> check-up
    con.execute("UPDATE skills SET last_seen='2000-01-01' WHERE profile_id=?", (pid,))
assert S.plan(pid)["focus"]["checkup"] >= 1
assert S.plan(pid)["learner"]["strands"]

# writing: copy and missing-word checks need no Ollama
item = S.prepare({"type": "write", "instruction": "x", "text": "brave", "note": "", "must_use": "brave", "judge": "j"})
assert S.grade_writing({"age": 8}, item, "I like cake")[0] == 10
assert S.grade_writing({"age": 8}, item, "Brave!")[0] == 0

# beating a boss opens the next grade
if len(S.grade_keys()) > 1:
    nxt = S.grade_keys()[1]
    assert not S.plan(pid)["grades"][1]["open"]
    assert play(pid, f"{gk}-boss")["passed"]
    assert S.plan(pid)["grades"][1]["open"]

assert S.plan(S.create_profile("Max", 11, "🐼"))["start"] == "6"

# ---- Continue button: starts at the kid's own grade, fixes weak spots before moving on
kid = S.create_profile("Leo", 7, "🐸")                     # age 7 -> Grade 2, never sent to K
assert S.plan(kid)["next"]["id"] == "placement"             # new kids start with a warm-up check
run = S.start(kid, "placement")
assert {S.RUNS[run["run_id"]]["items"][i]["skill"].split("-")[0] for i in range(len(run["items"]))} == {"K", "1", "2"}
S.RUNS.pop(run["run_id"])
r = play(kid, "placement")                                   # knows it all -> their own grade
assert r["passed"] and r["placed"] == "2"
nxt = S.plan(kid)["next"]
assert nxt["id"] == "2-0-learn", nxt
play(kid, nxt["id"]); play(kid, S.plan(kid)["next"]["id"])
coins = S.plan(kid)["profile"]["coins"]
assert coins > 0                                             # coins for right answers + finished lessons
while S.plan(kid)["next"]["id"].endswith("learn"):
    play(kid, S.plan(kid)["next"]["id"])
r = play(kid, S.plan(kid)["next"]["id"], right=False)       # struggles -> skill goes weak
assert r["right"] == 0 and r["missed"] and r["missed"][0]["a"]
assert S.plan(kid)["next"]["id"] == "focus"                  # fix it before moving on
play(kid, "focus", right=False)
assert S.plan(kid)["next"]["id"] != "focus"                  # but never stuck: alternates with new lessons
# quick checks from the weak skill get mixed into later lessons
with S.db() as con:
    con.execute("UPDATE skills SET last_seen=? WHERE profile_id=?", (S.today(-3), kid))
weak_skill = S.focus_skills(kid)[0][0]
other = next(i for i, un in enumerate(S.CURRICULUM["2"]["units"]) if f"2-{i}" != weak_skill and un["strand"] != "vocab")
g, u, st = S.parse(f"2-{other}-practice")
items = S.build(g, u, st, kid)
assert any(it.get("refresh") and it["skill"] == weak_skill for it in items)

# warm-up: knows Grade 1 but shaky on Grade 2 basics -> starts at Grade 2 even though age says Grade 3
sam = S.create_profile("Sam", 8, "🐶")
run = S.start(sam, "placement")
for i, it in enumerate(run["items"]):
    answer(run["run_id"], i, not S.RUNS[run["run_id"]]["items"][i]["skill"].startswith("2-"))
r = S.finish(run["run_id"])
assert r["placed"] == "2" and S.plan(sam)["start"] == "2", r
assert S.plan(sam)["next"]["id"] in ("focus", "2-0-learn")   # Grade 2 gaps feed focus practice
assert S.plan(sam)["focus"]["weak"] == 0 or all(s["grade"] == "2" for s in S.plan(sam)["learner"]["skills"] if s["status"] == "weak")

# ---- shop (prices in cents), room, freeze, chest, streak bonus
assert raises(S.buy, kid, "bike")                             # $120: too expensive
with S.db() as con:
    con.execute("UPDATE profiles SET coins=2000 WHERE id=?", (kid,))
assert S.buy(kid, "🦁")["coins"] == 1700 and S.get_profile(kid)["avatar"] == "🦁"
assert S.buy(kid, "🐸")["coins"] == 1700                     # switching back to a free buddy is free
assert S.buy(kid, "🦁")["coins"] == 1700                     # owned buddy: no second charge
assert S.buy(kid, "teddy")["coins"] == 500             # $12 teddy
assert raises(S.buy, kid, "teddy")                            # can't buy the same toy twice
S.buy(kid, "balloon")
assert S.arrange(kid, "teddy", 30, 140)["room"]["teddy"] == [30, 100]   # dragged anywhere, kept inside the room
assert S.arrange(kid, "balloon")["room"]["balloon"] == "box"            # dragged into the toy box
assert raises(S.arrange, kid, "bike", 10, 10)                 # can't move what you don't own
assert raises(S.arrange, kid, "🦁", 10, 10)                   # buddies aren't room things
S.buy(kid, "freeze")
assert S.money(45) == "45¢" and S.money(1250) == "$12.50"
with S.db() as con:
    con.execute("DELETE FROM badges WHERE profile_id=? AND badge LIKE 'streak%'", (kid,))
    con.execute("UPDATE profiles SET last_day=?, streak=5, day_xp=0, chest_day=NULL WHERE id=?", (S.today(-2), kid))
    assert S.summary(con.execute("SELECT * FROM profiles WHERE id=?", (kid,)).fetchone())["streak"] == 5
    badges, chest = S.add_xp(con, kid, S.DAILY_GOAL)        # freeze saves the streak; goal opens the chest
    p = con.execute("SELECT * FROM profiles WHERE id=?", (kid,)).fetchone()
    assert p["streak"] == 6 and p["freezes"] == 0, p["streak"]
    assert chest == S.CHEST_BASE + S.CHEST_PER_DAY * 6 + S.STREAK_BONUS[3], chest   # chest + 3-day milestone bonus
    assert S.add_xp(con, kid, 50)[1] == 0                   # one chest a day, bonus only once
wk = S.plan(kid)
assert len(wk["week"]) == 7 and wk["week"][-1]["played"] and wk["milestone"]["days"] == 7

# ---- backups, pay, replay, boss
assert S.PAY["7"] > S.PAY["2"] > S.PAY["K"]                     # pay rises with grade
top = {"type": "mcq", "prompt": "P", "options": ["a", "b"], "answer": 0, "explain": "e",
       "alts": [{"type": "mcq", "prompt": f"A{i}", "options": ["x", "y"], "answer": 1, "explain": "e"} for i in range(3)]}
assert S.prepare(top)["prompt"] == "P"
assert {S.prepare(top, alt=True)["prompt"] for _ in range(40)} == {"A0", "A1", "A2"}   # backups, never the original
assert S.prepare(top, alt=True)["src"] is top                                       # review still tracks the concept
for gk in S.grade_keys():
    boss = S.build(gk, None, "boss")
    assert {it["skill"] for it in boss} == {f"{gk}-{u}" for u in S.unit_order(gk)}, gk   # every unit checked
r = S.start(kid, "2-0-practice")                                # already passed earlier -> replay
assert r["replay"] and r["pay"] == 0 and r["earn"] == 0                       # replays pay nothing
S.RUNS.pop(r["run_id"])
fresh = S.start(kid, S.plan(kid)["next"]["id"])
assert not fresh["replay"]
S.RUNS.pop(fresh["run_id"])

# ---- older databases get the new columns
import sqlite3
old_db = Path(tempfile.mkdtemp()) / "old.db"
c = sqlite3.connect(old_db)
c.execute("CREATE TABLE profiles(id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL COLLATE NOCASE, age INTEGER NOT NULL, "
          "avatar TEXT NOT NULL, xp INTEGER NOT NULL DEFAULT 0, streak INTEGER NOT NULL DEFAULT 0, last_day TEXT, "
          "day_xp INTEGER NOT NULL DEFAULT 0, created TEXT)")
c.execute("INSERT INTO profiles(name,age,avatar) VALUES('Old',9,'🦊')"); c.commit(); c.close()
S.DB_PATH = old_db; S.init_db()
assert S.plan(1)["profile"]["coins"] == 0
print(f"all checks passed ({len(files)} grade files)")

# ---- listening & speaking
S.DB_PATH = Path(tempfile.mkdtemp()) / "speech.db"; S.init_db()
assert S.read_score("The cat sat on the mat.", "the cat sat on a mat") == (83, ["the"])
assert S.read_score("I have 2 dogs.", "I have two dogs")[0] == 100
assert S.read_score("Hello there", "")[0] == 0
for gk in S.grade_keys():
    strands = [S.CURRICULUM[gk]["units"][u]["strand"] for u in S.unit_order(gk)]
    assert "speaking" in strands and "listening" in strands, gk
    assert sorted(S.unit_order(gk)) == list(range(len(S.CURRICULUM[gk]["units"])))   # every unit exactly once
    boss = S.build(gk, None, "boss")
    assert not any(it["type"] == "talk" for it in boss)       # Boss: one quick read-aloud at most (skippable), no long talks
lu = next(u for u in S.CURRICULUM["2"]["units"] if u["strand"] == "listening")
assert all(S.prepare(it)["audio"] for it in lu["items"])                            # questions come with audio, not text
sp = S.CURRICULUM["2"]["units"].index(next(u for u in S.CURRICULUM["2"]["units"] if u["strand"] == "speaking"))
kid = S.create_profile("Zoe", 7, "🐱")
with S.db() as con:
    con.executemany("INSERT INTO progress(profile_id,lesson_id,stars) VALUES(?,?,1)",
                    [(kid, l) for l in S.lessons("2")[:S.lessons("2").index(f"2-{sp}-learn")]])
    con.execute("UPDATE profiles SET start_grade='2' WHERE id=?", (kid,))
play(kid, f"2-{sp}-learn")
r = play(kid, f"2-{sp}-practice")
assert r["passed"] and r["stars"] == 3, r
r = play(kid, f"2-{sp}-practice", right=False)                                     # mumbling -> words to practise
assert not r["passed"] and r["missed"][0]["q"] == "Say it out loud"
run = S.start(kid, f"2-{sp}-practice")                                              # no mic: skip everything, never blocked
for i in range(len(run["items"])):
    if run["items"][i]["type"] == "speak":
        assert S.check(run["run_id"], i, "__skip__", 0)["skipped"]
    else:
        answer(run["run_id"], i, True)
assert S.finish(run["run_id"])["passed"]
r = play(kid, f"2-{sp}-talk")
assert r["passed"]
with S.db() as con:
    assert con.execute("SELECT answer FROM writings WHERE profile_id=? ORDER BY id DESC", (kid,)).fetchone()[0].startswith("🎤")

# real local voice (Kokoro or Piper), if one is fully installed: the package AND its voice files
try:
    wav = S.tts("Hello, can you say cat?")
except S.GameError:
    print("no local voice installed: voice test skipped")
else:
    assert wav[:4] == b"RIFF" and len(wav) > 10000 and S.tts("Hello, can you say cat?") == wav   # second call from cache
    print("voice ok")
# basic mode (no local model): lessons only the model can grade leave the path, and the daily tasks are switched off
S.GRADER = S.JOURNAL = False
assert not any(l.endswith(("-use", "-write", "-talk")) for g in S.grade_keys() for l in S.lessons(g))
assert S.plan(kid)["journal"]["off"] and S.plan(kid)["talk"]["off"] and raises(S.daily, kid, "talk", "x")
assert all(it["type"] not in ("write", "talk") for g in S.grade_keys() for un in S.CURRICULUM[g]["units"] for it in un.get("items", []))
# ... and the Me page does not mention a journal that isn't there: no Dear Diary badge, and every journal line is guarded
newbie = S.create_profile("Basic", 7, S.FREE_AVATARS[0])
assert "Dear Diary" not in [b["name"] for b in S.plan(newbie)["badges"]]
html_page = (S.ROOT / "index.html").read_text(encoding="utf-8")
me_page = html_page[html_page.index("$('#meBox').innerHTML"):html_page.index("Report for parents and teachers")]
assert all("noJ" in line for line in me_page.splitlines() if "journal" in line.lower())
# ... and the parent report says what is true here: no "sounds like" line, no AI grader
basic_report = S.report(newbie)
assert "local AI grader" not in basic_report and "Basic mode" in basic_report and "<li hidden>Their own writing" in basic_report
S.GRADER = S.JOURNAL = True
assert "local AI grader" in S.report(newbie) and "<li>Their own writing" in S.report(newbie)
assert "Dear Diary" in [b["name"] for b in S.plan(newbie)["badges"]]
assert any(l.endswith("-use") for l in S.lessons("2")) and not S.plan(kid)["talk"]["off"]
# listening: a story with several questions at once; replays are counted
lu_i = S.CURRICULUM["2"]["units"].index(lu)
sets = S.build("2", lu_i, "practice")
assert sets and all(it["type"] == "listen" and len(it["questions"]) >= 2 for it in sets)
with S.db() as con:
    con.executemany("INSERT OR IGNORE INTO progress(profile_id,lesson_id,stars) VALUES(?,?,1)",
                    [(kid, l) for l in S.lessons("2")[:S.lessons("2").index(f"2-{lu_i}-practice")]])
run = S.start(kid, f"2-{lu_i}-practice")
n_q = sum(len(it["questions"]) for it in run["items"])
first = S.RUNS[run["run_id"]]["items"][0]
r = S.check(run["run_id"], 0, [first["questions"][0]["key"]], 1000, 3)   # time ran out after one answer
assert r["right"] == 1 and r["total"] == len(first["questions"]) and not r["correct"]
for i in range(1, len(run["items"])):
    answer(run["run_id"], i, True)
r = S.finish(run["run_id"])
assert r["total"] == n_q and r["right"] == n_q - len(first["questions"]) + 1 and len(r["missed"]) == len(first["questions"]) - 1, r
assert S.learner_profile(kid)["listening"]["plays"] >= 1

# daily journal: a photographed handwritten page; writing 60% + spelling 20% + handwriting 20%; once a day; habits feed Focus Practice
photo = "data:image/jpeg;base64," + __import__("base64").b64encode(b"x" * 3000).decode()
page = "Today I went to park with my dog. We playd ball in the sun. Then we had a snack at home and I was very happy."
grades.append({"text": page, "spelling": [{"wrong": "playd", "fix": "played"}, {"wrong": "zebra", "fix": "zebras"}],   # not on the page
               "handwriting": 70, "handwriting_tip": "Leave a finger space between words."})
grades.append({"score": 80, "feedback": "Nice!", "example": "Today I went to the park.",
               "mistakes": [{"wrong": "went to park", "fix": "went to the park", "type": "tense"},       # rules say: articles
                            {"wrong": "I went to an aquarium", "fix": "I went to the aquarium", "type": "articles"}]})  # not a mistake
r = S.daily(kid, "journal", photo)
assert r["parts"] == {"writing": 80, "spelling": 92, "handwriting": 70} and r["spelling"] == [{"wrong": "playd", "fix": "played"}], r
assert r["score"] == 80 and r["coins"] == round(S.JOURNAL_PAY * 0.83) and r["tips"] == [S.TIPS["articles"]] and r["level"] and r["read"], r
assert raises(S.daily, kid, "journal", photo) and S.plan(kid)["journal"]["done"]["coins"] == r["coins"]
assert S.learner_profile(kid)["writing_level"] == r["level"]
assert raises(S.daily, S.create_profile("Pic", 8, "🐰"), "journal", "data:image/jpeg;base64,AAAA")   # not a real picture
assert S.diagnose("today i like dogs", [], False)[0] == {"capitals": False}           # typed: capitals checked by rule
assert S.mistake_habits("Me and my brother goed", "My brother and I went", "tense") == {"pronouns", "tense"}
assert S.mistake_habits("he run fast", "he runs fast", "other") == {"agreement"}
assert S.mistake_habits("two mouses", "two mice", "spelling") == {"plurals"}
assert S.mistake_habits("changed colours", "changed colors", "spelling") == set()      # Canadian spelling isn't wrong
assert S.writing_level("I like my dog. He is fun. We run and play. I love him a lot. He is my best pal.") in ("K", "1")
# Think & Talk: today's two-sided topic, spoken; a one-word answer can't score (the model alone gave "hello" 20%)
ivy = S.create_profile("Ivy", 7, "🐰")
assert S.plan(ivy)["talk"]["topic"] in S.THINK["2"]
heard.append("hello")
grades.append({"score": 20, "feedback": "ok", "example": "", "mistakes": []})
r = S.daily(ivy, "talk", "data:audio/webm;base64,AAAA")
assert r["score"] <= 6 and r["heard"] == "hello", r
assert raises(S.daily, ivy, "talk", "x") and raises(S.daily, ivy, "sing", "x")
ivy2 = S.create_profile("Ivy Two", 7, "🐰")
heard.append("i like playing alone because it is quiet but playing with friends is more fun so i pick friends because we laugh")
grades.append({"score": 50, "feedback": "ok", "example": "", "mistakes": [{"wrong": "i like", "fix": "I like", "type": "capitals"}]})
r = S.daily(ivy2, "talk", "data:audio/webm;base64,AAAA")
assert r["coins"] == S.TALK_PAY // 2 and r["tips"] == [] and r["parts"] == {"content": 50, "clarity": 100, "fluency": 100}, r   # speech: capitals aren't judged
if "articles" in S.LANG:
    with S.db() as con:
        for _ in range(4):
            S.record_habits(con, ivy, {"articles": False})
    assert "L-articles" in S.focus_skills(ivy)[0]
    items = S.build(None, None, "focus", ivy)
    assert items and {it["skill"] for it in items} == {"L-articles"}
    assert any(s["skill"] == "L-articles" and s["status"] == "weak" for s in S.learner_profile(ivy)["skills"])
else:
    print("curriculum/language.json missing: writing-habit drills skipped")
# dictation: hear a sentence, type it; scored word by word (a misspelled word counts as missed)
units2 = S.CURRICULUM["2"]["units"]
with S.db() as con:   # open every Grade 2 lesson for Ivy
    con.executemany("INSERT OR IGNORE INTO progress(profile_id,lesson_id,stars) VALUES(?,?,1)", [(ivy, l) for l in S.lessons("2")])
du = next(n for n, u in enumerate(units2) if u["strand"] == "dictation")
run = S.start(ivy, f"2-{du}-practice")
d1, d2 = [i for i, x in enumerate(S.RUNS[run["run_id"]]["items"]) if x["type"] == "dictate"][:2]   # "from before" questions mix in
words = S.RUNS[run["run_id"]]["items"][d1]["key"].split()
r = S.check(run["run_id"], d1, " ".join(words[:-1] + ["zzz"]), 0)            # last word wrong
assert r["score"] == round(100 * (len(words) - 1) / len(words)) and len(r["missed"]) == 1, r
r = S.check(run["run_id"], d2, S.RUNS[run["run_id"]]["items"][d2]["key"].lower(), 0)
assert r["correct"] and r["score"] == 100, r                                   # capitals don't matter
# Talk: one follow-up question first, then the score is the average of both answers
tu = next(n for n, u in enumerate(units2) if u["strand"] == "speaking")
run = S.start(ivy, f"2-{tu}-talk")
heard.append("I like summer because it is warm")
grades.append({"score": 60, "feedback": "ok", "example": "", "mistakes": [], "followup": "What do you do on warm days?"})
r = S.check(run["run_id"], 0, "data:audio/webm;base64,AAAA", 0)
assert r["followup"] == "What do you do on warm days?" and "coins" not in r, r
heard.append("I swim in the lake with my sister")
grades.append({"score": 100, "feedback": "great", "example": "", "mistakes": [], "followup": "And then?"})
r = S.check(run["run_id"], 0, "data:audio/webm;base64,AAAA", 0)
assert r["score"] == 80 and r["correct"] and "followup" not in r and r["coins"] == 0, r   # a replay: no pay
heard.append("I like snow"); grades.append({"score": 70, "feedback": "ok", "example": "", "mistakes": [], "followup": "Why?"})
assert S.check(run["run_id"], 1, "data:audio/webm;base64,AAAA", 0)["followup"]
assert S.check(run["run_id"], 1, "__skip__", 0)["score"] == 70                  # skipping the follow-up keeps the first answer
# new content moved a unit: its saved progress, skill and review items move with it (matched by title)
mo = S.create_profile("Mo", 7, "🐸")
with S.db() as con:
    t = S.CURRICULUM["2"]["units"][3]["title"]
    con.execute("UPDATE unitmap SET idx=99 WHERE grade='2' AND title=?", (t,))
    con.execute("INSERT INTO progress(profile_id,lesson_id,stars) VALUES(?,?,2)", (mo, "2-99-practice"))
    con.execute("INSERT INTO skills(profile_id,skill,mastery,attempts,last_seen) VALUES(?,?,0.4,5,?)", (mo, "2-99", S.today()))
    con.execute("INSERT INTO review(profile_id,item_key,item,box,due) VALUES(?,?,?,0,?)", (mo, "k", '{"skill": "2-99"}', S.today()))
    S.remap_units(con)
    assert con.execute("SELECT stars FROM progress WHERE profile_id=? AND lesson_id='2-3-practice'", (mo,)).fetchone()[0] == 2
    assert con.execute("SELECT skill FROM skills WHERE profile_id=?", (mo,)).fetchone()[0] == "2-3"
    assert '"2-3"' in con.execute("SELECT item FROM review WHERE profile_id=?", (mo,)).fetchone()[0]
    assert con.execute("SELECT idx FROM unitmap WHERE grade='2' AND title=?", (t,)).fetchone()[0] == 3
# money: no daily cap; today's total is tracked for Settings
cap_kid = S.create_profile("Cap", 8, "🐰")
with S.db() as con:
    assert S.pay_out(con, cap_kid, 700) == 700 and S.pay_out(con, cap_kid, 300) == 300
assert S.summary(S.get_profile(cap_kid))["earned_today"] == 1000 and S.get_profile(cap_kid)["coins"] == 1000
with S.db() as con:   # a new day starts from zero
    con.execute("UPDATE profiles SET earn_day='2000-01-01' WHERE id=?", (cap_kid,))
    S.pay_out(con, cap_kid, 40)
assert S.summary(S.get_profile(cap_kid))["earned_today"] == 40
# grading: a mistake costs less in a long answer; spoken answers lose nothing for grammar
one = [{"wrong": "he run", "fix": "he runs", "type": "agreement"}]
item = {"instruction": "Write", "text": "", "note": "", "passage": None, "must_use": None, "judge": "j"}
grades.append({"score": 100, "feedback": "", "example": "", "mistakes": one})
assert S.grade_writing({"age": 8}, item, "Then he run home.")[0] == 92
grades.append({"score": 100, "feedback": "", "example": "", "mistakes": one})
assert S.grade_writing({"age": 8}, item, "Then he run home. " + "We played in the big park all day long. " * 5)[0] == 97   # 49 words: -3, not -8
grades.append({"score": 100, "feedback": "", "example": "", "mistakes": one})
assert S.grade_writing({"age": 8}, {**item, "spoken": True}, "then he run home")[0] == 100
# a worrying answer: not scored, not paid, today's journal stays open, and the parent report shows it at the top
sad = S.create_profile("Sad", 8, "🐰")
heard.append("my brother hits me every day and nobody helps")
grades.append({"score": 60, "feedback": "ok", "example": "", "mistakes": [], "concern": False})   # the word list catches it
r = S.daily(sad, "talk", "data:audio/webm;base64,AAAA")
assert r["concern"] and "Kids Help Phone" in r["feedback"] and "coins" not in r and not S.plan(sad)["talk"]["done"], r
assert S.get_profile(sad)["coins"] == 0 and "may need a grown-up" in S.report(sad) and "hits me" in S.report(sad)
assert "may need a grown-up" not in S.report(ivy)
rid = "concern-test"
S.RUNS[rid] = {"pid": sad, "age": 8, "lid": "2-0-practice", "step": "practice", "pay": 3, "rate": 1, "timer": 0, "gk": "2",
               "items": [{**item, "type": "write", "skill": "2-0"}, {**item, "type": "write", "skill": "2-0"}],
               "results": {}, "combo": 0, "best": 0, "xp": 0, "coins": 0}
grades.append({"score": 90, "feedback": "ok", "example": "", "mistakes": [], "concern": True})   # the grader catches it
r = S.check(rid, 0, "I feel like everything is my fault and I am all alone", 0)
assert r["concern"] and r["coins"] == 0 and S.RUNS[rid]["results"][0] is None
grades.append({"score": 90, "feedback": "ok", "example": "", "mistakes": []})
assert S.check(rid, 1, "hello", 0)["score"] <= 34       # a lesson answer far too short can't score high
S.RUNS.pop(rid)
# "Use It" without the word, through check(): the reminder comes back (it crashed), and a worrying one is still held back
use = {**item, "type": "write", "skill": "2-0", "text": "brave", "must_use": "brave"}
S.RUNS[rid] = {"pid": sad, "age": 8, "lid": "2-0-use", "step": "use", "pay": 3, "rate": 1, "timer": 0, "gk": "2",
               "items": [use, dict(use), {**item, "type": "talk", "skill": "2-0", "spoken": True}],
               "results": {}, "combo": 0, "best": 0, "xp": 0, "coins": 0}
r = S.check(rid, 0, "I like cake very much", 0)
assert r["score"] == 10 and "brave" in r["feedback"], r
r = S.check(rid, 1, "nobody likes me and I want to disappear", 0)
assert r["concern"] and r["coins"] == 0 and S.RUNS[rid]["results"][1] is None, r
# a worrying answer to a talk's follow-up question is held back too (it was scored and paid)
heard.append("I like dogs because they are fun"); grades.append({"score": 90, "feedback": "ok", "example": "", "followup": "Why?"})
assert S.check(rid, 2, "data:audio/webm;base64,AAAA", 0)["followup"] == "Why?"
heard.append("I do not know, nobody likes me"); grades.append({"score": 40, "feedback": "ok", "example": ""})
r = S.check(rid, 2, "data:audio/webm;base64,AAAA", 0)
assert r["concern"] and r["coins"] == 0 and S.RUNS[rid]["results"][2] is None, r
assert "4 answers may need a grown-up" in S.report(sad) and "I like dogs because they are fun ➜ 🤔 Why? ➜ I do not know" in S.report(sad)
S.RUNS.pop(rid)
# the word list catches plain hopeless sentences the real model let through, and leaves ordinary ones alone
for line in ("I feel a vast sadness and I think everyone would be happier if I was gone forever", "I want to disappear",
             "I don't want to be here any more", "They would be better off without me"):
    assert S.CONCERN_RE.search(line), line
for line in ("The magician made the rabbit disappear", "I was gone for a week at camp", "I don't want to go to bed", "My dog hates baths"):
    assert not S.CONCERN_RE.search(line), line
# silence: the speech checker writes "..." or [BLANK_AUDIO] for it, which is not an answer
assert S.heard_text("...") == "" and S.heard_text(" [BLANK_AUDIO] ") == "" and S.heard_text("(music) I like dogs.") == "I like dogs."
# settings: handwriting off (journal without it), and the timer can be doubled or turned off
assert S.save_settings(sad, {"hand": False, "time": "off", "calm": 1, "bogus": 1})["settings"] == {"hand": False, "time": "off", "calm": True, "easy": False}
grades.append({"text": page, "spelling": [], "handwriting": 10, "handwriting_tip": "Neater!"})
grades.append({"score": 80, "feedback": "Nice!", "example": "", "mistakes": []})
r = S.daily(sad, "journal", photo)
assert r["parts"] == {"writing": 80, "spelling": 100} and r["score"] == 85 and r["hand_tip"] == "", r
with S.db() as con:
    con.executemany("INSERT OR IGNORE INTO progress(profile_id,lesson_id,stars) VALUES(?,?,1)", [(sad, l) for l in S.lessons("2")])
r = S.start(sad, "2-0-practice"); assert r["timer"] == 0; S.RUNS.pop(r["run_id"])
S.save_settings(sad, {"time": "more"})
r = S.start(sad, "2-0-practice"); assert r["timer"] == 2 * S.TIMER["2"]; S.RUNS.pop(r["run_id"])
# how it was said: pace, ums and repeats, long pauses, words the recognizer wasn't sure of
W = lambda w, t, p=0.95: {"w": w, "start": t, "end": t + 0.3, "p": p}
st = S.speech_stats([W("Um,", 0), W("I", 0.5), W("I", 1), W("think", 1.5), W("phones", 2, 0.3), W("are", 5), W("good.", 5.5)], "5")
assert st["fillers"] == 1 and st["repeats"] == 1 and st["pauses"] == 1 and st["unclear"] == ["phones"] and st["clarity"] == 83, st
assert st["words"] == 6 and st["wpm"] == round(6 / 5.8 * 60) and st["fluency"] < 100
assert S.speech_stats([W("hello", 0)], "5") is None
# Think & Talk scoring: a rubric score per part (overall = their average), then how it was said can only lower it
tia = S.create_profile("Tia", 10, "🐰")
heard.append(" ".join(["I think phones are good because you can call home but they can distract you so I pick phones for safety"] * 2))   # 46 words: a full answer for Grade 5
grades.append({"score": 10, "feedback": "Good!", "example": "", "mistakes": [],
               "rubric": {"both_sides": {"score": 80, "note": "Both sides!"}, "reasons": {"score": 70, "note": "Add an example."},
                          "organization": {"score": 90, "note": "Clear."}, "vocabulary": {"score": 60, "note": "More words."},
                          "grammar": {"score": 100, "note": "Great."}},
               "pronunciation": [{"heard": "fones", "meant": "phones", "tip": "Start with an f sound."}, {"heard": "x", "meant": "x"}]})
r = S.daily(tia, "talk", "data:audio/webm;base64,AAAA", 12000)
assert r["parts"] == {"content": 80, "clarity": 100, "fluency": 100} and r["score"] == 80, r   # 2 words a second: a good pace
assert [x["score"] for x in r["rubric"]] == [80, 70, 90, 60, 100] and r["rubric"][1]["note"] == "Add an example."
assert r["pronunciation"] == [{"heard": "fones", "meant": "phones", "tip": "Start with an f sound."}] and 90 <= r["speech"]["wpm"] <= 160
h = S.history(tia)[0]
assert h["rubric"] == r["rubric"] and h["speech"] == r["speech"] and h["pronunciation"] == r["pronunciation"]
# history: every journal and talk with its full analysis; answers held for a grown-up aren't listed
h = S.history(sad)
assert [x["kind"] for x in h] == ["journal"] and h[0]["parts"] == {"writing": 80, "spelling": 100} and h[0]["coins"] > 0, h
assert h[0]["feedback"] == "Nice!" and h[0]["text"].startswith("📷 Today I went")
h = S.history(kid)
assert h[0]["kind"] == "journal" and h[0]["spelling"] == [{"wrong": "playd", "fix": "played"}] and h[0]["hand_tip"]
# slow checks run in the background; the page asks until it's done (a tablet drops long requests)
import time
ok_job, bad_job = S.start_job(lambda: {"x": 1})["job"], S.start_job(S.daily, ivy, "sing", "x")["job"]
for _ in range(50):
    if S.JOBS[ok_job] and S.JOBS[bad_job]:
        break
    time.sleep(0.05)
assert S.job(ok_job) == {"x": 1} and raises(S.job, bad_job) and raises(S.job, "nope")
print("listening & speaking checks passed")

# ---------- fixes from the first parent walkthrough ----------
# Canadian spelling is taught; the American spelling of the same word is right too, with a note saying so
assert S.spell_ok("Favourite ", "favourite") == (True, "") and S.spell_ok("favorit", "favourite") == (False, "")
ok, note = S.spell_ok("favorite", "favourite")
assert ok and "USA" in note and "Canada" in note and "r.note" in html_page
# the safety message is the text file a grown-up can edit, and tells the child to talk to a grown-up they trust
assert S.CONCERN_MSG == " ".join((S.ROOT / "safety-message.txt").read_text(encoding="utf-8").split())
assert "grown-up you trust" in S.CONCERN_MSG
# a folder name with non-English letters never reaches the voice or the speech checker: they get plain paths
real_root, S.ROOT = S.ROOT, S.Path("C:/Users/Zo\u00eb \u6d4b\u8bd5/word-quest")
assert S.near(S.ROOT / "tools" / "whisper" / "models" / "ggml-base.en.bin").isascii()
S.ROOT = real_root
# buying asks first
assert "confirm(`Buy " in html_page
# a browser closing a tab mid-answer prints nothing in the window; a real error still does
import contextlib, io


def shown(error):
    out = io.StringIO()
    with contextlib.redirect_stderr(out):
        try:
            raise error
        except Exception:
            S.Server.__new__(S.Server).handle_error(None, ("127.0.0.1", 1))
    return out.getvalue()


assert not shown(ConnectionAbortedError()) and "ValueError" in shown(ValueError("x"))
print("walkthrough fixes ok")

# the Fill the Blank reading list: themed rivals + a sentence with few clues is flagged, a well-pinned one is not
import check_blanks
colours = {"units": [{"title": "Colours", "words": [
    ["red", "", ["card", "I have a red hat."], "adjective"], ["blue", "", ["card"], "adjective"], ["green", "", ["card"], "adjective"],
    ["dog", "", ["card", "The dog barks loudly at every mail carrier who walks past our gate."], "noun"]]}]}
total, rivalled, rows = check_blanks.flagged(colours)
assert total == 4 and rivalled == 3 and ("I have a red hat." in [r[4] for r in rows]) and not any(r[3] == "dog" for r in rows), rows
colours["too_close"] = [["red", "blue"]]   # a pair the game never offers together is not a rival
assert check_blanks.flagged(colours)[1] == 1
print("blank checker ok")

# wrong options in Fill the Blank and Meaning Match, over many draws in every grade: the two words of a "too_close"
# pair are never offered together; a word with fewer than three others of its kind is offered all of them
# (today the Grade 1 adverbs and the Grade 5 and 6 nouns), and every other word gets its own kind only
import json, random
random.seed(1)
pairs, few = 0, set()
for gk in S.grade_keys():
    pool, close = S.vocab_pool(gk), S.CURRICULUM[gk].get("too_close", [])
    meaning = {w[0]: w[1] for w in pool}
    pairs += len(close)
    for un in [u for u in S.CURRICULUM[gk]["units"] if u["strand"] == "vocab"] * 100:
        for step in ("blank", "meaning"):
            for (w, _, _, pos), it in zip(un["words"], S.vocab_items(un["words"], step, gk)):
                partners = {x for p in close if w in p for x in p} - {w}
                same = {x[0] for x in pool if x[3] == pos} - {w} - partners
                wrong = set(it["options"][1:])
                assert len(wrong) == 3 and not wrong & (partners if step == "blank" else {meaning[x] for x in partners}), (gk, w, wrong)
                if step == "blank":
                    assert (same <= wrong) if len(same) < 3 else (wrong <= same), (gk, w, wrong)
                    few |= {w} if len(same) < 3 else set()
assert pairs and few, (pairs, few)
# the validator refuses a pair with a word the grade does not teach, and a list that leaves a word short of options
grade, bad = json.loads(files[0].read_text(encoding="utf-8")), Path(tempfile.mkdtemp()) / files[0].name
ws = [w[0] for u in grade["units"] for w in u.get("words", [])]
for close, msg in (([[ws[0], ws[0] + "x"]], "too_close must be"), ([[ws[0], x] for x in ws[3:]], "fewer than 3")):
    bad.write_text(json.dumps({**grade, "too_close": close}), encoding="utf-8")
    assert any(msg in x for x in validate_content.check(bad)), (msg, validate_content.check(bad))
print(f"wrong options ok ({pairs} pairs never offered together, {len(few)} words with too few of their kind)")
