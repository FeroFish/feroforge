"""Builds the Flintwater guide and news post. Shares the header, menu and footer from pages.py.
Run:  python3 tools/flintwater_pages.py"""
from pathlib import Path
src = (Path(__file__).resolve().parent / "pages.py").read_text()
exec(src.split("# ---------------------------------------------------------------------------")[0])  # HEAD, FOOT, page(), VERSION


def fig(name, alt, caption):
    return (f'<figure class="shot wide"><img src="/assets/flintwater/{name}.webp" alt="{alt}" width="1280" height="720" loading="lazy">'
            f'<figcaption>{caption}</figcaption></figure>')


TABS = """<nav class="guidetabs" aria-label="Flintwater"><a href="/guides/flintwater/"{a}>How to play</a><a href="/news/flintwater-ink-and-wash/"{b}>Development notes</a><a href="/#flintwater">Development log</a><a href="/flintwater/" class="playlink">Play Flintwater ↗</a></nav>"""

guide = TABS.format(a=' aria-current="page"', b="") + f"""
<div class="eyebrow">FLINTWATER · GUIDE</div>
<h1>How to play Flintwater</h1>
<p class="lead">Flintwater is a stone age survival game painted in ink and wash. You wake on the shore of an old pond with nothing but your hands. Gather, fish, hunt and build your way to a real home, then set out across a valley where every animal is busy living its own life.</p>
<p class="byline">By FeroForge · December 20, 2026 · About a 10 minute read</p>

<div class="toc"><strong>On this page</strong><a href="#start">Your first day</a><a href="#controls">Controls</a><a href="#alive">Staying alive</a><a href="#fighting">Fighting</a><a href="#caves">Caves</a><a href="#growing">Levels, perks and relics</a><a href="#tools">Tools and crafting</a><a href="#brewing">Brewing and poison</a><a href="#fences">Fences and gates</a><a href="#cooking">Cooking</a><a href="#paths">Paths and tall grass</a><a href="#bees">Bees and honey</a><a href="#village">Your village</a><a href="#fishing">Fishing</a><a href="#boats">Docks and boats</a><a href="#valley">The six lands</a><a href="#wildlife">Wildlife</a><a href="#hunting">Hunting with the wind</a><a href="#archery">Archery</a><a href="#wolf">From wolf to dog</a><a href="#stews">Stews</a><a href="#legends">Legends</a><a href="#journey">Goals and stats</a><a href="#saves">Saving</a></div>

<h2 id="start">Your first day</h2>
<ol>
<li>Choose who you are, the hunter or the huntress. They play exactly the same, and you can change later in the menu.</li>
<li>Snap loose branches off trees, knock stones off boulders and pull grass. That is all your bare hands can do.</li>
<li>Open <strong>Craft</strong> and make a wooden axe and a wooden pick. Now whole trees and boulders are yours.</li>
<li>Build a fire ring, then a shelter. There's no cave to run home to any more, so do it before dark.</li>
<li>Dig a dark soil mound for worms, walk to the pond and click the water to cast. Cook your catch by clicking the fire.</li>
<li>Drink at the water's edge (<kbd>Q</kbd>), and sleep in your shelter until morning.</li>
</ol>
<p>The goal box in the corner always shows a good next step. Click it to see the whole list. Small hint cards explain new things as they come up; turn them off on the card, or on and off under <strong>Hints</strong> in the menu.</p>
<p>If the game runs slowly on your device, or you want to save battery, open the menu and set <strong>Graphics</strong> to Light.</p>

<h2 id="controls">Controls</h2>
<p>Flintwater plays best on a computer with a mouse and keyboard, and it also works on phones and tablets: tap to walk, gather, build and fish.</p>
<table class="stats"><thead><tr><th>Action</th><th>Control</th></tr></thead><tbody>
<tr><td>Walk, or row a boat</td><td>WASD, arrow keys, or click</td></tr>
<tr><td>Run</td><td>Hold Shift</td></tr>
<tr><td>Sneak</td><td>Z: tap to stay low, or hold</td></tr>
<tr><td>Call deer, shake the shell rattle</td><td>Y and P, once you have made them</td></tr>
<tr><td>Use, gather, fish</td><td>Click it, or press E. Hold E to carry on with the next thing.</td></tr>
<tr><td>Strike</td><td>Click, or press E with an enemy in reach</td></tr>
<tr><td>Roll away</td><td>Space</td></tr>
<tr><td>Change weapon</td><td>Tab, or 1 to 5</td></tr>
<tr><td>Drink or refill</td><td>Q</td></tr>
<tr><td>Craft, pack, map, journey, village, skills</td><td>C, B, M, J, L and K</td></tr>
<tr><td>Ready or lower the bow</td><td>G, then hold to draw and let go to shoot</td></tr>
<tr><td>Change bait or arrows</td><td>F</td></tr>
<tr><td>Board or leave a boat</td><td>X</td></tr>
<tr><td>Hand torch</td><td>T</td></tr>
<tr><td>Dog command, dog whistle</td><td>V and N</td></tr>
<tr><td>Turn what you are placing</td><td>R, or the mouse wheel</td></tr>
<tr><td>Move, turn or pick up a building</td><td>Right-click it, or click it and choose Move</td></tr>
</tbody></table>

<h2 id="alive">Staying alive</h2>
<p>Keep an eye on food, water, energy and warmth. An empty need doesn't kill you on the spot; it slowly drains your health, so there's time to fix it. With every need topped up you heal, and a fire or shelter heals you faster.</p>
<ul>
<li><strong>Fire:</strong> the bar under a fire shows its fuel and the dotted ring shows how far its warmth reaches. Rain shortens an open fire.</li>
<li><strong>Shelter:</strong> click your hut to go inside or sleep. Predators can't reach you there.</li>
<li><strong>If you collapse,</strong> you can wake at camp with your buildings and half your loose materials. On Harsh there is no second chance. Choose Gentle, Normal or Harsh in the menu.</li>
</ul>
{fig("night", "Warming up by the fire at night in front of a thatched hut", "Night in camp. The dotted ring shows how far the fire keeps you warm.")}

<h2 id="fighting">Fighting</h2>
<p>Click or press E to strike. Every third blow in a row hits hardest. The thin blue bar at your feet is your breath: striking and rolling use it up, and standing back brings it back.</p>
<p>An animal shows a <strong>!</strong> just before it attacks. Press Space to roll through it, then hit back while it recovers. A spear reaches far, a club hits hard and knocks things back, and anything asleep takes far more harm from the first blow.</p>

<h2 id="caves">Caves</h2>
<p>Eight caves are hidden across the valley. Walk close to one to discover it, and it stays on your map. The diamonds on its page show how dangerous it is. Bring a torch, food, a bandage and a good weapon.</p>
<ul>
<li><strong>Loot:</strong> open chests, break urns, jars and baskets, and mine the ore veins. Most of the caves have more than one level, and the deeper ones pay better.</li>
<li><strong>Light:</strong> caves are dark. Carry a torch (<kbd>T</kbd>) and light the standing torches as you pass.</li>
<li><strong>Danger:</strong> bats, spiders, snakes, wolves, bears and sabertooths live down there. Falling dust means rock is about to follow.</li>
<li><strong>Guardians:</strong> something large sleeps at the bottom of each cave, next to an altar with a relic.</li>
</ul>
<p>A cleared cave fills up again after five days.</p>
{fig("cave", "Reaching a chest by torchlight in a red stone cave while a snake watches", "Deep in the Sunken Throat. The snake has seen you.")}

<h2 id="growing">Levels, perks and relics</h2>
<p>Nearly everything you do earns experience. Each level gives you a point, and <kbd>K</kbd> opens the page where you spend it. There are four paths, Hunter, Gatherer, Maker and Wanderer, with five perks each.</p>
<p>Twelve relics can be found in the caves. You wear one at first, two from level 5 and three from level 12.</p>
{fig("skills", "The skills page with four paths of perks", "Four paths, twenty perks. Spend points however you like.")}

<h2 id="tools">Tools and crafting</h2>
<p>You start with bare hands and climb through three ages: <strong>wood, stone and crystal</strong>. The axe, pick, sickle, spade and knife each have all three, and each step works faster and brings back more. The menus change with you, from packed earth to wood, stone and crystal.</p>
<ul>
<li><strong>What you need for what:</strong> trees need an axe. Salt and old bones need a wooden pick, and peat a spade. Crystal, obsidian and amber need a stone pick.</li>
<li><strong>Parts:</strong> wooden tools are made by hand. Better ones are put together at a bench from handles, stone heads, cut crystal, leather and cord, so it pays to make a few parts ahead.</li>
<li><strong>Weapons and armour:</strong> clubs, spears, helmets, chest plates and shields come in the same three materials. Stone armour is strong, and loud when you sneak.</li>
</ul>
<p>The crafting book is sorted by what a thing is for, from Tools and Camp to Farm &amp; bees. Type in the search box to find anything, or switch on <strong>Ready</strong> to see only what you can make right now. A small knot on an item means you have to stand near the place it's made.</p>
{fig("crafting", "The crafting book open on the Tools page, showing the pick and what it costs", "Pick an item on the left to see what it does, what it costs and where it's made.")}

<p>Anything you place can face four ways: press <kbd>R</kbd> or turn the wheel first, or click a finished building and choose <strong>Turn</strong>. Fences join around corners, and docks run up and down as well as across.</p>

<h2 id="brewing">Brewing and poison</h2>
<p>Build a brewing stand from <strong>Craft</strong>, under Workshops, and upgrade it twice to unlock everything.</p>
<table class="stats"><thead><tr><th>Brew</th><th>What it does</th></tr></thead><tbody>
<tr><td>Teas</td><td>See in the dark, keep out the cold, or walk more softly</td></tr>
<tr><td>Draughts</td><td>Move faster, get quicker bites, or hit harder</td></tr>
<tr><td>Potions</td><td>Heal and cure poison, or turn part of every blow</td></tr>
<tr><td>Poison</td><td>Not for drinking. Dip arrows in it and the animal weakens as it runs.</td></tr>
</tbody></table>
{fig("brewing", "The brewing page in the crystal interface, with teas, draughts, potions and a crystal still to unlock", "Night tea at the potion table. By now the menus are made of crystal too.")}

<h2 id="fences">Fences and gates</h2>
<p>You walk around things now, not through them, and so does everything else. Animals can't cross a closed fence. Leave one gap and fill it with a <strong>fence gate</strong>: it opens for you, shuts behind you, and no animal can use it.</p>
{fig("gate", "Standing in an open fence gate with a camp behind", "The gate opens as you reach it and closes once you're through.")}

<h2 id="cooking">Cooking</h2>
<table class="stats"><thead><tr><th>Where</th><th>What it makes</th></tr></thead><tbody>
<tr><td>Lit campfire</td><td>Fish skewers, leaf-baked fish, mushrooms, nuts, eggs and tea</td></tr>
<tr><td>Stew pot</td><td>Stews, soup, omelette, mashed roots, chowder and honey drink</td></tr>
<tr><td>Clay oven</td><td>Flatbread, honey cakes and berry pie</td></tr>
<tr><td>Drying rack</td><td>Jerky and dried fruit, which keep for good</td></tr>
<tr><td>Smoker</td><td>Smoked fish and meat that last for days</td></tr>
<tr><td>Grinding stone</td><td>Flour from grass seeds, trail mix and fruit salad</td></tr>
</tbody></table>

<h2 id="paths">Paths and tall grass</h2>
<p>There are no roads in the valley. Grass you cross often thins to a trail, and a trail you walk every day wears down to bare earth. Villagers wear paths too. Leave one alone and the grass grows back, faster after rain.</p>
<p>Tall grass sways, parts around you and makes it harder for animals to notice you. Cut it for grass, seeds and the odd cricket; a better sickle clears a wider patch.</p>

<h2 id="bees">Bees and honey</h2>
<p>Wild hives are rare: up to four in the whole valley, always near flowers. The bees fly from bloom to bloom and leave you alone. Where they work, new flowers spring up and gardens grow faster.</p>
<ol>
<li>Make a <strong>smoke bundle</strong> by hand, or a clay <strong>smoke pot</strong> at the kiln, which never wears out.</li>
<li>Click the hive and choose <strong>Smoke</strong>. The bees turn drowsy.</li>
<li>Take the honey, comb and wax. A hive refills as the bees bring in pollen.</li>
</ol>
<p>Rob a hive without smoke, or fell a tree right beside it, and they'll chase you. Run, get into water, go inside or stand in smoke. Later you can build a straw beehive and a bee garden of your own.</p>
{fig("bees", "Bees flying between wildflowers around a wild hive in a meadow", "A wild hive in the meadow. Leave them be and they'll leave you be.")}

<h2 id="village">Your village</h2>
<p>Shelters, a lit fire and a good village score bring travellers to your camp. Share a cooked meal and they stay. There are four people to find, and the village page (<kbd>L</kbd>) shows what the next one is looking for. A villager with a <strong>?</strong> over their head wants something, and pays for it.</p>
<ul>
<li><strong>Jobs:</strong> click a villager to choose theirs, such as chopping wood, breaking stone, foraging, gardening or keeping the fires lit.</li>
<li><strong>Stores:</strong> build a storage basket so they have somewhere to bring things. You can take from it whenever you like.</li>
<li><strong>Meals:</strong> each villager eats one meal from the stores every evening, so keep some food in there.</li>
</ul>
<p>A well, a meeting fire, a market mat with a daily trader, ovens, gardens and decorations all raise your score, from lone camp to great village.</p>
{fig("village-dusk", "Villagers gathering at the meeting fire at dusk", "When the light goes, everyone comes back to the fire.")}

<h2 id="fishing">Fishing</h2>
<p>Click where you want the hook to land. When the float goes under, click quickly for a perfect hook, then <strong>hold</strong> to reel. Let go when the tension bar reaches red or the line snaps. When the fish runs, steer the other way with A or D. Too much slack and it shakes the hook.</p>
<p>Every fish you see in the water is really there. Footsteps and your shadow scare it, so sneak to the edge and cast past it. While the float only trembles, a fish is tasting the bait: wait until it goes under. Tap gently to twitch the line. Each kind fights its own way, so let go when one leaps and keep the line tight when one shakes its head.</p>
<p>There are 30 species and six legendary fish. Shallows, middle water and the deep hold different fish, and some only bite at night, at dawn or in the rain. Bubbling water is a hot spot where fish bite faster and grow bigger.</p>
<table class="stats"><thead><tr><th>Bait</th><th>Where to find it</th></tr></thead><tbody>
<tr><td>Worms</td><td>Dark soil mounds and under rocks, more in the rain</td></tr>
<tr><td>Grubs</td><td>Rotten logs, felled trees and stumps</td></tr>
<tr><td>Crickets</td><td>Cut grass in the daytime</td></tr>
<tr><td>Frogs</td><td>Caught by hand along the shore. A hand net never misses.</td></tr>
</tbody></table>

<h2 id="boats">Docks and boats</h2>
<p>Dock sections click together from the shore outward, so you can fish deeper water without getting wet. Build a log raft to leave the shore behind, then upgrade it to a dugout canoe and an outrigger. Cast from the boat just like from land, and look for the island.</p>
{fig("fishing", "Reeling in a sun pike from a dugout canoe beside a wooden dock", "A sun pike on the line. Keep the tension bar out of the red.")}

<h2 id="valley">The six lands</h2>
<p>The harder a land is to survive, the better what you bring home from it.</p>
<table class="stats"><thead><tr><th>Land</th><th>What you'll find</th></tr></thead><tbody>
<tr><td>Flintwater Meadow</td><td>Home: the pond, rabbits and deer</td></tr>
<tr><td>Frogmire</td><td>Black pools, cattails, giant mushrooms and peat that burns all night</td></tr>
<tr><td>The Old Wood</td><td>Deep shade, boar, deer and mushrooms that glow in the dark</td></tr>
<tr><td>White Shoulder</td><td>Snow, ice crystals, salt, wolves and mammoths. Bring furs and a torch.</td></tr>
<tr><td>Sunspear Steppe</td><td>Golden grass, obsidian, giant bones, bison and the sabertooth</td></tr>
<tr><td>The Ash Reach</td><td>Hot black ground with no water at all, and the most crystal and obsidian in the valley. Fill your canteen first.</td></tr>
</tbody></table>
<p>Stepping stones cross the river in two places. Press <kbd>M</kbd>, or click the clock, for a map that fills in as you explore.</p>
{fig("ash", "Crystals, obsidian and dead trees on the dark ground of the Ash Reach", "The Ash Reach, far in the east. Everything here is worth carrying home.")}
{fig("map", "The valley map with the pond, the river and the lands you have found, partly hidden", "The map fills in as you walk.")}

<h2 id="wildlife">Wildlife</h2>
<p>Animals in Flintwater aren't there for you. They graze, drink, sleep, travel in families, raise young and hunt each other, and most of them leave when they notice you. Sneak, or stand still, to get closer. The Wildlife page in your journey keeps notes on what you've seen each kind do.</p>
<p>Wolves and sabertooths turn on you only when they're starving, and never on your first day. Fire, shelter and a lit torch all stop them. Boar, bison and mammoths leave you alone unless you hurt them.</p>
{fig("steppe", "Bison grazing and resting on the golden steppe while a sabertooth watches", "A bison herd on Sunspear Steppe, with a sabertooth keeping its distance.")}

<h2 id="hunting">Hunting with the wind</h2>
<p>Animals see, hear and smell you. While you sneak, a pale arrow shows the wind and drifting specks show where your scent is going.</p>
<ol>
<li>Come at them from downwind or from the side. If your scent reaches them first, they're gone.</li>
<li>Move while they feed, and freeze when the head comes up.</li>
<li>Stay in tall grass, and mind the sticks. A snapped one carries a long way.</li>
<li>Aim behind the shoulder. A wounded animal leaves a blood trail you can follow.</li>
</ol>
<p>Running makes you sweat and raw meat smells. Mud paint and a scent pouch both help.</p>
{fig("hunting", "Sneaking toward a deer with scent drifting away on the wind", "The specks are your scent. Here the wind is carrying it away from the deer.")}

<h2 id="archery">Archery</h2>
<p>Craft a bow under <strong>Hunting</strong>. Press G to ready it, hold to draw, and let go as the drifting aim crosses your mark. An animal that hasn't noticed you takes far more harm, so patience beats speed. Arrows stick where they land and can be picked up again.</p>
<p>A fletching stump makes flint, bone and fire arrows, plus better bows. Put up a target to practise: shoot rounds of five, and the further back you stand, the more each ring is worth.</p>
{fig("archery", "Drawing his bow at a straw target with a Bullseye message", "Target practice. Straw, hide and swinging mammoth targets can all be crafted.")}

<h2 id="wolf">From wolf to dog</h2>
<p>You can win the trust of a wolf, but not quickly. Expect it to take most of a week in the game.</p>
<ol>
<li>Carry raw meat, find a wolf, and click it to throw a piece.</li>
<li>Back well away. It won't eat while you're close.</li>
<li>Feed it every day. Trust only grows so much in one day, and fades if you stay away too long.</li>
<li>Never run near it and never hurt it. Both cost you trust.</li>
<li>Later, hold Z close by and let it take meat from your hand.</li>
<li>When trust is full, sit by a lit fire with a collar from the twine frame, and click the wolf.</li>
</ol>
<p>Your dog follows you, drives off predators, fetches arrows, digs up finds and can hunt small game. Click it, or press V, to give it a command. Keep it fed, rested and happy: you can craft beds, a dog house, bowls, treats and toys.</p>
{fig("wolf", "A wolf eating a piece of meat while the caveman keeps his distance", "The pink bar above the wolf is its trust. It only eats if you give it room.")}

<h2 id="stews">Stews</h2>
<p>Build a stew pot, throw in what you have and stir. There are 12 special recipes to discover. Most give a lasting effect, like warmth that keeps out the snow, faster feet or fish that bite sooner.</p>

<h2 id="legends">Legends</h2>
<p>Six legendary fish and seven legendary animals live in the valley. Each one shows itself only at its own time, place and weather, and the Legends page gives you a clue for each. Legendary fish also need the right bait or lure and better tackle. Every legendary animal you bring down leaves you with a permanent gift.</p>
<p>And something else walks the Old Wood after dark. From the fourth night it leaves signs, one leading to the next. It is the strongest thing in the valley, so bring crystal.</p>

<h2 id="journey">Goals and stats</h2>
<p>Press <kbd>J</kbd> for your journey: a path of goals, three new challenges every day, 98 achievements painted on the cave wall, field notes, and a page of lifetime stats. Achievements and stats carry on even when you start a new life.</p>

<h2 id="saves">Saving</h2>
<p>Flintwater saves by itself in your browser, on your own device. There's no account, and nothing is sent anywhere. Clearing this site's data in your browser clears your save too. For missing materials, open <strong>Craft</strong> and choose <strong>Materials</strong>: it lists where to find or make everything in the game.</p>

<div class="cta"><a class="btn" href="/flintwater/">Play Flintwater</a><a href="/news/flintwater-ink-and-wash/">Read the development notes →</a></div>
"""
page("/guides/flintwater/", "How to play Flintwater: complete guide | FeroForge",
     "Learn Flintwater: controls, fighting, caves, perks, tools, cooking, paths, bees, building a village, fishing and bait, docks and boats, hunting, brewing, the six lands, wildlife, archery, taming a wolf, stews, legends and stats.", guide, section="flintwater", og="flintwater/camp")

post = TABS.format(a="", b=' aria-current="page"') + f"""
<div class="eyebrow">FLINTWATER · DEVELOPMENT NOTES</div>
<h1>Introducing Flintwater and its living valley</h1>
<p class="byline">By FeroForge · December 19, 2026 · About a 5 minute read</p>
<p class="lead">Our new game is ready to play. Flintwater is a pixel art survival game about one caveman, one pond and a valley that gets along fine without him. Here's what it is, how it grew, and what's in the latest update.</p>
{fig("camp", "A camp with a hut, fire, stew pot, dog house and archery target, with the caveman drawing his bow and his dog beside him", "A settled camp: hut, fire, stew pot, workbenches, an archery target, and a dog that used to be a wolf.")}

<h2>It started with a pond</h2>
<p>The first version was small: one meadow, one pond and a fire to keep alive. Fishing was the heart of it from day one, and it still is. From there every round of playing turned into a list: the camp needed more to build, the survival side was too harsh, fishing deserved to be bigger, and the world felt too still.</p>

<h2>Surviving, not just lasting</h2>
<p>Early on, the caveman died far too easily. An empty need now drains health slowly instead of ending the run, fires show their fuel and how far their warmth reaches, and shelters are places you can actually go inside. You start at a home cave that's warm, dry and safe, and your achievements are painted on its wall.</p>

<h2>Fishing worth staying up for</h2>
<p>Fishing grew into the biggest part of the game. You aim each cast, hold to reel, let go before the line snaps, and steer against the fish when it runs. There are 24 species spread over depth, time and weather, bait you have to go and find, docks you build section by section, three boats, and six legendary fish that only surface when everything is right.</p>
{fig("fishing", "Reeling in a fish from a canoe", "Out on the deep water in a dugout canoe.")}

<h2>Animals with somewhere else to be</h2>
<p>This is the change we're most excited about. Animals used to hang around waiting to be hunted. Now each one has hunger, thirst and sleep to take care of. Deer walk to the water to drink. Bison move as a herd. Foxes stalk rabbits, and wolves hunt in small families. Young ones are born and grow up. Most of them leave when they notice you, so seeing one up close means you did something right.</p>
<p>We ran the valley for days of game time with nobody hunting in it to make sure it holds together. The populations rise and fall, but no kind of animal dies out.</p>
{fig("snow", "Mammoths, a fox and a sleeping wolf in the snow beside the river", "White Shoulder, across the river: mammoths with a calf, a fox, and a wolf asleep by the trail.")}

<h2>A valley four times the size</h2>
<p>The meadow is now one of five lands. Frogmire is all black pools and cattails. The Old Wood is dark, with mushrooms that glow. White Shoulder is snow country, and it's cold enough to need furs. Sunspear Steppe is open golden grass, where the bison are. Each has its own plants, materials and animals, and the whole world has been redrawn in one clean, colourful pixel art style.</p>

<h2>A bow that takes practice</h2>
<p>Bows no longer hit by themselves. You draw, the aim drifts, and you choose the moment. Arrows arc, stick in trees and can be picked up again. If you'd rather not learn on a deer, build a target and shoot rounds of five for points.</p>

<h2>The long way to a dog</h2>
<p>You can tame a wolf, and it takes real patience. You throw it meat and walk away. You come back the next day and do it again. You don't run near it. After the best part of a week it eats from your hand, and one night by the fire it takes the collar you made. From then on you have a dog that follows you, fetches your arrows, digs things up, and stands between you and whatever comes out of the dark. It also gets a dog house and an unreasonable number of toys.</p>
{fig("wolf", "A wolf eating meat at a distance from the caveman", "Give it room, and it might eat.")}

<h2>What's next</h2>
<p>Flintwater is an early preview and we're still tuning it: how long taming takes, how steady the bow feels, and how tough the legendary animals are. If something feels off, or you find a bug, <a href="/contact/">let us know</a>. New to the game? Start with the <a href="/guides/flintwater/">how-to-play guide</a>.</p>
<div class="cta"><a class="btn" href="/flintwater/">Play Flintwater</a><a href="/news/">← All news</a></div>
"""
page("/news/flintwater-living-valley/", "Introducing Flintwater, a stone age survival game | FeroForge",
     "Flintwater is a free pixel art survival game: fish, build, explore five lands, watch wildlife that lives its own life, and slowly win the trust of a wolf.", post, section="flintwater", og="flintwater/camp")


village = TABS.format(a="", b=' aria-current="page"') + f"""
<div class="eyebrow">FLINTWATER · DEVELOPMENT NOTES</div>
<h1>Flintwater: from a cave to a village</h1>
<p class="byline">By FeroForge · December 19, 2026 · About a 4 minute read</p>
<p class="lead">The biggest Flintwater update so far is ready to play. People can now come and live with you, bees work the flowers, the paths are yours to make, and the whole game has a new chunkier look with an interface carved out of wood.</p>
{fig("village", "A stone age village with huts, an oven, a well, gardens and dirt paths worn between them", "A camp that became a village. Every path here was worn by walking.")}

<h2>Paths you make by walking</h2>
<p>The old dirt road is gone. The ground remembers footsteps instead: short grass thins to a trail, and a trail used every day becomes bare earth. Stop using it and it grows over. After a few days you can read your own habits in the ground, from the cave to the pond and from the pond to the fire.</p>
<p>There's tall grass now too. It sways, parts as you wade through, hides you from animals, and can be cut.</p>

<h2>Bees, honey and smoke</h2>
<p>Beehives used to be another thing to click. Now they're rare, and they're alive. Bees leave at dawn, carry pollen from flower to flower and come home again. New flowers grow where they've been, gardens ripen sooner, and the hive fills with honey. They never sting unless you rob them. Bring smoke and you can take the honey in peace. Forget the smoke and you'd better be near the water.</p>
{fig("bees", "Bees among wildflowers around a hive", "Bees at work around a wild hive.")}

<h2>Better tools, sorted sensibly</h2>
<p>Five tools, from axe to knife, each grow from rough stone through flint and bone to obsidian, and every step is faster. The crafting book was rebuilt around how you use things, with a search box and a switch that shows only what you can make right now.</p>
<p>Cooking happens where it should: skewers and tea over the campfire, stews and chowder in the pot, bread and pies in the oven, jerky on the drying rack.</p>
{fig("cooking", "The food page of the crafting book, sorted by campfire, pot, oven, drying rack and grinding stone", "Food, sorted by the fire it's cooked on.")}

<h2>People</h2>
<p>Four people are out there looking for somewhere to live. Build shelters, keep a fire going and one of them may walk up to it. Share a meal and they stay. They take on jobs, carry what they find to the stores, wear their own paths, sit round the fire at dusk and sleep in the huts you built.</p>
{fig("village-dusk", "Villagers by the meeting fire in the evening", "Evening at the meeting fire.")}

<h2>A new look</h2>
<p>Everything in the world now sits on one grid of bigger pixels and shares one set of colours, so trees, animals, people and buildings finally look like they were made together. The menus, buttons and bars are new as well: carved wood, birch bark, rope and leaves, with lettering drawn for the game.</p>

<h2>Your old camp is safe</h2>
<p>Saves from the last version carry over. Old gear turns into the matching new tool. We'd love to know how it plays: if something feels off, <a href="/contact/">tell us</a>. The <a href="/guides/flintwater/">how-to-play guide</a> covers all the new parts, and you can still read about <a href="/news/flintwater-living-valley/">the living valley update</a>.</p>
<div class="cta"><a class="btn" href="/flintwater/">Play Flintwater</a><a href="/news/">← All news</a></div>
"""
page("/news/flintwater-village/", "Flintwater: from a cave to a village | FeroForge",
     "The new Flintwater update: villagers who move in, bees and honey, paths worn by walking, upgradeable tools, real kitchens and a new carved-wood look.", village, section="flintwater", og="flintwater/village")


caves = TABS.format(a="", b=' aria-current="page"') + f"""
<div class="eyebrow">FLINTWATER · DEVELOPMENT NOTES</div>
<h1>Flintwater: into the caves</h1>
<p class="byline">By FeroForge · December 19, 2026 · About a 4 minute read</p>
<p class="lead">There's something under the valley now. This update adds eight caves to find and fight through, real-time combat, levels and perks, and a second character to play as. You can also finally turn your furniture around.</p>
{fig("title", "The Flintwater start screen: fishing from a dock, a village around a fire, and a cave bear rearing out of a dark cave", "The new start screen. It's more or less the whole game in one picture.")}

<h2>Hunter or huntress</h2>
<p>A new game now begins with a question: who are you? The huntress has her own drawing for every pose in the game, from casting a line to drawing a bow, with and without furs. Both play exactly the same, and you can switch in the menu whenever you like, including in a camp you already have.</p>
{fig("choose", "Choosing between the hunter and the huntress", "Pick whoever you like. You can change your mind later.")}

<h2>Eight caves to find</h2>
<p>Nobody tells you where they are. You notice a dark mouth between the trees, walk up to it, and it goes on your map. Inside it's black beyond your torch, so you light the old standing torches as you go, break open urns, mine veins of amber and obsidian, and try not to wake anything.</p>
<p>The smallest cave is a single level. The Black Maw is three, and we would not go there on day one. At the bottom of every cave a guardian sleeps beside an altar, and on the altar is a relic you can wear.</p>
{fig("cave", "Reaching a chest by torchlight in a red stone cave while a snake watches", "Most of what lives down here does not want company.")}

<h2>Fights you can win by watching</h2>
<p>Hunting used to be a click and a result. Now you swing, animals swing back, and timing decides it. Everything shows you what it is about to do. Roll through a charge and the bear hits the wall instead of you, which is the best moment in the game to be holding a club.</p>

<h2>Getting stronger</h2>
<p>Nearly everything earns experience, whether it's felling trees, baking bread or clearing a cave. Each level gives a point to spend on one of four paths. A fisher and a fighter can end up with very different people.</p>
{fig("skills", "The skills page with four paths of perks", "Twenty perks across four paths.")}

<h2>Turn anything</h2>
<p>Huts, benches, beds, fences, docks: anything you build can face four ways, and the larger pieces have new drawings from the side and from behind. Fences go around corners, and docks can run downriver.</p>
{fig("village", "A stone age village with huts, an oven, a well, gardens and worn paths", "A camp laid out the way its owner wanted it.")}

<h2>Smaller things</h2>
<ul>
<li>Hint cards help at the right moment, and one click turns them off.</li>
<li>Villagers ask for favours and pay for them.</li>
<li>Some nights a hungry pack comes, or a star falls somewhere worth walking to.</li>
<li>Hold E to keep gathering, and the camera now glides instead of sticking to you.</li>
<li>The apple bushes have turned into blueberry bushes, which makes more sense to everyone.</li>
</ul>
<p>Camps from the last version carry over, and older camps start with some levels already earned. The <a href="/guides/flintwater/">guide</a> covers the new parts. If a guardian feels unfair, or far too easy, <a href="/contact/">tell us</a>. You can also read about <a href="/news/flintwater-village/">the village update</a>.</p>
<div class="cta"><a class="btn" href="/flintwater/">Play Flintwater</a><a href="/news/">← All news</a></div>
"""
page("/news/flintwater-caves/", "Flintwater: into the caves | FeroForge",
     "The new Flintwater update: eight caves to discover, real-time combat, levels, perks and relics, a huntress to play as, and buildings you can turn.", caves, section="flintwater", og="flintwater/title")


crystal = TABS.format(a="", b=' aria-current="page"') + f"""
<div class="eyebrow">FLINTWATER · DEVELOPMENT NOTES</div>
<h1>Flintwater: wood, stone and crystal</h1>
<p class="byline">By FeroForge · December 19, 2026 · About a 5 minute read</p>
<p class="lead">The start of the game has been thrown out and rebuilt. You wake with empty hands, work your way up through wood, stone and crystal, and do it in a bigger, rougher valley that has been redrawn to feel like one place. Hunting and fishing have been rebuilt as well, and something new is walking in the Old Wood.</p>
{fig("village", "A stone age village with huts, an oven, a well, gardens and worn paths in earthy colours", "The same valley, in new colours. Shadows, grass and worn earth now sit around everything that stands on the ground.")}

<h2>Nothing in your hands</h2>
<p>The starting cave is gone. On the first morning you can snap branches, knock stones loose and pull grass, and that's all. A wooden axe makes trees useful. A stone pick opens up crystal. Good gear is built from parts, handles, heads and cord, so a better tool is something you plan for.</p>
<p>Weapons and armour climb the same ladder, and so does the interface. It begins as packed earth and ends as cut crystal.</p>
{fig("start", "Standing on the shore at the start of a new game with a goal to snap branches and pull grass", "Day one. No cave, no tools, no fire.")}

<h2>Harder land, better finds</h2>
<p>The map is bigger and there's a sixth region. The Ash Reach is hot, dark and completely dry, and it holds more crystal and obsidian than anywhere else. The rule now holds across the valley: the worse a place is to live in, the more it's worth visiting.</p>
{fig("ash", "Crystals, obsidian and dead trees on the dark ground of the Ash Reach", "The Ash Reach. Bring water.")}

<h2>Hunting you have to think about</h2>
<p>Animals see, hear and smell you. The wind shifts, your scent drifts with it, and a deer that catches it is gone before you've drawn. Come from downwind, move while it feeds, freeze when it looks up. In our tests a careful hunter coming from downwind usually gets close, and one who walks up from upwind almost never does.</p>
{fig("hunting", "Sneaking toward a deer with scent drifting away on the wind", "Sneaking in with the wind carrying the scent away.")}

<h2>Fish that are really there</h2>
<p>The shapes in the water are the fish you can catch. They scare, they feed at certain hours, they nibble before they commit, and each kind fights differently once it's hooked. There are 30 species now. The fish trap finally sits in the water instead of on it.</p>
{fig("fishing", "Reeling in a sun pike from a dugout canoe", "A sun pike, seen before it was caught.")}

<h2>Teas, potions and poison</h2>
<p>The new brewing stand makes teas for the dark and the cold, draughts for speed and strength, potions for when it all goes wrong, and poison for your arrows.</p>
{fig("brewing", "The brewing page in the crystal interface", "The brewing stand, with the crystal menus you earn along the way.")}

<h2>Fences that are fences</h2>
<p>You walk around trees, rocks and buildings now. Animals do too, which means a fence finally keeps things out, or in. There's a gate to go with it, and it only opens for people.</p>
{fig("gate", "Standing in an open fence gate with a camp behind", "The new gate.")}

<h2>Something in the Old Wood</h2>
<p>From the fourth night there are signs. A print, a broken branch, a smell. Follow them if you like, but he is far stronger than anything else in the valley. We won't say much more, except that the fight isn't the end of it, and that there's a third figure on the new game screen.</p>
{fig("choose", "The new game screen with the hunter, the huntress and a dark third figure", "Who's that?")}

<h2>It also runs faster</h2>
<p>All this is more to draw, so we measured the game before and after a round of tuning. On our test machine a typical frame now takes about 37 percent less time in deep forest and 30 percent less in a busy village. The crafting book opens faster too. The download is larger than before, because the art has much more detail.</p>

<h2>Your old camp is safe</h2>
<p>Older saves carry over, and camps that began in a cave keep their cave. The <a href="/guides/flintwater/">guide</a> covers everything new. This is a big change to the first hour, so if it feels too slow or too cruel, <a href="/contact/">tell us</a>. You can also read about <a href="/news/flintwater-caves/">the caves update</a>.</p>
<div class="cta"><a class="btn" href="/flintwater/">Play Flintwater</a><a href="/news/">← All news</a></div>
"""
page("/news/flintwater-wood-stone-crystal/", "Flintwater: wood, stone and crystal | FeroForge",
     "The biggest Flintwater update yet: start with nothing, craft wood, stone and crystal gear, hunt with the wind, brew potions and poison, and explore a bigger valley.", crystal, section="flintwater", og="flintwater/village")


ink = TABS.format(a="", b=' aria-current="page"') + f"""
<div class="eyebrow">FLINTWATER · DEVELOPMENT NOTES</div>
<h1>Flintwater: ink and wash</h1>
<p class="byline">By FeroForge · December 20, 2026 · About a 3 minute read</p>
<p class="lead">Flintwater isn't a pixel art game any more. Every person, animal, tree, tool and menu has been redrawn in ink and soft washes of colour, like a page from an old field journal. The game underneath plays the same.</p>
{fig("village", "A stone age village with huts, an oven, a well and gardens, drawn in ink outlines and soft earthy colours", "The same village as last time, redrawn.")}

<h2>Why we changed it</h2>
<p>The pixels had hit a wall. The bigger and busier the valley got, the harder it was to make everything look like it belonged together. So we tried five different styles side by side, built a small test area in the best one, and then moved the whole game over.</p>

<h2>Everything in it</h2>
<p>That means about 3,000 pictures: both heroes in every pose, the villagers, all the wildlife, 30 kinds of fish, the caves and what lives in them, every building from the front, side and back, and every item in your pack. The world is drawn at twice the detail, and it moves smoothly instead of in pixel steps.</p>
{fig("hunting", "Sneaking toward a deer with scent drifting away on the wind", "Sneaking up on a deer. The specks are your scent on the wind.")}
<p>Some of it took more than one try. The first huntress looked like a cartoon standing next to the hunter, so she was drawn again from nothing, and so were the villagers.</p>
{fig("choose", "The new game screen with the hunter, the huntress and a dark third figure", "The hunter, the huntress and someone else.")}

<h2>Painted ground</h2>
<p>The land is laid down in washes now. Grass runs into earth, shallows run into deep water, and the shore has an inked edge with foam lapping along it. Your paths still wear in where you walk.</p>
{fig("snow", "Mammoths and other animals in the snow by the river", "White Shoulder, with ice along the bank.")}

<h2>A map worth unfolding</h2>
<p>The valley map is drawn on parchment. Places you haven't been are simply blank, and trees, bluffs, huts and caves appear as you find them. Cave maps got the same treatment.</p>
{fig("map", "A parchment map of the valley, with the lands you have found painted in", "Press M. The blank parts are yours to fill in.")}

<h2>New menus</h2>
<p>The menus still climb with you from packed earth to wood, stone and crystal, but they're painted now, with clearer lettering, parchment pages and a new title screen.</p>
{fig("crafting", "The crafting book with a parchment page showing what an item costs", "The crafting book.")}

<h2>Good to know</h2>
<p>The art is far more detailed, so the first visit downloads about 16 MB. After that your browser keeps it. The game also asks more of your device than before. If it feels slow, open the menu and set <strong>Graphics</strong> to Light; on Auto, it switches by itself when it can't keep up.</p>
<p>Your camp carries over, and nothing about the rules has changed. If you spot something that looks wrong, <a href="/contact/">tell us</a>. You can also read about <a href="/news/flintwater-wood-stone-crystal/">the wood, stone and crystal update</a>.</p>
<div class="cta"><a class="btn" href="/flintwater/">Play Flintwater</a><a href="/news/">← All news</a></div>
"""
page("/news/flintwater-ink-and-wash/", "Flintwater: ink and wash | FeroForge",
     "Flintwater has a whole new look: every person, animal, building and menu redrawn in ink and wash, with painted ground, a parchment map and smoother movement.", ink, section="flintwater", og="flintwater/village")
