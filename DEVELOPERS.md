# Developer notes

Parents: you do not need this page. See [README.md](README.md).

## Layout

| File | What it is |
|---|---|
| `Start Word Quest.bat` | Windows entry point. Fetches a private copy of Python into `tools\python` (pinned, SHA-256 checked with Windows' own `curl`, `certutil` and `tar`), then runs `starter.py`. `Change Setup.bat` runs it with `--setup`. |
| `starter.py` | Setup logic, standard library only: hardware check, pinned downloads with resume and checksum, Ollama set-up for Full mode, remembers the chosen mode in `tools/mode.txt`, writes `data/setup.json`, starts `server.py` with its temp folder set to `data/tmp` and its errors copied to `data/wordquest.log`. |
| `safety-message.txt` | What a child sees when an answer sounds worrying; parents may edit it. `server.py` reads it at start. |
| `check_blanks.py` | Lists the Fill the Blank questions most likely to have more than one fitting option (a rough reading list for a content pass; it does not judge meaning). |
| `downloads.json` | Every download: address, size, SHA-256, licence. The single source of truth for the starter, the tests and `THIRD-PARTY-NOTICES.md`. |
| `server.py`, `index.html` | The game: a standard-library HTTP server on 127.0.0.1 and one page. |
| `curriculum/` | Lesson content (JSON), written by the project's author with AI assistance, MIT licence: see `curriculum/NOTICE.md`. Not reviewed by a certified teacher. |
| `data/` (git-ignored) | Created on first run: `wordquest.db` (SQLite), `setup.json`, `recordings/`, `tts_cache/`, `wordquest.log`, `tmp/` (emptied at each start). |
| `tools/` (git-ignored) | Everything the starter downloads. Safe to delete; it is fetched again. |

## Which feature needs which local service

| Feature | Needs | Without it |
|---|---|---|
| Tap/type lessons, shop, report | Python only | - |
| Voice (`/api/tts`) | `kokoro-onnx` + `soundfile` packages, `tools/voices/kokoro-v1.0.onnx`, `voices-v1.0.bin` (CPU). Piper (`piper` package + `tools/voices/en_US-amy-medium.onnx`) is an optional backup the starter does not fetch. | The page falls back to the browser's own voice (in some browsers that is an online voice). |
| Read-aloud checking ("Say It Out Loud", dictation retry) | `tools/ffmpeg/ffmpeg.exe` (or `ffmpeg` on PATH), `tools/whisper/Release/whisper-server.exe`, `tools/whisper/models/ggml-base.en.bin` (CPU build) | "The speech checker isn't installed on this computer."; the child can Skip. |
| "Use It", "Write", "Talk About It" steps, daily Think & Talk | Ollama with `qwen2.5:7b` (`"grader": true` in `data/setup.json`) | Steps are left off the path and the cards are hidden (`unit_steps`, `plan` in `server.py`). |
| Daily handwritten journal | Ollama with `qwen2.5vl:7b` (`"journal": true`) | Card hidden. |

`data/setup.json` keys read by `server.py`: `grader`, `journal`, `whisper_model` (file name in
`tools/whisper/models`; put a bigger ggml model there and name it here for better accuracy). With no
`setup.json` the server assumes Ollama is present (the original behaviour).

Full mode is offered when `nvidia-smi` reports 6000 MiB or more. Other makes of graphics card are not detected;
`Change Setup.bat` lets anyone choose Full anyway.

## Running from source

```
python server.py            # needs only Python 3.11+; opens http://localhost:8000
python test_game.py         # game logic, Ollama and the speech checker stubbed out
python validate_content.py  # curriculum checks
python test_starter.py      # setup logic: pretend download site, pretend installers, never contacts Ollama
python check_blanks.py      # Fill the Blank questions to review, per grade (--list shows them)
```

Environment variables: `WORDQUEST_DATA` (data folder), `WORDQUEST_PORT` (default 8000; the starter moves up to the
next free one), `WORDQUEST_NO_BROWSER=1` (do not open a browser). Starter options: `--basic`, `--full`, `--setup`
(ask again), `--no-start` (set up only). The starter's downloads are Windows-only and only run under the private
Python in `tools\python`; on other systems install `kokoro-onnx`, `soundfile`, ffmpeg and whisper.cpp yourself and
point the paths at the top of `server.py` at them.

## How downloads are kept safe to re-run

- A file is downloaded to `name.part` with an HTTP `Range` request, so a stopped download carries on. It is renamed
  to its real name only after its size and SHA-256 match `downloads.json`; a mismatch deletes it.
- Archives are unpacked into `folder.tmp` and renamed when complete, so a folder with its real name is always whole.
  The voice packages are plain wheels unpacked into `tools\python\Lib\site-packages` (none of them has a `.data`
  directory; check that when changing versions), then import-tested before the rename.
- The 13 MB Python download in the `.bat` is the one exception: it restarts rather than resumes.
- Ollama models are pulled by `ollama pull` (which verifies and resumes by itself). The starter compares the model
  digest from `/api/tags` with the pinned one and prints a note if it differs; it does not block.
- An Ollama that is already installed is used as it is, whatever its version.

## Changing a pinned version

Edit `downloads.json` (address, bytes, sha256, licence) and the matching row in `THIRD-PARTY-NOTICES.md`; for
Python also the three `set` lines at the top of `Start Word Quest.bat`. `python test_starter.py` fails if they
disagree. Then run the starter once in a scratch copy on a machine with a normal internet connection.

## Assumptions to check when publishing

The README was written before the repository was public. It assumes, in these places only:

| Assumption | Where it is used |
|---|---|
| The repository is named `word-quest` and its default branch is `main` | README, "Set it up" step 1: the ZIP is called `word-quest-main.zip` |
| GitHub Issues are enabled | README, "Getting help" and "For parents"; `curriculum/NOTICE.md` ("please open an issue") |
| The ZIP is GitHub's own "Download ZIP" of the default branch (no release assets) | README, "Set it up" step 1 and "Updating" |

## Known gaps

- No per-child delete.
- The child-safety message names a Canadian helpline as its example; other countries edit `safety-message.txt`
  (README, "For parents").
- Full mode was run end to end once, on a PC that already had Ollama 0.40.8 and both models: the starter's Ollama
  installer step and its `ollama pull` have not been run for real. A journal page was a drawn image, not a photo.
- The mode question's "extra download" counts both models even when Ollama already has them.
- `ollama()` in `server.py` says "Can't reach Ollama" for any HTTP error Ollama answers with, not only when it is
  not running (seen once, on a journal photo, while Ollama was up and two other programs were using the model).
- Not yet run on: a PC without the Microsoft Visual C++ runtime, Windows 10, a PC with under 16 GB of memory, or
  Windows on ARM. The game was run from folders with accented and non-Latin names, but the `.bat`'s own Python
  download was not tried from one.
