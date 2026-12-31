# Kindergarten: Fill the Blank content pass

123 Fill the Blank questions in the grade (41 words, 3 quiz sentences each). 94 now differ from `main` and 29 are as
they were. This file was written in three parts: the first round (80 changed), the second round (93 changed), and
the [Corrections](#corrections) at the end. Where the parts disagree, the Corrections are current. A [Final read](#final-read) was added after them; it changed 1 sentence, and where it disagrees with the Corrections it is current.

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

## Corrections

A third pass over Kindergarten, made after the summary in [README.md](README.md) named three problems with the first
two rounds: they changed stored content that was not a Fill the Blank question, they made the sentences longer, and
the second independent reader still listed two questions. Like the rounds above, this was done by an AI editor
(Claude) from written instructions. No teacher has read it and nothing was tried with children.

Where this section disagrees with anything above it, this section is current.

### 1. Put back

Checked by script against `main`: before this pass the Kindergarten file differed from `main` in 93 quiz sentences
and in 15 stored fields outside the word lists (12 explanations and 3 wrong options). No word, meaning, kind of word
or word-card sentence had been changed. 14 of the 15 stored fields are back as they were on `main`; one is kept.

- **12 stored explanations** (4 in Build a Sentence, 8 in All About Me): put back.
  - Was: 'I see a dog.' makes sense.
  - Now, as on `main`: I see a dog. makes sense.
  - Why: An explanation is not a Fill the Blank question, and no child is marked wrong because of it. The wording does
    read oddly, but it is how this file writes 9 other explanations that the second round left alone ("I am six. ends
    with a period."), so quoting 12 of the 21 made the file disagree with itself. If quotation marks are wanted, that
    is one separate change to all 21.
- **My ___ is big.** (answer: house): the wrong option "sleepy" is "see it" again, as on `main`.
  - Why: "See it" is two words under "Which word fits?", which is untidy, but nobody can pick it and be right.
- **My ___ is fun.** (answer: teddy): the wrong option "eat" is "wave" again, as on `main`.
  - Why: The second round itself called "My wave is fun" weak English. It is not something a child says, so the
    question on `main` was not plainly wrong and it goes back. It is listed under "Still open" below.
- **Kept: My ___ is big.** The wrong option "jump" stays replaced by "sing".
  - Why: "My jump is big." is correct English and just what a five-year-old says after a big jump, so on `main` the
    game marked a right answer wrong. That is the fault this whole pass exists to remove, and the fix costs nothing:
    the sentence is untouched and sing is the same length as jump. The options are now house, sing, see it.

### 2. Sentence length

Words in a quiz sentence (counted by splitting on spaces), for the 123 Fill the Blank sentences:

| | Average | Longest | Sentences of 10 words |
|---|---|---|---|
| On `main` | 7.08 | 10 | 3 |
| Before these corrections | 8.54 | 10 | 39 |
| Now | 7.74 | 10 | 10 |

The two limits set for this pass are: no sentence longer than the longest on `main` (10 words), and an average within
two words of the average on `main` (7.08). Both already held before the corrections. But 39 of the 123 sentences sat
at exactly 10 words, against 3 on `main`, and every one of these sentences is also read aloud (Say It Out Loud) and
typed from hearing (Write What You Hear). So every sentence the earlier rounds had made longer was read again, and
words that did no work in keeping the other words out were cut. 37 sentences were shortened this way and are
listed under point 4. The two reader faults under point 3 are also shorter than they were. No sentence got longer.

Ten sentences are still 10 words. One is as it was on `main`; in the others every part is doing work:

- **yellow**: A banana is _____ when it is ready to eat. (As on `main`.)
- **red**: A strawberry is _____ when it is ready to pick. (Its sentence on `main` was 10 words too. "Ready to pick"
  keeps green out.)
- **green**: I use the _____ crayon to draw a pine tree. (9 words on `main`. "Pine" keeps red and yellow out.)
- **bear**: A mother _____ and her cubs live in the forest. ("Mother" keeps mom out, "cubs" keeps moose out, and "in
  the forest" keeps the two pets out.)
- **read**: The big kids come to _____ a story to us. (Without "a story", sing fits. "Come to" keeps the word said one
  way.)
- **walk**: We _____ slowly along the path and look for birds. (9 words on `main`. Without "along the path", climb
  fits.)
- **climb**: I use my hands and feet to _____ a rock. (Without "a rock", swim fits.)
- **spoon**: I eat my cereal with a _____, not a fork. (Without "not a fork", a child can argue for cup, or for eating
  "with a dog" beside her.)
- **spoon**: Can you pass me a _____ to stir my yogurt? ("Pass me" keeps out "a hand", which means help, and "to stir"
  keeps out cup.)
- **window**: A door lets me in. A _____ lets light in. (Two sentences of five words. Without the first, door fits.)

### 3. The two faults the second reader still listed

Both are fixed. Neither new sentence is longer than the one it replaces.

- **climb**
  - Old: We _____ the hill to go sledding.
  - New: I _____ up the monkey bars.
  - Why: The reader is right. Children walk up a sledding hill, and only the missing 'up' kept walk out; the meaning the game shows afterwards, 'to go up using your hands and feet', is not how anyone goes up a hill. Monkey bars are climbed with hands and feet, and nobody walks, runs or jumps up them. 'Up' also keeps out draw and wash, which fit 'I _____ the monkey bars'. The reader's own sentence ('I _____ the ladder to get to my top bunk.') was sound but 10 words, and the word card already uses a ladder. 7 words to 6.
- **sad**
  - Old: I make a _____ face when my tower falls down.
  - New: I make a _____ face when my toy breaks.
  - Why: The reader is right. Many children build a tower to watch it crash, so happy could be argued, and happy is one of only five words offered beside sad. Nobody makes a happy face when a toy breaks. The reader's fix, adding crying, would have made all three sad questions about crying; this one keeps 'sad face', which still shuts out blue. 10 words to 9.

### 4. Sentences shortened

Each new sentence was read against every other word of its kind in the grade (21 naming, 12 doing, 5 describing
words), as in the rounds above. Most are plain cuts, and a few say the same thing in fewer words. Three are new
sentences, because the plain cut would have let a second word fit: run (the dogs), jump (the frogs) and toy (the
squeaky toy). One cut was tried and undone: "Close the _____ and put it away." let milk in, so that book question
keeps "on the shelf".

#### Colours and Animals

- **red**
  - Old: The stop sign at the corner is _____.
  - New: The stop sign is _____.
  - Why: 'At the corner' was scenery. A stop sign is only red. 8 words to 5.
- **blue**
  - Old: On the map, the lakes and rivers are _____.
  - New: On the map, the lakes are _____.
  - Why: The lakes are enough; water on a map is only blue. 9 words to 7.
- **dog**
  - Old: My _____ likes to fetch a stick at the park.
  - New: My _____ likes to fetch a stick.
  - Why: 'Fetch a stick' is the clue. 'At the park' was scenery. 10 words to 7.
- **cat**
  - Old: My _____ purrs when it sleeps on my bed.
  - New: My _____ purrs on my bed.
  - Why: Only a cat purrs. Back to the 6 words it had on `main`. 9 words to 6.
- **cat**
  - Old: The _____ says meow and drinks water from a bowl.
  - New: The _____ says meow and drinks water.
  - Why: 'Says meow' is the clue. 'From a bowl' was scenery. 10 words to 7.

#### Family, Body and Food

- **mom**
  - Old: My _____ claps her hands when I score a goal.
  - New: My _____ claps her hands when I score.
  - Why: 'Her' still points to mom, not dad. 10 words to 8.
- **dad**
  - Old: My _____ waves when he picks me up after school.
  - New: My _____ waves when he picks me up.
  - Why: 'He' still points to dad. 'After school' was scenery. 10 words to 8.
- **dad**
  - Old: I help my _____ plant seeds, and he thanks me.
  - New: I help my _____ plant his seeds.
  - Why: 'His' does the work 'he thanks me' did: it points to dad, not mom. One idea in place of two. 10 words to 7.
- **eye**
  - Old: A bird looks at me with one little black _____.
  - New: A bird looks at me with one _____.
  - Why: Looking is the clue. 'A black eye' can also mean a bruise, so both describing words went. 10 words to 8.
- **eye**
  - Old: The doctor checks how well I see with each _____.
  - New: The doctor checks how well each _____ sees.
  - Why: Seeing is still the clue; only an eye sees. 10 words to 8.
- **happy**
  - Old: We smile and clap when we sing a _____ song.
  - New: We smile when we sing a _____ song.
  - Why: Smiling alone keeps sad out. 10 words to 8.

#### Doing Words

- **run**
  - Old: We _____ a race on the field at school.
  - New: We _____ a race on the field.
  - Why: A race on a field is only run. 'At school' was scenery. 9 words to 7.
- **run**
  - Old: Dogs _____ fast to chase a ball in the snow.
  - New: Dogs _____ fast to chase a cat.
  - Why: Cutting only 'in the snow' would have let swim in: dogs do swim fast after a ball in a lake. A cat is chased on land, and chasing is running. 10 words to 7.
- **jump**
  - Old: Frogs _____ off a log and splash into the pond.
  - New: Frogs _____ and land with a splash.
  - Why: The first reader called the old clue weak (a frog can climb or walk off a log), and the second round found nothing stronger that was not longer. Landing comes only after a jump: nobody climbs, walks or swims 'and lands'. 10 words to 7.
- **jump**
  - Old: I _____ high into the air on the trampoline.
  - New: I _____ high on the trampoline.
  - Why: The trampoline is the clue; nobody climbs, runs or plays 'high on the trampoline'. 9 words to 6.
- **sleep**
  - Old: Bears _____ all winter and wake up in the spring.
  - New: Bears _____ all winter, then wake up.
  - Why: 'Wake up' is the clue. 10 words to 7.
- **sleep**
  - Old: My brother closes his eyes to _____ in the car.
  - New: My baby brother closes his eyes to _____.
  - Why: Closing his eyes is the lesson's meaning of sleep. 'Baby' is back from the sentence on `main`; 'in the car' was scenery. 10 words to 8.
- **sleep**
  - Old: The tired cat curls up to _____ in the sun.
  - New: The tired cat curls up to _____.
  - Why: A tired cat that curls up is going to sleep. 'In the sun' was scenery. 10 words to 7.
- **sing**
  - Old: Dad likes to _____ la, la, la in the car.
  - New: Dad likes to _____ la, la, la.
  - Why: 'La, la, la' is the clue. 'In the car' was scenery. 10 words to 7.
- **play**
  - Old: The kittens _____ a game with a ball of yarn.
  - New: The kittens _____ a game with yarn.
  - Why: A game is only played. 10 words to 7.
- **read**
  - Old: I can _____ the card from Grandma all by myself.
  - New: I can _____ the card from Grandma.
  - Why: A card from Grandma is read. 'All by myself' was not a clue. 10 words to 7.
- **draw**
  - Old: We _____ a rainbow with chalk on the sidewalk.
  - New: We _____ a rainbow with chalk.
  - Why: A rainbow in chalk is only drawn. 9 words to 6.
- **walk**
  - Old: I _____ the dog to the park with Dad.
  - New: I _____ the dog to the park.
  - Why: 'To the park' still keeps wash out. 9 words to 7.
- **swim**
  - Old: Fish use their fins to _____ through the water.
  - New: Fish use their fins to _____.
  - Why: Fins are for swimming. 9 words to 6.
- **clap**
  - Old: I _____ my hands when my team scores a goal.
  - New: I _____ my hands when my team scores.
  - Why: 'My hands' is the clue. 10 words to 8.
- **clap**
  - Old: The kids cheer and _____ their hands after the show.
  - New: The kids cheer and _____ their hands.
  - Why: Cheering keeps wash out, and 'their hands' keeps sing and jump out. 'After the show' was scenery. 10 words to 7.

#### Around My Home

- **cup**
  - Old: My _____ fell over, and the milk in it spilled.
  - New: My _____ of milk fell over and spilled.
  - Why: Only a cup can be 'of milk' and fall over. One idea in place of two. 10 words to 8.
- **door**
  - Old: I knock on the _____, open it and walk in.
  - New: I knock on the _____ and walk in.
  - Why: You walk in through a door, not a window or a table. 10 words to 8.
- **ball**
  - Old: The dog catches the tennis _____ in its mouth.
  - New: The dog catches the tennis _____.
  - Why: Only ball goes with tennis. 9 words to 6.
- **coat**
  - Old: I wear my _____ to keep warm in the snow.
  - New: I wear my _____ to keep warm.
  - Why: Only a coat is worn. 10 words to 7.
- **toy**
  - Old: A doll is a _____ that we share at school.
  - New: A doll is a _____ that we share.
  - Why: A doll is a toy, not a ball or a book. 10 words to 8.
- **toy**
  - Old: The dog has a squeaky _____ shaped like a bone.
  - New: The cat has a squeaky _____ mouse.
  - Why: The short form 'a squeaky toy bone' would have let dog in ('a squeaky dog bone'). Only toy goes before mouse, and a mouse is not a ball. 10 words to 7.
- **toy**
  - Old: I put my blocks and doll in the _____ box.
  - New: I put my blocks in the _____ box.
  - Why: Blocks go in the toy box. The doll is in the question above. 10 words to 8.
- **bath**
  - Old: The dog gets a _____ with soap and warm water.
  - New: The dog gets a _____ with soap.
  - Why: Soap is enough, and still keeps out 'gets a hand' (help). 10 words to 7.
- **bath**
  - Old: A warm _____ gets me clean from head to toe.
  - New: A warm _____ gets me clean.
  - Why: Getting clean is the lesson's meaning of bath. 10 words to 6.
- **table**
  - Old: Put the cups and plates on the _____ for dinner.
  - New: Put the cups on the _____ for dinner.
  - Why: 'For dinner' is the clue. 10 words to 8.
- **table**
  - Old: We eat lunch at a picnic _____ at the park.
  - New: We eat lunch at a picnic _____.
  - Why: We eat at a table. 'At the park' was scenery. 10 words to 7.

### 5. What in the notes above is no longer true

- Counts. 94 of the 123 quiz sentences now differ from `main` and 29 are as they were. The average is 7.7 words, not
  8.5, and 10 sentences are exactly 10 words, not 39.
- "We _____ the hill to go sledding." is in the list "Left as they were (43)". It is now the monkey bars question.
- The sad questions are "sad face" (a broken toy, not a tower), "the sad girl" and "a sad song".
- The toy questions name a doll, a toy mouse or the toy box. The bone shape is gone.
- The dog's bath is "a bath with soap". "And warm water" is gone.
- Point 16 of the second round: the 12 explanations are back to their wording on `main`, and of the three new wrong
  options only "sing" (for jump) is kept.
- `check_blanks.py` now lists 86 of 123 Kindergarten questions "to review first" (67 before these corrections, 105 on
  `main`). It counts clue words and cannot judge meaning, so it rises whenever sentences get shorter. All 86 were read
  in this pass.

Still true: the three clap questions all name hands, the three moose questions all name antlers, and the kitten and
puppy questions have the same shape.

### 6. Still open

- **My ___ is fun.** (a stored backup question in All About Me) offers "wave" again. "My wave is fun." is weak but
  correct English. Changing it back to "eat" is a one-word edit if the owner wants it.
- **ball**: "A _____ is a round toy that bounces." is also used by Meaning Match, where the sentence states the
  meaning it asks for. The second reader noted this. It is not a Fill the Blank fault and was left.
- 21 stored explanations are written as "I see a dog. makes sense.", with no quotation marks round the sentence.
- Words that are hard to type from hearing are still in the quiz sentences (trampoline, strawberry, chocolate, and
  now monkey bars). This pass looked at length only; nobody has tried the dictation step with these sentences.
- The wrong options are still drawn by chance in `server.py`. With a stored list of wrong options for each sentence
  the sentences could go back to their length on `main`.
- Not done: the sentences were not played in the running game or heard in its voice, `test_game.py` was not run for
  this pass (other grades were being edited at the same time), and no independent reader has seen these corrections.

### 7. Checks

| Command | Result |
|---|---|
| `python validate_content.py` | OK |
| `python check_blanks.py` | Kindergarten: 86 of 123 (see point 5) |
| a script written for this pass | longest sentence 10 words, the same as on `main`; average 7.74, which is 0.66 above `main`; each of the 123 sentences holds its word exactly once and never as the first word; no sentence is repeated; outside the quiz sentences the file differs from `main` in one stored wrong option |

## Final read

After the Corrections, and after the change to the game that [README.md](README.md) calls step 7 (the `too_close` pairs), a separate AI reader read the 94 Kindergarten quiz sentences that differ from `main`, and looked again at what the README and this file list as open. The reader gave 94 as the number of sentences read, so the 29 that are as on `main` were, as far as this record shows, not read. The reader reported 4 faults: 1 rated "clear" and 3 rated "arguable". An AI editor (Claude) then checked the clear fault and the reader's new sentence for it, and applied it. The 3 arguable points were not applied; they are listed below for the owner. No teacher has read any of this, nothing was tried with children, and the new sentence was not played in the running game or heard in its voice.

Where this section disagrees with anything above it, this section is current.

### Changed (1)

For each clear fault the editor checked first that the fault is real, and then checked the reader's sentence without relying on the reader: the word is in it exactly once; it was read with every other word of the same kind that the game can offer in the blank (a script printed each of those sentences), and none of them makes sense; the English is natural and true; it has no quoted word and no figure; and it is no longer than the grade's limit of 10 words. It passed, so the wording is the reader's; no sentence had to be written again and none was rejected. Sentences are shown as they are stored, with the answer in them.

- **ball** (Around My Home)
  - Old: A ball is a round toy that bounces.
  - New: I bounce the ball in the gym.
  - Why: The fault is real. The old sentence is the card's meaning written out ("a round toy you throw, kick or bounce"), so in Meaning Match the sentence stated the meaning it asked for, and in Fill the Blank it tested memory of the card, not use of the word. Round 2 wrote it that way only to keep toy out. Ball and toy are now a `too_close` pair, so toy is never offered with ball and that reason is gone. The new sentence is one `main` had for ball (its fourth sentence there); round 1 changed it only because toy fitted. Read with each of the 20 naming words still offered (dog, cat, bear, moose, mom, dad, hand, eye, apple, milk, bed, cup, chair, door, book, spoon, window, coat, bath, table): nobody bounces any of them. 8 words to 7. One thing to know: "bounce" and "gym" are hard to type from hearing in Kindergarten. The old sentence had "round" and "bounces", so this is no harder, but it is no easier either.

### For the owner: the reader's arguable points (3, not applied)

These sentences were not changed. Each entry gives the sentence as it is in the lesson file, the reader's point in the reader's own words, and the reader's suggested sentence. The editor did not judge these points and did not read the suggested sentences against the other words. A script checked their form only: each holds its word exactly once and not as the first word, has no quoted word and no figure, is not already in the grade, and is within 10 words. If all 3 were taken, the average and the longest sentence would be 7.76 and 10 words, so both length limits would still hold. Where a point says "above" or "first entry", it means the reader's own list, which had the clear faults first.

1. **eye** (Family, Body and Food)
   - Sentence now: The doctor checks how well each eye sees.
   - Reader's point: Weak second answers, opened by the corrections. The blank is now the subject of "sees", so the six naming words for people and animals fit: "The doctor checks how well each dog sees." (also cat, bear, moose, mom, dad) is correct English and makes sense, because a vet or an eye doctor does exactly that. One of the six is on screen in about two plays in three. Eye is still the best answer. The replacement is the sentence as it stood before the corrections, which the second reader passed; it is 10 words, and "see with each _____" takes none of the 21 rivals.
   - Reader's suggestion: The doctor checks how well I see with each eye.
2. **blue** (Colours and Animals)
   - Sentence now: When the clouds go away, the sky is blue.
   - Reader's point: No other word fits; the fault is that the quiz repeats the card. The sentence holds the word card's own sentence whole ("The sky is blue.", found by script) and the card's meaning ("the colour of the sky"), so the blank can be filled from memory of the card, and in Meaning Match the sentence states the answer. A second blue question, "My mitten is blue like the sky.", also rests on the sky, so two of the three blue questions ask the same thing. The replacement uses the sea; "but" shuts out green, the only colour that could be argued for the sea, and red, yellow, happy and sad do not fit.
   - Reader's suggestion: Grass is green, but the sea is blue.
3. **door** (Around My Home)
   - Sentence now: I knock on the door and walk in.
   - Reader's point: Weak second answer, opened by the corrections, which cut "open it". Those words tied walking in to the thing knocked on. Without them, "I knock on the window and walk in." is correct English and something people do (knock on the window to say you are there, then walk in). Window is in the same lesson and is on screen in about one play in seven. Door is still the likelier answer. The replacement is the sentence before the corrections, which the second reader passed; it is 10 words, and nobody opens a window, table or book and walks in.
   - Reader's suggestion: I knock on the door, open it and walk in.

### What this changes in the notes above

- **ball** under "6. Still open" is closed. It was the one Kindergarten entry under "Faults still open" in the README. The three arguable points above are new and are open.
- The ball questions are now the tennis ball, bouncing a ball in the gym, and the soccer ball.
- Counts. 94 quiz sentences differ from `main` and 29 are as they were, as before. The count goes by place in the list: on `main` the gym sentence was the fourth ball sentence, and it is now the third.
- The average is 7.73 words (7.74 before this read, 7.08 on `main`) and the longest sentence is 10 words.
- Words that are hard to type from hearing ("6. Still open"): add gym.

### Checks for the final read

| Command | Result |
|---|---|
| `python validate_content.py` | OK: 8 file(s) valid. The other grades were being edited at the same time; for Kindergarten to Grade 3 alone it gives OK: 4 file(s) valid. |
| `python check_blanks.py` | Kindergarten: 86 of 123 to review first and 117 with rivals, both as before this read |
| the script that applied the change | replaces each sentence in place and stops unless the old sentence is found exactly once |
| a second script | compared with the file before this read, 1 quiz sentence differs and nothing else, and the line endings are as they were; each quiz sentence holds its word exactly once and none holds a figure; no sentence is used twice in the grade; the longest sentence is 10 words (limit 10); the average is 7.73, which is 0.65 above the 7.08 on `main` (allowed: 2) |

To see the length figures, run this from the project folder. It prints `123 7.73 10`:

```
python -c "import json;g=json.load(open('curriculum/grade_K.json',encoding='utf-8'));L=[len(s.split()) for u in g['units'] for w in u.get('words',[]) for s in w[2][1:]];print(len(L),round(sum(L)/len(L),2),max(L))"
```

Not done: `python test_game.py` was not run for this read, and nothing was played in the game.
