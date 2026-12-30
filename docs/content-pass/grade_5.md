# Grade 5: Fill the Blank content pass

Grade 5 has 120 Fill the Blank questions (40 words, 3 quiz sentences each). 65 were changed; the other 55 were read against every word they can be offered with and left as they were. Only `curriculum/grade_5.json` was edited, and only example sentences inside it.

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
