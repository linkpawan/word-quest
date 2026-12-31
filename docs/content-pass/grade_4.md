# Grade 4 Fill the Blank content pass

Grade 4 has 120 Fill the Blank questions (40 words, 3 quiz sentences each). 74 of them now differ from the
original file on `main`; the other 46 are as they were there.

This file is a history in three parts: round 1 (63 changed), the second round (73 changed in all), and
**Corrections** at the end, which made the sentences short again and fixed the faults a second reader still
found. Corrections is the current state. Where an earlier part disagrees with it, Corrections is right.

## How these questions are made (read this first)

A Fill the Blank question is not stored with its options. `vocab_items` in `server.py` takes one of a word's
example sentences (not the first, which is on the word card), blanks the word, and draws the three wrong options
at random from **every word of the same part of speech in the whole grade**: 15 verbs, 13 adjectives, 12 nouns.
So the wrong options cannot be chosen in this file. The only thing this file controls is the sentence, and a
sentence is sound only if none of the 11 to 14 possible rivals fits it. Every change below is therefore a
tightened or replaced sentence. The keyed word, its meaning, its part of speech, the card sentence, the number of
sentences per word and the order of words and units are unchanged. The same sentences are also used by Meaning
Match and Spell It; each still contains the exact word once.

## Near-synonym pairs that wording can only partly separate

These pairs sit in the same pool, so they can be offered together. The new sentences separate them by the
meanings the word cards give, but loose everyday English still lets the second word through:
vast / massive, observe / examine, classify / identify, classify / organize, estimate / predict, select / identify,
method / solution, habitat / shelter. A certain fix is one line of data plus a few lines in `vocab_items`
(for example, a list of pairs never to offer together); that is outside this pass.

## Changes

| Lesson | Word | Old question | New question | Why |
|---|---|---|---|---|
| Word Explorers | accurate | Check that your answer is accurate before you hand in the math test. | Check your adding twice to be sure your answer is accurate before you hand in the math test. | 'brief' also fitted an answer; checking the adding twice points only to 'no mistakes'. |
| Word Explorers | vast | The vast ocean stretched as far as we could see from the ferry. | From the ferry, the vast ocean spread out wide and flat until it met the sky. | vast means wide, massive means heavy: 'massive ocean' fitted; the sentence now says wide and flat. |
| Word Explorers | vast | Our school library has a vast collection of books about animals. | The Arctic is so vast that a plane can fly over the flat, empty snow for hours without passing a single town. | vast means wide, massive means heavy: 'massive collection' fitted just as well; the new sentence is about width and emptiness. |
| Word Explorers | vast | At night in the north, the vast sky is full of stars. | At night in the north, the vast sky spreads wide and open above us, full of stars. | vast means wide, massive means heavy: the sky has no weight, and the sentence now says wide and open. |
| Power Words | inquisitive | The inquisitive raccoon lifted the cooler lid to see what was inside. | The raccoon was too inquisitive to walk past the cooler without lifting the lid to find out what was inside. | 'wary raccoon' and 'massive raccoon' fitted; 'too ... to walk past without finding out' fits only a curious animal. |
| Power Words | massive | A massive snowplow cleared our street after the storm. | The snowplow was so massive that the ground shook as it rumbled down our street after the storm. | vast means wide, massive means heavy: 'vast snowplow' tempted; the ground shaking shows weight. |
| Power Words | massive | The library got a massive pile of new books for the reading challenge. | A blue whale is so massive that it weighs more than twenty elephants put together. | vast means wide, massive means heavy: 'vast pile' fitted (the old vast sentence was also about library books); weighing is about heaviness. |
| Power Words | massive | The old tree had a massive trunk that was too wide for us to hug. | The fallen tree had a massive trunk, so big and heavy that it took a crane to lift it off the road. | vast means wide, massive means heavy: the old clue 'too wide' pointed at vast; the clue is now weight. |
| Power Words | delicate | Grandma washes her delicate lace tablecloth by hand. | Grandma's lace tablecloth is so delicate that she washes it gently by hand so it will not tear. | 'antique lace tablecloth' fitted; 'so it will not tear' fits only delicate. |
| Power Words | considerate | The considerate player helped her opponent up after he fell on the ice. | It was considerate of the player to help her opponent up after he fell on the ice. | 'massive player' made a sensible sentence; 'It was ... of the player to help' takes only a word about kindness. |
| Power Words | antique | Grandpa winds his antique clock every Sunday morning. | The clock that Grandpa winds every Sunday is antique: it is over a hundred years old and worth a lot of money. | 'accurate', 'delicate' and 'massive' all describe a clock; the part after the colon explains only antique. |
| Power Words | antique | The antique canoe in the park office is over one hundred years old. | The canoe in the park office is over one hundred years old, so people call it an antique canoe. | 'delicate canoe' and 'massive canoe' fitted; now the age is the reason, and 'an' rules out words that start with a consonant sound. |
| Power Words | antique | Mom found an antique teapot at the yard sale. | Mom found an antique teapot at the yard sale, made long ago and worth far more than she paid. | Only 'an' ruled out 'delicate teapot'; the meaning now decides it too. |
| Power Words | brief | There was a brief snow shower, and then the sun came out. | The snow shower was so brief that it was over before I could find my mittens. | 'harsh', 'massive' and 'dense' snow shower fitted; 'over before' is about time only. |
| Power Words | brief | Write a brief note to tell your family where you are going. | Keep your note brief: one short sentence is enough to tell your family where you are going. | 'considerate note' fitted; 'one short sentence is enough' explains only brief. |
| Power Words | wary | The deer were wary and ran off when they heard our footsteps. | The deer were so wary that they ran off the moment they heard our footsteps. | 'massive' made a sensible sentence with 'and'; 'so ... that they ran off' needs a word about being careful of danger. |
| Wild Canada Words | fertile | The river floods each spring and leaves fertile mud behind. | The river floods each spring and leaves fertile mud behind, so the farmers' crops grow tall there. | 'dense mud' fitted; the crops growing tall is the result of fertile mud only. |
| Wild Canada Words | fertile | Worms help make garden soil more fertile. | Worms help make garden soil more fertile, so the vegetables grow bigger. | 'more dense' fitted; bigger vegetables follow only from fertile soil. |
| Wild Canada Words | fertile | Compost from our lunch scraps made the school garden fertile. | Compost from our lunch scraps made the school garden so fertile that the beans grew taller than we are. | 'dense' and 'massive' garden were possible; the beans growing tall decides it. |
| Wild Canada Words | harsh | The coach's words were harsh, but he said sorry later. | The coach's words were so harsh that they hurt our feelings, but he said sorry later. | 'brief' and 'accurate' words were possible; hurt feelings follow only from harsh words. |
| Wild Canada Words | harsh | Few plants grow in the harsh, dry desert. | The desert sun is so harsh that few plants can stay alive under it. | 'vast, dry desert' fitted perfectly; a sun cannot be vast or massive in this sentence, and plants dying shows unpleasant. |
| Wild Canada Words | dense | Dense fog covered the lake, so the ferry moved slowly. | The fog on the lake was so dense that we could not see the front of our own ferry. | 'vast', 'massive' and 'harsh' fog tempted; not seeing through it shows thick. |
| Wild Canada Words | dense | The dense crowd at the parade made it hard to see the floats. | The crowd at the parade was so dense that we stood squeezed shoulder to shoulder and could not move. | 'massive crowd' and 'vast crowd' fitted; squeezed shoulder to shoulder shows packed closely, not just big. |
| Wild Canada Words | dense | This bread is dense and heavy, not light and fluffy. | This small loaf of bread is dense and heavy, not light and fluffy. | 'massive and heavy' fitted; a small loaf cannot be massive or vast. |
| Thinking Words | evidence | Use evidence from the story to explain why Mia was upset. | Find two pieces of evidence in the story that show why Mia was upset. | 'Use detail from the story' fitted; 'two pieces of ... that show' takes only evidence. |
| Thinking Words | sequence | A recipe lists the steps in sequence, from first to last. | If you change the sequence of the steps and bake before you mix, the recipe will not work. | 'in detail' fitted; the sentence is now about order, and 'the ... of the steps' rules out detail and method. |
| Thinking Words | method | Our class tried a new method for learning spelling words. | Our class tried a new method of learning spelling words: we clap out each letter. | 'solution' and 'sequence' fitted; clapping out letters is a way of doing it, and 'solution of learning' is wrong. |
| Thinking Words | method | What method did you use to solve the math problem? | What method did you use to add the numbers: counting on your fingers or drawing a number line? | 'solution' fitted beside 'solve the problem'; the two choices named are ways of working, not answers. |
| Thinking Words | method | The best method for drying wet mittens is to hang them near the heater. | The best method of drying wet mittens has two steps: squeeze out the water, then hang them near the heater. | 'The best solution for' fitted; steps belong to a way of doing something. |
| Thinking Words | solution | Taking turns on the swing was a fair solution for the two friends. | Both friends wanted the swing, and taking turns was a fair solution to their problem. | 'a fair method' fitted; the problem is now named, and only 'solution to a problem' works. |
| Wild Canada Words | habitat | Polar bears need a cold, icy habitat where they can hunt seals. | The Arctic sea ice is the natural habitat of the polar bear, the place where it lives and hunts seals. | 'climate' and 'landscape' fitted 'cold, icy'; sea ice is a place to live, not weather or a view. |
| Wild Canada Words | habitat | Our class built a small habitat in a jar for the caterpillars. | Our class built a small habitat in a jar for the caterpillars, with leaves to eat and twigs to climb, just like their home outdoors. | 'shelter' fitted; food and a home, not protection, now decide it. |
| Wild Canada Words | habitat | When forests are cut down, many animals lose their habitat. | When forests are cut down, many animals lose their habitat, the place where they find food, water and a home. | 'lose their shelter' fitted; a shelter does not give food and water. |
| Wild Canada Words | shelter | The hikers built a shelter out of branches. | The hikers built a shelter out of branches to keep the rain off while they slept. | 'habitat' tempted (the class 'built a habitat'); keeping the rain off is what a shelter does. |
| Wild Canada Words | shelter | A hollow log can be a shelter for a rabbit in winter. | A hollow log can be a shelter for a rabbit, keeping it safe from wind, snow and foxes. | 'a habitat for a rabbit' fitted; safety from weather and danger is the meaning of shelter. |
| Wild Canada Words | climate | Lemon trees grow best in a warm climate. | The climate of California is warm and sunny for most of the year, so lemon trees grow well there. | 'warm habitat' fitted; a place has a climate, and only weather can be warm and sunny most of the year. |
| Wild Canada Words | climate | Scientists study how the climate is changing around the world. | By comparing weather records from the last hundred years, scientists study how the climate is changing. | 'landscape' and 'habitat' also change; weather records over many years point only to climate. |
| Wild Canada Words | drought | The town asked people to save water because of the drought. | It had not rained for two months, so the town asked people to save water because of the drought. | 'because of the climate' fitted; two months without rain is a drought. |
| Word Explorers | hesitate | If you hesitate too long, the other team will steal the puck. | If you hesitate too long, unsure where to pass, the other team will steal the puck. | 'observe too long' fitted; being unsure is what makes a player hesitate. |
| Word Explorers | observe | In science class, we observe how ice melts in a warm room. | In science class, we stand back and observe the ice for ten minutes as it melts in a warm room. | 'examine' and 'predict how ice melts' fitted; standing back and watching over time is observing, not a close look or a guess. |
| Word Explorers | observe | Scientists observe the stars through a giant telescope. | Night after night, scientists observe the far-off stars through a giant telescope to see how they move. | 'identify', 'classify' and 'examine the stars' fitted; watching night after night how far-off things move is observing. |
| Word Explorers | observe | If you observe the goalie closely, you will see which side she guards. | If you observe the goalie from the bench during the game, you will see which side she guards. | 'examine ... closely' fitted (closely is in examine's meaning); from the bench you can only watch. |
| Word Explorers | persuade | Our posters helped persuade students to recycle their juice boxes. | Our posters gave good reasons and helped persuade students that recycling juice boxes matters. | 'require', 'organize' and 'select students to recycle' fitted the grammar; only persuade takes 'students that ...', and reasons are how you persuade. |
| Word Explorers | persuade | Kofi could not persuade his little sister to try the spicy soup. | No matter what he said, Kofi could not persuade his little sister to try the spicy soup. | 'require his sister to' fitted the grammar; 'no matter what he said' shows he was trying to get her to agree. |
| Power Words | examine | We used a magnifying glass to examine the leaf. | We used a magnifying glass to examine every tiny vein of the leaf up close. | 'observe', 'identify' and 'classify the leaf' fitted; every tiny vein, up close, is a close look. |
| Power Words | examine | Examine the picture closely and find the hidden owl. | Hold the picture near your eyes and examine it inch by inch to find the hidden owl. | 'Observe the picture closely' fitted; near your eyes and inch by inch is examining. |
| Power Words | examine | The coach will examine the video to see who scored. | The coach will freeze the video and examine one picture up close to see whose stick touched the puck. | 'observe the video' fitted (watching); a frozen picture looked at up close is examined. |
| Thinking Words | estimate | We had to estimate how long the hike would take before it got dark. | We had no watch, so we had to estimate the time from how low the sun was, and we were off by only ten minutes. | 'predict how long' fitted; a careful guess at an amount, a little off, is an estimate. |
| Thinking Words | estimate | The builder will estimate how much wood the new deck needs. | Before she measures, the builder will estimate the wood for the new deck at about fifty boards. | 'predict' and 'identify how much' fitted; '... at about fifty boards' is a guess at an amount. |
| Thinking Words | estimate | Before the race, I estimate my time and then check it with a stopwatch. | Without a ruler, I can only estimate the length of the fish, so I say about thirty centimetres and then measure it to check. | 'predict my time' fitted before a race; the fish is already here, so nothing is predicted, only guessed at. |
| Thinking Words | conclude | After testing the paper airplanes, we conclude that the ones with folded wings fly farthest. | After thinking about all ten test results, we conclude that paper airplanes with folded wings fly farthest. | 'observe that' fitted; deciding after thinking about results is concluding. |
| Thinking Words | conclude | What can you conclude about the character from the way she acts? | From the facts that she shares her lunch and helps her brother, what can you conclude about the character? | 'observe about the character' fitted; working from stated facts to a decision is concluding. |
| Thinking Words | identify | Use the map to identify the capital city of Manitoba. | Use the map to identify the capital city of Manitoba, and write its name on the line. | 'examine' and 'select the capital city' fitted; finding it and naming it is identifying. |
| Thinking Words | identify | The teacher asked us to identify the main idea of the paragraph. | After we read the paragraph, the teacher asked us to identify its main idea and say it in our own words. | 'select', 'examine' and 'predict the main idea' fitted; after reading, with no choices given, you find it and name it. |
| Thinking Words | organize | Every Sunday, Dad helps me organize my hockey bag. | Every Sunday, Dad helps me organize my hockey bag so that each piece of gear is neatly in its own place. | 'examine my hockey bag' fitted; neatly in its own place is the result of organizing. |
| Thinking Words | classify | Can you classify these rocks by colour and size? | Can you classify each of these rocks as smooth, rough or shiny, so we know which group it belongs to? | 'organize' and 'identify these rocks by colour and size' fitted; '... each rock as ...' rules out organize, and the point is the group. |
| Thinking Words | classify | The librarian helped us classify the books as fiction or nonfiction. | The librarian helped us classify the books as fiction or nonfiction, so each one went on the shelf with its group. | 'identify the books as' fitted; putting each with its group is classifying. |
| Thinking Words | classify | At the recycling centre, workers classify paper, plastic and metal. | At the recycling centre, workers classify every item as paper, plastic or metal and drop it into the bin for its group. | Almost any verb fitted (organize, examine, select, identify, require); sorting each item into its group is classifying. |
| Thinking Words | select | The coach will select two players to be team captains. | After watching all twenty players, the coach will select two of them as team captains. | 'persuade' and 'require two players to be' fitted; 'two of them as captains' from twenty is a choice. |
| Thinking Words | select | At the market, Mom likes to select the ripest peaches. | At the market, Mom takes her time to select six ripe peaches from the pile for her basket. | 'identify' and 'examine the ripest peaches' fitted; taking some from the pile for her basket is choosing. |
| Thinking Words | select | Select the best answer from the four choices. | With ten flavours at the ice cream shop, it took Zoe five minutes to select just one for her cone. | 'Identify the best answer' means the same on a test; picking one flavour of ten for herself is only choosing. |
| Wild Canada Words | migrate | Monarch butterflies migrate all the way to Mexico. | Each fall, monarch butterflies migrate all the way to Mexico, and each spring they fly north again. | 'survive all the way to Mexico' fitted; moving with the seasons, there and back, is migrating. |
| Wild Canada Words | survive | Camels can survive for days in the desert without drinking. | Camels can survive for days in the hot desert without drinking, when other animals would die of thirst. | 'migrate for days in the desert' fitted; the contrast with dying is about staying alive. |

## Second round: fixes after an independent read

An independent reader judged all 120 questions against every word of the same kind in the grade and listed
faults in 43 of them (faults 2 to 40 of the list; faults 39 and 40 cover three questions each).
40 questions were changed and 3 were left as they were. 10 of the 40 had not been touched in the
first round, so 73 of the 120 questions now differ from the original file. As before, only quiz sentences
changed: every keyed word, meaning, part of speech and card sentence is the same, and each word still has
three quiz sentences.

What is new in the approach, pair by pair:

- **vast / massive, dense / massive.** In everyday English 'massive' just means huge, so it fits any big thing.
  'vast' now only describes things that cannot be heavy (a distance, empty space, the sky), and 'dense' only
  things that are plainly not big (fur, a small patch of fog, a small loaf).
- **classify / identify / organize.** 'classify X as Y' lets identify in, so all three sentences now use
  'classify every X into one of N groups', which identify cannot take. The things classified (all rocks, clouds,
  all animals) cannot be arranged neatly, which is the card meaning of organize.
- **observe / examine.** observe is now followed by something happening ('observe the ice cube melt'), a frame
  examine cannot take; examine is a search of a still thing ('examine each tire for holes').
- **habitat / shelter.** One habitat sentence is about a plant, the other names both words; the shelter is used
  only until a storm passes.
- **select / identify.** select is a free choice ('any two', 'any six I like'); identify recognizes one single
  thing 'as' a named one.
- **'a' or 'an' before the blank.** Four questions were answered by 'an' alone, because few words in the grade
  start with a vowel. The blank no longer follows an article in those four.

Facts used in the new sentences, from general knowledge and not looked up for this pass: the train from Toronto
to Vancouver takes about four days; no spacecraft built so far could reach another star in thousands of years;
rocks are grouped into three types by how they form; there are ten main kinds of cloud; animals divide into
those with and without a backbone; the trillium is Ontario's official flower and grows in woodland; a hockey
coach may call a time-out; working sled dogs eat far more than pet dogs; beaver fur keeps water from the skin.

### Changed

| Fault | Lesson | Word | Old question | New question | Why |
|---|---|---|---|---|---|
| 2 | Wild Canada Words | dense | The crowd at the parade was so dense that we stood squeezed shoulder to shoulder and could not move. | A beaver's fur is so dense, with the hairs packed tightly together, that water cannot soak through to its skin. | 'a massive crowd' is correct English and squeezes people just as well. Fur cannot be massive or vast, and 'packed tightly together' is the card meaning. |
| 3 | Thinking Words | classify | At the recycling centre, workers classify every item as paper, plastic or metal and drop it into the bin for its group. | We can classify every animal into one of two big groups: animals with a backbone and animals without one. | 'identify every item as paper, plastic or metal' fitted exactly. '... into one of two groups' rules out identify, and all the world's animals cannot be arranged neatly. |
| 4 | Thinking Words | classify | The librarian helped us classify the books as fiction or nonfiction, so each one went on the shelf with its group. | Weather scientists classify every cloud in the sky into one of ten main kinds by its shape and how high it floats. | 'identify the books as ...' fitted, and the organize card is about books on a shelf. Clouds cannot be arranged neatly, and '... into one of ten kinds' rules out identify. |
| 5 | Thinking Words | classify | Can you classify each of these rocks as smooth, rough or shiny, so we know which group it belongs to? | Scientists classify every rock on Earth into one of three types by the way it was formed. | 'identify each rock as ...' fitted, and smooth, rough and shiny overlap. The three rock types do not overlap, 'identify ... into' is not English, and nobody can arrange every rock on Earth. |
| 6 | Word Explorers | vast | The Arctic is so vast that a plane can fly over the flat, empty snow for hours without passing a single town. | Outer space is so vast and empty that a spaceship could fly for thousands of years without reaching another star. | 'massive' fitted (a huge land) and 'harsh' was defensible (too harsh for towns). Empty space cannot be heavy, and harshness does not explain the long flight. |
| 7 | Word Explorers | vast | From the ferry, the vast ocean spread out wide and flat until it met the sky. | The distance from Toronto to Vancouver is so vast that the train trip takes about four days. | 'the massive ocean' is ordinary English. A distance has no weight, so only 'large and wide' fits it; four days by train shows how far. |
| 9 | Word Explorers | observe | Night after night, scientists observe the far-off stars through a giant telescope to see how they move. | Night after night, scientists use a giant telescope to observe a far-off comet move slowly across the sky. | A telescope is also how you look closely at a star, so 'examine' fitted. 'observe a comet move' is watching something happen, and no other verb in the grade fits that frame. |
| 10 | Word Explorers | observe | In science class, we stand back and observe the ice for ten minutes as it melts in a warm room. | In science class, we stand back for ten minutes and observe the ice cube slowly melt into a puddle. | 'examine the ice for ten minutes' was sayable. You can observe (watch) a thing melt, but you cannot examine, identify or predict 'the ice cube slowly melt'. |
| 11 | Power Words | examine | We used a magnifying glass to examine every tiny vein of the leaf up close. | We turned the leaf over and used a magnifying glass to examine both sides for tiny insect eggs. | Science classes 'observe with a magnifying glass'. Turning the leaf over to check both sides for eggs is a close search, and 'observe ... for eggs' is not English. |
| 12 | Power Words | examine | The coach will freeze the video and examine one picture up close to see whose stick touched the puck. | The librarian will examine each returned book for torn pages before she puts it back on the shelf. | 'select one picture' fitted after 'freeze the video', and 'observe' fitted too. Checking each book for torn pages fits only a close look. |
| 13 | Power Words | examine | Hold the picture near your eyes and examine it inch by inch to find the hidden owl. | Before the bike trip, Dad will kneel down and examine each tire for tiny holes. | 'observe it' was defensible, and 'Hold the picture near your eyes' was odd. Kneeling to check each tire for holes is a close look for something. |
| 14 | Wild Canada Words | habitat | Our class built a small habitat in a jar for the caterpillars, with leaves to eat and twigs to climb, just like their home outdoors. | The shady forest floor is the natural habitat of the trillium, Ontario's official flower, which grows wild there every spring. | 'built a small shelter' fitted and echoed the shelter sentence; a jar is also not a natural home. A plant has a habitat but no shelter. |
| 15 | Wild Canada Words | shelter | A hollow log can be a shelter for a rabbit, keeping it safe from wind, snow and foxes. | When the hail began, a rabbit darted into a hollow log and used it as a shelter until the storm had passed. | 'a habitat for a rabbit' fitted, in the same frame as the habitat card. A log used only until the storm passes is protection, not a home. |
| 16 | Wild Canada Words | habitat | When forests are cut down, many animals lose their habitat, the place where they find food, water and a home. | When forests are cut down, animals lose more than a shelter: they lose their whole habitat, the place where they find food, water and a home. | 'lose their shelter' was true and natural. The sentence now sets the two words against each other. |
| 17 | Thinking Words | method | The best method of drying wet mittens has two steps: squeeze out the water, then hang them near the heater. | Hanging wet mittens near the heater is a quicker method of drying them than leaving them in your coat pockets. | The clue was steps in order, which is what the sequence sentences teach. Two ways of drying are now compared, with no steps. |
| 18 | Thinking Words | estimate | Without a ruler, I can only estimate the length of the fish, so I say about thirty centimetres and then measure it to check. | With no ruler in the boat, I can only estimate the length of the fish in my hands: about thirty centimetres. | The speaker had no ruler and then measured the fish. Nothing is measured now, so 'predict, then measure to check' no longer applies; the fish is already in hand. |
| 19 | Word Explorers | hesitate | The shy puppy would hesitate before taking a treat from a stranger. | The shy puppy loved treats, but it would always hesitate to take one from a stranger's hand. | 'observe before taking a treat' (watch first) made sense. No other verb in the grade fits '... to take one', and 'loved treats, but' shows the puppy is unsure. |
| 21 | Thinking Words | select | After watching all twenty players, the coach will select two of them as team captains. | The coach may select any two of her twenty players as team captains, and she is taking all week to decide. | 'identify two of them as team captains' fitted. 'may ... any two' and 'decide' make it a free choice, not something found out. |
| 22 | Thinking Words | select | At the market, Mom takes her time to select six ripe peaches from the pile for her basket. | At the market, Mom lets me select any six peaches I like for our basket, so I take my time. | 'identify' (find the ripe ones) and 'examine six ripe peaches' were arguable. 'any six I like for our basket' is a choice. |
| 23 | Thinking Words | identify | Use the map to identify the capital city of Manitoba, and write its name on the line. | The map had no names on it, but Priya could still identify one long lake as Lake Winnipeg by its shape. | 'Select the capital city' is how worksheets say it. Nothing is chosen now: one lake is recognized and named. One lake is not a group, so 'classify' does not fit either. |
| 24 | Thinking Words | identify | Ella could identify her lost mitten by the star on the cuff. | When the teacher held up a lost mitten, Ella could identify it as hers by the star on the cuff. | 'select' (pick out her mitten from the others) was defensible. There is only one mitten now, so nothing is chosen; she recognizes it. |
| 25 | Thinking Words | conclude | From the facts that she shares her lunch and helps her brother, what can you conclude about the character? | The girl in the story shares her lunch and helps her brother, so from these facts we can conclude that she is kind. | 'what can you predict about the character' is a normal reading question, and 'From the facts that ...' was stiff. Deciding from two facts what she is like now is concluding. |
| 26 | Thinking Words | conclude | After thinking about all ten test results, we conclude that paper airplanes with folded wings fly farthest. | The snowman is gone and a puddle sits where it stood, so we can conclude that it melted while we were at school. | 'we observe that ...' is normal science English. Nobody saw the snowman melt, so it can only be decided from the facts; it is in the past, so it cannot be predicted. |
| 27 | Word Explorers | predict | Nobody could predict which team would win the close game. | The two teams were so evenly matched that nobody could predict how the game would end. | 'identify' and 'select which team would win' (pick the winner) were arguable. 'how the game would end' has not happened yet and cannot be picked or named. |
| 28 | Thinking Words | organize | The student council will organize a food drive in December. | After the food drive, the student council will organize the cans into neat rows on the shelves, with every label facing the front. | The sentence used organize as 'plan an event', not the card meaning 'arrange neatly', and 'conclude a food drive' (finish it) was arguable. Same food drive, now neat rows. |
| 29 | Thinking Words | estimate | Before she measures, the builder will estimate the wood for the new deck at about fifty boards. | Without counting, the builder can estimate the number of boards in the pile at a glance: about fifty. | 'estimate the wood ... at about fifty boards' was awkward English. The boards are in a pile now, so this is a guess at an amount, not a prediction. |
| 30 | Wild Canada Words | erode | Over many years, the river will erode a deep canyon. | Over many years, the river will erode the soft rock beneath it and cut a deep canyon. | With the card meaning, 'wear away a deep canyon' read as destroying the canyon. The river now wears away rock, and that makes the canyon. |
| 31 | Power Words | brief | The soccer coach called a brief time-out to change the plan. | The hockey coach called a brief time-out to change the plan. | Fact: a soccer coach cannot call a time-out; a hockey coach can. |
| 32 | Power Words | delicate | Grandma's lace tablecloth is so delicate that she washes it gently by hand so it will not tear. | Grandma's new lace tablecloth is so delicate that she always washes it gently by hand to keep it from tearing. | 'antique' was arguable for Grandma's tablecloth, and 'so ... that ... so' was clumsy. The tablecloth is now new. |
| 33 | Wild Canada Words | harsh | The coach's words were so harsh that they hurt our feelings, but he said sorry later. | The coach's voice was so harsh when he shouted that it hurt our feelings, but he said sorry later. | 'accurate' was defensible (the truth hurt). A shouting voice cannot be accurate or brief. |
| 34 | Wild Canada Words | survive | Camels can survive for days in the hot desert without drinking, when other animals would die of thirst. | Camels can go without water for days in the hot desert and still survive, when other animals would die of thirst. | 'migrate for days in the hot desert' (travel) was arguable. 'go without water ... and still ...' leaves only staying alive. |
| 35 | Wild Canada Words | dense | The fog on the lake was so dense that we could not see the front of our own ferry. | The patch of fog on the lake was small, but it was so dense that we could not see the front of our own ferry as we passed through it. | 'massive' (so much fog) was arguable. A small patch cannot be massive or vast. |
| 37 | Word Explorers | accurate | The weather report was accurate, so we packed umbrellas and stayed dry. | The weather report called for rain at noon, and it was accurate: the first drops fell at exactly twelve o'clock. | The old sentence never said what the report forecast, and nobody packs an umbrella because a report was accurate. Now the report says rain at noon and the rain comes at noon. |
| 38 | Word Explorers | obstacle | Learning a new language was an obstacle, but Lina practised English every day. | Not knowing English was the biggest obstacle Lina faced at her new school, but she practised every day and got past it. | Learning the language was not the obstacle, not knowing it was; and 'an' gave the answer away. 'the biggest ... Lina faced' and 'got past it' decide by meaning. |
| 39 | Word Explorers | obstacle | The beaver dam was an obstacle for our canoe, so we carried it around. | The beaver dam was the only obstacle between us and the lake, so we carried our canoe around it and paddled on. | 'an' gave the answer away, and 'carried it around' could mean the dam. 'the only ... between us and the lake' is something in the way. |
| 39 | Power Words | antique | The canoe in the park office is over one hundred years old, so people call it an antique canoe. | The canoes in the park office are over one hundred years old and very valuable, so people call them antique canoes. | 'an' gave the answer away. The plural needs no article, and old and valuable is the card meaning. |
| 39 | Power Words | antique | Mom found an antique teapot at the yard sale, made long ago and worth far more than she paid. | The teapot Mom found at the yard sale was made two hundred years ago and is worth far more than she paid, which makes it antique. | 'an' gave the answer away. Without it 'delicate teapot' would fit again, so age and value are now the stated reason: 'which makes it ...'. |
| 40 | Word Explorers | accurate | Check your adding twice to be sure your answer is accurate before you hand in the math test. | Check your addition twice to be sure your answer is accurate before you hand in the math test. | Wording only: 'your addition' is the natural phrase. |
| 40 | Power Words | inquisitive | The raccoon was too inquisitive to walk past the cooler without lifting the lid to find out what was inside. | The raccoon was so inquisitive that it had to lift the lid of the cooler to find out what was inside. | Wording only: 'too ... to ... without' was a double negative. 'so ... that it had to ... find out' says the same thing plainly. |
| 40 | Thinking Words | require | Most parks require dogs to be on a leash. | Sled dogs work hard in the cold, so they require far more food than pet dogs do. | The old sentence meant 'demand by rule', but the card and the feedback say 'to need'. |

### Left as they were

| Fault | Lesson | Word | Question | Why it stays |
|---|---|---|---|---|
| 8 | Word Explorers | vast | At night in the north, the vast sky spreads wide and open above us, full of stars. | The reader calls 'massive sky' unusual, and it is: a sky cannot be heavy, and the sentence says wide and open. The only case for massive is 'it means huge', which no wording can remove; see the note on pairs below. |
| 20 | Word Explorers | hesitate | If you hesitate too long, unsure where to pass, the other team will steal the puck. | 'unsure' is the card meaning word for word, and 'observe' has nothing to watch in this sentence. The reader agrees the clue points clearly to hesitate. |
| 36 | Thinking Words | detail | The map shows every detail of the hiking trail, even the small bridges. | A bridge helps you along the trail and does not block it, so 'even the small bridges' cannot be an example of an obstacle; 'obstacle of the trail' is also not English. |

Faults 1 and 41 are the reader's notes on method, not faults. Both agree with 'How these questions are made' above.

### What wording still cannot settle

The reader's closing note is right, and it repeats the one at the top of this file: these words share a pool,
so they can still be offered together, and a child who uses the looser everyday sense has a thin case in a few
questions. After this round the thin cases are: 'massive' for vast (the distance, outer space and sky
sentences), 'organize' for classify ('organize every animal into one of two groups'), 'predict' or 'identify'
for estimate (the boards and the fish), and 'delicate' for antique now that 'an' is gone. A teacher would not
have to accept any of them. Removing them for certain needs a short list of pairs never to offer together, read
by `vocab_items` in `server.py`: vast / massive, dense / massive, classify / identify, classify / organize,
observe / examine, habitat / shelter, select / identify, estimate / predict, method / solution,
method / sequence, antique / delicate. That is a code change and was not part of this pass.

## Corrections: shorter sentences, and the faults from the second read

Done by an AI editor, like everything above. No teacher has reviewed it, and the new questions were not played
in the running game or heard in its voice. This section is the current state of the Grade 4 questions.

The two rounds above left three problems, described in [README.md](README.md): things outside the quiz
sentences had been changed, the sentences had grown much longer, and the second reader still found questions
where another option can be defended. The same sentences are read aloud in Say It Out Loud and typed from
hearing in Write What You Hear, so a long one is too hard for a Grade 4 child to say or to write from memory.

### 1. Restore: nothing in Grade 4 needed it

The file was compared with `main` by script. With the quiz sentences set aside (every example sentence but the
first, which is the word card), the Grade 4 file is identical to `main`: every taught word, meaning, kind, word
card, teaching panel, stored question, explanation and writing task. 0 items were restored.

Three quiz sentences had been changed in round 2 for a reason other than a second answer: the time-out is
called by a hockey coach (a soccer coach cannot call one), require is used as "to need" as its card says, and
the river wears away rock instead of "eroding a canyon". They are quiz sentences, the reasons hold, and all
three are kept (the last two shortened).

### 2. Shorter sentences

The limits: no quiz sentence longer than the longest one on `main`, and the grade's average within two words
of the average on `main`.

| Words in a quiz sentence | On `main` | Before the corrections | Now |
|---|---|---|---|
| Average | 10.86 | 15.66 | 12.37 |
| Longest | 16 | 30 | 16 |
| Sentences over 16 words | 0 | 57 | 0 |

The limit on the average is 12.86. All 57 sentences over 16 words were rewritten. 9 more that were inside the
limit were trimmed by one to four words to bring the average down. One sentence is 4 words longer than
before, because it fixes a reader's fault (the caribou). 67 quiz sentences changed in all; 74 of the 120 now
differ from `main` and 46 are as they were there.

The wrong options still cannot be chosen in this file: `validate_content.py` and `vocab_items` accept a word
only as word, meaning, sentences and kind, so there is nowhere to store them without a change to `server.py`.
A short sentence is kept to one answer by wording alone, in four ways:

- **A result or a reason that only the answer explains.** "The river mud is so fertile that crops grow tall in
  it." "Grandpa's clock is antique: it was made over a hundred years ago."
- **A frame that only the answer takes.** "observe an ice cube melt", "hesitate to take", "examine each tire
  for tiny holes", "identify the voice as Grandma's", "persuade students that".
- **The rival named in the sentence.** "An iceberg is massive, but the ocean is vast: wider than you can see."
  Massive cannot be the answer when the sentence has just used it for the other thing and said "but".
- **One thing, where the rival needs many.** You can organize rocks into groups, but you cannot organize one
  bat, so "In which group would you classify a bat" leaves only classify.

### 3. The second reader's seven points

| Reader's point | Questions | What was done |
|---|---|---|
| classify: organize also fits "... every X into groups" | 3 | Fixed by wording. All three now put one thing in its group (a bat, a spider, a tomato). |
| vast: massive also fits, because it just means huge | 3 | Fixed by wording. All three now call something else massive and set the vast thing against it with "but". |
| vast: harsh also fits "so harsh and empty" | 1 | Fixed. "and empty" is gone; the clue is that the next star is very far away. |
| observe: examine also fits the goalie question | 1 | Fixed with the reader's own fix: "observe the goalie make save after save". |
| migrate: require also fits the caribou question | 1 | Fixed with the reader's own fix: "Each spring ... north". |
| examine: observe is a thin case in all three | 3 | Part fixed. The weakest (the leaf under a magnifying glass, where science classes do say observe) was replaced. The other two keep "examine each X for Y" and are only shorter. See "Still open". |
| select: no question shows it as a test instruction | 1 | Fixed. "On this test, you may select any two questions and skip the rest." replaces the ice cream question. |

### Changed

"Words" is the length before and now. Where the reason does not name a reader's fault, the sentence was changed
only to shorten it, and the reason says what keeps it to one answer.

| Lesson | Word | Before the corrections | Now | Words | Why |
|---|---|---|---|---|---|
| Word Explorers | accurate | The weather report called for rain at noon, and it was accurate: the first drops fell at exactly twelve o'clock. | The weather report was accurate: the rain started at noon, just as it said. | 20 to 14 | What the report said and what happened are still side by side, so 'brief' and 'harsh' do not fit. |
| Word Explorers | accurate | Check your addition twice to be sure your answer is accurate before you hand in the math test. | Add the numbers again to check that your answer is accurate. | 18 to 11 | Adding again is a check for mistakes, which only accurate describes. |
| Word Explorers | hesitate | If you hesitate too long, unsure where to pass, the other team will steal the puck. | If you hesitate, unsure where to pass, the other team will steal the puck. | 16 to 14 | 'unsure', the card's own word, is kept. |
| Word Explorers | hesitate | The shy puppy loved treats, but it would always hesitate to take one from a stranger's hand. | The shy puppy would always hesitate to take a treat from a stranger. | 17 to 13 | 'hesitate to take' is kept: no other verb in the grade fits before 'to take'. |
| Word Explorers | observe | In science class, we stand back for ten minutes and observe the ice cube slowly melt into a puddle. | In science class, we observe an ice cube slowly melt into a puddle. | 19 to 13 | 'observe something melt' is kept: examine, identify and predict cannot take that frame. |
| Word Explorers | observe | Night after night, scientists use a giant telescope to observe a far-off comet move slowly across the sky. | Through a telescope, scientists observe a comet move slowly across the sky. | 18 to 12 | 'observe a comet move' is kept, the same frame. |
| Word Explorers | observe | If you observe the goalie from the bench during the game, you will see which side she guards. | From the bench, we observe the goalie make save after save. | 18 to 11 | **Reader fault:** 'examine the goalie' fitted. Now 'observe the goalie make save after save', the frame the other two observe questions use and the reader's own fix. |
| Word Explorers | predict | The two teams were so evenly matched that nobody could predict how the game would end. | The teams were so evenly matched that nobody could predict how the game would end. | 16 to 15 | One word less; nothing else changed. |
| Word Explorers | obstacle | Not knowing English was the biggest obstacle Lina faced at her new school, but she practised every day and got past it. | Not knowing English was the biggest obstacle Lina faced at her new school. | 22 to 13 | 'the biggest ... Lina faced' decides it; the ending was not needed. |
| Word Explorers | obstacle | The beaver dam was the only obstacle between us and the lake, so we carried our canoe around it and paddled on. | The beaver dam was the only obstacle that blocked our canoe on the river. | 22 to 14 | 'blocked' is the card meaning; a shelter or a detail does not block a canoe. |
| Word Explorers | persuade | Our posters gave good reasons and helped persuade students that recycling juice boxes matters. | Our posters gave good reasons to persuade students that recycling matters. | 14 to 11 | 'persuade students that ...' is kept: no other verb in the grade takes it. |
| Word Explorers | persuade | No matter what he said, Kofi could not persuade his little sister to try the spicy soup. | No matter what he said, Kofi could not persuade his sister to try the soup. | 17 to 15 | 'No matter what he said' is kept: it shows he was trying to get her to agree, not giving an order. |
| Word Explorers | vast | The distance from Toronto to Vancouver is so vast that the train trip takes about four days. | An iceberg is massive, but the ocean is vast: wider than you can see. | 17 to 14 | **Reader fault:** 'massive' fitted, because in everyday English it just means huge. The sentence now calls another thing massive and sets the ocean against it with 'but', so massive cannot also be the answer. 'wider than you can see' is the card meaning and rules out harsh. |
| Word Explorers | vast | Outer space is so vast and empty that a spaceship could fly for thousands of years without reaching another star. | The sun is massive, but space is vast: the next star is very far away. | 20 to 15 | **Two reader faults:** 'massive', and 'harsh' beside 'and empty'. The same contrast with 'but'; 'and empty' is gone, and a star that is far away explains only vast. |
| Word Explorers | vast | At night in the north, the vast sky spreads wide and open above us, full of stars. | Up north, the mountains are massive, but the open sky above them is vast. | 17 to 14 | **Reader fault:** 'massive sky'. The same contrast, with the mountains as the massive thing. |
| Power Words | inquisitive | The raccoon was so inquisitive that it had to lift the lid of the cooler to find out what was inside. | The raccoon was so inquisitive that it just had to peek inside the cooler. | 21 to 14 | 'just had to peek' fits only a curious animal; a wary one would stay away. |
| Power Words | massive | The snowplow was so massive that the ground shook as it rumbled down our street after the storm. | The snowplow was so massive that the ground shook as it rumbled past. | 18 to 13 | The ground shaking is kept as the clue to weight. |
| Power Words | massive | A blue whale is so massive that it weighs more than twenty elephants put together. | A blue whale is so massive that it weighs more than twenty elephants. | 15 to 13 | 'put together' was not needed. |
| Power Words | massive | The fallen tree had a massive trunk, so big and heavy that it took a crane to lift it off the road. | The bison was so massive that the wooden bridge creaked under its weight. | 22 to 13 | A tree trunk can also be called dense (the card says 'thick'), so the heavy thing is now an animal. 'under its weight' is the clue. |
| Power Words | delicate | Grandma's new lace tablecloth is so delicate that she always washes it gently by hand to keep it from tearing. | The new lace tablecloth is so delicate that Grandma washes it gently by hand. | 20 to 14 | 'new' still rules out antique, and 'gently' rules out massive. |
| Power Words | considerate | It was considerate of the player to help her opponent up after he fell on the ice. | It was considerate of her to help the other player up off the ice. | 17 to 14 | 'It was ... of her to help' is kept: it takes only a word about kindness. |
| Power Words | antique | The clock that Grandpa winds every Sunday is antique: it is over a hundred years old and worth a lot of money. | Grandpa's clock is antique: it was made over a hundred years ago. | 22 to 12 | The age after the colon is the reason, so accurate, delicate and massive do not fit. No 'an' before the blank. |
| Power Words | antique | The canoes in the park office are over one hundred years old and very valuable, so people call them antique canoes. | The old canoe is antique, so it is worth far more than a new one. | 21 to 15 | Being worth more than a new one follows only from antique, the 'valuable' half of the card meaning. |
| Power Words | antique | The teapot Mom found at the yard sale was made two hundred years ago and is worth far more than she paid, which makes it antique. | Mom's teapot was made two hundred years ago, which makes it antique. | 26 to 12 | 'made two hundred years ago, which makes it ...' is kept. |
| Power Words | brief | The snow shower was so brief that it was over before I could find my mittens. | The snow shower was so brief that it ended before I found my mittens. | 16 to 14 | Two words less; 'ended before' is still about time only. |
| Power Words | brief | Keep your note brief: one short sentence is enough to tell your family where you are going. | Keep your note brief: one short sentence is enough. | 17 to 9 | 'one short sentence is enough' is the whole clue. |
| Power Words | wary | The deer were so wary that they ran off the moment they heard our footsteps. | The deer were so wary that they ran off when they heard our footsteps. | 15 to 14 | One word less; nothing else changed. |
| Power Words | examine | We turned the leaf over and used a magnifying glass to examine both sides for tiny insect eggs. | Mom will examine my scraped knee for bits of gravel before she cleans it. | 18 to 14 | **Reader fault (the weakest examine question):** science classes do 'observe a leaf with a magnifying glass'. A knee searched for gravel is not something you watch. |
| Power Words | examine | Before the bike trip, Dad will kneel down and examine each tire for tiny holes. | Before the bike trip, Dad will examine each tire for tiny holes. | 15 to 12 | 'examine each tire for tiny holes' is kept. |
| Power Words | examine | The librarian will examine each returned book for torn pages before she puts it back on the shelf. | The librarian will examine each returned book for torn pages. | 18 to 10 | 'examine each returned book for torn pages' is kept. |
| Thinking Words | estimate | We had no watch, so we had to estimate the time from how low the sun was, and we were off by only ten minutes. | By lifting the watermelon, Mom could estimate its weight at about five kilograms. | 25 to 13 | Cut short, the old sentence let 'identify the time' in. A weight guessed 'at about five kilograms' is an amount, and nothing is predicted. |
| Thinking Words | estimate | Without counting, the builder can estimate the number of boards in the pile at a glance: about fifty. | Without counting, the builder can estimate the number of boards: about fifty. | 18 to 12 | 'Without counting ... about fifty' is kept. |
| Thinking Words | estimate | With no ruler in the boat, I can only estimate the length of the fish in my hands: about thirty centimetres. | With no ruler, I can only estimate the length of the fish: about thirty centimetres. | 21 to 15 | 'With no ruler ... about thirty centimetres' is kept. |
| Thinking Words | conclude | The snowman is gone and a puddle sits where it stood, so we can conclude that it melted while we were at school. | Only a puddle is left of our snowman, so we conclude that it melted overnight. | 23 to 15 | Nobody saw the snowman melt overnight, so it is decided from the puddle, not observed, and it is past, so not predicted. |
| Thinking Words | conclude | The girl in the story shares her lunch and helps her brother, so from these facts we can conclude that she is kind. | With the car gone and the lights off, we conclude that nobody is home. | 23 to 14 | Cut short, the sentence about a kind character let 'observe that she is kind' in. What is decided is now something nobody can see. |
| Thinking Words | identify | The map had no names on it, but Priya could still identify one long lake as Lake Winnipeg by its shape. | Look at this leaf. Can you identify the tree it fell from? | 21 to 12 | With several lakes on a map, 'select one lake' could be argued. Now there is one leaf and one tree to find and name. |
| Thinking Words | identify | After we read the paragraph, the teacher asked us to identify its main idea and say it in our own words. | I could identify the voice on the phone as Grandma's after one word. | 21 to 13 | Cut short, the main idea sentence let 'examine' and 'select' back in. 'identify the voice as Grandma's' takes no other verb. |
| Thinking Words | identify | When the teacher held up a lost mitten, Ella could identify it as hers by the star on the cuff. | Ella could identify the lost mitten as hers by the star on its cuff. | 20 to 14 | 'identify the mitten as hers by the star' is kept. There is one mitten, so nothing is chosen. |
| Thinking Words | sequence | If you change the sequence of the steps and bake before you mix, the recipe will not work. | Do the steps of a recipe in the right sequence, from first to last. | 18 to 14 | 'in the right ..., from first to last' takes only sequence; 'in the right detail' is not English. |
| Thinking Words | method | What method did you use to add the numbers: counting on your fingers or drawing a number line? | Which method did you use to add: counting on fingers or drawing a number line? | 18 to 15 | The two ways named after the colon are kept. |
| Thinking Words | method | Hanging wet mittens near the heater is a quicker method of drying them than leaving them in your coat pockets. | Hanging mittens by the heater is a quicker method of drying them than using a towel. | 20 to 16 | Two ways of drying are still compared, and 'solution of drying' is not English. |
| Thinking Words | organize | After the food drive, the student council will organize the cans into neat rows on the shelves, with every label facing the front. | After the food drive, we will organize the cans into neat rows. | 23 to 12 | 'into neat rows' is kept, the card meaning. |
| Thinking Words | organize | Every Sunday, Dad helps me organize my hockey bag so that each piece of gear is neatly in its own place. | Dad helps me organize my hockey bag so every piece of gear has its place. | 21 to 15 | 'so every piece of gear has its place' is the result of organizing; examining a bag does not do that. |
| Thinking Words | classify | Scientists classify every rock on Earth into one of three types by the way it was formed. | In which group would you classify a bat: birds or mammals? | 17 to 11 | **Reader fault:** 'organize every rock into types' is ordinary English. You cannot organize one bat, so the question is which group one thing belongs in. There is no 'as', so identify does not fit either. |
| Thinking Words | classify | Weather scientists classify every cloud in the sky into one of ten main kinds by its shape and how high it floats. | A spider has eight legs, so scientists do not classify it with the insects. | 22 to 14 | **Reader fault:** 'organize every cloud into kinds'. One spider, placed with a group or not; 'organize it with the insects' and 'identify it with the insects' are not what anyone says. |
| Thinking Words | classify | We can classify every animal into one of two big groups: animals with a backbone and animals without one. | Scientists classify a tomato in the fruit group because it has seeds inside. | 19 to 13 | **Reader fault:** 'organize every animal into groups'. One tomato put in its group, with what it has in common with that group as the reason. |
| Thinking Words | select | The coach may select any two of her twenty players as team captains, and she is taking all week to decide. | The coach may select any two players she likes as team captains. | 21 to 12 | 'any two players she likes' is the free choice; identify would mean she found out who they were. |
| Thinking Words | select | At the market, Mom lets me select any six peaches I like for our basket, so I take my time. | At the market, Mom lets me select any six peaches for our basket. | 20 to 13 | 'any six ... for our basket' is kept. |
| Thinking Words | select | With ten flavours at the ice cream shop, it took Zoe five minutes to select just one for her cone. | On this test, you may select any two questions and skip the rest. | 20 to 13 | **Reader's teaching point:** no select question was a test instruction any more, and this lesson is about instruction words. This one is, and 'any two ... skip the rest' is a free choice, so identify does not fit. |
| Thinking Words | require | Sled dogs work hard in the cold, so they require far more food than pet dogs do. | Sled dogs work hard in the cold, so they require lots of food. | 17 to 13 | Still 'to need', the card meaning. |
| Wild Canada Words | habitat | The Arctic sea ice is the natural habitat of the polar bear, the place where it lives and hunts seals. | Sea ice is the natural habitat of the polar bear, where it hunts seals. | 20 to 14 | 'natural habitat of the polar bear' and the hunting are kept: an animal does not hunt in its shelter. |
| Wild Canada Words | habitat | The shady forest floor is the natural habitat of the trillium, Ontario's official flower, which grows wild there every spring. | The cool, shady forest floor is the natural habitat of ferns and moss. | 20 to 13 | Still about plants, which have a habitat but no shelter. Ferns and moss replace the trillium, which is hard to write from dictation. |
| Wild Canada Words | habitat | When forests are cut down, animals lose more than a shelter: they lose their whole habitat, the place where they find food, water and a home. | When forests are cut down, animals lose their habitat: their food, water and home. | 26 to 14 | Food and water still rule out shelter. |
| Wild Canada Words | migrate | Each fall, monarch butterflies migrate all the way to Mexico, and each spring they fly north again. | Each fall, monarch butterflies migrate south all the way to Mexico. | 17 to 11 | 'Each fall ... south' is the move with the seasons, and 'survive south' is not English. |
| Wild Canada Words | migrate | Some caribou migrate hundreds of kilometres to find food. | Each spring, some caribou migrate hundreds of kilometres north to find fresh food. | 9 to 13 | **Reader fault, in a sentence that had never been changed:** 'require hundreds of kilometres to find food' made sense. The season and the direction fit only migrate (the reader's own fix). It is 4 words longer and still inside the limit. |
| Wild Canada Words | survive | Camels can go without water for days in the hot desert and still survive, when other animals would die of thirst. | Camels can go for days without water and still survive, when other animals would die. | 21 to 15 | 'go for days without water and still ..., when other animals would die' is kept. |
| Wild Canada Words | shelter | The hikers built a shelter out of branches to keep the rain off while they slept. | The hikers built a shelter out of branches to keep the rain off. | 16 to 13 | 'while they slept' was not needed. |
| Wild Canada Words | shelter | When the hail began, a rabbit darted into a hollow log and used it as a shelter until the storm had passed. | When hail began to fall, the rabbit used a hollow log as a shelter. | 22 to 14 | A log used when hail falls is protection from weather, not a home. |
| Wild Canada Words | climate | The climate of California is warm and sunny for most of the year, so lemon trees grow well there. | The climate of California is warm and sunny, so lemon trees grow well there. | 19 to 14 | 'The climate of California' is kept: a place has a climate, not a habitat. |
| Wild Canada Words | climate | By comparing weather records from the last hundred years, scientists study how the climate is changing. | Scientists use old weather records to study how Canada's climate is changing. | 16 to 12 | Weather records still point to climate. 'Canada's' was added because 'how the glacier is changing' fitted the short form. |
| Wild Canada Words | fertile | The river floods each spring and leaves fertile mud behind, so the farmers' crops grow tall there. | The river mud is so fertile that crops grow tall in it. | 17 to 12 | Crops growing tall is the result of fertile mud only, not dense mud. |
| Wild Canada Words | fertile | Compost from our lunch scraps made the school garden so fertile that the beans grew taller than we are. | Compost made the school garden so fertile that the beans grew taller than us. | 19 to 14 | 'so fertile that the beans grew taller' is kept. |
| Wild Canada Words | harsh | The coach's voice was so harsh when he shouted that it hurt our feelings, but he said sorry later. | The coach's voice was harsh when he shouted, but he said sorry later. | 19 to 13 | A shouting voice still cannot be accurate or brief, and 'but he said sorry' shows it was unkind. |
| Wild Canada Words | drought | It had not rained for two months, so the town asked people to save water because of the drought. | After two months without rain, the town asked us to save water during the drought. | 19 to 15 | Two months without rain is kept, and 'during the climate' is not English. |
| Wild Canada Words | dense | The patch of fog on the lake was small, but it was so dense that we could not see the front of our own ferry as we passed through it. | The small patch of fog was so dense that we could not see through it. | 30 to 15 | This was the longest sentence in the grade (30 words). A small patch still cannot be massive or vast. |
| Wild Canada Words | dense | A beaver's fur is so dense, with the hairs packed tightly together, that water cannot soak through to its skin. | A beaver's fur is so dense that water cannot soak through to its skin. | 20 to 14 | Fur cannot be massive or vast, and water not soaking through shows thick. |
| Wild Canada Words | erode | Over many years, the river will erode the soft rock beneath it and cut a deep canyon. | Over many years, the river will erode the soft rock and cut a deep canyon. | 17 to 15 | The river still wears away rock, and that makes the canyon. |

### Still open

- **examine / observe.** "examine each tire for tiny holes" and "examine each returned book for torn pages" still
  rest on the frame "examine X for Y". The reader calls observe a thin case there and says a teacher would
  prefer examine. Wording cannot close it for certain.
- **vast / massive and classify / organize** are closed by wording, not by the game: the two words of each pair
  can still be offered together. A reader may yet argue a case. The certain fix is the one named above and in
  the README, a short list of pairs never to offer together, read by `vocab_items` in `server.py`.
- **All three vast questions have the same shape** ("... is massive, but ... is vast"), so after one of them a
  child can answer the others from the pattern. The pattern is the difference between the two words, heavy
  against wide, which is the point of teaching both.
- **All three observe questions are decided by grammar** ("observe something do something"), as two of them
  were before. A child who knows that observe means watch will get them; so will a child who only hears that
  the other verbs sound wrong.
- **identify has no test-instruction question now.** "Identify the main idea" was tried in a short form and
  let examine and select back in, so all three are about recognizing one thing.
- **Thin cases the readers did not list**, unchanged from the note above: predict for estimate (the boards and
  the fish) and delicate for antique.
- **The sections above this one are history.** The pairs paragraph near the top and "What is new in the
  approach" in the second round describe sentences that have since been replaced.
- No teacher has reviewed the questions, nothing was tried with children, and the questions were not played in
  the running game. Meaning Match, Spell It, Say It Out Loud and Write What You Hear use the same sentences
  and were not reviewed, beyond the length limits.
- Facts in the new sentences come from general knowledge and were not looked up: a bat is a mammal; a spider
  has eight legs and is not an insect; a tomato has seeds and counts as a fruit; a blue whale weighs more than
  twenty elephants; the nearest star after the sun is very far away; polar bears hunt seals on sea ice; ferns
  and moss grow on shady forest floors; monarch butterflies fly south to Mexico in the fall; some caribou travel
  north in spring; camels can go for days without water; lemons grow in California; beaver fur keeps water
  from the skin.

### Checks

| Check | Result |
|---|---|
| Only quiz sentences differ from `main` (script) | True |
| Longest quiz sentence (script) | 16 words; the limit is 16 |
| Average quiz sentence (script) | 12.37 words; the limit is 12.86 |
| Each quiz sentence holds its word exactly once, and all 120 are different (script) | True |
| `python validate_content.py` | OK: 8 file(s) valid |
| `python check_blanks.py` | Grade 4: 2 of 120 to review first, the same two as before the corrections ("Before you write, organize your ideas into a plan." and "Vancouver has a mild, rainy climate."), both unchanged from `main` |

`python test_game.py` also passed ("all checks passed (8 grade files)"; the voice test was skipped because no
local voice is installed). The validator and the game test read all eight grade files, and the other grades
were being edited by others at the time, so those two results are for the files as they stood then.
`test_starter.py` was not run.

## Final read: the reader's clear faults applied, the rest listed for the owner

A separate AI reader read the Grade 4 quiz sentences as they stood after the corrections and after the change to the game (step 7 in [README.md](README.md)): the 74 that differ from `main`, each against the words the game can now offer with it, and the points that README.md and this file still listed as open. The reader reported 8 points, 1 rated "clear" and 7 rated "arguable". The reader changed no file.

An editor (also AI) took the clear one. The editor first checked that the fault is real, and then checked the reader's replacement without taking the reader's word for it: the word is there exactly once in the same form; no other word of its kind in the grade fits the blank, `too_close` pairs apart; the English is natural and true; there is no quoted word and no figure; and it is within the grade's length limit. It passed and went in as the reader wrote it; it was not reworded or rejected. The arguable points were not applied; they are listed below for the owner.

### Changed in the final read (1)

**identify** (verb), Thinking Words

- Old (12 words): Look at this leaf. Can you identify the tree it fell from?
- New (13 words): On this blank map, identify each province by writing its name on it.
- Why: The fault is real. "Can you classify the tree it fell from?" and "Can you select the tree it fell from?" are both correct, sensible sentences: the grade's own classify questions each classify one living thing, and "select" is how a matching question is worded. At least one of the two is on screen in about 4 plays in 10. The reader's sentence was read against all 14 other verbs and none fits: a province cannot be selected, classified, examined or organized "by writing its name on it", and "each" leaves nothing to choose. It is a test instruction, so it also closes "identify has no test-instruction question now" under "Still open" above. One thing to know: "writing its name" is close to the card ("to find and name something"), so Meaning Match on this sentence is easier. The same words are what keep the other verbs out, so they stay.

### For the owner: the reader's arguable points, not applied (7)

These are the reader's points and suggested sentences, as the reader gave them. None was applied, and the editor did not read the suggested sentences against the other words of the grade. A script checked their form only: each sentence quoted is in the lesson file as quoted; each suggested sentence holds its word once, has no figure and no quoted word, and is within the limit of 16 words. If every suggested sentence were taken, the longest sentence in the grade would be 16 words and the average 12.42, still inside both limits.

1. **antique** (Power Words): Mom's teapot was made two hundred years ago, which makes it antique.
   - Reader's point: When delicate is drawn (1 play in 4): "made two hundred years ago, which makes it delicate" is a sensible sentence, because a teapot is breakable and an old one more so. This is the "delicate for antique" thin case that grade_4.md lists as still open; the pair is not in too_close. A new sentence closes it: the same frame with an object that is not fragile.
   - Reader's suggested sentence: Mom's silver spoon was made two hundred years ago, which makes it antique.

2. **evidence** (Thinking Words): Find two pieces of evidence in the story that show why Mia was upset.
   - Reader's point: When detail is drawn (about 1 play in 4): detail fits the meaning exactly, since "find two details in the story that show why" is what teachers say in reading lessons. Only the idiom "pieces of" keeps it out, and detail has an uncountable use ("a lot of detail"), so a Grade 4 child cannot be expected to hear the difference. The frame "evidence that ..." keeps detail out by meaning as well as grammar.
   - Reader's suggested sentence: Mia slams her door in the story, which is evidence that she is upset.

3. **antique** (Power Words): Grandpa's clock is antique: it was made over a hundred years ago.
   - Reader's point: The same open case as the teapot, a little weaker: "Grandpa's clock is delicate: it was made over a hundred years ago." reads as sensible, because an old clock is fragile. Closed the same way, with an object that is neither fragile nor heavy.
   - Reader's suggested sentence: Grandpa's iron key is antique: it was made over a hundred years ago.

4. **vast** (Word Explorers): Up north, the mountains are massive, but the open sky above them is vast.
   - Reader's point: Not a second answer. All three vast questions have the shape "... is massive, but ... is vast", so after one of them a child can answer the other two from the pattern; this one has no other clue. grade_4.md lists this as still open. Massive is now a too_close word and is never offered against vast, so the contrast is no longer needed and a plain sentence closes the point.
   - Reader's suggested sentence: Up north, the open sky is so vast that it seems to go on forever.

5. **observe** (Word Explorers): From the bench, we observe the goalie make save after save.
   - Reader's point: Not a second answer. All three observe questions are settled by grammar alone ("observe something do something") and none shows the meaning "watch carefully"; grade_4.md lists this as still open. The frame was there only to keep examine out, and examine is now a too_close word. The sentence on main fits none of the 13 verbs still offered, so it can come back and closes the point. The README's own Grade 4 entry (examine / observe, 3 questions) and "predict for estimate" are closed by the pairs and need no new sentence.
   - Reader's suggested sentence: If you observe the goalie closely, you will see which side she guards.

6. **obstacle** (Word Explorers): The beaver dam was the only obstacle that blocked our canoe on the river.
   - Reader's point: "obstacle that blocked" restates the card meaning ("something that blocks your way"), so Meaning Match on this sentence can be answered by matching the words, and the English is redundant: an obstacle that did not block would not be one. Lesser cases of the same kind, where the clue is the card's own word: "unsure" in the hesitate puck sentence and "short" in "Keep your note brief: one short sentence is enough."
   - Reader's suggested sentence: We carried our canoe around the beaver dam, the only obstacle on the river.

7. **inquisitive** (Power Words): Inquisitive students ask lots of questions on a field trip to the museum.
   - Reader's point: Not one of the 74 changed sentences: it is as on main. The README lists it as open under "Also true of the files now": the blank is the first word, so the options show without a capital. Moving the word off the first place closes it; the wording and the words that can be offered against it are otherwise the same.
   - Reader's suggested sentence: On a field trip to the museum, inquisitive students ask lots of questions.

### Checks for the final read

- A script written for this read stops with an error unless all of this holds for Grade 4: no quiz sentence is longer than 16 words (the longest is 16); the average is within two words of the 10.86 on `main` (it is 12.38, and was 12.37 before this read; the limit is 12.86); the only value that differs from the last commit is the one sentence above; each of the 120 quiz sentences holds its word exactly once, none holds a figure and no two are the same. 74 of the 120 differ from `main`.
- `python validate_content.py`: OK: 8 file(s) valid.
- `python check_blanks.py`: Grade 4 is 2 of 120, the same two as before ("Before you write, organize your ideas into a plan." and "Vancouver has a mild, rainy climate.").
- Both commands read all eight lesson files. Kindergarten to Grade 3 were being edited by another editor at the same time, so the validator's result is for those files as they stood then.
- This section closes one item under "Still open" above: identify now has a test-instruction question. [README.md](README.md) was not edited in this read; its table still gives the Grade 4 average as 12.37.
- Not done: no independent reader has read the new sentence. `test_game.py` and `test_starter.py` were not run in this read. Nothing was played in the game or heard in its voice, and no teacher has reviewed it.
