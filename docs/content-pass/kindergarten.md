# Kindergarten: Fill the Blank content pass

123 Fill the Blank questions in the grade (41 words, 3 quiz sentences each); 80 changed, 43 left as they were.

## How the game makes these questions

The Kindergarten file stores no option lists for Fill the Blank. `vocab_items` in `server.py` takes one of a word's
example sentences (never the first, which is the word card), blanks the word, and draws the three wrong options at
random from every other word of the same kind in the whole grade, not only the same lesson: 22 naming words
(nouns), 13 doing words (verbs) and 6 describing words (adjectives). So the wrong options could not be replaced
in this file. A question is sound only if no other word of its kind in Kindergarten fits the sentence, and the only
thing this pass could change was the sentence. Every sentence was read against every rival of its kind. Each change
adds a clue, most often taken from the word's own meaning in the lesson, so that one word fits.

Not changed: every word, meaning, part of speech and word-card sentence, the number of sentences per word, and the
order of words and lessons. The same sentences are also used by Meaning Match and Spell It; each new sentence still
contains its word exactly once. The "yellow" sentence corrected in the earlier fix ("A lemon is yellow and tastes
sour.") was not touched. The 12 stored "Which word fits?" questions in Build a Sentence and All About Me are a
different question type; they were read and none was changed. Two of them are worth a look, because the doing
word offered as a wrong option can also be a naming word: "My ___ is fun." (wave) and "My ___ is big." (jump), both
backup questions in All About Me.

## Things the owner should know

- The wrong options are drawn by chance, so they cannot be hand-picked to be tempting. What keeps them tempting is
  that they are the same kind of word and often from the same lesson (the other colours, the other animals, mom
  beside dad). Choosing them question by question would need a change in `server.py` (a stored list of wrong
  options for each sentence), which was outside this pass.
- Because rivals come from the whole grade, a new Kindergarten word can reopen old questions: a new naming word has
  to be read against all 66 naming-word sentences, and the same for the other kinds.
- Three pairs took most of the care. Mom and dad are now decided by she/he, her/his, a beard or Mother's Day. Door
  and window: the window sentences name the door or put the window where a door cannot be. Ball and toy: the lesson
  calls a ball "a round toy", so the ball questions use "tennis ball", "soccer ball" and "play ball", and the toy
  questions name a doll, a bone shape or the toy box.
- Two everyday sayings made a wrong option right. "Blue" can mean sad ("I feel blue"), and blue is one of the five
  describing words offered beside sad, so the sad sentences now use "sad face", "the sad girl" and "sad tears",
  where blue cannot be read that way. "Needs a hand" and "Can I have a hand?" mean help, so the bath and spoon
  sentences that began that way were reworded.
- `check_blanks.py` counts clue words; it cannot judge meaning. Its Kindergarten count went from
  105 to 58 questions "to review first". Those still listed were read in this pass.
- Not done: the new sentences were not played through in the running game or heard in the game's voice, and no
  teacher has read them.

## Changes

Each question is shown as the child sees it, with the word blanked.

### Colours and Animals

- **red**
  - Old: I put on my _____ boots to jump in puddles.
  - New: A strawberry is _____ when it is ready to pick.
  - Why: Boots can be any colour, so blue, green and yellow all fit. A strawberry that is ready to pick is only red; green (not ready yet) is the tempting wrong choice.
- **red**
  - Old: The maple leaf turns _____ in the fall.
  - New: The maple leaf on Canada's flag is _____.
  - Why: Maple leaves also turn yellow in the fall, so yellow fit. The leaf on the flag is only red.
- **red**
  - Old: Stop when the light is _____.
  - New: The stop sign at the corner is _____.
  - Why: A yellow light also means stop, so yellow could not be called wrong. A stop sign is only red.
- **blue**
  - Old: I paint the lake _____ in my picture.
  - New: I paint the sky and the lake _____ in my picture.
  - Why: A lake in a picture can be painted green. The sky and the lake together are only blue.
- **blue**
  - Old: My _____ mitten fell in the snow.
  - New: My mitten is _____ like the sky on a sunny day.
  - Why: A mitten can be any colour. 'Like the sky' is the lesson's own meaning of blue.
- **blue**
  - Old: Our team wears _____ shirts at the game.
  - New: On the map, the lakes and rivers are _____.
  - Why: Team shirts can be any colour. Water on a map is always blue.
- **green**
  - Old: A frog is _____ and hops in the pond.
  - New: A frog has _____ skin and hops in the pond.
  - Why: 'A frog is happy and hops in the pond' also made sense. Skin takes only a colour word, and a frog's skin is green.
- **green**
  - Old: I use the _____ crayon to draw a tree.
  - New: I use the _____ crayon to draw a pine tree.
  - Why: A tree can be drawn with a red or yellow crayon (fall leaves). A pine tree is green all year.
- **dog**
  - Old: My _____ likes to run at the park.
  - New: My _____ likes to fetch a stick at the park.
  - Why: Cat, mom and dad all fit. Only a dog fetches a stick.
- **dog**
  - Old: The _____ wags its tail when I come home.
  - New: The _____ barks and wags its tail when I come home.
  - Why: A cat moves its tail too. Barking is the lesson's meaning of dog.
- **cat**
  - Old: My _____ sleeps on my bed.
  - New: My _____ purrs when it sleeps on my bed.
  - Why: Dog, mom, dad and (teddy) bear all fit. Only a cat purrs.
- **cat**
  - Old: The _____ drinks water from a bowl.
  - New: The _____ says meow and drinks water from a bowl.
  - Why: A dog drinks from a bowl too. 'Says meow' is the lesson's meaning of cat.
- **cat**
  - Old: A _____ can climb up a tree.
  - New: A kitten is a baby _____.
  - Why: A bear can climb up a tree too. A kitten is only a baby cat; dog (a puppy) is the tempting wrong choice.
- **bear**
  - Old: We read a book about a _____ at school.
  - New: We read a book about a polar _____ at school.
  - Why: A book can be about any animal or thing. Only a bear can be a polar bear.
- **moose**
  - Old: The _____ drinks from the lake.
  - New: The _____ with wide antlers drinks from the lake.
  - Why: Any animal can drink from a lake. Only the moose has antlers, as its meaning says.
- **moose**
  - Old: We saw a _____ by the road on our trip.
  - New: We saw a _____ with tall antlers by the road on our trip.
  - Why: Dog, cat and bear all fit. Antlers leave only the moose.

### Family, Body and Food

- **mom**
  - Old: My _____ and I bake bread in the kitchen.
  - New: When my _____ bakes bread, she lets me help.
  - Why: Dad fit just as well. 'She' points to mom (a mother), not dad.
- **mom**
  - Old: My _____ cheers when I score a goal.
  - New: My _____ claps her hands when I score a goal.
  - Why: Dad fit just as well. 'Her hands' points to mom.
- **mom**
  - Old: I make a card for my _____ at school.
  - New: I make a Mother's Day card for my _____ at school.
  - Why: Dad fit just as well. A Mother's Day card is for a mother.
- **dad**
  - Old: My _____ and I build a snow fort.
  - New: My _____ builds a snow fort and gets snow in his beard.
  - Why: Mom fit just as well. 'His beard' points to dad.
- **dad**
  - Old: My _____ picks me up after school.
  - New: My _____ waves his hand when he picks me up after school.
  - Why: Mom fit just as well. 'His' and 'he' point to dad (a father).
- **dad**
  - Old: I help my _____ plant seeds in the garden.
  - New: When I help my _____ plant seeds, he says thank you.
  - Why: Mom fit just as well. 'He' points to dad.
- **hand**
  - Old: Hold my _____ when we cross the street.
  - New: I have five fingers on each _____.
  - Why: 'Hold my coat', 'hold my book', 'hold my toy' and 'hold my dog' all make sense. Fingers are the lesson's meaning of hand.
- **eye**
  - Old: A bird has a little black _____.
  - New: A bird looks at me with one little black _____.
  - Why: A bird could have a little black coat or toy. Looking is what an eye does.
- **eye**
  - Old: The doctor looks at my _____.
  - New: The doctor checks how well I can see with each _____.
  - Why: The doctor could look at my hand. Seeing is the lesson's meaning of eye.
- **apple**
  - Old: I pack an _____ in my lunch for school.
  - New: I pack a crunchy red _____ in my lunch for school.
  - Why: A spoon, a cup and milk also go in a lunch; only the word 'an' ruled them out, and a/an is not taught in Kindergarten. 'Crunchy red' leaves only the apple.
- **milk**
  - Old: We buy _____ at the store.
  - New: We buy _____ at the store to drink with our cookies.
  - Why: Anything can be bought at a store; only the missing 'a' ruled the other words out. 'To drink' leaves only milk.
- **happy**
  - Old: We sing a _____ song at school.
  - New: We smile and clap when we sing a _____ song.
  - Why: A song can be sad too. Smiling and clapping go with a happy song.
- **sad**
  - Old: I feel _____ when my tower falls down.
  - New: I make a _____ face when my tower falls down.
  - Why: 'I feel blue' is a real way to say sad, and blue is one of the describing words offered. A 'blue face' does not work.
- **sad**
  - Old: The girl is _____ because she lost her mitten.
  - New: The _____ girl cries because she lost her mitten.
  - Why: 'The girl is blue' can be read as sad, or as cold without her mitten. 'The blue girl cries' cannot, and crying rules out happy.
- **sad**
  - Old: My friend hugs me when I am _____.
  - New: My friend hugs me to cheer me up when I cry _____ tears.
  - Why: Friends hug me when I am happy too, and 'when I am blue' also means sad. 'To cheer me up' rules out happy, and tears are not blue.

### Doing Words

- **run**
  - Old: We _____ in a race at school.
  - New: We _____ a race on the field at school.
  - Why: 'We swim in a race' and 'we jump in a race' (a sack race) also fit. On a field you can only run a race.
- **run**
  - Old: Dogs _____ fast in the snow.
  - New: Dogs _____ fast to chase a ball in the snow.
  - Why: Dogs also walk fast, eat fast and jump in the snow. To chase a ball, a dog has to run.
- **run**
  - Old: I _____ to give Grandma a hug.
  - New: I _____ to Grandma as fast as my legs can go.
  - Why: Walk, jump and climb all fit. 'As fast as my legs can go' is the lesson's meaning of run.
- **jump**
  - Old: Frogs _____ into the pond.
  - New: Frogs _____ off a log and splash into the pond.
  - Why: Frogs also swim and climb into a pond. Off a log with a splash can only be a jump.
- **jump**
  - Old: I can _____ over the puddle.
  - New: I bend my knees and _____ over the puddle.
  - Why: 'Walk over the puddle' and 'run over the puddle' also fit. Bending your knees to push off is jumping.
- **sleep**
  - Old: Bears _____ all winter.
  - New: Bears _____ all winter and wake up in the spring.
  - Why: With no other clue, eat, play and walk all made a full sentence for a child who has not heard that bears sleep in winter. 'Wake up' points to sleep.
- **sleep**
  - Old: My baby brother likes to _____ in the car.
  - New: My baby brother closes his eyes to _____ in the car.
  - Why: Sing, eat, play and clap all fit. Closing your eyes is the lesson's meaning of sleep.
- **sleep**
  - Old: The cat likes to _____ in the sun.
  - New: The tired cat curls up to _____ in the sun.
  - Why: Play, walk, eat and wash all fit. A tired cat that curls up is going to sleep.
- **sing**
  - Old: Birds _____ in the morning.
  - New: Birds _____ a pretty song in the morning.
  - Why: Birds also eat, play, swim and wash in the morning. Only sing goes with a song.
- **sing**
  - Old: I _____ happy birthday to my friend.
  - New: I _____ happy birthday to my friend in a loud voice.
  - Why: 'I play happy birthday' (on a piano) also fit. Your voice is the lesson's meaning of sing.
- **sing**
  - Old: Dad likes to _____ in the car.
  - New: Dad likes to _____ la, la, la in the car.
  - Why: Eat, sleep, read and play all fit. Only sing goes with 'la, la, la'.
- **play**
  - Old: The kittens _____ with a ball of yarn.
  - New: The kittens _____ a game with a ball of yarn.
  - Why: Kittens can also run, sleep or jump with a ball of yarn. A game is only played.
- **read**
  - Old: I can _____ my name.
  - New: I can _____ the card from Grandma all by myself.
  - Why: Kindergarten children also clap their names (the Clap the Beats lesson), sing them and draw them. A card from Grandma is only read.
- **read**
  - Old: I like to _____ about animals.
  - New: I like to _____ books about animals.
  - Why: 'I like to sing about animals' also fit. Books are only read.
- **draw**
  - Old: We _____ with chalk on the sidewalk.
  - New: We _____ a rainbow with chalk on the sidewalk.
  - Why: 'We play with chalk' fit just as well. You draw a rainbow with chalk; you do not play one.
- **draw**
  - Old: Can you _____ a moose?
  - New: Can you _____ a moose with your crayon?
  - Why: With no other clue, eat, wash and walk all made a question. A crayon is the lesson's meaning of draw.
- **walk**
  - Old: I _____ the dog with Dad.
  - New: I _____ the dog to the park with Dad.
  - Why: 'I wash the dog with Dad' fit just as well. You cannot wash a dog to the park.
- **walk**
  - Old: We _____ in the woods and look for birds.
  - New: We _____ slowly along the forest path and look for birds.
  - Why: Play, run, climb, sing and eat all fit in the woods. Slowly along a path is walking.
- **swim**
  - Old: Fish _____ in the pond.
  - New: Fish _____ from one side of the pond to the other.
  - Why: Fish also eat, sleep, play and jump in a pond. Getting across the pond takes swimming.
- **swim**
  - Old: We _____ at the pool on Saturday.
  - New: We _____ across the pool without touching the bottom.
  - Why: We also play, jump and eat at the pool. Crossing without touching the bottom is swimming, not walking.
- **swim**
  - Old: Ducks _____ and dive for food.
  - New: Ducks _____ across the lake and dive for food.
  - Why: Ducks could play, walk or jump and then dive. Across the lake leaves only swim.
- **clap**
  - Old: I _____ when my team scores a goal.
  - New: I _____ my hands when my team scores a goal.
  - Why: Jump, sing and run all fit. 'My hands' is the lesson's meaning of clap.
- **clap**
  - Old: _____ your hands two times.
  - New: _____ your hands two times to make a loud sound.
  - Why: 'Wash your hands two times' fit just as well. Making a sound is the lesson's meaning of clap.
- **clap**
  - Old: The kids _____ at the end of the show.
  - New: The kids _____ their hands and cheer at the end of the show.
  - Why: Sing, jump, run and sleep all fit. Hands and cheering leave only clap.
- **climb**
  - Old: Squirrels _____ up the fence.
  - New: Squirrels hold on with their claws to _____ up the fence.
  - Why: Squirrels also run up a fence. Holding on with claws is climbing.

### Around My Home

- **bed**
  - Old: My cat naps on the _____.
  - New: My cat naps on the _____ where I sleep at night.
  - Why: Chair, table, coat and book all fit. Where you sleep is the lesson's meaning of bed.
- **cup**
  - Old: I fill a _____ with sand at the beach.
  - New: I fill my _____ with juice and drink it all up.
  - Why: A spoon or a toy can be filled with sand too. You drink from a cup, as its meaning says.
- **cup**
  - Old: The _____ fell and the milk spilled.
  - New: The _____ fell over, and the milk inside it spilled out.
  - Why: A table, a ball, the cat or the dog falling can spill the milk too. Only the cup has milk inside it.
- **chair**
  - Old: The cat sleeps on the soft _____.
  - New: The cat sleeps on the seat of my _____.
  - Why: Bed (the lesson calls it a soft place) and coat fit. Only a chair has a seat.
- **door**
  - Old: I knock on the _____.
  - New: I knock on the _____, then open it and walk in.
  - Why: You can knock on a window or a table. You open a door and walk in.
- **door**
  - Old: The bus _____ opens with a whoosh.
  - New: The bus _____ opens with a whoosh so we can get on.
  - Why: A bus window opens too. We get on through the door.
- **door**
  - Old: We paint the _____ blue.
  - New: We lock the _____ with a key when we go out.
  - Why: A chair, table, toy or bed can be painted blue. A key and going out belong to a door.
- **book**
  - Old: We get a _____ from the library.
  - New: We get a _____ from the library to read at home.
  - Why: Some libraries lend toys, and a class can fetch a chair from the library. Only a book is read.
- **book**
  - Old: Put the _____ on the shelf.
  - New: Close the _____ and put it on the shelf.
  - Why: A toy, cup, ball or spoon goes on a shelf too. Of the things you can close (door, window, book), only a book goes on a shelf.
- **ball**
  - Old: The dog catches the _____.
  - New: The dog catches the tennis _____ in its mouth.
  - Why: The dog could catch the cat or the toy. Only ball goes with tennis.
- **ball**
  - Old: I bounce the _____ in the gym.
  - New: I bounce the soccer _____ in the gym.
  - Why: The lesson calls a ball 'a round toy', so toy could not be called wrong. Only ball goes with soccer.
- **spoon**
  - Old: I dig in the sand with a _____.
  - New: I eat my cereal with a _____, not a fork.
  - Why: You can dig with a cup, a toy or a hand, or with a dog beside you. Cereal and 'not a fork' leave only the spoon.
- **spoon**
  - Old: Can I have a _____ for my yogurt?
  - New: Can you pass me a _____ to stir my yogurt?
  - Why: 'A cup for my yogurt' also fit, and 'Can I have a hand?' is a real way to ask for help. You stir with a spoon.
- **window**
  - Old: A bird sits by the _____.
  - New: The door is shut, but I see a bird through the _____.
  - Why: A bird can sit by a door, table, chair, cat or bath. With the door shut, you can only see through the window.
- **window**
  - Old: Open the _____ to let in fresh air.
  - New: Open the _____ above my bed to let in fresh air.
  - Why: 'Open the door to let in fresh air' fit just as well. A door is not above a bed.
- **window**
  - Old: Our class _____ has paper snowflakes.
  - New: Our class has a door to go out and a _____ to let the sun in.
  - Why: A class door, table or book can have paper snowflakes. The sentence now names the door and gives the window's job.
- **coat**
  - Old: My _____ keeps me warm in the snow.
  - New: I wear my _____ to keep warm in the snow.
  - Why: A dog, mom, dad or bed can keep me warm. Only a coat is worn.
- **coat**
  - Old: Dad's _____ is too big for me.
  - New: Dad's _____ is too big for me to wear.
  - Why: Dad's chair, bed and cup are too big for me too. 'To wear' leaves only the coat.
- **toy**
  - Old: We share a _____ at school.
  - New: A doll is a _____ that we share at school.
  - Why: We also share a book, a ball, a table or a cup. A doll is a toy, not a ball or a book.
- **toy**
  - Old: The dog has a squeaky _____.
  - New: The dog has a squeaky _____ that looks like a bone.
  - Why: A ball, door, chair or bed can be squeaky. A squeaky thing that looks like a bone is a toy.
- **toy**
  - Old: I put my _____ back in the box.
  - New: I put my blocks and my doll back in the _____ box.
  - Why: A ball, book, cup or spoon goes back in a box too. Blocks and a doll go in the toy box.
- **bath**
  - Old: The dog needs a _____ after the mud.
  - New: The dog needs a _____ in warm water after the mud.
  - Why: 'The dog needs a hand' is a real way to say it needs help, and hand is one of the naming words offered. 'A hand in warm water' is not.
- **table**
  - Old: Put the cups on the _____.
  - New: Put the cups and plates on the _____ for dinner.
  - Why: Cups can go on a chair, a bed or a book. For dinner they go on the table.
- **table**
  - Old: We have a picnic _____ at the park.
  - New: We eat lunch at a picnic _____ at the park.
  - Why: A picnic chair, ball or cup fit. We eat lunch at a table.

## Left as they were (43)

Read against every word of the same kind in the grade; one word fits each.

### Colours and Animals

- **green**: We cross when the light is _____.
- **yellow**: The school bus is big and _____.
- **yellow**: A banana is _____ when it is ready to eat.
- **yellow**: A lemon is _____ and tastes sour. (Corrected in the earlier fix; not touched.)
- **dog**: We walk the _____ in the snow. (A few people walk a cat; 'walk the dog' is the set phrase.)
- **bear**: A _____ sleeps all winter in a den. (Needs knowing that bears sleep all winter; no other Kindergarten word is true here.)
- **bear**: I hug my teddy _____ at night.
- **moose**: A _____ has big antlers on its head.

### Family, Body and Food

- **hand**: I put up my _____ to ask a question.
- **hand**: I catch the ball with one _____.
- **eye**: I wink one _____ at my friend.
- **apple**: We pick an _____ from the tree.
- **apple**: The horse eats an _____ from my hand.
- **milk**: I pour _____ on my cereal.
- **milk**: The kitten laps up the _____.
- **happy**: The puppy is _____ when I play with it.
- **happy**: Grandpa is _____ to see me. ('Sad to see me' is a full sentence but makes no sense for a grandpa.)

### Doing Words

- **jump**: We _____ rope at recess. ('Climb rope' is not said without 'the'.)
- **eat**: I _____ soup when it is cold.
- **eat**: Birds _____ seeds from the feeder.
- **eat**: Let's _____ a snack after the game.
- **play**: I _____ with blocks at home. (Run, walk or sleep 'with blocks' are full sentences but make no sense.)
- **play**: Let's _____ hockey on the ice.
- **read**: We _____ a story on the rug at school. (Kindergarten classes do 'draw a story', but not on the rug; a story there is read.)
- **draw**: I _____ a big yellow sun.
- **walk**: _____, do not run, in the hall.
- **climb**: The cat can _____ a tree.
- **climb**: We _____ the hill to go sledding.
- **wash**: We _____ the car with soap.
- **wash**: Dad helps me _____ my hair in the bath.
- **wash**: The cat likes to _____ its face.

### Around My Home

- **bed**: I make my _____ in the morning.
- **bed**: At camp, my _____ is a sleeping bag.
- **cup**: We have a _____ of hot cocoa after skating.
- **chair**: Grandma rocks in her _____.
- **chair**: Push in your _____ at school.
- **book**: My _____ is about bears.
- **ball**: We play _____ at recess. (Toy is ruled out only because 'play toy' is not English.)
- **spoon**: Mom stirs the batter with a big _____.
- **coat**: Hang your _____ on the hook at school.
- **bath**: My duck floats in the _____.
- **bath**: Birds splash in the bird _____.
- **table**: I draw at the _____ at school. (A child could draw 'at the window', but a table is where drawing is done.)

## Second round: an independent reader's 17 points

After the first round, an independent reader read every Fill the Blank question against every other word of its kind
in the grade and listed 17 points. None said a keyed answer was wrong; they were second answers a bright child could
argue, wording, explanations that did not match, and length. Each point was judged on its own. 15 led to changes, one
(point 14) was fixed in six places and left in one, and one (point 17) was a note with nothing to fix.

Same method as the first round: the wrong options are still drawn by chance in `server.py`, so only the sentence could
change. Every new sentence was read against every rival of its kind (21 naming, 12 doing, 5 describing words). No word,
meaning, part of speech or word-card sentence was changed, and every word is still the keyed answer.

- 49 of the 123 questions changed in this round. Against the last commit, 93 of the 123 now differ and 30 are as
  they were.
- Length: the average question is now 8.5 words (it was 7.1 before the first round and 9.0 after it). The longest is
  10 words (before the first round: 10; after it: 16). Questions of 11 words or more: 0 (after the first round: 32).
  Questions of exactly 10 words: 39.
- `check_blanks.py` now lists 67 of 123 Kindergarten questions "to review first" (58 after the first round). It
  counts clue words and cannot judge meaning, and shorter sentences have fewer clue words, so this number does not show
  whether the questions got better or worse.
- Outside the 123: two stored "Which word fits?" questions in All About Me got new wrong options, and the 12 stored
  explanations were repunctuated (point 16).

### What in the notes above is no longer true

- The ball questions no longer use "play ball". They are "tennis ball", "soccer ball" (now kicked, not bounced) and the
  lesson's own meaning, "A _____ is a round toy that bounces."
- The sad questions are now "sad face", "the sad girl" and "a sad song". "Sad tears" is gone.
- The dog's bath no longer says "in warm water after the mud"; it "gets a bath with soap and warm water", which also
  keeps out "needs a hand".
- 13 questions in the list "Left as they were (43)" were changed in this round: dog (walk the dog), bear (teddy),
  apple (both), jump (rope), eat (soup), read (the rug), walk (the hall), cup (hot cocoa), ball (play ball), bath (duck,
  bird bath) and table (draw). The count against the last commit is in the list above.
- The two stored questions that the first round said were "worth a look" are fixed (point 16).

### Things the owner should know

- The questions are shorter than after the first round but still longer than before it (8.5 words against 7.1). That
  is the cost of the clue that leaves one answer, and of drawing the wrong options by chance: with a stored list of
  wrong options for each sentence, the sentences could be as short as they were. That is a change in `server.py`, and
  was outside this pass.
- 39 questions are exactly 10 words. In several of them the last few words are scenery and not the clue ("at the
  park", "in the snow", "in the sun", "in the car") and could be cut if shorter is wanted. They were left because the
  reader passed them and they carry the Canadian colour.
- The three bath questions are now all about getting washed, and the three clap questions all name hands (as the
  three moose questions all name antlers). That is on purpose: each has to match the meaning the game shows after the
  answer, and without that clue other words fit.
- Two questions now have the same shape, "A kitten is a baby _____." and "A puppy is a baby _____.", and each one's
  answer can turn up as a wrong option in the other.
- At least nine other stored explanations in the Kindergarten file are written the same odd way as the 12 fixed
  under point 16, for example "I am six. ends with a period." and "I see a cat. has words in the right order and tells a whole
  idea." They are not Fill the Blank questions and the reader did not list them, so they were left.
- Not done: the new sentences were not played in the running game or heard in its voice, `test_game.py` was not run,
  and no teacher has read them. The independent reader has not seen this round.

## Second round: the reader's points, one by one

Each question is shown as the child sees it, with the word blanked.

### 1. ball, "We play _____ at recess."

The reader is right. Changed.

- **ball**
  - Old: We play _____ at recess.
  - New: A _____ is a round toy that bounces.
  - Why: Children do say 'we play dog' and 'we play mom' for pretend games, and only the set phrase 'play ball' made ball right. The new sentence is the lesson's own meaning of ball. Toy is now plainly wrong (not every toy is round), and an apple is round but is not a toy.

### 2. read, the story on the rug

The reader is right. Changed.

- **read**
  - Old: We _____ a story on the rug at school.
  - New: The big kids come to _____ a story to us.
  - Why: Kindergarten children do draw a story, and can act one out, on the rug. A story is not drawn or played 'to us'; it is read to us. 'To read' is also always said one way, where 'We read' can be spoken as 'red'.

### 3. run, to Grandma

The reader is right. Changed.

- **run**
  - Old: I _____ to Grandma as fast as my legs can go.
  - New: Walking is too slow, so I _____ to Grandma.
  - Why: A small child can walk as fast as her legs can go, so walk could not fairly be marked wrong. The sentence now says walking is too slow, which leaves run. Two words shorter.

### 4. climb, squirrels on the fence

The reader is right. Changed.

- **climb**
  - Old: Squirrels hold on with their claws to _____ up the fence.
  - New: I use my hands and feet to _____ a rock.
  - Why: Squirrels do run up a fence holding on with their claws, and the purpose came before the action. 'Hands and feet' is the lesson's meaning of climb, and the sentence starts with who is doing it.

### 5. jump, "We _____ rope at recess."

The reader is right. Changed.

- **jump**
  - Old: We _____ rope at recess.
  - New: I _____ high into the air on the trampoline.
  - Why: The answer rested on a set phrase, and Canadian children more often say 'skip'; climb could not be ruled out by meaning. 'Into the air' is the lesson's meaning of jump, and nobody climbs, runs or plays 'high into the air'.

### 6. blue, the painted sky and lake

The reader is right. Changed.

- **blue**
  - Old: I paint the sky and the lake _____ in my picture.
  - New: When the clouds go away, the sky is _____.
  - Why: It is the child's own picture, so a red or yellow sunset was a fair answer. The real sky, once the clouds have gone, is blue; that is the lesson's meaning of blue.

### 7. table, "I draw at the _____ at school."

The reader is right. Changed.

- **table**
  - Old: I draw at the _____ at school.
  - New: We sit at the art _____ to draw.
  - Why: 'I draw at the window at school' made sense, and 'at the ... at school' was clumsy. A classroom has an art table, not an art window, door or chair, and we sit at a table.

### 8. green, the frog

The reader is right, though a teacher might have let it stand. Changed.

- **green**
  - Old: A frog has _____ skin and hops in the pond.
  - New: In summer, the leaves on the trees are _____.
  - Why: Many Ontario frogs are brown, and picture-book frogs are red, blue and yellow; a frog also hops into a pond, not in it. Leaves in summer are green; 'in summer' keeps out the red and yellow leaves of fall.

### 9. sing, Happy Birthday

The reader is right about the capitals, and 'in a loud voice' did invite read. Changed.

- **sing**
  - Old: I _____ happy birthday to my friend in a loud voice.
  - New: We use our voices to _____ Happy Birthday.
  - Why: 'In a loud voice' let read in (reading a card aloud). The song's name now has its capitals, which makes it the song and not words on a card. 'We use our voices' is the lesson's meaning of sing and keeps out play (a piano).

### 10. sad, "sad tears"

The reader is right. Changed.

- **sad**
  - Old: My friend hugs me to cheer me up when I cry _____ tears.
  - New: A _____ song makes me want to cry.
  - Why: 'Cry sad tears' is not natural English, and the sentence was 13 words with the blank at the very end. The new one is 8 words with one idea. Happy is ruled out by crying, and no child says 'a blue song'. It pairs with the happy sentence about a happy song.

### 11. window, the 16-word sentence

The reader is right. Changed.

- **window**
  - Old: Our class has a door to go out and a _____ to let the sun in.
  - New: A door lets me in. A _____ lets light in.
  - Why: 16 words, the longest question in the grade, and 'class' should have been 'classroom'. Now 10 words in two short sentences. It still names the door, so door cannot be the answer, and still gives the window's job.

### 12. the explanation does not match the sentence (bear, bath)

The reader is right. The meanings were left alone (they are also the word cards and the Meaning Match answers); the four sentences were changed so that each one uses the word the way its meaning says. The dog's bath under point 13 is the washing sense too.

- **bear**
  - Old: I hug my teddy _____ at night.
  - New: A big furry _____ climbs a tree for honey.
  - Why: A teddy bear is a toy, but the game then tells the child that bear means 'a big furry animal in the forest'. This bear is the animal, and 'big furry' is the lesson's own wording. A dog and a moose cannot climb a tree, and a cat is not big and does not go after honey.
- **bear**
  - Old: We read a book about a polar _____ at school.
  - New: A mother _____ and her cubs live in the forest.
  - Why: A polar bear lives on Arctic ice, not in the forest. This sentence uses the lesson's own 'in the forest'. Cubs are baby bears: a dog has puppies, a cat has kittens and a moose has calves.
- **bath**
  - Old: My duck floats in the _____.
  - New: I am all muddy, so I take a _____.
  - Why: Here the bath was the tub, but the game explains bath as 'washing your body in a tub of water'. 'Take a bath' is the washing. No other naming word can be taken to get mud off.
- **bath**
  - Old: Birds splash in the bird _____.
  - New: A warm _____ gets me clean from head to toe.
  - Why: A bird bath is a basin in a garden, not washing your body. This sentence is the washing, and says what it is for. A warm coat or cup does not get anyone clean.

### 13. five wording faults

The reader is right on all five. Changed.

- **eat**
  - Old: I _____ soup when it is cold.
  - New: I _____ soup when it is cold outside.
  - Why: 'It' could be heard as the soup. 'Outside' makes it the weather.
- **mom**
  - Old: I make a Mother's Day card for my _____ at school.
  - New: I make my _____ a card for Mother's Day.
  - Why: It read as if mom was at school. 'At school' is gone, and so are two words; Mother's Day still points to mom, not dad.
- **bath**
  - Old: The dog needs a _____ in warm water after the mud.
  - New: The dog gets a _____ with soap and warm water.
  - Why: 'After the mud' is not natural. The reader's 'after playing in the mud' made 13 words; without 'in warm water' it was short enough but brought back 'the dog needs a hand' (help), which the first round removed. 'Gets a bath with soap and warm water' fits only bath.
- **cup**
  - Old: We have a _____ of hot cocoa after skating.
  - New: We have a _____ of hot chocolate after skating.
  - Why: Canadian children say 'hot chocolate'.
- **ball**
  - Old: I bounce the soccer _____ in the gym.
  - New: I kick the soccer _____ into the net.
  - Why: A soccer ball is kicked, not bounced. 'Soccer' still keeps toy out.

### 14. weak clues and giveaways

The reader called these minor. Six of the seven were cheap to fix and are changed; one is left, with the reason.

- **dog**
  - Old: We walk the _____ in the snow.
  - New: A puppy is a baby _____.
  - Why: Cat is in the same lesson, so it is often offered, and only the set phrase 'walk the dog' ruled it out. A puppy is only a baby dog; cat (a kitten) is the tempting wrong choice. It matches the cat question 'A kitten is a baby _____.'
- **blue**
  - Old: My mitten is _____ like the sky on a sunny day.
  - New: My mitten is _____ like the sky.
  - Why: 'Sunny' pulled a listening child to yellow, which the lesson calls 'the colour of the sun'. The clue is 'like the sky', so 'on a sunny day' was a trap and four extra words.
- **apple**
  - Old: We pick an _____ from the tree.
  - New: We pick a big _____ from the tree.
  - Why: 'An' gave the answer by sound alone. Now the child has to think of what grows on a tree. The word card still teaches 'an apple'.
- **apple**
  - Old: The horse eats an _____ from my hand.
  - New: The horse eats the _____ from my hand.
  - Why: The same 'an' giveaway. Apple is the only naming word in the grade that is eaten.
- **walk**
  - Old: _____, do not run, in the hall.
  - New: Please _____, do not run, in the hall.
  - Why: The word came first in the sentence, so the options were shown in lower case where a capital belongs. 'Please' moves the blank off the first word.
- **clap**
  - Old: _____ your hands two times to make a loud sound.
  - New: We _____ our hands to make a loud sound.
  - Why: The same capital-letter fault. 'Our hands' and 'a loud sound' are the lesson's meaning of clap; wash does not fit.
- **jump**: Frogs _____ off a log and splash into the pond. Left as it was. A frog that climbs or walks off a log makes no splash; the splash is what makes it a jump. Any stronger clue found made the sentence longer.

### 15. sentence length

The reader is right. The rule for this round: no question longer than 10 words, which was the longest before the first round. Every sentence of 11 words or more was shortened; those not already listed under another point are here. In each, the clue that leaves one answer was kept, or swapped for a shorter one.

- **moose**
  - Old: We saw a _____ with tall antlers by the road on our trip.
  - New: We saw a _____ with tall antlers.
  - Why: 13 words to 7. 'By the road on our trip' was not a clue; the antlers are.
- **clap**
  - Old: The kids _____ their hands and cheer at the end of the show.
  - New: The kids cheer and _____ their hands after the show.
  - Why: 13 words to 10. Hands and cheering still leave only clap.
- **dad**
  - Old: My _____ builds a snow fort and gets snow in his beard.
  - New: My _____ builds a snow fort all by himself.
  - Why: 12 words to 9. 'Himself' does the work 'his beard' did: it points to dad, not mom.
- **dad**
  - Old: My _____ waves his hand when he picks me up after school.
  - New: My _____ waves when he picks me up after school.
  - Why: 12 words to 10. 'He' still points to dad.
- **dad**
  - Old: When I help my _____ plant seeds, he says thank you.
  - New: I help my _____ plant seeds, and he thanks me.
  - Why: 11 words to 10, and it now starts with who is doing it. 'He' still points to dad.
- **door**
  - Old: The bus _____ opens with a whoosh so we can get on.
  - New: The bus _____ opens so we can get on.
  - Why: 12 words to 9. We get on through the door, not the window.
- **door**
  - Old: I knock on the _____, then open it and walk in.
  - New: I knock on the _____, open it and walk in.
  - Why: 11 words to 10. Nothing else changed.
- **door**
  - Old: We lock the _____ with a key when we go out.
  - New: We lock the front _____ with a key.
  - Why: 11 words to 8. 'Front door' and the key leave only door.
- **window**
  - Old: The door is shut, but I see a bird through the _____.
  - New: Rain runs down my bedroom _____.
  - Why: 12 words to 6. Rain does not reach a bedroom door, table or chair, so only window fits.
- **window**
  - Old: Open the _____ above my bed to let in fresh air.
  - New: Open the _____ above my bed for fresh air.
  - Why: 11 words to 9. A door is still not above a bed.
- **toy**
  - Old: I put my blocks and my doll back in the _____ box.
  - New: I put my blocks and doll in the _____ box.
  - Why: 12 words to 10. Blocks and a doll still go in the toy box.
- **toy**
  - Old: The dog has a squeaky _____ that looks like a bone.
  - New: The dog has a squeaky _____ shaped like a bone.
  - Why: 11 words to 10. Nothing else changed.
- **dog**
  - Old: The _____ barks and wags its tail when I come home.
  - New: The _____ barks when I come home.
  - Why: 11 words to 7. Barking is the lesson's meaning of dog and is clue enough.
- **eye**
  - Old: The doctor checks how well I can see with each _____.
  - New: The doctor checks how well I see with each _____.
  - Why: 11 words to 10. Nothing else changed.
- **apple**
  - Old: I pack a crunchy red _____ in my lunch for school.
  - New: I pack a crunchy red _____ in my lunch.
  - Why: 11 words to 9. 'Crunchy red' is the clue.
- **milk**
  - Old: We buy _____ at the store to drink with our cookies.
  - New: We buy _____ to drink with our cookies.
  - Why: 11 words to 8. 'To drink' is the clue.
- **sleep**
  - Old: My baby brother closes his eyes to _____ in the car.
  - New: My brother closes his eyes to _____ in the car.
  - Why: 11 words to 10. Closing his eyes is the clue.
- **walk**
  - Old: We _____ slowly along the forest path and look for birds.
  - New: We _____ slowly along the path and look for birds.
  - Why: 11 words to 10. 'Slowly along the path' is still walking.
- **swim**
  - Old: Fish _____ from one side of the pond to the other.
  - New: Fish use their fins to _____ through the water.
  - Why: 11 words to 9. 'Through the water' is the lesson's meaning of swim, and fins are for swimming.
- **bed**
  - Old: My cat naps on the _____ where I sleep at night.
  - New: My cat naps on the _____ where I sleep.
  - Why: 11 words to 9. 'Where I sleep' is the clue.
- **cup**
  - Old: I fill my _____ with juice and drink it all up.
  - New: I fill my _____ with juice and drink it.
  - Why: 11 words to 9. You drink from a cup, as its meaning says.
- **cup**
  - Old: The _____ fell over, and the milk inside it spilled out.
  - New: My _____ fell over, and the milk in it spilled.
  - Why: 11 words to 10. Only the cup has milk in it and can fall over.
- **book**
  - Old: We get a _____ from the library to read at home.
  - New: We get a _____ from the library to read.
  - Why: 11 words to 9. Only a book is read.

### 16. The stored "Which word fits?" questions

The reader is right on all three counts. These are stored questions with fixed options, so here the options could be
changed and the sentences were kept. Both are backup questions in All About Me.

- **My ___ is big.** (answer: house)
  - Old options: house, jump, see it
  - New options: house, sing, sleepy
  - Why: 'My jump is big' is correct English and just what a five-year-old says, and 'see it' is two words under
    'Which word fits?'. Sing is a doing word and sleepy is a describing word; neither can follow 'My' here, which is
    what the question tests. The options are the same lengths as before, so the answer still cannot be guessed by length.
- **My ___ is fun.** (answer: teddy)
  - Old options: sing, wave, teddy
  - New options: sing, eat, teddy
  - Why: 'My wave is fun' is weak but correct English. Eat is only a doing word.
- **All 12 explanations** (4 in Build a Sentence, 8 in All About Me)
  - Old: I see a dog. makes sense.
  - New: 'I see a dog.' makes sense.
  - Why: The sentence ran straight into 'makes sense'. It now sits in the same single quotation marks the question uses.

### 17. Scope note

Not a fault, and nothing to change. The reader's method (every sentence read against every other word of its kind in
the grade) is the one used for both rounds.
