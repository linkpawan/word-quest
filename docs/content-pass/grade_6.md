# Grade 6: Fill the Blank content pass

Grade 6 has 120 Fill the Blank questions (40 words, 3 quiz sentences each). 71 now differ from the original on
`main` and 49 are as they were. Round 1 changed 63, round 2 brought that to 68, and the corrections pass at the
end of this file rewrote 61 sentences, 3 of them for the first time, mainly to make them short again. Where the
sections disagree, the [Corrections](#corrections-shorter-sentences-and-the-second-readers-faults) section is
current: most of the 'New' sentences in the first two sections have since been replaced. Only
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


# Corrections: shorter sentences, and the second reader's faults

This section is current. It was written after the summary in [README.md](README.md), which reported three
problems with the pass: content changed that nobody asked to change, sentences that had grown much longer, and
faults the second independent reader still listed. Like the rest of this file it is the work of an AI editor. No
teacher has reviewed it, and the sentences below have not had an independent read.

'Old' below is the wording after the second round, which is what was in the file when this pass began.

## What was done

1. **Restore: nothing needed restoring in Grade 6.** A script compared `curriculum/grade_6.json` with its version
   on `main`, field by field. Every difference is a quiz sentence (the second, third or fourth example sentence of
   a word). No taught word, meaning, part of speech, word card, stored question, explanation or teaching panel
   differs from `main`.
2. **Shorten.** The limits were set from the sentences on `main`: no sentence longer than the original longest
   (18 words), and an average within two words of the original average (11.80, so no more than 13.80).

   | Grade 6 quiz sentences | Average words | Longest | Longer than 18 words |
   |---|---|---|---|
   | On `main` | 11.80 | 18 | 0 |
   | After the second round (before this pass) | 16.40 | 30 | 41 |
   | Now | 13.43 | 18 | 0 |

   All 41 sentences that were over the limit are rewritten. The one 18-word sentence left is an original
   ('She took a methodical approach to cleaning her room, starting with the closet and ending with the desk.').
   The average is still 1.62 words above `main`, inside the limit but not back to where it was.
3. **The second reader's faults.** Nine of the ten points are fixed; the tenth (the nine noun questions) cannot be
   fixed by rewording and is left. The table is below.

## How a short sentence keeps one answer

The task note for this pass said that the usual way to keep one answer is better wrong options, not a longer
sentence. That was not open here: Grade 6 Fill the Blank questions have no stored wrong options. `vocab_items` in
`server.py` draws them by chance from the other words of the same kind, and `server.py` was outside this pass. So
each sentence still has to shut out every word it can be offered with, and it now does it with one short clue of
one of these kinds:

- **The word card's own wording, in a few words.** 'Could be true' for plausible, 'personal taste' for subjective,
  'clear, powerful words' for eloquent, 'hundreds more kinds' for diverse.
- **A frame only the answer can fill.** 'Biased in favour of', 'biased against', 'vigilant for', 'adapt their plan
  to', 'fill us with _____ for them'.
- **A reason after a colon or 'so'.** 'The beaver was _____: it worked on its dam all night without a rest.' A
  rival that the reason does not explain cannot be defended.
- **Naming the rival**, for the two closest pairs only. Two credible sentences say 'more than plausible' and 'not
  just plausible', and one assert sentence says Mei 'did not need to emphasize it'. If the rival is drawn as an
  option, it contradicts the sentence. Plausible is taught in an earlier unit, and emphasize is on a card in the
  same unit's Learn step.

The new sentences also avoid quotation marks round a word, and 'Ms. Clarke' is now 'our teacher'. Say It Out Loud
and Write What You Hear score a quoted word together with its quotation marks (`read_score` in `server.py` keeps
the apostrophe), so a child who says or types the bare word loses it.

## Counts

- 61 sentences were rewritten in this pass: 38 only because they were over the limit, 13 that were within the limit
  and were trimmed to bring the average down, 9 for the reader's points (3 of those were also over the limit), and
  1 for a fault found in this pass (diligent).
- 59 of the 61 are shorter than before. The other 2 are originals that had to grow to close a reader's
  fault: objective (12 to 15 words) and accumulate (11 to 13).
- 10 sentences from the first two rounds were left as they were; all are 16 words or fewer.
- 71 of the 120 quiz sentences now differ from `main` and 49 are as they were. 3 were changed for the first
  time in this pass (inevitable, objective, accumulate), all for reader's points.

## The second reader's ten points

| Reader's rating | Answer | What the reader said | Done |
|---|---|---|---|
| Moderate | objective | The only clue was 'own'; eloquent and profound made sensible sentences. | Fixed: 'You love your little brother, so it is hard to be _____ about his drawings.' |
| Moderate | inevitable | Nothing said growing up cannot be avoided; profound fitted. | Fixed: 'Growing up is _____, because nobody can stay a child forever.' |
| Moderate | assert | emphasize fitted the scientists sentence. | Fixed by replacing the sentence: people long ago and the sun. |
| Moderate | accumulate | The sentence ended at the blank; deteriorate could be defended. | Fixed: '... dust and clutter will _____ in piles.' |
| Low to moderate | compassion | 'Feel _____ for them' does not shut out an adjective. | Fixed with the reader's frame: 'fill us with _____ for them'. |
| Low | plausible | subjective and biased gave sensible sentences. | Fixed: 'An explanation is _____ if it could be true, but scientists test it before trusting it.' |
| Low | assert | The Mei sentence did not say outright that she did not emphasize; long, three commas. | Fixed: it now says so, in 17 words. |
| Low, wording only | credible | 'The other stories' had nothing to refer to; stories compared with a person. | Fixed: one story, 'not just plausible but _____'. |
| Low, wording only | vigilant | Read as if a shot came every second. | Fixed: 'all game' now sits beside the goalie. |
| Known and unchanged | compassion, consensus, phenomenon | The nine noun questions test the kind of word, because Grade 6 has only 3 nouns. | Left. See 'Left as it was' below. |

## Changes

Each question is shown as the child sees it, with its length in words.


## Word Power: Big Hearts, Sharp Minds

### compassion (noun)

- Old (15 words): Reading stories about people whose lives are hard can help us feel _____ for them.
- New (13 words): Stories about people with hard lives can fill us with _____ for them.
- Why: Reader's point: 'feel _____ for them' also takes an adjective ('feel sorry for them'), so 'benevolent' could be defended. 'Fill us with _____ for them' takes only a noun, as the reader suggested.

### eloquent (adjective)

- Old (21 words): The author's thank-you was so _____, with every word clear and well chosen, that the whole library audience laughed and cheered.
- New (13 words): The author's thank-you was _____: every word was clear, strong and well chosen.
- Why: Over the limit. 'Every word was clear, strong and well chosen' is the clue that was kept, close to the word card. The blank still does not follow 'an'.

### eloquent (adjective)

- Old (26 words): Kofi is _____ when he writes: his letter about bike lanes was so clear and powerful that the mayor read it aloud to the whole council.
- New (14 words): Kofi's letter was so _____ that the mayor read its clear, powerful words aloud.
- Why: Over the limit. Same clue, 'clear, powerful words'. The bike lanes are gone, so 'relevant' has no topic to attach to.

### eloquent (adjective)

- Old (25 words): Zainab is shy in class, but when she talks about her horses the right words pour out, clear and strong, and she becomes truly _____.
- New (14 words): Shy Zainab becomes _____ when she talks about horses: the right words pour out.
- Why: Over the limit. Same speaker and the same clue, 'the right words pour out'.

### vigilant (adjective)

- Old (15 words): All afternoon at the crowded beach, the lifeguard stayed _____ for any swimmer in trouble.
- New (13 words): At the crowded beach, the lifeguard stayed _____ for any swimmer in trouble.
- Why: Within the limit; trimmed to bring the average down. 'Vigilant for any swimmer in trouble' is kept: 'diligent for' does not work.

### vigilant (adjective)

- Old (17 words): Our goalie was _____, alert to the danger of a sudden shot every second of the game.
- New (13 words): Our goalie was _____ all game, watchful and ready for any sudden shot.
- Why: Reader's point (wording): 'a sudden shot every second of the game' read as if a shot came every second. 'All game' now sits beside the goalie. 'Watchful' is the word card's own wording: it keeps out 'diligent', and also 'vulnerable', which 'the danger of a sudden shot' invited (the vulnerable sentence in this grade is about a net and shots).

### scrutinize (verb)

- Old (19 words): Before you sign up for anything online, sit with an adult and _____ the rules, reading every line slowly.
- New (14 words): Before signing up online, _____ the rules with an adult, reading every line slowly.
- Why: Over the limit. 'Reading every line slowly' is kept as the clue against 'verify'.

### scrutinize (verb)

- Old (23 words): My little brother likes to _____ every bug he finds in the garden, counting its legs and studying the pattern on its back.
- New (14 words): My little brother will _____ each bug he finds, studying its legs up close.
- Why: Over the limit. 'Studying its legs up close' is close looking, which keeps out 'conserve', and 'each bug' cannot be accumulated.

### deteriorate (verb)

- Old (19 words): The weather began to _____, with darker clouds and stronger wind every minute, so the hikers turned back early.
- New (13 words): The weather began to _____, with darker clouds and stronger wind every minute.
- Why: Over the limit. 'Darker clouds and stronger wind every minute' goes one way only, which keeps out 'fluctuate'.

### deteriorate (verb)

- Old (19 words): After many winters of ice and salt, a road will _____ until it is full of cracks and potholes.
- New (14 words): After many icy winters, a road will _____ until it is full of potholes.
- Why: Over the limit. Same road, fewer words. A road can only get worse; it cannot 'dwindle' or 'fluctuate'.

### inevitable (adjective)

- Old (13 words): Growing up is _____, but you can still keep your sense of fun.
- New (11 words): Growing up is _____, because nobody can stay a child forever.
- Why: Reader's point: nothing said that growing up cannot be avoided, so 'profound' fitted the 'but' as well. 'Because nobody can stay a child forever' now says it. This sentence was the original; it is two words shorter now.


## Word Power: Thinkers and Doers

### methodical (adjective)

- Old (23 words): Our goalie is _____ when she warms up: she does five stretches in a set order, finishing each step before starting the next.
- New (14 words): Our goalie is _____ in her warm-up: each stretch comes in a set order.
- Why: Over the limit. The set order is the only clue left, and it is what the lesson says separates methodical from diligent.

### persevere (verb)

- Old (20 words): When the math problem confused her, Nadia decided to _____, trying again and again on her own instead of quitting.
- New (14 words): The math problem confused Nadia, but she chose to _____ alone instead of quitting.
- Why: Over the limit. 'Alone' keeps out 'collaborate'; 'instead of quitting' keeps out 'concede'.

### resourceful (adjective)

- Old (21 words): Sanjay had no tools with him, but being _____, he used a stick to push his bike chain back into place.
- New (14 words): With no tools, Sanjay was _____ and fixed his bike chain with a stick.
- Why: Over the limit. No tools and a stick still show making do with what you have.

### plausible (adjective)

- Old (26 words): 'I left my homework at home' is a _____ excuse because it could be true, but it is not worth trusting until a parent confirms it.
- New (16 words): Your excuse is _____, so it could be true, but I cannot trust it without proof.
- Why: Over the limit. 'So it could be true' is the plausible card's wording and follows from no other adjective, and 'I cannot trust it' contradicts credible (worth trusting). The quoted excuse at the start is gone: Say It Out Loud and Write What You Hear score a word inside quotation marks together with the marks, so a child who says or types the bare word loses it.

### plausible (adjective)

- Old (17 words): Scientists do not trust a _____ explanation just because it could be true; they test it first.
- New (16 words): An explanation is _____ if it could be true, but scientists test it before trusting it.
- Why: Reader's point: 'subjective' and 'biased' gave true, sensible sentences. 'If it could be true' now ties the blank to the plausible card, which neither of them matches, and 'test it before trusting it' keeps out 'credible' (worth trusting).

### plausible (adjective)

- Old (27 words): My brother's story about a moose in the park was _____, since moose do wander into towns, but without a photo it was not yet worth trusting.
- New (15 words): My brother's story about a moose in town is _____ but not yet worth trusting.
- Why: Over the limit. 'Not yet worth trusting' is kept, because it is what rules out 'credible'.

### diligent (adjective)

- Old (18 words): Thanks to _____ practice, an hour of hard work every single day, Ahmed finally landed his skateboard trick.
- New (16 words): Thanks to _____ practice, an hour of hard work each day, Ahmed landed his skateboard trick.
- Why: Within the limit; trimmed to bring the average down. The clue 'an hour of hard work each day' is kept.

### diligent (adjective)

- Old (17 words): The _____ crew kept shovelling the rink without a break until every corner was clear of snow.
- New (14 words): The beaver was _____: it worked on its dam all night without a rest.
- Why: Found in this pass: the word card for 'benevolent' is a neighbour who 'shovelled snow', so 'the benevolent crew kept shovelling the rink' could be defended when benevolent is drawn. Replaced with a beaver, whose night of work without a rest shows only hard and steady work. The reason now follows a colon, so 'resourceful' and 'methodical' do not explain it.

### profound (adjective)

- Old (17 words): The science book asked a _____ question, far deeper than everyday puzzles: how did the universe begin?
- New (14 words): The book asked a _____ question, deeper than most: how did the universe begin?
- Why: Within the limit; trimmed to bring the average down. 'Deeper than most' is the clue that was kept; it keeps out 'relevant'.

### advocate (verb)

- Old (23 words): When a lesson moves too fast for you, you can _____ for yourself by speaking up and asking the teacher to slow down.
- New (14 words): You can _____ for yourself by speaking up when a lesson moves too fast.
- Why: Over the limit. Speaking up for what you need is kept; nothing is being checked, so 'verify' stays out.


## Word Power: Making Your Case

### assert (verb)

- Old (25 words): Jamal is not sure enough to _____ that his team will win on Saturday; all he will say is that they have a good chance.
- New (16 words): Jamal is not sure enough to _____ that his team will win, only that it might.
- Why: Over the limit. Same idea as before in 16 words: the sentence turns on how sure the speaker is. Jamal never says his team will win, so there is nothing for him to 'emphasize', and a future game cannot be 'verified'.

### assert (verb)

- Old (26 words): Mei did not shout or repeat herself to emphasize her point; she chose to _____ once, in a firm voice, that she had won the race.
- New (17 words): Mei chose to _____ once, firmly, that she had won; she did not need to emphasize it.
- Why: Reader's point: the old sentence did not say outright that Mei did not emphasize, so 'emphasize' could be defended, and it was long, with three commas round the blank. Now it says so in plain words: if 'emphasize' is drawn, the sentence contradicts itself. 'Once, firmly' keeps out 'verify'.

### assert (verb)

- Old (20 words): Scientists cannot simply _____ that a new idea is true and expect everyone to believe them; they must test it.
- New (15 words): Long ago, people would confidently _____ that the sun circles the Earth; they were wrong.
- Why: Reader's point: 'emphasize' fitted 'Scientists cannot simply _____ that a new idea is true'. Replaced. People stated the idea confidently and it was false: nobody can 'verify' or 'concede' a false idea, 'refute' would make them right, and there is no reason given to 'emphasize' it.

### refute (verb)

- Old (17 words): The scientist's new tests were enough to _____ the old idea: they proved that it was wrong.
- New (13 words): The new test results _____ the old idea: it was wrong all along.
- Why: Within the limit; trimmed to bring the average down. 'It was wrong all along' keeps out 'verify', as 'they proved that it was wrong' did.

### refute (verb)

- Old (20 words): To win a debate, you must _____ the other team's best argument with facts that show it cannot be right.
- New (15 words): To win a debate, _____ the other team's argument with facts that prove it wrong.
- Why: Over the limit. 'With facts that prove it wrong' is kept; it keeps out 'scrutinize' and 'concede'.

### concede (verb)

- Old (30 words): A strong writer does not pretend the other side is always wrong; when they are right, she will _____ the point and then explain why her own claim still stands.
- New (14 words): A fair writer will _____ a point when the other side is clearly right.
- Why: Over the limit. It was 30 words, the longest in the grade. 'When the other side is clearly right' keeps out 'refute', 'assert' and 'emphasize', which is what the long version was doing.

### concede (verb)

- Old (23 words): With no hope of winning after she lost her queen, the chess player decided to _____ the game and shake her opponent's hand.
- New (15 words): After losing her queen, the chess player chose to _____ the game and shake hands.
- Why: Over the limit. The handshake still shows she gave up; nobody shakes hands after they 'scrutinize' a game.

### credible (adjective)

- Old (27 words): Dev's excuse about the late bus was more than plausible: he had never lied to his teacher, so she found it _____ and trusted it without checking.
- New (15 words): Dev never lies, so his teacher found his excuse more than plausible: it was _____.
- Why: Over the limit. 'More than plausible' is kept, so 'plausible' cannot be the answer. Plausible is taught in an earlier unit.

### credible (adjective)

- Old (19 words): A doctor is a _____ expert on health because her years of training mean we can trust her answers.
- New (15 words): A doctor is a _____ expert on health: her training means we can trust her.
- Why: Over the limit. 'We can trust her' is kept; it is the 'worth trusting' half of the card.

### credible (adjective)

- Old (27 words): The other stories about the goal were only plausible, but one witness had stood two steps away, so the referee found her _____ and trusted every word.
- New (15 words): The witness stood beside the goal, so her story was not just plausible but _____.
- Why: Reader's point (wording): 'The other stories' had nothing to refer to, and stories were compared with a person. Now one story is 'not just plausible but' the blank, which still shuts out 'plausible'.

### objective (adjective)

- Old (21 words): Try to be _____ when you judge your own science project: look at the facts, not at how proud you feel.
- New (15 words): Try to be _____ when you judge your own project: look at facts, not feelings.
- Why: Over the limit. 'Look at facts, not feelings' is the lesson's own test and was kept.

### objective (adjective)

- Old (22 words): Whether a room feels hot depends on the person, but a thermometer's reading is _____: it is the same number for everyone.
- New (15 words): A thermometer's number is _____: it is the same for everyone, however hot they feel.
- Why: Over the limit. A number that is 'the same for everyone, however hot they feel' is kept, which keeps out 'credible'. No 'an' before the blank.

### objective (adjective)

- Old (12 words): It is hard to be _____ about your own little brother's drawings.
- New (15 words): You love your little brother, so it is hard to be _____ about his drawings.
- Why: Reader's point: the only clue was 'own', so 'eloquent' and 'profound' made sensible sentences. 'You love your little brother, so' now gives the reason, and it contradicts 'biased', 'subjective' and 'benevolent'. This sentence was the original; it is three words longer now.

### subjective (adjective)

- Old (17 words): Even when the judges are completely fair, art contests are _____, because each judge has personal tastes.
- New (14 words): Even with fair judges, art contests are _____, because each judge has personal tastes.
- Why: Within the limit; trimmed to bring the average down. 'Even with fair judges' still rules out 'biased'.

### subjective (adjective)

- Old (23 words): Saying that summer is the best season is a _____ statement: it is one person's feeling, not a fact that anyone could check.
- New (14 words): Calling summer the best season is a _____ statement: a feeling, not a fact.
- Why: Over the limit. 'A feeling, not a fact' is kept.

### subjective (adjective)

- Old (21 words): How good a spicy curry tastes is _____: it depends on who is eating it, and no one's opinion is wrong.
- New (14 words): Whether spicy curry tastes good is _____: it is a matter of personal taste.
- Why: Over the limit. 'Personal taste' is the card's own wording; it keeps out 'diverse' and 'ambiguous'.

### biased (adjective)

- Old (19 words): Try not to be _____ in favour of your friends when you choose partners; give everyone a fair chance.
- New (14 words): Try not to be _____ in favour of your friends when you choose partners.
- Why: Over the limit. 'Biased in favour of' takes only biased, so the second half of the sentence was not needed.

### biased (adjective)

- Old (23 words): My grandma admits she is _____ against any team that plays ours: to her, their goals are luck and ours are pure skill.
- New (15 words): Grandma is _____ against the other team: she calls their goals luck and ours skill.
- Why: Over the limit. 'Biased against' is kept, with the same example.

### verify (verb)

- Old (15 words): The coach will _____ each player's age by checking a birth certificate before the tournament.
- New (12 words): The coach will _____ each player's age by checking a birth certificate.
- Why: Within the limit; trimmed to bring the average down. 'By checking a birth certificate' is the clue; 'before the tournament' was not needed.

### verify (verb)

- Old (18 words): Scientists repeat an experiment to _____ that the first result was correct and not just a lucky accident.
- New (14 words): Before trusting a result, scientists repeat the experiment to _____ that it was correct.
- Why: Within the limit; trimmed to bring the average down. 'Verify that' still keeps out 'scrutinize', and 'before trusting a result' keeps out 'assert' and 'emphasize'.

### emphasize (verb)

- Old (20 words): The coach underlined the word 'teamwork' twice on the whiteboard to _____ it above everything else in the game plan.
- New (13 words): The coach underlined the word teamwork twice on the whiteboard to _____ it.
- Why: Over the limit. Underlining a word twice shows importance. The quotation marks round teamwork are gone, for the same reason as in the plausible excuse sentence.

### emphasize (verb)

- Old (17 words): In her speech, Aiyana repeated her most important point slowly, pausing after each word to _____ it.
- New (13 words): In her speech, Aiyana repeated her most important point slowly to _____ it.
- Why: Within the limit; trimmed to bring the average down. She has already made the point, so repeating it is emphasis, not 'assert'.

### emphasize (verb)

- Old (26 words): The field trip note listed many details, but Ms. Clarke circled the bus time in red to _____ it, so that no parent could miss it.
- New (16 words): Our teacher circled the bus time in red to _____ it, so nobody would miss it.
- Why: Over the limit. Same example. 'Ms. Clarke' became 'our teacher', which is easier to type from dictation.


## Word Power: Nature in Motion

### adapt (verb)

- Old (18 words): Good soccer players _____ their plan when the weather changes, switching to short passes on a wet field.
- New (14 words): Good soccer players _____ their plan to a wet field by making shorter passes.
- Why: Within the limit; trimmed to bring the average down. 'Adapt their plan to a wet field' takes only adapt.

### thrive (verb)

- Old (19 words): Some students _____ when they can work in a quiet corner; there, learning comes easily and their marks climb.
- New (15 words): Some students _____ when they work alone in a quiet corner, where learning comes easily.
- Why: Over the limit. 'Learning comes easily' keeps out 'persevere', and 'alone' keeps out 'collaborate'.

### thrive (verb)

- Old (19 words): Our tomato plants began to _____ once we moved them into the sun, growing tall and heavy with fruit.
- New (15 words): Our tomato plants _____ in the sun: they are tall, green and heavy with fruit.
- Why: Over the limit. 'Tall, green and heavy with fruit' shows which way it went. The move into the sun is gone, so 'adapt' has no new place to fit.

### thrive (verb)

- Old (23 words): The cold Arctic is where polar bears _____: they stay fat, strong and healthy on the seals they hunt from the sea ice.
- New (13 words): Polar bears _____ in the cold Arctic, staying fat and healthy on seals.
- Why: Over the limit. 'Fat and healthy' is kept as the clue against 'persevere' and 'dwindle'.

### dwindle (verb)

- Old (20 words): Our snack supply started to _____ halfway through the field trip; by the ride home, only two granola bars remained.
- New (13 words): Our snack supply began to _____ until only two granola bars were left.
- Why: Over the limit. 'Only two granola bars were left' is about the amount, which keeps out 'deteriorate'.

### diverse (adjective)

- Old (20 words): A coral reef is home to a _____ group of sea creatures, from tiny shrimp to sharks and sea turtles.
- New (16 words): A coral reef is home to _____ sea creatures: shrimp, sharks, turtles and hundreds more kinds.
- Why: Over the limit. 'Hundreds more kinds' restates the card ('many different kinds'), which keeps out 'vulnerable'.

### sustainable (adjective)

- Old (21 words): Our class plan to reuse paper is _____: we can keep it going year after year without using up more trees.
- New (16 words): Our plan to reuse paper is _____: it can go on for years without wasting trees.
- Why: Over the limit. 'Go on for years without wasting trees' restates sustainable.

### fluctuate (verb)

- Old (18 words): The price of strawberries tends to _____ with the seasons, dropping in June and climbing again in winter.
- New (15 words): The price of strawberries tends to _____, dropping in June and climbing again in winter.
- Why: Within the limit; trimmed to bring the average down. Dropping and climbing again is kept.

### fluctuate (verb)

- Old (19 words): When I am tired, my mood can _____, going from cheerful to grumpy and back again within an hour.
- New (15 words): When I am tired, my mood can _____ from cheerful to grumpy and back again.
- Why: Over the limit. 'And back again' is kept; it is what rules out 'deteriorate'.

### fluctuate (verb)

- Old (19 words): The number of geese on the pond seems to _____ from week to week: thirty, then five, then twenty.
- New (14 words): The number of geese on the pond can _____: thirty, then five, then twenty.
- Why: Over the limit. Thirty, five, twenty is up and down.

### conserve (verb)

- Old (24 words): Smart hikers do not race on flat ground; they _____ their energy so that none is wasted before the steepest part of the trail.
- New (15 words): Smart hikers use little energy on flat ground: they _____ it for the steep climb.
- Why: Over the limit. 'Use little energy' is the card's 'use it carefully', which keeps out 'replenish' and 'accumulate'.

### conserve (verb)

- Old (18 words): Turning down the heat at night helps _____ energy, because less of it is wasted while everyone sleeps.
- New (13 words): Turning down the heat at night helps _____ energy, so less is wasted.
- Why: Within the limit; trimmed to bring the average down. 'Less is wasted' is kept.

### replenish (verb)

- Old (20 words): After a dry winter, spring rain helps _____ the lakes and rivers, filling them back up to their usual levels.
- New (15 words): After a dry winter, spring rain helps _____ the lakes until they are full again.
- Why: Over the limit. 'Until they are full again' keeps out 'conserve'.

### replenish (verb)

- Old (16 words): Students borrow so many new books that the librarian must _____ the empty shelf every Monday.
- New (15 words): Students borrow so many books that the librarian must _____ the empty shelf every Monday.
- Why: Within the limit; trimmed to bring the average down. One word shorter ('new' dropped). 'The empty shelf' is kept; it is what keeps out 'scrutinize'.

### replenish (verb)

- Old (16 words): A tiring day drains your energy, but a good night's sleep can _____ it by morning.
- New (14 words): A tiring day drains your energy, but a good night's sleep can _____ it.
- Why: Within the limit; trimmed to bring the average down. 'By morning' was not needed. The energy is already drained, so it can only be filled again.

### accumulate (verb)

- Old (11 words): If you never tidy your room, dust and clutter will _____.
- New (13 words): If you never tidy your room, dust and clutter will _____ in piles.
- Why: Reader's point: the sentence ended at the blank, so 'deteriorate' could be defended. 'In piles' now shows that the amount grows. This sentence was the original; it is two words longer now.

### accumulate (verb)

- Old (21 words): Over many years, layers of mud _____ on the lake bottom, one on top of another, and slowly turn into rock.
- New (16 words): Over many years, layers of mud _____, one on top of another, and turn into rock.
- Why: Over the limit. 'One on top of another' is kept.


## Left as it was, and why

- **The nine noun questions (the reader's tenth point).** Grade 6 has 3 nouns, so a noun's wrong options come from
  all 39 other words and are nearly always adjectives and verbs. Rewording cannot change that. It needs more
  Grade 6 nouns, which would change the taught word list, or a change to `vocab_items`; both were outside this
  pass. No second answer fits any of the nine now that the compassion sentence is fixed.
- **The 10 sentences from the first two rounds that were already short**, one or two each for
  concede, deteriorate, diligent, dwindle, exaggerate, inevitable, persevere, phenomenon, refute, scrutinize. They were within the
  limit and no reader listed them.
- **The 49 original sentences**, apart from the three the reader listed. One of them, 'Her text message was
  ambiguous: did 'fine' mean she was happy or upset?', has a quoted word, which the read-aloud and dictation
  scoring counts with its quotation marks. It is the original wording, so it was not touched; it is noted here for
  the owner.

## Still true after this pass

- assert / emphasize and plausible / credible are still close pairs. The sentences now turn on the difference the
  word cards state, and three of them name the rival, but a strict reader may still defend 'emphasize' in the sun
  sentence or 'credible' in a plausible sentence. The certain fix is the list of pairs never to offer together,
  read by `vocab_items`, described at the top of this file. It is a code change.
- Several short clues are the word card's own wording ('could be true', 'personal taste'). Meaning Match uses the
  same sentences, so those questions are easier than before. That step was not reviewed.
- The sentences are shorter than after the second round but still longer than on `main`: an average of 13.43
  words against 11.80. Whether a sentence of 15 to 17 words is fair to type from dictation in Grade 6 has not
  been tried with a child.
- The 61 new sentences have not had an independent read, and nothing was played in the running game or heard in
  its voice.

## Checks after this pass

- `python validate_content.py`: OK, 8 files valid.
- `python check_blanks.py`: Grade 6 is 1 of 120, the dormant volcano sentence, as before.
- A script written for this pass measured the quiz sentences on `main`, before this pass and now (the table
  above) and stopped with an error unless both limits held: no sentence over 18 words, and an average within two
  words of 11.80. It also checked that each of the 120 sentences contains its word exactly once, that no blank is the
  first word, that no blank follows 'an', and that nothing but quiz sentences differs from `main`.

## Final read: the reader's clear faults applied, the rest listed for the owner

A separate AI reader read the Grade 6 quiz sentences as they stood after the corrections and after the change to the game (step 7 in [README.md](README.md)): the 71 that differ from `main`, each against the words the game can now offer with it, and the points that README.md and this file still listed as open. The reader reported 10 points, 2 rated 'clear' and 8 rated 'arguable'. The reader changed no file.

An editor (also AI) took the clear ones. For each, the editor first checked that the fault is real, and then checked the reader's replacement without taking the reader's word for it: the word is there exactly once in the same form; no other word of its kind in the grade fits the blank, `too_close` pairs apart; the English is natural and true; there is no quoted word and no figure; and it is within the grade's length limit. Both passed and went in as the reader wrote them. Neither was reworded or rejected. The arguable points were not applied; they are listed below for the owner.

### Changed in the final read (2)

**diverse** (adjective), Word Power: Nature in Motion

- Old (16 words): A coral reef is home to diverse sea creatures: shrimp, sharks, turtles and hundreds more kinds.
- New (16 words): The fish on the coral reef were so diverse that no two we saw looked alike.
- Why: The fault is real. 'A coral reef is home to vulnerable sea creatures: shrimp, sharks, turtles and hundreds more kinds.' is true and natural, and vulnerable is drawn in about 1 play in 6. A list after a colon suits any adjective that describes the creatures, so only 'hundreds more kinds' pointed to diverse, and it did so by repeating the card ('many different kinds'). In the new sentence the result, 'no two we saw looked alike', is one that only diverse explains. Read against all 18 other adjectives: none fits.

**ambiguous** (adjective), Word Power: Big Hearts, Sharp Minds

- Old (13 words): Her text message was ambiguous: did 'fine' mean she was happy or upset?
- New (15 words): Her text message was ambiguous: the word fine could mean she was happy or upset.
- Why: The fault is real, and it is about marking, not a second answer. The sentence held a quoted word, and `read_score` in `server.py` keeps a quotation mark as part of the word. Run through the scorer's rule, a perfect answer typed or said without the marks scored 92, with 'fine' listed as missed; the new sentence scores 100. The sentence was as on `main`, and it is the one that 'Left as it was, and why' above notes for the owner. Read against all 18 other adjectives: none fits, because only ambiguous is explained by a word that could mean two things.

### For the owner: the reader's arguable points, not applied (8)

These are the reader's points and suggested sentences, as the reader gave them. None was applied, and the editor did not read the suggested sentences against the other words of the grade. A script checked their form only: each sentence quoted is in the lesson file as quoted; each suggested sentence holds its word once, has no figure and no quoted word, and is within the limit of 18 words. If every suggested sentence were taken, the longest sentence in the grade would be 18 words and the average 13.52, still inside both limits.

1. **vigilant** (Word Power: Big Hearts, Sharp Minds): Our goalie was vigilant all game, watchful and ready for any sudden shot.
   - Reader's point: Second answer can be defended: diligent. "Our goalie was diligent all game, watchful and ready for any sudden shot." is correct and sensible; the added phrase describes the goalie further and does not contradict hard-working and steady. Round 1 judged that diligent fitted the main version ("watching the puck every second"), and this wording says the same thing. Vigilant is still the better answer, because "watchful" is the first word of its card meaning, which also gives Meaning Match away.
   - Reader's suggested sentence: Our goalie stayed vigilant for any sudden shot, even when the puck was far away.

2. **subjective** (Word Power: Making Your Case): Even with fair judges, art contests are subjective, because each judge has personal tastes.
   - Reader's point: Second answer can be defended: biased, taught in the same unit and not a too_close pair. "Even with fair judges, art contests are biased, because each judge has personal tastes." reads as the familiar claim that even fair-minded judges lean toward what they like. "Even with" sets up exactly that surprise, so it does not rule biased out the way the change list says. A teacher can answer that biased means unfair and the judges are called fair, so this is not clear-cut.
   - Reader's suggested sentence: Art contests are subjective: two fair judges can look at one painting and disagree.

3. **plausible** (Word Power: Thinkers and Doers): My brother's story about a moose in town is plausible but not yet worth trusting.
   - Reader's point: Second answer can be defended: eloquent. "My brother's story about a moose in town is eloquent but not yet worth trusting." is a sensible contrast (well told, but not yet to be trusted). When the sentence was shortened it lost the clause that pointed to plausible ("since moose do wander into towns"), so only the contrast is left, and a contrast accepts any good quality of a story.
   - Reader's suggested sentence: Moose do wander into towns, so my brother's story about one on our street is plausible.

4. **eloquent** (Word Power: Big Hearts, Sharp Minds): Kofi's letter was so eloquent that the mayor read its clear, powerful words aloud.
   - Reader's point: Second answer can be defended: profound. "Kofi's letter was so profound that the mayor read its clear, powerful words aloud." is natural English; a deep, serious letter is one a mayor would read aloud. The only thing that points to eloquent is "clear, powerful", which is the card meaning ("clearly and powerfully") almost word for word, so it also gives Meaning Match away.
   - Reader's suggested sentence: Kofi's letter was eloquent: he found exactly the right words to change the mayor's mind.

5. **scrutinize** (Word Power: Big Hearts, Sharp Minds): Before signing up online, scrutinize the rules with an adult, reading every line slowly.
   - Reader's point: Second answer can be defended: verify, which is not a too_close pair. "Before signing up online, verify the rules with an adult, reading every line slowly." is what a parent would say, and reading every line slowly is also a way of checking. The README says wording is what separates this pair; here it does not quite.
   - Reader's suggested sentence: Before signing up online, scrutinize the rules with an adult, line by line, for hidden costs.

6. **plausible** (Word Power: Thinkers and Doers): An explanation is plausible if it could be true, but scientists test it before trusting it.
   - Reader's point: The sentence is the card meaning in sentence form: the card says "believable; could be true" and the sentence says "plausible if it could be true". In Meaning Match ("What does plausible mean here?") the right option can be picked by matching the three words. No rival fits. The clue was needed to keep credible out, and credible is no longer offered. The same pattern, less word for word, is in refute ("facts that prove it wrong"), subjective ("a matter of personal taste"), scrutinize ("looking closely"), advocate ("speaking up") and the two diligent sentences ("hard work"); I have not listed those separately.
   - Reader's suggested sentence: Nobody could be sure, but the idea that a fox took the eggs seemed plausible to us.

7. **plausible** (Word Power: Thinkers and Doers): Your excuse is plausible, so it could be true, but I cannot trust it without proof.
   - Reader's point: Repeats the card meaning word for word ("could be true"), so Meaning Match is answered by matching. It is also not something a person would say: "plausible, so it could be true" explains the word with its own meaning. No rival fits. The clue was there to keep credible out, which is no longer offered.
   - Reader's suggested sentence: A flat tire is a plausible reason for being late; a dragon on the road is not.

8. **objective** (Word Power: Making Your Case): Try to be objective when you judge your own project: look at facts, not feelings.
   - Reader's point: "Look at facts, not feelings" is the card meaning ("based on facts, not on feelings or opinions") nearly word for word, so Meaning Match is answered by matching. As a Fill the Blank question it is sound and natural, and no rival fits; this matters only if the Meaning Match use counts.
   - Reader's suggested sentence: Try to be objective when you judge your own project: mark it as a stranger would.

### Checks for the final read

- A script written for this read stops with an error unless all of this holds for Grade 6: no quiz sentence is longer than 18 words (the longest is 18); the average is within two words of the 11.8 on `main` (it is 13.44, and was 13.43 before this read; the limit is 13.80); the only values that differ from the last commit are the 2 sentences above; each of the 120 quiz sentences holds its word exactly once, none holds a figure and no two are the same. 72 of the 120 differ from `main`.
- `python validate_content.py`: OK: 8 file(s) valid.
- `python check_blanks.py`: Grade 6 is 1 of 120, the dormant volcano sentence, as before.
- Both commands read all eight lesson files. Kindergarten to Grade 3 were being edited by another editor at the same time, so the validator's result is for those files as they stood then.
- This section closes one item above: the quoted word in the ambiguous sentence, noted under 'Left as it was, and why'. [README.md](README.md) was not edited in this read and still lists that sentence under "Also true of the files now"; its tables also still give Grade 6 as 71 sentences that differ from `main` and an average of 13.43.
- Not done: no independent reader has read the 2 new sentences. `test_game.py` and `test_starter.py` were not run in this read. Nothing was played in the game or heard in its voice, and no teacher has reviewed it.
