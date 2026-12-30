# Grade 6: Fill the Blank content pass

Grade 6 has 120 Fill the Blank questions (40 words, 3 quiz sentences each). 63 were changed; the other
57 were read against every word they can be offered with and left as they were. Only
`curriculum/grade_6.json` was edited, and only example sentences inside it.

## How these questions are made (read this first)

A Fill the Blank question is not stored with its options. `vocab_items` in `server.py` blanks one of a word's
example sentences (any but the first, which is the word card) and draws the three wrong options at random from
every other Grade 6 vocabulary word of the same part of speech: 19 adjectives and 18 verbs. So the wrong
options cannot be chosen per question in the lesson file; the only thing the file controls is the sentence. A
sentence is sound only if none of its 17 or 18 possible rivals fits, so every change below is a tightened or
replaced sentence. The keyed word, its meaning, its part of speech, its word-card sentence, the number of
sentences per word and the order of words and lessons are unchanged.

Grade 6 has only 3 nouns (compassion, consensus, phenomenon). With fewer than three words of the same kind,
the game draws a noun's wrong options from all 39 other words, so they are usually the wrong kind of word. One
noun sentence let adjectives in and is fixed below; the other eight are sound.

The same sentences are used by Meaning Match and Spell It, so those steps show the new wording too.

## Things the owner should know

- Pairs that are close in meaning and share a pool can still be offered together: plausible / credible,
  assert / emphasize, scrutinize / verify, diligent / methodical / vigilant, deteriorate / dwindle / fluctuate,
  conserve / replenish. Their sentences now turn on the difference the word cards state (for example, plausible
  is 'could be true', credible is 'worth trusting'), but 'emphasize' in an assert sentence and 'advocate' in the
  doctors' emphasize sentence remain tempting. A certain fix is a list of pairs never to offer together, used by
  `vocab_items`; that is a code change and outside this pass.
- Meaning Match draws its wrong meanings from the same pool, so 'believable; could be true' can appear beside
  'believable and worth trusting'. The new plausible and credible sentences help, but that step was not reviewed.
- `check_blanks.py` still lists one Grade 6 sentence, 'The volcano has been dormant for hundreds of years.' It was
  read and is sound; the checker counts clue words and does not judge meaning.

## Changes

Each question is shown as the child sees it. The answer is the word in the heading.


## Word Power: Big Hearts, Sharp Minds

### compassion (noun)

- Old: Reading stories about other people's lives can help us feel _____.
- New: Reading stories about people whose lives are hard can help us feel _____ for them.
- Why: Only three Grade 6 words are nouns, so a noun's wrong options are drawn from every kind of word. After 'feel', the adjectives 'benevolent' and 'vulnerable' also fitted. 'Feel _____ for them' takes only the noun.

### eloquent (adjective)

- Old: Kofi wrote an _____ letter to the mayor about adding bike lanes.
- New: Kofi wrote an _____ letter to the mayor; his clear, powerful words convinced her to add bike lanes.
- Why: 'objective' also fitted (an objective letter about bike lanes). The clear, powerful words that convinced the mayor now point to 'eloquent'.

### eloquent (adjective)

- Old: Her painting was so _____ that it showed her sadness without a single word.
- New: Her painting was so _____ that it seemed to speak, telling us clearly about her sadness without a single word.
- Why: 'profound' also fitted a painting that shows sadness. 'Seemed to speak, telling us clearly' is about expressing something well, not about depth.

### vigilant (adjective)

- Old: The lifeguard stayed _____ all afternoon at the crowded beach.
- New: All afternoon at the crowded beach, the lifeguard stayed _____ for any swimmer in trouble.
- Why: 'diligent' also fitted a lifeguard who keeps working all afternoon. 'Vigilant for any swimmer in trouble' is watching for danger; 'diligent for' does not work.

### vigilant (adjective)

- Old: Our goalie was _____, watching the puck every second of the game.
- New: Our goalie was _____, alert to the danger of a sudden shot every second of the game.
- Why: 'diligent' also fitted watching the puck every second. 'Alert to the danger' restates watchful, not hard-working.

### inevitable (adjective)

- Old: Losing a few games is _____, even for the best team.
- New: Losing a few games is _____; not even the best team can avoid it.
- Why: 'plausible' also fitted (it could happen, even to the best team). 'Not even the best team can avoid it' needs the word for certain to happen.

### scrutinize (verb)

- Old: Before you sign up for anything online, _____ the rules with an adult.
- New: Before you sign up for anything online, sit with an adult and _____ the rules, reading every line slowly.
- Why: 'verify' (check the rules) also fitted. 'Reading every line slowly' describes looking closely.

### scrutinize (verb)

- Old: Scientists _____ their data to make sure there are no mistakes.
- New: Scientists _____ each rock sample, turning it over and looking closely for tiny fossils.
- Why: 'verify their data to make sure there are no mistakes' fitted at least as well as the answer. Replaced: a rock sample can be looked at closely but cannot be 'verified'.

### scrutinize (verb)

- Old: My little brother likes to _____ every bug he finds in the garden.
- New: My little brother likes to _____ every bug he finds in the garden, counting its legs and studying the pattern on its back.
- Why: 'accumulate' (collect) and 'conserve' (protect) every bug also fitted. Counting legs and studying the pattern is close looking.

### deteriorate (verb)

- Old: If you never brush your teeth, they will _____ over time.
- New: If you never brush your teeth, their condition will _____ over time.
- Why: 'dwindle' also fitted, since unbrushed teeth do become fewer. A condition can get worse but cannot get smaller in number.

### deteriorate (verb)

- Old: The weather began to _____, so the hikers turned back early.
- New: The weather began to _____, with darker clouds and stronger wind every minute, so the hikers turned back early.
- Why: 'fluctuate' also fitted changing weather. Darker and windier every minute is steadily worse, not up and down.

### deteriorate (verb)

- Old: Without enough sleep, your mood and focus can _____ quickly.
- New: After many winters of ice and salt, a road will _____ until it is full of cracks and potholes.
- Why: 'fluctuate' and 'dwindle' both fitted mood and focus, and one of fluctuate's own sentences is about a tired mood. Replaced with a road, which can only get worse.


## Word Power: Thinkers and Doers

### methodical (adjective)

- Old: Our goalie is _____ about her warm-up, doing the same stretches in the same order before every game.
- New: Our goalie is _____ when she warms up: she does five stretches in a set order, finishing each step before starting the next.
- Why: 'diligent about her warm-up ... before every game' fitted just as well. The sentence now shows only the set order, which is what the lesson says separates methodical from diligent.

### persevere (verb)

- Old: The climbers had to _____ through wind and snow to reach the top.
- New: The lone climber had to _____ through wind and snow to reach the top.
- Why: 'collaborate' also fitted a group of climbers. One lone climber cannot collaborate.

### persevere (verb)

- Old: When the math problem confused her, Nadia decided to _____ instead of quitting.
- New: When the math problem confused her, Nadia decided to _____, trying again and again on her own instead of quitting.
- Why: 'collaborate' (work it out with a partner) also fitted. 'Trying again and again on her own' leaves only keep trying.

### resourceful (adjective)

- Old: Being _____, Sanjay fixed his bike chain with a tool he borrowed from a neighbour.
- New: Sanjay had no tools with him, but being _____, he used a stick to push his bike chain back into place.
- Why: Borrowing a tool is not a clue to any one word, so 'diligent' and 'methodical' fitted as well. Using a stick because he had no tools shows making do with what you have.

### plausible (adjective)

- Old: Saying the dog ate your homework is not a very _____ excuse.
- New: Saying you left your homework on the kitchen table is a _____ excuse, since it happens to everyone, but my teacher still phoned home before she trusted it.
- Why: 'credible' means nearly the same and fitted. Now the excuse could be true but is not yet trusted, which is plausible and not credible (worth trusting).

### plausible (adjective)

- Old: Scientists test each _____ explanation until only one is left.
- New: Scientists do not trust a _____ explanation just because it could be true; they test it first.
- Why: 'credible' and 'relevant' explanation also fitted. The scientists 'do not trust' it yet, so it cannot be the word that means worth trusting.

### plausible (adjective)

- Old: The plot of the movie was exciting but not very _____.
- New: My brother's story about a moose in the park was _____, since moose do wander into towns, but nobody trusted it until he showed us a photo.
- Why: 'credible' and 'profound' also fitted (exciting but not very profound). Replaced with a story that could be true but that nobody trusted until there was proof.

### diligent (adjective)

- Old: Thanks to _____ practice, Ahmed finally landed his skateboard trick.
- New: Thanks to _____ practice, an hour of hard work every single day, Ahmed finally landed his skateboard trick.
- Why: 'methodical' practice also fitted. 'An hour of hard work every single day' restates hard-working and steady.

### diligent (adjective)

- Old: The _____ volunteers sorted every can at the food bank before noon.
- New: The _____ crew kept shovelling the rink without a break until every corner was clear of snow.
- Why: 'benevolent' fitted volunteers at a food bank and 'methodical' fitted sorting every can. Replaced: a crew shovelling without a break shows only hard work.

### diligent (adjective)

- Old: Be _____ about checking your spelling before you hand in your work.
- New: Be _____ about spelling practice: a little hard work every night beats rushing before the test.
- Why: 'vigilant' and 'methodical' about checking your spelling also fitted. 'A little hard work every night' points to diligent.

### profound (adjective)

- Old: The poem asked a _____ question: what makes a person truly happy?
- New: The science book asked a _____ question, far deeper than everyday puzzles: how did the universe begin?
- Why: 'subjective' fitted best of all (what makes a person happy is a matter of opinion) and 'relevant' fitted too. The question is now a factual one that is simply very deep.


## Word Power: Making Your Case

### assert (verb)

- Old: Don't just _____ that your answer is right; show your work.
- New: It is not enough to _____ that your answer is right in a firm, confident voice; you must show your work.
- Why: 'verify' and 'emphasize' also fitted. 'In a firm, confident voice' describes stating something, not checking it.

### assert (verb)

- Old: My little sister likes to _____ that she is the boss of the backyard.
- New: My little sister likes to _____ that she is the boss of the backyard, and she says it so confidently that even the dog obeys.
- Why: 'emphasize' also fitted. 'She says it so confidently' restates assert.

### assert (verb)

- Old: Scientists cannot simply _____ an idea; they must test it.
- New: Scientists cannot simply _____ that a new idea is true and expect everyone to believe them; they must test it.
- Why: 'refute an idea' also fitted, and 'exaggerate' loosely. 'Assert that a new idea is true ... they must test it' rules out refute and verify.

### refute (verb)

- Old: The scientist ran new tests to _____ the old idea.
- New: The scientist's new tests were enough to _____ the old idea: they proved that it was wrong.
- Why: 'verify the old idea' fitted as well, with the opposite meaning. 'They proved that it was wrong' decides it.

### refute (verb)

- Old: In a debate, you must _____ the other team's best argument.
- New: To win a debate, you must _____ the other team's best argument with facts that show it cannot be right.
- Why: 'scrutinize' and 'concede' the other team's best argument both fitted. 'With facts that show it cannot be right' leaves only prove wrong.

### refute (verb)

- Old: My report card helped _____ my brother's joke that I never study.
- New: My report card, full of high marks, helped _____ my brother's joke that I never study.
- Why: 'verify' fitted if the report card were a poor one. 'Full of high marks' settles which way it goes.

### concede (verb)

- Old: A strong writer will _____ a good point and then explain why her claim still stands.
- New: A strong writer does not pretend the other side is always wrong; when they are right, she will _____ the point and then explain why her own claim still stands.
- Why: 'emphasize', 'assert' and 'refute' a good point also fitted. 'When they are right, she will concede the point' is admitting the other side's point.

### concede (verb)

- Old: The chess player decided to _____ the game after she lost her queen.
- New: With no hope of winning after she lost her queen, the chess player decided to _____ the game and shake her opponent's hand.
- Why: 'scrutinize the game' (study the board) also fitted. No hope of winning and the handshake show she gave up.

### concede (verb)

- Old: I _____ that winter is cold, but I still love skating.
- New: You win this argument: I _____ that winter is cold, but I still love skating.
- Why: 'assert' and 'emphasize' also fitted 'I _____ that winter is cold'. 'You win this argument' makes it an admission.

### credible (adjective)

- Old: His excuse for being late was _____ because the buses really were delayed by snow.
- New: Dev had never lied to her before, so the teacher found him _____ when he said the bus was late.
- Why: 'plausible' fitted the excuse as well. The word now describes a person with a record of telling the truth; a person can be credible but not plausible.

### credible (adjective)

- Old: We need a _____ expert, like a doctor, to answer health questions.
- New: A doctor is a _____ expert on health because her years of training mean we can trust her answers.
- Why: 'relevant' expert also fitted, and nothing ruled out 'diligent' or 'resourceful'. 'We can trust her answers' points to worth trusting.

### credible (adjective)

- Old: The witness gave a _____ description of what happened at the game.
- New: The witness had seen the goal from two steps away, so the referee found her _____ and believed every word of her description.
- Why: 'plausible', 'biased', 'subjective' and 'relevant' description all fitted, with nothing to choose between them. The referee now believes the witness, for a stated reason.

### objective (adjective)

- Old: Try to be _____ when you judge your own science project.
- New: Try to be _____ when you judge your own science project: look at the facts, not at how proud you feel.
- Why: 'methodical' also fitted, and nothing ruled out 'subjective'. 'Look at the facts, not at how proud you feel' states the difference the lesson teaches.

### subjective (adjective)

- Old: Art contests can be _____, because judges like different styles.
- New: Even when the judges are completely fair, art contests are _____, because each judge has personal tastes.
- Why: 'biased' fitted as well (judges favouring styles), and so did 'diverse'. 'Even when the judges are completely fair' rules out biased.

### subjective (adjective)

- Old: Saying that summer is the best season is a _____ statement.
- New: Saying that summer is the best season is a _____ statement: it is one person's feeling, not a fact that anyone could check.
- Why: 'biased' and 'plausible' statement also fitted. 'One person's feeling, not a fact that anyone could check' is the lesson's own test for subjective.

### subjective (adjective)

- Old: Taste is _____, so not everyone loves spicy food.
- New: How good a spicy curry tastes is _____: it depends on who is eating it, and no one's opinion is wrong.
- Why: 'Taste is diverse' also fitted. Rewritten so the sentence is about opinion ('no one's opinion is wrong').

### biased (adjective)

- Old: Try not to be _____ when you choose partners; give everyone a fair chance.
- New: Try not to be _____ in favour of your friends when you choose partners; give everyone a fair chance.
- Why: 'subjective' also fitted. 'Biased in favour of your friends' takes only biased.

### verify (verb)

- Old: The coach will _____ each player's age before the tournament.
- New: The coach will _____ each player's age by checking a birth certificate before the tournament.
- Why: 'exaggerate each player's age' made a sensible (if dishonest) sentence, and 'scrutinize' was close. Checking a birth certificate is checking that something is true.

### verify (verb)

- Old: Scientists repeat experiments to _____ their results.
- New: Scientists repeat an experiment to _____ that the first result was correct and not just a lucky accident.
- Why: 'scrutinize their results' also fitted. 'Verify that the first result was correct' needs the verb that means check it is true; scrutinize cannot be followed by 'that'.

### exaggerate (verb)

- Old: Headlines sometimes _____ small problems to get more readers.
- New: Headlines sometimes _____ small problems, calling a puddle a flood, to get more readers.
- Why: 'emphasize small problems' fitted as well. 'Calling a puddle a flood' goes beyond the truth, which only exaggerate does.

### emphasize (verb)

- Old: The coach likes to _____ teamwork more than winning.
- New: The coach underlined the word 'teamwork' twice on the whiteboard to _____ it above everything else in the game plan.
- Why: 'advocate teamwork' (speak up for it) also fitted. Underlining a word twice shows importance; it does not speak in support.

### emphasize (verb)

- Old: In her speech, Aiyana paused to _____ her most important point.
- New: In her speech, Aiyana repeated her most important point slowly, pausing after each word to _____ it.
- Why: 'assert her most important point' also fitted. She has now already made the point; repeating it slowly is emphasis.

### emphasize (verb)

- Old: Doctors _____ that washing your hands helps stop germs from spreading.
- New: Doctors give many tips for staying healthy, but they _____ one above all the rest: wash your hands.
- Why: 'assert' fitted perfectly and 'verify' nearly ('Doctors _____ that washing your hands helps'). Now one tip is picked out from many as the most important.


## Word Power: Nature in Motion

### adapt (verb)

- Old: Good soccer players _____ their plan when the weather changes.
- New: Good soccer players _____ their plan when the weather changes, switching to short passes on a wet field.
- Why: 'scrutinize' and 'verify' their plan also fitted. 'Switching to short passes' shows the plan being changed.

### thrive (verb)

- Old: Some students _____ when they can work in a quiet corner.
- New: Some students _____ when they can work in a quiet corner; there, learning comes easily and their marks climb.
- Why: 'persevere' also fitted. 'Learning comes easily and their marks climb' is doing well, not struggling on.

### thrive (verb)

- Old: Our tomato plants began to _____ once we moved them into the sun.
- New: Our tomato plants began to _____ once we moved them into the sun, growing tall and heavy with fruit.
- Why: 'adapt' fitted, and so did 'deteriorate' (too much sun). 'Growing tall and heavy with fruit' shows which.

### thrive (verb)

- Old: Polar bears _____ in the cold Arctic, where they hunt seals on the sea ice.
- New: The cold Arctic is where polar bears _____: they stay fat, strong and healthy on the seals they hunt from the sea ice.
- Why: 'persevere' in the cold fitted, and so did 'dwindle' for a child who knows polar bear numbers are falling. 'Fat, strong and healthy' leaves only thrive.

### dwindle (verb)

- Old: Our snack supply started to _____ halfway through the field trip.
- New: Our snack supply started to _____ halfway through the field trip; by the ride home, only two granola bars remained.
- Why: 'deteriorate' (the snacks going bad) also fitted. 'Only two granola bars remained' is about the amount.

### dwindle (verb)

- Old: Without enough habitat, the number of monarch butterflies can _____.
- New: Without enough habitat, the number of monarch butterflies can _____ until very few are left.
- Why: 'fluctuate' also fitted a number. 'Until very few are left' goes one way only.

### diverse (adjective)

- Old: A coral reef is home to a _____ group of sea creatures.
- New: A coral reef is home to a _____ group of sea creatures, from tiny shrimp to sharks and sea turtles.
- Why: 'vulnerable' fitted as well (reef animals are easily harmed). The range from shrimp to sharks points to many kinds.

### sustainable (adjective)

- Old: Our class made a _____ plan to reuse paper instead of throwing it away.
- New: Our class plan to reuse paper is _____: we can keep it going year after year without using up more trees.
- Why: 'resourceful', 'plausible' and 'credible' plan all fitted. 'Keep it going year after year without using up more trees' restates sustainable.

### fluctuate (verb)

- Old: The price of strawberries tends to _____ with the seasons.
- New: The price of strawberries tends to _____ with the seasons, dropping in June and climbing again in winter.
- Why: 'adapt' and 'dwindle' with the seasons also fitted. Dropping and climbing again is up and down.

### fluctuate (verb)

- Old: My mood can _____ when I am tired and hungry.
- New: When I am tired, my mood can _____, going from cheerful to grumpy and back again within an hour.
- Why: 'deteriorate' fitted better than the answer (a tired, hungry mood gets worse). 'Cheerful to grumpy and back again' is change in both directions.

### fluctuate (verb)

- Old: The number of geese on the pond seems to _____ from week to week.
- New: The number of geese on the pond seems to _____ from week to week: thirty, then five, then twenty.
- Why: 'dwindle' and 'accumulate' also fitted. Thirty, five, twenty is up and down.

### conserve (verb)

- Old: Hikers _____ their energy for the steepest part of the trail.
- New: Smart hikers do not race on flat ground; they _____ their energy so that none is wasted before the steepest part of the trail.
- Why: 'replenish' and 'accumulate' their energy also fitted. 'So that none is wasted' is using it carefully.

### conserve (verb)

- Old: Turning down the heat at night helps _____ energy.
- New: Turning down the heat at night helps _____ energy, because less of it is wasted while everyone sleeps.
- Why: 'replenish' and 'accumulate' energy were close. 'Less of it is wasted' restates conserve.

### replenish (verb)

- Old: Spring rain helps _____ the lakes and rivers.
- New: After a dry winter, spring rain helps _____ the lakes and rivers, filling them back up to their usual levels.
- Why: 'conserve the lakes and rivers' also fitted. 'Filling them back up' restates replenish.

### replenish (verb)

- Old: The librarian will _____ the shelf of new books every Monday.
- New: Students borrow so many new books that the librarian must _____ the empty shelf every Monday.
- Why: 'scrutinize the shelf of new books' also fitted. An empty shelf needs filling again.

### replenish (verb)

- Old: A good night's sleep can _____ your energy.
- New: A tiring day drains your energy, but a good night's sleep can _____ it by morning.
- Why: 'conserve your energy' fitted as well. The energy is already drained, so it can only be filled again.

### accumulate (verb)

- Old: Over many years, layers of mud _____ and slowly turn into rock.
- New: Over many years, layers of mud _____ on the lake bottom, one on top of another, and slowly turn into rock.
- Why: 'deteriorate' and 'adapt' also fitted mud that turns into rock. 'One on top of another' is piling up.


# Second round: fixes after an independent read

An independent reader read all 120 questions after the first pass and reported 11 faults. The reader was right on
all 11. Ten are fixed below; the eleventh (the noun questions) cannot be fixed without adding words to Grade 6 and
is explained at the end. 14 sentences were changed in this round, 5 of them for the first time, so 68 of the 120
now differ from the original and 52 are as they were. As before, only example sentences in
`curriculum/grade_6.json` were edited: words, meanings, parts of speech, word cards, the number of sentences per
word and their order are unchanged. 'Old' below is the wording after the first round.

## What is different about these fixes

- plausible / credible. The first-round sentences said that someone did not trust the story yet. That is a
  contrast, and a contrast works with either word ('a credible excuse, but the teacher still phoned home'). The new
  sentences use the word cards' own terms about the story itself: a plausible one 'could be true' and is 'not
  worth trusting' yet; a credible one is 'more than plausible' and is trusted.
- Two kinds of sentence now name the rival word. Both credible sentences say 'plausible' ('more than plausible',
  'only plausible'), and one assert sentence says Mei 'did not shout or repeat herself to emphasize her point'. If
  the rival is then drawn as an option, it contradicts the sentence. The child has met the rival by then: plausible
  is in an earlier unit, and emphasize is on a card in the same unit's Learn step, which comes before the quizzes.
- assert / emphasize. A clue about a firm or confident voice cannot separate these two, because emphasizing is
  also done with the voice. The new sentences turn on something else: how sure the speaker is, and saying a thing
  once without stressing it.
- The 'an' giveaway. No question now has 'an' straight before the blank; a scan of all 120 finds no 'an _____'
  left.

This replaces the line under 'Things the owner should know' that says 'emphasize' in an assert sentence and
'advocate' in the doctors' emphasize sentence remain tempting. Both sentences are replaced below.

## Changes


## Word Power: Big Hearts, Sharp Minds

### eloquent (adjective)

- Old: The author gave an _____ thank-you that made the whole library audience cheer.
- New: The author's thank-you was so _____, with every word clear and well chosen, that the whole library audience laughed and cheered.
- Why: Reader's fault 8. Only 4 of the 19 adjectives start with a vowel, so the three wrong options usually could not follow 'an' and the article picked the answer. The blank no longer follows an article, so the sentence has to rule out the other 15 itself: 'every word clear and well chosen' points to eloquent, and 'laughed and cheered' keeps out 'profound'. Not changed in the first round.

### eloquent (adjective)

- Old: Kofi wrote an _____ letter to the mayor; his clear, powerful words convinced her to add bike lanes.
- New: Kofi is _____ when he writes: his letter about bike lanes was so clear and powerful that the mayor read it aloud to the whole council.
- Why: Reader's fault 8, the same 'an' giveaway. With 'an' gone, 'credible' could have fitted a letter that 'convinced' the mayor, so the letter is now read aloud for being clear and powerful, which is the word card's meaning.

### eloquent (adjective)

- Old: Her painting was so _____ that it seemed to speak, telling us clearly about her sadness without a single word.
- New: Zainab is shy in class, but when she talks about her horses the right words pour out, clear and strong, and she becomes truly _____.
- Why: Reader's fault 9. The card says eloquent is about speaking or writing; a painting 'without a single word' contradicted what the child had just learned and left 'profound' tempting. Replaced with a speaker.


## Word Power: Thinkers and Doers

### plausible (adjective)

- Old: Saying you left your homework on the kitchen table is a _____ excuse, since it happens to everyone, but my teacher still phoned home before she trusted it.
- New: 'I left my homework at home' is a _____ excuse because it could be true, but it is not worth trusting until a parent confirms it.
- Why: Reader's fault 5. 'A credible excuse, but my teacher still phoned home' made sense: her caution contrasts with either word. The sentence now says the excuse itself is 'not worth trusting' yet, which contradicts credible (believable and worth trusting), and 'could be true' is the plausible card's own wording. Also shorter.

### plausible (adjective)

- Old: My brother's story about a moose in the park was _____, since moose do wander into towns, but nobody trusted it until he showed us a photo.
- New: My brother's story about a moose in the park was _____, since moose do wander into towns, but without a photo it was not yet worth trusting.
- Why: Reader's fault 5, same reason. 'Nobody trusted it until he showed us a photo' did not stop the story being credible. 'Not yet worth trusting' does.

### advocate (verb)

- Old: You can _____ for yourself by asking a question when you are confused.
- New: When a lesson moves too fast for you, you can _____ for yourself by speaking up and asking the teacher to slow down.
- Why: Reader's fault 4. 'Verify for yourself by asking a question' fitted, because asking a question when you are confused is a way of checking. Speaking up to ask the teacher to slow down is asking for what you need, not checking a fact. Not changed in the first round.


## Word Power: Making Your Case

### assert (verb)

- Old: It is not enough to _____ that your answer is right in a firm, confident voice; you must show your work.
- New: Jamal is not sure enough to _____ that his team will win on Saturday; all he will say is that they have a good chance.
- Why: Reader's fault 1. 'Emphasize that your answer is right in a firm, confident voice' fitted just as well, and the phrase trailed awkwardly after 'right'. Replaced with a sentence about how sure the speaker is. Jamal never says his team will win, so there is nothing for him to 'emphasize'; a game on Saturday cannot be 'verified' yet; and his own team winning is not something to 'concede'.

### assert (verb)

- Old: My little sister likes to _____ that she is the boss of the backyard, and she says it so confidently that even the dog obeys.
- New: Mei did not shout or repeat herself to emphasize her point; she chose to _____ once, in a firm voice, that she had won the race.
- Why: Reader's fault 2. 'Likes to emphasize that she is the boss' was natural English and 'says it so confidently' did not rule it out. Replaced. The sentence now says outright that Mei did not emphasize, so that option contradicts it, and saying a thing once in a firm voice is asserting. Winning is not something to 'concede', and nothing is being checked ('verify').

### credible (adjective)

- Old: Dev had never lied to her before, so the teacher found him _____ when he said the bus was late.
- New: Dev's excuse about the late bus was more than plausible: he had never lied to his teacher, so she found it _____ and trusted it without checking.
- Why: Reader's fault 6. The plausible card says 'believable', so a child who chose it for 'the teacher found him believable' was following the card; the first-round fix leaned on the rule that a person cannot be plausible, which the lesson never teaches. The sentence now says the excuse was 'more than plausible' and that the teacher trusted it.

### credible (adjective)

- Old: The witness had seen the goal from two steps away, so the referee found her _____ and believed every word of her description.
- New: The other stories about the goal were only plausible, but one witness had stood two steps away, so the referee found her _____ and trusted every word.
- Why: Reader's fault 6, same reason. The other stories are 'only plausible'; the witness is set above them and trusted.

### objective (adjective)

- Old: A thermometer gives an _____ measure of how hot it is.
- New: Whether a room feels hot depends on the person, but a thermometer's reading is _____: it is the same number for everyone.
- Why: Reader's fault 8, the 'an' giveaway. The blank no longer follows an article. Feeling against a fact anyone could check is the lesson's own test for objective, and it keeps out 'credible', which would otherwise suit a thermometer. Not changed in the first round.

### biased (adjective)

- Old: My grandma is _____: she thinks all of her grandchildren are geniuses.
- New: My grandma admits she is _____ against any team that plays ours: to her, their goals are luck and ours are pure skill.
- Why: Reader's fault 7. A fond opinion of her grandchildren is 'subjective' as much as biased; nothing showed one side being favoured unfairly over another. Now there are two sides and she is unfair to one of them, and 'biased against' takes only biased. The three quiz sentences now show biased toward, in favour of and against. Not changed in the first round.

### emphasize (verb)

- Old: Doctors give many tips for staying healthy, but they _____ one above all the rest: wash your hands.
- New: The field trip note listed many details, but Ms. Clarke circled the bus time in red to _____ it, so that no parent could miss it.
- Why: Reader's fault 3. 'They advocate one above all the rest' is correct English and true of doctors and handwashing. Replaced with something nobody can speak up in support of, a bus time, and with an action that only shows importance: circling one detail among many so that it cannot be missed.


## Word Power: Nature in Motion

### phenomenon (noun)

- Old: The new dance became a _____ that everyone at school was doing.
- New: The new dance became a _____; soon everyone at school was doing it.
- Why: Reader's fault 10. People do not 'do' a phenomenon; the clause was attached to the wrong noun. Reworded as the reader suggested. No second answer was involved. Not changed in the first round.


## Reader's fault 11, not fixed: the nine noun questions

The reader is right that the noun questions (compassion, consensus, phenomenon) test the kind of word more than
its meaning, and right that it cannot be fixed by rewording. `vocab_items` uses same-kind wrong options only when
the grade has at least three other words of that kind. Grade 6 has 3 nouns, so each noun has only 2 same-kind
rivals and its wrong options come from all 39 other words, nearly always adjectives and verbs.

- No second answer fits any of the nine, so no child is marked wrong for a right answer.
- A fourth noun anywhere in Grade 6 would switch every noun question to noun-only options, but they would be the
  same three every time; six or more nouns would give some variety. Each new word needs a meaning, a word card and
  three quiz sentences, and it changes the Grade 6 word list, so it is left for the owner to decide. The other
  route is a code change.
- If nouns are added, the nine noun sentences must be read again against the other nouns.

## Still true after this round

- Jamal's assert sentence rules out 'emphasize' by meaning, not by an outright contradiction as Mei's does. A list
  of pairs never to offer together, used by `vocab_items`, is still the only certain fix for the close pairs
  listed at the top; it is a code change.
- The 14 new sentences have not yet had an independent read. Meaning Match and Spell It reuse them and were not
  reviewed.
- Checks run after the changes: `python validate_content.py` reports all 8 files valid; `python check_blanks.py`
  still lists 1 of 120 for Grade 6, the dormant volcano sentence, as before.
