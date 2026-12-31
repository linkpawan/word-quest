# Fill the Blank content pass: Kindergarten to Grade 7

**Who did this.** All of the editing and all of the reading described here was done by AI (Claude agents working
from written instructions): one AI editor for each grade, and separate AI readers. "Independent reader" below
means a separate AI reader, not a person. **No teacher has reviewed any of it.** Nothing was tried with children,
and the new questions were not played in the running game or heard in its voice. After the last round of
editing, a separate AI reader for each grade read every rewritten sentence (step 8).

This file is the summary. The full change lists, one per grade, show every old and new sentence and the reason
for each change:
[kindergarten.md](kindergarten.md), [grade_1.md](grade_1.md), [grade_2.md](grade_2.md), [grade_3.md](grade_3.md),
[grade_4.md](grade_4.md), [grade_5.md](grade_5.md), [grade_6.md](grade_6.md), [grade_7.md](grade_7.md).
Each list is a history in the order the work was done, and ends with its corrections, which are the state of that
grade now.

## Why

A reviewer found that in Fill the Blank questions the wrong options were often the same kind of word as the
answer, so more than one option fitted and a child was marked wrong for a right answer. The example was
"I wear a _____ raincoat in the rain", which offered yellow, blue, green and happy and marked blue wrong. That
one sentence was fixed earlier (commit `c418646`, which also added `check_blanks.py`). This pass is the full read
of every Fill the Blank question in all eight grades.

The lesson files do not store these questions. `vocab_items` in `server.py` takes one of a word's example
sentences (never the first, which is the word card), blanks the word, and draws the three wrong options by chance
from every other word of the same kind (noun, verb, adjective) in the whole grade. When a kind has fewer than
three other words, the wrong options come from every word in the grade. So the wrong options could not be chosen
in the lesson files. The only thing a content pass can change is the sentence, and a sentence is sound only if no
other word the game can offer with it also fits.

That was the rule while the pass was done. It was changed afterwards (step 7 below): near words are no longer
offered together, and a kind with fewer than three other words now gives all it has first.

## What was done

1. **Round 1.** An editor for each grade read every Fill the Blank question against every word the game can offer
   with it, rewrote the sentence where a second word fitted, and wrote the change list.
2. **First independent read.** A separate reader read all the questions of the grade again and listed faults.
3. **Round 2.** The editor judged each point on its own, fixed what was accepted, and added a "Second round"
   section to the change list. Nearly every point was accepted.
4. **Second independent read.** A reader read each grade's questions again after round 2 and listed 67 points.
   That list is kept as a record at the end of this file.
5. **Corrections.** The first version of this summary named three problems with rounds 1 and 2: they had changed
   stored content the pass was not asked to change, their sentences were much longer than the originals, and the
   second readers still found questions where a second option can be defended. An editor for each grade then put
   back what should not have been changed, shortened the sentences, and fixed the readers' points where wording
   could. The next section gives the result. No independent reader has read it.
6. **Checks.** The four project checks and a comparison with `main` were run on the finished files (results near
   the end).
7. **After the pass: a change to the game.** `vocab_items` in `server.py` was changed to close faults that no
   wording could. Each lesson file now has a list `too_close` of pairs of near words that are never offered
   together, and a word with fewer than three others of its kind is now offered all of them. Two stored wrong
   options were changed as well. "Faults still open" and "What rewording cannot fix" describe the files after
   this step. "The corrections", the tables of counts and the record at the end describe the files as step 6 left
   them, except where they say otherwise. No independent reader has read the lists of pairs.
8. **Final independent read.** A separate reader for each grade then read every quiz sentence that differs from
   `main` (670 in all) against the rule as step 7 left it, and rated each fault "clear" or "arguable". They found
   15 clear faults (K 1, G1 2, G2 4, G3 2, G4 1, G5 0, G6 2, G7 3). Two editors checked each fault and its
   replacement and applied all 15. They also listed 61 arguable points and one general note, which were not
   applied. Each grade's change list ends with a "Final read" section giving the old and new sentences and the
   arguable points. Both length limits still hold, and the four project checks pass. The tables of counts below
   were not redone after this step, so 15 sentences are newer than those tables show.

"`main`" below means the lesson files before this pass (commit `e7a235d`). "After round 2" means the files as
steps 1 to 4 left them (commit `3e65aa3`).

## The corrections

### 1. Stored content put back

The pass was meant to change quiz sentences only: not the words taught, their meanings, their kinds, the
word-card sentences, or any other stored question or explanation. Rounds 1 and 2 had changed 20 such values.
18 are back as they were on `main`. 2 are kept on purpose, because what `main` had marked a right answer wrong.

| Grade | What rounds 1 and 2 had changed | Now |
|---|---|---|
| Grade 7 | The taught word "alleviate" was replaced by "evaluate" (word, meaning and word card). | Put back, 3 values. Its three quiz sentences were not put back, because mitigate fits each of the originals; they are rewritten around alleviate. |
| Grade 3 | The word card for "glance". | Put back, 1 value: "Take a quick glance at the clock." |
| Kindergarten | 12 stored explanations were given quotation marks. | Put back, 12 values. |
| Kindergarten | 3 wrong options in two stored backup questions in All About Me. | 2 put back: "see it" in "My ___ is big." and "wave" in "My ___ is fun." 1 kept: in "My ___ is big." (answer: house) the wrong option "jump" stays replaced by "sing", because "My jump is big." is correct English and `main` marked it wrong. |
| Grade 5 | 1 wrong option in a stored preposition question. | Kept: in "The plane flew ___ the clouds." (answer: above) the wrong option "into the" stays replaced by "during". On `main` it read "flew into the the clouds", and a child who read past the doubled word chose a correct sentence and was marked wrong. |
| Grades 1, 2, 4 and 6 | Nothing outside the quiz sentences. | Nothing to put back. |

A script compared every stored value of the eight lesson files with `main`. 672 values differ: 670 quiz sentences
and the 2 wrong options kept above. Nothing else differs, and `git diff main` shows the same 672 lines.

That was the count when the pass ended. After step 7 the same script counts 670 quiz sentences, 4 wrong options
(the 2 above, and "wave" and "near", which were changed after all: see "Closed after the pass") and the 46 words
of the eight `too_close` lists.

### 2. Shorter sentences

The same sentences are read aloud in Say It Out Loud and typed from hearing in Write What You Hear, so a long one
is too hard for a child to say or to write from memory. Two limits were set for each grade, both taken from its
sentences on `main`: no sentence longer than the longest one there, and an average within two words of the average
there. Words are counted by splitting a sentence at its spaces.

| Grade | Average on `main` | Average after round 2 | Average now | Longest on `main` | Longest after round 2 | Longest now |
|---|---|---|---|---|---|---|
| Kindergarten | 7.08 | 8.54 | 7.74 | 10 | 10 | 10 |
| Grade 1 | 7.45 | 10.50 | 8.41 | 11 | 16 | 11 |
| Grade 2 | 8.94 | 13.23 | 10.60 | 14 | 17 | 14 |
| Grade 3 | 10.40 | 15.43 | 11.97 | 15 | 28 | 14 |
| Grade 4 | 10.86 | 15.66 | 12.37 | 16 | 30 | 16 |
| Grade 5 | 10.92 | 16.00 | 12.43 | 17 | 30 | 16 |
| Grade 6 | 11.80 | 16.40 | 13.43 | 18 | 30 | 18 |
| Grade 7 | 12.15 | 19.02 | 13.89 | 17 | 35 | 17 |

Both limits hold in every grade. The averages are still above `main`, by 0.66 words in Kindergarten and by 0.96 to
1.74 words in the other grades. The corrections rewrote 547 sentences: 540 are shorter than they were, 1 is the
same length, and 6 are one to four words longer because they fix a reader's point.

The wrong options still cannot be chosen in the lesson files, so a short sentence has to keep to one answer by
its wording. The editors used one clue where there were two, a frame only the answer takes ("too _____ to",
"compromise on" a middle point), a result only the answer explains, or the near word named in the sentence ("An
iceberg is massive, but the ocean is vast"). Each change list gives the reason for every sentence.

### 3. The second readers' 67 points

| Grade | Points reported | Fixed | Left |
|---|---|---|---|
| Kindergarten | 2 | 2 | 0 |
| Grade 1 | 7 | 6 | 1 |
| Grade 2 | 6 | 5 | 1 |
| Grade 3 | 13 | 9 | 4 |
| Grade 4 | 7 | 6 | 1 |
| Grade 5 | 5 | 4 | 1 |
| Grade 6 | 10 | 9 | 1 |
| Grade 7 | 17 | 16 | 1 |
| All | 67 | 57 | 10 |

"Fixed" is each editor's own judgement; no reader has checked it. In Grade 7, 15 points were fixed by rewriting
and 1 no longer applies (it was about an "evaluate" sentence, which went with the word). The point left in
Grade 4 is part fixed. The 10 points left, with 4 more that the corrections opened again or that an editor
flags, are listed under "Faults still open": 6 are open, and 8 were closed after the pass by step 7.

### 4. Also fixed: sentences the dictation check could not mark fairly

Found during the corrections. `read_score` in `server.py`, which marks Say It Out Loud and Write What You Hear,
keeps a quotation mark as part of the word and knows figures only up to 12. A sentence with a quoted word or a
larger figure therefore took marks from a perfect answer. The sentences of this kind that rounds 1 and 2 had
written were rewritten (Grades 3, 5, 6 and 7). No quiz sentence holds a figure now. Two sentences that are as on
`main` still quote a word; they are listed below.

## Questions changed in each grade

Counted by script, by comparing each quiz sentence with `main` and with the files after round 2.

| Grade | Fill the Blank questions | Differed from `main` after round 2 | Rewritten in the corrections | Differ from `main` now | As on `main` now |
|---|---|---|---|---|---|
| Kindergarten | 123 | 93 | 39 | 94 | 29 |
| Grade 1 | 120 | 85 | 67 | 84 | 36 |
| Grade 2 | 126 | 103 | 86 | 103 | 23 |
| Grade 3 | 120 | 87 | 79 | 89 | 31 |
| Grade 4 | 120 | 73 | 67 | 74 | 46 |
| Grade 5 | 120 | 71 | 70 | 72 | 48 |
| Grade 6 | 120 | 68 | 61 | 71 | 49 |
| Grade 7 | 120 | 81 | 78 | 83 | 37 |
| All | 969 | 661 | 547 | 670 | 299 |

## The checker's counts

`python check_blanks.py` lists the questions "to review first".

| Grade | On `main` | After round 2 | Now |
|---|---|---|---|
| Kindergarten | 105 of 123 | 67 of 123 | 86 of 123 |
| Grade 1 | 85 of 120 | 29 of 120 | 54 of 120 |
| Grade 2 | 31 of 126 | 6 of 126 | 11 of 126 |
| Grade 3 | 11 of 120 | 1 of 120 | 1 of 120 |
| Grade 4 | 4 of 120 | 2 of 120 | 2 of 120 |
| Grade 5 | 3 of 120 | 1 of 120 | 1 of 120 |
| Grade 6 | 3 of 120 | 1 of 120 | 1 of 120 |
| Grade 7 | 1 of 120 | 1 of 120 | 1 of 120 |
| All | 243 of 969 | 108 of 969 | 157 of 969 |

These numbers are not a measure of the pass. The checker cannot judge meaning. It lists a question when the
word's own lesson has two or more other words of its kind and the sentence has three or fewer other meaningful
words, so it rewards long sentences. That is why the count rose from 108 to 157 when the corrections made the
sentences shorter, nearly all of it in Kindergarten and Grade 1, where a sentence of six to eight words has few
words to count. The game also draws wrong options from the whole grade, not the lesson. The second number the
checker prints (questions "with rivals") is the same as on `main` in every grade, because no word changed its
kind.

## Faults still open

The editors reported 14 entries as open after the corrections. The change to the game after the pass (step 7)
closed 8 of them, which are listed under "Closed after the pass" below; 6 are open. In every entry, open or
closed, the keyed answer is correct English. **This list was written before the final read (step 8). No independent reader has read the
lists of pairs.** After each of the two earlier rounds a separate reader found faults the editor had missed, so
this list is likely to be short of the truth.

| Grade | Open now | A second answer can be defended | Other (wording, teaching, form) | Closed after the pass |
|---|---|---|---|---|
| Kindergarten | 1 | 0 | 1 | 1 |
| Grade 1 | 0 | 0 | 0 | 1 (9 questions) |
| Grade 2 | 1 | 0 | 1 | 0 |
| Grade 3 | 4 | 0 | 4 | 0 |
| Grade 4 | 0 | 0 | 0 | 1 (3 questions) |
| Grade 5 | 0 | 0 | 0 | 1 (a stored question outside the 120) |
| Grade 6 | 0 | 0 | 0 | 1 (9 questions) |
| Grade 7 | 0 | 0 | 0 | 3 (9 questions) |
| All | 6 | 0 | 6 | 8 |

### Kindergarten

- **ball, a reader's side note, not a second answer.** "A _____ is a round toy that bounces." is also used by
  Meaning Match, where the sentence states the meaning it asks for. Left as it is.

### Grade 2

- **sparkling, a wording point; no other word fits.** "I cleaned my room until the window was _____." Cleaning a
  room does not end when the window sparkles. Left, because it is the sentence on `main` and the corrections
  changed original sentences only where a second answer can be defended. The reader's wording is in grade_2.md
  for the owner to take: "I wiped the dirty window until it was sparkling in the sun."

### Grade 3

None of the four is a second answer.

- **vanish and gather: the meaning shown does not match, 3 questions.** "The snowman will _____ when the warm
  spring sun comes out." (vanish is taught as "to disappear suddenly"; a snowman melts over days.) "Please _____
  close together on the carpet for story time." and "Dark clouds began to _____ into one big grey blanket over the
  lake." (gather is taught as "to bring things together in one place"; both use the sense "to come together".)
  The snowman sentence is as on `main`, and both gather sentences on `main` used that sense too, so the pass did
  not bring it in. A fix means dropping those scenes or widening the two meanings on the word cards, and meanings
  were outside the pass.
- **glance and sturdy: the blank is the first word, so the options show without a capital, 2 questions.**
  "_____ at your work before you hand it in." and "_____ hiking boots protect your feet on rocky trails." Both are
  as on `main`. The glance sentence also tells a child that a quick look at their work is enough, and it is the
  one Grade 3 question `check_blanks.py` lists.
- **explain: all three questions have the frame "_____ to [someone] why", and none shows "how".** A child can
  answer from the pattern. "How" was tried and dropped during the pass, because "describe how beavers build dams"
  is good English, so a "how" sentence let describe in. Describe and explain are now a `too_close` pair, so
  describe is no longer offered with explain and a "how" sentence can be written. None has been written.
- **sort: "trash" leans American.** "We _____ our garbage into recycling, compost and trash." As on `main`. The
  reader's wording is ready if the owner wants it: "We _____ our waste into recycling, compost and garbage."

### Closed after the pass

These 8 entries were open when the pass ended. Step 7 closed them: six by the change to `vocab_items` described
under "What rewording cannot fix", and the two stored questions by a one-word edit each. The quiz sentences are
as the corrections left them.

- **Kindergarten, a stored backup question in All About Me.** "My ___ is fun." (answer: teddy) offered "wave", and
  "My wave is fun." is weak but correct English. The option is now "eat", which cannot fit.
- **Grade 1, up, down and fast: the game rule, 9 questions.** These are the only three adverbs in Grade 1, so
  the game drew their wrong options from all 39 other words, and most screens could be answered by grammar alone.
  Each of the three now always offers the other two, with one word of another kind to make three. So up is on
  every down screen and down on every up screen, and the opposite is what the lesson teaches. What is left: the
  third wrong option is still another kind of word, the same two adverbs show every time, and slow, the opposite
  of fast, is tagged an adjective, so a fast screen shows it only by chance.
- **Grade 4, examine and observe, 3 questions.** "Mom will _____ my scraped knee for bits of gravel before she
  cleans it.", "Before the bike trip, Dad will _____ each tire for tiny holes." and "The librarian will _____ each
  returned book for torn pages." Observe was a thin case in all three. The two words are now a `too_close` pair
  and are never offered together.
- **Grade 5, a stored backup question in Prepositions and Commas, outside the 120.** "Which preposition tells
  WHEN? 'My birthday is ___ July.'" offered "near", which is used for time ("near Christmas"), while the
  explanation says the others tell where. The option is now "beside", so the explanation is true of every option.
- **Grade 6, the nine noun questions (compassion, consensus, phenomenon).** Grade 6 has only 3 nouns, so their
  wrong options came from all 39 other words and were nearly always adjectives and verbs. Each noun now always
  offers the other two nouns, with one word of another kind to make three. The same holds for the three Grade 5
  nouns (data, hypothesis, category). What is left is the same as in Grade 1; more nouns in these two grades
  would give variety.
- **Grade 7, substantial and significant, 2 questions.** "Mateo asked for a thin slice of pie, but Grandma cut him
  a _____ one." and "The junk mail was worthless, but the pile was _____: it filled two garbage bags."
  "Significant" in its everyday sense of "sizeable" could be defended. Now a `too_close` pair.
- **Grade 7, alleviate and mitigate, 6 questions.** One verb was offered as a wrong option for the other in about
  27 plays in 100, and dictionaries give "alleviate" as a meaning of mitigate. Now a `too_close` pair, so that
  never happens. The six sentences still split the two by what is eased (an ache, a sore throat and an itch;
  the harm or damage from a fall, from wind and from a flood).
- **Grade 7, contradict and discredit, the reader's "weak" rating, 1 question.** "The two signs _____ each other:
  one says the rink is open, the other says closed." Now a `too_close` pair.

### Also true of the files now

- Each change list has its own list of thinner cases that its editor flags ("Still open", "Still weak" or "Still
  close" in its corrections). They are not repeated here, and they are the first place for a reader to look.
  The change lists were not edited after step 7. Where one says that a pair can still be offered together, or
  that the fix is outside the pass, check the pair against the `too_close` table below.
- The two sentences that quoted a word (ambiguous in Grade 6, propaganda in Grade 7) were reworded in the final
  read, so the dictation check no longer counts quotation marks against a child.
- The form point about glance and sturdy holds for two more sentences that are as on `main`, found by script:
  "_____ for the class picture!" (smile, Grade 1) and "_____ students ask lots of questions on a field trip to the
  museum." (inquisitive, Grade 4).

## What rewording cannot fix

The editors and the readers arrived at the same three changes outside the lesson sentences. None was made during
the pass, because `server.py` and the word lists were outside it. The first two were made afterwards (step 7).
The third was not.

- **Pairs never to offer together. Done.** Some words in the same grade overlap in real use, so no sentence
  closes them for certain. Each lesson file now has a list `too_close` of such pairs at the top, and `vocab_items`
  never offers one word of a pair as a wrong option for the other. This holds in Fill the Blank and in Meaning
  Match, where the wrong options are the meanings of the same three words. `validate_content.py` checks that both
  words of a pair are taught in that grade and that every word is left with at least three possible wrong
  options, and `check_blanks.py` no longer counts a pair as rivals (its counts did not change).

  | Grade | `too_close` |
  |---|---|
  | Kindergarten | ball / toy |
  | Grade 1 | home / nest |
  | Grade 2 | chilly / frosty, damp / soggy, rocky / bumpy |
  | Grade 3 | den / burrow, timid / cautious, notice / discover, describe / explain |
  | Grade 4 | examine / observe, classify / organize, vast / massive, estimate / predict |
  | Grade 5 | cooperate / compromise, meticulous / precise |
  | Grade 6 | assert / emphasize, plausible / credible, diligent / methodical |
  | Grade 7 | alleviate / mitigate, substantial / significant, contradict / discredit, ubiquitous / prevalent, impartial / equitable |

  The 23 pairs come from this file and from the pairs the change lists name as close, weak or still open. A pair
  was listed only if the two words can stand in for each other in ordinary sentences, or if one is a kind of the
  other by the lesson's own meaning (a ball is "a round toy", a nest is "a home", a burrow is a den). An AI editor
  chose them; no independent reader and no teacher has reviewed the lists. Other pairs the change lists name were
  left out because the two words share sentences without meaning the same thing, so wording is what separates
  them: for example busy / noisy and toss / sprinkle (Grade 2), sort / gather (Grade 3), habitat / shelter and
  method / solution (Grade 4), thoughtful / responsible and determine / reveal (Grade 5), scrutinize / verify and
  deteriorate / dwindle (Grade 6), coherent / articulate and inclusive / equitable (Grade 7). To add one, add the
  pair to `too_close` in the grade's lesson file.

  The sentences were not changed when the pairs were listed. Several still name the near word ("An iceberg is
  massive, but the ocean is vast"). They are still sound, and no longer need the near word.
- **Kinds with too few words. Done, as far as the taught words allow.** When a word had fewer than three others
  of its kind, all three wrong options came from every word in the grade and could be ruled out by grammar: the
  adverbs up, down and fast in Grade 1, and the three nouns in each of Grade 5 and Grade 6 (9 questions in each
  case). `vocab_items` now offers the words of the same kind that exist first and fills the rest from the other
  words, so each of these nine words always shows the other two of its kind. The third wrong option is still
  another kind of word. Only more words of that kind would change that.
- **Stored wrong options. Not done.** With a stored list of wrong options for each sentence, the sentences could
  go back to their length on `main`.

Adding a word to a grade can still reopen questions that are sound today, because the new word joins the pool of
wrong options. If the new word is close to a taught word, add the pair to `too_close`.

## Not done

- No teacher has reviewed the questions, and nothing was tried with children.
- The points the final readers rated arguable were not applied; they are at the end of each change list.
- The 15 replacements from the final read were checked by the editor who applied them, not by a further reader.
- The 6 faults in "Faults still open" have not been fixed.
- The `too_close` lists have not been read by an independent reader, and the game was not played after step 7.
- The questions were not played in the running game or heard in its voice.
- Meaning Match, Spell It, Say It Out Loud and Write What You Hear use the same sentences. The corrections looked
  at their length, and at quoted words and figures for the dictation check, and at nothing else. No child has
  tried to say or type them. Some of the short clues are the word card's own wording, which makes those Meaning
  Match questions easier (noted in grade_6.md and grade_7.md), and some sentences hold words that are hard to
  spell from hearing (listed in kindergarten.md and grade_2.md).
- Facts in the new sentences come from general knowledge and were not looked up (grade_3.md and grade_4.md list
  the ones they used). The one a reader found wrong, the squirrels in Grade 3, is fixed.
- `server.py` was not changed during the pass. Step 7 changed `vocab_items` and the two lines that call it.

## Checks on the finished files

| Command | Result |
|---|---|
| `python validate_content.py` | OK: 8 file(s) valid |
| `python check_blanks.py` | the "Now" column above |
| `python test_starter.py` | all setup checks passed |
| `python test_game.py` | all checks passed (8 grade files); listening and speaking checks passed; the voice test was skipped because no local voice is installed on the machine that ran it |
| the script below | 670 quiz sentences and 2 other values differ from `main`; both length limits hold in every grade |

No test needed changing during the pass. Step 7 added tests to `test_game.py`: over 100 seeded draws of every
vocabulary lesson in every grade, the two words of a `too_close` pair are never offered together in Fill the
Blank or Meaning Match, a word with fewer than three others of its kind is always offered all of them, and every
other word is offered its own kind only. After step 7 the four commands give the same results as in the table,
and `test_game.py` also prints "wrong options ok (23 pairs never offered together, 9 words with too few of their
kind)". The script below now reports the 4 wrong options and the `too_close` words as "other values".

Scripts also checked that each quiz sentence holds its word exactly once, that no
sentence is used twice in a grade, that none holds a figure, and that every sentence quoted under "Faults still
open" is in the lesson files as quoted.

The comparison with `main` and the length table can be run again from the project folder:

```python
import json, subprocess
from pathlib import Path

def values(x, place=()):   # every stored value, with its place in the file
    if isinstance(x, (dict, list)):
        for k, v in (x.items() if isinstance(x, dict) else enumerate(x)):
            yield from values(v, place + (k,))
    else:
        yield place, x

def quiz(p):               # units, n, "words", n, 2, n: an example sentence of a word, but not its word card
    return len(p) == 6 and p[0] == "units" and p[2] == "words" and p[4] == 2 and p[5] >= 1

for f in sorted(Path("curriculum").glob("grade_*.json")):
    show = subprocess.run(["git", "show", f"main:curriculum/{f.name}"], capture_output=True, check=True)
    old, new = dict(values(json.loads(show.stdout.decode("utf-8")))), dict(values(json.loads(f.read_text(encoding="utf-8"))))
    differ = {p for p, _ in set(old.items()) ^ set(new.items())}
    a, b = ([len(d[p].split()) for p in d if quiz(p)] for d in (old, new))
    print(f"{f.stem}: {sum(map(quiz, differ))} quiz sentences and {len(differ) - sum(map(quiz, differ))} other values differ;"
          f" main {sum(a) / len(a):.2f} and {max(a)}, now {sum(b) / len(b):.2f} and {max(b)}")
    assert max(b) <= max(a) and abs(sum(b) / len(b) - sum(a) / len(a)) <= 2
```

## Record: what the second independent read reported

This is the list from the second independent read (step 4), kept as it was written before the corrections.
**It does not describe the lesson files now.** It quotes the questions as they stood after round 2. Most of those
sentences have since been rewritten, 57 of the 67 points are fixed, and Grade 7 teaches alleviate again, not
evaluate. The corrections at the end of each change list give the result point by point.

The points are given as the readers gave them, with each reader's own rating word; the ratings are not on one
scale across grades. "When X is drawn" means the fault shows only in the plays where the game happens to offer X.
One point can cover several questions.

| Grade | Points reported | A second answer can be defended | Other (wording, teaching, form, game rule) |
|---|---|---|---|
| Kindergarten | 2 | 2 | 0 |
| Grade 1 | 7 | 5 | 2 |
| Grade 2 | 6 | 4 | 2 |
| Grade 3 | 13 | 8 | 5 |
| Grade 4 | 7 | 6 | 1 |
| Grade 5 | 5 | 5 (one is a stored question outside the 120) | 0 |
| Grade 6 | 10 | 7 | 3 |
| Grade 7 | 17 | 12 | 5 |
| All | 67 | 49 | 18 |

### Kindergarten

All 123 questions were read, each against every other Kindergarten word of its kind (21 naming, 12 doing,
5 describing). No keyed answer is wrong and no question has a second answer as good as the keyed one.

| Rating | Lesson | Answer | Question | What is wrong | Reader's suggested fix |
|---|---|---|---|---|---|
| Minor | Doing Words | climb | We _____ the hill to go sledding. | When walk is drawn, a child can defend it: children do walk up a sledding hill, and only the missing "up" rules it out. The meaning shown after the answer, "to go up using your hands and feet", is not how anyone goes up a sledding hill, so it does not justify the marking. | A sentence where hands and feet are needed: "I _____ the ladder to get to my top bunk." |
| Minor | Family, Body and Food | sad | I make a _____ face when my tower falls down. | happy is offered in 3 plays out of 5, and many children build towers to watch them crash. Nothing in the sentence states the feeling; the other two sad questions each carry a clue. | Add a feeling clue such as crying, within the 10-word limit. |

Also noted, outside Fill the Blank: "A ball is a round toy that bounces." is used by Meaning Match too, where the
sentence now states the meaning it asks for. The 12 stored "Which word fits?" questions were read and none is
faulty.

### Grade 1

| Rating | Lesson | Answer | Question | What is wrong | Reader's suggested fix |
|---|---|---|---|---|---|
| Fault | Feelings and Friends | tired | Baby Noor rubs her eyes. She is _____ and needs a nap. | small still fits: "She is small and needs a nap" is true of a baby. small is on screen in about 27% of plays. Round 1 named this rival and the rewrite did not remove it. | "Baby Noor yawns and rubs her eyes. She feels _____ and needs a nap." |
| Fault | Feelings and Friends | proud | Our team won the game, and we were _____ of our hard work. | tired can be defended: a Grade 1 child reads "hard work" and thinks "tired", and only "of" against "from" separates the two. About 27% of plays. | "We were so _____ of our team for winning the game." |
| Fault, rare | Opposite Day | down | The baby bird looked _____ from the nest at the ground far below. | The wrong options come from all 39 other Grade 1 words, because there are too few adverbs. When scared is drawn (about 8% of plays), "The baby bird looked scared ..." reads well, and "the ground far below" makes it more convincing. | None given. |
| Fault in the game rule, 9 questions | Opposite Day | up, down, fast | I climbed _____ the ladder to get to the top of the slide. <br> The sun comes _____ in the morning. <br> The balloon floated slowly _____ to the ceiling. <br> We slid _____ the hill on a sled. <br> After we stand and sing, we sit _____ on the carpet. <br> The baby bird looked _____ from the nest at the ground far below. <br> The hockey puck slid so _____ across the ice that I could not see it. <br> My heart beats _____ when I run. <br> Dad drives slowly near the school, not _____. | A typical screen is "down / beaver / proud / share", which a child can answer by grammar alone. The opposite word, which is what this lesson teaches, is offered in about 8% of plays, so these nine questions do not test opposites. | No wording can fix this. `vocab_items` in `server.py` would have to draw from the word's own lesson when fewer than three words of its kind exist. |
| Weak, optional | Feelings and Friends | scared | On the first day of school, Ali felt _____ of the big kids. | "proud of the big kids" and "tired of the big kids" are good English, and nothing gives a reason for the feeling. scared is clearly the likeliest. | Add a consequence: "... and stayed close to his dad." |
| Weak, optional | Feelings and Friends | sorry | Tell your friend, "I am _____ you are sick," to show you care. | "to show you care" rules out angry but not scared (worried). sorry is the set phrase and clearly best. | None given; a judgement call. |
| Minor wording, optional | Words All Around (rain), Feelings and Friends (hug) | rain, hug | Plants need drops of _____ to grow. <br> I like to _____ my teddy bear in my arms at night. | Only the keyed answer fits, but the added clue reads stilted: "drops of" is there only as a cue, and "hug ... in my arms" says the same thing twice. | None given. |

### Grade 2

The wrong options are 3 of the other 26 adjectives, drawn by chance.

| Rating | Lesson | Answer | Question | What is wrong | Reader's suggested fix |
|---|---|---|---|---|---|
| Clear fault | Touch, Taste and Weather Words | smooth | One stone was bumpy, but the other was _____ and flat like glass. | When sparkling is drawn: "sparkling and flat like glass" is a sensible sentence. Glass is what a child knows as shiny, and the grade's own sparkling question says a window can be sparkling. "flat" already answers the contrast with "bumpy". | Drop "like glass": "One stone was bumpy, but the other was _____ and flat, with no bumps at all." |
| Minor | Around My Neighbourhood | rocky | The mountain path was so _____ that the goat's hooves clicked on stone at every step. | When quiet is drawn: the result is a sound, and "so quiet that you could hear every click" is a familiar pattern. Only "on stone" points to rocky. | Make the result something seen: "The mountain path was so _____ that there was no dirt or grass on it, only stones." |
| Minor | Around My Neighbourhood | friendly | Our new puppy is _____ to everyone it meets and never growls. | When quiet is drawn: "never growls" is about noise, and quiet is ruled out only by the preposition, which a Grade 2 English learner cannot be expected to use. | "Our new puppy is _____ to everyone it meets and wags its tail at them." |
| Minor (also listed as still open in grade_2.md) | Around My Neighbourhood | muddy | After soccer in the rain, my white socks were so _____ that they looked brown. | When soggy is drawn: "in the rain" invites the wet words, and soaked socks on a dirty field do look brown. | "My white socks were so _____ after soccer that dried dirt fell off them the next day." |
| Minor wording, no rival fits | Around My Neighbourhood | sparkling | I cleaned my room until the window was _____. | Slightly illogical: cleaning a room does not end when the window sparkles. | "I wiped the dirty window until it was _____ in the sun." |
| Minor lesson fit, no rival fits, 2 questions | Touch, Taste and Weather Words | gloomy | Liam felt _____ when his best friend moved away. <br> When I feel _____, a sunny song can cheer me up. | The lesson teaches gloomy as a weather or place word (its card is "The sky was gloomy and grey before the storm."), but two of the three questions are about feelings and none is about weather. Round 1 turned the only weather sentence into a feelings one. | Return one to the weather sense: "Dark clouds hid the sun and made the afternoon so _____ that we turned on the lamps." |

### Grade 3

All 120 questions were read against the whole pool (13 other adjectives, 15 other verbs, 9 other nouns). 18
questions have a remark: 8 with a second answer that can be defended, none of them clear-cut, and 10 minor.

| Rating | Lesson | Answer | Question | What is wrong | Reader's suggested fix |
|---|---|---|---|---|---|
| Moderate | Word Explorer: Part 2 | discover | Please do not tell me how the story ends. I want to keep reading and _____ it for myself. | When solve is drawn: "keep reading and solve it for myself" is what a child reading a mystery says, and the grade's own solve question is about mysteries in stories. | Name the object: "... and _____ the ending for myself." |
| Moderate | Word Explorer: Part 2 | exhausted | I was _____ after my swimming lesson and went to bed early. | When delighted is drawn: it is sound English. The only clue is "went to bed early", joined by "and", not "so". This sentence was not touched in either round. | "I was so _____ after my swimming lesson that I fell asleep before supper." |
| Moderate to weak | Thinking and Reading Words | clue | A slammed door in a story is not proof, but it is a _____ that the character may be angry. | When reason is drawn: the lesson's own meaning of reason ("why something happens, or why someone thinks something") lets a child defend it. | "... but it is a _____ that helps the reader guess how the character feels." |
| Weak | Thinking and Reading Words | recall | Think back to this morning and try to _____ where you last saw your mittens. | When describe (less so explain) is drawn: "try to describe where you last saw your mittens" is what a parent would say. | Add what only memory does: "... or have you forgotten?" |
| Weak | Thinking and Reading Words | solve | Detectives in stories follow clues to _____ a mystery and find out who did it. | When explain is drawn: "explain a mystery" is ordinary English, and the clause added in round 1 does not shut it out. | None given. |
| Weak | Thinking and Reading Words | describe | Use your five senses to _____ the apple: how does it look, smell and taste? | When notice or discover is drawn: "use your five senses" is about taking things in, and describing is done with words. It also says five senses and names three. | "Use words to _____ the apple to a partner: tell how it looks, smells and tastes." |
| Weak | Nature and Our World | steep | That sledding hill is too _____ for little kids: the sleds go almost straight down. | When swift is drawn: children do call a hill "too fast", and the clue describes the sleds, not the slope. | "...: it drops almost straight down." |
| Weak | Word Explorer: Part 1 | curious | I was so _____ about the strange tapping on my window that I got up to find out what it was. | When cautious is drawn: checking a strange noise is something a careful person does. The weakest of the eight. | None given. |
| Minor, fact | Word Explorer: Part 1 | gather | Squirrels _____ nuts from many trees into one hiding spot for the winter. | Untrue of the grey and black squirrels Ontario children see, which bury each nut in a different spot. "Into one hiding spot" was added in round 1 to keep scatter out. | Use chipmunks, or children gathering acorns into one pail. |
| Minor, meaning shown does not match | Word Explorer: Part 1 | vanish, gather | The snowman will _____ when the warm spring sun comes out. <br> Please _____ close together on the carpet for story time. <br> Dark clouds began to _____ over the lake and joined into one big grey blanket before the rain. | vanish is taught as "to disappear suddenly", and a snowman melts over days. gather is taught as "to bring things together in one place", and both gather sentences use the other sense, "to come together". | None given. |
| Minor, form | Word Explorer: Part 2 (glance), Nature and Our World (sturdy) | glance, sturdy | _____ at your work before you hand it in. <br> _____ hiking boots protect your feet on rocky trails. | The blank is the first word, so the options show in lower case where a capital belongs. This was fixed in Kindergarten and Grade 2. The glance sentence also tells a child that a quick look at their work is enough, and it is the one Grade 3 question `check_blanks.py` still lists. | None given. |
| Minor, teaching | Thinking and Reading Words | explain | My big sister had to _____ to me why I lost a turn in the board game. <br> Omar had to _____ to his mom why his boots were full of mud. <br> The park ranger will _____ to our class why beavers build dams. | No second answer fits, but all three have the frame "_____ to [someone] why", so a child can answer from the pattern, and none shows "how", the other half of the taught meaning. | None given. |
| Minor, Canadian wording | Thinking and Reading Words | sort | We _____ our garbage into recycling, compost and trash. | "trash" leans American, and garbage as the whole with trash as one part is muddled. | "We _____ our waste into recycling, compost and garbage." |

Known and left on purpose: the word "at" alone decides all three glance questions. Still open from the change
list: den and burrow overlap in Meaning Match.

### Grade 4

| Rating | Lesson | Answer | Question | What is wrong | Reader's suggested fix |
|---|---|---|---|---|---|
| Real, wording cannot settle it, 3 questions | Thinking Words | classify | Scientists _____ every rock on Earth into one of three types by the way it was formed. <br> Weather scientists _____ every cloud in the sky into one of ten main kinds by its shape and how high it floats. <br> We can _____ every animal into one of two big groups: animals with a backbone and animals without one. | When organize is drawn: "organize ... into groups" is ordinary English, and the lesson's own organize question ("Before you write, _____ your ideas into a plan.") teaches that frame. "classify ... as" would let identify in instead. | A classify / organize pair never offered together, in `vocab_items`. |
| Real, wording cannot settle it, 3 questions | Word Explorers | vast | The distance from Toronto to Vancouver is so _____ that the train trip takes about four days. <br> Outer space is so _____ and empty that a spaceship could fly for thousands of years without reaching another star. <br> At night in the north, the _____ sky spreads wide and open above us, full of stars. | When massive is drawn: in everyday English massive means huge, and the Power Words teaching panel itself says "'Massive' tells more than 'big'". | A vast / massive pair never offered together. Rewording has been tried twice. |
| Real, fixable by wording | Word Explorers | vast | Outer space is so _____ and empty that a spaceship could fly for thousands of years without reaching another star. | When harsh is drawn: "and empty" already explains the long flight, and "so harsh and empty" is true and natural. | Drop "and empty". |
| Real, fixable by wording | Word Explorers | observe | If you _____ the goalie from the bench during the game, you will see which side she guards. | When examine is drawn (card: "to look at something closely"), it fits. The other two observe questions were moved in round 2 to "observe X do something", which examine cannot take; this one was not. | "... _____ the goalie make her saves during the game ..." |
| Minor, fixable by wording | Wild Canada Words | migrate | Some caribou _____ hundreds of kilometres to find food. | When require is drawn (card: "to need"): "need hundreds of kilometres to find food" is sensible. The sentence has no clue about seasons, which is the point of the card. | "Each spring, some caribou _____ hundreds of kilometres north to find fresh food." |
| Thin, 3 questions | Power Words | examine | We turned the leaf over and used a magnifying glass to _____ both sides for tiny insect eggs. <br> Before the bike trip, Dad will kneel down and _____ each tire for tiny holes. <br> The librarian will _____ each returned book for torn pages before she puts it back on the shelf. | When observe is drawn: grade_4.md says "'observe ... for eggs' is not English", but "observe X for Y" is standard English, so only "closely" against "carefully" separates the two cards. The leaf sentence is the weakest. A teacher would still prefer examine. | An observe / examine pair never offered together. |
| Low, teaching | Thinking Words | select | With ten flavours at the ice cream shop, it took Zoe five minutes to _____ just one for her cone. | The lesson is about words that tests and teachers use to tell you what to do. The one quiz sentence that showed select as a test instruction was replaced, so all three (this one, the coach and captains, the peaches) are now everyday. The answers are not in doubt. | None given. |

### Grade 5

| Rating | Lesson | Answer | Question | What is wrong | Reader's suggested fix |
|---|---|---|---|---|---|
| Borderline, most worth fixing | Word Power: Getting Along | sincere | Grandpa's advice was _____; he told me what he honestly believed, not just what I wanted to hear. | When thoughtful or responsible is drawn (about 1 play in 6 each): "thoughtful advice" is ordinary English and the taught meaning of thoughtful supports it. | Turn the sentence on meant-it against said-for-show, as the other two sincere sentences do. |
| Borderline | Word Power: Getting Along | thoughtful | The coach was _____: she knew how sad it feels to sit on the bench all game, so she made sure every player got a turn. | When responsible is drawn: making sure every player gets a turn is what a responsible coach does. | Use "it was _____ of the coach to ..." with an act that is only about someone's feelings. |
| Borderline | Word Power: Getting Along | compromise | If you both want the swing for all of recess, _____: each of you gives up half the time and swings for the other half. | When cooperate is drawn: any adult would say and accept it; sharing a swing by turns is working together. | Never offer cooperate and compromise together (a code change), or rebuild the sentence so the blank is followed by "on" and the middle point. |
| Borderline, lower | Word Power: Describers | vivid | Jun told such a _____ story that we could almost smell the campfire. | When precise is drawn: from the taught meanings a child can argue that a story exact in every detail is the one that lets you smell the campfire. | "Jun mixed up a few facts, but his story was so _____ that ..." |
| Low, outside the 120 | Prepositions and Commas, a stored backup question | in | Which preposition tells WHEN? 'My birthday is ___ July.' (options: above, under, near, in) | "near" is used for time ("near Christmas"), so "near July" also tells when, and the explanation that the others tell where is not true of it. | Replace near with beside or behind. |

### Grade 6

All 120 questions were read against every word the game can offer with them; the reader reports the other 110
as sound.

| Rating | Lesson | Answer | Question | What is wrong | Reader's suggested fix |
|---|---|---|---|---|---|
| Moderate | Word Power: Making Your Case | objective | It is hard to be _____ about your own little brother's drawings. | The only clue is "own". eloquent and profound both make sensible sentences, and benevolent can be defended. Neither round changed this sentence. | "..., because you love him too much to see only the facts." |
| Moderate | Word Power: Big Hearts, Sharp Minds | inevitable | Growing up is _____, but you can still keep your sense of fun. | When profound is drawn (card: "very deep or serious; having a big effect"): the "but" contrast suits it at least as well. Nothing says growing up cannot be avoided. | "Nobody can stay a child forever: growing up is _____, but you can still keep your sense of fun." |
| Moderate | Word Power: Making Your Case | assert | Scientists cannot simply _____ that a new idea is true and expect everyone to believe them; they must test it. | When emphasize is drawn, it fits. The notes say round 2 replaced the assert sentences where emphasize was tempting, but only two were replaced. | "A scientist cannot simply stand up, _____ that her new idea is true without giving any proof, and expect everyone to believe her; she must test it." |
| Moderate | Word Power: Nature in Motion | accumulate | If you never tidy your room, dust and clutter will _____. | When deteriorate is drawn (card: "to slowly become worse"), it can be defended. The sentence ends at the blank with no clue about piling up. | "..., a little more each week, until there are piles in every corner." |
| Low to moderate | Word Power: Big Hearts, Sharp Minds | compassion | Reading stories about people whose lives are hard can help us feel _____ for them. | The wrong options come from all 39 other words, because Grade 6 has only 3 nouns. "feel sorry for them" shows that grammar does not shut out an adjective, and if benevolent is drawn its meaning is right for the sentence. | A frame only a noun can fill: "... can fill us with _____ for them." |
| Low | Word Power: Thinkers and Doers | plausible | Scientists do not trust a _____ explanation just because it could be true; they test it first. | When subjective or biased is drawn: both give a true, sensible sentence. plausible is clearly the best fit. | "An explanation can sound _____, as if it could easily be true, and still be wrong, so scientists test it before they trust it." |
| Low | Word Power: Making Your Case | assert | Mei did not shout or repeat herself to emphasize her point; she chose to _____ once, in a firm voice, that she had won the race. | The notes say the sentence "says outright that Mei did not emphasize". It does not, so emphasize can be defended, though clumsily. The sentence is also long, with three commas round the blank. | "Mei did not stress her words or repeat herself. She chose to _____ just once, in a calm, firm voice, that she had won the race." Or accept it; the risk is small. |
| Low, wording only | Word Power: Making Your Case | credible | The other stories about the goal were only plausible, but one witness had stood two steps away, so the referee found her _____ and trusted every word. | "The other stories" has nothing to refer to, and stories are compared with a person. One of the longest sentences in the grade. | "Several fans gave plausible accounts of the goal, but only one witness had stood two steps away, so the referee found her _____ and trusted every word." |
| Low, wording only | Word Power: Big Hearts, Sharp Minds | vigilant | Our goalie was _____, alert to the danger of a sudden shot every second of the game. | It reads as if a shot comes every second. | "Every second of the game, our goalie was _____, alert to the danger of a sudden shot." |
| Known and unchanged, 9 questions | Big Hearts, Sharp Minds; Making Your Case; Nature in Motion | compassion, consensus, phenomenon | All nine noun questions. | The wrong options come from all 39 other words, almost always adjectives and verbs, so these questions test the kind of word more than its meaning. Apart from the compassion sentence above, none has a second right answer. | More Grade 6 nouns, or a code change. Rewording cannot fix it. |

### Grade 7

All 120 questions were read against every word they can be offered with (19 other adjectives, 11 other verbs,
7 other nouns). 17 questions are listed (1 clear, 7 arguable, 5 weak, 4 wording only), and the "an" pattern
touches 10 more.

| Rating | Lesson | Answer | Question | What is wrong | Reader's suggested fix |
|---|---|---|---|---|---|
| Clear | Academic Words I | mitigate | An honest apology cannot undo unkind words, but it can _____ the harm they do to a friendship. | When acknowledge is drawn (3 draws in 11): "acknowledge the harm" is correct and arguably the more natural reading, because admitting the harm is what an honest apology does. grade_7.md says only mitigate fits the three mitigate sentences; that does not hold for this one. | Use a subject that cannot admit anything, such as sandbags and flood harm. |
| Arguable | Academic Words II | proponent | As a _____ of the new bike lane, Lena spoke at the council meeting. | When repercussion is drawn (3 draws in 7): the sentence is grammatical and makes sense. Nothing says Lena is in favour of the lane. | Say she spoke in favour of it. |
| Arguable | Words for Change and Community | prevalent | The survey did not ask how much worry about tests matters, only whether it is _____, and it is: about six in ten students feel it before most tests, though the rest hardly ever do. | When substantial is drawn (3 draws in 19): it can be defended in its amount sense. The sentence is also hard to read: 35 words with three turns. | None given. |
| Arguable | Words for Change and Community | equitable | Giving every class the same number of laptops would be simple, would favour nobody and would leave no class out, but it would not be _____: some classes have far more students who need one. | When pragmatic is drawn (3 draws in 19): a plan that leaves the classes with the most need short is not a practical one. Also 35 words long. | None given. |
| Arguable | Words for Change and Community | unanimous | Tonight our family's choice of pizza toppings was _____: all five of us voted for mushrooms. | When unprecedented is drawn: "Tonight" sets this evening against others, so "all five agreeing was a first" reads naturally. | Drop "Tonight" and say it often happens. |
| Arguable | Academic Words I | articulate | I used to struggle to find the right words, but writing a draft first helped me become more _____ about my feelings. | When coherent is drawn: "more coherent about my feelings" is ordinary English. No article guards this blank, as "an" does in the other two articulate sentences. | None given. |
| Arguable, already conceded in the change list, 2 questions | Academic Words I | substantial | The sticks the storm blew into our garden were small and worth nothing, but the pile they made was _____: it stood taller than the fence. <br> Mateo asked for only a thin slice of pie, but Grandma cut him a _____ one, nearly a quarter of the whole pie. | When significant is drawn: in everyday English it also means sizeable. The first sentence is also stiff. | Wording will not close this pair; it needs a never-offer-together list in `server.py`. |
| Weak | Words for Arguments and Evidence | compelling | Ahmed made a _____ case for adding a quiet room to the library; by the end, even the doubtful teachers were convinced. | When coherent is drawn: "a coherent case" is a common phrase and can convince doubters. | None given. |
| Weak | Academic Words II | justify | In math, you _____ each step by showing how you got the answer. | When corroborate is drawn: its card ends "to confirm", and "you confirm each step by showing how you got the answer" is sensible. This rests on the card's loose wording, not the word's real meaning. | None given. |
| Weak | Words for Arguments and Evidence | acknowledge | At the banquet, the coach paused to _____ that the season would have failed without the volunteers who ran the canteen. | When contend is drawn: by its card it fits. The sentence also uses acknowledge in its "thank publicly" sense, which the card does not state. | None given. |
| Weak | Words for Arguments and Evidence | rebuttal | When a classmate said the trip was too expensive, Dana's calm _____ showed that the cost had been overestimated. | When perspective is drawn (3 draws in 7): it reads as normal English. | None given. |
| Weak | Academic Words II | contradict | The two reports _____ each other: one says the pond is warming, and the other says it is cooling. | When discredit is drawn: two reports that say opposite things do weaken trust in each other. | None given. |
| Wording only | Words for Arguments and Evidence | reputable | We hired a _____ plumber, one whom her customers have trusted and praised for twenty years. | Stiff, and "her" arrives before the reader knows whom it means. | "a plumber whose customers have trusted and praised her for twenty years" |
| Wording only | Academic Words I | evaluate | After the fun fair, our class met to _____ it: we listed what had worked well, what had gone wrong and whether it was worth doing again. | You cannot "list whether". | "... and decided whether it was worth doing again." |
| Wording only | Academic Words II | contradict | Even when you are sure a speaker is wrong, it is polite to wait until she finishes before you _____ her by saying the opposite. | "contradict her by saying the opposite" says the same thing twice. | None given. |
| Wording only | Academic Words II | significant | Learning to skate backward took only an afternoon, but it was a _____ day for our new player, one she still talks about. | "it" has nothing to refer to. | "... but the day she managed it was a _____ one for our new player ..." |
| Pattern, weak, 10 questions | Academic Words I; Words for Arguments and Evidence; Words for Change and Community | articulate (2), impartial (2), equitable (2), inclusive (1), unprecedented (3) | Every question where "an" stands directly before the blank. | 13 of the 19 other adjectives need "a", so in about 3 draws in 10 all three wrong options are ungrammatical and the child can answer without knowing the word. Worst for unprecedented, where all three sentences have it. | None given. |
