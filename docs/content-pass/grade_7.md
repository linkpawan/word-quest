# Grade 7: Fill the Blank content pass

83 of the 120 Fill the Blank sentences now differ from the original file (`main`); 37 are as they were. Only `curriculum/grade_7.json` was edited, and only quiz sentences inside it: every taught word, meaning, part of speech and word card is the original. This file is a history in three parts: round 1 (74 sentences changed), 'Second round' (81 changed, and one taught word replaced), and 'Corrections' at the end, which put the word back, cut the sentences to 17 words or fewer and is the state of the file now. Where an earlier part disagrees with 'Corrections', 'Corrections' is right: most 'New' sentences in the first two parts have since been replaced by shorter ones.

## How to read this list

The game does not store a Fill the Blank question with its options. `vocab_items` in `server.py` blanks one of a word's example sentences (any but the first, which is the word card) and draws the three wrong options at random from every other Grade 7 vocabulary word of the same part of speech: 20 adjectives, 12 verbs, 8 nouns. So the wrong options cannot be chosen per question in the lesson file. Each sentence below was checked against every word it can be offered with, and rewritten where another one fitted. The keyed answer, the word's meaning, its part of speech and its word-card sentence are unchanged.

The same sentences are also used by Meaning Match and Spell It, so those steps show the new wording too.

Pairs that are close in meaning and share a pool, so they can still be offered together: alleviate / mitigate, ubiquitous / prevalent, substantial / significant, impartial / equitable, coherent / articulate. Their sentences now turn on the difference the word cards state.

## Academic Words I

### ubiquitous (adjective)

- Old: Recycling bins are _____ in our school; there is one in every classroom.
- New: Recycling bins are more than just common in our school; they are _____, with one in every single classroom.
- Why: 'prevalent' (common) fitted as well. The sentence now says 'more than just common', so only 'found everywhere' fits.

### ubiquitous (adjective)

- Old: In late spring, mosquitoes seem _____ at the cottage.
- New: Mosquitoes are rare at the cottage in April, common in May and _____ by late June, when they are on every path and in every room.
- Why: 'prevalent' and 'tenacious' both fitted the short sentence. The rare, common, ... ladder now needs a word stronger than common.

### ubiquitous (adjective)

- Old: Phones have become so _____ that the library added more charging stations.
- New: Phones were once unusual at school and then common; now they are so _____ that the library has a charging station at every table.
- Why: 'prevalent' and 'significant' fitted. 'Then common; now ...' rules out a word that only means common.

### pragmatic (adjective)

- Old: Instead of arguing about the perfect plan, Ravi suggested a _____ solution we could start today.
- New: Instead of arguing about the perfect plan, Ravi suggested a _____ solution: not ideal, but simple enough to start today.
- Why: 'comprehensive', 'coherent' and 'compelling' solution all fitted. 'Not ideal, but simple enough to start' points only to practical.

### pragmatic (adjective)

- Old: My _____ aunt packs snacks, a charger, and a map before every road trip.
- New: My aunt is _____: before a road trip she skips the fancy plans and packs what we will really need, like snacks, a charger, and a map.
- Why: Any adjective for a person fitted ('tenacious', 'skeptical', 'articulate' aunt). The sentence now shows the practical choice.

### pragmatic (adjective)

- Old: The coach took a _____ approach and played the rested goalie in the final period.
- New: Our star goalie was exhausted, so the coach took a _____ approach and played the rested backup in the final period.
- Why: 'comprehensive', 'coherent' or 'skeptical' approach fitted. The tired star and rested backup now show a realistic choice.

### tenacious (adjective)

- Old: The _____ little weed kept growing through the crack in the sidewalk.
- New: We pulled it out three times, but the _____ little weed kept growing back through the crack in the sidewalk.
- Why: 'ubiquitous' and 'prevalent' fitted a weed. 'Pulled it out three times ... kept growing back' shows refusing to give up.

### tenacious (adjective)

- Old: Ms. Arsenault was _____ about answering every question until the whole class understood.
- New: Ms. Arsenault was _____: she explained fractions a fourth and then a fifth time, and would not stop until the whole class understood.
- Why: 'comprehensive about answering every question' fitted, and so did 'articulate'. Repeating until it works shows only persistence.

### skeptical (adjective)

- Old: Scientists stay _____ until an experiment has been repeated many times.
- New: Scientists stay _____ of a surprising result until the experiment has been repeated many times.
- Why: 'impartial', 'pragmatic' and 'tenacious' fitted 'Scientists stay ___ until'. 'Skeptical of a surprising result' names the doubt.

### articulate (adjective)

- Old: Mei was so _____ in the debate that the judges understood every point.
- New: Mei was so _____ in the debate that she put even her most complicated idea into a few clear words.
- Why: 'coherent' and 'compelling' fitted 'the judges understood every point'. Putting an idea into clear words is the skill the word names.

### articulate (adjective)

- Old: Writing a draft first helped me become more _____ about my feelings.
- New: I used to struggle to find the right words, but writing a draft first helped me become more _____ about my feelings.
- Why: 'coherent', 'pragmatic' and 'skeptical about my feelings' fitted. 'Find the right words' now decides it.

### articulate (adjective)

- Old: An _____ letter to the council convinced them to fix the crosswalk.
- New: An _____ letter to the council explained the danger so clearly that they agreed to fix the crosswalk.
- Why: 'An anecdotal' or 'an impartial' letter could also convince a council. 'Explained ... so clearly' now decides it.

### substantial (adjective)

- Old: Rain caused _____ damage to the gardens along the river.
- New: The storm left a _____ pile of broken branches, taller than the fence, in the gardens along the river.
- Why: 'significant' and 'unprecedented' damage fitted. The sentence is now about size (a pile taller than the fence), which 'important' does not fit.

### substantial (adjective)

- Old: Mateo made _____ progress on his science project over the weekend.
- New: Mateo's science project needed a _____ stack of cardboard, enough to fill the back of the van.
- Why: 'significant progress' is at least as natural as 'substantial progress'. Now about an amount, which 'important or meaningful' does not fit.

### alleviate (verb)

- Old: Opening the windows helped _____ the stuffy heat in the portable.
- New: Opening the windows helped _____ the dizzy, stuffy feeling we all had in the hot portable.
- Why: 'mitigate the stuffy heat' fitted. The object is now a discomfort people feel, which matches the card for alleviate (a problem or pain), not mitigate (harm).

### alleviate (verb)

- Old: The city added two more buses to _____ crowding during rush hour.
- New: Stretching before bed can _____ the ache in your legs after a long hike.
- Why: 'mitigate crowding' fitted equally. Now about easing an ache, the 'pain' sense on the alleviate card.

### mitigate (verb)

- Old: The farmers built a windbreak of spruce trees to _____ soil loss.
- New: The farmers built a windbreak of spruce trees to _____ the harm that strong winds do to their soil.
- Why: 'alleviate soil loss' fitted. 'The harm that strong winds do' matches the card for mitigate (reduce the harm of something).

### mitigate (verb)

- Old: An honest apology helped _____ the hurt feelings after the argument.
- New: An honest apology cannot undo unkind words, but it can _____ the harm they do to a friendship.
- Why: 'alleviate the hurt feelings' fitted better than the answer. Now about reducing harm that cannot be undone.

## Academic Words II

### coherent (adjective)

- Old: After the long bus ride, I was too sleepy to give a _____ answer.
- New: After the long bus ride, I was too sleepy to give a _____ answer; my sentences did not connect to each other at all.
- Why: 'comprehensive', 'compelling' and 'substantial' answer fitted. 'Did not connect to each other' points to logical and connected.

### coherent (adjective)

- Old: The group turned their scattered notes into a _____ presentation.
- New: The group turned their scattered notes into a _____ presentation in which each idea led clearly to the next.
- Why: 'compelling' and 'comprehensive' presentation fitted. 'Each idea led clearly to the next' now decides it.

### coherent (adjective)

- Old: A _____ plan for the bake sale listed who would bring what and when.
- New: Our first plan for the bake sale was a jumble of unrelated ideas, so we rewrote it as a _____ one with every step in a logical order.
- Why: 'comprehensive' fitted better than the answer ('listed who would bring what and when'), and 'pragmatic' fitted too. Now jumble against logical order.

### significant (adjective)

- Old: Learning to skate backward was a _____ step for our new player.
- New: Learning to skate backward took only an afternoon, but it was a _____ day for our new player, one she still talks about.
- Why: 'a substantial step' fitted (the card says substantial is large in importance). A day can be meaningful but not large.

### significant (adjective)

- Old: There was a _____ drop in litter after the school added more bins.
- New: The drop in litter was small, but it was _____ to the eco-club: it meant that the new bins were starting to work.
- Why: 'a substantial drop' fitted equally. 'Small, but ...' rules out large; 'it meant' points to meaningful.

### comprehensive (adjective)

- Old: The doctor did a _____ check-up before the sports season.
- New: The doctor did a _____ check-up before the sports season, testing everything from my eyesight to my reflexes.
- Why: 'substantial', 'significant' or 'pragmatic' check-up fitted. 'Testing everything from ... to ...' shows complete.

### comprehensive (adjective)

- Old: Our class made a _____ map of every tree in the schoolyard.
- New: Our class map of the schoolyard is _____: it leaves out nothing, not even the smallest sapling.
- Why: 'a substantial map' and 'a coherent map' fitted. 'Leaves out nothing' is what the word means.

### comprehensive (adjective)

- Old: The _____ review covered every unit we studied this term.
- New: The review was only two pages long, but it was _____: it covered every unit we studied this term.
- Why: 'The substantial review' fitted. 'Only two pages long, but ...' rules out large and keeps complete.

### contradict (verb)

- Old: The witness's second story seemed to _____ her first one.
- New: First the witness said the car was red, and later she said it was blue, so her second story seemed to _____ her first one.
- Why: 'corroborate' (the opposite meaning) and 'discredit' fitted equally. The red and blue stories now show they disagree.

### contradict (verb)

- Old: It is polite to wait until someone finishes before you _____ them.
- New: Even when you are sure a speaker is wrong, it is polite to wait until she finishes before you _____ her by saying the opposite.
- Why: 'discredit them' and 'acknowledge them' fitted. 'Sure a speaker is wrong ... saying the opposite' now decides it.

### contradict (verb)

- Old: The temperature readings _____ the idea that the pond is warming.
- New: The two reports _____ each other: one says the pond is warming, and the other says it is cooling.
- Why: 'corroborate' and 'discredit the idea' fitted equally. Two reports that say opposite things can only contradict each other.

### justify (verb)

- Old: The council had to _____ the new parking fees at the public meeting.
- New: Angry drivers wanted reasons, so the council had to _____ the new parking fees at the public meeting.
- Why: 'allocate the new parking fees' and 'acknowledge' them fitted. 'Wanted reasons' points to giving good reasons.

## Words for Arguments and Evidence

### contend (verb)

- Old: Our debate team will _____ that recess should be longer.
- New: The other team disagrees, but our debate team will _____ that recess should be longer.
- Why: 'acknowledge that' and 'infer that' fitted the same slot. A team that is opposed argues its claim; it does not admit or work it out from clues.

### contend (verb)

- Old: Critics _____ that the new rink is too expensive for a small town.
- New: The mayor says the price is fair, but critics _____ that the new rink is too expensive for a small town.
- Why: 'Critics acknowledge that' and 'infer that' fitted. The mayor's opposite view makes it a claim being argued.

### contend (verb)

- Old: I _____ that my dog is the smartest on the street, and I have proof.
- New: My neighbours all argue for their own pets, but I _____ that my dog is the smartest on the street, and I have proof.
- Why: 'I infer that' and 'I acknowledge that' fitted. The rival claims from the neighbours make it an argument.

### acknowledge (verb)

- Old: Liam had to _____ that his sister had won the chess game fairly.
- New: Though he hated losing, Liam had to _____ that his sister had won the chess game fairly.
- Why: 'infer that' and 'contend that' fitted. 'Though he hated losing' shows he is admitting something true.

### acknowledge (verb)

- Old: At the banquet, the coach paused to _____ the volunteers who ran the canteen.
- New: At the banquet, the coach paused to _____ that the season would have failed without the volunteers who ran the canteen.
- Why: The old sentence used the 'thank in public' sense, which is not the meaning on the word card, and 'discredit' and 'allocate the volunteers' fitted its grammar. Now the taught sense: to accept that something is true.

### acknowledge (verb)

- Old: It is hard to _____ a mistake, but it helps friends trust you.
- New: It is hard to _____ a mistake and say 'I was wrong,' but it helps friends trust you.
- Why: 'It is hard to justify a mistake' is a natural sentence too. Saying 'I was wrong' is admitting, not giving reasons.

### discredit (verb)

- Old: One false fact can _____ an entire report.
- New: One false fact can _____ an entire report, because readers stop trusting everything else in it.
- Why: 'contradict an entire report' fitted. 'Readers stop trusting' is what discredit means.

### discredit (verb)

- Old: The flyer tried to _____ the other candidate without giving any proof.
- New: The flyer tried to _____ the other candidate: it called her dishonest, with no proof, so that voters would stop trusting her.
- Why: 'contradict the other candidate without giving any proof' fitted equally. The aim, that voters stop trusting her, now decides it.

### discredit (verb)

- Old: Doctors worked for years to _____ the old belief that 'bad air' caused most diseases.
- New: Doctors worked for years to _____ the old belief that 'bad air' caused most diseases, until almost nobody trusted it any more.
- Why: 'corroborate' and 'justify the old belief' fitted for a child who does not know the history. The ending shows the belief lost its trust.

### corroborate (verb)

- Old: The weather records _____ the farmer's memory of the dry summer.
- New: The weather records _____ the farmer's memory of the dry summer: they show almost no rain that July.
- Why: 'contradict' and 'discredit' fitted equally; nothing said whether the records agreed. Now they plainly agree.

### corroborate (verb)

- Old: Before publishing, the reporter needed a second source to _____ the claim.
- New: Before publishing, the reporter found a second witness whose matching account could _____ the claim.
- Why: 'justify', 'discredit' and 'contradict the claim' fitted. A second, matching account is support with more evidence.

### corroborate (verb)

- Old: Tracks in the snow seemed to _____ our guess that a fox had visited.
- New: Fresh fox tracks in the snow seemed to _____ our neighbour's story that a fox had visited in the night.
- Why: 'contradict', 'discredit' and 'justify our guess' fitted. Fox tracks can only support a story about a fox.

### reputable (adjective)

- Old: The museum is _____, so we trusted the dates on the display.
- New: The museum is _____, known across the country for careful research, so we trusted the dates on the display.
- Why: 'impartial', 'comprehensive' or 'significant' museum fitted. 'Known across the country for careful research' is a good reputation.

### impartial (adjective)

- Old: An _____ judge listens to both sides before deciding.
- New: An _____ judge has no favourite and listens to both sides before deciding.
- Why: 'An equitable judge' (also 'fair' on its card) fitted. 'Has no favourite' is not favouring one side.

### impartial (adjective)

- Old: We asked an _____ classmate to count the votes.
- New: We asked an _____ classmate, one who was not running and had no friend in the race, to count the votes.
- Why: 'an equitable', 'an inclusive' or 'an articulate' classmate fitted. The added detail shows someone with no side.

### impartial (adjective)

- Old: It is hard to be _____ about your best friend's art project.
- New: When you are judging a contest, it is hard to be _____ about your best friend's art project, because you want her to win.
- Why: 'skeptical about' fitted just as well. Judging and wanting a friend to win make it about favouring a side.

### anecdotal (adjective)

- Old: _____ reports of a cougar sighting made the park rangers look for tracks.
- New: The reports of a cougar were only _____, a few hikers' stories with no photos, so the park rangers went to look for tracks.
- Why: Almost any adjective fitted before 'reports' ('reputable', 'compelling', 'unprecedented', 'substantial'). 'A few hikers' stories with no photos' decides it.

### anecdotal (adjective)

- Old: The article mixed _____ stories with real survey data.
- New: Part of the article's evidence was _____, just stories from the writer's friends, and part was real survey data.
- Why: 'compelling stories' and 'significant stories' fitted. Personal stories are now set against research.

### anecdotal (adjective)

- Old: Grandma's cure for hiccups is _____, but she swears it works.
- New: The proof for Grandma's hiccup cure is _____: it worked once on Uncle Dev, and nobody has ever tested it properly.
- Why: 'obsolete, but she swears it works' fitted well. One personal story and no test is what the word means.

### compelling (adjective)

- Old: Ahmed made a _____ case for adding a quiet room to the library.
- New: Ahmed made a _____ case for adding a quiet room to the library; by the end, even the doubtful teachers were convinced.
- Why: 'coherent', 'comprehensive', 'pragmatic' and 'substantial' case fitted. Convincing the doubters is what compelling means.

### compelling (adjective)

- Old: Without _____ reasons, the principal will not change the schedule.
- New: Our reasons for changing the schedule were true but not _____: the principal listened politely and was still not convinced.
- Why: 'substantial', 'significant', 'coherent' and 'pragmatic reasons' fitted. 'Still not convinced' now decides it.

### fallacy (noun)

- Old: Liam spotted the _____ in the ad: one happy customer does not prove the product works.
- New: Liam spotted a _____ in the ad's reasoning: one happy customer does not prove that the product works.
- Why: 'spotted the propaganda in the ad' fitted very well. 'A ___ in the ad's reasoning' takes a countable mistake in reasoning, not 'propaganda'.

### fallacy (noun)

- Old: In the debate, Zainab pointed out the _____ in her opponent's argument.
- New: In the debate, Zainab pointed out a _____ in her opponent's argument: his facts did not actually lead to his conclusion.
- Why: 'the premise' and 'the propaganda in her opponent's argument' fitted. The added clause describes a mistake in reasoning.

### premise (noun)

- Old: If the _____ is false, the whole argument falls apart.
- New: If the _____ at the start is false, the whole argument built on it falls apart.
- Why: 'If the rebuttal is false' and 'if the perspective is false' fitted. 'At the start ... built on it' points to the idea an argument rests on.

### premise (noun)

- Old: Our science fair project started from the _____ that plants grow toward light.
- New: Our science fair project started from one _____, that plants grow toward light, and every test we ran was built on that idea.
- Why: 'started from the perspective that' fitted. 'Every test was built on that idea' is a base, not a point of view.

### rebuttal (noun)

- Old: Her calm _____ showed that the cost of the trip had been overestimated.
- New: When a classmate said the trip was too expensive, Dana's calm _____ showed that the cost had been overestimated.
- Why: 'Her calm perspective showed that' fitted. The sentence now has a claim that the reply argues against.

### rebuttal (noun)

- Old: A good essay includes a counterargument and a strong _____.
- New: A good essay states a counterargument and then answers it with a strong _____.
- Why: 'a strong premise' and 'a strong perspective' fitted the list. 'Answers it with' needs a reply.

## Words for Change and Community

### renewable (adjective)

- Old: Our school's solar panels provide _____ power for the gym lights.
- New: Our school's solar panels provide _____ power for the gym lights, because sunlight never runs out.
- Why: 'substantial power' and 'significant power' fitted. 'Never runs out' is what renewable means.

### repercussion (noun)

- Old: The council did not expect the _____ of closing the bridge for a month.
- New: The council did not expect the _____ of closing the bridge for a month: shops across the river lost most of their customers.
- Why: 'the initiative of closing the bridge' could be argued. The added result shows an unwanted later effect.

### equitable (adjective)

- Old: An _____ way to share the pizza is to give hungrier kids an extra slice.
- New: An _____ way to share the pizza is not the same slice for everyone, but a bigger slice for the kids who are hungriest.
- Why: 'An impartial way' and 'an inclusive way' fitted. Unequal shares by need are equitable; they are not impartial.

### equitable (adjective)

- Old: The school wants _____ access to laptops for students who do not have one at home.
- New: It would not be _____ to give every class the same number of laptops, because some classes have far more students without one at home.
- Why: 'inclusive access', 'comprehensive access' and 'substantial access' fitted. Same for all against need now decides it.

### equitable (adjective)

- Old: Splitting the chores in an _____ way stopped the arguments at home.
- New: Splitting the chores in an _____ way, with the older kids taking the harder jobs, stopped the arguments at home.
- Why: 'an impartial way' and 'an inclusive way' fitted. Giving harder jobs to older kids is fair by need.

### inclusive (adjective)

- Old: The club made its rules more _____ so new students could join any time.
- New: The club made its rules more _____ so that nobody, not even a student who arrives in May, is left out.
- Why: 'more equitable', 'more pragmatic' and 'more coherent' rules fitted. 'Nobody ... is left out' is what inclusive means.

### inclusive (adjective)

- Old: An _____ classroom celebrates holidays from many cultures.
- New: An _____ classroom celebrates holidays from many cultures so that every student feels they belong.
- Why: 'An equitable classroom' and 'an impartial classroom' fitted. 'Every student feels they belong' now decides it.

### inclusive (adjective)

- Old: Mila made the game more _____ by explaining the rules to the younger kids.
- New: Mila made the game more _____ by explaining the rules to the younger kids so that they could play too.
- Why: 'more equitable' and 'more coherent' fitted. 'So that they could play too' shows bringing people in.

### prevalent (adjective)

- Old: Spruce and fir trees are _____ in the northern forest.
- New: In the northern forest, spruce trees are far more _____ than maples: you might pass a hundred spruce before you see one maple.
- Why: 'ubiquitous', 'significant' and even 'renewable' fitted. A comparison of how often you meet each tree fits common, not 'found everywhere'.

### prevalent (adjective)

- Old: The survey showed that worry about tests is _____ among students.
- New: The survey showed that worry about tests is _____ among students: about six in ten said they feel it often.
- Why: 'ubiquitous', 'significant' and 'substantial among students' fitted. Six in ten is common but not everywhere.

### prevalent (adjective)

- Old: That slang word was _____ last year, but now nobody uses it.
- New: That slang word was far more _____ last year, when you heard it in most hallways; now nobody uses it.
- Why: 'ubiquitous last year' fitted. 'Far more ... in most hallways' fits common, not 'found everywhere'.

### unanimous (adjective)

- Old: The judges made a _____ decision to give Arjun first prize.
- New: All five judges agreed, so it was a _____ decision to give Arjun first prize.
- Why: 'a significant', 'a pragmatic' or 'a compelling decision' fitted. 'All five judges agreed' now decides it.

### unanimous (adjective)

- Old: For once, our family's choice of pizza toppings was _____.
- New: Tonight our family's choice of pizza toppings was _____: all five of us voted for mushrooms.
- Why: 'For once ... was unprecedented' fitted well, and 'equitable' and 'pragmatic' fitted. 'For once' is gone and everyone's vote is shown.

### unanimous (adjective)

- Old: Support for the new library was not _____; two council members voted against it.
- New: Support for the new library was not _____: eight council members voted for it, but two voted against.
- Why: 'not substantial' and 'not significant' could be argued. Eight votes for is substantial support, so only 'not unanimous' is true.

### unprecedented (adjective)

- Old: Winning three championships in a row was _____ for our small school.
- New: No team from our small school had ever won three championships in a row, so the win was _____.
- Why: 'significant for our small school' fitted. 'No team ... had ever' is never having happened before.

### unprecedented (adjective)

- Old: The museum had _____ crowds on the day the dinosaur exhibit opened.
- New: The museum had _____ crowds on the day the dinosaur exhibit opened: in eighty years, the line had never reached the street before.
- Why: 'substantial crowds' and 'significant crowds' fitted. 'Never ... before' now decides it.

### unprecedented (adjective)

- Old: Moving schools in the middle of the year was an _____ change for Ali.
- New: Ali had attended one school since kindergarten, so moving in the middle of the year was an _____ change for him.
- Why: Only the word 'an' kept out 'significant' and 'substantial'. The sentence now gives the reason: it had never happened to him.

## Second round: fixes after an independent read

An independent reader went through the Fill the Blank questions after the first round and listed 34 faults:
6 clear, 14 arguable, 11 weak and 3 small ones where no other option fits but the question tests the wrong
thing. All 34 were accepted; none was rejected.

- 31 quiz sentences were rewritten. 24 of them had already been changed in the first round and 7 had not, so
  81 of the 120 Fill the Blank sentences now differ from the original file.
- 3 faults (14, 15 and 16, the mitigate sentences) needed no rewrite, because the word they clashed with is
  no longer in the grade.
- One taught word was replaced, which the first round did not do: **alleviate is now evaluate**.

'Old' below is the sentence as it stood after the first round.

### alleviate is replaced by evaluate (faults 1, 2, 3, 14, 15, 16)

The reader is right, and so is the reader's remedy. Mitigate and alleviate are both verbs, so the game offers
one as a wrong option for the other in about 27 of 100 questions. As the reader notes, dictionaries define
mitigate as 'to make less severe or painful: alleviate'. 'Mitigate the stress', 'mitigate the ache' and
'alleviate the damage' are all correct English, and the first round only separated them by repeating a word
from each card ('pain', 'harm'), which is a difference between the two cards and not between the two words.
No wording fixes that.

The reader named two lasting fixes: a list in `vocab_items` (`server.py`) of pairs never to offer together, or
replacing one of the two words. `server.py` is outside this pass, so one word is replaced. Mitigate stays
because the lesson's writing task asks for it ('Use the word mitigate in a sentence'); alleviate goes.

- Word: alleviate -> evaluate (verb)
- Meaning: 'to make a problem or pain less severe' -> 'to judge how good or useful something is'
- Word card: 'A cold cloth helped alleviate his headache.' -> 'Coaches evaluate each player at tryouts before
  they pick the team.'
- Why evaluate: it is not taught in any other grade (`validate_content.py` checks this), it is a word that
  rubrics and assignment instructions use often, and no other Grade 7 verb is close to it in meaning. It was
  read against the 33 quiz sentences of the other eleven verbs and fits none of them; its own three sentences
  are listed below.
- The three mitigate sentences (helmet, windbreak, apology) are unchanged. With alleviate gone, no other verb
  fits them.
- If the owner would rather keep alleviate: add the never-offer-together pair in `vocab_items` and restore the
  four alleviate lines from the first round. Either fix works; both together are not needed.

### What is new in the approach

- **A rival is ruled out by the sentence, not by its card.** The first round leaned on the difference between
  two word cards. The reader showed that this does not hold when both words are true of the sentence. Each new
  sentence now says something that makes the rival false: the plan 'would favour nobody' (so it is impartial,
  and 'not impartial' is wrong), the game 'was not fair' (so not equitable), spruce is 'not on every' hillside
  (so not ubiquitous), the sticks are 'worth nothing' (so not significant).
- **equitable / inclusive / impartial.** All three inclusive sentences now set including people against being
  fair, because 'fair to everyone' fits almost any kind act. Both rewritten impartial sentences ignore need on
  purpose (the coin 'does not care who needs the luck more'), which is the part of the equitable card that
  impartial lacks.
- **prevalent / ubiquitous.** No more 'far more _____': the reader is right that people compare ubiquitous.
  Each prevalent sentence now says in plain words that the thing is not everywhere ('not on every one', 'the
  rest hardly ever do', 'though not everywhere').
- **substantial / significant.** 'A significant pile' or 'stack' can mean a sizeable one. The substantial
  sentences no longer use that frame; they describe a helping of food, or a pile of sticks that are said to be
  worth nothing.
- **'a' or 'an' before the blank.** Used as a second lock, never as the only one: 'an' before articulate,
  impartial, equitable, inclusive and unprecedented (twice), 'a' before comprehensive (twice). Six other
  adjectives can follow 'an' and twelve can follow 'a', so the meaning still has to decide. The one question
  the article answered alone (initiative) no longer has 'an'.
- **One sentence names a rival word.** The classroom sentence for inclusive contains 'equitable' and explains
  it. That is deliberate; the pair is taught in the same lesson.

Pairs that can still be offered together: ubiquitous / prevalent, substantial / significant,
impartial / equitable, inclusive / equitable, coherent / articulate, comprehensive / inclusive,
contradict / discredit, corroborate / justify. The line near the top of this file that lists alleviate /
mitigate among them no longer applies, and neither does its statement that every keyed answer, meaning and
word card is unchanged (true for 39 of the 40 words).

Still not certain. Wording narrows these pairs; it cannot close them, because the words overlap in real use.
A reader who takes 'significant' to mean sizeable can still defend it for the pile of sticks and the slice of
pie, and the three ubiquitous sentences all rest on the same step up from 'common'. The certain fix for
ubiquitous / prevalent, substantial / significant and the three 'fair' words (impartial, equitable, inclusive)
is the same never-offer-together list in `vocab_items`.

The changed sentences follow, lesson by lesson.

### Academic Words I

#### ubiquitous (adjective), fault 6

- Old: Phones were once unusual at school and then common; now they are so _____ that the library has a charging station at every table.
- New: Phones were once unusual at school and then common; now they are _____, with one in every backpack, on every bus and at every table in the library.
- Why: The reader is right: 'so ... that' supplied the step up from common by itself, so 'so prevalent that' and 'so significant that' both read well. 'So ... that' is gone. The blank is now the last step of unusual, common, ..., and what follows it describes being everywhere, not being important.

#### tenacious (adjective), fault 13

- Old: Ms. Arsenault was _____: she explained fractions a fourth and then a fifth time, and would not stop until the whole class understood.
- New: Ms. Arsenault was _____: when her first four ways of explaining fractions did not work, she tried a fifth and then a sixth instead of giving up.
- Why: The reader is right: 'until the whole class understood' is leaving no one out, which is the inclusive card. The whole class is gone; the sentence is now only about trying again instead of giving up.

#### articulate (adjective), fault 20

- Old: Mei was so _____ in the debate that she put even her most complicated idea into a few clear words.
- New: In the debate, Mei gave an _____ answer: she put even her most complicated idea into a few clear words.
- Why: The reader is right that a speaker can be coherent, and the coherent card also says 'clearly'. The blank now follows 'an', which shuts out coherent (and compelling); of the six other words that can follow 'an' (impartial, anecdotal, equitable, inclusive, unprecedented, obsolete), none is about putting an idea into clear words.

#### substantial (adjective), fault 26

- Old: The storm left a _____ pile of broken branches, taller than the fence, in the gardens along the river.
- New: The sticks the storm blew into our garden were small and worth nothing, but the pile they made was _____: it stood taller than the fence.
- Why: The reader is right twice: 'a significant pile' can mean a sizeable one, and one pile cannot lie in several gardens. Now one garden. The sticks are 'worth nothing', which rules out important or meaningful, and the blank no longer sits in the frame 'a _____ pile', where significant passes for big.

#### substantial (adjective), fault 27

- Old: Mateo's science project needed a _____ stack of cardboard, enough to fill the back of the van.
- New: Mateo asked for only a thin slice of pie, but Grandma cut him a _____ one, nearly a quarter of the whole pie.
- Why: The reader is right: 'a significant stack' (a sizeable one) is defensible, as 'a significant amount' is. A slice of pie is not something English calls significant, and 'thin ... but' asks for the opposite of thin.

#### substantial (adjective), fault 28

- Old: A _____ breakfast kept the hikers going until lunch.
- New: A granola bar would not have kept the hikers going until lunch; they needed a _____ breakfast, with big bowls of porridge and second helpings.
- Why: The reader is right: one clue only, and by its card a comprehensive breakfast is a complete one. The clues are now all about amount (a granola bar is too little; big bowls, second helpings), not about how many different things were served.

#### evaluate (was alleviate) (verb), fault 1

- Old: Talking to a friend can _____ the stress you feel before an exam.
- New: After the fun fair, our class met to _____ it: we listed what had worked well, what had gone wrong and whether it was worth doing again.
- Why: See 'alleviate is replaced by evaluate' above. Against the other eleven verbs: listing what went wrong is not giving good reasons for the fair (justify), and nothing here is improved, admitted or worked out from clues.

#### evaluate (was alleviate) (verb), fault 2

- Old: Opening the windows helped _____ the dizzy, stuffy feeling we all had in the hot portable.
- New: Before choosing a new bike, _____ each one: try the brakes, compare the prices and decide which is the best value.
- Why: See 'alleviate is replaced by evaluate' above. Trying, comparing and deciding which is best is judging how good something is; no other verb in the grade fits 'before choosing'.

#### evaluate (was alleviate) (verb), fault 3

- Old: Stretching before bed can _____ the ache in your legs after a long hike.
- New: Our teacher will use a checklist to _____ our posters and give each one a mark out of ten.
- Why: See 'alleviate is replaced by evaluate' above. A checklist and a mark out of ten are judging; a teacher who gives marks is not improving the posters (enhance).

### Academic Words II

#### comprehensive (adjective), fault 10

- Old: Our class map of the schoolyard is _____: it leaves out nothing, not even the smallest sapling.
- New: Our class map of the schoolyard is large and colourful, but it is not a _____ one yet: the benches, the paths and half the trees are still missing.
- Why: The reader is right: 'leaves out nothing' is nearly the inclusive card ('no one is left out'). The words 'leaves out' are gone, and the blank follows 'a', which inclusive cannot. 'Large ... but not' also rules out substantial, so only 'not complete yet' is left.

#### comprehensive (adjective), fault 21

- Old: The review was only two pages long, but it was _____: it covered every unit we studied this term.
- New: The review sheet was a light, five-minute read, but it was a _____ one: not a single unit we studied this term was missing.
- Why: The reader has a point: 'short but substantial' is a familiar contrast. 'Light' is the opposite of substantial in both size and weight, so that contrast is gone; 'a' keeps inclusive out; 'not a single unit was missing' is complete.

#### contradict (verb), fault 11

- Old: First the witness said the car was red, and later she said it was blue, so her second story seemed to _____ her first one.
- New: My little brother loves to _____ me: if I say the soup is hot, he says it is cold, even though he knows nobody will believe him.
- Why: The reader is right: a witness who changes her story is trusted less, so 'discredit her first one' was true as well. Trust is now ruled out in the sentence itself: nobody believes the brother, so he cannot discredit anyone; he only says the opposite.

#### justify (verb), fault 30

- Old: Can you _____ spending all your savings on one video game?
- New: Can you _____ spending all your savings on one video game, or do you have no good reason for it?
- Why: The reader is right: nothing pointed to reasons, and 'Can you acknowledge spending ...?' made sense. 'Or do you have no good reason for it?' only follows a question about giving reasons.

### Words for Arguments and Evidence

#### reputable (adjective), fault 29

- Old: We hired a _____ plumber whom our neighbours recommended.
- New: We hired a _____ plumber, one whom her customers have trusted and praised for twenty years.
- Why: The reader is right: neighbours might recommend a plumber for being practical (pragmatic) or persistent (tenacious). Twenty years of trust and praise from customers is a good reputation and nothing else.

#### impartial (adjective), fault 7

- Old: An _____ judge has no favourite and listens to both sides before deciding.
- New: A coin toss is an _____ way to decide which team serves first: the coin takes no side, and it does not care who needs the luck more.
- Why: The reader is right: both cards begin with 'fair', and 'an equitable judge has no favourite' is a true sentence. A coin toss is fair by taking no side, yet it ignores need, which is the other half of the equitable card ('giving each person what they need'). So equitable is now false here, not just a worse fit.

#### impartial (adjective), fault 24

- Old: When you are judging a contest, it is hard to be _____ about your best friend's art project, because you want her to win.
- New: When you judge an art contest, you have to be _____: you may not lean toward your best friend, and you may not lean toward the artist who needs the prize most.
- Why: The reader has a point: 'hard to be skeptical about your best friend's art project' made sense. 'About' is gone, and leaning toward someone is taking a side, not doubting. 'The artist who needs the prize most' also rules out equitable.

#### compelling (adjective), fault 34

- Old: The mystery novel was so _____ that I read it in one night.
- New: The cereal ad was only a silly cartoon, and it ran just once, but it was so _____ that my cousin begged for a box all week.
- Why: The reader is right: a novel grips, it does not convince, and the card and lesson teach 'convinces you'. An ad that makes a child beg for the cereal has done its convincing. 'Only a silly cartoon' rules out significant and substantial; 'ran just once' rules out ubiquitous and prevalent.

#### compelling (adjective), fault 12

- Old: Our reasons for changing the schedule were true but not _____: the principal listened politely and was still not convinced.
- New: We gave the principal a long list of clear, important reasons to change the schedule, but none of them was _____: she listened politely and was still not convinced.
- Why: The reader is right: 'true but not significant' and 'true but not substantial' explained the unconvinced principal just as well. The reasons are now called important and many (so not 'not significant' or 'not substantial') and clear (so not 'not coherent'); what they lack is the power to convince.

#### corroborate (verb), fault 19

- Old: Before publishing, the reporter found a second witness whose matching account could _____ the claim.
- New: Before publishing, the reporter found a second witness who could _____ the first witness's story by describing the very same events.
- Why: The reader is right: 'justify the claim' is a standard phrase. The object is now a witness's story, which is confirmed, not justified, and 'by describing the very same events' is support from more evidence, not a reason.

#### premise (noun), fault 33

- Old: The movie's _____ is simple: a girl and her dog must find their way home.
- New: In the argument 'The ice is too thin, so we should not skate today,' the first part is the _____, and the second part is the conclusion built on it.
- Why: The reader is right: 'the basic idea of a story' is not the meaning on the card or in the lesson, and the feedback after the question gives the argument meaning. The sentence now shows the taught sense: the idea a conclusion is built on. The first part is plainly true, so it is not a fallacy, and it is a fact, not a perspective.

### Words for Change and Community

#### initiative (noun), fault 32

- Old: Our student council launched an _____ to reduce cafeteria waste.
- New: Our student council launched a new _____ to reduce cafeteria waste.
- Why: The reader is right: initiative is the only noun in the grade that can follow 'an', so the article gave the answer away. After 'a new' all seven other nouns pass the grammar test (propaganda less well), and the meaning decides: only a plan is launched to reduce waste.

#### equitable (adjective), fault 22

- Old: It would not be _____ to give every class the same number of laptops, because some classes have far more students without one at home.
- New: Giving every class the same number of laptops would be simple, would favour nobody and would leave no class out, but it would not be _____: some classes have far more students who need one.
- Why: The reader has a point: 'it would not be pragmatic' was a sensible sentence. The plan is now called simple (so it is pragmatic), favouring nobody (so it is impartial) and leaving no class out (so it is inclusive). The one thing it fails is need.

#### equitable (adjective), fault 23

- Old: Splitting the chores in an _____ way, with the older kids taking the harder jobs, stopped the arguments at home.
- New: Drawing chores out of a hat favoured nobody, but it gave the heaviest job to the smallest child; an _____ split, matched to what each of us could manage, worked better.
- Why: The reader has a point: 'in an impartial way' still read naturally. The hat is the impartial way ('favoured nobody'), and the sentence says it worked badly; the better split is the one matched to each child.

#### inclusive (adjective), fault 8

- Old: The club made its rules more _____ so that nobody, not even a student who arrives in May, is left out.
- New: The talent show was an _____ one, because every student got a turn on stage, but it was hardly fair: the judges were the singers' own parents.
- Why: The reader is right: 'more equitable ... so that nobody is left out' read as well, and rules that cover every case are 'more comprehensive'. The subject is now an event, not rules, and the sentence says outright that it was not fair, which rules out both 'fair' words (equitable, impartial). 'Every student got a turn' is including everyone, and 'an' keeps out comprehensive and substantial (a show in which everyone performs is a full one and a long one).

#### inclusive (adjective), fault 9

- Old: An _____ classroom celebrates holidays from many cultures so that every student feels they belong.
- New: A classroom can be equitable, with extra help for each student who needs it, and still not be _____ if a new student eats lunch alone every day.
- Why: The reader is right: Ontario schools say 'equitable classroom' alongside 'inclusive classroom', and 'an' does not shut it out. The sentence now names equitable, says what it means and sets the blank against it, so equitable cannot be the answer; a student who eats alone every day is left out. (Equitable is taught two words earlier in the same lesson.)

#### inclusive (adjective), fault 31

- Old: Mila made the game more _____ by explaining the rules to the younger kids so that they could play too.
- New: Mila's game was not fair, because the big kids were all on one team, but at least it was _____: every kid on the street had been asked to play.
- Why: The reader has a point: 'made the game more equitable' (fairer to the younger kids) is defensible. The game is now called not fair, so neither equitable nor impartial can follow 'but at least it was'; being asked to play is being included.

#### prevalent (adjective), fault 17

- Old: In the northern forest, spruce trees are far more _____ than maples: you might pass a hundred spruce before you see one maple.
- New: In the northern forest, maples are rare and spruce trees are _____: you see spruce on most hillsides, though not on every one.
- Why: The reader is right: 'far more ubiquitous than' is common usage, and a child cannot be expected to know that ubiquitous is not meant to be compared. No comparison now. 'Though not on every one' says spruce is not everywhere, and 'rare and ...' asks for a word about how often, not about importance.

#### prevalent (adjective), fault 25

- Old: The survey showed that worry about tests is _____ among students: about six in ten said they feel it often.
- New: The survey did not ask how much worry about tests matters, only whether it is _____, and it is: about six in ten students feel it before most tests, though the rest hardly ever do.
- Why: The reader has a point: 'worry about tests is significant among students' is ordinary report language. The sentence now sets the blank against how much the worry matters, which rules out significant and substantial; six in ten, with the rest hardly ever, is common but not everywhere.

#### prevalent (adjective), fault 18

- Old: That slang word was far more _____ last year, when you heard it in most hallways; now nobody uses it.
- New: Last year that slang word was _____ at our school, though not everywhere: you heard it in most hallways but never in the staff room.
- Why: The reader is right: 'far more ubiquitous last year' is natural, and 'most hallways' was too quiet a signal. The sentence now says 'though not everywhere' in so many words.

#### unprecedented (adjective), fault 4

- Old: No team from our small school had ever won three championships in a row, so the win was _____.
- New: No team from our small school had ever won three championships in a row, so it was an _____ win.
- Why: The reader is right: 'so the win was significant' follows from the same clue. Fixed as the reader suggested: the blank now follows 'an', which shuts out significant, substantial and compelling, and none of the six words that can follow 'an' is about a first.

#### unprecedented (adjective), fault 5

- Old: The museum had _____ crowds on the day the dinosaur exhibit opened: in eighty years, the line had never reached the street before.
- New: On the day the dinosaur exhibit opened, the line at the museum reached the street, an _____ sight: in eighty years, that had never happened before.
- Why: The reader is right: a line that reaches the street shows large crowds as much as a first, so 'substantial crowds' and 'significant crowds' fitted. The blank follows 'an' here too.

### Not changed, now sound

#### mitigate (verb), faults 14, 15 and 16

- Sentences (unchanged):
  - Wearing a helmet can _____ the damage from a fall off your bike.
  - The farmers built a windbreak of spruce trees to _____ the harm that strong winds do to their soil.
  - An honest apology cannot undo unkind words, but it can _____ the harm they do to a friendship.
- Why: The reader is right that 'alleviate the damage' and 'alleviate the harm' were defensible. Alleviate is no
  longer a Grade 7 word, so it cannot be offered. Read against the eleven verbs that can be (contradict, infer,
  justify, contend, acknowledge, discredit, corroborate, deplete, enhance, allocate, evaluate), only mitigate fits.

### Checks

- `python validate_content.py`: OK: 8 file(s) valid
- `python check_blanks.py`, Grade 7 line: Grade 7: 1 of 120 Fill the Blank questions to review first (102 have rivals, whatever the sentence length)
  The one question it lists, 'Overfishing can _____ the cod in the ocean', is short but sound: read against
  the other eleven verbs, only deplete fits. It was not on the reader's list and is unchanged.
- Each new sentence contains its keyed word exactly once, so the blank cannot give the answer away.
- `test_game.py` was not run in this round.
- The file was edited as text, one sentence at a time, so nothing else in it moved.

## Corrections: the taught word restored, shorter sentences, the readers' remaining faults

Done by one AI editor (Claude) after the second independent read. **No independent reader and no teacher has read
the sentences in this section**, and they were not played in the game or heard in its voice. Everything above this
heading is history; this section is the state of the file now.

The first two rounds made every question harder to answer two ways, and left three problems:

1. Round 2 replaced a taught word (alleviate became evaluate), which the pass was not meant to do.
2. The sentences grew from an average of 12.2 words to 19.0, with two of 35. The same sentences are read
   aloud in Say It Out Loud and typed from hearing in Write What You Hear.
3. The second independent reader still listed 17 points for Grade 7 (in `README.md`).

### Restored

- **alleviate is a Grade 7 word again.** The word, its meaning ('to make a problem or pain less severe') and its word card
  ('A cold cloth helped alleviate his headache.') are as on `main`. The original was not wrong, so there was no reason to keep the
  replacement; that alleviate and mitigate overlap is a fault in how the game draws wrong options, not in the
  word list. The three evaluate sentences are gone with the word.
- The three quiz sentences alleviate had on `main` were **not** put back, because mitigate fits each of them (the
  first reader's faults 1, 2 and 3). They are rewritten around alleviate; see the three entries under
  'alleviate' below.
- Nothing else needed restoring. A script compared the file with `main`: apart from the quiz sentences, the two
  are identical (every word, meaning, part of speech, word card, teaching panel, stored question and writing task).

### Sentence length

Words in a quiz sentence (split on spaces, the way `README.md` counted them):

| | Average | Longest |
|---|---|---|
| On `main` | 12.15 | 17 |
| After round 2, before these corrections | 19.02 | 35 |
| Now | 13.89 | 17 |

The limits set for this correction: no sentence longer than the longest on `main` (17 words), and an average
within two words of the average on `main`. Both hold.

- 70 of the 120 sentences were over 17 words. All 120 are now 17 words or fewer.
- 78 sentences were rewritten in this correction. 77 of them are shorter than they were; the other one
  (proponent, 14 words before and after) was changed for a reader's fault, not for length.
- 5 sentences from rounds 1 and 2 were short enough and sound, and stand as they were
  (contend, initiative, rebuttal, skeptical, unanimous). 37 sentences are as on `main`; 83 differ from it.

How the sentences got shorter without letting a second word back in:

- **A situation that makes the rival false, not a clause added to deny it.** Most long sentences had a second
  half that existed to shut out one rival. The new ones choose a subject the rival cannot describe: a pile of
  worthless junk mail cannot be significant, a habit like nail biting is not substantial, a squirrel is not
  renewable.
- **A short frame that carries the contrast.** 'Common ... but not _____' and 'not just common ... but _____'
  (ubiquitous), 'rare ... but not _____' (unprecedented), 'small but _____' (significant), '_____, not equal'
  (equitable), 'not fair, but ... _____' (inclusive), 'too _____ to resist' (compelling).
- **Less quoted speech.** Three rewritten sentences lost their quotation marks ('I was wrong,', the thin-ice
  argument and 'bad air'), which are awkward to say aloud and to type from hearing. One sentence from `main`
  still quotes two words ('pure evil').

### 'An' before the blank

The second reader's pattern fault: in 10 questions 'an' stood directly before the blank, and 13 of the 19 other
adjectives need 'a', so a child could often answer by grammar. No question has 'an' directly before the blank
now. ('A' stands before the blank in some questions; it shuts out at most 7 of the 19, so meaning still decides.)

### The second reader's 17 points

| Reader's rating | Answer | What was wrong | The question now | Result |
|---|---|---|---|---|
| Clear | mitigate | acknowledge fitted 'it can _____ the harm they do to a friendship' | Sandbags cannot stop a flood, but they can _____ the damage to our basement. | Fixed |
| Arguable | proponent | repercussion fitted 'As a _____ of the new bike lane, Lena spoke ...' | Lena, a _____ of the new bike lane, urged the council to build it. | Fixed |
| Arguable | prevalent | substantial could be defended; 35 words | Nail biting is _____ in our class: about six in ten of us do it. | Fixed |
| Arguable | equitable | pragmatic could be defended; 35 words | Giving every class ten laptops is equal and practical but not _____: bigger classes need more. | Fixed |
| Arguable | unanimous | 'Tonight' let unprecedented in | As usual, our family's choice of pizza was _____: all five of us wanted mushrooms. | Fixed |
| Arguable | articulate | 'more coherent about my feelings' is ordinary English | Omar used to mumble, but drama club made him _____: he says exactly what he means. | Fixed |
| Arguable, 2 questions | substantial | significant also means sizeable | Both are shorter (the pie; a pile of worthless junk mail). | **Left.** Wording narrows this pair and cannot close it; see 'Still open'. |
| Weak | compelling | 'a coherent case' is a common phrase | I planned to say no, but Ahmed's argument was too _____ to resist. | Fixed |
| Weak | justify | corroborate ('to confirm') fitted | In math, you _____ each step by giving a reason for it. | Fixed |
| Weak | acknowledge | contend fitted; the sense was 'thank in public' | I did not want to _____ that I was lost, but Dad already knew. | Fixed |
| Weak | rebuttal | perspective fitted | In her _____, Dana showed point by point why the trip was not too expensive. | Fixed |
| Weak | contradict | two reports can be said to discredit each other | The two signs _____ each other: one says the rink is open, the other says closed. | Fixed as far as wording can: signs only say things, but see 'Still open'. |
| Wording | reputable | stiff; 'her' came too early | We chose a _____ plumber whose customers have praised her work for twenty years. | Fixed |
| Wording | evaluate | 'listed ... whether' | The sentence is gone with the word. | No longer applies |
| Wording | contradict | 'contradict her by saying the opposite' | Mom said it was bedtime, and I knew better than to _____ her. | Fixed |
| Wording | significant | 'it' referred to nothing | Mia scored only once, but that goal was _____ to us: it won the final. | Fixed |
| Pattern, 10 questions | articulate, impartial, equitable, inclusive, unprecedented | 'an' before the blank | None has it now. | Fixed |

15 fixed by rewriting, 1 no longer applies, 1 left.

### Still open

- **alleviate / mitigate are in the same pool again.** Both are verbs, so the game offers one as a wrong option
  for the other in about 27 questions in 100 (3 draws from 11). The six sentences are now split by what is
  eased: alleviate takes a pain the body feels (an ache, a sore throat, an itch), and mitigate takes the harm or
  damage that an event does (a fall, wind, a flood). That follows the two word cards and ordinary usage, but
  dictionaries give 'alleviate' as a meaning of mitigate, so a reader can still defend the other word. This is
  the first reader's faults 1 to 3 and 14 to 16 again, narrowed and not closed. The certain fix is the
  never-offer-together list in `vocab_items` (`server.py`), which this pass may not edit.
- **substantial / significant.** The card for substantial says 'large in amount or importance', so it overlaps
  significant by definition. The same list is the fix.
- **ubiquitous / prevalent.** All three ubiquitous sentences still turn on the step from 'common' to
  'everywhere', and all three prevalent sentences on 'most, not all'.
- **equitable.** All three sentences rest on one contrast, equal against what each person needs. That is the
  meaning, but it is little variety. The inclusive sentence about a class still names equitable.
- **contradict / discredit, corroborate / justify, acknowledge / corroborate.** A reader who presses the loose
  card wording ('to confirm') or says that any disagreement weakens trust can still argue these. They are weak.
- **Meaning Match** shows the same sentences, and a short sentence with one strong clue sometimes nearly states
  the meaning (for example 'anyone may join' for inclusive). Not reviewed here.
- **`README.md` in this folder** was brought up to date after these corrections. It keeps the table of 17 points
  as a record, under "Record: what the second independent read reported".

### Checks

- `python validate_content.py`: OK: 8 file(s) valid
- `python check_blanks.py`, Grade 7 line: Grade 7: 1 of 120 Fill the Blank questions to review first (102 have
  rivals, whatever the sentence length). The one it lists is still 'Overfishing can _____ the cod in the ocean',
  as on `main`.
- A script for this correction asserts: longest sentence 17 (limit 17); average 13.89 (limit 14.15); the
  file equals `main` in everything but quiz sentences; each quiz sentence contains its word exactly once, and
  never as the first word.
- `test_game.py` and `test_starter.py` were not run in this correction.
- The file was edited as text, one string at a time, so nothing else in it moved.

### The 78 rewritten sentences

'Before' is the sentence as it stood after the second round. The number is its length in words.

#### Academic Words I

**ubiquitous** (adjective)

- Before (19): Recycling bins are more than just common in our school; they are _____, with one in every single classroom.
- Now (16): Recycling bins are not just common at our school but _____: every single room has one.
- Why: 'Not just common ... but' still rules out prevalent, which only means common, and 'every single room' is everywhere.

**ubiquitous** (adjective)

- Before (26): Mosquitoes are rare at the cottage in April, common in May and _____ by late June, when they are on every path and in every room.
- Now (16): Mosquitoes at the cottage are rare in April, common in May and _____ by late June.
- Why: The steps rare, common, _____ need a word stronger than common, so prevalent is out. The clause about paths and rooms is gone.

**ubiquitous** (adjective)

- Before (28): Phones were once unusual at school and then common; now they are _____, with one in every backpack, on every bus and at every table in the library.
- Now (14): Traffic lights are common in our town but not _____: my street has none.
- Why: New subject. 'Common ... but not _____' cannot take prevalent (common but not common), and a street with none shows 'not everywhere'. This one tests the word from the other side.

**pragmatic** (adjective)

- Before (20): Instead of arguing about the perfect plan, Ravi suggested a _____ solution: not ideal, but simple enough to start today.
- Now (16): Ravi's plan was not perfect, but it was _____: cheap, simple and ready to start today.
- Why: 'Not perfect, but ... cheap, simple and ready to start' is practical. It is not complete (comprehensive), and nobody is being convinced (compelling).

**pragmatic** (adjective)

- Before (27): My aunt is _____: before a road trip she skips the fancy plans and packs what we will really need, like snacks, a charger, and a map.
- Now (12): My _____ aunt buys boots for warmth and price, not for looks.
- Why: New example. Choosing boots for warmth and price, not looks, is a practical choice; no other adjective for a person fits it.

**pragmatic** (adjective)

- Before (21): Our star goalie was exhausted, so the coach took a _____ approach and played the rested backup in the final period.
- Now (16): We could not afford new nets, so the _____ fix was to patch the old ones.
- Why: New example. The old one (a coach, a rested goalie, time on the ice) sat very near the word card for equitable. 'Could not afford ..., so' asks for the realistic fix, and patching is not a complete (comprehensive) one.

**tenacious** (adjective)

- Before (20): We pulled it out three times, but the _____ little weed kept growing back through the crack in the sidewalk.
- Now (14): That _____ squirrel tried all morning to reach the bird feeder and finally did.
- Why: New subject. A weed that 'kept growing back' can be argued to be renewable. One squirrel that tries all morning and gets there shows only not giving up.

**tenacious** (adjective)

- Before (27): Ms. Arsenault was _____: when her first four ways of explaining fractions did not work, she tried a fifth and then a sixth instead of giving up.
- Now (15): Ms. Arsenault is _____: when four ways of explaining fractions failed, she tried a fifth.
- Why: Four ways failed, so she is not being praised as articulate; trying a fifth is refusing to give up.

**alleviate** (verb) (the word was evaluate)

- Before (21): Before choosing a new bike, _____ each one: try the brakes, compare the prices and decide which is the best value.
- On `main` (11): Opening the windows helped _____ the stuffy heat in the portable.
- Now (14): A warm bath can _____ the ache in your legs after a long hike.
- Why: The taught word is alleviate again (see 'Restored' above). The object is an ache the body feels: the 'pain' half of the alleviate card, and the place where English does not say mitigate.

**alleviate** (verb) (the word was evaluate)

- Before (27): After the fun fair, our class met to _____ it: we listed what had worked well, what had gone wrong and whether it was worth doing again.
- On `main` (13): Talking to a friend can _____ the stress you feel before an exam.
- Now (12): Honey in warm tea can _____ the pain of a sore throat.
- Why: As above: a pain, eased.

**alleviate** (verb) (the word was evaluate)

- Before (19): Our teacher will use a checklist to _____ our posters and give each one a mark out of ten.
- On `main` (12): The city added two more buses to _____ crowding during rush hour.
- Now (12): Cool lotion helped _____ the itch of my mosquito bites at camp.
- Why: As above: an itch, eased.

**articulate** (adjective)

- Before (20): In the debate, Mei gave an _____ answer: she put even her most complicated idea into a few clear words.
- Now (16): Mei is so _____ that she can put any tricky idea into a few clear words.
- Why: No 'an' before the blank now. The subject is a person, and the clue is putting an idea into clear words, which is the skill on the card.

**articulate** (adjective)

- Before (22): I used to struggle to find the right words, but writing a draft first helped me become more _____ about my feelings.
- Now (16): Omar used to mumble, but drama club made him _____: he says exactly what he means.
- Why: Reader's fault: 'more coherent about my feelings' is ordinary English. Now mumbling is set against saying exactly what you mean, which is about speaking clearly, not about logic.

**articulate** (adjective)

- Before (18): An _____ letter to the council explained the danger so clearly that they agreed to fix the crosswalk.
- Now (16): Toddlers know what they want but are not yet _____ enough to say it in words.
- Why: No 'an' before the blank now. Knowing what you want and not being able to say it in words is lacking the skill the card names.

**mitigate** (verb)

- Before (19): The farmers built a windbreak of spruce trees to _____ the harm that strong winds do to their soil.
- Now (15): Farmers plant rows of spruce to _____ the harm that strong winds do to soil.
- Why: Same idea, fewer words: the object is 'the harm' that something does, as on the mitigate card.

**mitigate** (verb)

- Before (18): An honest apology cannot undo unkind words, but it can _____ the harm they do to a friendship.
- Now (14): Sandbags cannot stop a flood, but they can _____ the damage to our basement.
- Why: Reader's clear fault: an apology can also acknowledge harm. Sandbags cannot admit anything (the reader's own suggestion), and 'cannot stop ..., but can' asks for making the damage smaller.

**substantial** (adjective)

- Before (26): The sticks the storm blew into our garden were small and worth nothing, but the pile they made was _____: it stood taller than the fence.
- Now (16): A granola bar is not enough; hikers need a more _____ breakfast before a long climb.
- Why: 'Not enough ... a more _____ breakfast' is about amount. 'A more significant breakfast' is not English.

**substantial** (adjective)

- Before (23): Mateo asked for only a thin slice of pie, but Grandma cut him a _____ one, nearly a quarter of the whole pie.
- Now (15): Mateo asked for a thin slice of pie, but Grandma cut him a _____ one.
- Why: The second half of the sentence is gone. 'Thin ..., but' asks for the opposite of thin.

**substantial** (adjective)

- Before (25): A granola bar would not have kept the hikers going until lunch; they needed a _____ breakfast, with big bowls of porridge and second helpings.
- Now (15): The junk mail was worthless, but the pile was _____: it filled two garbage bags.
- Why: Less stiff (the reader's remark). 'Worthless' rules out important or meaningful, and two garbage bags is an amount.

#### Academic Words II

**coherent** (adjective)

- Before (24): After the long bus ride, I was too sleepy to give a _____ answer; my sentences did not connect to each other at all.
- Now (16): I was too sleepy to give a _____ answer; my words came out in a jumble.
- Why: 'In a jumble' is not connected. 'A' before the blank keeps articulate out.

**coherent** (adjective)

- Before (19): The group turned their scattered notes into a _____ presentation in which each idea led clearly to the next.
- Now (15): Our notes were scattered, but our talk was _____: each idea led to the next.
- Why: Scattered notes against 'each idea led to the next'.

**coherent** (adjective)

- Before (28): Our first plan for the bake sale was a jumble of unrelated ideas, so we rewrote it as a _____ one with every step in a logical order.
- Now (16): The pages were out of order, so the story was not _____ until we sorted them.
- Why: New example. All the pages are there, so the story is not incomplete (comprehensive); it is out of order until sorted.

**proponent** (noun)

- Before (14): As a _____ of the new bike lane, Lena spoke at the council meeting.
- Now (14): Lena, a _____ of the new bike lane, urged the council to build it.
- Why: Reader's fault: 'As a repercussion of the new bike lane, Lena spoke ...' made sense, and nothing said Lena was in favour. The blank now names Lena herself, and she urges the council to build the lane. (This sentence was as on main until now.)

**contradict** (verb)

- Before (27): My little brother loves to _____ me: if I say the soup is hot, he says it is cold, even though he knows nobody will believe him.
- Now (14): My little brother loves to _____ me: if I say hot, he says cold.
- Why: Hot against cold is saying the opposite. Nothing in it is about trust, so discredit has no hold.

**contradict** (verb)

- Before (25): Even when you are sure a speaker is wrong, it is polite to wait until she finishes before you _____ her by saying the opposite.
- Now (13): Mom said it was bedtime, and I knew better than to _____ her.
- Why: Reader's wording fault ('contradict her by saying the opposite' said one thing twice). New, short example: Mom says one thing, and I know better than to say the opposite.

**contradict** (verb)

- Before (19): The two reports _____ each other: one says the pond is warming, and the other says it is cooling.
- Now (16): The two signs _____ each other: one says the rink is open, the other says closed.
- Why: Reader's weak fault: two reports that disagree can be said to discredit each other. Two signs are not witnesses anyone trusts; they simply say opposite things.

**significant** (adjective)

- Before (23): Learning to skate backward took only an afternoon, but it was a _____ day for our new player, one she still talks about.
- Now (15): Mia scored only once, but that goal was _____ to us: it won the final.
- Why: Reader's wording fault ('it' referred to nothing). New example: one goal, small in number and important in result. 'Significant to us' is English; 'substantial to us' is not.

**significant** (adjective)

- Before (23): The drop in litter was small, but it was _____ to the eco-club: it meant that the new bins were starting to work.
- Now (15): The drop in litter was small but _____: it showed that the new bins work.
- Why: 'Small but' rules out substantial (large); 'it showed' points to meaning.

**justify** (verb)

- Before (20): Can you _____ spending all your savings on one video game, or do you have no good reason for it?
- Now (15): Can you _____ spending all your savings on one game? Give me one good reason.
- Why: 'Give me one good reason' decides it.

**justify** (verb)

- Before (18): Angry drivers wanted reasons, so the council had to _____ the new parking fees at the public meeting.
- Now (13): Drivers demanded reasons, so the council had to _____ the new parking fees.
- Why: 'Demanded reasons' decides it.

**justify** (verb)

- Before (13): In math, you _____ each step by showing how you got the answer.
- Now (12): In math, you _____ each step by giving a reason for it.
- Why: Reader's weak fault: corroborate (its card ends 'to confirm') fitted 'by showing how you got the answer'. 'By giving a reason for it' is justifying, not adding evidence. (This sentence was as on main until now.)

**comprehensive** (adjective)

- Before (18): The doctor did a _____ check-up before the sports season, testing everything from my eyesight to my reflexes.
- Now (14): The doctor did a _____ check-up, testing everything from my eyes to my toes.
- Why: 'Everything from ... to ...' is complete. 'A' before the blank keeps inclusive out.

**comprehensive** (adjective)

- Before (29): Our class map of the schoolyard is large and colourful, but it is not a _____ one yet: the benches, the paths and half the trees are still missing.
- Now (15): Our map of the schoolyard is not _____ yet: half the trees are still missing.
- Why: Half the trees missing is not complete.

**comprehensive** (adjective)

- Before (24): The review sheet was a light, five-minute read, but it was a _____ one: not a single unit we studied this term was missing.
- Now (14): A _____ review sheet covers every unit of the term, not just the latest.
- Why: 'Every unit ..., not just the latest' is complete. There is no 'short but' or 'light but' contrast for substantial to answer, and 'a' keeps inclusive out.

#### Words for Arguments and Evidence

**contend** (verb)

- Before (21): The mayor says the price is fair, but critics _____ that the new rink is too expensive for a small town.
- Now (15): The mayor calls the price fair, but critics _____ that the rink costs too much.
- Why: The mayor's opposite view makes it a claim being argued, not admitted.

**contend** (verb)

- Before (24): My neighbours all argue for their own pets, but I _____ that my dog is the smartest on the street, and I have proof.
- Now (15): My neighbours disagree, but I _____ that my dog is the smartest on the street.
- Why: Others disagree, so the speaker is arguing a claim.

**acknowledge** (verb)

- Before (17): Though he hated losing, Liam had to _____ that his sister had won the chess game fairly.
- Now (14): Liam hated losing, but he had to _____ that his sister had won fairly.
- Why: 'Hated losing, but had to' is admitting something true.

**acknowledge** (verb)

- Before (21): At the banquet, the coach paused to _____ that the season would have failed without the volunteers who ran the canteen.
- Now (14): I did not want to _____ that I was lost, but Dad already knew.
- Why: Reader's weak fault: contend fitted the banquet sentence, which also used the 'thank in public' sense that the card does not teach. New example in the taught sense: not wanting to admit being lost.

**acknowledge** (verb)

- Before (18): It is hard to _____ a mistake and say 'I was wrong,' but it helps friends trust you.
- Now (13): It takes courage to _____ a mistake out loud instead of hiding it.
- Why: The quoted words are gone (hard to write from dictation). 'Out loud instead of hiding it' is admitting, not giving reasons (justify).

**discredit** (verb)

- Before (16): One false fact can _____ an entire report, because readers stop trusting everything else in it.
- Now (13): One false fact can _____ a whole report: readers stop trusting the rest.
- Why: Same sentence, fewer words.

**discredit** (verb)

- Before (22): The flyer tried to _____ the other candidate: it called her dishonest, with no proof, so that voters would stop trusting her.
- Now (15): The flyer tried to _____ the other candidate by calling her a liar without proof.
- Why: Calling her a liar without proof is an attack on trust, not a reply to something she said.

**discredit** (verb)

- Before (22): Doctors worked for years to _____ the old belief that 'bad air' caused most diseases, until almost nobody trusted it any more.
- Now (15): Doctors needed years of proof to _____ the false belief that bad air causes disease.
- Why: The belief is now called false, so corroborate and justify are out without the long ending.

**reputable** (adjective)

- Before (16): We hired a _____ plumber, one whom her customers have trusted and praised for twenty years.
- Now (14): We chose a _____ plumber whose customers have praised her work for twenty years.
- Why: Reader's wording fault: stiff, and 'her' came before the reader knew whom it meant. Fixed much as the reader suggested.

**reputable** (adjective)

- Before (19): The museum is _____, known across the country for careful research, so we trusted the dates on the display.
- Now (14): The museum is _____ and known for careful research, so we trusted its dates.
- Why: Same sentence, fewer words.

**impartial** (adjective)

- Before (28): A coin toss is an _____ way to decide which team serves first: the coin takes no side, and it does not care who needs the luck more.
- Now (16): A coin toss is _____: the coin does not care who wins or who needs luck.
- Why: No 'an' before the blank now. 'Does not care who wins' is taking no side; 'or who needs luck' rules out equitable, which looks at need.

**impartial** (adjective)

- Before (21): We asked an _____ classmate, one who was not running and had no friend in the race, to count the votes.
- Now (16): We asked a classmate with no friend in the race to be the _____ vote counter.
- Why: 'The' before the blank, not 'an'. A classmate with no friend in the race has no side.

**impartial** (adjective)

- Before (32): When you judge an art contest, you have to be _____: you may not lean toward your best friend, and you may not lean toward the artist who needs the prize most.
- Now (14): To stay _____, the judge covered the names before she marked the art projects.
- Why: New example. Covering the names stops a judge from favouring anyone.

**anecdotal** (adjective)

- Before (24): The reports of a cougar were only _____, a few hikers' stories with no photos, so the park rangers went to look for tracks.
- Now (14): The cougar reports were only _____: a few hikers' stories and not one photo.
- Why: Same idea, fewer words: a few stories and no photo.

**anecdotal** (adjective)

- Before (19): Part of the article's evidence was _____, just stories from the writer's friends, and part was real survey data.
- Now (14): The article had no real data, only _____ evidence: stories from the writer's friends.
- Why: No real data, only stories from friends.

**anecdotal** (adjective)

- Before (21): The proof for Grandma's hiccup cure is _____: it worked once on Uncle Dev, and nobody has ever tested it properly.
- Now (14): The proof for Grandma's hiccup cure is _____: it worked once on Uncle Dev.
- Why: One story about one uncle.

**corroborate** (verb)

- Before (18): The weather records _____ the farmer's memory of the dry summer: they show almost no rain that July.
- Now (16): Weather records _____ the farmer's memory of a dry summer: they show no rain in July.
- Why: Same sentence, fewer words.

**corroborate** (verb)

- Before (21): Before publishing, the reporter found a second witness who could _____ the first witness's story by describing the very same events.
- Now (15): The reporter needed a second witness to _____ the first one's story before printing it.
- Why: A reporter needs a second witness to confirm a story before printing it, not to deny it.

**corroborate** (verb)

- Before (20): Fresh fox tracks in the snow seemed to _____ our neighbour's story that a fox had visited in the night.
- Now (16): Fresh fox tracks in the snow _____ our neighbour's story that a fox visited last night.
- Why: Same sentence, fewer words. Fox tracks can only support a story about a fox.

**fallacy** (noun)

- Before (18): Liam spotted a _____ in the ad's reasoning: one happy customer does not prove that the product works.
- Now (13): Liam spotted a _____ in the ad's reasoning: one happy customer proves nothing.
- Why: Same sentence, fewer words.

**fallacy** (noun)

- Before (21): In the debate, Zainab pointed out a _____ in her opponent's argument: his facts did not actually lead to his conclusion.
- Now (16): Zainab found a _____ in her opponent's argument: his facts did not lead to his conclusion.
- Why: Same sentence, fewer words.

**compelling** (adjective)

- Before (27): The cereal ad was only a silly cartoon, and it ran just once, but it was so _____ that my cousin begged for a box all week.
- Now (17): The cereal ad ran once, but it was so _____ that my cousin begged for a box.
- Why: 'Ran once' still rules out ubiquitous and prevalent, and begging for a box shows the ad did its convincing.

**compelling** (adjective)

- Before (22): Ahmed made a _____ case for adding a quiet room to the library; by the end, even the doubtful teachers were convinced.
- Now (13): I planned to say no, but Ahmed's argument was too _____ to resist.
- Why: Reader's weak fault: 'a coherent case' is a common phrase and can convince doubters. Now 'too _____ to resist', which is being convinced against your will; logic is not something a person resists.

**compelling** (adjective)

- Before (29): We gave the principal a long list of clear, important reasons to change the schedule, but none of them was _____: she listened politely and was still not convinced.
- Now (15): Our reasons were clear and important but not _____: the principal was still not convinced.
- Why: The reasons are called clear (so not 'not coherent') and important (so not 'not significant' or 'not substantial'); what they lack is the power to convince.

**premise** (noun)

- Before (16): If the _____ at the start is false, the whole argument built on it falls apart.
- Now (13): If the _____ is false, the whole argument built on it falls apart.
- Why: 'At the start' was not needed: an argument is built on its premise, not on a rebuttal or a fallacy.

**premise** (noun)

- Before (30): In the argument 'The ice is too thin, so we should not skate today,' the first part is the _____, and the second part is the conclusion built on it.
- Now (11): Before you trust a conclusion, check the _____ it rests on.
- Why: The quoted argument is gone (30 words, and hard to say aloud or write from dictation). A conclusion rests on its premise.

**premise** (noun)

- Before (23): Our science fair project started from one _____, that plants grow toward light, and every test we ran was built on that idea.
- Now (14): Every test in our project was built on one _____: plants grow toward light.
- Why: 'Built on one _____' is a base, and the idea is plainly true, so it is not a fallacy.

**rebuttal** (noun)

- Before (19): When a classmate said the trip was too expensive, Dana's calm _____ showed that the cost had been overestimated.
- Now (15): In her _____, Dana showed point by point why the trip was not too expensive.
- Why: Reader's weak fault: 'Dana's calm perspective showed ...' read as normal English. 'In her _____' cannot take perspective, and showing 'why the trip was not too expensive' is arguing against a claim.

#### Words for Change and Community

**renewable** (adjective)

- Before (16): Our school's solar panels provide _____ power for the gym lights, because sunlight never runs out.
- Now (12): Our school's solar panels provide _____ power, because sunlight never runs out.
- Why: Same sentence, fewer words.

**repercussion** (noun)

- Before (23): The council did not expect the _____ of closing the bridge for a month: shops across the river lost most of their customers.
- Now (15): Closing the bridge had a _____ nobody expected: shops across the river lost their customers.
- Why: Same idea, fewer words: a later effect nobody expected.

**equitable** (adjective)

- Before (24): An _____ way to share the pizza is not the same slice for everyone, but a bigger slice for the kids who are hungriest.
- Now (14): Equal is not always _____: a hungry teenager needs more pizza than a toddler.
- Why: No 'an' before the blank now. Equal shares against what each person needs.

**equitable** (adjective)

- Before (35): Giving every class the same number of laptops would be simple, would favour nobody and would leave no class out, but it would not be _____: some classes have far more students who need one.
- Now (16): Giving every class ten laptops is equal and practical but not _____: bigger classes need more.
- Why: Reader's fault: 'it would not be pragmatic' was a sensible sentence. The plan is now called practical, so 'not pragmatic' is false, and equal, so 'not impartial' is false; what it misses is need.

**equitable** (adjective)

- Before (31): Drawing chores out of a hat favoured nobody, but it gave the heaviest job to the smallest child; an _____ split, matched to what each of us could manage, worked better.
- Now (16): The teacher's help was _____, not equal: she gave more time to those who needed it.
- Why: New example, and no 'an' before the blank. '_____, not equal', with more time for those who need it, is the card.

**inclusive** (adjective)

- Before (27): The talent show was an _____ one, because every student got a turn on stage, but it was hardly fair: the judges were the singers' own parents.
- Now (13): The chess club is _____: anyone may join, whatever their age or skill.
- Why: New example, and no 'an' before the blank. Anyone may join.

**inclusive** (adjective)

- Before (28): A classroom can be equitable, with extra help for each student who needs it, and still not be _____ if a new student eats lunch alone every day.
- Now (16): A class can be equitable and still not be _____ if one student always eats alone.
- Why: Same idea, fewer words. It still names equitable and sets the blank against it.

**inclusive** (adjective)

- Before (30): Mila's game was not fair, because the big kids were all on one team, but at least it was _____: every kid on the street had been asked to play.
- Now (15): Mila's game was not fair, but it was _____: every kid on the street played.
- Why: Same idea, fewer words. 'Not fair, but' rules out both fair words (equitable, impartial).

**prevalent** (adjective)

- Before (23): In the northern forest, maples are rare and spruce trees are _____: you see spruce on most hillsides, though not on every one.
- Now (14): In the north, spruce trees are _____: most hillsides have them, though not all.
- Why: 'Most ..., though not all' is common but not everywhere, so ubiquitous is out.

**prevalent** (adjective)

- Before (35): The survey did not ask how much worry about tests matters, only whether it is _____, and it is: about six in ten students feel it before most tests, though the rest hardly ever do.
- Now (15): Nail biting is _____ in our class: about six in ten of us do it.
- Why: Reader's fault: substantial could be defended for worry about tests, and the sentence had 35 words and three turns. A small habit can be common, but it is not 'large' or 'important'; six in ten is not everywhere.

**prevalent** (adjective)

- Before (25): Last year that slang word was _____ at our school, though not everywhere: you heard it in most hallways but never in the staff room.
- Now (15): That slang word was _____ last year: most kids used it, but teachers never did.
- Why: Most kids but never teachers: common, not everywhere.

**unanimous** (adjective)

- Before (16): Tonight our family's choice of pizza toppings was _____: all five of us voted for mushrooms.
- Now (15): As usual, our family's choice of pizza was _____: all five of us wanted mushrooms.
- Why: Reader's fault: 'Tonight' set this evening against others, so unprecedented read naturally. 'As usual' shuts it out.

**unanimous** (adjective)

- Before (18): Support for the new library was not _____: eight council members voted for it, but two voted against.
- Now (16): Support for the new library was not _____: eight members voted yes, but two voted no.
- Why: Same sentence, fewer words.

**unprecedented** (adjective)

- Before (20): No team from our small school had ever won three championships in a row, so it was an _____ win.
- Now (14): Snow in May is rare here but not _____: Grandpa remembers it happening twice.
- Why: New example, and no 'an' before the blank. 'Rare ... but not _____', and Grandpa remembers it twice: it has happened before. Tests the word from the other side.

**unprecedented** (adjective)

- Before (26): On the day the dinosaur exhibit opened, the line at the museum reached the street, an _____ sight: in eighty years, that had never happened before.
- Now (15): A tie for first place was _____: the fair had always had a single winner.
- Why: New example, and no 'an' before the blank. A tie is not large or important in itself (substantial, significant); what is said about it is that it had not happened.

**unprecedented** (adjective)

- Before (21): Ali had attended one school since kindergarten, so moving in the middle of the year was an _____ change for him.
- Now (16): My brother tidied his room without being asked, which was _____: a first in twelve years.
- Why: New example, and no 'an' before the blank. 'A first in twelve years.'

## Final read: the reader's clear faults applied, the rest listed for the owner

A separate AI reader read the Grade 7 quiz sentences as they stood after the corrections and after the change to the game (step 7 in [README.md](README.md)): the 83 that differ from `main`, each against the words the game can now offer with it, and the points that README.md and this file still listed as open. The reader reported 16 points, 3 rated 'clear' and 13 rated 'arguable'. The reader changed no file.

An editor (also AI) took the clear ones. For each, the editor first checked that the fault is real, and then checked the reader's replacement without taking the reader's word for it: the word is there exactly once in the same form; no other word of its kind in the grade fits the blank, `too_close` pairs apart; the English is natural and true; there is no quoted word and no figure; and it is within the grade's length limit. All 3 passed and went in as the reader wrote them. None was reworded and none was rejected. The arguable points were not applied; they are listed below for the owner.

### Changed in the final read (3)

**reputable** (adjective), Words for Arguments and Evidence

- Old (14 words): The museum is reputable and known for careful research, so we trusted its dates.
- New (15 words): The museum had built a reputable name through careful research, so we trusted its dates.
- Why: The fault is real. The corrections joined the clue to the blank with 'and', so the clue no longer explained the blank: 'The museum is impartial and known for careful research, so we trusted its dates.' is correct and sensible (impartial is drawn in about 1 play in 6), and significant and comprehensive read sensibly too. In the new sentence the blank describes the name the museum built through its research. Read against all 19 other adjectives: seven cannot follow 'a' (impartial, articulate, anecdotal, equitable, inclusive, unprecedented, obsolete), and the rest do not describe a name earned by research. The nearest are 'a significant name' and 'a substantial name'. Neither is what English says, and neither is a reason to trust dates, but a strict reader could press them, so they are named here. 'A reputable name' is ordinary English, like 'a trusted name', though less usual than 'a reputable source'.

**discredit** (verb), Words for Arguments and Evidence

- Old (15 words): Doctors needed years of proof to discredit the false belief that bad air causes disease.
- New (16 words): Doctors needed years of proof to discredit the false belief that bad smells cause most diseases.
- Why: The fault is real, and it is about truth, not a second answer. On `main` the belief was that 'bad air' caused most diseases. With 'most' and the quotation marks gone, the sentence called it false that bad air causes disease, and smoky or polluted air does cause disease, as Grade 7 children hear in air-quality warnings. The new sentence states the old belief plainly, and that belief is false. Read against the 10 verbs that can be offered (contradict is a `too_close` pair): none fits, and 'false' still keeps corroborate, justify and acknowledge out. The history behind it (doctors once blamed foul-smelling air for diseases such as cholera, and it took many years of evidence to end the belief) is from general knowledge and was not looked up.

**propaganda** (noun), Words for Arguments and Evidence

- Old (16 words): A school poster that calls the other team 'pure evil' is a silly example of propaganda.
- New (16 words): A school poster that calls the other team pure evil is a silly example of propaganda.
- Why: The fault is real, and it is about marking, not a second answer. The sentence held two quoted words, and `read_score` in `server.py` keeps the quotation marks as part of the words. Run through the scorer's rule, a perfect answer without the marks scored 88, with 'pure and evil' listed as missed; the speaker badge asks for 90. The new sentence scores 100. Only the marks were removed. The sentence was as on `main`. Read against the 7 other nouns: none fits. Fallacy is the nearest and would need 'a'; initiative is grammatical after 'example of', but nothing in the sentence shows someone starting something on their own.

### For the owner: the reader's arguable points, not applied (13)

These are the reader's points and suggested sentences, as the reader gave them. None was applied, and the editor did not read the suggested sentences against the other words of the grade. A script checked their form only: each sentence quoted is in the lesson file as quoted; each suggested sentence holds its word once, has no figure and no quoted word, and is within the limit of 17 words. If every suggested sentence were taken, the longest sentence in the grade would be 17 words and the average 13.97, still inside both limits.

1. **articulate** (Academic Words I): Omar used to mumble, but drama club made him articulate: he says exactly what he means.
   - Reader's point: Coherent can be defended. 'Drama club made him coherent' is ordinary English for someone who used to mumble (people say 'mumbled incoherently'), and coherent is offered against articulate because the pair is not in too_close. The same holds, less strongly, for 'Mei is so articulate that she can put any tricky idea into a few clear words.' No wording I tried shuts coherent out when the subject is a person speaking; every attempt let compelling or reputable in instead. The sure fix is to add coherent / articulate to too_close, so no replacement is given.
   - Reader's suggested sentence: none given.

2. **articulate** (Academic Words I): Toddlers know what they want but are not yet articulate enough to say it in words.
   - Reader's point: Same pair as the Omar sentence: 'not yet coherent enough to say it in words' is a sensible sentence about a toddler. Closed by adding coherent / articulate to too_close, not by wording, so no replacement is given.
   - Reader's suggested sentence: none given.

3. **inclusive** (Words for Change and Community): The chess club is inclusive: anyone may join, whatever their age or skill.
   - Reader's point: Equitable can be defended from its card ('fair to everyone'): a club that anyone may join whatever their age or skill is fair to everyone. Impartial ('not favouring') can be argued the same way. The other two inclusive sentences shut the fair words out ('not fair, but', 'equitable and still not'); this new one does not. 'Anyone may join' is also nearly the card's own meaning, which grade_7.md already notes for Meaning Match. The suggested sentence shows a mix of people and says nothing about who is allowed, so nothing in it points to fairness.
   - Reader's suggested sentence: The chess club is inclusive: beginners and champions, kids and grandparents all play together.

4. **inclusive** (Words for Change and Community): Mila's game was not fair, but it was inclusive: every kid on the street played.
   - Reader's point: Compelling can be defended. Its card says 'so strong or interesting that it convinces you', and a game so interesting that every kid on the street played is a sensible reading; 'not fair, but compelling' is a natural contrast. In the suggested sentence the kids 'got to play', which is about being let in, not about being drawn in.
   - Reader's suggested sentence: Mila's game was not fair, but it was inclusive: even the smallest kids got to play.

5. **pragmatic** (Academic Words I): Ravi's plan was not perfect, but it was pragmatic: cheap, simple and ready to start today.
   - Reader's point: Compelling can be defended: 'not perfect, but compelling: cheap, simple and ready to start today' reads as the reasons the plan won people over. Pragmatic is the better answer, but the second is not wrong. In the suggested sentence 'boring' contradicts the card for compelling ('interesting').
   - Reader's suggested sentence: Ravi's plan was boring, but it was pragmatic: cheap, simple and ready to start today.

6. **significant** (Academic Words II): The drop in litter was small but significant: it showed that the new bins work.
   - Reader's point: Compelling can be defended. The drop is used as evidence ('it showed that'), the card sentence for compelling is about evidence ('compelling evidence for the cleanup'), and 'small but compelling' is ordinary English. The suggested ending is about what the drop meant, not what it proved.
   - Reader's suggested sentence: The drop in litter was small but significant: it meant a year of hard work had mattered.

7. **equitable** (Words for Change and Community): Equal is not always equitable: a hungry teenager needs more pizza than a toddler.
   - Reader's point: Pragmatic can be defended: 'Equal is not always pragmatic' is a sensible sentence here, because the same slice for a teenager and a toddler is not a practical way to share. The second reader raised this rival for the laptop sentence, and it was closed there by calling the plan practical; this sentence was left open. The suggested sentence uses the same device. It does not add variety: all three equitable sentences still turn on equal against need.
   - Reader's suggested sentence: Equal pizza slices are practical but not equitable: a hungry teenager needs more than a toddler.

8. **unprecedented** (Words for Change and Community): My brother tidied his room without being asked, which was unprecedented: a first in twelve years.
   - Reader's point: Significant can be defended: 'which was significant: a first in twelve years' is a natural sentence. The first reader raised this rival in round 2, and it was kept out then by 'an' before the blank, which has since been removed. 'A first in twelve years' can also be heard as 'the first time in twelve years', which would mean it had happened before. The suggested sentence says 'in his whole life' and puts the blank on the scale after 'rare', where significant does not belong.
   - Reader's suggested sentence: My brother tidied his room unasked, which was not just rare but unprecedented in his whole life.

9. **unprecedented** (Words for Change and Community): A tie for first place was unprecedented: the fair had always had a single winner.
   - Reader's point: Same rival as the brother sentence, a little weaker: 'A tie for first place was significant: the fair had always had a single winner' is sensible. I found no short wording that shuts significant out without restating the card or reusing the 'rare' frame a third time, so no replacement is given. If the brother sentence is changed, this one can stand.
   - Reader's suggested sentence: none given.

10. **justify** (Academic Words II): In math, you justify each step by giving a reason for it.
   - Reader's point: Restates the card ('to give good reasons for') almost word for word, so the sentence is circular and Meaning Match is answered by matching 'reason'. The other two justify sentences also turn on that word ('Give me one good reason', 'Drivers demanded reasons'), so the word is never shown without its meaning beside it. No rival fits. The suggested sentence says the same thing without the card's words; corroborate still does not fit, because 'why it is allowed' is a reason, not more evidence.
   - Reader's suggested sentence: In math, you justify each step by explaining why it is allowed.

11. **renewable** (Words for Change and Community): Our school's solar panels provide renewable power, because sunlight never runs out.
   - Reader's point: The clue is the card's own words ('so it does not run out'), so Meaning Match is answered by matching 'runs out'. No rival fits. Lower priority than the justify sentence. In the suggested sentence, substantial and significant still fail, because sunlight arriving each morning is not a reason for a large amount.
   - Reader's suggested sentence: Our school's solar panels provide renewable power, because fresh sunlight arrives every morning.

12. **anecdotal** (Words for Arguments and Evidence): The cougar reports were only anecdotal: a few hikers' stories and not one photo.
   - Reader's point: A scoring point, not a second answer. The scorer keeps the apostrophe as part of the word, and hikers' cannot be told from hikers or hiker's by ear, so a correct spoken answer can lose the word. I ran the scorer's rule: 93 with either spelling. Rewording removes the plural possessive and changes nothing else.
   - Reader's suggested sentence: The cougar reports were only anecdotal: stories from a few hikers and not one photo.

13. **tenacious** (Academic Words I): Ms. Arsenault is tenacious: when four ways of explaining fractions failed, she tried a fifth.
   - Reader's point: Dictation only, and the name comes from main. A Grade 7 child cannot be expected to spell Arsenault from hearing, and Ms. is heard as Miss, so a good answer loses two words of fifteen. I ran the scorer's rule: 87, still a pass. No rival fits.
   - Reader's suggested sentence: Our teacher is tenacious: when four ways of explaining fractions failed, she tried a fifth.

### Checks for the final read

- A script written for this read stops with an error unless all of this holds for Grade 7: no quiz sentence is longer than 17 words (the longest is 17); the average is within two words of the 12.15 on `main` (it is 13.91, and was 13.89 before this read; the limit is 14.15); the only values that differ from the last commit are the 3 sentences above; each of the 120 quiz sentences holds its word exactly once, none holds a figure and no two are the same. 84 of the 120 differ from `main`.
- `python validate_content.py`: OK: 8 file(s) valid.
- `python check_blanks.py`: Grade 7 is 1 of 120, as before ('Overfishing can deplete the cod in the ocean.').
- Both commands read all eight lesson files. Kindergarten to Grade 3 were being edited by another editor at the same time, so the validator's result is for those files as they stood then.
- [README.md](README.md) was not edited in this read. It still lists the 'pure evil' sentence under "Also true of the files now", and its tables still give Grade 7 as 83 sentences that differ from `main` and an average of 13.89. 'One sentence from `main` still quotes two words' under 'Sentence length' above is no longer true.
- Not done: no independent reader has read the 3 new sentences. `test_game.py` and `test_starter.py` were not run in this read. Nothing was played in the game or heard in its voice, and no teacher has reviewed it.
