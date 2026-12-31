# Grade 5: Fill the Blank content pass

Grade 5 has 120 Fill the Blank questions (40 words, 3 quiz sentences each). As the file stands now, 72 of them differ from `main` and 48 are as they were. This list has three parts, in the order the work was done: round 1 below (65 questions changed), "Second round" (71 changed in all), and "Corrections" at the end, which shortened the sentences again and fixed four faults that a second reader found. Where the parts disagree, Corrections is current: 69 of the 71 questions that the first two parts changed have since been reworded again, so most of their "New question" and "Question now" entries are no longer in the file. Only `curriculum/grade_5.json` was edited: quiz sentences, and one wrong option in a stored preposition question (see "One stored question").

## How these questions are made (read this first)

A Fill the Blank question is not stored with its options. `vocab_items` in `server.py` takes one of a word's example sentences (never the first, which is the word card), blanks the word, and draws the three wrong options at random from **every other Grade 5 word of the same part of speech**: 19 adjectives and 18 verbs across all four Word Power lessons. So the wrong options cannot be chosen in this file, and "replace the rival options" was not possible here. The only thing this file controls is the sentence, and a sentence is sound only if none of the 18 other adjectives (or 17 other verbs) fits it. Every change below is a tightened or rewritten sentence.

The three nouns (data, hypothesis, category) are too few to supply three wrong options, so the game takes theirs from any word in the grade. Their 9 questions were sound and are unchanged, but they are easy: most of the wrong options are the wrong kind of word. More Grade 5 nouns, not rewording, would make them harder.

The keyed word, its meaning, its part of speech, the word-card sentence, the number of sentences per word and the order of words and lessons are unchanged. Meaning Match and Spell It use the same sentences, so they show the new wording too. Each sentence still contains its word exactly once.

## How a question was judged

A rival word counted as fitting when an adult would accept the sentence with that word in the blank as a normal, sensible sentence. Most of the old sentences that failed put an adjective in front of a noun ("a _____ neighbour", "the _____ coach") or a verb in front of a plain object, where many words of the same kind fit. The new sentences make the rest of the sentence depend on the word's meaning: "so _____ that ...", a contrast, a stated reason, or a pattern only that word takes ("convince someone that ...", "envious of", "loyal to"). The wrong options stay tempting because they are real Grade 5 words, often from the same lesson.

## Close pairs that wording can only partly separate

These pairs share a pool, so they can be offered together: meticulous / precise, abundant / immense, thoughtful / responsible, envious / frustrated, resilient / confident, determine / investigate, determine / reveal, convince / encourage, cooperate / compromise, and transform beside flourish, decompose or evaporate (transform is the general word for a change). The sentences now turn on the difference the word cards state, but loose everyday English can still let the second word through. A certain fix is in `vocab_items` (for example, a list of pairs never offered together); that is outside this pass.

## Left as they were, though close

- determine: "Can you _____ the meaning of the word from the clues around it?" Investigate and reveal are near, but neither is used with "from the clues".
- decompose (all three): transform can be argued for anything that changes, but the word cards teach it as "transform into ...", and none of these sentences says into what.
- abundant: "Fresh snow was _____, so we built three snow forts." Immense describes one very big thing, not how much snow there is.
- vivid: "Jun told such a _____ story that we could almost smell the campfire." Precise is about being exact, not about bringing a scene to life.
- encourage: "Warm sunshine and water _____ seeds to sprout." Convince is the tempting wrong option; seeds cannot be given reasons.
- confident: "We are _____ that our team can win the relay." `check_blanks.py` flags it for being short, but only confident takes "that ...".

## Changes

Questions are shown as the child sees them. The answer is the word in the first column.

### Word Power: Describers (15 of 24 changed)

| Word | Old question | New question | Why |
|---|---|---|---|
| meticulous | Dad is _____ about folding the laundry, so every towel is the same size. | Dad is so _____ about the laundry that he irons the pillowcases and sorts the socks by colour. | 'precise' fitted: towels that are all the same size are about exactness. Ironing pillowcases and sorting socks is fussing over small details, which only meticulous means. |
| meticulous | A _____ scientist writes down every measurement in her notebook. | The scientist did a _____ check of her notebook, reading every number twice to catch the tiniest mistake. | 'responsible scientist' and 'precise scientist' fitted. A check can be meticulous but not responsible or precise, and the clue is care over tiny details. |
| reluctant | The _____ puppy sat down and would not walk in the rain. | The puppy hates getting wet, so he was _____ to go out for his walk in the rain. | 'frustrated puppy' made a sensible sentence. 'hates getting wet, so he was _____ to go out' gives the reason, and only reluctant takes 'to go out'. |
| reluctant | Noor felt _____ to share her poem with the whole class. | Noor felt _____ to share her poem with the whole class because she was afraid they might laugh. | 'confident' fitted, with the opposite meaning. Being afraid rules it out. |
| abundant | Our school library has _____ books about space and planets. | Books about space and planets are _____ in our school library, so every student in the class can borrow one. | 'immense books' and 'vivid books' fitted in front of the noun. One for every student is about how many there are, not how big or bright. |
| abundant | Fish were _____ in the clean river near the cottage. | Fish were so _____ in the clean river near the cottage that each of us caught three before lunch. | 'immense' (big fish) fitted. Everyone catching three points to number, not size. |
| resilient | Dandelions are _____ plants that grow back even after you pull them. | Dandelions are so _____ that each one grows back even after you pull it. | 'abundant plants' and 'vivid plants' fitted in front of the noun. 'so _____ that each one grows back' makes the word the reason. |
| resilient | Amira was _____ after she broke her arm, and she was back on her skates by spring. | Amira cried when she broke her arm, but she was _____: within a week she was smiling again and learning to write with her other hand. | 'frustrated after she broke her arm' fitted, and 'confident' suited getting back on skates. Crying, then smiling and carrying on, shows bouncing back. |
| resilient | A _____ town helps everyone rebuild after a big ice storm. | The town was so _____ that it was rebuilt and busy again only a month after the big ice storm. | 'thoughtful town' and 'responsible town' fitted 'helps everyone rebuild'. Recovering quickly after something hard is what resilient means. |
| tranquil | Grandma likes to read in a _____ corner of the library. | Grandma likes to read in a _____ corner of the library, far from the noisy front desk. | The word card gives vivid as 'very bright', so a bright corner for reading could be argued. 'far from the noisy front desk' points to quiet. |
| tranquil | Soft music helped the class feel _____ before the big test. | Soft music made the classroom feel _____ before the big test, with no talking and no tapping pencils. | 'confident before the big test' fitted. A room with no talking or tapping is calm, not confident. |
| vivid | I still have a _____ memory of my first day of kindergarten. | I forget the exact date of my first day of kindergarten, but my memory of it is so _____ that I can still smell the crayons. | 'precise memory' fitted. Forgetting the exact date rules out precise; smelling the crayons shows a clear, lively memory. |
| vivid | The mural on the school wall was painted in _____ blues and greens. | The mural on the school wall was painted in blues and greens so _____ that it seemed to glow from across the yard. | 'tranquil blues and greens' fitted. Colours that seem to glow are bright. |
| immense | Finishing the long race took an _____ amount of effort. | Finishing the long race took an _____ effort, and every runner crossed the line shaking and out of breath. | 'an abundant amount' fitted. One effort can be very great but not plentiful, and the worn-out runners show how great. |
| immense | Felix felt _____ relief when he found his lost dog. | Felix felt _____ relief, greater than he had ever felt before, when he found his lost dog. | 'sincere relief' fitted. 'greater than he had ever felt' makes it a matter of size. |

### Word Power: Action and Ideas (14 of 24 changed)

| Word | Old question | New question | Why |
|---|---|---|---|
| conceal | An octopus can change colour to _____ itself from hungry fish. | An octopus can change colour to _____ itself among the rocks, so hungry fish swim past without seeing it. | 'preserve itself from hungry fish' (keep safe) fitted. Fish swimming past without seeing it is hiding. |
| conceal | Don't _____ a mistake on your project; ask for help to fix it. | Don't _____ a mistake on your project by covering it with a sticker; show it to your teacher and ask for help. | 'Don't preserve', 'investigate' or 'adjust a mistake' all made sense. Covering it up, set against showing it, leaves only conceal; reveal is the tempting opposite. |
| feasible | The engineers said a bridge across the river was _____ but expensive. | The engineers said that building a bridge across the river was _____ but expensive. | 'immense', 'resilient' and 'brittle' can all describe a bridge. Building a bridge can only be feasible. |
| convince | Can you _____ your brother to share the last muffin? | Can you _____ your brother that it is fair to share the last muffin? | 'encourage your brother to share' fitted exactly. Only convince takes 'someone that ...', and it is about making him believe. |
| convince | It took three strong reasons to _____ the principal to start a chess club. | It took three strong reasons to _____ the principal that a chess club was a good idea. | 'encourage the principal to start' fitted. Only convince takes 'the principal that ...'. |
| investigate | Detectives _____ every clue to solve a mystery. | Detectives _____ a mystery by studying every clue and asking careful questions. | 'preserve every clue' and 'reveal every clue' fitted. Studying clues and asking questions is looking into a mystery. |
| investigate | Let's _____ which paper towel soaks up the most water. | Let's _____ these three paper towels to find out which one soaks up the most water. | 'determine which paper towel' fitted exactly, and 'reveal' nearly. You can investigate paper towels but not determine them; finding out comes after. |
| investigate | The park ranger came to _____ the strange tracks in the snow. | Nobody knew what had left the strange tracks in the snow, so the park ranger came to _____ them and solve the puzzle. | 'admire' and 'preserve the strange tracks' fitted. Nobody knowing what made them, and wanting to solve the puzzle, is the reason to look into them. |
| anticipate | Good chess players _____ their opponent's next move. | Good chess players _____ an attack and move their king to safety before it comes. | 'determine their opponent's next move' (work it out) fitted. An attack that has not come yet can only be expected. |
| anticipate | I did not _____ how steep the hiking trail would be. | I did not _____ such a steep hiking trail, so I was surprised and out of breath before the first bend. | 'determine', 'investigate' and 'reveal how steep' all fitted. Being surprised shows the steep trail was not expected. |
| cooperate | If we _____, we can tidy the classroom in five minutes. | If we _____ instead of each working alone, we can tidy the classroom in five minutes. | 'contribute' and 'compromise' fitted 'If we _____'. 'instead of each working alone' means working together. |
| cooperate | The twins had to _____ to set up the tent before dark. | Neither twin could set up the tent alone, so they had to _____: one held the poles while the other hammered in the pegs. | 'compromise' fitted (twins who disagree). One holding the poles while the other hammers is working together, with nothing given up. |
| reveal | Maya would not _____ the ending of the mystery book. | Maya would not _____ the ending of the mystery book, no matter how much we begged her to tell us. | 'would not conceal the ending' also made a sentence, with the opposite meaning. Begging her to tell us decides it. |
| reveal | The results _____ which plant grew the tallest in the sunny window. | The results _____ something our eyes had missed: the plant in the sunny window grew two centimetres taller than the others. | 'The results determine which plant' fitted. Showing something our eyes had missed is revealing. |

### Word Power: Think Like a Scientist (11 of 36 changed)

| Word | Old question | New question | Why |
|---|---|---|---|
| determine | The judges will _____ the winner after the last song. | The judges will _____ the winner by adding up the scores after the last song. | 'reveal the winner' fitted exactly. Adding up the scores is how judges decide a winner, not how they announce one. |
| determine | Doctors use X-rays to _____ if a bone is broken. | From the thin dark line on the X-ray, the doctor could _____ that the bone was cracked. | 'reveal if a bone is broken' and 'investigate if a bone is broken' fitted. Working it out from the line is finding out for sure, and investigate cannot take 'that ...'. |
| adjust | The coach had to _____ the lineup when two players were sick. | The coach had to _____ the lineup a little when two players were sick, moving one defender up to forward. | 'transform the lineup' fitted. 'a little' and moving one player show a small change, which is the difference between adjust and transform. |
| flourish | With lots of practice, her drawing skills began to _____. | Her drawing skills _____ when she practises every day and fade when she stops. | 'began to transform' fitted. Set against 'fade', the word must mean grow strongly. |
| flourish | Small towns can _____ when people support local shops. | Small towns can _____ for many years when people keep supporting local shops. | 'Small towns can transform' fitted. A town can flourish for many years; a complete change does not go on for years. |
| approximate | The map shows the _____ size of each lake. | This sketch map is not exact, so it shows only the _____ size of each lake. | 'precise size' and 'immense size' fitted. A map that is not exact can show only a rough size. |
| precise | The archer made a _____ shot right into the centre of the target. | The archer's aim was so _____ that her arrow hit a dot no bigger than a pea in the centre of the target. | 'confident shot' fitted. Hitting a dot no bigger than a pea is exactness. |
| precise | Please give _____ directions so we don't get lost. | Please give us the _____ address of the rink, not just the street name, so we don't get lost. | 'meticulous directions' fitted, and vivid ('very clear') could be argued. An address can be precise but not meticulous, and 'not just the street name' rules out approximate. |
| precise | Her drawing of the frog was so _____ that you could count its spots. | Her guess was 'about six centimetres', but the ruler gave the _____ length of the frog: 6.2 centimetres. | 'vivid' and 'meticulous' both describe a detailed drawing. A measured length, set against a guess, can only be precise. |
| preserve | Museums _____ old tools so we can learn about the past. | Museums _____ old tools in dry glass cases so that they do not rust or crumble. | 'reveal' (show) and 'investigate old tools' fitted. Dry cases that stop rust keep the tools safe from decay. |
| evaporate | My worries seemed to _____ when my friend smiled at me. | My worries seemed to _____ like morning mist when my friend smiled at me. | 'My worries seemed to transform' could be argued. Mist is water that vanishes into the air, which ties the sentence to the science meaning. |

### Word Power: Getting Along (25 of 36 changed)

| Word | Old question | New question | Why |
|---|---|---|---|
| thoughtful | A _____ neighbour shovelled our sidewalk after the snowstorm. | Our neighbour is so _____ that she noticed Dad's sore back after the snowstorm and shovelled our sidewalk for him. | 'responsible', 'loyal', 'humble' and even 'frustrated neighbour' fitted in front of the noun. Noticing Dad's sore back is thinking about what someone needs. |
| thoughtful | Thank you for the _____ card; it made my day. | Thank you for the card; it was _____ of you to remember that I was feeling lonely in the hospital. | 'sincere card' fitted, and vivid or immense can describe a card. Remembering that someone feels lonely is thinking about how they feel. |
| thoughtful | The _____ coach made sure every player got a turn. | The coach was _____: she knew how sad it feels to sit on the bench all game, so she made sure every player got a turn. | 'responsible coach' and 'meticulous coach' fitted. Knowing how sad the bench feels is thinking about feelings, not just doing the job. |
| sincere | His _____ smile showed he was really happy for me. | His smile was _____, not fake; he was really happy that I had won. | 'immense smile' and 'vivid smile' (bright) fitted. 'not fake' leaves only sincere. |
| sincere | The thank-you card was short but _____. | The thank-you card was short, but I knew it was _____ because Jo never writes anything she does not mean. | 'short but thoughtful', 'short but vivid' and 'short but precise' all fitted. Never writing what she does not mean is being sincere. |
| sincere | Grandpa's _____ advice helped me make a hard choice. | Grandpa's advice was _____; he told me what he honestly believed, not just what I wanted to hear. | 'thoughtful', 'responsible', 'humble' and 'confident advice' all fitted. Saying what he honestly believed is sincere. |
| frustrated | Feeling _____, Ana took a short break and then tried the math problem again. | Feeling _____ after three wrong answers, Ana took a short break to calm down and then tried the math problem again. | 'Feeling resilient' fitted trying again, and reluctant could be argued. Three wrong answers and needing to calm down show she was upset that it was not working. |
| confident | The _____ speaker looked at the audience and smiled. | The speaker was _____ about her speech because she had practised it twenty times and knew every word. | 'humble', 'sincere', 'thoughtful' and 'tranquil speaker' all fitted. Knowing every word after twenty practices is being sure of yourself. |
| envious | Try not to be _____ when a friend wins; cheer for them instead. | Try not to be _____ of a friend who wins; cheer for them instead. | 'frustrated when a friend wins' fitted. Only envious takes 'of a friend'. |
| envious | The _____ squirrel watched the blue jay eat the last seed. | The squirrel had plenty of seeds of its own, but it was still _____ and kept staring at the blue jay's bigger pile. | 'frustrated squirrel' fitted. Having plenty and still wanting the other pile is wanting what someone else has. |
| envious | Mila felt _____ when her brother got the bigger bedroom. | Mila felt _____ of her brother when he got the bigger bedroom. | 'felt frustrated when her brother got the bigger bedroom' fitted. Only envious takes 'of her brother'. |
| apologize | It takes courage to _____ when you know you were wrong. | It takes courage to _____ to a friend when you know you were wrong. | 'compromise' and 'adjust' fitted 'when you know you were wrong'. You apologize to a friend; you do not compromise or adjust to one. |
| compromise | If you both want the swing, _____ and share it for five minutes each. | If you both want the swing for all of recess, _____: each of you gives up half the time and swings for the other half. | 'cooperate and share it' fitted exactly. Each giving up half is what compromise means. |
| compromise | The class had to _____ on a field trip that everyone could enjoy. | Half the class wanted the zoo and half wanted the museum, so we had to _____ on a trip with a morning at each. | 'cooperate on a field trip' fitted. Two sides that want different things, and a trip with some of each, is a compromise. |
| compromise | Parents and kids sometimes _____ on bedtime during the summer. | In summer, kids ask for a late bedtime and parents want an early one, so they often _____ on a time in between. | 'cooperate on bedtime' could be argued. A time in between a late bedtime and an early one is meeting in the middle. |
| encourage | Good teachers _____ students to ask questions. | Good teachers _____ shy students with a smile and kind words whenever they raise their hands. | 'convince students to ask questions' fitted exactly. A smile and kind words give confidence, not reasons. |
| encourage | I always _____ my little brother when he is learning to skate. | I always _____ my little brother by shouting 'You can do it!' when he is learning to skate. | 'admire my little brother' fitted. Shouting 'You can do it!' is giving support. |
| loyal | A _____ friend keeps your secrets and sticks up for you. | A true friend stays _____ to you even when everyone else is laughing at you. | 'thoughtful', 'sincere' and 'responsible friend' all fitted. Only loyal takes 'stays _____ to you'. |
| loyal | _____ fans cheered for the team even when it lost. | When the team kept losing, some fans switched to cheering for other teams, but the _____ ones never stopped wearing its colours. | 'Resilient fans' and 'Abundant fans' fitted. Set against fans who switched teams, only loyal fits. |
| loyal | Ming has been a _____ member of the school choir for four years. | Ming has stayed _____ to the school choir for four years, even after her best friends left to join the band. | 'responsible', 'confident', 'humble' and even 'reluctant member' fitted. Staying with the choir after her friends left is loyal, and only loyal takes 'to the choir'. |
| humble | A _____ leader listens to everyone's ideas. | Our captain scores the most goals, but she is _____: she says the whole team earned every win. | 'thoughtful leader' and 'responsible leader' fitted listening to ideas. The top scorer giving the team the credit is not bragging. |
| humble | The famous author gave a _____ speech at our school assembly. | At our school assembly, the famous author was so _____ that she never mentioned her prizes and praised other writers instead. | 'thoughtful', 'sincere', 'vivid' and 'confident speech' all fitted. Never mentioning her prizes is humble. |
| humble | Be _____ when you win and kind when you lose. | Be _____ when you win: one trophy does not make you better than everyone else. | 'thoughtful' and 'responsible' fitted 'Be _____ when you win'. Not thinking you are better than everyone else is humble. |
| admire | Visitors _____ the paintings at the art gallery. | Visitors line up for hours to _____ the beautiful paintings at the art gallery. | 'investigate', 'preserve' and 'adjust the paintings' all made sentences. Lining up for hours to see beautiful paintings is enjoying looking at them. |
| responsible | A _____ dog owner always carries a bag on walks. | Mom trusts me to walk the dog alone because I am _____: I always bring a bag and keep him on his leash. | 'thoughtful dog owner' and 'meticulous dog owner' fitted. Being trusted to walk the dog alone is what responsible means. |

## Checks

- `python validate_content.py`: the Grade 5 file is valid.
- `python check_blanks.py`: Grade 5 now lists 1 of 120 to review first (3 before). That script counts clue words only; it cannot judge meaning.
- The 26 stored multiple-choice questions in other Grade 5 lessons that have a blank in the prompt (prepositions, tenses, conjunctions) were read and not changed; each has one fitting option.

## Second round (after an independent reading)

An independent reader read all 120 Fill the Blank questions against the whole pool of words they can be offered with, and remarked on 12 sentences in 11 points. Every point was accepted; none was turned down. 12 sentences were rewritten and one stored option was replaced. The keyed word, its meaning, its part of speech, the word-card sentence and the number of sentences per word are unchanged, as in the first round.

Where this section and the ones above disagree, this one is current:

- Counted against the last commit, 71 of the 120 questions now differ (Describers 17 of 24, Action and Ideas 14 of 24, Think Like a Scientist 13 of 36, Getting Along 27 of 36). The figures in the opening paragraph and in the headings above are from the first round.
- Three entries under "Left as they were, though close" no longer apply: determine, abundant and encourage. Those sentences are rewritten below.
- Six rows above show a "New question" that has been replaced again: both determine rows, the first meticulous row, the first immense row, confident, and the second compromise row.

### Sentences rewritten in this round

| Word | Question before this round | Question now | Why |
|---|---|---|---|
| frustrated | The _____ puppy could not reach the ball under the couch. | After ten tries the puppy still could not reach the ball under the couch, and he was so _____ that he barked at it. | Reader right: a bare adjective in front of a noun, so loyal, confident, resilient, tranquil, humble, envious, reluctant and immense all fitted. Ten failed tries are now the cause and barking the result, which only a feeling of things not working out explains. |
| encourage | Warm sunshine and water _____ seeds to sprout. | Without saying a word, Mom gave me a big hug to _____ me before the spelling bee, and I walked onto the stage feeling braver. | Reader right on both counts: 'convince seeds to sprout' fitted the same grammar, and the sentence used a sense (help something grow) that the word card does not teach, so the explanation and the Meaning Match question did not match it. The new sentence uses the taught sense. A hug with no words gives confidence, not reasons, so convince is out. |
| immense | An _____ crowd filled the arena for the championship game. | The arena is so _____ that twenty thousand fans can sit inside it for the championship game. | Reader right: 'abundant crowd' could be defended, and 'An' shut out most other words, so the question turned on a/an. One arena cannot be plentiful, holding twenty thousand fans is about size, and no article comes before the blank. |
| immense | Finishing the long race took an _____ effort, and every runner crossed the line shaking and out of breath. | The blue whale skeleton at the museum is so _____ that it stretches from one end of the hall to the other. | Reader right: 'an' left only four of the 19 adjectives grammatical, so the article gave the answer away. Without the article, 'sincere effort' and 'abundant effort' would have fitted, so the sentence was replaced. One skeleton cannot be plentiful, and reaching from end to end is size. The 'great' sense is still asked by the relief sentence. |
| approximate | Give an _____ answer first, then work out the exact one. | The answer 'about fifty' is only _____; count the marbles one by one to find the exact number. | Reader right: the same 'an' giveaway. The blank now follows 'only', so every other adjective is grammatical and meaning decides: 'about fifty' set against the exact number. |
| determine | Can you _____ the meaning of the word from the clues around it? | The clues around the new word helped me _____ that it meant 'very cold', so I did not need to look it up. | Reader right: investigate and reveal were kept out only by idiom. Investigate cannot take 'that ...', and not needing to look the word up is about finding out for yourself, not showing someone. |
| determine | The judges will _____ the winner by adding up the scores after the last song. | The judges will add up the scores to _____ the winner, but they will keep the name secret until the host opens the envelope. | Reader right: 'reveal the winner by adding up the scores' was still defensible. Judges who keep the name secret are not revealing it, and 'but' rules out conceal. |
| determine | From the thin dark line on the X-ray, the doctor could _____ that the bone was cracked. | Doctors _____ that a bone is cracked by spotting a thin dark line on the X-ray, and only then do they tell the patient. | Reader right: the doctor 'could reveal that the bone was cracked' by telling the patient. Telling the patient now comes afterwards ('only then'), so the blank is the finding out. Investigate cannot take 'that ...'. |
| meticulous | Dad is so _____ about the laundry that he irons the pillowcases and sorts the socks by colour. | On laundry day, Dad makes a _____ inspection of every shirt and sock, checking each pocket and even turning the socks inside out to look for stains. | Reader right: 'precise about' is normal English and sorting by colour is exactness; 'responsible about the laundry' could be argued. This is now the pattern of the other two meticulous sentences, which the reader passed: an inspection can be meticulous but not precise or responsible. 'even turning the socks inside out' rules out reluctant. |
| confident | The speaker was _____ about her speech because she had practised it twenty times and knew every word. | The speaker was far too excited to feel calm, but she was _____: she knew that she would remember every word and that the audience would love her speech. | Reader right: 'tranquil about her speech' (calm) and 'meticulous about her speech' (twenty practices, every word) could be defended. 'far too excited to feel calm' rules out tranquil, the practice count is gone so nothing points to meticulous, and knowing it will go well is being sure. |
| abundant | Fresh snow was _____, so we built three snow forts. | Acorns no bigger than marbles were so _____ under the oak tree that we filled a whole bucket in five minutes. | Reader right, and the first-round reason for leaving it was wrong: the game's own 'immense relief' sentence uses immense for a great amount, so 'immense snow' could not be ruled out. Acorns no bigger than marbles cannot be immense, and a bucket filled in five minutes is about how many there are. |
| compromise | Half the class wanted the zoo and half wanted the museum, so we had to _____ on a trip with a morning at each. | Half the class wanted the zoo and half wanted the museum, so we had to _____ on a trip with the morning at one and the afternoon at the other. | Reader right: a one-day trip does not have two mornings. Wording only; the answer was already the only fit. |

### One stored question (Prepositions and Commas)

The reader's closing note pointed at "Choose the best preposition: 'The plane flew ___ the clouds.'" Its options were above, into the, of, at. Read in the blank, "into the" gave "flew into the the clouds", and a child who read past the doubled word was choosing a sentence that is right ("flew into the clouds") and being marked wrong. The option is now **during**: a preposition that lesson teaches, and wrong for a reason the lesson gives (it tells when, not where). The answer (above), the explanation and the number of options are unchanged. No other stored question was changed.

### Still close after this round

- determine / reveal: in all three determine sentences a person does the finding out, and the telling is ruled out or comes later. They still rest on reveal meaning "show to someone".
- meticulous / precise: the three meticulous questions now share one shape, "a meticulous check / cleaning / inspection". Sound, but alike.
- confident: two of its three questions use "confident that", which only confident takes.
- The certain fix is still in `vocab_items` (pairs never offered together), outside this pass.

### Checks for this round

- `python validate_content.py`: OK, 8 files valid.
- `python check_blanks.py`: Grade 5 lists 1 of 120 to review first, the same sentence as before ("We are _____ that our team can win the relay."), which is sound.
- The script that applied the changes confirmed that each old sentence was present exactly once, that each new sentence holds its word exactly once, and that nothing else in the file changed. Against the last commit 72 lines differ: 71 sentences and the one option. Line endings were kept.
- Not done: the game was not run. Meaning Match and Spell It reuse these sentences; for the 12 rewritten ones the meaning shown after the answer matches the sense the sentence uses, and the others were not re-read.

## Corrections (after the second independent read)

Done by one AI editor (Claude) working from written instructions. No teacher and no independent reader has read the corrected sentences yet.

The first two rounds left three problems, listed in [README.md](README.md): some stored content was changed that the pass was not asked to change, the sentences grew much longer, and the second reader still found questions where a second option can be defended. The same sentences are read aloud in Say It Out Loud and typed from hearing in Write What You Hear, so a sentence of 25 or 30 words is too hard for a Grade 5 child to say or to write from memory. This section is what was done about each problem.

### 1. Stored content compared with `main`

A script compared the whole file with `main`. All 40 words, their meanings, their kinds, the 40 word-card sentences, the number of sentences for each word, and every other unit are the same as on `main`, with one exception. So nothing had to be put back.

The exception is the stored option described under "One stored question" above: in "Choose the best preposition: 'The plane flew ___ the clouds.'" the wrong option "into the" is now "during". It was kept, because the option on `main` was plainly wrong, for three reasons. The sentence already has "the" after the blank, so the option read "flew into the the clouds". A child who read past the doubled word was choosing "The plane flew into the clouds", which is correct English, and was marked wrong. And "into the" is not a preposition, which is what the question asks for.

### 2. Sentence length

Words in a quiz sentence (the 120 sentences the questions are made from, not the 40 word-card sentences), counted as the words between spaces:

| | Average | Longest | Sentences over 17 words |
|---|---|---|---|
| On `main` | 10.92 | 17 | 0 |
| Before the corrections | 16.00 | 30 | 47 |
| Now | 12.43 | 16 | 0 |

The two limits set for the corrections both hold: no sentence is longer than the longest on `main` (17 words), and the average is within two words of the average on `main` (12.92 at most).

70 sentences were changed. 69 are shorter: the 47 that were over 17 words, and 22 more that were trimmed to bring the average down. One is two words longer (the vivid story, a reader fault). The other 50 are as they were before the corrections: 48 are the sentences on `main`, and two envious sentences from round 1 were already short.

The wrong options still cannot be chosen in this file: `vocab_items` in `server.py` draws them by chance from the other 18 adjectives or 17 verbs, and `server.py` was not part of this work. So the long sentences were not shortened by choosing easier rivals. Each was cut back to one short clue of one of these kinds:

- a pattern only that word takes: "reluctant to", "confident of", "loyal to", "convince someone that", "determine that", "compromise on" with a middle point;
- "so _____ that" with one result that only the word explains;
- a short contrast: "not exact", "not fake", "but keep the name secret", "show it to your teacher instead".

Where a scene needed many words to leave one answer, the scene was replaced. Four questions have a new scene: vivid (a dream), confident (Leo and the trophy), compromise (three cookies, one, two) and loyal (a fan). Four sentences had words in quotation marks, and one of the four also had the number 6.2. Both are awkward to say aloud and to type from dictation, and both are gone.

### 3. The second reader's five points

| Reader's point | Decision | What was done |
|---|---|---|
| sincere: "Grandpa's advice was _____; he told me what he honestly believed, not just what I wanted to hear." Thoughtful or responsible advice also fits. | Fixed | "Grandpa had happy tears in his eyes, so I knew his praise was _____." The sentence turns on whether the words were truly meant. |
| thoughtful: "The coach was _____: she knew how sad it feels to sit on the bench all game, so she made sure every player got a turn." A responsible coach does that. | Fixed | "Our coach is so _____ that she cheers up any player who looks sad." The act is only about someone's feelings. |
| compromise: "If you both want the swing for all of recess, _____: each of you gives up half the time and swings for the other half." Cooperate also fits. | Fixed | "We both wanted ten minutes on the swing, so we had to _____ on five." The blank is followed by "on" and the middle point, as the reader suggested. The other two compromise questions were rebuilt the same way. |
| vivid: "Jun told such a _____ story that we could almost smell the campfire." Precise can be argued. | Fixed | "Jun's story was not exact but so _____ that we could almost smell the campfire." |
| Stored backup question, outside the 120: "Which preposition tells WHEN? 'My birthday is ___ July.'" with the options above, under, near, in. "near" can be used for time. | Left as it is on `main` | See below. |

The fifth point was left for two reasons. It is a stored question, not a Fill the Blank sentence, and the rule for these corrections was that stored content stays as it is on `main` unless it is plainly wrong. And it is not plainly wrong: "in" is the only natural answer, because nobody says "My birthday is near July" (people say "near the end of July" or "around July"), and the reader rated the point low. If it is to be fixed, the reader's change of one word would do it: replace "near" with "beside" or "behind". The explanation ("the others tell where") would then be true of every option.

### Every sentence changed in the corrections

Questions are shown as the child sees them. "Words" is the length of the whole sentence before and now.

#### Word Power: Describers (18 of 24 changed in the corrections)

| Word | Question before the corrections | Question now | Words | Why |
|---|---|---|---|---|
| meticulous | On laundry day, Dad makes a _____ inspection of every shirt and sock, checking each pocket and even turning the socks inside out to look for stains. | Dad gives the laundry a _____ inspection, even turning each sock inside out. | 27 to 13 | Cut to one clue. An inspection can be meticulous but not responsible or thoughtful, and 'even turning each sock inside out' is care over small details, which also rules out reluctant. |
| meticulous | The scientist did a _____ check of her notebook, reading every number twice to catch the tiniest mistake. | The scientist did a _____ check of her notebook, reading every number twice. | 18 to 13 | Dropped 'to catch the tiniest mistake'. Reading every number twice already shows the care. |
| reluctant | The puppy hates getting wet, so he was _____ to go out for his walk in the rain. | The puppy hates rain, so he was _____ to go outside. | 18 to 11 | Same reason and the same 'reluctant to' pattern in fewer words. |
| reluctant | Noor felt _____ to share her poem with the whole class because she was afraid they might laugh. | Afraid the class would laugh, Noor felt _____ to share her poem. | 18 to 12 | The fear now comes first. It still rules out confident. |
| abundant | Acorns no bigger than marbles were so _____ under the oak tree that we filled a whole bucket in five minutes. | Tiny acorns were so _____ that we filled a bucket in minutes. | 21 to 12 | 'Tiny' keeps immense out, and a bucket filled in minutes is about how many there are. |
| abundant | Books about space and planets are _____ in our school library, so every student in the class can borrow one. | Space books are _____ in our library, so every student can borrow one. | 20 to 13 | Same clue (one for every student) with a shorter subject. |
| abundant | Fish were so _____ in the clean river near the cottage that each of us caught three before lunch. | Fish were so _____ in the river that we each caught three. | 19 to 12 | Dropped the cottage and 'before lunch'. Each of us catching three still points to number, not size. |
| resilient | Dandelions are so _____ that each one grows back even after you pull it. | Dandelions are so _____ that they grow back even after you pull them. | 14 to 13 | 'each one ... it' is back to the plain 'they ... them'. 'so _____ that they grow back' still makes the word the reason, which abundant cannot be. |
| resilient | Amira cried when she broke her arm, but she was _____: within a week she was smiling again and learning to write with her other hand. | Amira was so _____ that she smiled again the day after breaking her arm. | 26 to 14 | One clause in place of three. Smiling again the day after a broken arm is bouncing back; confident and tranquil do not explain it. |
| resilient | The town was so _____ that it was rebuilt and busy again only a month after the big ice storm. | The town was so _____ that it was busy again days after the ice storm. | 20 to 15 | Dropped 'rebuilt and'. Busy again days after the storm is recovering quickly. |
| tranquil | Grandma likes to read in a _____ corner of the library, far from the noisy front desk. | Grandma reads in a _____ corner of the library, far from the noise. | 17 to 13 | 'far from the noise' still points to quiet, not bright. |
| tranquil | Soft music made the classroom feel _____ before the big test, with no talking and no tapping pencils. | Soft music made the classroom feel _____, with no talking or tapping. | 18 to 12 | Dropped 'before the big test', the words that had let confident in. No talking or tapping is calm. |
| vivid | Jun told such a _____ story that we could almost smell the campfire. | Jun's story was not exact but so _____ that we could almost smell the campfire. | 13 to 15 | **Reader fault, fixed.** Two words longer than before. 'not exact' rules out precise, the rival the reader named. |
| vivid | I forget the exact date of my first day of kindergarten, but my memory of it is so _____ that I can still smell the crayons. | My dream was so _____ that I woke up thinking it was real. | 26 to 13 | Replaced. The memory sentence spent 12 words on 'I forget the exact date' to keep precise out; without them 'a precise memory' fitted again. A dream cannot be exact or correct, and one that seems real is clear. |
| vivid | The mural on the school wall was painted in blues and greens so _____ that it seemed to glow from across the yard. | The mural's colours were so _____ that the wall seemed to glow. | 23 to 12 | Colours that make a wall seem to glow are bright, so tranquil is out. |
| immense | The blue whale skeleton at the museum is so _____ that it stretches from one end of the hall to the other. | The blue whale skeleton is so _____ that it fills the whole museum hall. | 22 to 14 | 'fills the whole museum hall' replaces 'stretches from one end of the hall to the other'. |
| immense | The arena is so _____ that twenty thousand fans can sit inside it for the championship game. | The arena is so _____ that twenty thousand fans can sit inside it. | 17 to 13 | Dropped 'for the championship game'. |
| immense | Felix felt _____ relief, greater than he had ever felt before, when he found his lost dog. | Felix felt _____ relief, the greatest of his life, when he found his dog. | 17 to 14 | 'the greatest of his life' replaces 'greater than he had ever felt before'. Still a matter of size, which sincere is not. |

#### Word Power: Action and Ideas (14 of 24 changed in the corrections)

| Word | Question before the corrections | Question now | Words | Why |
|---|---|---|---|---|
| conceal | An octopus can change colour to _____ itself among the rocks, so hungry fish swim past without seeing it. | An octopus changes colour to _____ itself among the rocks, where fish cannot see it. | 19 to 15 | 'where fish cannot see it' replaces the second clause. Not being seen is hiding. |
| conceal | Don't _____ a mistake on your project by covering it with a sticker; show it to your teacher and ask for help. | Don't _____ a mistake under a sticker; show it to your teacher instead. | 22 to 13 | 'under a sticker', set against 'show it', leaves only conceal. Reveal is the tempting opposite. |
| feasible | The engineers said that building a bridge across the river was _____ but expensive. | The engineers said building a bridge across the river was _____ but expensive. | 14 to 13 | Dropped 'that'. |
| convince | Can you _____ your brother that it is fair to share the last muffin? | Can you _____ your brother that sharing the last muffin is fair? | 14 to 12 | The same 'convince someone that' pattern with a shorter clause. |
| convince | It took three strong reasons to _____ the principal that a chess club was a good idea. | Three strong reasons helped _____ the principal that we needed a chess club. | 17 to 13 | The same pattern. 'helped convince' replaces 'It took ... to convince'. |
| investigate | Detectives _____ a mystery by studying every clue and asking careful questions. | Detectives _____ a mystery by studying every clue. | 12 to 8 | Back to the length it had on main. The object is still 'a mystery', not 'every clue', so preserve and reveal stay out. |
| investigate | Let's _____ these three paper towels to find out which one soaks up the most water. | Let's _____ these paper towels to see which one soaks up the most water. | 16 to 14 | 'see' for 'find out'; dropped 'three'. You can investigate paper towels but not determine them. |
| investigate | Nobody knew what had left the strange tracks in the snow, so the park ranger came to _____ them and solve the puzzle. | Nobody knew what made the strange tracks, so a ranger came to _____ them. | 23 to 14 | Nobody knowing what made the tracks is still the reason to look into them, so admire is out. |
| anticipate | Good chess players _____ an attack and move their king to safety before it comes. | Good chess players _____ an attack and move the king before it comes. | 15 to 13 | 'move the king' for 'move their king to safety'. An attack that has not come yet can only be expected. |
| anticipate | I did not _____ such a steep hiking trail, so I was surprised and out of breath before the first bend. | I did not _____ such a steep trail, so the climb was a surprise. | 21 to 14 | 'the climb was a surprise' replaces 'I was surprised and out of breath before the first bend'. |
| cooperate | If we _____ instead of each working alone, we can tidy the classroom in five minutes. | If we _____ instead of working alone, we can tidy the classroom in minutes. | 16 to 14 | 'instead of working alone' still means working together. |
| cooperate | Neither twin could set up the tent alone, so they had to _____: one held the poles while the other hammered in the pegs. | Neither twin could set up the tent alone, so they had to _____. | 24 to 13 | The poles-and-pegs clause is gone. 'Neither twin could ... alone, so' already says working together, and nothing is given up, so compromise is out. |
| reveal | Maya would not _____ the ending of the mystery book, no matter how much we begged her to tell us. | We begged Maya to tell us, but she would not _____ the book's ending. | 20 to 14 | Begging her to tell us now comes first. It still rules out conceal. |
| reveal | The results _____ something our eyes had missed: the plant in the sunny window grew two centimetres taller than the others. | The results _____ something our eyes missed: one plant grew two centimetres taller. | 21 to 13 | A shorter finding after the colon. Showing what our eyes missed is revealing, not deciding. |

#### Word Power: Think Like a Scientist (13 of 36 changed in the corrections)

| Word | Question before the corrections | Question now | Words | Why |
|---|---|---|---|---|
| determine | The judges will add up the scores to _____ the winner, but they will keep the name secret until the host opens the envelope. | The judges add up the scores to _____ the winner, but keep the name secret. | 24 to 15 | 'keep the name secret' still rules out reveal, and 'but' rules out conceal. |
| determine | Doctors _____ that a bone is cracked by spotting a thin dark line on the X-ray, and only then do they tell the patient. | The X-ray helped the doctor _____ that my arm was broken; then she told me. | 24 to 15 | One doctor and one X-ray. The telling still comes afterwards ('then she told me'), so the blank is the finding out, not reveal. Investigate cannot take 'that ...'. |
| determine | The clues around the new word helped me _____ that it meant 'very cold', so I did not need to look it up. | Clues in the story helped me _____ that a kayak is a small boat. | 23 to 14 | No quotation marks. The meaning is worked out from clues, with nobody to show it to, and investigate cannot take 'that ...'. |
| adjust | The coach had to _____ the lineup a little when two players were sick, moving one defender up to forward. | The coach had to _____ the lineup a little when two players were sick. | 20 to 14 | 'a little' is what separates adjust from transform. The example after the comma was not needed. |
| flourish | Her drawing skills _____ when she practises every day and fade when she stops. | Her drawing skills _____ when she practises and fade when she stops. | 14 to 12 | Dropped 'every day'. Set against 'fade', the word must mean grow strongly. |
| flourish | Small towns can _____ for many years when people keep supporting local shops. | Small towns can _____ for years when people support local shops. | 13 to 11 | 'for years' for 'for many years'; 'support' for 'keep supporting'. |
| approximate | The answer 'about fifty' is only _____; count the marbles one by one to find the exact number. | My guess of fifty marbles is only _____; count them to find the exact number. | 18 to 15 | No quotation marks. The same contrast: 'only _____' against 'the exact number'. |
| approximate | This sketch map is not exact, so it shows only the _____ size of each lake. | This map is not exact, so it shows only the _____ size of each lake. | 16 to 15 | Dropped 'sketch'. |
| precise | The archer's aim was so _____ that her arrow hit a dot no bigger than a pea in the centre of the target. | The archer's aim was so _____ that she hit a dot smaller than a pea. | 23 to 15 | A dot smaller than a pea is exactness, in 15 words instead of 23. |
| precise | Please give us the _____ address of the rink, not just the street name, so we don't get lost. | Please give us the _____ address of the rink, not just the street name. | 19 to 14 | Dropped 'so we don't get lost'. 'not just the street name' rules out approximate. |
| precise | Her guess was 'about six centimetres', but the ruler gave the _____ length of the frog: 6.2 centimetres. | I guessed about six centimetres, but the ruler gave the frog's _____ length. | 18 to 13 | No quotation marks and no '6.2', which is hard to say aloud and to type from dictation. A ruler set against a guess can only give the precise length. |
| preserve | Museums _____ old tools in dry glass cases so that they do not rust or crumble. | Museums _____ old tools in dry glass cases so that they do not rust. | 16 to 14 | Dropped 'or crumble'. Glass cases rule out conceal, and stopping rust is keeping safe from decay. |
| evaporate | My worries seemed to _____ like morning mist when my friend smiled at me. | My worries seemed to _____ like mist when my friend smiled at me. | 14 to 13 | 'mist' for 'morning mist'. |

#### Word Power: Getting Along (25 of 36 changed in the corrections)

| Word | Question before the corrections | Question now | Words | Why |
|---|---|---|---|---|
| thoughtful | Our neighbour is so _____ that she noticed Dad's sore back after the snowstorm and shovelled our sidewalk for him. | Our neighbour is so _____ that she noticed Dad's sore back and shovelled our sidewalk. | 20 to 15 | Dropped 'after the snowstorm' and 'for him'. Noticing Dad's sore back is still thinking about what someone needs. |
| thoughtful | Thank you for the card; it was _____ of you to remember that I was feeling lonely in the hospital. | It was _____ of you to send a card when I felt lonely. | 20 to 13 | Sending a card to someone who is lonely is thinking about how they feel. It is nobody's duty, so responsible is out. |
| thoughtful | The coach was _____: she knew how sad it feels to sit on the bench all game, so she made sure every player got a turn. | Our coach is so _____ that she cheers up any player who looks sad. | 26 to 14 | **Reader fault, fixed.** Making sure every player gets a turn is what a responsible coach does. Cheering up a player who looks sad is only about someone's feelings, as the reader asked. It uses 'so _____ that' and not the reader's 'it was _____ of the coach to', because the word card and the question above already use that frame. |
| sincere | His smile was _____, not fake; he was really happy that I had won. | His smile was _____, not fake; he was truly happy for me. | 14 to 12 | 'truly happy for me' for 'really happy that I had won'. 'not fake' still leaves only sincere. |
| sincere | The thank-you card was short, but I knew it was _____ because Jo never writes anything she does not mean. | I knew Jo's card was _____ because she writes only what she means. | 20 to 13 | The same reason in fewer words: writing only what you mean is being sincere. |
| sincere | Grandpa's advice was _____; he told me what he honestly believed, not just what I wanted to hear. | Grandpa had happy tears in his eyes, so I knew his praise was _____. | 18 to 14 | **Reader fault, fixed.** 'thoughtful advice' and 'responsible advice' are ordinary English. The sentence now turns on whether the words were truly meant, as the reader asked: happy tears show that praise is meant, and they do not show that it is thoughtful or responsible. |
| frustrated | After ten tries the puppy still could not reach the ball under the couch, and he was so _____ that he barked at it. | The puppy could not reach his ball and grew so _____ that he barked. | 24 to 14 | Failing to reach the ball is the cause and barking the result, without 'After ten tries' and 'under the couch'. |
| frustrated | Feeling _____ after three wrong answers, Ana took a short break to calm down and then tried the math problem again. | Feeling _____ after three wrong answers, Ana took a break to calm down. | 21 to 13 | Dropped 'and then tried the math problem again', the words that had let resilient in. |
| confident | The speaker was far too excited to feel calm, but she was _____: she knew that she would remember every word and that the audience would love her speech. | Leo was so _____ of winning that he cleared a shelf for the trophy. | 29 to 14 | Replaced; it was 29 words. The speaker sentence needed 'far too excited to feel calm' to keep tranquil out. 'confident of winning' is a pattern only confident takes, and it differs from the other two questions, which use 'confident that'. |
| envious | The squirrel had plenty of seeds of its own, but it was still _____ and kept staring at the blue jay's bigger pile. | The squirrel had plenty of seeds but was _____ and wanted the blue jay's too. | 23 to 15 | Having plenty and still wanting what the other has is envious, not frustrated. No 'of' after the blank, so the three envious questions are not all one pattern. |
| apologize | It takes courage to _____ to a friend when you know you were wrong. | It takes courage to _____ to a friend when you were wrong. | 14 to 12 | 'when you were wrong' for 'when you know you were wrong'. |
| compromise | If you both want the swing for all of recess, _____: each of you gives up half the time and swings for the other half. | We both wanted ten minutes on the swing, so we had to _____ on five. | 25 to 15 | **Reader fault, fixed.** Rebuilt as the reader suggested: the blank is followed by 'on' and the middle point. You can compromise on five minutes; you cannot cooperate on five. |
| compromise | Half the class wanted the zoo and half wanted the museum, so we had to _____ on a trip with the morning at one and the afternoon at the other. | I asked for three cookies, Dad said one, and we had to _____ on two. | 30 to 15 | Replaced; at 30 words it was the longest sentence in the grade. The zoo and the museum have no short middle point. Three, one and two give one in 15 words, and 'cooperate on two' is not English. |
| compromise | In summer, kids ask for a late bedtime and parents want an early one, so they often _____ on a time in between. | Mom and I _____ on a bedtime halfway between her choice and mine. | 23 to 13 | 'a bedtime halfway between her choice and mine' is the middle point, in 13 words instead of 23. |
| encourage | Good teachers _____ shy students with a smile and kind words whenever they raise their hands. | Good teachers _____ shy students with a smile each time they raise a hand. | 16 to 14 | 'a smile each time they raise a hand' for 'a smile and kind words whenever they raise their hands'. A smile gives confidence, not reasons, so convince is out. |
| encourage | Without saying a word, Mom gave me a big hug to _____ me before the spelling bee, and I walked onto the stage feeling braver. | Mom gave me a big hug to _____ me before the spelling bee. | 25 to 13 | The hug is enough: it gives confidence, not reasons. The first and last clauses were not needed. |
| encourage | I always _____ my little brother by shouting 'You can do it!' when he is learning to skate. | I always _____ my little brother by clapping when he is learning to skate. | 18 to 14 | No quotation marks. Clapping is giving support, which admire is not. |
| loyal | A true friend stays _____ to you even when everyone else is laughing at you. | A true friend stays _____ to you even when others laugh at you. | 15 to 13 | 'others laugh' for 'everyone else is laughing'. |
| loyal | When the team kept losing, some fans switched to cheering for other teams, but the _____ ones never stopped wearing its colours. | A _____ fan cheers for the same team every year, win or lose. | 22 to 13 | Replaced. 'the same team every year, win or lose' is what loyal means, in 13 words instead of 22, and the pattern differs from the other two questions ('loyal to'). |
| loyal | Ming has stayed _____ to the school choir for four years, even after her best friends left to join the band. | Ming stayed _____ to the choir even after her best friends left it. | 21 to 13 | Dropped 'for four years' and 'to join the band'. Staying after her friends left is loyal, and only loyal takes 'to the choir'. |
| humble | Our captain scores the most goals, but she is _____: she says the whole team earned every win. | Our captain was so _____ that she called her three goals pure luck. | 18 to 13 | Calling your own three goals luck is not bragging. It is not about anyone else's feelings, so thoughtful is out. |
| humble | At our school assembly, the famous author was so _____ that she never mentioned her prizes and praised other writers instead. | The famous author was so _____ that she never once mentioned her prizes. | 21 to 13 | Dropped the assembly and 'praised other writers instead'. Never mentioning her prizes is humble. |
| humble | Be _____ when you win: one trophy does not make you better than everyone else. | Be _____ when you win: one trophy does not make you better than others. | 15 to 14 | 'others' for 'everyone else'. |
| admire | Visitors line up for hours to _____ the beautiful paintings at the art gallery. | Visitors line up to _____ the beautiful paintings at the art gallery. | 14 to 12 | Dropped 'for hours'. |
| responsible | Mom trusts me to walk the dog alone because I am _____: I always bring a bag and keep him on his leash. | Mom trusts me to walk the dog because I am _____ and always use his leash. | 23 to 16 | Being trusted is what responsible means. One example (the leash) in place of two, and it rules out confident. |

### Still close after the corrections

- compromise / cooperate: all three compromise questions now have "compromise on" and a middle point. It is the only wording found that shuts out cooperate for certain, so the three questions look alike.
- meticulous / precise: the three meticulous questions still share one shape, "a meticulous inspection / check / cleaning".
- vivid: "My dream was so _____ ..." rests on a dream not being something that can be exact or correct. Precise can be argued loosely.
- loyal: "A _____ fan cheers for the same team every year, win or lose." Resilient can be argued loosely for a fan who keeps cheering through losses.
- conceal: "An octopus changes colour to _____ itself among the rocks ..." Preserve (keep itself safe) can be argued loosely, as it could before the corrections.
- thoughtful: in the neighbour sentence responsible can be argued loosely, as it could before the corrections.
- envious, confident and loyal each have two questions that rest on a preposition ("envious of", "confident that", "loyal to"). The third question of each now uses a different pattern.
- The certain fix is still outside this file: a list of pairs never offered together, or stored wrong options, in `vocab_items`.

### Checks for the corrections

- `python validate_content.py`: OK, 8 files valid.
- `python check_blanks.py`: Grade 5 lists 1 of 120 to review first, the same sentence as before ("We are _____ that our team can win the relay."), which is unchanged from `main` and sound. 111 have rivals, as before.
- The length limits were proved with this script, run from the project folder. It prints "main: average 10.92, longest 17; now: average 12.43, longest 16" and "both length limits hold".

```python
import json, subprocess
def quiz(text):   # the quiz sentences: every example sentence of a word except the first, which is the word card
    return [s for u in json.loads(text)["units"] for w in u.get("words", []) for s in w[2][1:]]
main = quiz(subprocess.run(["git", "show", "main:curriculum/grade_5.json"], capture_output=True, check=True).stdout.decode("utf-8"))
now = quiz(open("curriculum/grade_5.json", encoding="utf-8").read())
n = lambda rows: [len(s.split()) for s in rows]
avg = lambda rows: sum(n(rows)) / len(rows)
print(f"main: average {avg(main):.2f}, longest {max(n(main))}; now: average {avg(now):.2f}, longest {max(n(now))}")
assert len(main) == len(now) == 120
assert max(n(now)) <= max(n(main)), "a sentence is longer than the longest on main"
assert abs(avg(now) - avg(main)) <= 2, "the average is more than two words from main's"
print("both length limits hold")
```

- A second script compared the file with `main`: 72 quiz sentences differ and 48 are the same; every word, meaning, kind, word-card sentence and sentence count is the same; every other unit is the same except the one stored option. Each changed sentence holds its word exactly once. 73 lines of the file differ from `main` (72 sentences and the option), and line endings were kept.
- The scripts that applied the changes confirmed that each old sentence was present exactly once before it was replaced.

### Not done in the corrections

- No independent reader has read the corrected sentences. The editor read each one against the other 18 adjectives or 17 verbs it can be offered with; that is one reading, by the same editor who wrote them.
- `python test_game.py` and `python test_starter.py` were not run: they read all eight grade files, and other grades were being edited at the same time.
- The game was not run, the sentences were not heard in its voice, no teacher has reviewed them, and nothing was tried with children.
- Done afterwards: `python test_game.py` and `python test_starter.py` were run on all eight finished files and passed, and [README.md](README.md) was brought up to date with the Grade 5 figures above.

## Final read: no clear fault, the arguable points listed for the owner

A separate AI reader read the Grade 5 quiz sentences as they stood after the corrections and after the change to the game (step 7 in [README.md](README.md)): the 72 that differ from `main`, each against the words the game can now offer with it, and the points that README.md and this file still listed as open. The reader reported 7 points, 0 rated "clear" and 7 rated "arguable", and a summary of the open items. The reader changed no file.

No point was rated clear, so no sentence was changed in this read and `curriculum/grade_5.json` is as the corrections and step 7 left it. The arguable points are listed below for the owner.

### Changed in the final read (0)

Nothing.

### For the owner: the reader's arguable points, not applied (7)

These are the reader's points and suggested sentences, as the reader gave them. None was applied, and the editor did not read the suggested sentences against the other words of the grade. A script checked their form only: each sentence quoted is in the lesson file as quoted; each suggested sentence holds its word once, has no figure and no quoted word, and is within the limit of 17 words. If every suggested sentence were taken, the longest sentence in the grade would be 16 words and the average 12.47, still inside both limits.

1. **conceal** (Word Power: Action and Ideas): An octopus changes colour to conceal itself among the rocks, where fish cannot see it.
   - Reader's point: Second answer can be defended. When transform is drawn: 'changes colour to transform itself' is what an octopus does, and transform is taught as 'to change completely in form or appearance', so 'changes colour' points a child straight at it; only the last clause favours conceal. Preserve (keep itself safe) can also be argued, as grade_5.md already says. This is one of the 'still close' items in grade_5.md. A new sentence closes it only if it leaves the colour-change and predator scene: every octopus wording I tried let transform or preserve back in. Replacement checked against all 17 rival verbs; none fits (fog cannot reveal, preserve or transform a bridge 'until you are almost on it').
   - Reader's suggested sentence: Thick fog can conceal a whole bridge until you are almost on it.

2. **vivid** (Word Power: Describers): My dream was so vivid that I woke up thinking it was real.
   - Reader's point: Second answer can be defended. When precise is drawn: from its card ('exact and correct in every detail') a child can argue that a dream exact in every detail is the one that seems real. When feasible is drawn ('possible'): 'so possible that I thought it was real' can be argued too, more loosely. Listed as 'still close' in grade_5.md (precise only). A new sentence closes it: 'made no sense' contradicts both feasible and precise ('correct'). Checked against all 18 rival adjectives.
   - Reader's suggested sentence: My dream made no sense, but it was so vivid that I thought it was real.

3. **loyal** (Word Power: Getting Along): A loyal fan cheers for the same team every year, win or lose.
   - Reader's point: Second answer can be defended. When resilient is drawn: 'win or lose' is about carrying on after losses, which is the card meaning of resilient ('able to bounce back after something hard'). When sincere is drawn: 'a sincere fan' (a true fan) also reads as sensible. Loyal is the best fit, but a bare adjective before 'fan' is the frame the first round set out to remove. Listed as 'still close' in grade_5.md (resilient only). A new sentence closes it. Replacement checked against all 18 rival adjectives; it does not use 'loyal to', so the three loyal questions still differ.
   - Reader's suggested sentence: Sam is so loyal that he would never cheer for any team but his own.

4. **immense** (Word Power: Describers): Felix felt immense relief, the greatest of his life, when he found his dog.
   - Reader's point: Second answer can be defended. When sincere is drawn: 'Felix felt sincere relief, the greatest of his life, when he found his dog' is a correct sentence. 'The greatest of his life' is a separate remark about the relief; it hints at size but does not shut out another adjective before 'relief'. Round 1 itself named 'sincere relief' as fitting the sentence on main. Not in the open lists. In the replacement the word is the cause of a result that only size explains; checked against all 18 rival adjectives.
   - Reader's suggested sentence: Felix's relief at finding his dog was so immense that his knees went weak.

5. **resilient** (Word Power: Describers): Dandelions are so resilient that they grow back even after you pull them.
   - Reader's point: Second answer can be defended. When abundant is drawn: 'Dandelions are so abundant that they grow back even after you pull them' is something people say (there are so many that the lawn fills again), and the other two changed abundant questions teach the same 'so abundant that' frame. The causal link is loose, so resilient is the better answer. Not in the open lists. A single plant cannot be plentiful, so the singular closes it; checked against all 18 rival adjectives.
   - Reader's suggested sentence: A dandelion is so resilient that it grows back even after you pull it.

6. **humble** (Word Power: Getting Along): Be humble when you win: one trophy does not make you better than others.
   - Reader's point: Repeats the card. The corrections cut 'better than everyone else' to 'better than others', which is now word for word the end of the card meaning ('not bragging or acting better than others'). Fill the Blank is not affected, but Meaning Match uses the same sentence and asks which meaning fits, so a child can match the three words without knowing humble. README notes this effect for Grades 6 and 7 only. The replacement gives a reason about the winner's own view of herself, so thoughtful and confident stay out; checked against all 18 rival adjectives.
   - Reader's suggested sentence: Stay humble when you win: even a champion still has plenty to learn.

7. **approximate** (Word Power: Think Like a Scientist): This map is not exact, so it shows only the approximate size of each lake.
   - Reader's point: Repeats the card. 'Not exact' is word for word the end of the card meaning ('close to the exact amount, but not exact'). Fill the Blank is not affected; in Meaning Match a child can match 'not exact' without knowing the word, unless the meaning of precise happens to be offered. Same kind of point as the humble sentence, and the weaker of the two. In the replacement 'only a quick sketch, so' still rules out precise; checked against all 18 rival adjectives.
   - Reader's suggested sentence: This map is only a quick sketch, so it shows the approximate size of each lake.

**The reader's summary of the open items (not a fault).** No clear fault found in the 72 changed quiz sentences (script count: 72 of 120 differ from main, longest 16 words, none holds a figure or a quoted word, none starts with its word, each holds its word once). The 7 entries above are all arguable. README.md lists no fault as open for Grade 5; its one Grade 5 entry (the stored 'My birthday is ___ July' question) is closed in the file: the option is now 'beside'. The open items are the 'Still close after the corrections' list in grade_5.md: (1) compromise / cooperate and (2) meticulous / precise are closed by too_close, with no sentence needed; what is left is that each word's three questions share one shape ('compromise on' plus a middle point; 'a meticulous inspection / check / cleaning'), which is sameness, not a fault. (3) vivid dream / precise, (4) loyal fan / resilient and (5) conceal octopus / preserve are still open, and a new sentence closes each: see the first three entries. (6) thoughtful neighbour / responsible: I read it as sound; responsible does not explain noticing a sore back, and a new sentence would not improve it. (7) envious of, confident that/of, loyal to: a form point only; each word has one question with another pattern. Not checked: the sentences were not played in the game or heard in its voice, facts were not looked up, the 48 sentences unchanged from main were read only as context, and the too_close list itself was taken as given. No file was changed and no git command that writes was run; two helper scripts are in the session scratchpad only.

### Checks for the final read

- A script written for this read stops with an error unless all of this holds for Grade 5: no quiz sentence is longer than 17 words (the longest is 16); the average is within two words of the 10.92 on `main` (it is 12.43, and was 12.43 before this read; the limit is 12.92); no value differs from the last commit; each of the 120 quiz sentences holds its word exactly once, none holds a figure and no two are the same. 72 of the 120 differ from `main`.
- `python validate_content.py`: OK: 8 file(s) valid.
- `python check_blanks.py`: Grade 5 is 1 of 120, as before ("We are confident that our team can win the relay.").
- Both commands read all eight lesson files. Kindergarten to Grade 3 were being edited by another editor at the same time, so the validator's result is for those files as they stood then.
- Nothing in this file is out of date after this section: no sentence changed.
- Not done: `test_game.py` and `test_starter.py` were not run in this read. Nothing was played in the game or heard in its voice, and no teacher has reviewed it.
