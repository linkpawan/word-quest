"""Self-check for the setup logic (starter.py and "Start Word Quest.bat"). Run: python test_starter.py

It uses a pretend download site on this computer and pretend installers: nothing real is downloaded or installed,
and it never talks to Ollama."""
import builtins, hashlib, http.server, json, os, re, subprocess, sys, tempfile, threading, zipfile
from pathlib import Path

tmp = Path(tempfile.mkdtemp())
os.environ["WORDQUEST_DATA"] = str(tmp / "data")   # does not exist yet: a true first run
os.environ["WORDQUEST_NO_BROWSER"] = "1"
import server
import starter as S

ROOT = Path(__file__).resolve().parent
S.RETRY_WAIT = 0
S.OLLAMA = "http://127.0.0.1:9"   # nothing listens here: these checks can never reach a real Ollama
S.TOOLS, S.DL, S.PY = tmp / "tools", tmp / "tools" / "downloads", tmp / "tools" / "python" / "python.exe"
said, real_press, real_choose = [], S.press, S.choose_level
S.say = lambda text="": said.append(text)
S.print = lambda *a, **k: None   # hide the progress lines


def fails(fn, *args):
    """-> the message a grown-up would read, or "" if fn did not stop with one."""
    try:
        fn(*args)
    except S.SetupError as e:
        return str(e)
    return ""


# ---------- a fresh, empty save file on first run, in the data folder, kept out of git ----------
assert S.DATA == server.DATA == tmp / "data" and not S.DATA.exists()
server.init_db()
assert server.DB_PATH == tmp / "data" / "wordquest.db" and server.DB_PATH.exists()
with server.db() as con:
    tables = {r[0] for r in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    assert {"profiles", "progress", "writings", "journals", "talks"} <= tables
    filled = {t for t in tables if con.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]}
    assert filled <= {"unitmap"}, filled   # only the list of lesson units: nobody's child is in it
server.create_profile("Mia", 7, server.FREE_AVATARS[0])
server.init_db()   # starting again keeps the save file
assert [p["name"] for p in server.list_profiles()] == ["Mia"]
ignored = (ROOT / ".gitignore").read_text().split()
assert "data/" in ignored and "tools/" in ignored
print("fresh save file ok")

# ---------- downloads: whole, skipped when done, resumed, checksum mismatch, no internet ----------
BLOB = os.urandom(300_000)
seen, cut, game = [], [0], [False]   # Range header of each request; send only this many bytes once; answer like the game


class Site(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        seen.append(self.headers.get("Range"))
        start = int(re.match(r"bytes=(\d+)-", seen[-1] or "bytes=0-")[1])
        body = BLOB[start:]
        self.send_response(206 if seen[-1] else 200)
        self.send_header("Content-Length", str(len(body)))
        if game[0]:
            self.send_header("X-Version", "test")
        self.end_headers()
        if cut[0]:
            body, cut[0] = body[:cut[0]], 0   # the connection drops part-way
        self.wfile.write(body)

    def log_message(self, *a):
        pass


site = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Site)
threading.Thread(target=site.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{site.server_port}/file.bin"


def pin(data=BLOB, url=URL):
    S.FILES["test"] = {"id": "test", "name": "Test file", "version": "1", "url": url, "bytes": len(data),
                       "sha256": hashlib.sha256(data).hexdigest()}


def part(dest):
    return dest.with_name(dest.name + ".part")


pin()
a = tmp / "a.bin"
assert S.fetch("test", a).read_bytes() == BLOB and not part(a).exists() and S.left("test", a) == 0
n = len(seen)
S.fetch("test", a)
assert len(seen) == n                                  # finished: skipped without asking the internet

b = tmp / "b.bin"                                      # a download that an earlier run left unfinished
part(b).write_bytes(BLOB[:100_000])
assert S.left("test", b) == 200_000
assert S.fetch("test", b).read_bytes() == BLOB and seen[-1] == "bytes=100000-"

c = tmp / "c.bin"                                      # the connection drops in the middle: carry on, don't restart
cut[0] = 120_000
assert S.fetch("test", c).read_bytes() == BLOB and seen[-1] == "bytes=120000-"

d = tmp / "d.bin"                                      # checksum mismatch: refuse the file and delete it
pin(BLOB[:-1] + b"!")
msg = fails(S.fetch, "test", d)
assert "checksum" in msg and "deleted" in msg and "again" in msg and not d.exists() and not part(d).exists()
pin()
part(d).write_bytes(b"x" * 100_000)                    # a damaged leftover: caught, removed, clean the next time
assert "checksum" in fails(S.fetch, "test", d) and not d.exists() and not part(d).exists()
assert S.fetch("test", d).read_bytes() == BLOB

e = tmp / "e.bin"                                      # no internet: say so, keep what we have for next time
part(e).write_bytes(BLOB[:50_000])
pin(url="http://127.0.0.1:9/file.bin")
msg = fails(S.fetch, "test", e)
assert "internet" in msg and "carries on" in msg and not e.exists() and part(e).stat().st_size == 50_000
pin()
assert S.fetch("test", e).read_bytes() == BLOB and seen[-1] == "bytes=50000-"
print("downloads ok")

# ---------- unpacking: only what is wanted, and never a half-finished folder ----------
z = tmp / "pack.zip"
with zipfile.ZipFile(z, "w") as f:
    f.writestr("ffmpeg-9/bin/ffmpeg.exe", "program")
    f.writestr("ffmpeg-9/bin/ffplay.exe", "not needed")
keep = next(p[3] for p in S.parts() if p[1] == ["ffmpeg"])
S.unzip([z], tmp / "ff", keep)
assert [p.name for p in (tmp / "ff").iterdir()] == ["ffmpeg.exe"]


def broken(folder):
    raise S.SetupError("would not load")


assert fails(S.unzip, [z], tmp / "ff2", keep, broken) and not (tmp / "ff2").exists()   # a failed check leaves nothing behind
assert all(S.FILES[i]["bytes"] > 0 for p in S.parts() for i in p[1])                    # every part is pinned
print("unpacking ok")

# ---------- each missing-prerequisite message ----------
# 1. not started through the .bat, so the game's own Python is not there
assert "Start Word Quest.bat" in fails(S.main, [])

# 2. not enough disk space, and a grown-up who says no to the download
S.PY.parent.mkdir(parents=True)
S.PY.write_bytes(b"")
real_usage, real_ask = S.shutil.disk_usage, S.ask
S.shutil.disk_usage = lambda p: real_usage(p)._replace(free=50_000_000)
assert "not enough free disk space" in fails(S.setup_basic)
S.shutil.disk_usage = real_usage
S.ask = lambda q, default=True: False
assert "Nothing was downloaded" in fails(S.setup_basic) and "Total" in "\n".join(said)
assert not any(p[2].exists() for p in S.parts())

# 3. Windows is missing Microsoft's C++ runtime
missing, opened = [["msvcp140.dll"]], []
S.vc_runtime_missing = lambda: missing[0]
said.clear()
S.ask = lambda q, default=True: bool(said.append("ASKED"))   # says no, and notes when the question came
msg = fails(S.setup_vc_runtime)
assert "Microsoft Visual C++ Runtime" in msg and "learn.microsoft.com" in msg
told = "\n".join(said[:said.index("ASKED")])                  # what it is and why, before it asks
assert "Microsoft Visual C++ Runtime" in told and "What it is" in told and "Why" in told and "into Windows" in told
S.ask = lambda q, default=True: True
S.fetch = lambda key, dest: (dest.parent.mkdir(parents=True, exist_ok=True), dest.write_bytes(b"installer"), dest)[-1]
os.startfile = opened.append       # the installer is "opened" but the grown-up cancels it
builtins.input = lambda prompt="": ""
assert "does not seem to be installed" in fails(S.setup_vc_runtime) and len(opened) == 1
os.startfile = lambda exe: (opened.append(exe), missing.__setitem__(0, []))   # this time they click through it
assert not fails(S.setup_vc_runtime) and not opened[-1].exists()              # installed; the installer is tidied away
assert not fails(S.setup_vc_runtime) and len(opened) == 2                     # already there: nothing to do

# 4. Full mode without Ollama: explain, offer the official installer, and fall back to Basic if the answer is no
S.setup_basic = S.setup_vc_runtime = lambda: None
S.ollama_exe = S.ollama_models = lambda: None
S.ask = lambda q, default=True: False
said.clear()
assert S.main(["--full", "--no-start"]) == 0
text = "\n".join(said)
assert "Ollama" in text and "official installer is 2.1 GB" in text and "IMPORTANT" in text and "Ollama was not installed" in text
assert json.loads((S.DATA / "setup.json").read_text()) == {"level": "full", "grader": False, "journal": False}

# Ollama there with both models: Full. With only the first model and no internet for the second: no journal, said plainly
both = {m: S.FILES[m]["sha256"] for m in S.MODELS}
S.ollama_exe = lambda: "ollama.exe"
S.ollama_models = lambda: both
said.clear()
S.main(["--no-start"])       # no level given: the saved choice (full) is used, without asking again
assert json.loads((S.DATA / "setup.json").read_text()) == {"level": "full", "grader": True, "journal": True}
assert " Ready: FULL mode." in said and not any("different build" in s or "IMPORTANT" in s for s in said)
S.ollama_models = lambda: {S.MODELS[0]: "0" * 64}
real_run, S.subprocess.run = S.subprocess.run, lambda cmd, **k: subprocess.CompletedProcess(cmd, 1)
S.main(["--no-start"])
S.subprocess.run = real_run
text = "\n".join(said)
assert json.loads((S.DATA / "setup.json").read_text()) == {"level": "full", "grader": True, "journal": False}
assert "without the handwritten journal" in text and "could not download qwen2.5vl:7b" in text
assert any("different build" in s for s in said)       # a model that is not the pinned build is reported
S.main(["--basic", "--no-start"])
assert json.loads((S.DATA / "setup.json").read_text()) == {"level": "basic", "grader": False, "journal": False}

# the choice of mode is kept with the downloads: it is not asked again after the child's data is deleted ...
assert (S.TOOLS / "mode.txt").read_text() == "basic"
(S.DATA / "setup.json").unlink()
S.choose_level = lambda hw, asked: 1 / 0
S.main(["--no-start"])
assert json.loads((S.DATA / "setup.json").read_text())["level"] == "basic"
# ... and it is saved before the downloads start, so a download that is stopped does not ask again either
(S.TOOLS / "mode.txt").unlink()
S.choose_level = lambda hw, asked: "basic"


def stopped():
    raise S.SetupError("stopped")


S.setup_basic = stopped
assert fails(S.main, ["--no-start"]) == "stopped" and (S.TOOLS / "mode.txt").read_text() == "basic"
S.choose_level, S.setup_basic = real_choose, lambda: None
print("missing-prerequisite messages ok")

# ---------- what this computer gets ----------
assert S.full_ok({"vram_mb": 6144}) and not S.full_ok({"vram_mb": 4096}) and not S.full_ok({"vram_mb": 0})
laptop = {"windows": "11", "ram_gb": 8, "gpu": "", "vram_mb": 0, "free_gb": 100.0}
gamer = dict(laptop, gpu="NVIDIA GeForce RTX 3060", vram_mb=6144)
said.clear()
assert S.choose_level(laptop, False) == "basic"        # an ordinary laptop is not asked anything
assert "no NVIDIA card found" in "\n".join(said) and "BASIC mode" in "\n".join(said) and S.BASIC_GETS in said
asked = []
S.press = lambda prompt, keys, default: (asked.append(prompt), default)[1]      # the grown-up just presses Enter
assert S.choose_level(gamer, False) == "basic" and S.choose_level(laptop, True) == "basic"   # Enter never picks the big download
assert len(asked) == 2 and "1 for Basic or 2 for Full" in asked[0]
S.press = lambda prompt, keys, default: "2"
assert S.choose_level(gamer, False) == "full"
if sys.platform == "win32":
    hw = S.hardware()
    assert hw["ram_gb"] >= 1 and hw["free_gb"] > 0 and hw["windows"] in ("10", "11")

# the game's address: free, taken by another program, or Word Quest already running (then just open it)
free = http.server.HTTPServer(("127.0.0.1", 0), Site)
free.server_close()
assert S.port_owner(free.server_port) is None and S.port_owner(site.server_port) == "other"
game[0] = True
assert S.port_owner(site.server_port) == "wordquest"
os.environ["WORDQUEST_PORT"] = str(site.server_port)
said.clear()
assert S.play() == 0 and "already running" in said[0]

# the game stops with an error: the grown-up sees it, and it is in data\wordquest.log, where the README sends them.
# The game's temp folder is inside data and emptied at each start, so nothing piles up in Windows' own temp folder.
game[0] = False
(S.DATA / "tmp" / "old").mkdir(parents=True)
started = {}


class Crashed:
    stderr = ["Traceback\n", "boom\n"]

    def __init__(self, cmd, **kw):
        started.update(kw["env"])

    def wait(self):
        return 1


real_popen, S.subprocess.Popen = S.subprocess.Popen, Crashed
msg = fails(S.play)
S.subprocess.Popen = real_popen
assert "wordquest.log" in msg and "boom" in (S.DATA / "wordquest.log").read_text()
assert started["TEMP"] == started["TMP"] == str(S.DATA / "tmp") and not (S.DATA / "tmp" / "old").exists()

# one key answers a question; other keys are ignored; Enter (or nothing) takes the default
import io
sys.stdin = io.StringIO("x\nN\n\n")
assert real_press("?", "yn", "y") == "n" and real_press("?", "yn", "y") == "y" and real_press("?", "12", "1") == "1"
sys.stdin = sys.__stdin__
print("hardware and start-up ok")

# ---------- the list of downloads: official sources, pinned, checksummed, licence listed ----------
OFFICIAL = {"www.python.org", "github.com", "files.pythonhosted.org", "huggingface.co", "ollama.com",
            "download.visualstudio.microsoft.com"}
pinned = json.loads((ROOT / "downloads.json").read_text(encoding="utf-8"))
notices = (ROOT / "THIRD-PARTY-NOTICES.md").read_text(encoding="utf-8")
for f in pinned:
    assert f["url"].startswith("https://") and f["url"].split("/")[2] in OFFICIAL, f["id"]
    assert re.fullmatch(r"[0-9a-f]{64}", f["sha256"]) and f["bytes"] > 0 and f["licence"] and f["source"], f["id"]
    assert f["name"] in notices and f["version"].split(" ")[0] in notices and f["licence"].split(";")[0] in notices, f["id"]
bat = (ROOT / "Start Word Quest.bat").read_bytes()
py = next(f for f in pinned if f["id"] == "python")
assert py["url"].encode() in bat and py["sha256"].encode() in bat      # the .bat pins the same Python
assert b"\r\n" in bat and b"\n" not in bat.replace(b"\r\n", b"")       # Windows line endings, or labels can break
print("pinned downloads ok")

# ---------- "Start Word Quest.bat": opened from inside the ZIP, and Python missing ----------
if sys.platform == "win32":
    for folder, files, keys, expect in (("inzip", [], "", ["inside the ZIP", "Extract All"]),
                                        ("nopython", ["starter.py"], "N\n", ["Python", "python.org", "13 MB", "cannot run without Python"])):
        (tmp / folder).mkdir()
        for name in ["Start Word Quest.bat"] + files:
            (tmp / folder / name).write_bytes((ROOT / name).read_bytes())
        out = subprocess.run(["cmd", "/c", str(tmp / folder / "Start Word Quest.bat")], input=keys, capture_output=True,
                             text=True, timeout=60).stdout
        assert all(x in out for x in expect), out
        assert not (tmp / folder / "tools" / "python").exists()
    print("starter .bat ok")

# ---------- nothing from the first owner's computer in the files that are published ----------
private = re.compile("|".join([r"[A-Z]:\\+Users\\+(?!you\b|name\b)", "tail" + "scale", r"\.ts\.net", "nee" + "doh", "work" + "pc",
                               r"(?<![a-z])pa" + "wan"]), re.I)
for path in ROOT.rglob("*"):
    if path.suffix in (".py", ".bat", ".md", ".html", ".json", ".txt", "") and path.is_file() \
            and not {".git", "tools", "data"} & set(path.relative_to(ROOT).parts):
        assert not private.search(path.read_text(encoding="utf-8", errors="ignore")), path.name
print("all setup checks passed")
