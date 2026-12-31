# Word Quest

**A free English-learning game for children from Kindergarten to Grade 7. It runs entirely on your own Windows PC:
no account, no adverts, and nothing your child types or says ever leaves the computer.**

![A quick look at Word Quest: make a player, answer questions, earn coins, visit the shop, furnish the room](docs/demo.gif)

Your child plays short lessons in words, spelling, reading, grammar, listening and speaking, earns pretend coins, and
spends them on toys and pets for their own room. A clear voice reads to them, and a speech checker listens when they
read aloud.

## Why I built it

I built Word Quest for my own kids. They have used it for weeks, read-aloud lessons included, and I keep changing it from what I see when they play. This is the
version for other families: the same game, with a setup that asks before it downloads anything.

If your child tries it, please tell me in **Issues** what worked and what did not. Please leave out your child's name.

Made by Pawan Acharya, a product manager in Ontario, Canada.

![The home screen](docs/2-home.png)

## Quick start

It takes about 10 minutes, once. You need a Windows 10 or Windows 11 PC, and the internet for the first start only.

1. Click the green **Code** button at the top of this page, then **Download ZIP**.
2. Open your **Downloads** folder, right-click the ZIP file and choose **Extract All...**
3. In the folder that opens, double-click **Start Word Quest**. Windows may ask if you are sure:
   [what to click](#windows-warnings-you-may-see).
4. A black window lists what it will download (about 690 MB). Press **Y**. When it finishes, the game opens in your
   web browser.

Every step is explained in more detail under [Set it up](#set-it-up-about-10-minutes-once).

## What is in it

- **Ages:** about 4 to 13 (Kindergarten to Grade 7). A short warm-up check places each child at the right level.
- **Lessons:** 142 lesson units across eight grades, with more than 1,400 questions and 323 taught words.
- **Canadian English:** the lessons use Canadian spelling (colour, favourite, centre) and some Canadian references,
  such as Canadian coins. In spelling questions the American spelling of such a word is also marked right, with a
  note telling your child both spellings.
- **Free:** no cost, no account, no adverts, nothing to buy.
- **Private:** everything stays on your PC. Nothing your child types, says or scores is sent anywhere.
- **Tidy:** everything lives inside the Word Quest folder. Nothing is installed into Windows itself except the two
  items that need it: Ollama (Full mode only) and Microsoft's Visual C++ runtime (only if your PC does not have it).

## What you need

- A Windows 10 or Windows 11 PC or laptop. An ordinary one with 8 GB of memory or more is fine: the game uses about
  1.4 GB of memory while it runs. Macs, Chromebooks, tablets and phones cannot run it.
- About 2 GB of free disk space.
- An internet connection **for the first start only**. It downloads about 690 MB, roughly 4 minutes on a typical
  home connection. After that the game works with the internet switched off.
- A microphone, only for the read-aloud lessons. Most laptops have one built in.

Lessons are aligned to the strands of the Ontario (Canada) Language curriculum. **This project is not affiliated with
or endorsed by the Ontario Ministry of Education.** The lessons were written by the project's author with AI
assistance and **have not been reviewed by a certified teacher**.

---

## Set it up (about 10 minutes, once)

1. **Download.** On this page, click the green **Code** button, then **Download ZIP**. A file named like
   `word-quest-main.zip` lands in your **Downloads** folder.
2. **Unzip.** Open Downloads, **right-click** the ZIP file, choose **Extract All...**, then click **Extract**.
   A normal folder opens. (Do not just double-click the ZIP: the game cannot run from inside it.)
3. **Start.** Open the folder until you can see **Start Word Quest**, and **double-click** it.
   Windows may show a warning first: see [Windows warnings](#windows-warnings-you-may-see) just below.
4. **Say yes to the downloads.** A black window with white writing, titled **Word Quest**, opens. It lists each
   thing it needs, with its size, and asks before downloading anything: press the **Y** key (just the key, no Enter).
   - If your PC has a gaming graphics card, it asks one more question first: **Press 1 for Basic or 2 for Full**.
     Press **1** unless you want the extra AI-marked lessons, which are a much larger download of over 10 GB (see
     [Basic mode and Full mode](#basic-mode-and-full-mode)). It asks only once; to change your mind later,
     double-click **Change Setup**.
   - You can close the window at any time. Next time it carries on from where it stopped.
5. **Wait for the game.** When the downloads finish, the game opens in your web browser by itself.
   **Leave the black window open** while your child plays.
6. **Make your child's player.** Type their first name (or a nickname) and age, let them pick a buddy, and click
   **Let's go!**
7. **Play.** Your child clicks the big orange button. The first lesson is a short warm-up check that finds their level.
   If the browser asks to use the microphone, click **Allow**.

![Making a player](docs/1-new-player.png)

### Windows warnings you may see

These appear because the game comes from the internet and is not signed by a big company. They do not mean
something is wrong.

| What you see | Why | What to do |
|---|---|---|
| A small grey box titled **"Open File - Security Warning"**: "The publisher could not be verified. Are you sure you want to run this software?", Publisher: **Unknown Publisher**, Type: Windows Batch File | Windows marks every file that came from the internet, and Word Quest is not signed by a company. This is the box our Windows 11 test PC showed. | Click **Run**. (**Cancel** is safe too: nothing runs.) |
| On some PCs instead, a blue box: **"Windows protected your PC"** | The same reason, shown by Microsoft Defender SmartScreen. | Click **More info**, then **Run anyway**. |
| In the browser: **"localhost wants to use your microphone"** | The read-aloud lessons listen to your child. The sound stays on this PC. | Click **Allow**. If you click Block, those lessons can be skipped. |
| Only on some PCs: **"Do you want to allow this app to make changes to your device?"** naming **Microsoft Visual C++ ... Redistributable**, publisher **Microsoft Corporation** | Windows is missing a free Microsoft add-on that the voice and speech checker need. The black window tells you first. | Click **Yes**, tick **I agree**, click **Install**, then **Close**. |
| Full mode only: a window titled **"Setup - Ollama"** | Ollama is the free program that runs the AI helper. The black window tells you first. | Click **Install**. Close Ollama's own window if it opens afterwards. |

Word Quest never asks for a password, an email address or payment. It should not trigger a Windows Firewall question,
because it only talks to the PC it is running on; if one appears, you can click **Cancel**.

### What the first start looks like

On an ordinary laptop the black window says this (the first line describes your own PC):

```
 This computer: Windows 11, 16 GB memory, 47 GB free disk space,
   graphics card: no NVIDIA card found

 Word Quest will run in BASIC mode here. Your family gets:
   YES  Every lesson your child answers by tapping, typing or reading aloud:
        words, spelling, reading, grammar, listening stories and dictation.
   YES  A clear voice that reads to your child, and a speech checker that
        listens when they read aloud. Coins, shop, badges, parent report.
   NO   Lessons where your child writes or talks freely and an AI marks it
        (the "Use It", "Write" and "Talk About It" steps, the daily journal
        and the daily Think & Talk). These need a gaming graphics card.

 Still needed on this computer (downloaded once, from each project's official site):
   Voice: helper files             43 MB
   Voice: the voice itself        326 MB
   Voice: speaking styles          28 MB
   Speech checker: program          9 MB
   Speech checker: its ear        148 MB
   Sound converter                119 MB
   Total                          674 MB   (about 4 min on a 25 Mbit/s connection)
 Download now? Press Y for yes or N for no:
```

### How long it takes and how much space it uses

Measured on the test laptop (Intel Core i7-11800H, 16 GB memory, Windows 11) in Basic mode:

| | Measured |
|---|---|
| First start: download and unpack 686 MB | 20 seconds on a very fast connection (about 280 Mbit/s) |
| Disk space used after the first start | 0.8 GB (downloads 784 MB, game 7 MB) |
| Every later start, until the game answers | under 2 seconds, with no internet |
| The voice: first sentence, then later ones | 2.4 seconds, then under 1 second |
| Checking one read-aloud sentence: first, then later ones | 5 seconds, then 1.5 seconds |

Not measured, only calculated from the download size: about 4 minutes at 25 Mbit/s and about 10 minutes at
10 Mbit/s. Slower laptops will take longer to speak and to check speech.

Full mode, measured once on the same laptop (NVIDIA RTX 3060 graphics card, 6 GB) with invented answers, while
other programs were also using the graphics card:

| | Measured |
|---|---|
| First start, on a PC that already had Ollama and both AI models | 38 seconds on a very fast connection: the same downloads as Basic mode and nothing more |
| Marking one typed answer ("Use It", "Write") | 6 to 8 seconds; up to 27 seconds when the laptop was hot and had slowed itself down |
| Marking one spoken answer ("Talk About It"), listening included | 9 to 18 seconds |
| Marking the daily Think & Talk (a 20-second answer) | 30 seconds |
| Reading and marking one journal photo | 60 seconds |

Not measured: Full mode's own extra download of 12.8 GB (the Ollama installer and two AI models) and the time it
takes.

## Basic mode and Full mode

The starter looks at your PC and tells you which mode it can run. Most family laptops run **Basic mode**.

| | Basic mode | Full mode |
|---|---|---|
| Works on | Any 64-bit Windows 10 or 11 PC | A PC with an **NVIDIA graphics card with 6 GB or more** of its own memory (a "gaming" PC or laptop) |
| Download on first start | about 690 MB | about 13.5 GB (Basic plus 12.8 GB) |
| Free disk space to have | 2 GB | 20 GB |
| Word, spelling, reading, grammar and listening lessons | Yes | Yes |
| A clear voice reads to your child | Yes | Yes |
| Read-aloud lessons checked word by word | Yes | Yes |
| Coins, shop, room, badges, streaks, parent report | Yes | Yes |
| Writing and speaking marked by an AI helper on your PC ("Use It", "Write", "Talk About It") | No, these steps are left out | Yes |
| Daily handwritten journal (photo) and daily Think & Talk | No, hidden | Yes |

To switch later (for example after buying a new PC), double-click **Change Setup**. On a PC without a suitable
graphics card Full mode is possible but not sensible: the AI is expected to take minutes to mark each answer
(this has not been tried).

## Everyday use

- **Start it again:** double-click **Start Word Quest**. After the first time it needs no internet and opens in a few
  seconds. (Tip: to make a desktop shortcut, right-click **Start Word Quest** and choose **Send to > Desktop (create shortcut)**; on Windows 11 click **Show more options** first.)
- **Stop it:** close the black window. Closing only the browser tab leaves the game running.
- **Add another child:** in the game click **Switch** (bottom right), then fill in **New player**. Each child has their
  own level, coins and room.
- **See how your child is doing:** click **Me**, scroll down to **Report for parents and teachers**.
- **Settings for grown-ups** (question timer, less movement, easy-read letters) are on the **Me** page too.

![A question](docs/3-question.png)
![The shop](docs/4-shop.png)
![A child's own room](docs/5-room.png)
![The lesson map](docs/6-map.png)

## Your child's data

Everything Word Quest saves is in the **`data`** folder inside the Word Quest folder, and nowhere else:

| In `data` | What it is |
|---|---|
| `wordquest.db` | The save file: each player's name, age, progress, coins, and the answers they wrote or said |
| `recordings` | Full mode only: the last 10 recordings of the daily Think & Talk, kept so a grown-up can check a problem |
| `tts_cache` | Sound clips of lesson sentences made by the voice (nothing personal) |
| `wordquest.log`, `setup.json` | An error log, and which mode you chose |

- **Back it up:** stop the game, then copy the whole `data` folder to a USB stick or another folder.
- **Restore or move to another PC:** stop the game and copy your saved `data` folder back into the Word Quest folder.
- **Delete it:** stop the game and delete the `data` folder. The next start makes a new, empty one. There is no way
  yet to delete one child and keep the others.
- **OneDrive:** if you unzip Word Quest inside a folder that OneDrive backs up (often Desktop or Documents), OneDrive
  uploads the `data` folder to your Microsoft account. To keep it on this PC only, keep Word Quest somewhere else,
  for example `C:\WordQuest`. The starter warns you about this.

## Updating

1. Stop the game.
2. Download and unzip the new version, as in steps 1 and 2 above. You now have a new folder.
3. Move the **`data`** folder (your child's progress) and the **`tools`** folder (the downloads) from the old folder
   into the new one.
4. Double-click **Start Word Quest** in the new folder. If the new version needs anything new, it downloads only that.
5. When you are happy, delete the old folder.

## Removing everything

1. Stop the game and delete the Word Quest folder. That removes the game, its downloads and your child's data.
2. Full mode only: open **Settings > Apps > Installed apps**, find **Ollama** and choose **Uninstall**. Then delete
   the folder `C:\Users\you\.ollama` (replace `you` with your Windows user name) to free about 11 GB.
3. If the starter installed the Microsoft Visual C++ Redistributable, you can leave it: other programs use it.

## Something went wrong

The black window always says in plain words what happened and what to do. The most common cases:

| What you see | What to do |
|---|---|
| "It looks like this file was opened from inside the ZIP file" | Unzip first (step 2 above), then double-click **Start Word Quest** in the unzipped folder. |
| The window flashes and closes, or Windows says the app "can't run on your PC" | Use a 64-bit Windows 10 or 11 PC. Windows in S mode, Chromebooks, tablets and Macs cannot run it. |
| "Python could not be downloaded" or a download "stopped before it finished" | Check the internet and double-click **Start Word Quest** again: it carries on where it stopped. A school or work network may block downloads: use your home internet. |
| "There is not enough free disk space" | Free up space (Basic mode needs about 2 GB), then start again. |
| "Word Quest cannot save files in this folder" | Move the Word Quest folder somewhere you can save, for example a new folder `C:\WordQuest`, and start again. |
| The game does not open in the browser | Leave the black window open, open your browser yourself and type `localhost:8000` in the address bar. (If the black window names a different number, use that.) |
| No voice | Check the PC's volume. The voice takes a few seconds the first time it speaks. |
| "Please allow the microphone" | Click the padlock or microphone icon at the left of the browser's address bar and allow the microphone, or let your child tap **Skip**. Also check **Settings > Privacy & security > Microphone** in Windows. |
| "The game stopped because of an error" | Start it again. If it keeps happening, open `data\wordquest.log` and report what it says (see below). |
| Full mode: "The AI helper is not fully ready" | The game still runs without the AI lessons. Start it again to retry; make sure Ollama is running (llama icon near the clock). |
| Full mode: an answer or a journal photo is not marked ("Can't reach Ollama", "That took too long", "The grading owl got confused") | Press **Check** again: nothing is lost, and it often works the second time. If it keeps happening, open **Ollama** from the Start menu, wait a few seconds and try again. A game or another program that is using the graphics card makes the AI helper slow. |

### A checksum does not match

Every file the starter downloads has a "checksum", a fingerprint that proves it is exactly the file this version of
Word Quest was tested with. If a fingerprint is wrong, the starter deletes the file, uses nothing from it, and tells
you. Start again once: a download can be damaged on the way. If it fails a second time, do not work around it; the
file on the internet may have changed. Please report it (below) and wait for an updated Word Quest.

### Getting help

Open an issue on this GitHub page (the **Issues** tab) and say what the black window showed. Please do not include
your child's name or their save file.

## For parents: privacy and safety

- **Nothing leaves your PC.** The game, the voice, the speech checker and (in Full mode) the AI helper all run on
  your computer. After the first start it works with the internet switched off. There are no accounts, no adverts and
  no tracking.
- **The first start downloads programs from the internet** (the list, with sizes, sources and licences, is in
  [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md)). Each one comes from its official publisher and is checked
  against a known fingerprint before it is used.
- **Only this PC can open the game.** Other devices on your Wi-Fi cannot reach it or read your child's answers.
  Anyone who can use this PC can open the `data` folder, so treat it like any other family file.
- **The coins are pretend.** Prices are shown as dollars and cents to teach saving; no real money is involved
  anywhere.
- **Full mode: an AI marks free writing and talks.** It can be wrong, in both directions: in our own run it twice
  told a child to start a sentence with a capital letter when the sentence already had one. Treat its scores as a
  guide and read the parent report with your own judgement. If an answer sounds as if a child may be unsafe or very
  unhappy, the game does not score it, shows the child a kind message telling them to talk to a grown-up they trust,
  and flags it at the top of the parent report. That check is automatic and can miss things or raise false alarms.
  It is not a substitute for you.
- **You can change the safety message.** It ends by naming Kids Help Phone, a Canadian helpline, as an example. If
  you live elsewhere, put in your own country's child helpline: double-click the file
  **`safety-message.txt`** in the Word Quest folder (it opens in Notepad), change the words, save, and start Word
  Quest again. When you update Word Quest, copy this file into the new folder too.
- **It is a study aid, not a school.** The lessons have not been reviewed by a certified teacher. Sit with younger
  children for the first few sessions, and tell us if you spot a mistake.

## How it was made

Word Quest was made by its author working with [Claude Code](https://claude.com/claude-code), an AI coding agent:
the lessons, the setup program, the tests and this guide. What was checked, and what was not:

- **Automatic checks.** `test_game.py`, `test_starter.py` and `validate_content.py` check the game's rules, the
  setup program and every lesson file. They run in seconds; see [DEVELOPERS.md](DEVELOPERS.md).
- **A first-time parent's walkthrough.** An AI reviewer that had never seen the project followed this guide from a
  fresh download on Windows 11, as a parent would. The ten problems it hit were fixed.
- **The lesson sentences.** All 670 Fill the Blank sentences were rewritten and then re-read by a separate AI reader;
  the record is in [docs/content-pass/](docs/content-pass/README.md).
- **Used by children at home.** The author's own kids have used the game for weeks, and read aloud to it with a
  microphone.
- **Not checked.** No certified teacher has reviewed the lessons. This public version has not been run on
  Windows 10 or on a PC without Microsoft's Visual C++ runtime. The automatic tests of its read-aloud check used
  computer-made speech. Full mode was run once from a fresh copy with its real
  AI models, on a PC that already had Ollama and both models (setup, every AI-marked step, the daily Think & Talk
  and one journal page, using invented answers, computer-made speech and a page drawn in a handwriting-style
  font), so the Ollama installer step, the 12.8 GB download, and a photo of real handwriting have not been tried
  in this public version. If something is wrong, please open an issue.

## Credits and licences

- The program code and the lesson content are under the [MIT licence](LICENSE), copyright linkpawan.
- The lesson content in `curriculum/` was written by the project's author with AI assistance and is original to this
  project. It is aligned to the Ontario (Canada) Language curriculum, but this project is not affiliated with or
  endorsed by the Ontario Ministry of Education, and the content has not been reviewed by a certified teacher. See
  [curriculum/NOTICE.md](curriculum/NOTICE.md).
- Shop and buddy pictures in `assets/3d/` are Microsoft Fluent Emoji (MIT licence:
  [assets/LICENSE-fluentui-emoji.txt](assets/LICENSE-fluentui-emoji.txt)).
- Programs and models the starter downloads have their own licences: [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
- Developers: see [DEVELOPERS.md](DEVELOPERS.md).
- The Fill the Blank questions were reworked by AI editors and readers, not by a teacher: what changed, and the
  faults still open, are in [docs/content-pass/](docs/content-pass/README.md).
