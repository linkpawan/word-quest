# Grade 2 Fill the Blank content pass

Grade 2 has 126 Fill the Blank questions (42 words, 3 quiz sentences each). 103 of them differ from the sentences on `main` and 23 are as they were. This list records three rounds in order: the first pass (99 changed), the second round (25 changed, 4 of them for the first time), and the Corrections at the end, which rewrote 86 of the 103 to bring them back to a length a Grade 2 child can say aloud and write from dictation. Where the sections disagree, the Corrections section is current. A [Final read](#final-read) was added after the Corrections; it changed 4 sentences, and where it disagrees with the Corrections it is current.

## How these questions are made (read this first)

A Fill the Blank question is not stored with its options. `vocab_items` in `server.py` takes one of a word's example sentences (not the first, which is on the word card), blanks the word, and draws the three wrong options at random from **every word of the same part of speech in the whole grade**: 27 adjectives, 15 verbs. So the wrong options cannot be chosen in this file, and "replace the rival options" was not possible here. The only thing this file controls is the sentence, and a sentence is sound only if none of the 26 other adjectives (or 14 other verbs) fits it. Every change below is a tightened or replaced sentence. The keyed word, its meaning, its part of speech, the card sentence, the number of sentences per word and the order of words and units are unchanged. The same sentences are also used by Meaning Match and Spell It; each still contains the exact word once.

Most of the old sentences put the word in front of a noun ("the _____ trail", "a _____ stone"), where almost any adjective fits. The new ones mostly use "so _____ that ...", a contrast ("..., but ...") or a restatement, so that what follows the blank can only be true of the keyed word. The three random wrong options stay tempting because they are real words from the same grade, often from the same lesson.

## Near-synonym pairs that wording can only partly separate

These pairs sit in the same pool, so they can be offered together. The new sentences separate them by the meanings the word cards give (mostly by degree or by a result only one of them has): chilly / frosty, damp / soggy, muddy / soggy, noisy / crunchy, rocky / bumpy, bumpy / wobbly, fuzzy / cozy, fuzzy / prickly, sparkling / frosty, toss / sprinkle, splash / sprinkle, stomp / splash, stomp / gallop.

## Changes

### Same and Opposite (18 changed)

| Word | Old sentence | New sentence | Why |
|---|---|---|---|
| glad | Our class was glad when the field trip bus finally came. | Our class was glad that the field trip bus finally came. | noisy, quiet, chilly and busy all fit "was _____ when the bus came". "glad that ..." takes only a feeling word. |
| glad | I felt glad when my friend said sorry to me. | I felt glad that my friend said sorry to me. | friendly and gloomy fit "felt _____ when". "felt glad that ..." leaves only glad. |
| huge | The blue whale is a huge animal that lives in the ocean. | A blue whale is so huge that it is longer than two school buses. | friendly, quiet, noisy and busy all fit "a _____ animal". The size comparison now decides it. |
| huge | We built a huge snow fort in the schoolyard. | We built a snow fort so huge that the whole class fit inside. | tiny, cozy, frosty and sparkling fit "a _____ snow fort". Only a size word explains the whole class fitting. |
| huge | Dad made a huge pot of soup for the whole family. | Dad's pot of soup was huge, much too big for our family to finish. | quick and tiny fit "a _____ pot of soup". The restatement "much too big" is a same-meaning clue, which is what this unit teaches. |
| tiny | A tiny seed can grow into a tall sunflower. | The seed was so tiny that I could hardly see it in my hand. | fuzzy, smooth, bumpy, damp and sandy all fit "a _____ seed". "could hardly see it" needs a size word. |
| tiny | My baby cousin has tiny fingers and toes. | My baby cousin's fingers are tiny, much smaller than mine. | sticky, chilly, muddy and sandy fit "_____ fingers and toes". "much smaller than mine" decides it. |
| tiny | I wrote my name in tiny letters at the bottom of the page. | I wrote in tiny letters so my whole name would fit in the small box. | huge, wobbly and sparkling fit "in _____ letters". Fitting a name in a small box needs tiny. |
| quick | We ate a quick snack before soccer practice. | Be quick, or we will be late for soccer practice! | crunchy, huge, tiny and sticky fit "a _____ snack". Only quick avoids being late; quiet is a tempting look-alike. |
| quick | Zara took a quick look at the clock. | Zara is a quick runner, so she won the race at recess. | gloomy and tiny fit "took a _____ look". Winning the race needs quick. |
| quick | The fox was too quick for the dog to catch. | The fox ran off, too quick for the dog to catch. | tiny and quiet could be argued for "too _____ for the dog to catch". "ran off" ties the blank to speed. |
| shout | Fans shout and cheer when their team scores a goal. | When our team scores, fans shout the players' names so loudly that my ears hurt. | stomp fits "Fans _____ and cheer". You cannot stomp a name, and "so loudly" rules out whisper. |
| noisy | The geese were noisy as they flew south. | The geese were so noisy that their honking woke me up. | quiet, busy, quick, chilly and glad all fit "The geese were _____ as they flew". The honking that wakes me decides it. |
| noisy | Our noisy neighbours had a big party with music. | Our neighbours' party was so noisy that I had to cover my ears. | friendly and busy fit "Our _____ neighbours". Covering my ears needs noisy. |
| noisy | The washing machine is noisy when it spins. | The washing machine is so noisy when it spins that we cannot hear the TV. | wobbly, quiet and quick fit "is _____ when it spins". Not hearing the TV needs noisy. |
| chilly | Put on a sweater, because the house feels chilly. | Put on a sweater if you feel chilly in the house. | frosty, breezy and damp fit "the house feels _____". A person can feel chilly, but not frosty or breezy. |
| chilly | The lake water was too chilly for swimming in May. | Even on a hot day, the lake water felt chilly and made me shiver. | muddy fits "too _____ for swimming", and frosty was arguable. A hot day rules out frost; shivering rules out the rest. |
| chilly | My hands got chilly when I forgot my mittens. | My hands got chilly when I forgot my mittens, so I warmed them in my pockets. | damp, muddy and sticky could fit "My hands got _____". Warming them points to cold. |

### Around My Neighbourhood (21 changed)

| Word | Old sentence | New sentence | Why |
|---|---|---|---|
| leafy | Rabbits like to munch on leafy green lettuce. | Lettuce and spinach are leafy vegetables, but carrots are roots. | crunchy, damp and tiny fit "_____ green lettuce". Leaves against roots decides it. |
| leafy | The leafy branches gave us shade on a hot day. | One branch had no leaves at all, but the other was leafy and green. | huge, prickly and bumpy fit "The _____ branches gave us shade". The contrast with "no leaves" decides it. |
| leafy | Our street is leafy and green in the summer. | Our street is leafy all summer, but in fall the trees drop every leaf. | quiet, busy, breezy and noisy fit "Our street is _____ and green". The fall contrast decides it. |
| busy | Bees are busy all day long in the garden. | Bees are busy gathering food all day long in the garden. | noisy, fuzzy, quick and tiny fit "Bees are _____ all day long". "busy gathering" takes only busy. |
| busy | The hockey arena is busy on game nights. | The hockey arena is so busy on game nights that it is hard to find a seat. | noisy and chilly fit "The arena is _____ on game nights". No free seats needs busy. |
| muddy | The dog came inside with muddy paws. | The dog's paws were so muddy that they left brown prints on the clean floor. | sandy, damp, soggy, fuzzy, tiny and huge all fit "with _____ paws". Brown prints need wet dirt. |
| muddy | After the rain, the soccer field was muddy and slippery. | After the rain, the soccer field was so muddy that my white socks turned brown. | soggy and damp fit "_____ and slippery". Socks turning brown needs dirt, not just water. |
| muddy | Please leave your muddy boots by the door. | Your boots are muddy, so wash off the wet dirt before you come in. | damp, soggy, sandy, frosty and huge fit "your _____ boots". "wet dirt" is the meaning of muddy. |
| quiet | Please be quiet while the baby is sleeping. | Shh! Please be quiet, because noise will wake the baby. | quick fits "Please be _____ while the baby is sleeping". "noise will wake" rules it out; quick stays a tempting look-alike. |
| quiet | Ali is quiet in class, but he laughs a lot at recess. | Ali is quiet in class, but he is the loudest kid at recess. | gloomy and busy fit "_____ in class, but he laughs a lot at recess". "loudest" is the opposite of quiet only. |
| friendly | The friendly bus driver waves to every kid. | The bus driver is friendly to every kid and always waves hello. | busy, glad, quiet and noisy fit "The _____ bus driver waves". "friendly to someone" takes only friendly. |
| friendly | Our new puppy is friendly with everyone it meets. | Our new puppy is friendly to everyone it meets and never growls. | quiet and noisy fit "_____ with everyone it meets". "never growls" and "to everyone" leave only friendly. |
| friendly | Saying hello with a smile is a friendly thing to do. | Be friendly to the new student. Say hello and ask her to play. | quick, quiet and tiny fit "a _____ thing to do". "Be _____ to the new student" takes only friendly. |
| rocky | The rocky beach hurt our bare feet. | The beach was rocky, not sandy, and the hard stones hurt our bare feet. | bumpy, prickly and chilly fit "The _____ beach hurt our bare feet". "not sandy" and the stones decide it. |
| rocky | The goat walked carefully along the rocky mountain path. | The mountain path was so rocky that the goat's hooves clicked on stone at every step. | bumpy, muddy, frosty, leafy, quiet and more fit "the _____ mountain path". Hooves on stone needs rocky. |
| rocky | The farmer could not plant seeds in the rocky field. | The field was so rocky that the farmer's shovel hit a stone every time she dug. | frosty, muddy, soggy, sandy and bumpy fit "could not plant seeds in the _____ field". Hitting stone needs rocky. |
| sandy | My sandy towel left sand all over the car seat. | My towel was so sandy that it left a little pile of sand on the car seat. | damp, soggy, huge and fuzzy fit "My _____ towel left sand". A pile of sand can only come from a sandy towel. |
| sandy | Turtles lay their eggs in sandy soil. | The turtle's shell was sandy after she dug a hole in the dry sand for her eggs. | damp, muddy, rocky and soggy fit "in _____ soil". "dry sand" rules out the wet words. |
| sandy | The baby crawled with sandy hands and knees. | The baby's hands were so sandy that sand fell on the floor when she clapped. | muddy, sticky, damp, tiny and chilly fit "with _____ hands and knees". Sand falling off decides it. |
| sparkling | Fresh snow looked sparkling in the morning sun. | Fresh snow was sparkling like a million little stars in the morning sun. | smooth, frosty, crunchy and damp fit "snow looked _____". "like a million little stars" needs sparkling. |
| sparkling | Mom wore sparkling earrings to the wedding. | Mom's earrings were sparkling with little flashes of light as she danced at the wedding. | tiny, huge and smooth fit "wore _____ earrings". "with little flashes of light" is the meaning of sparkling. |

### Action Words (25 changed)

| Word | Old sentence | New sentence | Why |
|---|---|---|---|
| tumble | Clowns tumble and roll to make the crowd laugh. | Clowns trip on their big shoes and tumble to the ground to make us laugh. | wiggle, giggle, gallop and stomp fit "Clowns _____ and roll". Tripping and going to the ground is a fall. |
| giggle | The funny puppet made the whole class giggle. | The funny puppet made us giggle, and our little laughs grew into big ones. | wiggle and shout fit "made the whole class _____". "our little laughs" needs a laughing word. |
| giggle | Try not to giggle during the quiet part of the play. | When you feel a laugh coming during the quiet part of the play, try not to giggle. | shout, whisper, wiggle, stomp and munch all fit "Try not to _____ during the quiet part". "a laugh coming" decides it. |
| whisper | Mom heard me whisper goodnight to my cat. | My voice was very soft, but Mom still heard me whisper goodnight to my cat. | shout fits "Mom heard me _____ goodnight". A very soft voice rules it out. |
| wiggle | I wiggle my toes in the warm sand. | My toes wiggle like little worms in the warm sand. | scrub and squeeze could fit "I _____ my toes in the warm sand". Toes moving like worms can only wiggle. |
| toss | Dad likes to toss the salad before dinner. | Dad likes to toss a pancake up in the air and catch it in the pan. | munch and begin fit "_____ the salad", and tossing a salad is not throwing. Up in the air and caught is a toss. |
| toss | We toss bread crumbs to the ducks at the pond. | We toss a stick into the pond, and our dog swims out to get it. | sprinkle fits "_____ bread crumbs to the ducks". A stick cannot be sprinkled. |
| peek | The chipmunk took a peek out of its hole. | The chipmunk took a peek out of its hole to look for danger. | tumble fits "took a _____ out of its hole". "to look for danger" needs a looking word. |
| stomp | The giant in the story liked to stomp through the forest. | The giant in the story liked to stomp his big feet so hard that the ground shook. | gallop, squeeze, tumble and shout fit "liked to _____ through the forest". Feet shaking the ground needs stomp. |
| stomp | Kids stomp in puddles on a rainy spring day. | Kids lift their boots high and stomp down hard to crack the ice on frozen puddles. | splash fits "Kids _____ in puddles" better than stomp does. Frozen puddles cannot be splashed. |
| munch | We munch popcorn during movie night. | We munch popcorn during movie night, and every bite goes crunch. | toss fits "We _____ popcorn". "every bite goes crunch" needs an eating word. |
| munch | Horses munch hay in the barn all winter. | Horses munch hay for breakfast in the barn all winter. | toss and stomp fit "Horses _____ hay in the barn". "for breakfast" needs an eating word. |
| munch | I munch an apple on the walk home from school. | On the walk home from school, I munch an apple until only the core is left. | toss, squeeze and begin fit "I _____ an apple". Only eating leaves just the core. |
| splash | Don't splash me with the hose! | Don't kick the water so hard, or you will splash everyone in the pool! | sprinkle fits "Don't _____ me with the hose". Kicking water hard is a splash, not tiny bits. |
| splash | Ducks splash in the pond to clean their feathers. | The ducks flap their wings in the pond and splash me until my shirt is soaked. | wiggle, tumble and scrub fit "Ducks _____ in the pond to clean their feathers". Soaking my shirt needs splash. |
| splash | I heard a big splash when the frog jumped in. | The frog jumped into the pond and made a big splash that got me wet. | shout and giggle fit "I heard a big _____ when the frog jumped in". Getting me wet needs splash. |
| gallop | The kids gallop around the gym like ponies. | The kids gallop around the gym like ponies in a race to see who is fastest. | stomp fits "_____ around the gym like ponies". A race to be fastest needs a running word. |
| gallop | Hear the hooves gallop down the dirt road! | Wild horses gallop so fast down the dirt road that no one can catch them. | stomp fits "Hear the hooves _____ down the dirt road". "so fast ... no one can catch them" needs gallop. |
| gallop | My dog likes to gallop to the door when the bell rings. | When the bell rings, my dog likes to gallop to the door as fast as a racehorse. | tumble and wiggle fit "likes to _____ to the door". "as fast as a racehorse" needs gallop. |
| sprinkle | We sprinkle seeds in the garden in the spring. | I shake the jar to sprinkle a little cinnamon on my toast. | toss, munch and begin fit "We _____ seeds in the garden". Shaking a jar over toast can only sprinkle. |
| sprinkle | It started to sprinkle, so we got our umbrellas. | The rain was not hard. It only began to sprinkle, so we kept playing outside. | splash could be argued for "It started to _____", and the rain sense was unexplained. "not hard ... only" now teaches it. |
| sprinkle | Let's sprinkle glitter on our snowflake cards. | Hold your fingers over the card and sprinkle glitter down slowly, like falling snow. | squeeze (glitter glue) and toss fit "_____ glitter on our cards". Dropping it slowly like snow is sprinkling. |
| squeeze | Grandma gave me a big squeeze when she arrived. | Grandma wrapped her arms around me and gave me a big, tight squeeze. | shout and giggle fit "gave me a big _____ when she arrived". Arms wrapped around me, and "tight", need squeeze. |
| squeeze | Squeeze the glue bottle gently so it does not spill. | Squeeze the sides of the glue bottle gently, and one dot of glue will come out. | toss and wiggle fit "_____ the glue bottle gently so it does not spill". Pressing the sides to get glue out is the meaning of squeeze. |
| squeeze | I squeeze my stress ball when I feel worried. | I squeeze my stress ball in my fist when I feel worried. | toss fits "I _____ my stress ball". "in my fist" rules it out. |

### Touch, Taste and Weather Words (35 changed)

| Word | Old sentence | New sentence | Why |
|---|---|---|---|
| soggy | Our tent was soggy after the rainy night. | It rained all night, and our tent was so soggy that water dripped on our heads. | damp, muddy, chilly and gloomy fit "Our tent was _____ after the rainy night". Dripping water is very wet, not a little wet. |
| soggy | The soggy paper towel ripped in my hand. | The paper towel was soggy, not just damp, and it fell apart in my hand. | damp, sticky, tiny and huge fit "The _____ paper towel ripped". "not just damp" teaches the difference in degree. |
| soggy | The field was too soggy for a soccer game. | Crackers get soggy in soup, but they stay crunchy in the box. | muddy, frosty, bumpy, rocky, busy, tiny and more fit "The field was too _____ for a soccer game". Replaced; the contrast with crunchy decides it. |
| frosty | The grass was frosty and white in the morning. | The grass was so frosty this morning that it looked like someone had painted it white. | sparkling, crunchy, chilly and fuzzy fit "_____ and white". Looking painted white needs a coat of frost. |
| frosty | On a frosty day, I can see my breath. | The morning was not just chilly. It was frosty, with thin ice on every puddle. | chilly fits "On a _____ day, I can see my breath". "not just chilly" and the thin ice teach the difference. |
| frosty | Dad scraped the frosty windshield before we drove to school. | On the coldest morning of winter, the windshield was frosty, so Dad scraped off the ice. | muddy, sticky, huge and chilly could fit "scraped the _____ windshield". The coldest morning and scraping ice need frosty. |
| cozy | The cabin was cozy with a fire in the stove. | Snow fell outside, but the fire in the stove kept the cabin warm and cozy. | tiny and quiet fit "The cabin was _____ with a fire in the stove". Snow outside against a warm fire decides it. |
| cozy | My cat found a cozy spot in the laundry basket. | It was cold in the house, but my cat was cozy in the basket of warm laundry. | quiet, tiny, damp and fuzzy fit "found a _____ spot". Cold house against warm laundry decides it. |
| cozy | Fuzzy socks make my feet feel cozy. | On a cold night, my warm bed is so cozy that I do not want to get up. | fuzzy, smooth and prickly could fit "make my feet feel _____". Not wanting to leave a warm bed needs cozy. |
| crunchy | The fall leaves were crunchy under our boots. | Dry fall leaves feel crunchy under my boots and break into little bits. | soggy, damp, frosty and noisy fit "The fall leaves were _____ under our boots". "Dry", "feel" and breaking into bits leave only crunchy. |
| crunchy | The snow was crunchy because it was so cold. | A fresh apple is crunchy, but an old apple goes soft. | frosty, sparkling and smooth fit "The snow was _____ because it was so cold". Replaced; the contrast with soft decides it. |
| crunchy | Grandma made crunchy toast with jam. | Grandma's toast was so crunchy that crumbs flew when I took a bite. | sticky, soggy, huge and tiny fit "_____ toast with jam". Crumbs flying at a bite needs crunchy. |
| sticky | Wipe the sticky table with a wet cloth. | The table was so sticky from spilled syrup that my paper stuck to it. | muddy, sandy, wobbly, huge and smooth fit "Wipe the _____ table". Paper sticking to syrup needs sticky. |
| sticky | Tape is sticky on one side. | Tape is sticky on one side, so it holds the paper on the wall. | smooth is true of "Tape is _____ on one side" too. Holding paper on the wall needs sticky. |
| sticky | The hot, wet day made my shirt feel sticky. | Chewing gum is sticky, so it is hard to pull off the bottom of your shoe. | damp and soggy fit "made my shirt feel _____". Replaced with gum on a shoe. |
| bumpy | A toad has bumpy skin. | A frog's skin is smooth, but a toad's skin is bumpy with little lumps all over. | damp, muddy, sticky and smooth fit "A toad has _____ skin". The contrast with smooth and the lumps decide it. |
| bumpy | We rode our bikes down the bumpy trail. | Tree roots stuck up all along the trail and made it bumpy for our bikes. | muddy, rocky, sandy, leafy, quiet, frosty and more fit "down the _____ trail". Roots sticking up make bumps, not rocks or mud. |
| bumpy | The plane ride got bumpy when we flew through the clouds. | The plane ride got so bumpy that I bounced up and down in my seat. | wobbly, noisy, chilly and gloomy fit "The plane ride got _____". Bouncing up and down needs bumpy. |
| prickly | Be careful with that prickly rose stem. | The rose stem is so prickly that it poked my finger when I picked it up. | tiny, damp and sticky fit "that _____ rose stem". Poking a finger needs sharp points. |
| prickly | My wool sweater feels prickly on my neck. | My wool sweater feels prickly on my neck, like lots of tiny pins. | fuzzy, cozy and smooth fit "My wool sweater feels _____". "like lots of tiny pins" needs prickly. |
| prickly | We picked berries from a prickly bush. | The berry bush was so prickly that it scratched my arms when I reached in. | leafy, huge and tiny fit "from a _____ bush". Scratched arms need prickly. |
| breezy | The breezy beach kept us cool in the sun. | It was so breezy at the beach that the pages of my book kept turning by themselves. | sandy, rocky, quiet, busy and leafy fit "The _____ beach kept us cool". Pages turning by themselves need wind. |
| breezy | Hold on to your hat, it is breezy up here! | Hold on to your hat! It is so breezy up here that it might blow away. | bumpy and wobbly fit "Hold on to your hat, it is _____ up here". Blowing away needs wind. |
| breezy | The clothes dried fast on the breezy clothesline. | The wind was not strong. It was just breezy enough to dry the clothes on the line. | wobbly and huge could fit "the _____ clothesline". "wind not strong ... just _____ enough" teaches the light-wind meaning. |
| gloomy | A sunny song can cheer up a gloomy day. | When I feel gloomy, a sunny song can cheer me up. | busy, chilly, damp, quiet and frosty fit "cheer up a _____ day". A feeling that needs cheering up is gloomy. |
| damp | Wipe the counter with a damp cloth. | Squeeze the water out of the cloth until it is just damp, then wipe the counter. | soggy, fuzzy, tiny and smooth fit "with a _____ cloth". Squeezing the water out leaves it a little wet. |
| damp | The grass is damp with morning dew. | The grass is only damp, not soaked, because the rain was very light. | sparkling fits "_____ with morning dew" well. "only ..., not soaked" teaches the degree. |
| damp | Do not put on damp socks, or your feet will get cold. | My socks felt dry at first, but they were still damp inside, so my toes got cold. | soggy, chilly, muddy and frosty fit "Do not put on _____ socks". Feeling dry at first means only a little wet. |
| fuzzy | A peach has fuzzy skin. | A peach has fuzzy skin, covered with tiny soft hairs. | smooth, sticky, damp and bumpy fit "A peach has _____ skin" for a child who has not felt one. The soft hairs decide it. |
| fuzzy | I wore my fuzzy slippers on Saturday morning. | My slippers are so fuzzy that they look like two furry little animals. | cozy, sparkling, huge and damp fit "my _____ slippers". Looking like furry animals needs fuzzy. |
| fuzzy | Dad's chin feels fuzzy when he forgets to shave. | The caterpillar was fuzzy all over, like a tiny teddy bear. | prickly fits "Dad's chin feels _____ when he forgets to shave" better than fuzzy does. Replaced. |
| smooth | I found a smooth stone at the beach. | One stone was bumpy, but the other was smooth and flat like glass. | tiny, huge, sparkling, sandy and damp fit "a _____ stone". The opposite of bumpy is smooth. |
| smooth | A baby's cheek feels smooth and soft. | A baby's cheek feels smooth, with no bumps or hairs on it at all. | fuzzy, sticky and damp fit "feels _____ and soft". "no bumps or hairs" is the meaning of smooth and rules out fuzzy. |
| wobbly | The new calf stood up on wobbly legs. | The new calf's long legs were so wobbly that it swayed and nearly tipped over. | tiny, muddy, damp and fuzzy fit "on _____ legs". Swaying and nearly tipping over needs wobbly. |
| wobbly | I felt wobbly on my skates the first time. | On my first skate, I felt so wobbly that I held Mom's hand to stay up. | chilly, glad and quick fit "I felt _____ on my skates". Holding a hand to stay up needs wobbly. |

## Left as they were

Read against every other word of the same kind; none makes a sensible sentence.

- Same and Opposite: **glad** - Grandpa was glad to see the sun after three rainy days.
- Same and Opposite: **shout** - If you are lost in the woods, stay still and shout for help.
- Same and Opposite: **shout** - We had to shout because the wind was so loud.
- Same and Opposite: **begin** - Let's begin our art project with a pencil sketch.
- Same and Opposite: **begin** - Leaves begin to fall from the trees in autumn.
- Same and Opposite: **begin** - Before you begin to eat, wash your hands.
- Around My Neighbourhood: **busy** - Mom was busy cooking, so I set the table.
- Around My Neighbourhood: **quiet** - The forest was quiet except for a woodpecker.
- Around My Neighbourhood: **sparkling** - I cleaned my room until the window was sparkling.
- Action Words: **tumble** - Apples tumble off the tree when the wind blows.
- Action Words: **tumble** - Be careful, or the blocks will tumble to the floor.
- Action Words: **giggle** - We giggle at Dad's silly jokes at dinner.
- Action Words: **whisper** - I whisper a secret into my best friend's ear.
- Action Words: **whisper** - We had to whisper so we would not wake the baby.
- Action Words: **wiggle** - Worms wiggle in the wet dirt after it rains.
- Action Words: **wiggle** - The puppy's tail began to wiggle when we got home.
- Action Words: **toss** - Please toss your banana peel in the green bin.
- Action Words: **peek** - I like to peek out the window to see if it snowed.
- Action Words: **peek** - Can I peek at my birthday present before the party?
- Action Words: **scrub** - We had to scrub the muddy floor after the dog came in.
- Action Words: **scrub** - I scrub the pots after we bake cookies.
- Action Words: **scrub** - Use the brush to scrub the paint off the table.
- Action Words: **stomp** - When I am angry, I stomp my feet, then I take a deep breath.
- Touch, Taste and Weather Words: **gloomy** - Liam felt gloomy when his best friend moved away.
- Touch, Taste and Weather Words: **gloomy** - The old basement was gloomy until we turned on the light.
- Touch, Taste and Weather Words: **smooth** - Sand the wood until it is smooth.
- Touch, Taste and Weather Words: **wobbly** - My first tooth got wobbly before it fell out.

## For the owner

- A lasting fix belongs in the game, not the sentences: let a word carry its own wrong options (or a list of words never to offer with it) and have `vocab_items` use them. Until then, adding any adjective or verb to this grade can reopen questions that are sound today.
- Quiz sentences are longer now: 13 words on average and 18 at most, against 9 on average and 14 at most before. The context has to do the work the options cannot. This is the main cost of the pass for a Grade 2 reader and is worth a look by someone who knows the age group.
- Where no wording of the old idea worked, the sentence was replaced with a new situation; the table shows each one. Examples: soggy (soccer field), crunchy (snow), sticky (shirt), sprinkle (seeds), and fuzzy (Dad's chin, where prickly was the better answer). "toss the salad" was replaced because it is a different sense from the card's "throw gently".
- `check_blanks.py` listed 31 Grade 2 questions before this pass and lists 8 now. Those 8 are short sentences that were read and judged sound (for example "We had to whisper so we would not wake the baby."); the checker counts clue words and cannot judge meaning.
- The judgement of "fits" was made by reading, not by trying the questions on children. Nothing here was play-tested in the running game.
- crunchy: the card says "when you bite or step on it". Only the leaves sentence keeps the stepping sense, and it uses "feel" because noisy fits any sentence about the sound of a step.
- peek, splash and squeeze each keep one sentence that uses the word as a noun ("took a peek"), and sprinkle keeps its light-rain sentence, now with context that explains it.
- Not touched: every other question type, the card sentences, and the earlier "She" / "It" fix.

## Second round

An independent reader went through the Fill the Blank questions after the first pass and listed 24 faults. Each was judged on its own. All 24 were accepted, two of them only in part (5 and 24), and 25 sentences were changed. The rules are those of the first round: only quiz sentences change; the keyed word, its meaning, its part of speech, the card sentence, the number of sentences and the order are untouched, and the wrong options are still drawn at random by the game.

| Fault | Word | Old sentence | New sentence | Decision |
|---|---|---|---|---|
| 1 | soggy | It rained all night, and our tent was so soggy that water dripped on our heads. | Rain soaked our tent, and it got so soggy that water dripped on our heads. | Reader right: "so damp that water dripped" is ordinary English. "Rain soaked our tent" now says very wet before the blank, so damp (a little bit wet) contradicts the sentence. |
| 2 | stomp | When I am angry, I stomp my feet, then I take a deep breath. | When I am angry, I stomp my feet loudly, then I take a deep breath. | Reader right: "wiggle my feet, then take a deep breath" is a real calm-down routine. "loudly" rules out wiggle. The reader's "so hard the floor shakes" was not used because the giant sentence already ends that way. |
| 3 | smooth | Sand the wood until it is smooth. | Rub the rough wood with sandpaper until it is smooth, with no bumps left. | Reader right: "sand" as a verb is not a Grade 2 word, and sandy could be defended. Reader's wording taken. Rough against smooth decides it, and "no bumps left" rules out sandy, which stays a tempting look-alike. |
| 4 | damp | My socks felt dry at first, but they were still damp inside, so my toes got cold. | My clean socks were almost dry but still damp, so I hung them up again. | Reader right: the old sentence only called for a wet word. "almost dry but still" leaves room for a little wet only, so soggy (very wet) contradicts it. "clean" rules out muddy and sticky, and hanging socks up again does nothing for chilly. |
| 5 | chilly | My hands got chilly when I forgot my mittens, so I warmed them in my pockets. | It was not freezing, but my hands got chilly, so I warmed them in my pockets. | Reader partly right: the card rules frosty out ("covered with thin ice"), but the sentence did not. "not freezing" now rules it out and teaches "a little bit cold". The mittens went to keep the sentence short. |
| 6 | bumpy | The plane ride got so bumpy that I bounced up and down in my seat. | The pond ice was so bumpy that my skates bounced and I nearly fell. | Reader right: "a rocky ride" is everyday English, and any sentence about a ride lets it in. Replaced with pond ice, which cannot be covered with rocks. Ice is not wobbly either, and smooth ice would not bounce a skate. |
| 7 | muddy | After the rain, the soccer field was so muddy that my white socks turned brown. | After soccer in the rain, my white socks were so muddy that they looked brown. | Reader right (mild): a soggy field does turn socks brown. The socks are now what the blank describes, and soggy socks are wet, not brown. |
| 8 | noisy | Our neighbours' party was so noisy that I had to cover my ears. | Loud music made our neighbours' party so noisy that I had to cover my ears. | The reader's rival (chilly, covering cold ears) is a stretch, but naming the sound costs two words and matches the other two noisy sentences. Loud music cannot make a party chilly or busy. |
| 9 | quiet | The forest was quiet except for a woodpecker. | The forest was quiet except for one woodpecker tapping on a tree. | Reader right (mild): the child had to know that a woodpecker is a noise-maker. "tapping on a tree" says so, and noisy now contradicts the sentence. |
| 10 | splash | The ducks flap their wings in the pond and splash me until my shirt is soaked. | The ducks flap hard in the pond and splash so much water that I get soaked. | Reader right (mild): "until" let many small sprinkles soak a shirt. "so much water" contradicts tiny bits (sprinkle), and "flap hard" contradicts throwing gently (toss). |
| 11 | cozy | Snow fell outside, but the fire in the stove kept the cabin warm and cozy. | Snow fell outside, but the fire in the stove kept the cabin cozy and warm. | Reader right: "warm and fuzzy" is a set phrase and the old word order led straight to it. Reordered as the reader suggested. |
| 12 | cozy | It was cold in the house, but my cat was cozy in the basket of warm laundry. | The house was cold, but the basket of warm laundry was cozy, so my cat slept there. | Reader right (mild): a cat can be glad, and a cat is fuzzy. The blank now describes the basket, which cannot be glad, and "cold, but" calls for a warm word, not a furry one. |
| 13 | breezy | The wind was not strong. It was just breezy enough to dry the clothes on the line. | It was not a windy day, just breezy enough to dry the clothes on the line. | Reader right: "It" read as "the wind", which made the keyed sentence odd and let quick in. Now the day is described; windy against breezy keeps the light-wind lesson. |
| 14 | sprinkle | The rain was not hard. It only began to sprinkle, so we kept playing outside. | My watering can has tiny holes that sprinkle water softly over the flowers. | Reader right: light rain is not the card meaning ("to drop tiny bits over something"), which the game shows as feedback and keys in Meaning Match. Replaced with the card sense. Tiny holes and "softly" rule out splash. |
| 15 | busy | Mom was busy cooking, so I set the table. | At recess, the playground gets so busy that kids line up for every swing. | Reader right: Mom is busy in the "has a lot to do" sense, but the card, the feedback and Meaning Match all say "full of people doing things". Replaced with a place. Lining up rules out noisy; "gets" rules out tiny. |
| 16 | busy | Bees are busy gathering food all day long in the garden. | At the parade, the sidewalk got so busy that I could not see past the people. | Same fault as the Mom sentence: bees are hard at work, not a place full of people. Replaced with a place. Not seeing past the people rules out noisy; "got" rules out tiny and huge. |
| 17 | peek | The chipmunk took a peek out of its hole to look for danger. | The chipmunk poked its head out of its hole to peek around for danger. | Reader right: peek was a noun in a lesson about verbs, and "took a tumble" is a real phrase. Now a verb. "around for danger" needs a looking word. |
| 18 | splash | The frog jumped into the pond and made a big splash that got me wet. | I jump in the puddle with both boots to splash water as high as I can. | Reader right: splash was a noun, and the other options cannot be nouns there, so grammar gave the answer. Now a verb in the card's own sense (boots hit water so it flies up). Water sent high cannot be sprinkled or stomped. |
| 19 | squeeze | Grandma wrapped her arms around me and gave me a big, tight squeeze. | When Grandma hugs me, her arms squeeze me so tight that I can hardly move. | Reader right: squeeze was a noun, and a child was hunting for "hug". Now a verb, with "hugs" said first, and arms pressing from both sides match the feedback. |
| 20 | squeeze | Squeeze the sides of the glue bottle gently, and one dot of glue will come out. | I squeeze the sides of the glue bottle hard to push the last drop out. | Reader right on both points: "gently" argued with the card ("to press something hard"), and the blank opened the sentence while the options are shown in lower case. The word is now inside the sentence. |
| 21 | leafy | Our street is leafy all summer, but in fall the trees drop every leaf. | Our street is leafy all summer, but in the fall the trees are bare. | Reader right: "in the fall" is the Canadian wording, and "drop every leaf" was stiff. "bare" also takes "leaf" out of the sentence, so letters cannot be matched (fault 24). |
| 22 | cozy | On a cold night, my warm bed is so cozy that I do not want to get up. | On cold mornings, my warm bed is so cozy that I never want to get up. | Reader right: "night" clashed with "get up". Now mornings, and 16 words instead of 18. |
| 23 | giggle | When you feel a laugh coming during the quiet part of the play, try not to giggle. | Try not to giggle during the play, even when you feel a laugh coming. | Reader right: the blank was the last of 17 words. Reader's order taken, so the blank is now the fourth word, and "the quiet part of" was cut to bring it down to 14 words. "a laugh coming" still decides it. |
| 24 | sandy | The turtle's shell was sandy after she dug a hole in the dry sand for her eggs. | The turtle's shell was sandy after she dug her nest on the dry beach. | Reader right: all three sandy sentences had "sand" in them. Here the clue is now the dry beach, which still rules out muddy, damp and soggy. |
| 24 | sandy | The baby's hands were so sandy that sand fell on the floor when she clapped. | My feet were so sandy after the beach that I had to brush them off. | Same fault. The clue is now the beach and brushing off: sand brushes off, but mud, damp and sticky do not. |

### Where the reader was not followed to the letter

- Fault 24 (sandy, leafy): one sentence for each word still holds the root word, as the reader allowed. For sandy it is the towel ("left a little pile of sand on the car seat"); for leafy it is "One branch had no leaves at all, but the other was leafy and green." These two were kept on purpose: they are the surest clue for each word, and the reader asked for one per word, not none. The other quiz sentences for sandy and leafy no longer contain "sand", "leaf" or "leaves".
- Fault 6 (bumpy): the plane sentence was replaced, not tightened. No wording of a ride keeps out "a rocky ride".
- Fault 14 (sprinkle) and faults 15 and 16 (busy): the sentence was changed to match the card, not the card to match the sentence. The light-rain sense of sprinkle and the "has a lot to do" sense of busy are therefore no longer in Grade 2. If the owner wants them taught, the card meanings need a second sense, which is outside this pass.
- Fault 8 (noisy): judged a stretch, but fixed because the fix was cheap.

### What this changes in the notes above

- "Left as they were" listed 27 questions. Four of them are changed now: busy (Mom), quiet (woodpecker), stomp (angry) and smooth (sand the wood). So 103 of the 126 questions have changed since the start and 23 are as they were.
- The owner's note that peek, splash and squeeze each keep a noun sentence, and that sprinkle keeps its light-rain sentence, no longer holds. Every quiz sentence in Action Words now uses its word as a verb.
- No quiz sentence starts with its keyed word now. (5 card sentences do, for example "Squeeze the lemon to get the juice out." The game does not use a card sentence for Fill the Blank.)
- Quiz sentences are 13.2 words on average and 17 at most (13 and 18 after the first pass). The shortest is 8 words.
- `check_blanks.py` lists 6 Grade 2 questions now (8 after the first pass). The two that left the list are the smooth and quiet sentences.
- More near-synonym pairs to keep in mind when adding words: busy / noisy, busy / tiny (a small place also fills up), cozy / glad, cozy / fuzzy, bumpy / rocky (in the "rocky ride" sense), stomp / wiggle.

### Still open

- cozy (bed): "my warm bed is so fuzzy that I never want to get up" is a weak rival that this wording does not fully remove. A bed is not covered with hair, and "cold mornings" against "warm bed" points to cozy, but a child thinking of a fuzzy blanket could argue it.
- muddy (socks): the child still has to reason that brown means dirt, not water. Soggy socks are not brown, so the key is the only sound answer, but it is the closest call left in the grade.
- As in the first round, "fits" was judged by reading each new sentence against every other word of the same kind. Nothing was play-tested with children or in the running game.

## Corrections

A third round, done like the first two by an AI editor working from written instructions. No teacher has reviewed it, and nothing was tried with children or played in the running game.

The first two rounds left three problems, set out in [README.md](README.md): some things were changed that nobody asked to have changed, the sentences grew much longer, and the second reader still found questions where another option can be defended. This section records what was done about each in Grade 2. It is the current state: where it disagrees with anything above, this section is right.

### 1. Was anything changed that should not have been?

No, not in Grade 2. The lesson file was compared with `main` value by value. 103 values differ, and every one is a quiz sentence (the second, third or fourth example sentence of a word). The 42 words, their meanings, their kinds, the word-card sentences, the order of words and lessons, and every other question, explanation, passage and writing task are the same as on `main`. Nothing needed restoring.

### 2. Sentence length

The same sentences are read aloud in Say It Out Loud and typed from hearing in Write What You Hear. The limits for this round were taken from the sentences on `main`: no sentence longer than the longest one there, and an average within two words of the average there. Words are counted by splitting the sentence at spaces.

| | Average | Longest | Shortest | Over 14 words |
|---|---|---|---|---|
| On `main` | 8.94 | 14 | 5 | 0 |
| After the second round | 13.23 | 17 | 8 | 49 |
| Now | 10.60 | 14 | 8 | 0 |

Both limits hold: the longest is 14 (the limit is 14) and the average is 1.66 words above `main` (the limit is 2). 122 of the 126 sentences are 12 words or fewer. Three have 13 words and one has 14: the stomp sentence, which had 14 words on `main` too.

| Lesson | Average on `main` | After the second round | Now |
|---|---|---|---|
| Same and Opposite | 9.67 | 12.12 | 10.38 |
| Around My Neighbourhood | 8.71 | 13.75 | 10.92 |
| Action Words | 9.28 | 12.82 | 10.54 |
| Touch, Taste and Weather Words | 8.31 | 14.00 | 10.62 |

86 sentences were rewritten. 85 are shorter than they were, and one is a word longer (gloomy, in part 3). The other 40 were left: the 23 that are still as on `main`, and 17 from the earlier rounds that were already short and sound.

The game still draws the wrong options by chance from every word of the same kind in the grade, and this file cannot choose them, so a short sentence still has to shut out all 26 other adjectives or all 14 other verbs. The words were saved in four ways:

- **One clue, not two.** Many sentences carried a clue and then a second one ("so prickly that it poked my finger when I picked it up"). The one that decides is kept.
- **No scene-setting.** "On the walk home from school", "in the story" and "on game nights" told the child nothing about the missing word.
- **No card meaning spelled out.** Some sentences held the word's meaning nearly word for word ("with little flashes of light", "wash off the wet dirt", "thin ice on every puddle"). That gave the answer away in Meaning Match as well as costing words.
- **The contrast does the work.** "One stone felt bumpy, but the other felt smooth." and "Ali is quiet in class but very loud at recess." need nothing more.

### 3. What the second reader still reported

The reader's six points are in [README.md](README.md). The reader's own wordings for the first four are 15 to 17 words, over the limit, so shorter sentences on the same idea were written.

| Reader's point | Decision | Sentence now |
|---|---|---|
| smooth, clear fault: "smooth and flat like glass" lets sparkling in | Fixed | One stone felt bumpy, but the other felt smooth. |
| rocky, minor: the result was a sound (hooves clicking), so quiet fits | Fixed | The path was so rocky that stones rolled under our feet. |
| friendly, minor: "never growls" is about noise, so quiet fits | Fixed | Our puppy is friendly to everyone and lets them pet it. |
| muddy, minor: "in the rain" invites soggy | Fixed | My white socks were so muddy that they looked dark brown. |
| gloomy, lesson fit (no other word fits): two of the three questions are about feelings and none is about weather | Fixed in one sentence | Dark clouds made the afternoon so gloomy that we needed a lamp. |
| sparkling, wording (no other word fits): "I cleaned my room until the window was sparkling." | Left | Unchanged |

- **gloomy.** The three questions are now one for weather (this one), one for a place (the basement) and one for a feeling (Liam). The sentence on `main` was about weather too ("A sunny song can cheer up a gloomy day."); the first round turned it into a feeling.
- **sparkling.** The sentence is the one on `main`, and no other word fits it. This round changed original sentences only where a second answer can be defended, so it stays. The reader's wording is there for the owner to take: "I wiped the dirty window until it was sparkling in the sun."

### Every sentence changed in this round

"Words" gives the length on `main`, after the second round, and now. Each new sentence was read against every other word of its kind in the grade.

#### Same and Opposite (12 changed)

| Word | Before this correction | Now | Words: `main`, before, now | Note |
|---|---|---|---|---|
| huge | A blue whale is so huge that it is longer than two school buses. | A blue whale is huge, longer than two school buses. | 12, 14, 10 | Trimmed; the clue is the same. |
| huge | We built a snow fort so huge that the whole class fit inside. | Our snow fort was so huge that the class fit inside. | 9, 13, 11 | Trimmed; the clue is the same. |
| huge | Dad's pot of soup was huge, much too big for our family to finish. | The pot of soup was huge, too big to finish. | 11, 14, 10 | Trimmed; the clue is the same. |
| tiny | The seed was so tiny that I could hardly see it in my hand. | The seed was tiny, smaller than a grain of rice. | 9, 14, 10 | New clue. "could hardly see it" let muddy or sandy be argued; "smaller than a grain of rice" takes only a size word. |
| tiny | I wrote in tiny letters so my whole name would fit in the small box. | I wrote in tiny letters to fit my name in the box. | 13, 15, 12 | Trimmed; the clue is the same. |
| quick | Zara is a quick runner, so she won the race at recess. | Zara is a quick runner, so she won the race. | 8, 12, 10 | Trimmed; the clue is the same. |
| shout | When our team scores, fans shout the players' names so loudly that my ears hurt. | Fans shout our team's name so loudly that my ears hurt. | 10, 15, 11 | Trimmed. You cannot stomp or giggle a name, and "so loudly" rules out whisper. |
| noisy | Loud music made our neighbours' party so noisy that I had to cover my ears. | Loud music made the party so noisy that I covered my ears. | 9, 15, 12 | Trimmed; "Loud music" is kept. |
| noisy | The washing machine is so noisy when it spins that we cannot hear the TV. | The washing machine is so noisy that we cannot hear the TV. | 8, 15, 12 | Trimmed; the clue is the same. |
| chilly | Put on a sweater if you feel chilly in the house. | Put on a sweater if you feel chilly. | 9, 11, 8 | Trimmed; the clue is the same. |
| chilly | Even on a hot day, the lake water felt chilly and made me shiver. | Even on a hot day, the lake water felt chilly. | 10, 14, 10 | Trimmed. "Even on a hot day" calls for a cold word and rules out frosty; the shiver was not needed. |
| chilly | It was not freezing, but my hands got chilly, so I warmed them in my pockets. | It was not freezing, but my hands still got chilly. | 9, 16, 10 | Trimmed. "not freezing, but ... still" keeps frosty out. |

#### Around My Neighbourhood (20 changed)

| Word | Before this correction | Now | Words: `main`, before, now | Note |
|---|---|---|---|---|
| leafy | One branch had no leaves at all, but the other was leafy and green. | One branch had no leaves, but the other was leafy and green. | 10, 14, 12 | Trimmed; the clue is the same. |
| leafy | Our street is leafy all summer, but in the fall the trees are bare. | Our trees are leafy in summer but bare in winter. | 9, 14, 10 | Trimmed. Leafy against bare, summer against winter. |
| busy | At recess, the playground gets so busy that kids line up for every swing. | The playground gets so busy that kids line up to swing. | 9, 14, 11 | Trimmed; the clue is the same. |
| busy | At the parade, the sidewalk got so busy that I could not see past the people. | The pool got so busy that there was no room to swim. | 9, 16, 12 | New place, a pool for the parade sidewalk. "got" rules out tiny, and no room to swim is about people, not sound. |
| busy | The hockey arena is so busy on game nights that it is hard to find a seat. | The arena got so busy that every seat was taken. | 8, 17, 10 | Trimmed. "got" rules out tiny (a small arena has few seats too). |
| muddy | The dog's paws were so muddy that they left brown prints on the clean floor. | The dog's paws were so muddy that they left brown prints. | 7, 15, 11 | Trimmed; the clue is the same. |
| muddy | After soccer in the rain, my white socks were so muddy that they looked brown. | My white socks were so muddy that they looked dark brown. | 10, 15, 11 | Reader's fault, fixed. "in the rain" invited soggy. The rain is gone, and "dark brown" is dirt, not water or sand. |
| muddy | Your boots are muddy, so wash off the wet dirt before you come in. | Your boots are muddy, so wash off the dirt outside. | 8, 14, 10 | Trimmed. "wet dirt" was the card meaning word for word; "dirt" is enough. |
| quiet | Ali is quiet in class, but he is the loudest kid at recess. | Ali is quiet in class but very loud at recess. | 12, 13, 10 | Trimmed. Quiet against loud. |
| friendly | The bus driver is friendly to every kid and always waves hello. | The bus driver is friendly to every kid and waves hello. | 8, 12, 11 | Trimmed; the clue is the same. |
| friendly | Our new puppy is friendly to everyone it meets and never growls. | Our puppy is friendly to everyone and lets them pet it. | 9, 12, 11 | Reader's fault, fixed. "never growls" was a clue about noise and let quiet in. Letting people pet it is about being nice, not about sound. |
| friendly | Be friendly to the new student. Say hello and ask her to play. | Be friendly to the new student and ask her to play. | 11, 13, 11 | Trimmed to one sentence; the clue is the same. |
| rocky | The beach was rocky, not sandy, and the hard stones hurt our bare feet. | The beach was rocky, not sandy, and the stones hurt our feet. | 7, 14, 12 | Trimmed; "not sandy" and the stones are kept. |
| rocky | The mountain path was so rocky that the goat's hooves clicked on stone at every step. | The path was so rocky that stones rolled under our feet. | 9, 16, 11 | Reader's fault, fixed. Hooves clicking was a sound and let quiet in. Stones rolling under feet are seen and felt, not heard. |
| rocky | The field was so rocky that the farmer's shovel hit a stone every time she dug. | The field was so rocky that my shovel kept hitting stones. | 10, 16, 11 | Trimmed; the clue is the same. |
| sandy | My towel was so sandy that it left a little pile of sand on the car seat. | My towel was so sandy that it left sand in the car. | 10, 17, 12 | Trimmed; the clue is the same. |
| sandy | The turtle's shell was sandy after she dug her nest on the dry beach. | The turtle's shell was sandy after she dug on the dry beach. | 7, 14, 12 | Trimmed; "dry beach" is kept, which rules out muddy, damp and soggy. |
| sandy | My feet were so sandy after the beach that I had to brush them off. | My feet were so sandy after the beach that I brushed them off. | 8, 15, 13 | Trimmed; the clue is the same. |
| sparkling | Fresh snow was sparkling like a million little stars in the morning sun. | Fresh snow was sparkling like little stars in the sun. | 8, 13, 10 | Trimmed; the clue is the same. |
| sparkling | Mom's earrings were sparkling with little flashes of light as she danced at the wedding. | Mom's earrings were sparkling in the light at the wedding. | 7, 15, 10 | "with little flashes of light" was the card meaning word for word. "in the light" is enough. The dancing went, so wobbly has no support. |

#### Action Words (21 changed)

| Word | Before this correction | Now | Words: `main`, before, now | Note |
|---|---|---|---|---|
| tumble | Clowns trip on their big shoes and tumble to the ground to make us laugh. | Clowns trip on their big shoes and tumble to the ground. | 9, 15, 11 | Trimmed; the clue is the same. |
| giggle | The funny puppet made us giggle, and our little laughs grew into big ones. | The puppet was so funny that we began to giggle. | 8, 14, 10 | New clue in fewer words: "so funny" calls for a laughing word. |
| giggle | Try not to giggle during the play, even when you feel a laugh coming. | Try not to giggle when you feel a laugh coming. | 11, 14, 10 | Trimmed; the clue is the same. |
| whisper | My voice was very soft, but Mom still heard me whisper goodnight to my cat. | Mom could hardly hear me whisper goodnight to my cat. | 8, 15, 10 | "could hardly hear" rules out shout. "very soft" was nearly the card meaning. |
| toss | Dad likes to toss a pancake up in the air and catch it in the pan. | Dad can toss a pancake and catch it in the pan. | 8, 16, 11 | Trimmed; the clue is the same. |
| toss | We toss a stick into the pond, and our dog swims out to get it. | We toss a stick for our dog to fetch. | 10, 15, 9 | Trimmed. A stick to fetch has to be thrown; it cannot be sprinkled. |
| peek | The chipmunk poked its head out of its hole to peek around for danger. | The chipmunk poked its head out to peek around for danger. | 9, 14, 11 | Trimmed; the clue is the same. |
| stomp | The giant in the story liked to stomp his big feet so hard that the ground shook. | The giant would stomp his feet so hard that the ground shook. | 11, 17, 12 | Trimmed; the clue is the same. |
| stomp | When I am angry, I stomp my feet loudly, then I take a deep breath. | When I am angry, I stomp my feet loudly, then take a deep breath. | 14, 15, 14 | One word shorter ("then take"), 14 words as on `main`. "loudly" stays because it rules out wiggle. |
| stomp | Kids lift their boots high and stomp down hard to crack the ice on frozen puddles. | We stomp our boots on frozen puddles to crack the ice. | 9, 16, 11 | Trimmed. Frozen puddles cannot be splashed, and "our boots" rules out tumble. |
| munch | Horses munch hay for breakfast in the barn all winter. | Horses munch hay for breakfast in the barn. | 8, 10, 8 | Trimmed; the clue is the same. |
| munch | On the walk home from school, I munch an apple until only the core is left. | I munch an apple until only the core is left. | 10, 16, 10 | Trimmed; the clue is the same. |
| splash | Don't kick the water so hard, or you will splash everyone in the pool! | Don't kick so hard, or you will splash everyone in the pool! | 6, 14, 12 | Trimmed; the clue is the same. |
| splash | The ducks flap hard in the pond and splash so much water that I get soaked. | Ducks flap hard and splash so much water that I get soaked. | 9, 16, 12 | Trimmed; "flap hard" and "so much water" are kept. |
| splash | I jump in the puddle with both boots to splash water as high as I can. | I jump in puddles to splash water high in the air. | 10, 16, 11 | Trimmed. Water sent high cannot be sprinkled. |
| gallop | The kids gallop around the gym like ponies in a race to see who is fastest. | The kids gallop around the gym like ponies in a race. | 8, 16, 11 | Trimmed. A race needs a running word. |
| gallop | Wild horses gallop so fast down the dirt road that no one can catch them. | Wild horses gallop so fast that no one can catch them. | 8, 15, 11 | Trimmed; the clue is the same. |
| gallop | When the bell rings, my dog likes to gallop to the door as fast as a racehorse. | My dog will gallop to the door like a fast horse. | 12, 17, 11 | Trimmed; the clue is the same. |
| sprinkle | Hold your fingers over the card and sprinkle glitter down slowly, like falling snow. | I pinch some glitter and sprinkle it slowly over my card. | 7, 14, 11 | Trimmed. A pinch dropped slowly over a card is sprinkled, not tossed. |
| squeeze | When Grandma hugs me, her arms squeeze me so tight that I can hardly move. | When Grandma hugs me, her arms squeeze me tight. | 9, 15, 9 | Trimmed; the clue is the same. |
| squeeze | I squeeze the sides of the glue bottle hard to push the last drop out. | I squeeze the glue bottle hard to push a drop out. | 10, 15, 11 | Trimmed; the clue is the same. |

#### Touch, Taste and Weather Words (33 changed)

| Word | Before this correction | Now | Words: `main`, before, now | Note |
|---|---|---|---|---|
| soggy | Rain soaked our tent, and it got so soggy that water dripped on our heads. | Rain soaked our tent until it was soggy and dripping. | 8, 15, 10 | Trimmed. "soaked" and "dripping" contradict damp. |
| soggy | The paper towel was soggy, not just damp, and it fell apart in my hand. | The paper towel was soggy, not just damp, and it fell apart. | 8, 15, 12 | Trimmed; the clue is the same. |
| soggy | Crackers get soggy in soup, but they stay crunchy in the box. | Crackers get soggy in soup but stay crunchy in the box. | 9, 12, 11 | Trimmed; the clue is the same. |
| frosty | The grass was so frosty this morning that it looked like someone had painted it white. | The grass was so frosty that it looked white. | 9, 16, 9 | Trimmed; the clue is the same. |
| frosty | The morning was not just chilly. It was frosty, with thin ice on every puddle. | It was not just chilly but frosty, with ice on every puddle. | 9, 15, 12 | Trimmed to one sentence. "not just chilly" is kept; "thin ice" was the card's own wording. |
| frosty | On the coldest morning of winter, the windshield was frosty, so Dad scraped off the ice. | The windshield was frosty, so Dad scraped off the ice. | 10, 16, 10 | Trimmed. Scraping off ice still needs frosty. |
| cozy | Snow fell outside, but the fire in the stove kept the cabin cozy and warm. | Snow fell outside, but the fire kept the cabin cozy. | 10, 15, 10 | Trimmed. "and warm" went, so "warm and fuzzy" is not invited at all. |
| cozy | The house was cold, but the basket of warm laundry was cozy, so my cat slept there. | The house was cold, but the warm laundry basket was cozy. | 10, 17, 11 | Trimmed. The blank still describes the basket, not the cat. |
| cozy | On cold mornings, my warm bed is so cozy that I never want to get up. | On cold mornings, my warm bed is too cozy to leave. | 7, 16, 11 | Trimmed. The weak fuzzy rival noted under "Still open" is unchanged. |
| crunchy | Dry fall leaves feel crunchy under my boots and break into little bits. | Dry leaves feel crunchy under my boots and break into bits. | 8, 13, 11 | Trimmed; the clue is the same. |
| crunchy | Grandma's toast was so crunchy that crumbs flew when I took a bite. | Grandma's toast was so crunchy that crumbs flew at every bite. | 6, 13, 11 | Trimmed; the clue is the same. |
| sticky | The table was so sticky from spilled syrup that my paper stuck to it. | Syrup made the table so sticky that my paper stuck to it. | 8, 14, 12 | Trimmed; the syrup is kept, because paper also clings to a damp table. |
| sticky | Tape is sticky on one side, so it holds the paper on the wall. | Tape is sticky on one side, so it holds paper up. | 6, 14, 11 | Trimmed; the clue is the same. |
| sticky | Chewing gum is sticky, so it is hard to pull off the bottom of your shoe. | Gum is so sticky that it stays on your shoe. | 9, 16, 10 | Trimmed; the clue is the same. |
| bumpy | A frog's skin is smooth, but a toad's skin is bumpy with little lumps all over. | A frog is smooth, but a toad is bumpy with little lumps. | 5, 16, 12 | Trimmed; the clue is the same. |
| bumpy | Tree roots stuck up all along the trail and made it bumpy for our bikes. | Big tree roots made the trail bumpy for our bikes. | 8, 15, 10 | Trimmed. Roots, not rocks. |
| bumpy | The pond ice was so bumpy that my skates bounced and I nearly fell. | The pond ice was so bumpy that my skates bounced. | 11, 14, 10 | Trimmed; the clue is the same. |
| prickly | The rose stem is so prickly that it poked my finger when I picked it up. | The rose stem was so prickly that it poked my finger. | 7, 16, 11 | Trimmed; the clue is the same. |
| prickly | My wool sweater feels prickly on my neck, like lots of tiny pins. | My wool sweater feels prickly, like tiny pins on my neck. | 8, 13, 11 | Trimmed; the clue is the same. |
| prickly | The berry bush was so prickly that it scratched my arms when I reached in. | The berry bush was so prickly that it scratched my arms. | 7, 15, 11 | Trimmed; the clue is the same. |
| breezy | It was so breezy at the beach that the pages of my book kept turning by themselves. | It was so breezy that the pages of my book kept turning. | 9, 17, 12 | Trimmed; the clue is the same. |
| breezy | Hold on to your hat! It is so breezy up here that it might blow away. | It is so breezy that my hat might blow away. | 10, 16, 10 | Trimmed; the clue is the same. |
| breezy | It was not a windy day, just breezy enough to dry the clothes on the line. | It was not windy, just breezy enough to dry the clothes. | 8, 16, 11 | Trimmed; "not windy, just" is kept. |
| gloomy | When I feel gloomy, a sunny song can cheer me up. | Dark clouds made the afternoon so gloomy that we needed a lamp. | 9, 11, 12 | Reader's point on lesson fit. Back to the weather sense of the card and of the sentence on `main` ("a gloomy day"). Needing a lamp is about dark, so chilly and damp do not fit. One word longer. |
| damp | Squeeze the water out of the cloth until it is just damp, then wipe the counter. | Squeeze the cloth until it is just damp, not dripping. | 7, 16, 10 | Trimmed. "not dripping" rules out soggy. |
| damp | The grass is only damp, not soaked, because the rain was very light. | The grass is only damp, not soaked, after the light rain. | 7, 13, 11 | Trimmed; the clue is the same. |
| damp | My clean socks were almost dry but still damp, so I hung them up again. | My clean socks were almost dry but still damp. | 12, 15, 9 | Trimmed; "clean" and "almost dry but still" are kept. |
| fuzzy | My slippers are so fuzzy that they look like two furry little animals. | My slippers are so fuzzy that they look like furry animals. | 8, 13, 11 | Trimmed; the clue is the same. |
| smooth | One stone was bumpy, but the other was smooth and flat like glass. | One stone felt bumpy, but the other felt smooth. | 8, 13, 9 | Reader's clear fault, fixed. "and flat like glass" let sparkling in: "flat" already answered "bumpy", and glass is shiny. Now the blank itself has to answer "bumpy", and "felt" is touch, not shine. |
| smooth | A baby's cheek feels smooth, with no bumps or hairs on it at all. | A baby's cheek feels smooth, with no bumps or hairs. | 7, 14, 10 | Trimmed; the clue is the same. |
| smooth | Rub the rough wood with sandpaper until it is smooth, with no bumps left. | Dad rubbed the rough wood until it felt smooth. | 7, 14, 9 | Trimmed. "sandpaper" went, so sandy is not invited, and "felt" rules out sparkling. |
| wobbly | The new calf's long legs were so wobbly that it swayed and nearly tipped over. | The calf's legs were so wobbly that it swayed and nearly fell. | 8, 15, 12 | Trimmed; the clue is the same. |
| wobbly | On my first skate, I felt so wobbly that I held Mom's hand to stay up. | I was so wobbly on skates that I could hardly stand. | 9, 16, 11 | Trimmed. Hardly able to stand needs wobbly. |

### What this changes in the notes above

- The opening line of this file was rewritten to give the present counts.
- The tables above are the history. The sentence in the lesson file is the one in the "Now" column of this section or, for the 40 sentences not listed here, the last one given above.
- "For the owner" says the quiz sentences are 13 words on average and 18 at most, and "Second round" says 13.2 and 17. They are now 10.6 and 14.
- "Second round" says `check_blanks.py` lists 6 Grade 2 questions. It lists 11 now (31 on `main`). The five new ones are the puppet (giggle), the stick (toss), the grass (frosty), the gum (sticky) and the skates (wobbly). All five were read and judged sound. The checker counts clue words, so it lists short sentences more often, whatever they mean.
- "Still open" lists muddy (socks). That one is closed by the fix in part 3. cozy (bed) is still open, as below.
- Still true: every quiz sentence in Action Words uses its word as a verb, no quiz sentence starts with its keyed word, and each holds its word exactly once. One sandy sentence still has "sand" in it (the towel) and one leafy sentence still has "leaves" (the branch), as the first reader allowed.

### Still open

- **Stored wrong options are still the real fix.** With a short list of wrong options stored for each sentence, most of these could go back to their length on `main`. That needs a change to `vocab_items` in `server.py` and to `validate_content.py`, which were outside this round.
- **Near pairs now rest on one clue each.** chilly / frosty, damp / soggy, rocky / bumpy, busy / noisy and toss / sprinkle are kept apart by a single clue where the long sentences used two. The answer is still the only sound one, but the child has to read that clue.
- **chilly (sweater):** "Put on a sweater if you feel chilly." keeps frosty out only by its card meaning (a person is not covered with thin ice), as it did before.
- **muddy (boots):** "wash off the dirt" keeps sandy out only if the child does not count sand as dirt.
- **cozy (bed):** "my warm bed is too fuzzy to leave" is still a weak rival, as the second round noted.
- **sparkling (window):** the wording point in part 3.
- **Hard words for dictation.** Write What You Hear marks every word for spelling. cinnamon, caterpillar, spinach and vegetables came in with the first round, in sentences that were short and sound and so were left. woodpecker, windshield and lettuce are on `main`.
- As before, "fits" was judged by reading. Nothing was tried with children, played in the running game or heard in its voice, and Meaning Match, Spell It, Say It Out Loud and Write What You Hear were not played with the new sentences.

### Checks

| Command | Result |
|---|---|
| `python validate_content.py` | OK: 8 file(s) valid |
| `python check_blanks.py` | Grade 2: 11 of 126 to review first (6 after the second round, 31 on `main`); 120 have rivals, unchanged |
| the length check below | 8.94 and 14 on `main`, 10.60 and 14 now; both limits hold |

The length check, run from the project folder:

```python
import json, subprocess
show = subprocess.run(["git", "show", "main:curriculum/grade_2.json"], capture_output=True, check=True)
old = json.loads(show.stdout.decode("utf-8"))
new = json.load(open("curriculum/grade_2.json", encoding="utf-8"))
def lengths(grade):
    return [len(s.split()) for u in grade["units"] for w in u.get("words", []) for s in w[2][1:]]
a, b = lengths(old), lengths(new)
print(f"main {sum(a) / len(a):.2f} and {max(a)}; now {sum(b) / len(b):.2f} and {max(b)}")
assert max(b) <= max(a) and abs(sum(b) / len(b) - sum(a) / len(a)) <= 2
```

The same script was used with a second check, that the two files differ only in quiz sentences: it walks both files value by value and fails if any value that differs is not the second, third or fourth example sentence of a word.

## Final read

After the Corrections, and after the change to the game that [README.md](README.md) calls step 7 (the `too_close` pairs), a separate AI reader read the 103 Grade 2 quiz sentences that differ from `main`, and looked again at what the README and this file list as open. Of the 23 sentences that are as on `main`, only the sparkling sentence named below was looked at; the reader says the other 22 were not read against the other words. The reader reported 10 faults: 4 rated "clear" and 6 rated "arguable". An AI editor (Claude) then checked each clear fault and the reader's new sentence for it, and applied all 4. The 6 arguable points were not applied; they are listed below for the owner. No teacher has read any of this, nothing was tried with children, and the new sentences were not played in the running game or heard in its voice.

Where this section disagrees with anything above it, this section is current.

### Changed (4)

For each clear fault the editor checked first that the fault is real, and then checked the reader's sentence without relying on the reader: the word is in it exactly once; it was read with every other word of the same kind that the game can offer in the blank (a script printed each of those sentences), and none of them makes sense; the English is natural and true; it has no quoted word and no figure; and it is no longer than the grade's limit of 14 words. All 4 passed, so each wording is the reader's; no sentence had to be written again and none was rejected. Sentences are shown as they are stored, with the answer in them.

- **leafy** (Around My Neighbourhood)
  - Old: Lettuce and spinach are leafy vegetables, but carrots are roots.
  - New: The little bush was so leafy that it hid the bird's nest.
  - Why: The fault is real. It is a dictation fault, not a second answer. Write What You Hear passes at 80. A child who types the old sentence with lettuce, spinach and vegetables misspelled and the other seven words right scores 70 (run with the logic of `read_score` in `server.py`). The clue also needed the child to know that carrots are roots. The new sentence has no hard word. Read with each of the 26 other describing words: "little" shuts out huge, and none of the rest makes a bush hide a nest. The nearest are prickly (the grade has a prickly berry bush) and frosty, and neither hides anything. "Bird's" has to be typed with its apostrophe to count; a child who types "birds" and gets the rest right scores 92. 10 words to 12.
- **quiet** (Around My Neighbourhood)
  - Old: Shh! Please be quiet, because noise will wake the baby.
  - New: Please be quiet, because noise will wake the baby.
  - Why: The fault is real. `read_score` counts "shh" as a word, so a child who says or types every other word scores 90 and is told to check "shh" (run by script, also with the spelling "Sh"). Nothing else in the sentence changed. Read with each of the 26: only quiet is explained by "because noise will wake the baby". 10 words to 9.
- **fuzzy** (Touch, Taste and Weather Words)
  - Old: A peach has fuzzy skin, covered with tiny soft hairs.
  - New: An apple feels smooth, but a peach feels fuzzy like a kitten.
  - Why: The fault is real. "Covered with tiny soft hairs" is the card's meaning nearly word for word ("covered with short, soft hair"), so Meaning Match could be answered by matching the wording. The new sentence shows the word by touch. Read with each of the 26: "but" shuts out smooth, and no other word says how a peach feels "like a kitten". 10 words to 12.
- **smooth** (Touch, Taste and Weather Words)
  - Old: A baby's cheek feels smooth, with no bumps or hairs.
  - New: My desk feels smooth, not rough like tree bark.
  - Why: The fault is real. "With no bumps" is the card's own wording ("flat and even, with no bumps"), and "no hairs" on a baby's cheek was there only to keep fuzzy out. Read with each of the 26: only smooth is the opposite of rough. A desk can also feel sticky, wobbly or damp, and each of those makes a correct sentence, but then "not rough like tree bark" answers nothing, so they were judged not to fit. This is the closest call of the four. Two of the three smooth questions now turn on rough (the other is "Dad rubbed the rough wood until it felt smooth."). 10 words to 9.

### For the owner: the reader's arguable points (6, not applied)

These sentences were not changed. Each entry gives the sentence as it is in the lesson file, the reader's point in the reader's own words, and the reader's suggested sentence. The editor did not judge these points and did not read the suggested sentences against the other words. A script checked their form only: each holds its word exactly once and not as the first word, has no quoted word and no figure, is not already in the grade, and is within 14 words. If all 6 were taken, the average and the longest sentence would be 10.65 and 14 words, so both length limits would still hold. Where a point says "above" or "first entry", it means the reader's own list, which had the clear faults first.

1. **soggy** (Touch, Taste and Weather Words)
   - Sentence now: Rain soaked our tent until it was soggy and dripping.
   - Reader's point: The corrections cut "so soggy that water dripped on our heads" down to "soggy and dripping". chilly, muddy and gloomy, which round 1 named as rivals for the tent, each make a sensible sentence again ("Rain soaked our tent until it was chilly and dripping."). soggy is still the best fit, so this is a defensible second answer, not a wrong key.
   - Reader's suggestion: Rain made our tent so soggy that water dripped inside.
2. **muddy** (Around My Neighbourhood)
   - Sentence now: Your boots are muddy, so wash off the dirt outside.
   - Reader's point: sandy can be defended by a child who counts sand as dirt: "Your boots are sandy, so wash off the dirt outside." grade_2.md lists this as still open. A new sentence closes it: sand does not dry hard.
   - Reader's suggestion: Your boots are muddy, so wash them before the dirt dries hard.
3. **gallop** (Action Words)
   - Sentence now: My dog will gallop to the door like a fast horse.
   - Reader's point: "like a fast horse" is not natural English (the word is racehorse, which round 2 had), and it is the card meaning reordered ("to run fast, like a horse"), so Meaning Match is given away. No rival fits. Rated arguable because the other two gallop sentences also carry horses and speed.
   - Reader's suggestion: My dog will gallop to the door like a racehorse.
4. **sprinkle** (Action Words)
   - Sentence now: I shake the jar to sprinkle a little cinnamon on my toast.
   - Reader's point: cinnamon is too hard to spell from hearing in Grade 2. It is one word in 12, so the child can still pass, which is why this is arguable. No rival fits. grade_2.md lists it as still open under hard words for dictation; a new sentence closes it.
   - Reader's suggestion: I shake the jar to sprinkle a little salt on my egg.
5. **fuzzy** (Touch, Taste and Weather Words)
   - Sentence now: The caterpillar was fuzzy all over, like a tiny teddy bear.
   - Reader's point: caterpillar is too hard to spell from hearing in Grade 2. It is one word in 11, so the child can still pass. No rival fits. grade_2.md lists it as still open under hard words for dictation; a new sentence closes it.
   - Reader's suggestion: The puppy was fuzzy all over, like a tiny teddy bear.
6. **sparkling** (Around My Neighbourhood)
   - Sentence now: I cleaned my room until the window was sparkling.
   - Reader's point: This is the one Grade 2 fault the README lists as still open. The sentence is as on main, so it is not one of the 103 counted. Cleaning a room does not end when the window sparkles; no rival fits. A new sentence closes it: the earlier reader's wording, checked here against all 26 rivals. The other items grade_2.md lists as open: chilly (sweater) and the pairs chilly / frosty, damp / soggy, rocky / bumpy are closed by too_close and need no new sentence; the busy / noisy and toss / sprinkle sentences read as sound; cozy (bed) needs no change, because "too fuzzy to leave" is not a sensible sentence; muddy (boots), cinnamon, caterpillar, spinach and vegetables are closed by the replacements above. Not checked: nothing was played in the game or heard in its voice, and the other 22 sentences that are as on main were not read against their rivals.
   - Reader's suggestion: I wiped the dirty window until it was sparkling in the sun.

### What this changes in the notes above

- "Still open: Hard words for dictation". Spinach and vegetables are gone, and so is lettuce, which is in no lesson of the grade now. Cinnamon and caterpillar are still in the quiz sentences. Woodpecker and windshield are as on `main`.
- The reader's sparkling point above says that muddy (boots), cinnamon and caterpillar "are closed by the replacements above". Those three replacements are suggestions in this list and were not applied, so the three items are still open. The same point says the pairs chilly / frosty, damp / soggy and rocky / bumpy are closed by `too_close`; that was done after the Corrections (see the README).
- Counts. 103 quiz sentences differ from `main` and 23 are as they were, as before: all four sentences changed here already differed.
- The average is 10.62 words (10.60 before this read, 8.94 on `main`) and the longest sentence is 14 words.
- Still true: no quiz sentence starts with its keyed word, and each holds its word exactly once.

### Checks for the final read

| Command | Result |
|---|---|
| `python validate_content.py` | OK: 8 file(s) valid. The other grades were being edited at the same time; for Kindergarten to Grade 3 alone it gives OK: 4 file(s) valid. |
| `python check_blanks.py` | Grade 2: 11 of 126 to review first and 120 with rivals, both as before this read |
| the script that applied the changes | replaces each sentence in place and stops unless the old sentence is found exactly once |
| a second script | compared with the file before this read, 4 quiz sentences differ and nothing else, and the line endings are as they were; each quiz sentence holds its word exactly once and none holds a figure; no sentence is used twice in the grade; the longest sentence is 14 words (limit 14); the average is 10.62, which is 1.68 above the 8.94 on `main` (allowed: 2) |

To see the length figures, run this from the project folder. It prints `126 10.62 14`:

```
python -c "import json;g=json.load(open('curriculum/grade_2.json',encoding='utf-8'));L=[len(s.split()) for u in g['units'] for w in u.get('words',[]) for s in w[2][1:]];print(len(L),round(sum(L)/len(L),2),max(L))"
```

Not done: `python test_game.py` was not run for this read, and nothing was played in the game.
