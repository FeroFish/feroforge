"""Builds the Flintwater guide and news post. Shares the header, menu and footer from pages.py.
Run:  python3 tools/flintwater_pages.py"""
from pathlib import Path
src = (Path(__file__).resolve().parent / "pages.py").read_text()
exec(src.split("# ---------------------------------------------------------------------------")[0])  # HEAD, FOOT, page(), VERSION


def fig(name, alt, caption):
    return (f'<figure class="shot wide"><img src="/assets/flintwater/{name}.webp" alt="{alt}" width="1280" height="720" loading="lazy">'
            f'<figcaption>{caption}</figcaption></figure>')


TABS = """<nav class="guidetabs" aria-label="Flintwater"><a href="/guides/flintwater/"{a}>How to play</a><a href="/news/flintwater-living-valley/"{b}>Development notes</a><a href="/#flintwater">Development log</a><a href="/flintwater/" class="playlink">Play Flintwater ↗</a></nav>"""

guide = TABS.format(a=' aria-current="page"', b="") + f"""
<div class="eyebrow">FLINTWATER · GUIDE</div>
<h1>How to play Flintwater</h1>
<p class="lead">Flintwater is a pixel art stone age survival game. You wake in a cave beside an old pond with nothing but your hands. Gather, fish, hunt and build your way to a real home, then set out across a valley where every animal is busy living its own life.</p>
<p class="byline">By FeroForge · December 19, 2026 · About an 8 minute read</p>

<div class="toc"><strong>On this page</strong><a href="#start">Your first day</a><a href="#controls">Controls</a><a href="#alive">Staying alive</a><a href="#fishing">Fishing</a><a href="#boats">Docks and boats</a><a href="#valley">The five lands</a><a href="#wildlife">Wildlife</a><a href="#archery">Archery</a><a href="#wolf">From wolf to dog</a><a href="#stews">Stews</a><a href="#legends">Legends</a><a href="#journey">Goals and stats</a><a href="#saves">Saving</a></div>

<h2 id="start">Your first day</h2>
<ol>
<li>Gather 3 sticks, 3 rocks and 2 grass around the cave, then open <strong>Craft</strong> and build a fire ring.</li>
<li>Dig a dark soil mound for worms. They make good bait.</li>
<li>Walk to the pond and click the water to cast. Cook your catch by clicking the fire.</li>
<li>Drink at the water's edge (<kbd>Q</kbd>), and sleep in the cave until morning. It's dry, warm and safe.</li>
</ol>
<p>The goal box in the corner always shows a good next step. Click it to see the whole list.</p>

<h2 id="controls">Controls</h2>
<p>Flintwater plays best on a computer with a mouse and keyboard, and it also works on phones and tablets: tap to walk, gather, build and fish.</p>
<table class="stats"><thead><tr><th>Action</th><th>Control</th></tr></thead><tbody>
<tr><td>Walk, or row a boat</td><td>W A S D, arrow keys, or click</td></tr>
<tr><td>Run</td><td>Hold Shift</td></tr>
<tr><td>Sneak</td><td>Hold Z</td></tr>
<tr><td>Use, gather, fish</td><td>Click it, or press E</td></tr>
<tr><td>Drink or refill</td><td>Q</td></tr>
<tr><td>Craft, pack, map, journey</td><td>C, B, M and J</td></tr>
<tr><td>Ready or lower the bow</td><td>G, then hold to draw and let go to shoot</td></tr>
<tr><td>Change bait or arrows</td><td>F</td></tr>
<tr><td>Board or leave a boat</td><td>X</td></tr>
<tr><td>Hand torch</td><td>T</td></tr>
<tr><td>Dog command, dog whistle</td><td>V and N</td></tr>
<tr><td>Move or pick up a building</td><td>Right-click it, or click it and choose Move</td></tr>
</tbody></table>

<h2 id="alive">Staying alive</h2>
<p>Keep an eye on food, water, energy and warmth. An empty need doesn't kill you on the spot; it slowly drains your health, so there's time to fix it. With every need topped up you heal, and a fire or shelter heals you faster.</p>
<ul>
<li><strong>Fire:</strong> the bar under a fire shows its fuel and the dotted ring shows how far its warmth reaches. Rain shortens an open fire.</li>
<li><strong>Shelter:</strong> click your cave or hut to go inside or sleep. Predators can't reach you there.</li>
<li><strong>If you collapse,</strong> you can wake at camp with your buildings and half your loose materials. On Harsh there is no second chance. Choose Gentle, Normal or Harsh in the menu.</li>
</ul>
{fig("night", "The caveman warming himself by the fire at night in front of a thatched hut", "Night in camp. The dotted ring shows how far the fire keeps you warm.")}

<h2 id="fishing">Fishing</h2>
<p>Click where you want the hook to land. When the float splashes, click quickly for a perfect hook, then <strong>hold</strong> to reel. Let go when the tension bar reaches red or the line snaps. When the fish runs, steer the other way with A or D. Too much slack and it shakes the hook.</p>
<p>There are 24 species. Shallows, middle water and the deep hold different fish, and some only bite at night, at dawn or in the rain. Bubbling water is a hot spot where fish bite faster and grow bigger.</p>
<table class="stats"><thead><tr><th>Bait</th><th>Where to find it</th></tr></thead><tbody>
<tr><td>Worms</td><td>Dark soil mounds and under rocks, more in the rain</td></tr>
<tr><td>Grubs</td><td>Rotten logs, felled trees and stumps</td></tr>
<tr><td>Crickets</td><td>Cut grass in the daytime</td></tr>
<tr><td>Frogs</td><td>Caught by hand along the shore. A hand net never misses.</td></tr>
</tbody></table>

<h2 id="boats">Docks and boats</h2>
<p>Dock sections click together from the shore outward, so you can fish deeper water without getting wet. Build a log raft to leave the shore behind, then upgrade it to a dugout canoe and an outrigger. Cast from the boat just like from land, and look for the island.</p>
{fig("fishing", "Reeling in a sun pike from a dugout canoe beside a wooden dock", "A sun pike on the line. Keep the tension bar out of the red.")}

<h2 id="valley">The five lands</h2>
<table class="stats"><thead><tr><th>Land</th><th>What you'll find</th></tr></thead><tbody>
<tr><td>Flintwater Meadow</td><td>Home: the pond, the cave, rabbits and deer</td></tr>
<tr><td>Frogmire</td><td>Black pools, cattails, giant mushrooms and peat that burns all night</td></tr>
<tr><td>The Old Wood</td><td>Deep shade, boar, deer and mushrooms that glow in the dark</td></tr>
<tr><td>White Shoulder</td><td>Snow, ice crystals, salt, wolves and mammoths. Bring furs and a torch.</td></tr>
<tr><td>Sunspear Steppe</td><td>Golden grass, obsidian, giant bones, bison and the sabertooth</td></tr>
</tbody></table>
<p>Two trails cross the river on stepping stones. Press <kbd>M</kbd>, or click the clock, for a map that fills in as you explore.</p>
{fig("map", "The valley map with the pond, the river and the five lands, partly hidden", "The map fills in as you walk.")}

<h2 id="wildlife">Wildlife</h2>
<p>Animals in Flintwater aren't there for you. They graze, drink, sleep, travel in families, raise young and hunt each other, and most of them leave when they notice you. Sneak, or stand still, to get closer. The Wildlife page in your journey keeps notes on what you've seen each kind do.</p>
<p>Wolves and sabertooths turn on you only when they're starving, and never on your first day. Fire, shelter and a lit torch all stop them. Boar, bison and mammoths leave you alone unless you hurt them.</p>
{fig("steppe", "Bison grazing and resting on the golden steppe while a sabertooth watches", "A bison herd on Sunspear Steppe, with a sabertooth keeping its distance.")}

<h2 id="archery">Archery</h2>
<p>Craft a bow under <strong>Hunt</strong>. Press G to ready it, hold to draw, and let go as the drifting aim crosses your mark. An animal that hasn't noticed you takes far more harm, so patience beats speed. Arrows stick where they land and can be picked up again.</p>
<p>A fletching stump makes flint, bone and fire arrows, plus better bows. Put up a target to practise: shoot rounds of five, and the further back you stand, the more each ring is worth.</p>
{fig("archery", "The caveman drawing his bow at a straw target with a Bullseye message", "Target practice. Straw, hide and swinging mammoth targets can all be crafted.")}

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

<h2 id="journey">Goals and stats</h2>
<p>Press <kbd>J</kbd> for your journey: a path of goals, three new challenges every day, 63 achievements painted on the cave wall, field notes, and a page of lifetime stats. Achievements and stats carry on even when you start a new life.</p>

<h2 id="saves">Saving</h2>
<p>Flintwater saves by itself in your browser, on your own device. There's no account, and nothing is sent anywhere. Clearing this site's data in your browser clears your save too. For missing materials, open <strong>Craft</strong> and choose <strong>Materials</strong>: it lists where to find or make everything in the game.</p>

<div class="cta"><a class="btn" href="/flintwater/">Play Flintwater</a><a href="/news/flintwater-living-valley/">Read the development notes →</a></div>
"""
page("/guides/flintwater/", "How to play Flintwater: complete guide | FeroForge",
     "Learn Flintwater: controls, survival, fishing and bait, docks and boats, the five lands, wildlife, archery, taming a wolf, stews, legends and stats.", guide, section="flintwater", og="flintwater/camp")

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
