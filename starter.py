"""Word Quest starter. Families: double-click "Start Word Quest.bat" (it runs this file with the game's own Python).

It checks this computer, says plainly what it will get, downloads what is missing, then starts the game.
Safe to run again at any time: finished parts are skipped and a stopped download carries on where it stopped.
Every download is listed in downloads.json with its exact version, size and SHA-256, and is checked before use."""
import ctypes, hashlib, http.client, json, os, shutil, socket, subprocess, sys, time, urllib.request, webbrowser, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = Path(os.environ.get("WORDQUEST_DATA") or ROOT / "data")   # the family's save file and recordings (see server.py)
TOOLS = ROOT / "tools"                                           # everything downloaded; safe to delete
DL = TOOLS / "downloads"
PY = TOOLS / "python" / "python.exe"                             # fetched by "Start Word Quest.bat"
FILES = {f["id"]: f for f in json.loads((ROOT / "downloads.json").read_text(encoding="utf-8"))}
WHEELS = [i for i in FILES if i.startswith("wheel:")]
MODELS = [i for i in FILES if FILES[i].get("model")]             # text model first, then the vision model
OLLAMA = "http://127.0.0.1:11434"
FULL_VRAM_MB = 6000      # Full mode was built and tested on a 6 GB NVIDIA card; less than that cannot hold the 7B model
RETRY_WAIT = 3
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)

BASIC_GETS = """\
   YES  Every lesson your child answers by tapping, typing or reading aloud:
        words, spelling, reading, grammar, listening stories and dictation.
   YES  A clear voice that reads to your child, and a speech checker that
        listens when they read aloud. Coins, shop, badges, parent report.
   NO   Lessons where your child writes or talks freely and an AI marks it
        (the "Use It", "Write" and "Talk About It" steps, the daily journal
        and the daily Think & Talk). These need a gaming graphics card."""
FULL_GETS = """\
   YES  Everything in Basic mode.
   YES  An AI helper on this PC marks free writing and talks, reads a photo
        of a handwritten journal page, and gives your child feedback."""


class SetupError(Exception):
    """Something a grown-up needs to know or do. The text is shown as it is."""


def say(text=""):
    print(text, flush=True)


def press(prompt, keys, default):
    """Ask for one key. No Enter is needed, like the first question in the .bat; Enter alone takes the default."""
    print(prompt, end="", flush=True)
    while True:
        if sys.stdin.isatty():
            import msvcrt
            ch = msvcrt.getwch().lower()
            if ch == "\x03":
                raise KeyboardInterrupt
        else:   # answers piped in (the self-checks): one per line; nothing left means the default
            ch = sys.stdin.readline().strip().lower()[:1]
        ch = default if ch in ("", "\r", "\n") else ch
        if ch in keys:
            print(ch.upper(), flush=True)
            return ch


def ask(question, default=True):
    return press(f"{question} Press Y for yes or N for no: ", "yn", "y" if default else "n") == "y"


def size(n):
    return f"{n / 1e9:.1f} GB" if n >= 1e9 else f"{n / 1e6:.0f} MB"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while chunk := f.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def left(key, dest):
    """Bytes still to download for this file (0 when it is finished)."""
    part = dest.with_name(dest.name + ".part")
    return 0 if dest.exists() else max(0, FILES[key]["bytes"] - (part.stat().st_size if part.exists() else 0))


def fetch(key, dest):
    """Download FILES[key] to dest. A stopped download carries on from its .part file; the file only gets its
    real name after its size and SHA-256 match downloads.json, so a file with its real name is always whole."""
    f, part = FILES[key], dest.with_name(dest.name + ".part")
    if dest.exists():
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    label, why = f"{f['name']} {f['version'].split(' (')[0]}"[:44], ""
    for _ in range(4):
        have = part.stat().st_size if part.exists() else 0
        if have >= f["bytes"]:
            break
        try:
            req = urllib.request.Request(f["url"], headers={"Range": f"bytes={have}-", "User-Agent": "WordQuest-starter"})
            with urllib.request.urlopen(req, timeout=60) as r:
                if r.status != 206:      # the server sent the whole file again instead of the rest
                    have = 0
                with open(part, "ab" if have else "wb") as out:
                    shown = 0
                    while chunk := r.read(1 << 18):
                        out.write(chunk)
                        have += len(chunk)
                        if time.monotonic() - shown > 0.3 or have >= f["bytes"]:
                            shown = time.monotonic()
                            print(f"\r   {label:<44} {have / 1e6:7.1f} of {f['bytes'] / 1e6:.1f} MB  {100 * have // f['bytes']:3d}%",
                                  end="", flush=True)
            if have < f["bytes"]:    # read() just ends when a connection drops: treat it as a drop, keep the part
                raise OSError("the connection was lost")
            break
        except (OSError, http.client.HTTPException) as e:   # no internet, a dropped connection, a full disk ...
            why = str(e)
            time.sleep(RETRY_WAIT)
    else:
        print()
        raise SetupError(f"The download of {f['name']} stopped before it finished.\n"
                         f"   Reason given: {why}\n"
                         "   Nothing is broken. Check that the internet is working, then start\n"
                         "   Word Quest again: it carries on from where it stopped.")
    print()
    if part.stat().st_size != f["bytes"] or sha256(part) != f["sha256"]:
        part.unlink()
        raise SetupError(f"{f['name']} arrived damaged or changed: its checksum (a fingerprint of the\n"
                         "   file) does not match the one this version of Word Quest expects.\n"
                         "   The bad file has been deleted and nothing from it was used.\n"
                         "   Start Word Quest again to download it afresh. If this keeps happening,\n"
                         "   see 'A checksum does not match' in the README.")
    part.replace(dest)
    return dest


def unzip(zips, target, keep, check=None):
    """Unpack into target through a .tmp folder, so a half-unpacked folder is never taken for a finished one.
    keep(name) -> where the member goes inside target, or None to leave it out."""
    tmp = target.with_name(target.name + ".tmp")
    shutil.rmtree(tmp, ignore_errors=True)
    for path in zips:
        with zipfile.ZipFile(path) as z:    # contents are trusted: the archive's SHA-256 was just checked
            for m in z.infolist():
                rel = None if m.is_dir() else keep(m.filename)
                if rel:
                    (tmp / rel).parent.mkdir(parents=True, exist_ok=True)
                    with z.open(m) as src, open(tmp / rel, "wb") as dst:
                        shutil.copyfileobj(src, dst)
    if check:
        check(tmp)
    tmp.replace(target)


def voice_works(folder):
    r = subprocess.run([str(PY), "-c", f"import sys; sys.path.insert(0, {str(folder)!r}); import kokoro_onnx, soundfile"],
                       capture_output=True, text=True, creationflags=NO_WINDOW)
    if r.returncode:
        raise SetupError("The voice was downloaded but would not load on this computer.\n"
                         f"   Technical detail: {r.stderr.strip().splitlines()[-1] if r.stderr.strip() else 'none'}\n"
                         "   Please see 'Something went wrong' in the README.")


def parts():
    """What Basic mode needs: (plain name, ids in downloads.json, finished file or folder, how to unpack, check)."""
    w = TOOLS / "whisper"
    return [
        ("Voice: helper files", WHEELS, PY.parent / "Lib" / "site-packages", lambda n: n, voice_works),
        ("Voice: the voice itself", ["kokoro"], TOOLS / "voices" / "kokoro-v1.0.onnx", None, None),
        ("Voice: speaking styles", ["voices"], TOOLS / "voices" / "voices-v1.0.bin", None, None),
        ("Speech checker: program", ["whisper"], w / "Release",
         lambda n: n.split("/")[-1] if n.endswith((".dll", "whisper-server.exe", "whisper-cli.exe")) else None, None),
        ("Speech checker: its ear", ["ear"], w / "models" / "ggml-base.en.bin", None, None),
        ("Sound converter", ["ffmpeg"], TOOLS / "ffmpeg", lambda n: n.split("/")[-1] if n.endswith(("/bin/ffmpeg.exe", "/LICENSE")) else None, None),
    ]


def saved(key):
    return DL / FILES[key]["url"].rsplit("/", 1)[-1]


def setup_basic():
    """Download and unpack whatever Basic mode still needs. Does nothing (and needs no internet) once it is all there."""
    todo = [(name, ids, target, keep, check, sum(left(i, target if keep is None else saved(i)) for i in ids))
            for name, ids, target, keep, check in parts() if not target.exists()]
    if not todo:
        return
    total = sum(t[-1] for t in todo)
    say(" Still needed on this computer (downloaded once, from each project's official site):")
    for name, *_, n in todo:
        say(f"   {name:<28} {size(n):>8}")
    say(f"   {'Total':<28} {size(total):>8}   (about {max(1, round(total / 1e6 / 3 / 60))} min on a 25 Mbit/s connection)")
    free = shutil.disk_usage(ROOT).free
    if free < total + 600e6:
        raise SetupError(f"There is not enough free disk space here: {size(free)} free, but Word Quest needs\n"
                         f"   about {size(total + 600e6)}. Free up some space (or move this folder to a drive with\n"
                         "   more room) and start Word Quest again.")
    if not ask(" Download now?"):
        raise SetupError("Nothing was downloaded. Start Word Quest again when you are ready.")
    for name, ids, target, keep, check, _ in todo:
        if keep is None:
            fetch(ids[0], target)
            continue
        zips = [fetch(i, saved(i)) for i in ids]
        say(f"   Unpacking: {name} ...")
        unzip(zips, target, keep, check)
        for z in zips:
            z.unlink()


# ---------- things Windows itself may be missing ----------

def vc_runtime_missing():
    """The voice and the speech checker are built with Microsoft's C++ tools and need its runtime files in Windows."""
    sys32 = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "System32"
    return [d for d in ("msvcp140.dll", "msvcp140_1.dll", "vcruntime140_1.dll", "vcomp140.dll") if not (sys32 / d).exists()]


def run_installer(key, steps, ready):
    """Download an official installer (pinned and checked like every other file), open it for the grown-up to click
    through, and carry on once ready() says it is installed."""
    exe = fetch(key, saved(key))
    say(steps)
    os.startfile(exe)
    try:
        input(" When the installer says it has finished, come back here and press Enter. ")
    except EOFError:
        pass
    if not ready():
        raise SetupError(f"{FILES[key]['name']} does not seem to be installed yet.\n"
                         "   Start Word Quest again to have another go. If the installer showed an error,\n"
                         "   see 'Something went wrong' in the README.")
    exe.unlink(missing_ok=True)


def setup_vc_runtime():
    if not vc_runtime_missing():
        return
    f = FILES["vcredist"]
    say(f"""
 Windows on this computer is missing the {f['name']}.
 What it is: a free, official Microsoft add-on ({size(f['bytes'])}) that many programs
 and games use. Why: the voice and the speech checker cannot run without it.
 Unlike the rest of Word Quest, it is installed into Windows itself, so
 Windows will ask for your permission.""")
    if not ask(" Download Microsoft's installer and open it now?"):
        raise SetupError(f"Word Quest cannot run its voice or speech checker without the {f['name']}.\n"
                         "   Start Word Quest again when you are ready, or install it yourself from\n"
                         f"   {f['source']} (choose X64).")
    run_installer("vcredist", """
 Microsoft's installer is opening. What you will see:
   1. Windows asks "Do you want to allow this app to make changes to your
      device?" for "Microsoft Visual C++ ... Redistributable", verified
      publisher Microsoft Corporation. Click Yes.
   2. Tick "I agree to the license terms and conditions", click Install.
   3. Click Close. If it asks to restart the computer, do that and then
      start Word Quest again.""", lambda: not vc_runtime_missing())


# ---------- Full mode: the AI helper (Ollama) ----------

def ollama_exe():
    p = shutil.which("ollama") or Path(os.environ.get("LOCALAPPDATA") or ".") / "Programs" / "Ollama" / "ollama.exe"
    return str(p) if Path(p).is_file() else None


def ollama_models():
    """{model name: digest} from the Ollama on this PC, or None when it is not running."""
    try:
        with urllib.request.urlopen(OLLAMA + "/api/tags", timeout=5) as r:
            return {m["name"]: m["digest"] for m in json.load(r)["models"]}
    except (OSError, ValueError, KeyError, TypeError):
        return None


_started = []   # an Ollama we started ourselves, so we can stop it when the game stops


def setup_ai():
    """Make sure Ollama is installed and running and both models are in it."""
    f = FILES["ollama"]
    if not ollama_exe():
        say(f"""
 Full mode needs Ollama, a free program that runs the AI helper on this PC.
 It is not installed yet. The official installer is {size(f['bytes'])}.""")
        if not ask(" Download the official Ollama installer and open it now?"):
            raise SetupError("Ollama was not installed.")
        run_installer("ollama", """
 The Ollama installer is opening. What you will see:
   1. A window titled "Setup - Ollama". Click Install and wait.
   2. Ollama may open its own window when it finishes. You can close that
      window; Ollama keeps running quietly (a llama icon near the clock).""", ollama_exe)
    exe = ollama_exe()
    if ollama_models() is None:
        # no CREATE_NO_WINDOW: it shares this window, so closing the window stops it too
        _started.append(subprocess.Popen([exe, "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL))
        for _ in range(30):
            if ollama_models() is not None:
                break
            time.sleep(1)
        else:
            raise SetupError("Ollama is installed but did not start. Open Ollama from the Start menu,\n"
                             "   wait a few seconds, then start Word Quest again.")
    for name in MODELS:
        if name not in ollama_models():
            say(f"\n Downloading the AI helper's model {name} ({size(FILES[name]['bytes'])}; {FILES[name]['for'].split(': ')[-1]}).\n"
                " Ollama shows the progress, checks the file itself, and carries on if it was stopped.")
            if subprocess.run([exe, "pull", name]).returncode:
                raise SetupError(f"Ollama could not download {name}. Check the internet and free disk space,\n"
                                 "   then start Word Quest again: it carries on from where it stopped.")


# ---------- this computer ----------

def hardware():
    class Memory(ctypes.Structure):
        _fields_ = [("size", ctypes.c_ulong), ("load", ctypes.c_ulong), ("total", ctypes.c_ulonglong)] + \
                   [(n, ctypes.c_ulonglong) for n in "abcdef"]
    mem = Memory(size=ctypes.sizeof(Memory))
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(mem))
    gpu, vram = "", 0
    try:    # nvidia-smi comes with every NVIDIA driver; other makes of card are not detected (see README)
        out = subprocess.run(["nvidia-smi", "--query-gpu=memory.total,name", "--format=csv,noheader,nounits"],
                             capture_output=True, text=True, timeout=20, creationflags=NO_WINDOW).stdout
        vram, gpu = max((int(m), n.strip()) for m, n in (line.split(",", 1) for line in out.splitlines() if "," in line))
    except (OSError, ValueError, subprocess.SubprocessError):
        pass
    return {"windows": "11" if sys.getwindowsversion().build >= 22000 else "10", "ram_gb": round(mem.total / 2**30),
            "gpu": gpu, "vram_mb": vram, "free_gb": shutil.disk_usage(ROOT).free / 1e9}


def full_ok(hw):
    return hw["vram_mb"] >= FULL_VRAM_MB


def choose_level(hw, asked_for):
    """Say what this computer can run and return "basic" or "full"."""
    ai = sum(FILES[i]["bytes"] for i in MODELS) + (0 if ollama_exe() else FILES["ollama"]["bytes"])
    say(f" This computer: Windows {hw['windows']}, {hw['ram_gb']} GB memory, {hw['free_gb']:.0f} GB free disk space,")
    say(f"   graphics card: {hw['gpu'] + ' (' + str(round(hw['vram_mb'] / 1024)) + ' GB)' if hw['gpu'] else 'no NVIDIA card found'}")
    say()
    if not full_ok(hw) and not asked_for:
        say(" Word Quest will run in BASIC mode here. Your family gets:")
        say(BASIC_GETS)
        return "basic"
    say(" BASIC mode (works on any PC):")
    say(BASIC_GETS)
    say(f" FULL mode (extra download: about {size(ai)}):")
    say(FULL_GETS)
    if not full_ok(hw):
        say("   WARNING: Full mode needs an NVIDIA graphics card with 6 GB or more, which\n"
            "   was not found here. Without one the AI takes minutes to mark each answer.")
    else:
        say("   This computer's graphics card is big enough for Full mode.")
    say(" You can change this later with \"Change Setup\". If unsure, choose Basic.")
    return "full" if press(" Press 1 for Basic or 2 for Full: ", "12", "1") == "2" else "basic"


# ---------- start the game ----------

def port_owner(port):
    """None: free. "wordquest": the game is already running there. "other": another program has it."""
    try:
        socket.create_connection(("127.0.0.1", port), timeout=1).close()
    except OSError:
        return None
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=5) as r:
            return "wordquest" if r.headers.get("X-Version") else "other"
    except (OSError, http.client.HTTPException):
        return "other"


def play():
    first = int(os.environ.get("WORDQUEST_PORT") or 8000)
    for port in range(first, first + 10):
        owner = port_owner(port)
        if owner == "wordquest":
            say(f" Word Quest is already running. Opening it: http://localhost:{port}")
            if not os.environ.get("WORDQUEST_NO_BROWSER"):
                webbrowser.open(f"http://localhost:{port}")
            return 0
        if owner is None:
            break
    else:
        raise SetupError(f"Other programs are using the addresses Word Quest needs ({first} to {first + 9}).\n"
                         "   Restart the computer and start Word Quest again.")
    db = DATA / "wordquest.db"
    say(f" {'Your save file' if db.exists() else 'Making a new, empty save file'}: {db}")
    say("""
 ======================================================================
  Word Quest is starting. It opens in your web browser in a moment.
  KEEP THIS WINDOW OPEN while your child plays.
  To stop the game, close this window. To play again, double-click
  "Start Word Quest".
 ======================================================================
""")
    tmp = DATA / "tmp"   # the voice leaves a copy of itself in the temp folder every run: keep that here, emptied each start
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True, exist_ok=True)
    game = subprocess.Popen([str(PY), str(ROOT / "server.py")], stderr=subprocess.PIPE, text=True, errors="replace",
                            env=dict(os.environ, WORDQUEST_PORT=str(port), WORDQUEST_DATA=str(DATA), TEMP=str(tmp), TMP=str(tmp)))
    with open(DATA / "wordquest.log", "a", encoding="utf-8") as log:
        for line in game.stderr:   # anything that goes wrong is shown here and kept in the log the README points to
            sys.stderr.write(line)
            log.write(line)
            log.flush()
    if game.wait():
        raise SetupError("The game stopped because of an error (shown above, and saved in\n"
                         f"   {DATA / 'wordquest.log'}).\n"
                         "   Start Word Quest again. If it keeps happening, see 'Something went wrong'\n"
                         "   in the README.")
    return 0


def main(args):
    sys.stdout.reconfigure(errors="replace")   # a folder name this window cannot show must not stop the game
    say("\n ===== Word Quest =====\n")
    if sys.platform != "win32" or not PY.exists():
        raise SetupError('Please start Word Quest by double-clicking "Start Word Quest.bat" on a Windows PC.\n'
                         "   (Developers on other systems: see DEVELOPERS.md.)")
    if "onedrive" in str(ROOT).lower():
        say(" Note: this folder is inside OneDrive, so OneDrive will upload the game's\n"
            "   downloads and your child's save file to your Microsoft account. To keep\n"
            "   everything on this PC only, move the folder (for example to C:\\WordQuest).\n")
    mode = TOOLS / "mode.txt"   # the grown-up's choice, kept with the downloads: deleting the child's data does not ask again
    level = "basic" if "--basic" in args else "full" if "--full" in args else None if "--setup" in args else \
        mode.read_text().strip() if mode.exists() else None
    if level not in ("basic", "full"):
        level = choose_level(hardware(), "--setup" in args)
        say()
    mode.write_text(level)      # saved before any download, so a download that is stopped does not ask again either
    setup_vc_runtime()
    setup_basic()
    ready, problem = [], ""
    if level == "full":
        try:
            setup_ai()
        except SetupError as e:
            problem = str(e)
        have = ollama_models() or {}
        ready = [m for m in MODELS if m in have]   # whatever did get ready is used
        for m in ready:
            if have[m] != FILES[m]["sha256"]:
                say(f" Note: Ollama's copy of {m} is a different build ({have[m][:12]}) from the one\n"
                    f"   Word Quest was tested with ({FILES[m]['sha256'][:12]}). It should still work.")
        if len(ready) < len(MODELS):
            say(f"""
 IMPORTANT: the AI helper is not fully ready, so for now Word Quest runs
 without {'the handwritten journal' if ready[:1] == MODELS[:1] else 'the lessons an AI marks (the Basic mode list above)'}.
   {problem or 'A model is missing from Ollama.'}
 Everything else works. Word Quest tries again each time you start it.""")
    setup = {"level": level, "grader": MODELS[0] in ready, "journal": len(ready) == len(MODELS)}
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "setup.json").write_text(json.dumps(setup), encoding="utf-8")
    say(f" Ready: {'FULL' if setup['journal'] else 'FULL (no journal yet)' if setup['grader'] else 'BASIC'} mode.")
    return 0 if "--no-start" in args else play()


if __name__ == "__main__":
    try:
        code = main(sys.argv[1:])
    except SetupError as e:
        say(f"\n WORD QUEST DID NOT START\n   {e}\n")
        code = 1
    except KeyboardInterrupt:
        code = 0
    finally:
        for proc in _started:
            proc.terminate()
    if code:
        say(" (This window can be closed.)")
    sys.exit(code)
