# Grade 3: Fill the Blank content pass

Grade 3 has 120 Fill the Blank questions (40 words, 3 quiz sentences each). As the lesson file stands now, 90 of them differ from the original on the branch `main` and 30 are as they were. This list has three parts, in the order the work was done: the first round below (80 changed), the [Second round](#second-round) (19 changed, 7 of them for the first time), and the [Corrections](#corrections) at the end, which rewrote 79 sentences to make them shorter and to fix the faults the second independent reader still reported. Where the parts disagree, Corrections is current: most of the 'New question' wording in the first two tables is no longer in the lesson file. A [Final read](#final-read) was added after Corrections; it changed 2 sentences, one of them an original, and where it disagrees with Corrections it is current.

## How the game makes these questions

The lesson file does not store options for Fill the Blank. `vocab_items` in `server.py` blanks the word out of one of its example sentences 2 to 4 (sentence 1 is the word card) and picks three wrong options at random from every other Grade 3 word of the same kind (16 verbs, 14 adjectives, 10 nouns), whatever lesson they are in. So the wrong options cannot be chosen per question in this file. The only fix available here is the sentence: each one below was rewritten so that none of the other same-kind Grade 3 words fits it. The answer, the word's meaning, its kind and the word card sentence are unchanged, and each word still has four sentences.

The same sentences are also shown in Meaning Match and read aloud in Spell It, so those steps show the new wording too.

## Changes

### Word Explorer: Part 1

| Answer | Old question | New question | Why |
|---|---|---|---|
| curious (adjective) | I felt _____ when I heard a strange tapping on my window. | I was so _____ about the strange tapping on my window that I got up to find out what it was. | 'I felt _____ when I heard a strange tapping' also fits timid and cautious. Getting up to find out is what a curious person does; a timid or cautious one would not. |
| curious (adjective) | The _____ raccoon peeked into our tent to see what was inside. | The raccoon was _____ about our tent, so it peeked in to see what was inside. | 'The _____ raccoon' takes almost any describing word (timid, cautious, enormous). Now the word explains why it peeked in; a cautious or timid raccoon would stay away. |
| enormous (adjective) | After the storm, there was an _____ puddle in the schoolyard. | After the storm, there was an _____ puddle that covered half the schoolyard. | 'shallow' fits a puddle by meaning and only 'an' ruled it out. 'Covered half the schoolyard' makes the sentence about size. |
| fragile (adjective) | The _____ old map tore when Ben unfolded it too fast. | The thin paper map was as _____ as a dry leaf, and it tore when Ben unfolded it too fast. | 'The _____ old map' also fits ancient and enormous. 'As _____ as a dry leaf' only works for something that breaks easily. |
| fragile (adjective) | We wrapped Grandma's _____ teacups in paper before the move. | Grandma's new teacups are _____, so we wrapped each one in soft paper to keep it from cracking. | 'Grandma's _____ teacups' also fits ancient, shallow and sturdy. 'New' rules out ancient, and wrapping them so they do not crack points to fragile. |
| cautious (adjective) | The _____ deer stepped slowly out of the forest. | Mom is _____ in the kitchen and always uses oven mitts so she does not get burned. | 'The _____ deer stepped slowly out of the forest' fits timid (the Part 2 word card is a timid deer) and exhausted. No deer sentence separates timid from cautious, so this one shows a person being careful to stay safe. |
| cautious (adjective) | Lena was _____ on the icy steps and held the railing. | To stay safe, Lena was _____ on the icy steps and held the railing. | timid (nervous) and exhausted also fit 'Lena was _____ on the icy steps'. 'To stay safe' ties the word to its meaning. |
| generous (adjective) | Noah was _____ and let his little sister use his new markers. | It was _____ of Noah to give half of his new markers to his little sister. | gentle (taught as 'soft and kind') also fits 'Noah was _____ and let his sister use his markers'. Giving half away is sharing, which is generous, not gentle. |
| generous (adjective) | The _____ family gave warm coats to the clothing drive. | Everyone called the family _____ because they gave warm coats to anyone who needed one. | 'The _____ family gave warm coats' also fits enormous, gentle and delighted. Now the giving is the reason for the word. |
| generous (adjective) | Thank you for the _____ slice of birthday cake! | Thank you for being so _____ and sharing your birthday cake with all of us! | 'the _____ slice of birthday cake' fits enormous just as well. The sentence is now about sharing, not size. |
| ancient (adjective) | The _____ oak tree in the park is hundreds of years old. | That oak tree is not just old, it is _____: it began to grow hundreds of years ago. | 'The _____ oak tree' also fits enormous and sturdy, which are true of an old oak. 'Not just old, it is _____' asks for the stronger word for old. |
| ancient (adjective) | Dinosaur bones are _____ clues about life long ago. | Dinosaur bones are _____, far older than any tree or building on Earth. | 'Dinosaur bones are _____ clues' also fits enormous and fragile. 'Far older than' leaves only a word about age. |
| ancient (adjective) | Our class read about the _____ pyramids in Egypt. | Because the pyramids in Egypt are _____, no one alive today saw them being built. | 'the _____ pyramids' also fits enormous, steep and sturdy, all true of pyramids. Only great age explains why no one alive saw them built. |
| vanish (verb) | The rabbit seemed to _____ into the tall grass. | One moment the rabbit was there, and the next it seemed to _____ into the tall grass. | 'seemed to _____ into the tall grass' also fits glance. 'One moment it was there, and the next' is about disappearing. |
| gather (verb) | Please _____ around the carpet for story time. | Please _____ close together on the carpet for story time. | '_____ around the carpet' also fits scatter (spread out). 'Close together' rules it out. |
| gather (verb) | Squirrels _____ nuts in the fall to eat in winter. | Squirrels _____ nuts from many trees into one hiding spot for the winter. | 'Squirrels _____ nuts in the fall' also fits discover, sort, protect and scatter. 'From many trees into one hiding spot' is bringing things together. |
| gather (verb) | Dark clouds began to _____ over the lake before the rain. | Dark clouds began to _____ over the lake and joined into one big grey blanket before the rain. | Clouds can scatter or vanish over a lake. Joining into one blanket is the opposite of both. |

### Word Explorer: Part 2

| Answer | Old question | New question | Why |
|---|---|---|---|
| delighted (adjective) | The team was _____ when they won the final game. | The team was _____ to win the final game, and nobody could stop smiling. | A team can be exhausted when it wins a final. 'Nobody could stop smiling' shows the feeling is happiness. |
| delighted (adjective) | Mrs. Park was _____ to see the flowers the class had planted. | Mrs. Park was _____ when she saw the flowers the class had planted, and she clapped her hands with joy. | '_____ to see the flowers' fits curious just as well. Clapping with joy after seeing them is delighted. |
| delighted (adjective) | The puppy looked _____ when I threw the ball. | The puppy looked _____ when I threw the ball, and its tail would not stop wagging. | 'The puppy looked _____ when I threw the ball' also fits curious, timid and cautious. A wagging tail shows a happy puppy. |
| exhausted (adjective) | The _____ puppy fell asleep in its bed. | The puppy was so _____ from playing all day that it fell asleep in its food bowl. | 'The _____ puppy fell asleep' takes any describing word (timid, gentle, curious). 'From playing all day' gives the reason it is tired. |
| exhausted (adjective) | The players felt _____ at the end of the long tournament. | The players felt so _____ at the end of the long tournament that they could hardly walk to the bus. | Players can feel delighted at the end of a tournament. 'Could hardly walk to the bus' shows they are tired. |
| gentle (adjective) | A _____ breeze moved the leaves on the trees. | A _____ breeze barely moved the leaves, and it was too soft to fly our kite. | 'A _____ breeze moved the leaves' fits swift. 'Barely moved' and 'too soft' rule out a fast wind. |
| gentle (adjective) | Grandma gave me a _____ hug goodbye at the airport. | Grandma gave me a hug that was soft and _____, not a tight squeeze. | 'a _____ hug goodbye' also fits swift (a quick hug) and generous. 'Not a tight squeeze' matches the taught meaning, soft and not rough. |
| swift (adjective) | The _____ river carried the leaf away in seconds. | The river was so _____ that it carried the leaf out of sight in seconds. | 'The _____ river' also fits shallow, enormous and gentle. Now the word is the reason the leaf was gone in seconds. |
| swift (adjective) | Priya made a _____ pass to her teammate, who scored. | Priya's pass was too _____ for the other team to stop, and her teammate scored. | 'a _____ pass' also fits gentle, generous and cautious. A pass that cannot be stopped in time is a fast one. |
| swift (adjective) | With one _____ jump, the cat caught the toy mouse. | As _____ as an arrow, the cat jumped and caught the toy mouse. | 'With one _____ jump' fits enormous and gentle. 'As _____ as an arrow' only works for speed. |
| timid (adjective) | On the first day of school, Leo felt _____ and stayed close to his dad. | On the first day of school, Leo felt _____ and hid behind his dad when the teacher said hello. | 'felt _____ and stayed close to his dad' also fits cautious. Hiding from a friendly hello is shyness, not care about safety. |
| timid (adjective) | The _____ puppy hid under the couch when the doorbell rang. | The puppy was too _____ to greet our friendly visitors, so it hid under the couch. | 'The _____ puppy hid under the couch' also fits cautious, gentle and enormous. 'Too _____ to greet friendly visitors' is about being shy. |
| timid (adjective) | Ava's voice was _____ at first, but it grew louder as she read. | Ava's voice was _____ and shaky at first, but it grew braver as she read to the class. | A voice that 'grew louder' could have been gentle at first. 'Shaky' and 'grew braver' point to nervous, not soft. |
| discover (verb) | Scientists work hard to _____ new kinds of insects. | Scientists dug for many years to _____ where the dinosaurs had laid their eggs. | 'to _____ new kinds of insects' also fits describe, compare, sort and protect. Digging for years is how something is found for the first time. |
| discover (verb) | Did you _____ who left the note on your desk? | I asked everyone in my class, but I could not _____ who had left the note on my desk. | 'Did you _____ who left the note' fits notice and recall just as well. Asking everyone is trying to find out, not to remember or to see. |
| protect (verb) | Mother geese _____ their goslings by hissing loudly. | Mother geese _____ their goslings from foxes by hissing loudly. | Geese could gather or scatter their goslings by hissing. 'From foxes' makes it about keeping them safe. |

### Nature and Our World

| Answer | Old question | New question | Why |
|---|---|---|---|
| steep (adjective) | Hold the railing on the _____ stairs. | The stairs to the attic are so _____ that climbing them feels like climbing a ladder. | 'Hold the railing on the _____ stairs' also fits ancient, fragile and enormous. 'Like climbing a ladder' is about how sharply they go up. |
| steep (adjective) | The mountain goat walked easily up the _____ rocks. | Our trail was flat at first, but then it became _____ and went almost straight up the mountain. | 'up the _____ rocks' also fits enormous, ancient and sturdy. The lesson teaches steep as the opposite of flat, and the sentence now uses that. |
| steep (adjective) | That sledding hill is too _____ for little kids. | That sledding hill is too _____ for little kids: the sleds go almost straight down. | 'too _____ for little kids' also fits enormous. 'Almost straight down' is about the slope. |
| sturdy (adjective) | The _____ table held all the food for the party. | The table is so _____ that it does not wobble, even when Dad stands on it. | 'The _____ table held all the food' fits enormous at least as well. Not wobbling under Dad's weight is about strength. |
| shallow (adjective) | The stream was _____, so we could see the stones on the bottom. | The stream was _____, so the water only came up to our ankles. | Seeing stones on the bottom also suits a gentle stream. Water up to the ankles can only mean not deep. |
| shallow (adjective) | Pour the paint into a _____ dish. | Pour the paint into a _____ dish, not a deep one, so your brush can reach it. | 'a _____ dish' also fits sturdy and fragile. The lesson teaches shallow as the opposite of deep, and the sentence now uses that. |
| shallow (adjective) | Ducks find food in the _____ water near the shore. | Ducks find food in the _____ water near the shore, where their beaks can reach the bottom. | 'the _____ water near the shore' could be gentle water. Beaks reaching the bottom means the water is not deep. |
| hibernate (verb) | Some frogs _____ in the mud at the bottom of a pond. | Some frogs _____ in the mud at the bottom of a pond all winter and wake up in spring. | Frogs can also gather or vanish in the mud. 'All winter and wake up in spring' is a winter sleep. |
| hibernate (verb) | Bears eat lots of food in the fall before they _____. | Bears eat lots of food in the fall because they do not eat while they _____ all winter. | 'before they _____' also fits vanish. Not eating all winter is the reason for the fall feast and only suits hibernate. |
| hibernate (verb) | My little brother says he wants to _____ under his blanket until summer! | My little brother says he wants to _____ like a bear under his blanket until summer! | 'wants to _____ under his blanket' fits vanish. 'Like a bear' points to the winter sleep. |
| scatter (verb) | We _____ the seeds on the soil and then water them. | We _____ the seeds all over the soil with a toss of the hand, and then we water them. | 'We _____ the seeds on the soil' also fits sprout, protect and sort. 'All over, with a toss of the hand' is spreading. |
| scatter (verb) | The pigeons _____ when a dog runs by. | When a dog runs at them, the pigeons _____ in all directions like leaves in the wind. | 'The pigeons _____ when a dog runs by' fits vanish, notice and gather. 'In all directions like leaves in the wind' is the second taught meaning of scatter. |
| scatter (verb) | Please don't _____ your toys all over the floor. | Please don't _____ your toys all over the floor. Keep them together in the toy box. | Toys can also be sorted all over the floor. 'Keep them together' is the opposite of scatter. |
| den (noun) | A mother bear sleeps in her _____ all winter. | A mother bear sleeps all winter in her _____, a cave in the side of a hill. | 'sleeps in her _____' fits burrow equally. A cave is not dug, so it cannot be a burrow (a hole or tunnel an animal digs). |
| den (noun) | We stayed far away from the coyote _____ on the hiking trail. | The coyote made its _____ in a hollow log, so it did not have to dig at all. | 'the coyote _____' fits burrow and prey. A home made without digging is a den, not a burrow. |
| den (noun) | The wolf pups played outside their _____ in the spring sun. | A rabbit digs a burrow, but a wolf's _____ can be a small cave between the rocks. | 'outside their _____' fits burrow. The sentence now sets the two words side by side, so the difference is the clue. |
| journey (noun) | In the story, the hero's _____ led her over three mountains. | In the story, the hero's _____ took a whole year and led her over three mountains. | A hero's clue or prey could also lead her over three mountains. Only a journey takes a whole year. |
| harvest (noun) | We celebrated the _____ with a big family dinner. | After all the corn was picked, we celebrated the _____ with a big family dinner. | 'We celebrated the _____' also fits journey. 'After all the corn was picked' is the harvest. |
| burrow (noun) | A groundhog dug a _____ at the edge of our backyard. | A groundhog dug a _____ with two long tunnels under our backyard. | 'dug a _____' also fits den. Tunnels under the ground match the taught meaning of burrow. |
| burrow (noun) | The baby foxes stayed safe and warm in the _____. | A bear's den can be a cave, but a rabbit's _____ is always a tunnel dug in the ground. | 'safe and warm in the _____' fits den (the den word card is about foxes too). The sentence now sets the two words side by side. |
| burrow (noun) | We found the entrance to a chipmunk _____ by an old log. | The chipmunk dug and dug until its _____ was a tunnel as long as our car. | 'a chipmunk _____' also fits den. A tunnel made by digging is a burrow. |

### Thinking and Reading Words

| Answer | Old question | New question | Why |
|---|---|---|---|
| compare (verb) | At the store, Dad likes to _____ prices before he buys. | At the store, Dad likes to _____ the prices of two brands to see which one costs less. | '_____ prices before he buys' also fits notice and recall. Two brands and 'which one costs less' make it a comparison. |
| compare (verb) | Stand back to back so we can _____ who is taller. | Stand back to back so we can _____ your height with your brother's. | 'so we can _____ who is taller' fits measure, notice and discover. '_____ your height with your brother's' only fits compare. |
| compare (verb) | In science, we _____ how fast ice melts in the sun and in the shade. | In science, we _____ ice in the sun with ice in the shade to see which melts faster. | 'we _____ how fast ice melts' fits measure, notice, explain and describe. Setting one thing beside another 'to see which' is comparing. |
| describe (verb) | The lost-and-found helper asked Mia to _____ her backpack. | Mia had to _____ her lost backpack to the helper, so she told him its colour, its size and its shape. | 'asked Mia to _____ her backpack' also fits sort, protect and recall. Telling its colour, size and shape is the taught meaning of describe. |
| describe (verb) | It is hard to _____ how happy I felt when our team won. | In your story, _____ the dragon so the reader can picture its scales, its wings and its tail. | '_____ how happy I felt' fits explain, recall and measure. Helping a reader picture something is describing; the lesson separates it from explain (how or why). |
| explain (verb) | My big sister helped _____ the rules of the board game. | My big sister had to _____ to me why I lost a turn in the board game. | 'helped _____ the rules' also fits describe and recall. The lesson teaches explain as telling how or why, and the sentence now asks why. |
| explain (verb) | Omar had to _____ why his boots were full of mud. | Omar had to _____ to his mom why his boots were full of mud. | 'had to _____ why' also fits discover and recall. Adding 'to his mom' makes it telling someone, which only explain does. |
| explain (verb) | The park ranger will _____ how beavers build their dams. | The park ranger will _____ to our class why beavers build dams. | 'will _____ how beavers build their dams' fits describe and discover. Telling a class why is explaining. |
| notice (verb) | I _____ that the days get shorter in the fall. | I was reading so hard that I did not _____ the bell ringing for recess. | 'I _____ that the days get shorter' fits recall, discover and explain. Missing a bell while busy is about not becoming aware of it. |
| notice (verb) | Grandpa did not _____ that his glasses were on his head. | Mom got her hair cut short, but Dad walked in and did not even _____ her new haircut. | 'did not _____ that his glasses were on his head' fits recall and discover. A haircut is seen or missed, not found or remembered. |
| notice (verb) | Good readers _____ clues about how a character feels. | Did you _____ Ms. Lee wink at us when she said there would be a surprise? | 'Good readers _____ clues' fits gather, discover, sort and explain. Catching a quick wink is seeing something others might miss. |
| solve (verb) | Can you _____ this riddle before lunch? | I am stuck on this tricky riddle. Can you _____ it and find the answer before lunch? | 'Can you _____ this riddle' also fits explain and recall. 'Find the answer' is the taught meaning of solve. |
| solve (verb) | The friends talked calmly to _____ their argument. | The friends both wanted the swing, so they talked calmly to _____ the problem by taking turns. | 'to _____ their argument' also fits explain and describe. Taking turns is an answer to the problem. |
| solve (verb) | Detectives in stories look for clues to _____ a mystery. | Detectives in stories follow clues to _____ a mystery and find out who did it. | Clues can also explain a mystery. 'And find out who did it' is finding the answer. |
| measure (verb) | We _____ the flour carefully when we bake bread. | We use a cup to _____ the flour so the bread gets just the right amount. | 'We _____ the flour carefully' also fits scatter and sort. A cup and 'the right amount' are about finding out how much. |
| measure (verb) | The nurse will _____ how tall you are. | The nurse will _____ your height in centimetres and write the number on your chart. | 'will _____ how tall you are' fits notice, discover and describe. Centimetres and a number written down are measuring. |
| measure (verb) | Our class used a rain gauge to _____ how much rain fell. | We used a metre stick to _____ the snowbank, and it was 80 centimetres deep. | 'to _____ how much rain fell' fits discover, notice and explain, and a rain gauge also gathers rain. A metre stick and a result in centimetres leave only measure. |
| recall (verb) | I _____ that it snowed on my last birthday. | I can still _____ that it snowed on my last birthday, even though it was a year ago. | 'I _____ that it snowed' also fits notice and explain. 'Still' and 'a year ago' make it about memory. |
| recall (verb) | Grandma likes to _____ stories about growing up on the farm. | Grandma closed her eyes and tried to _____ the name of the horse she rode as a girl. | 'likes to _____ stories' also fits describe, gather and compare. Trying to bring back a name from long ago is remembering. |
| recall (verb) | Try to _____ where you last saw your mittens. | Think back to this morning and try to _____ where you last saw your mittens. | 'Try to _____ where you last saw your mittens' also fits explain and describe. 'Think back' points to memory. |
| clue (noun) | Our teacher gave us a _____ to help us guess the riddle. | The detective found a _____ beside the door: a button from a red coat. | 'gave us a _____ to help us guess' also fits fact. A button left at a door is a thing that helps solve a mystery, not a fact or a reason. |
| clue (noun) | Good readers use every _____ in a story to figure out how a character feels. | A slammed door in a story is not proof, but it is a _____ that the character may be angry. | 'use every _____ in a story' also fits fact. 'Not proof, but' separates a clue from a fact, which the lesson says can be proved. |
| clue (noun) | The last _____ in the treasure hunt led us to the old maple tree. | The last _____ in the treasure hunt was a note that said, 'Look under the old maple tree.' | 'The last _____ led us to the old maple tree' also fits journey. A note cannot be a journey. |
| reason (noun) | Give a _____ for your answer. | Give a _____ for your answer. Start your sentence with the word 'because'. | 'Give a _____ for your answer' also fits fact and clue. A sentence that starts with 'because' gives a reason. |
| fact (noun) | Our teacher asked us to find one _____ about owls. | Our teacher asked us to find one _____ about owls that we could check in a book. | 'find one _____ about owls' also fits opinion and clue. The lesson teaches that a fact can be checked and an opinion cannot. |
| opinion (noun) | Everyone on the team had a different _____ about the new jerseys. | Everyone on the team had a different _____ about the new jerseys: some loved them and some did not. | 'a different _____ about the new jerseys' could be a fact or a clue. Loving them or not is what people think and feel. |

## For the owner

- Closest calls, where two Grade 3 words are near in meaning and only the context separates them: den and burrow, timid and cautious, notice and discover, generous and gentle, describe and explain. They are worth a second read.
- Left as they were because the grammar already decides them: `glance` (only it takes 'at'), `sort` ('into' groups), 'an _____ stack of pancakes' and 'An _____ cannot be proved true' ('an' rules out the rivals).
- `check_blanks.py` counts rivals inside one lesson, but the game draws wrong options from the whole grade, and it judges a sentence by its length, not its meaning. Its Grade 3 count is therefore not a measure of this pass.
- Any word added to Grade 3 later joins the pool of wrong options, so the sentences of the same kind need a re-read.

## Second round

An independent reader went through the Fill the Blank questions after the first pass and listed 16 faults: 15 about questions and one aside about a word card. Each was judged on its own. All 16 were accepted, fault 16 only in part. 19 quiz sentences and 1 word card sentence were changed. The rules are those of the first round: the wrong options are still drawn at random by the game from the other Grade 3 words of the same kind, so only the sentence can be fixed; the keyed word, its meaning, its kind, the number of sentences and their order are untouched. The one exception is the word card for `glance` (fault 16).

| Fault | Answer | Old question | New question | Decision |
|---|---|---|---|---|
| 1 | burrow (noun) | A groundhog dug a _____ with two long tunnels under our backyard. | The groundhog's den is a _____: two long tunnels that it dug under our backyard. | Reader right. By the lesson's own meanings a burrow is also a den, so 'dug a den' fits any sentence about one animal's home. The sentence now names the den and asks what kind it is: 'the den is a den' says nothing, and tunnels that were dug are the taught meaning of burrow. |
| 2 | timid (adjective) | The puppy was too _____ to greet our friendly visitors, so it hid under the couch. | Sam scraped his knee, but he was too _____ to tell his kind teacher, so he asked his best friend to tell her for him. | Reader right. For an animal, shy and careful to stay safe look the same, so the puppy went. Telling a kind teacher about a scraped knee is the careful thing to do, so 'too cautious to tell' works against itself. He can still ask his friend, so he is not exhausted. |
| 3 | curious (adjective) | The raccoon was _____ about our tent, so it peeked in to see what was inside. | The raccoon was _____ about what was inside our tent, so it walked right in to look. | Reader right: 'peeked' suggests care. A cautious or timid raccoon does not walk right in, and 'about what was inside' is wanting to know. |
| 4 | discover (verb) | Keep reading to _____ how the story ends. | Please do not tell me how the story ends. I want to keep reading and _____ it for myself. | Reader right: too few clues. 'Do not tell me' means the ending is not known yet, so it cannot be recalled. 'For myself' rules out describe and explain, which are telling someone else. Notice is not something a person keeps reading in order to do. |
| 5 | timid (adjective) | On the first day of school, Leo felt _____ and hid behind his dad when the teacher said hello. | On the first day of school, Leo felt so _____ that his cheeks went red and he stared at his shoes when the teacher asked his name. | Reader right: hiding behind Dad can be defended as being careful. Red cheeks and staring at his shoes are signs of shyness, and being careful does not cause them. |
| 6 | timid (adjective) | Ava's voice was _____ and shaky at first, but it grew braver as she read to the class. | Ava is not cautious at all and climbs every tree, but she is _____ in front of people, and her voice shakes when she reads to the class. | Reader right: a voice can be gentle, cautious or fragile. The blank now describes Ava, not her voice, and the sentence says outright that she is not cautious. The two close words are set side by side, as den and burrow were in the first round. |
| 7 | sort (verb) | Mom asked me to _____ the clean socks into pairs. | The clean socks were all in one big pile, so Mom asked me to _____ them: white socks here, striped socks there. | Reader right: 'gather the socks into pairs' is sensible English. The socks are now in one pile already, and the job is to split them by kind into different places, which is the opposite of gather. |
| 7 | sort (verb) | In science, we _____ animals into groups, like birds and mammals. | In science, we first gather pictures of animals, and then we _____ the pictures into groups, like birds and mammals. | The sibling question the reader named. 'First we gather ... and then we _____' rules gather out, and 'into groups' is the taught meaning of sort. |
| 8 | compare (verb) | Stand back to back so we can _____ your height with your brother's. | We do not need to measure you. Stand back to back so we can _____ your height with your brother's. | Reader right: only the word 'with' ruled measure out, and the measure questions in the same lesson are about height too. The sentence now says that no measuring is needed. |
| 9 | burrow (noun) | The chipmunk dug and dug until its _____ was a tunnel as long as our car. | A den that an animal digs for itself is called a _____. The chipmunk dug one as long as our car. | Reader right: the chipmunk's hidden home is a den too. 'A den that an animal digs is called a den' says nothing, so only burrow fits, and the sentence teaches how the two words differ. |
| not listed | burrow (noun) | A bear's den can be a cave, but a rabbit's _____ is always a tunnel dug in the ground. | A bear's den can be a cave, but a _____ is always a tunnel dug in the ground. | Not on the reader's list, changed for the same reason as 1 and 9: 'a rabbit's den is always a tunnel dug in the ground' is a sensible sentence. Without 'a rabbit's', den contradicts the first half, which says a den can be a cave. |
| 10 | sturdy (adjective) | A _____ branch held up the tire swing. | The branch looked thin, but it was _____ enough to hold up the tire swing and two kids. | Reader right: only 'A' ruled out enormous and ancient. 'Looked thin, but' now rules out enormous by meaning, and 'enough to hold up' is about strength. |
| 11 | cautious (adjective) | Ahmed is _____ with his money and saves most of his allowance. | Ahmed is not afraid on his bike, but he is _____: he always wears a helmet and looks both ways at every corner. | Reader right: careful with money is not the taught meaning ('careful to stay safe'), which is also the explanation shown after the answer, and 'generous with his money' was invited. A helmet and looking both ways are about staying safe. 'Not afraid, but' keeps timid out. |
| 12 | notice (verb) | I was reading so hard that I did not _____ the bell ringing for recess. | The recess bell was ringing loudly, but I was so busy reading that I did not _____ it at all. | Reader right: 'reading so hard' is not natural English. The bell is ringing now, so it cannot be recalled. |
| 13 | delighted (adjective) | The puppy looked _____ when I threw the ball, and its tail would not stop wagging. | When I came home from school, the puppy was so _____ that it ran in happy circles, and its tail would not stop wagging. | Reader right, though the rival was weak: a puppy can look curious when a ball is thrown. 'So _____ that it ran in happy circles' makes the feeling the cause, and curiosity does not cause that. |
| 14 | scatter (verb) | When a dog runs at them, the pigeons _____ in all directions like leaves in the wind. | When a dog runs at them, the pigeons _____ in all directions like leaves in the wind and land on roofs all around the park. | Reader right, though the rival was weak. Pigeons that land on roofs all around the park can still be seen, so they have not vanished. 'Like leaves in the wind' stays because it keeps glance out ('glance in all directions'). |
| 15 | enormous (adjective) | After the storm, there was an _____ puddle that covered half the schoolyard. | After the storm, the puddle was so _____ that it covered half the schoolyard. | Reader right: 'an' ruled out 11 of the 13 other describing words. The article is gone. 'So _____ that it covered half the schoolyard' leaves only size: being shallow does not make a puddle cover a schoolyard. |
| 15 | enormous (adjective) | Dad made an _____ stack of pancakes for the whole family. | Our snowman was _____, so we needed a ladder to put on its hat. | Reader right, same giveaway. The pancakes went because, once 'an' is gone, 'a generous stack of pancakes' is ordinary English for a big helping. Needing a ladder is about size and nothing else. |
| 15 | opinion (noun) | An _____ cannot be proved true, but you can give reasons for it. | It is my _____, not a fact, that hockey is the best sport. I cannot prove it, but I can give reasons for it. | Reader right: 'An' gave the answer away every time. 'My' can go before any of the ten nouns, so the lesson's own point now decides it: an opinion cannot be proved, and a fact can. |
| 16 | glance (verb), word card | Take a quick glance at the clock. | Glance at the clock to check the time. | Reader right: the card used glance as a noun under a verb meaning ('to look at something quickly'). It is now a verb, as in the three quiz sentences. This is the only word card changed in either round. |

### Where the reader was not followed

- Fault 16, second half. The reader notes that the word 'at' alone settles all three `glance` questions, because no other Grade 3 verb takes it. That is true, and they were left as they are. No second answer fits, and unlike 'a' and 'an' in fault 15, 'at' is part of how the word itself is used: a natural sentence with glance nearly always has it, and knowing that it is 'glance at' is part of knowing the word.

### What this changes in the notes above

- Counts. Of the 19 quiz sentences changed in this round, 12 had already been changed in the first round and 7 had not. Over the two rounds, 87 of the 120 questions have changed and 33 are as they were. Where a sentence appears in both tables, this table has the wording that is in the lesson file.
- 'Left as they were because the grammar already decides them' (For the owner) now holds only for `glance` and for 'We sort our garbage into recycling, compost and trash.' The two 'an' questions and the other two `sort` questions were rewritten in this round.
- timid and cautious are now handled the way den and burrow are: one timid sentence says outright that Ava is not cautious, and the new cautious sentence says that Ahmed is not afraid.

### Still open

- den and burrow. By the lesson's meanings every burrow is also a den, so no sentence about one animal's home can rule den out by sense. Each of the three burrow questions now names a den in the sentence and asks for the word that is left, so the three are alike in shape. The same overlap shows in Meaning Match, where the meaning of den can be offered as a wrong option for burrow and is true of a burrow. Sentences cannot fix that step. It would take a change to the meaning of one of the two words, or to how `server.py` draws the wrong options.
- timid and cautious, notice and discover, sort and gather are still separated by sense, not by grammar. They are worth a second read by a person.
- The new sentences are longer than the old ones: the longest are 28 and 27 words (two of the timid questions), and five more have 23 to 25 words. They are also read aloud in Spell It.
- Only the questions on the reader's list, and the one burrow sibling, were reviewed in this round. The other questions were not reviewed again.

### Checks for this round

- The changes were applied by a script that replaces each old sentence in place and stops unless it is found exactly once, the new one holds the keyed word exactly once, every word still has four different sentences, and nothing else in the file differs.
- `python validate_content.py`: OK, 8 files valid.
- `python check_blanks.py`: Grade 3 has 1 of 120 questions to review first ('Glance at your work before you hand it in.', unchanged) and 114 with rivals. As said above, this script judges by sentence length, not meaning.

## Corrections

A third pass, made after the summary in [README.md](README.md) named three problems with the first two rounds: they changed things outside the quiz sentences, their sentences were much longer than the originals, and the second independent reader still found questions where a second option could be defended. Like the rounds above, this pass was done by an AI editor (Claude) working from written instructions. No teacher has reviewed it, and the questions were not played in the running game. "Original" below means the lesson file on the branch `main`. "Before" means the file as the second round left it.

Where this section disagrees with anything above it, this section is current.

### Restored

- **The word card for `glance`** is back to the original, 'Take a quick glance at the clock.' The second round had changed it to 'Glance at the clock to check the time.' (fault 16). A word card is not a quiz sentence, and the original is not wrong: it is correct English and it shows what the word means. It does use glance as a naming word under a meaning written for a doing word ('to look at something quickly'), which is what the first reader pointed out. Whether that matters is for the owner to decide. The second round's sentence is the ready fix if it is wanted.
- Nothing else needed restoring. A script compared everything in the lesson file except the 120 quiz sentences with the original: the 40 words, their meanings, their kinds, the 40 word cards and every other unit are identical.

### Sentence length

Words in a quiz sentence, counted as the README counts them (split on spaces):

| | Average | Longest | Sentences over 15 words |
|---|---|---|---|
| Original | 10.40 | 15 | 0 |
| Before this pass | 15.43 | 28 | 59 |
| Now | 11.97 | 14 | 0 |

Both limits set for this pass hold. No sentence is longer than the original longest (15), and the average is within two words of the original average (it is 1.57 above it). 79 quiz sentences were changed: 78 became shorter, and one original sentence became one word longer to fix a reader's fault (`exhausted`, 12 to 13).

The wrong options are still drawn by the game, so they could not be chosen here, and the sentence is still the only thing that can rule a second answer out. The first two rounds made room for the clue by adding a clause. Here the clue is carried by the shape of the sentence: 'so _____ that', 'too _____ to', 'as _____ as', 'brave but _____', a result after 'so' or 'because', or the near word named in the sentence (den beside burrow, explain beside solve, fact beside opinion).

Ten sentences written in the first two rounds were short enough already and were left as they were:

- `enormous`: Our snowman was _____, so we needed a ladder to put on its hat. (14)
- `cautious`: To stay safe, Lena was _____ on the icy steps and held the railing. (14)
- `gather`: Please _____ close together on the carpet for story time. (10)
- `ancient`: Dinosaur bones are _____, far older than any tree or building on Earth. (13)
- `swift`: As _____ as an arrow, the cat jumped and caught the toy mouse. (13)
- `protect`: Mother geese _____ their goslings from foxes by hissing loudly. (10)
- `explain`: Omar had to _____ to his mom why his boots were full of mud. (14)
- `explain`: The park ranger will _____ to our class why beavers build dams. (12)
- `clue`: The detective found a _____ beside the door: a button from a red coat. (14)
- `shallow`: The stream was _____, so the water only came up to our ankles. (13)

### What the second reader still reported

The README lists 13 points for Grade 3. Nine are fixed and four are left. None of the four that are left is about a second answer.

| Reader's point | Answer | Result |
|---|---|---|
| solve also fits (moderate) | discover | Fixed. 'Do not tell me! I want to keep reading and _____ the ending myself.' The blank has 'the ending' as its object, as the reader suggested. |
| delighted also fits (moderate) | exhausted | Fixed. 'I was too _____ after my swimming lesson to stay awake for supper.' This was an original sentence that neither round had touched. |
| reason also fits (moderate to weak) | clue | Fixed. 'The story never says Mia is sad, but her tears are a _____.' Tears are not a reason for being sad. |
| describe and explain also fit (weak) | recall | Fixed with the reader's own wording: 'Can you _____ where you last saw your mittens, or have you forgotten?' |
| explain also fits (weak) | solve | Fixed. 'The detective will _____ the mystery and then explain how she did it.' The sentence uses explain for the telling, so the blank is the finding out. |
| notice and discover also fit (weak) | describe | Fixed. 'Use your words to _____ this apple: how does it look, smell and taste?' An original sentence. It also no longer says five senses and names three. |
| swift also fits (weak) | steep | Fixed. 'That hill is too _____ for sledding because it drops almost straight down.' The clue describes the hill, not the sleds, as the reader suggested. |
| cautious also fits (weak) | curious | Fixed. 'I was too _____ about the tapping at my window to feel scared.' |
| Fact: squirrels do not put nuts in one hiding spot | gather | Fixed. 'We _____ acorns from all over the yard into one pail.' |
| The meaning shown does not match: a snowman melts slowly, and gather is used as 'come together' (3 sentences) | vanish, gather | Left. The snowman sentence is an original, and the 'come together' sense of gather is in the two original sentences too ('Please gather around the carpet for story time.' and 'Dark clouds began to gather over the lake before the rain.'). The pass did not bring it in. A fix means either dropping those scenes or widening the two meanings on the word cards, and meanings were outside this pass. |
| The blank is the first word, so the options show without a capital (2 sentences) | glance, sturdy | Left. Both are original sentences that no round touched. The remark that 'Glance at your work before you hand it in.' tells a child a quick look is enough also stands. |
| All three sentences have the frame '_____ to [someone] why', and none shows 'how' | explain | Left. One of the three was shortened and keeps the frame. 'How' was tried and dropped: 'describe how beavers build dams' is good English, so a 'how' sentence lets describe in. |
| 'trash' leans American | sort | Left. An original sentence that no round touched. The reader's wording is ready if it is wanted: 'We _____ our waste into recycling, compost and garbage.' |

### Every sentence changed in this pass

"Before" is the wording the second round left. '(original sentence)' marks the two that neither round had changed. "Words" is the length before and now.

#### Word Explorer: Part 1

| Answer | Before | Now | Words | Why |
|---|---|---|---|---|
| curious (adjective) | I was so _____ about the strange tapping on my window that I got up to find out what it was. | I was too _____ about the tapping at my window to feel scared. | 21 to 13 | Reader fault (cautious). 'Too _____ to feel scared' shuts out cautious and timid, which the old ending did not. |
| curious (adjective) | The raccoon was _____ about what was inside our tent, so it walked right in to look. | The raccoon was _____ about our tent and walked right in to look. | 17 to 13 | Shorter. 'Walked right in' still keeps cautious and timid out. |
| enormous (adjective) | After the storm, the puddle was so _____ that it covered half the schoolyard. | The puddle was so _____ that it covered half the schoolyard. | 14 to 11 | Shorter: the opening phrase was not a clue. |
| fragile (adjective) | The thin paper map was as _____ as a dry leaf, and it tore when Ben unfolded it too fast. | The map was as _____ as a dry leaf and tore easily. | 20 to 12 | Shorter. 'As _____ as a dry leaf' still shuts out ancient and enormous. |
| fragile (adjective) | Grandma's new teacups are _____, so we wrapped each one in soft paper to keep it from cracking. | Grandma's new teacups are _____, so we wrapped each one in soft paper. | 18 to 13 | Shorter. 'New' still keeps ancient out; the wrapping is the clue. |
| cautious (adjective) | Mom is _____ in the kitchen and always uses oven mitts so she does not get burned. | Mom is _____ in the kitchen, so she always uses oven mitts. | 17 to 12 | Shorter. 'So' makes the oven mitts the result of the word, which keeps swift and gentle out. |
| cautious (adjective) | Ahmed is not afraid on his bike, but he is _____: he always wears a helmet and looks both ways at every corner. | Ahmed is brave but _____, so he looks both ways before he crosses. | 23 to 13 | Was 23 words. 'Brave but' keeps timid out, as 'not afraid' did, and looking both ways is care about safety. |
| generous (adjective) | It was _____ of Noah to give half of his new markers to his little sister. | It was _____ of Noah to give his sister half of his markers. | 16 to 13 | Shorter, same frame. |
| generous (adjective) | Everyone called the family _____ because they gave warm coats to anyone who needed one. | People call that family _____ because they give away warm coats. | 15 to 11 | Shorter. The giving is still the reason for the word. |
| generous (adjective) | Thank you for being so _____ and sharing your birthday cake with all of us! | You shared your birthday cake with us. How _____ of you! | 15 to 11 | Shorter. 'Thank you for being so gentle' could be defended; 'how _____ of you' after sharing cannot. |
| vanish (verb) | One moment the rabbit was there, and the next it seemed to _____ into the tall grass. | The rabbit ran so fast that it seemed to _____ into the tall grass. | 17 to 14 | Shorter. A rabbit running fast does not 'glance into' the grass. |
| gather (verb) | Squirrels _____ nuts from many trees into one hiding spot for the winter. | We _____ acorns from all over the yard into one pail. | 13 to 11 | Reader fault (fact): squirrels here bury each nut in a different spot. Children with one pail are true, and 'into one pail' keeps scatter and sort out. |
| gather (verb) | Dark clouds began to _____ over the lake and joined into one big grey blanket before the rain. | Dark clouds began to _____ into one big grey blanket over the lake. | 18 to 13 | Shorter. 'Into one big grey blanket' still keeps scatter and vanish out. |
| ancient (adjective) | That oak tree is not just old, it is _____: it began to grow hundreds of years ago. | We call that oak tree _____ because it is hundreds of years old. | 18 to 13 | Shorter. Its age is given as the reason for the word, so enormous and sturdy do not fit. |
| ancient (adjective) | Because the pyramids in Egypt are _____, no one alive today saw them being built. | Because the pyramids are _____, no one alive saw them being built. | 15 to 12 | Shorter, same clue. |

#### Word Explorer: Part 2

| Answer | Before | Now | Words | Why |
|---|---|---|---|---|
| delighted (adjective) | The team was _____ to win the final game, and nobody could stop smiling. | The team was so _____ to win that nobody could stop smiling. | 14 to 12 | Shorter. Smiling still keeps exhausted out. |
| delighted (adjective) | Mrs. Park was _____ when she saw the flowers the class had planted, and she clapped her hands with joy. | Mrs. Park was so _____ with our flowers that she clapped for joy. | 20 to 13 | Shorter, same clue. |
| delighted (adjective) | When I came home from school, the puppy was so _____ that it ran in happy circles, and its tail would not stop wagging. | My puppy was so _____ to see me that it ran in circles. | 24 to 13 | Shorter, same clue. |
| exhausted (adjective) | The puppy was so _____ from playing all day that it fell asleep in its food bowl. | The puppy was so _____ that it fell asleep in its food bowl. | 17 to 13 | Shorter, same clue. |
| exhausted (adjective) | I was _____ after my swimming lesson and went to bed early. (original sentence) | I was too _____ after my swimming lesson to stay awake for supper. | 12 to 13 | Reader fault (delighted). This was the original sentence, 'and went to bed early', which delighted fits. 'Too _____ to stay awake' fits only a tired child. |
| exhausted (adjective) | The players felt so _____ at the end of the long tournament that they could hardly walk to the bus. | After the long tournament, the players were so _____ that they could hardly walk. | 20 to 14 | Shorter, same clue. |
| discover (verb) | Scientists dug for many years to _____ where the dinosaurs had laid their eggs. | Scientists dug for years to _____ where dinosaurs laid their eggs. | 14 to 11 | Shorter, same clue. |
| discover (verb) | I asked everyone in my class, but I could not _____ who had left the note on my desk. | I asked everyone, but I could not _____ who left the note. | 19 to 12 | Shorter, same clue. |
| discover (verb) | Please do not tell me how the story ends. I want to keep reading and _____ it for myself. | Do not tell me! I want to keep reading and _____ the ending myself. | 19 to 14 | Reader fault (solve). The blank now has 'the ending' as its object, as the reader suggested: an ending is found out, not solved. |
| gentle (adjective) | A _____ breeze barely moved the leaves, and it was too soft to fly our kite. | A _____ breeze barely moved the leaves on the trees. | 16 to 10 | Shorter: the original sentence with one word added. 'Barely' keeps swift out. |
| gentle (adjective) | Grandma gave me a hug that was soft and _____, not a tight squeeze. | Grandma's hug was soft and _____, not a tight squeeze. | 14 to 10 | Shorter, same clue. |
| swift (adjective) | The river was so _____ that it carried the leaf out of sight in seconds. | The river was so _____ that it carried the leaf away in seconds. | 15 to 13 | Shorter, same clue. |
| swift (adjective) | Priya's pass was too _____ for the other team to stop, and her teammate scored. | Priya's pass was too _____ for the other team to stop. | 15 to 11 | Shorter, same clue. |
| timid (adjective) | On the first day of school, Leo felt so _____ that his cheeks went red and he stared at his shoes when the teacher asked his name. | Leo blushed and felt too _____ to say hello to his new teacher. | 27 to 13 | Was 27 words. Blushing is shyness, not care about safety and not tiredness. |
| timid (adjective) | Sam scraped his knee, but he was too _____ to tell his kind teacher, so he asked his best friend to tell her for him. | Sam knew the answer but felt too _____ to speak up in class. | 25 to 13 | Was 25 words. He knows the answer, so nothing calls for care; speaking up in class is what a shy child finds hard. |
| timid (adjective) | Ava is not cautious at all and climbs every tree, but she is _____ in front of people, and her voice shakes when she reads to the class. | Ava's voice shook because she felt _____ reading to the whole class. | 28 to 12 | Was 28 words. The blank still describes Ava, not her voice, and a shaking voice in front of the class is nervousness. |

#### Thinking and Reading Words

| Answer | Before | Now | Words | Why |
|---|---|---|---|---|
| compare (verb) | At the store, Dad likes to _____ the prices of two brands to see which one costs less. | Dad likes to _____ two brands to see which costs less. | 18 to 11 | Shorter, same clue. |
| compare (verb) | We do not need to measure you. Stand back to back so we can _____ your height with your brother's. | Put the ruler away. Stand back to back to _____ your heights. | 20 to 12 | Shorter. 'Put the ruler away' keeps measure out, as 'We do not need to measure you' did. |
| compare (verb) | In science, we _____ ice in the sun with ice in the shade to see which melts faster. | In science, we _____ ice in the sun with ice in the shade. | 18 to 13 | Shorter. Setting one thing 'with' another is still only compare. |
| describe (verb) | Use your five senses to _____ the apple: how does it look, smell and taste? (original sentence) | Use your words to _____ this apple: how does it look, smell and taste? | 15 to 14 | Reader fault (notice, discover). This was the original sentence, 'Use your five senses', which is about taking things in. 'Use your words' is about telling. It also no longer says five senses and names three. |
| describe (verb) | Mia had to _____ her lost backpack to the helper, so she told him its colour, its size and its shape. | Mia used the words blue, small and striped to _____ her lost backpack. | 21 to 13 | Shorter. Using words for what it is like is describing; recall and explain do not fit. |
| describe (verb) | In your story, _____ the dragon so the reader can picture its scales, its wings and its tail. | In your story, _____ the dragon so the reader can picture it. | 18 to 12 | Shorter, same clue. |
| explain (verb) | My big sister had to _____ to me why I lost a turn in the board game. | My sister had to _____ to me why I lost a turn. | 17 to 12 | Shorter, same frame. |
| notice (verb) | The recess bell was ringing loudly, but I was so busy reading that I did not _____ it at all. | I was so busy reading that I did not _____ the bell ring. | 20 to 13 | Shorter. 'Notice the bell ring' cannot be recall or discover. |
| notice (verb) | Mom got her hair cut short, but Dad walked in and did not even _____ her new haircut. | Dad walked past Mom and did not even _____ her new haircut. | 18 to 12 | Shorter, same clue. |
| notice (verb) | Did you _____ Ms. Lee wink at us when she said there would be a surprise? | Did you _____ our teacher wink at us just now? | 16 to 10 | Shorter. 'Just now' keeps recall out. |
| solve (verb) | I am stuck on this tricky riddle. Can you _____ it and find the answer before lunch? | Our team was the first to _____ the riddle and shout out the answer. | 17 to 14 | Shorter. 'I am stuck. Can you explain it?' was natural English; a race to the answer is only solve. |
| solve (verb) | The friends both wanted the swing, so they talked calmly to _____ the problem by taking turns. | Both friends wanted the swing. Taking turns helped them _____ the problem. | 17 to 12 | Shorter, same clue. |
| solve (verb) | Detectives in stories follow clues to _____ a mystery and find out who did it. | The detective will _____ the mystery and then explain how she did it. | 15 to 13 | Reader fault (explain). The sentence now uses explain itself for the telling afterwards, so the blank can only be the finding out. |
| measure (verb) | We use a cup to _____ the flour so the bread gets just the right amount. | We use a cup to _____ the right amount of flour. | 16 to 11 | Shorter, same clue. |
| measure (verb) | The nurse will _____ your height in centimetres and write the number on your chart. | The nurse will _____ your height in centimetres and write it down. | 15 to 12 | Shorter, same clue. |
| measure (verb) | We used a metre stick to _____ the snowbank, and it was 80 centimetres deep. | We used a metre stick to _____ the snowbank. It was one metre deep. | 15 to 14 | Still gives a result, which is what shows measuring. The figure '80' is gone: the dictation check counted 'eighty' as a missed word. |
| sort (verb) | The clean socks were all in one big pile, so Mom asked me to _____ them: white socks here, striped socks there. | The socks were in one pile until I could _____ them into pairs. | 22 to 13 | Was 22 words. The socks start in one pile, so gather does not fit. |
| sort (verb) | In science, we first gather pictures of animals, and then we _____ the pictures into groups, like birds and mammals. | The animal cards are mixed up. Please _____ them into birds and mammals. | 20 to 13 | Was 20 words. 'Mixed up' is the clue, in place of the gather clause. |
| recall (verb) | I can still _____ that it snowed on my last birthday, even though it was a year ago. | It was a year ago, but I still _____ my snowy birthday. | 18 to 12 | Shorter, same clue. |
| recall (verb) | Grandma closed her eyes and tried to _____ the name of the horse she rode as a girl. | Grandma closed her eyes and tried to _____ the name of her first horse. | 18 to 14 | Shorter, same clue. |
| recall (verb) | Think back to this morning and try to _____ where you last saw your mittens. | Can you _____ where you last saw your mittens, or have you forgotten? | 15 to 13 | Reader fault (describe, explain). The reader's own fix: 'or have you forgotten' makes it about memory. |
| clue (noun) | A slammed door in a story is not proof, but it is a _____ that the character may be angry. | The story never says Mia is sad, but her tears are a _____. | 20 to 13 | Reader fault (reason). A slammed door could be called a reason. Tears are not a reason for being sad; they are a sign the reader uses. |
| clue (noun) | The last _____ in the treasure hunt was a note that said, 'Look under the old maple tree.' | The last _____ in the treasure hunt said to look under the maple tree. | 18 to 14 | Shorter. The quoted words are gone: the dictation check reads a quotation mark as part of the word, so a perfect answer lost marks. |
| reason (noun) | Give a _____ for your answer. Start your sentence with the word 'because'. | Why do you think so? Give a _____ for your answer. | 13 to 11 | Shorter. 'Why' asks for a reason. The quoted word 'because' is gone, for the same reason as the treasure hunt sentence. |
| fact (noun) | Our teacher asked us to find one _____ about owls that we could check in a book. | We each found one _____ about owls and checked it in a book. | 17 to 13 | Shorter, same clue. |
| opinion (noun) | Everyone on the team had a different _____ about the new jerseys: some loved them and some did not. | I love our new jerseys, but my teammates have a different _____. | 19 to 12 | Shorter. What someone loves is what they think and feel. |
| opinion (noun) | It is my _____, not a fact, that hockey is the best sport. I cannot prove it, but I can give reasons for it. | It is my _____, not a fact, that hockey is the best sport. | 24 to 13 | Was 24 words in two sentences. The first half already decides it. |

#### Nature and Our World

| Answer | Before | Now | Words | Why |
|---|---|---|---|---|
| den (noun) | A mother bear sleeps all winter in her _____, a cave in the side of a hill. | The mother bear's _____ is a cave where she sleeps all winter. | 17 to 12 | Shorter. A cave is not dug, so it is not a burrow. |
| den (noun) | The coyote made its _____ in a hollow log, so it did not have to dig at all. | The coyote did not dig. It made its _____ inside a hollow log. | 18 to 13 | Shorter, same clue. |
| den (noun) | A rabbit digs a burrow, but a wolf's _____ can be a small cave between the rocks. | A rabbit digs a burrow, but a wolf's _____ can be a cave. | 17 to 13 | Shorter, same clue. |
| journey (noun) | In the story, the hero's _____ took a whole year and led her over three mountains. | The hero's _____ took a whole year and led her over three mountains. | 16 to 13 | Shorter, same clue. |
| harvest (noun) | After all the corn was picked, we celebrated the _____ with a big family dinner. | When the corn was picked, we celebrated the _____ with a big dinner. | 15 to 13 | Shorter, same clue. |
| hibernate (verb) | Some frogs _____ in the mud at the bottom of a pond all winter and wake up in spring. | Some frogs _____ in the mud all winter and wake up in spring. | 19 to 13 | Shorter, same clue. |
| hibernate (verb) | Bears eat lots of food in the fall because they do not eat while they _____ all winter. | Bears eat lots of food in the fall before they _____ all winter. | 18 to 13 | Shorter: the original sentence with 'all winter' added, which keeps vanish out. |
| hibernate (verb) | My little brother says he wants to _____ like a bear under his blanket until summer! | My brother wants to _____ like a bear under his blanket until summer! | 16 to 13 | Shorter, same clue. |
| burrow (noun) | The groundhog's den is a _____: two long tunnels that it dug under our backyard. | The groundhog's den is a _____ that it dug under our backyard. | 15 to 12 | Shorter, same clue. |
| burrow (noun) | A bear's den can be a cave, but a _____ is always a tunnel dug in the ground. | A den can be a cave, but a _____ is always dug underground. | 18 to 13 | Shorter, same clue. |
| burrow (noun) | A den that an animal digs for itself is called a _____. The chipmunk dug one as long as our car. | A den that an animal digs for itself is called a _____. | 21 to 12 | Shorter: the second sentence was not needed. |
| steep (adjective) | The stairs to the attic are so _____ that climbing them feels like climbing a ladder. | The attic stairs are so _____ that they feel like a ladder. | 16 to 12 | Shorter, same clue. |
| steep (adjective) | Our trail was flat at first, but then it became _____ and went almost straight up the mountain. | The trail started flat, but it became _____ and hard to climb. | 18 to 12 | Shorter. Still the opposite of flat. |
| steep (adjective) | That sledding hill is too _____ for little kids: the sleds go almost straight down. | That hill is too _____ for sledding because it drops almost straight down. | 15 to 13 | Reader fault (swift). The clue now describes the hill, not the sleds, as the reader suggested. |
| sturdy (adjective) | The table is so _____ that it does not wobble, even when Dad stands on it. | The table is so _____ that it never wobbles when Dad stands on it. | 16 to 14 | Shorter, same clue. |
| sturdy (adjective) | The branch looked thin, but it was _____ enough to hold up the tire swing and two kids. | The branch looked thin, but it was _____ enough to hold the tire swing. | 18 to 14 | Shorter, same clue. |
| scatter (verb) | We _____ the seeds all over the soil with a toss of the hand, and then we water them. | We _____ the seeds all over the soil and then water them. | 19 to 12 | Shorter: the original sentence with 'on' changed to 'all over'. |
| scatter (verb) | When a dog runs at them, the pigeons _____ in all directions like leaves in the wind and land on roofs all around the park. | When the dog barks, the pigeons _____ to roofs all around the park. | 25 to 13 | Was 25 words. Birds that land on roofs all around have not vanished, and 'glance to roofs' is not English. |
| scatter (verb) | Please don't _____ your toys all over the floor. Keep them together in the toy box. | Keep your toys together. Please don't _____ them all over the floor. | 16 to 12 | Shorter, same clue. |
| shallow (adjective) | Pour the paint into a _____ dish, not a deep one, so your brush can reach it. | Pour the paint into a _____ dish, not a deep one. | 17 to 11 | Shorter. Still the opposite of deep. |
| shallow (adjective) | Ducks find food in the _____ water near the shore, where their beaks can reach the bottom. | Ducks find food in _____ water, where their beaks can reach the bottom. | 17 to 13 | Shorter, same clue. |

### Also found: three sentences the dictation check could not mark fairly

The game also uses every one of these sentences in Write What You Hear and Say It Out Loud. `read_score` in `server.py` compares the child's words with the sentence. It reads a quotation mark as part of the word, and it knows figures only up to 12. Three sentences from the first two rounds therefore took marks from a perfect answer (89 to 93 out of 100, with a word shown as missed): the one with the figure '80' (`measure`), and the two with quoted words (`clue`, 'Look under the old maple tree.', and `reason`, 'because'). All three were rewritten above. A script now checks that no quiz sentence holds a figure or a quotation mark.

### What this changes in the notes above

- Counts. 89 of the 120 questions now differ from the original and 31 are as they were. It was 87 and 33 before this pass, which changed two more original sentences (`exhausted` and `describe`, both on the reader's list).
- The wording in the 'New question' columns of the two tables above is no longer in the lesson file, except for the ten sentences listed under Sentence length.
- How the game makes these questions says that the word card sentences are unchanged. That is true again: fault 16 in the second round is undone.
- timid and cautious. The timid sentences no longer name cautious. They rest on blushing, on speaking up in class and on a voice that shakes in front of the class. The cautious sentence for Ahmed says 'brave but', where it said 'not afraid'.
- 'The new sentences are longer than the old ones: the longest are 28 and 27 words' (Still open, second round) no longer holds. The longest is 14.

### Still open

- **No independent reader has read the sentences of this pass.** The editor read each one against every other Grade 3 word of its kind (13 other adjectives, 15 other verbs, 9 other nouns). That is the same check the first two rounds made on their own work, and a separate reader found faults after each of them.
- The closest calls in this pass, to read first: 'Sam knew the answer but felt too _____ to speak up in class.' (timid; cautious or exhausted), 'I asked everyone, but I could not _____ who left the note.' (discover; recall), 'We use a cup to _____ the right amount of flour.' (measure; gather), 'The raccoon was _____ about our tent and walked right in to look.' (curious; delighted).
- The four reader's points marked Left in the table above.
- den and burrow, as before. The three burrow questions still name a den and ask for the word that is left, and the overlap in Meaning Match is untouched. 'A den that an animal digs for itself is called a _____.' also states the meaning that Meaning Match asks for.
- The average is still 1.57 words above the original. Going back to the original lengths needs what the README lists under "What rewording cannot fix": stored wrong options, or pairs that are never offered together. Both are changes to `server.py`.
- Facts come from general knowledge and were not looked up: a coyote's den in a hollow log, a wolf's den in a cave, frogs that spend the winter in mud, ducks that feed where their beaks reach the bottom. All four came from the first round.

### Checks for this pass

- The changes were applied by a script that replaces each sentence in place and stops unless the old sentence is found exactly once. A second script then checked that everything outside the quiz sentences is identical to the original, that each quiz sentence holds its word exactly once, that none holds a figure or a quotation mark, and that no rewritten sentence has 'an' before the blank or the blank as its first word. The file keeps its line endings: 80 lines differ from the second round (79 quiz sentences and the word card) and 89 from the original.
- Length, by the same script: original 120 sentences, average 10.40, longest 15; before 15.43 and 28; now 11.97 and 14. To see the current figures, run this from the project folder. It prints `120 11.97 14`:

  ```
  python -c "import json;g=json.load(open('curriculum/grade_3.json',encoding='utf-8'));L=[len(s.split()) for u in g['units'] for w in u.get('words',[]) for s in w[2][1:]];print(len(L),round(sum(L)/len(L),2),max(L))"
  ```

- `python validate_content.py`: OK, 8 files valid.
- `python check_blanks.py`: Grade 3 has 1 of 120 questions to review first ('Glance at your work before you hand it in.', an original sentence) and 114 with rivals, the same as before this pass.
- `python test_game.py`: all checks passed (8 grade files). The voice test was skipped because no local voice is installed.
- The other grades were being corrected at the same time, so the two results that cover all 8 files are as of this run.

## Final read

After the Corrections, and after the change to the game that [README.md](README.md) calls step 7 (the `too_close` pairs), a separate AI reader read the 89 Grade 3 quiz sentences that differ from `main`, and looked again at what the README and this file list as open. The reader gave 89 as the number read and says four original sentences named below (glance, vanish, sturdy, sort) are outside that count; the other 27 that were as on `main` were, as far as this record shows, not read. The reader reported 13 faults: 2 rated "clear" and 11 rated "arguable". An AI editor (Claude) then checked each clear fault and the reader's new sentence for it, and applied both. The 11 arguable points were not applied; they are listed below for the owner. No teacher has read any of this, nothing was tried with children, and the new sentences were not played in the running game or heard in its voice.

Where this section disagrees with anything above it, this section is current.

### Changed (2)

For each clear fault the editor checked first that the fault is real, and then checked the reader's sentence without relying on the reader: the word is in it exactly once; it was read with every other word of the same kind that the game can offer in the blank (a script printed each of those sentences), and none of them makes sense; the English is natural and true; it has no quoted word and no figure; and it is no longer than the grade's limit of 15 words. Both passed, so each wording is the reader's; no sentence had to be written again and none was rejected. Sentences are shown as they are stored, with the answer in them.

- **timid** (Word Explorer: Part 2)
  - Old: Sam knew the answer but felt too timid to speak up in class.
  - New: Sam felt so timid at the party that he hid behind his mom.
  - Why: The fault is real. "Sam knew the answer but felt too exhausted to speak up in class." is correct and sensible, exhausted is one of the 12 describing words offered with timid, and "Still open" above lists this sentence as a close call. Nothing in it pointed to shyness over tiredness. In the new sentence the result is what a shy child does. Read with each of the 12 (curious, enormous, fragile, generous, ancient, delighted, exhausted, gentle, swift, steep, sturdy, shallow): none explains hiding behind a parent at a party. Cautious is the `too_close` pair and is never offered. 13 words to 13.
- **glance** (Word Explorer: Part 2)
  - Old: Glance at your work before you hand it in.
  - New: I only had time to glance at the sign as we drove past.
  - Why: The fault is real. It is about form and teaching, not a second answer. The blank was the first word, so the options showed in lower case where a capital belongs, and the sentence told a child that a quick look at their work is enough before handing it in. It was the sentence on `main`, and the one Grade 3 question `check_blanks.py` listed. In the new sentence the blank is in the middle, and a quick look is all there is time for, which is the card's meaning. Read with each of the 15 other verbs: none can stand before "at the sign". As before, "at" decides all three glance questions. 9 words to 13.

### For the owner: the reader's arguable points (11, not applied)

These sentences were not changed. Each entry gives the sentence as it is in the lesson file, the reader's point in the reader's own words, and the reader's suggested sentence. The editor did not judge these points and did not read the suggested sentences against the other words. A script checked their form only: each holds its word exactly once and not as the first word, has no quoted word and no figure, is not already in the grade, and is within 15 words. If all 11 were taken, the average and the longest sentence would be 12.04 and 15 words, so both length limits would still hold. Where a point says "above" or "first entry", it means the reader's own list, which had the clear faults first.

1. **recall** (Thinking and Reading Words)
   - Sentence now: Can you recall where you last saw your mittens, or have you forgotten?
   - Reader's point: Second answer can be defended. "Can you describe where you last saw your mittens, or have you forgotten?" is correct, sensible English (it is what a parent says), and explain fits less well in the same way. "Or have you forgotten" leans to memory but does not shut out a telling verb, because a "where" clause can be told as well as remembered. Describe is offered in about 1 play in 5. The replacement gives recall a plain object that cannot be described or explained.
   - Reader's suggestion: Mom has a good memory, so she can still recall our old phone number.
2. **discover** (Word Explorer: Part 2)
   - Sentence now: I asked everyone, but I could not discover who left the note.
   - Reader's point: Second answer can be defended. "I could not recall who left the note" is more natural English than the keyed sentence, and only "I asked everyone" speaks against it; a child can read that as asking for help to remember. The editor's notes list this as a close call. The keyed wording is also a little stiff (people say "find out"). The replacement makes the search the clue, which remembering does not need.
   - Reader's suggestion: I looked for clues all day to discover who left the note.
3. **curious** (Word Explorer: Part 1)
   - Sentence now: The raccoon was curious about our tent and walked right in to look.
   - Reader's point: Weak second answer, flagged by the editor too. "The raccoon was delighted about our tent and walked right in to look" is correct English and a child can defend it (a raccoon pleased to find a tent). Only "to look" points to wanting to know. Cautious and timid are shut out by "walked right in". The weakest point in this list; a teacher would still prefer curious.
   - Reader's suggestion: The raccoon wondered what was in our tent. It was too curious to stay out.
4. **cautious** (Word Explorer: Part 1)
   - Sentence now: To stay safe, Lena was cautious on the icy steps and held the railing.
   - Reader's point: Repeats the card. The meaning on the card is "careful to stay safe", and the sentence opens with the same three words, "To stay safe". A child can match the phrase to the card without reading the scene, and Meaning Match shows this sentence with that meaning as the right option. It also says the same thing twice (to stay safe, she was careful to stay safe). No rival fits; the fault is the giveaway. The replacement lets the ice be the reason.
   - Reader's suggestion: The steps were icy, so Lena was cautious and held the railing.
5. **burrow** (Nature and Our World)
   - Sentence now: A den that an animal digs for itself is called a burrow.
   - Reader's point: The sentence is the card's definition ("a hole or tunnel that an animal digs to live in") turned into a quiz, not a use of the word, and Meaning Match asks for that meaning under the same sentence. The editor's notes say so too. It was written to keep den out; den and burrow are now a too_close pair, so that is no longer needed. The second burrow sentence ("A den can be a cave, but a burrow is always dug underground.") is a definition of the same shape, so two of the three questions do not show the word in use. No rival fits either.
   - Reader's suggestion: We watched a chipmunk pop out of its burrow beside the old log.
6. **explain** (Thinking and Reading Words)
   - Sentence now: The park ranger will explain to our class why beavers build dams.
   - Reader's point: README open fault, and a new sentence closes it. All three explain questions (this one, "My sister had to explain to me why I lost a turn." and "Omar had to explain to his mom why his boots were full of mud.") have the frame "_____ to [someone] why", which no other Grade 3 verb takes, so the pattern answers them, and none shows "how", the other half of the card's meaning. Each sentence alone is sound. Describe is now too_close with explain, so a "how" sentence is possible; it still has to keep out discover and recall, which the main wording ("will explain how beavers build their dams") did not. Asking someone to tell you does that. Replacing one of the three is enough.
   - Reader's suggestion: Ask the park ranger to explain how beavers build their dams.
7. **gather** (Word Explorer: Part 1)
   - Sentence now: Please gather close together on the carpet for story time.
   - Reader's point: README open fault, and a new sentence closes it without touching the card. The card teaches "to bring things together in one place"; here nobody brings anything, the children come together, so the meaning shown after the answer does not match. "Gather close together" also says together twice. No rival fits. The replacement keeps a classroom scene in the taught sense; "up" keeps sort out.
   - Reader's suggestion: Please gather up all your crayons and put them back in the box.
8. **gather** (Word Explorer: Part 1)
   - Sentence now: Dark clouds began to gather into one big grey blanket over the lake.
   - Reader's point: README open fault, and a new sentence closes it. Same mismatch as the carpet sentence: clouds come together, they are not brought together. There is also a thin second answer: the lesson teaches "vanish into" (the air, the tall grass), and "clouds began to vanish into one big grey blanket" can be read as single clouds disappearing into the mass. The replacement uses the taught sense; "into one big pile" keeps sort and scatter out.
   - Reader's suggestion: Help me gather the fallen leaves into one big pile.
9. **vanish** (Word Explorer: Part 1)
   - Sentence now: The snowman will vanish when the warm spring sun comes out.
   - Reader's point: README open fault; the sentence is as on main, so it is outside the 89 read. The card teaches "to disappear suddenly" and a snowman melts over days, so the scene does not show the taught meaning. No rival fits. A new sentence closes it; nothing on the card needs to change.
   - Reader's suggestion: The magician made the coin vanish right in front of our eyes.
10. **sturdy** (Nature and Our World)
    - Sentence now: Sturdy hiking boots protect your feet on rocky trails.
    - Reader's point: README open fault; the sentence is as on main, so it is outside the 89 read. The blank is the first word, so the options show in lower case where a capital belongs. The sentence is otherwise good and no rival fits. A new sentence with the blank mid-sentence closes it.
    - Reader's suggestion: Hiking boots must be sturdy to protect your feet on rocky trails.
11. **sort** (Thinking and Reading Words)
    - Sentence now: We sort our garbage into recycling, compost and trash.
    - Reader's point: README open fault; the sentence is as on main, so it is outside the 89 read. "Trash" is the American word in a Canadian English game, and the sentence is muddled: garbage is the whole and trash, the same thing, is one of its three parts. A new sentence closes it. The earlier reader's wording is sound; I checked it against all 15 other verbs and none fits.
    - Reader's suggestion: We sort our waste into recycling, compost and garbage.

### What this changes in the notes above

- Counts. 90 of the 120 questions now differ from the original and 30 are as they were. It was 89 and 31: the glance sentence was an original. The opening line of this file was changed to say so.
- "Still open", the closest calls. The Sam sentence (timid) is replaced. The discover and curious sentences are in the list above. The measure sentence ("We use a cup to measure the right amount of flour.") was not reported by this reader.
- "What the second reader still reported": of "The blank is the first word (glance, sturdy)", glance is fixed and sturdy is as it was. The other three points marked Left (vanish and gather, explain, sort) are as they were; the reader's suggestions for them are in the list above. In the README's "Faults still open", the glance half of "glance and sturdy" is closed.
- timid and cautious. The timid sentences now rest on blushing, on hiding behind a parent at a party, and on a voice that shakes in front of the class.
- The average is 12.00 words (11.97 before this read, 10.40 on the original) and the longest sentence is 14 words. The command under "Checks for this pass" now prints `120 12.0 14`.
- `python check_blanks.py` lists no Grade 3 question now.

### Checks for the final read

| Command | Result |
|---|---|
| `python validate_content.py` | OK: 8 file(s) valid. The other grades were being edited at the same time; for Kindergarten to Grade 3 alone it gives OK: 4 file(s) valid. |
| `python check_blanks.py` | Grade 3: 0 of 120 to review first (1 before this read, the glance sentence); 114 with rivals, as before |
| the script that applied the changes | replaces each sentence in place and stops unless the old sentence is found exactly once |
| a second script | compared with the file before this read, 2 quiz sentences differ and nothing else, and the line endings are as they were; each quiz sentence holds its word exactly once and none holds a figure; no sentence is used twice in the grade; the longest sentence is 14 words (limit 15); the average is 12.00, which is 1.60 above the 10.40 on `main` (allowed: 2) |

To see the length figures, run this from the project folder. It prints `120 12.0 14`:

```
python -c "import json;g=json.load(open('curriculum/grade_3.json',encoding='utf-8'));L=[len(s.split()) for u in g['units'] for w in u.get('words',[]) for s in w[2][1:]];print(len(L),round(sum(L)/len(L),2),max(L))"
```

Not done: `python test_game.py` was not run for this read, and nothing was played in the game.
