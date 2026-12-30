# Grade 1: Fill the Blank content pass

120 Fill the Blank questions in the grade; 79 changed, 41 left as they were.

## How the game makes these questions

The Grade 1 file stores no option lists for Fill the Blank. `vocab_items` in `server.py` takes one of a word's
example sentences (never the first, which is the word card), blanks the word, and draws the three wrong options
at random from every other word of the same kind (noun, verb, adjective) in the whole grade, not only the same
lesson. The three adverbs (up, down, fast) have too few of their own kind, so their wrong options come from any
word in the grade. So a question is only sound if no other word of that kind in Grade 1 fits the sentence, and
the only thing this pass could change was the sentence. Each change below adds a clue from the word's own meaning
so that one word fits. The same sentences are also used by Meaning Match and the spelling step; each new sentence
still contains its word exactly once. Words, meanings, word-card sentences and word order are untouched.

## Changes

### Words All Around

- **school**
  - Old: After _____, I play at the park.
  - New: After _____, I tell Mom what I learned in class today.
  - Why: winter and summer also fit 'After _____, I play at the park'.
- **rain**
  - Old: The _____ made big puddles on the path.
  - New: Drops of _____ made big puddles on the path.
  - Why: snow (melting) and river also make puddles; 'drops of' fits rain only.
- **rain**
  - Old: Our soccer game stopped because of the _____.
  - New: Our soccer game stopped when the _____ poured down.
  - Why: snow, and even beaver or bug, fit 'because of the _____'; only rain pours down.
- **snow**
  - Old: My dog loves to roll in the _____.
  - New: My dog loves to roll in the cold white _____.
  - Why: grass and rain fit 'roll in the _____'.
- **winter**
  - Old: In _____, the days are short and dark.
  - New: In _____, the days are short, dark and cold.
  - Why: summer was ruled out only by knowing day length; 'cold' is what the lesson teaches.
- **winter**
  - Old: Bears sleep for most of the _____.
  - New: Bears sleep for most of the cold _____.
  - Why: summer was ruled out only by knowing about bears.
- **summer**
  - Old: This _____, I learned to ride a bike.
  - New: This _____, I rode my bike on hot, sunny days.
  - Why: winter fits 'This _____, I learned to ride a bike' just as well.
- **summer**
  - Old: Strawberries are ripe in _____.
  - New: Strawberries are ripe in _____, when the sun is hot.
  - Why: winter was ruled out only by knowing when strawberries ripen.
- **summer**
  - Old: There is no school in the _____.
  - New: There is no school in the hot _____ months.
  - Why: winter, snow, rain, sky and river all fit 'no school in the _____'.
- **beaver**
  - Old: There is a _____ on the Canadian nickel.
  - New: The furry animal on the Canadian nickel is a _____.
  - Why: leaf (the maple leaf), tree and flower fit; it tested coin trivia, not the word.
### Opposite Day

- **big**
  - Old: I ate a _____ bowl of soup.
  - New: This bowl is so _____ that it holds soup for three kids.
  - Why: small, hot and cold all fit 'a _____ bowl of soup'.
- **big**
  - Old: We built a _____ fort with the couch pillows.
  - New: We built a pillow fort so _____ that five kids fit inside.
  - Why: small fits 'a _____ fort'.
- **big**
  - Old: My brother is _____ enough to ride the bus.
  - New: My brother grew so much that he is _____ enough to reach the top shelf.
  - Why: brave fits '_____ enough to ride the bus'.
- **small**
  - Old: This shirt is too _____ for me now.
  - New: I grew, so this shirt is too _____ for me now.
  - Why: big, hot and cold fit 'too _____ for me'.
- **small**
  - Old: We found a _____ shell at the beach.
  - New: We found a shell so _____ that it fit on the tip of my finger.
  - Why: big and cold fit 'a _____ shell'.
- **small**
  - Old: Our class planted a _____ tree in the yard.
  - New: Our class planted a _____ tree that only comes up to my knee.
  - Why: big fits 'a _____ tree'.
- **hot**
  - Old: It was a _____ day, so we went for a swim.
  - New: It was a _____, sunny day, so we went for a swim.
  - Why: big and slow could describe the day; 'sunny' settles it.
- **hot**
  - Old: After soccer, my face felt _____ and red.
  - New: After soccer in the sun, my face felt _____ and red.
  - Why: cold fits (a face goes cold and red in winter).
- **cold**
  - Old: I drink _____ milk with my lunch.
  - New: I drink _____ milk from the fridge with my lunch.
  - Why: hot milk is just as real.
- **cold**
  - Old: The lake was too _____ to swim in.
  - New: There was ice on the lake, so it was too _____ to swim in.
  - Why: small and big fit 'too _____ to swim in'.
- **cold**
  - Old: Close the door. The wind is _____!
  - New: Close the door. The winter wind is _____!
  - Why: hot and big fit 'The wind is _____'.
- **up**
  - Old: I climbed _____ the ladder to the slide.
  - New: I climbed _____ the ladder to get to the top of the slide.
  - Why: down fits 'climbed _____ the ladder'.
- **down**
  - Old: Please sit _____ on the carpet.
  - New: Please stop standing and sit _____ on the carpet.
  - Why: 'sit up' is also correct English.
- **down**
  - Old: The baby bird looked _____ from the nest.
  - New: The baby bird looked _____ from the nest at the ground far below.
  - Why: up fits (a bird can look up from its nest).
- **fast**
  - Old: The hockey puck slid _____ across the ice.
  - New: The hockey puck slid so _____ across the ice that I could not see it.
  - Why: slow is taught in the same lesson and a child may say 'slid slow'.
- **slow**
  - Old: The turtle is _____, but it does not stop.
  - New: A turtle is not fast like a rabbit. It is _____.
  - Why: tired, small and scared fit 'The turtle is _____, but it does not stop'; now it uses the opposite the lesson teaches.
- **slow**
  - Old: Grandma likes a _____ walk in the park.
  - New: Grandma does not like to hurry. She likes a _____ walk in the park.
  - Why: cold, hot and small fit 'a _____ walk'.
### Out in Nature

- **tree**
  - Old: We picked apples from the _____.
  - New: We climbed a ladder to pick apples from the _____.
  - Why: grass and hill fit 'picked apples from the _____'.
- **tree**
  - Old: The _____ lost its leaves in the fall.
  - New: The maple _____ lost its red leaves in the fall.
  - Why: flower fits 'The _____ lost its leaves'.
- **tree**
  - Old: I hid behind a _____ when we played tag.
  - New: I hid behind the trunk of a _____ when we played tag.
  - Why: rock, hill and teacher fit 'hid behind a _____'.
- **leaf**
  - Old: The caterpillar ate a _____.
  - New: The caterpillar chewed a hole in a flat green _____.
  - Why: flower, seed and bug fit 'ate a _____'.
- **leaf**
  - Old: I glued a _____ on my art page.
  - New: My art page has a red maple _____, just like the flag of Canada.
  - Why: flower, seed, rock and bug can all be glued on a page.
- **leaf**
  - Old: Rain dripped off the big _____.
  - New: Rain dripped off the tip of each green _____ on the tree.
  - Why: rock, tree, flower, nest and hill fit 'dripped off the big _____'.
- **flower**
  - Old: A bee landed on the _____.
  - New: A bee landed on the soft pink petals of the _____.
  - Why: leaf, tree, grass, rock, nest and hill fit 'landed on the _____'.
- **flower**
  - Old: This _____ opens in the morning sun.
  - New: This _____ opens its petals in the morning sun.
  - Why: school also 'opens in the morning'.
- **flower**
  - Old: We drew a _____ on the card for our teacher.
  - New: I picked a pink _____ and put it in a vase for our teacher.
  - Why: any noun can be drawn on a card.
- **grass**
  - Old: The _____ is wet in the morning.
  - New: The green _____ on the soccer field is wet in the morning.
  - Why: tree, leaf, flower, hill, rock and nest fit 'The _____ is wet'.
- **grass**
  - Old: Dad cut the _____ on Saturday.
  - New: Dad cut the _____ with the lawn mower on Saturday.
  - Why: tree and flower fit 'Dad cut the _____'.
- **grass**
  - Old: We sat on the _____ for a picnic.
  - New: We sat on the soft green _____ in our yard for a picnic.
  - Why: hill and rock fit 'sat on the _____'.
- **river**
  - Old: The _____ was fast after the rain.
  - New: The water in the _____ ran fast after the rain.
  - Why: beaver and bug fit 'The _____ was fast'.
- **rock**
  - Old: We painted a _____ for Grandma.
  - New: We painted a face on a hard, heavy _____ for Grandma.
  - Why: any noun fits 'We painted a _____'.
- **rock**
  - Old: The crab hid under a _____.
  - New: The crab hid under a hard grey _____ at the beach.
  - Why: leaf, tree, flower and nest fit 'hid under a _____'.
- **rock**
  - Old: I tripped on a _____ on the path.
  - New: I tripped on a hard _____ as big as my fist on the path.
  - Why: leaf, seed, flower, nest and bug fit 'tripped on a _____'.
- **nest**
  - Old: There are three eggs in the _____.
  - New: The bird flew home to the three eggs in her _____.
  - Why: grass and tree fit 'eggs in the _____'.
- **nest**
  - Old: Birds use twigs and grass to make a _____.
  - New: Birds use twigs and grass to make a _____. It is their home.
  - Why: home fits 'to make a _____'.
- **nest**
  - Old: Our dog made a _____ of blankets on the couch.
  - New: Our dog curled up in a _____ of blankets, just like a bird.
  - Why: home and hill fit 'a _____ of blankets'.
- **seed**
  - Old: The bird ate a _____ from my hand.
  - New: The bird ate a pumpkin _____ from my hand.
  - Why: bug, leaf and flower fit 'ate a _____ from my hand'.
- **grow**
  - Old: We _____ carrots in our garden.
  - New: We water the seeds so they will _____ into carrots.
  - Why: share fits 'We _____ carrots in our garden'.
- **sky**
  - Old: Birds fly across the _____.
  - New: Birds fly high up in the _____, above the clouds.
  - Why: river, hill and grass fit 'fly across the _____'.
- **sky**
  - Old: The _____ turned grey before the storm.
  - New: The _____ turned grey with clouds before the storm.
  - Why: river fits 'The _____ turned grey'.
- **bug**
  - Old: We looked for a _____ under the log.
  - New: We looked under the log for a _____, like an ant or a beetle.
  - Why: rock, seed, leaf, nest, flower and beaver fit 'looked for a _____ under the log'.
### Feelings and Friends

- **kind**
  - Old: The _____ nurse gave me a sticker.
  - New: The nurse was _____ because she gave me a sticker to cheer me up.
  - Why: brave, tired, proud, big and small fit 'The _____ nurse'.
- **kind**
  - Old: Our neighbour is _____ and waves to us every day.
  - New: Our neighbour is _____ because she always helps us carry our bags.
  - Why: tired, big, small, brave and proud fit 'is _____ and waves to us'.
- **smile**
  - Old: I _____ when I see my dog.
  - New: I _____ without a sound when I see my dog asleep.
  - Why: laugh fits 'I _____ when I see my dog'.
- **smile**
  - Old: My friend made me _____ on a sad day.
  - New: I did not laugh out loud, but my friend made me _____ on a sad day.
  - Why: laugh fits 'made me _____'.
- **laugh**
  - Old: I _____ when Grandpa tells jokes.
  - New: I _____ out loud when Grandpa tells jokes.
  - Why: smile fits 'I _____ when Grandpa tells jokes'.
- **laugh**
  - Old: We _____ and splash in the pool.
  - New: We _____, ha ha ha, and splash in the pool.
  - Why: smile fits 'We _____ and splash'.
- **laugh**
  - Old: Please do not _____ at someone who falls.
  - New: Please do not _____ loudly at someone who falls.
  - Why: smile fits 'do not _____ at someone'.
- **hug**
  - Old: Let's _____ our team after the game.
  - New: Let's _____ our team tight after the game.
  - Why: help fits 'Let's _____ our team'.
- **hug**
  - Old: I like to _____ my teddy bear at night.
  - New: I like to _____ my teddy bear in my arms at night.
  - Why: share fits 'I like to _____ my teddy bear'.
- **hug**
  - Old: Ask before you _____ a friend.
  - New: Ask before you _____ a friend. Some kids do not like to be held.
  - Why: help fits 'Ask before you _____ a friend'.
- **angry**
  - Old: Take a deep breath when you feel _____.
  - New: Take a deep breath when you feel _____ and want to stomp your feet.
  - Why: scared, tired and sorry fit 'when you feel _____'.
- **angry**
  - Old: The _____ cat hissed at the dog.
  - New: The cat was _____ at the dog for taking her bed.
  - Why: scared, big, small, brave and tired fit 'The _____ cat hissed'.
- **angry**
  - Old: I was _____, so I asked a grown-up for help.
  - New: I was _____ when Max grabbed my toy, so I asked a grown-up for help.
  - Why: scared, tired, sorry, hot and cold fit 'I was _____, so I asked a grown-up'.
- **scared**
  - Old: The kitten was _____ of the loud noise.
  - New: The kitten was _____ of the loud noise, so it shook and hid under the bed.
  - Why: tired fits 'was _____ of the loud noise'.
- **scared**
  - Old: Ali felt _____ on the first day of school.
  - New: On the first day of school, Ali felt _____ of the big kids.
  - Why: proud, brave, tired, small and angry fit 'Ali felt _____ on the first day'.
- **scared**
  - Old: Hold my hand if you feel _____.
  - New: Hold my hand if the thunder makes you feel _____.
  - Why: tired, cold and sorry fit 'if you feel _____'.
- **tired**
  - Old: The dog was _____ after the walk.
  - New: The dog was _____ after the long walk and fell asleep on the mat.
  - Why: hot, cold, slow and proud fit 'was _____ after the walk'.
- **tired**
  - Old: My legs were _____ from skating.
  - New: My legs were _____ from skating, so I sat down to rest.
  - Why: cold and hot fit 'My legs were _____ from skating'.
- **tired**
  - Old: Baby Noor is _____, so she needs a nap.
  - New: Baby Noor rubs her eyes. She is _____ and needs a nap.
  - Why: small fits 'is _____, so she needs a nap'.
- **brave**
  - Old: It is _____ to try something new.
  - New: It is _____ to try something new, even when you feel scared.
  - Why: scared and kind could be read into 'It is _____ to try something new'.
- **brave**
  - Old: The _____ firefighter helped the family.
  - New: The firefighter had no fear on the tall ladder. She was _____.
  - Why: kind, tired, big and proud fit 'The _____ firefighter helped the family'.
- **brave**
  - Old: Kai was _____ and read his story to the class.
  - New: Kai's hands shook, but he was _____ and read his story to the class.
  - Why: proud, kind and scared fit 'Kai was _____ and read his story'.
- **proud**
  - Old: Mom was _____ of my drawing.
  - New: Mom was _____ of my drawing and put it on the fridge.
  - Why: tired fits 'Mom was _____ of my drawing'.
- **proud**
  - Old: Our team was _____ of our hard work.
  - New: Our team won the game, and we were _____ of our hard work.
  - Why: tired fits 'was _____ of our hard work'.
- **proud**
  - Old: Ella is _____ of her tall block tower.
  - New: Ella is _____ of her tall block tower and shows it to everyone.
  - Why: tired and scared fit 'is _____ of her tall block tower'.
- **sorry**
  - Old: Lucas felt _____ that he broke the cup.
  - New: Lucas felt _____ that he broke the cup and wanted to make it right.
  - Why: angry and scared fit 'felt _____ that he broke the cup'.
- **sorry**
  - Old: I am _____ you are sick.
  - New: Tell your friend, "I am _____ you are sick," to show you care.
  - Why: scared and angry fit 'I am _____ you are sick'.
- **sorry**
  - Old: We are _____ we were late.
  - New: We told the teacher, "We are _____ we were late." She said, "That is okay."
  - Why: angry, scared and tired fit 'We are _____ we were late'.

## Second round

An independent reader read all 120 questions after the first pass and listed 21 sentences with a fault, plus
one fault in the game rule. All 21 were accepted and rewritten below: 15 are sentences the first pass had
already changed and 6 are sentences it had left alone. After both rounds, 85 of the 120 sentences differ from
the original and 35 are as they were. 'Old' is the sentence as it stood after the first pass. Words, meanings,
word-card sentences, word order and tags are untouched. Each new sentence contains its word exactly once and
prints none of the words the game can offer as its wrong options.

### Words All Around

- **school**
  - Old: Our _____ has a big gym.
  - New: Our _____ has a big gym and ten classrooms.
  - Why: home fits 'Our _____ has a big gym'; a home has no classrooms.
- **teacher**
  - Old: The swim _____ showed me how to float.
  - New: The swim _____ got in the pool and showed me how to float.
  - Why: 'swim school' is a real phrase, so school could be defended (weakly); a school cannot get in the pool.
- **rain**
  - Old: Plants need _____ to grow.
  - New: Plants need drops of _____ to grow.
  - Why: summer and seed fit 'Plants need _____ to grow'; only rain comes in drops (the lesson calls snow 'flakes').
### Opposite Day

- **up**
  - Old: The balloon floated _____ to the ceiling.
  - New: The balloon floated slowly _____ to the ceiling.
  - Why: fast and slow fit 'floated _____ to the ceiling'; with 'slowly' there, only a direction fits, and the ceiling is up.
- **down**
  - Old: Please stop standing and sit _____ on the carpet.
  - New: After we stand and sing, we sit _____ on the carpet.
  - Why: Only down fitted, but no teacher says 'stop standing and sit down'. Standing first still rules out 'sit up'.
### Out in Nature

- **grass**
  - Old: We sat on the soft green _____ in our yard for a picnic.
  - New: Soft green _____ covers our yard. We sat on it for a picnic.
  - Why: hill fits 'the soft green _____ in our yard'; a hill does not cover a yard, and the lesson's meaning is 'plants that cover the ground'.
- **river**
  - Old: Fish swim in the _____.
  - New: Fish swim in the _____ that runs under the bridge.
  - Why: summer, winter and rain fit 'Fish swim in the _____'; only a river runs under a bridge.
- **hill**
  - Old: Our house is at the top of a _____.
  - New: We drive up a _____ to get to our house at the top.
  - Why: tree (a tree house) and rock fit 'at the top of a _____'; nobody drives up a tree or a rock.
- **rock**
  - Old: I tripped on a hard _____ as big as my fist on the path.
  - New: I tripped on a hard _____ on the path and hurt my toe.
  - Why: Only rock fitted, but 'as big as my fist on the path' read badly. A seed, leaf or bug is not hard enough to trip on and hurt a toe.
- **nest**
  - Old: The bird flew home to the three eggs in her _____.
  - New: The bird sat on her _____ on a high branch to keep her eggs warm.
  - Why: tree fits 'the three eggs in her _____', and the sentence printed home, which is one of the options. A bird does not sit on her tree on a branch, and nobody says 'sat on her home'.
- **nest**
  - Old: Birds use twigs and grass to make a _____. It is their home.
  - New: Birds make a bowl of twigs for their eggs. It is called a _____.
  - Why: The clue printed home, 'make a home' is true, and grass was printed too. The sentence now asks for the name of the thing and prints no option word.
### Feelings and Friends

- **kind**
  - Old: The nurse was _____ because she gave me a sticker to cheer me up.
  - New: The nurse was _____ to me. She gave me a sticker to cheer me up.
  - Why: proud fits 'was _____ because she gave me a sticker', and the 'because' was backwards. 'to me' fits kind only.
- **kind**
  - Old: Our neighbour is _____ because she always helps us carry our bags.
  - New: Our neighbour is _____ to us. She always helps us carry our bags.
  - Why: tired fits '_____ because she always helps us carry our bags'. 'to us' fits kind only.
- **smile**
  - Old: I _____ without a sound when I see my dog asleep.
  - New: I _____ at the new girl to show that I want to be friends.
  - Why: Only smile fitted, but nobody says 'smile without a sound'. To laugh at someone is not friendly, which is what the lesson teaches.
- **smile**
  - Old: I did not laugh out loud, but my friend made me _____ on a sad day.
  - New: We must be quiet in the library, so I just _____ at my friend.
  - Why: It was the longest sentence in the grade and it printed laugh, which is one of the options. A laugh makes a sound, so it is wrong in a quiet library.
- **laugh**
  - Old: Please do not _____ loudly at someone who falls.
  - New: Please do not _____ at someone who falls. They will hear you and feel sad.
  - Why: 'loudly' made it sound as if laughing quietly at someone is fine. A smile cannot be heard, so only laugh fits.
- **angry**
  - Old: I was _____ when Max grabbed my toy, so I asked a grown-up for help.
  - New: Max grabbed my toy. I was _____ at him, so I asked a grown-up for help.
  - Why: scared fits 'I was _____ when Max grabbed my toy'; you are scared of someone but angry at them.
- **tired**
  - Old: The dog was _____ after the long walk and fell asleep on the mat.
  - New: After the long walk, the dog was too _____ to keep its eyes open.
  - Why: hot and slow fit 'was _____ after the long walk and fell asleep'; neither stops a dog keeping its eyes open.
- **brave**
  - Old: The firefighter had no fear on the tall ladder. She was _____.
  - New: The tall ladder felt scary, but the firefighter was _____ and she kept climbing.
  - Why: It taught that brave means having no fear. The lesson's meaning is doing something even when it feels scary.
- **brave**
  - Old: Kai's hands shook, but he was _____ and read his story to the class.
  - New: Kai's knees shook at the top of the slide, but he was _____ and went down.
  - Why: proud fits (proud of his story, so he read it); at the top of a slide there is nothing yet to be proud of.
- **sorry**
  - Old: Lucas felt _____ that he broke the cup and wanted to make it right.
  - New: Lucas felt _____ for breaking the cup, so he helped clean it up.
  - Why: angry and scared fit 'felt _____ that he broke the cup', and 'make it right' is an idiom. 'sorry for' is the pattern on the word card, and helping to clean up follows from sorry.
### Not changed

- **up, down, fast (the game rule, 9 questions).** The reader is right: these three are tagged adverb, there are
  too few adverbs for the game to draw wrong options from, so it draws them from all 39 other Grade 1 words, and
  the opposite word is on the screen in only about 8% of plays. slow is tagged adjective, so its questions never
  offer fast. No sentence wording can fix this. The cause is the option rule in `vocab_items` in `server.py`,
  which is outside this pass. Tagging slow as an adverb would put up, down, fast and slow on every one of these
  screens, but the tag would be wrong for its sentences ('A snail is slow'), so the tags were left alone. A rule
  in `server.py` that takes wrong options from the word's own lesson when its kind is too small would fix it
  properly. Until then the two adverb sentences changed above were checked against all 39 words.
- The reader's last note listed no fault: 99 questions were sound and every keyed answer is correct.

### Still weak after this round

- **nest.** A nest is a kind of home, so home can never be ruled out by meaning alone. The two new sentences rely
  on wording ('sat on her home' and 'It is called a home' are not what anyone says).
- **brave.** big can be read into both new sentences ('but he was big and went down') by a child who means
  'a big kid'. It does not follow from the 'but', so it was left.
- **kind.** All three quiz sentences now use 'kind to'. It is the one frame none of the other eleven adjectives fits.
- **tired.** 'too scared to keep its eyes open' is good English on its own; only 'After the long walk' rules it out.
