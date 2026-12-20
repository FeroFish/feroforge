"""Builds FeroForge's standalone pages (guides, privacy, contact) into public/.

Each page shares the same header, menu and footer as the home page, and uses only
style.css (no scripts), so it works under the site's strict security policy.
Edit the page text below, then run:  python3 tools/pages.py
"""
from pathlib import Path

PUBLIC = Path(__file__).resolve().parent.parent / "public"
VERSION = "v0.75.0"

HEAD = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="https://feroforge.com{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="article">{og_image}
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta name="theme-color" content="#080b09"><link rel="stylesheet" href="/style.css"></head>
<body class="docpage"><header><a class="brand" href="/"><img src="/assets/emblem.webp" alt=""><strong>Fero<span>Forge</span></strong></a><nav aria-label="Main navigation"><a href="/#home">Home</a><a href="/#colonial">Colonial Companions</a><a href="/#checksix"{cs}>Check Six</a><a href="/#flintwater"{fw}>Flintwater</a><a href="/#palette">FeroPalette</a><a href="/#wrangler">FeroWrangler</a><a href="/about/">About</a></nav><a class="social" href="https://x.com/FeroForge" target="_blank" rel="noopener noreferrer" aria-label="FeroForge on X">𝕏</a></header>
<main class="doc">"""

FOOT = """</main><footer><img src="/assets/emblem.webp" alt=""><span>© 2026 FeroForge · {version}</span><span class="footlinks"><a href="/about/">About</a><a href="/guides/check-six/">Check Six guide</a><a href="/guides/flintwater/">Flintwater guide</a><a href="/guides/feropalette/">FeroPalette guide</a><a href="/guides/ferowrangler/">FeroWrangler guide</a><a href="/news/">News</a><a href="/privacy/">Privacy</a><a href="/contact/">Contact</a><a href="https://x.com/FeroForge" target="_blank" rel="noopener noreferrer">𝕏 @FeroForge</a></span></footer></body></html>
"""

CS_TABS = """<nav class="guidetabs" aria-label="Check Six guides"><a href="/guides/check-six/"{a}>How to play</a><a href="/guides/check-six/ships/"{b}>Ships &amp; upgrades</a><a href="/check-six/" class="playlink">Play Check Six ↗</a></nav>"""


def shot(name, alt, caption):
    return (f'<figure class="shot"><img src="/assets/check-six/{name}.webp" alt="{alt}" width="540" height="1080" loading="lazy">'
            f'<figcaption>{caption}</figcaption></figure>')


def page(path, title, desc, body, section=False, og=None):
    og_image = f'<meta property="og:image" content="https://feroforge.com/assets/{og if "/" in og else "check-six/" + og}.webp">' if og else ""
    html = HEAD.format(title=title, desc=desc, path=path, og_image=og_image,
                       cs=' aria-current="page"' if section is True else "",
                       fw=' aria-current="page"' if section == "flintwater" else "") + body + FOOT.format(version=VERSION)
    out = PUBLIC / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    print("wrote", out.relative_to(PUBLIC))


def wide(name, alt, caption, w=1200, h=720):
    return (f'<figure class="shot wide"><img src="/assets/feropalette/{name}.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
            f'<figcaption>{caption}</figcaption></figure>')


def pips(n):
    return '<span class="pips" aria-label="%d out of 5">%s</span>' % (n, "".join(
        '<span class="on"></span>' if i < n else "<span></span>" for i in range(5)))


# ---------------------------------------------------------------------------
# Check Six: how to play
# ---------------------------------------------------------------------------
guide = CS_TABS.format(a=' aria-current="page"', b="") + f"""
<div class="eyebrow">CHECK SIX · GUIDE</div>
<h1>How to play Check Six</h1>
<p class="lead">Check Six is an endless jet dogfight. Enemy fighters chase you from behind. Your job is to dodge their fire, beat their missiles, shake them off your tail and shoot them down, collecting iron to upgrade your jet as you go. Here's everything you need to know, from your first flight to your hundredth.</p>
<p class="byline">By FeroForge · Updated December 13, 2026 · About a 7 minute read</p>

<div class="toc"><strong>On this page</strong><a href="#goal">The goal</a><a href="#controls">Controls</a><a href="#six">Checking your six: the overshoot</a><a href="#missiles">Missiles and flares</a><a href="#rolls">Barrel rolls</a><a href="#hud">Reading the HUD</a><a href="#radio">Radio support</a><a href="#fuel">Fuel and health</a><a href="#iron">Earning iron</a><a href="#leaders">Squadron leaders and supply drops</a><a href="#missions">Missions and ranks</a><a href="#tips">Tips from the hangar</a></div>

<section class="split" id="goal"><div>
<h2>The goal</h2>
<p>Every flight is a run. You fly as far as you can while enemy jets come up behind you, shooting. A flight ends when you run out of health or out of fuel. Your best distance and your total kills are saved between flights, and so is your iron, the currency you spend on upgrades.</p>
<p>The name comes from an old pilot's saying. A fighter pilot's "six" is the six o'clock position, directly behind them, the most dangerous place for an enemy to be. "Check six" means look behind you. In this game, that's where the danger always starts.</p>
<p>The opening is a short warm-up with a single enemy. The pressure builds quickly: a second jet joins after a few kills, missile carriers arrive, and every enemy gets faster, sharper and more aggressive the longer you survive.</p>
</div>{shot("title", "Check Six title screen", "The title screen. Hangar and Missions are always one tap away.")}</section>

<h2 id="controls">Controls</h2>
<p>Check Six is built for a phone held upright, but it plays fine with a mouse or keyboard too.</p>
<table class="stats"><thead><tr><th>Action</th><th>Touch</th><th>Keyboard</th></tr></thead><tbody>
<tr><td>Fly</td><td>Drag anywhere. Your jet follows the movement of your finger, so you never cover it.</td><td>Arrow keys or W A S D</td></tr>
<tr><td>Brake</td><td>Drag down toward the bottom of the screen</td><td>Down arrow or S</td></tr>
<tr><td>Speed up</td><td>Drag up toward the top of the screen</td><td>Up arrow or W</td></tr>
<tr><td>Drop flares</td><td>A quick tap, or the round FLARE button</td><td>Space or F</td></tr>
<tr><td>Barrel roll</td><td>A fast flick sideways</td><td>Q (left) or E (right)</td></tr>
<tr><td>Pause</td><td>Tap PILOT on the HUD</td><td>Click PILOT</td></tr>
</tbody></table>
<p>Your guns fire on their own the whole time. Your job is to put enemies in front of them.</p>
<p>To turn the music or sound effects down, open <strong>Settings</strong> on the title screen or in the pause menu. Each has its own slider, and Mute all silences everything. Missile warnings always show on screen as well, so playing muted is fine.</p>

<section class="split" id="six"><div>
<h2>Checking your six: the overshoot</h2>
<p>This is the heart of the game. Enemy jets like to sit behind you, where your guns can't reach them and theirs can reach you. You can't turn around, so you make them go past you instead.</p>
<p><strong>How it works:</strong> your height on the screen is your throttle. Near the top you fly at full speed (watch the clouds rush past and the speed lines appear). Drag down and you hit the airbrakes, and puffs of smoke come off your wingtips. An enemy chasing you can't slow down as quickly, so it shoots past you.</p>
<p>The moment it does, you'll see <strong>OVERSHOOT!</strong> and yellow brackets lock around it. For about a second and a half the enemy is stuck in front of your guns, wobbling as it tries to recover, and it can't fire back. The first overshoot of a stretch even triggers a brief slow-motion moment. Your bullets also curve gently toward the jet in front of you, so you don't need pixel-perfect aim.</p>
<p>Shoot it down inside that window and you score a <strong>REVERSAL</strong>, worth 25% more iron. Wait too long and it drops back behind you to try again.</p>
</div>{shot("overshoot", "An enemy jet has overshot the player and is locked in yellow brackets", "Brake hard and the chaser overshoots. The yellow brackets show your window to shoot.")}</section>

<section class="split" id="missiles"><div>
<h2>Missiles and flares</h2>
<p>Some enemy jets carry heat-seeking missiles, and they start showing up after your first few kills. A missile launch is never a surprise:</p>
<ul><li><strong>Lock-on:</strong> red brackets close around your jet, with rising beeps, for about a second before the missile fires.</li>
<li><strong>Launch:</strong> the screen warns "MISSILE! FLARE OR ROLL". Missiles leave the rail slowly and speed up, so you have a moment to react.</li>
<li><strong>Flares:</strong> tap to drop a spread of flares. Any missile that's chasing you swaps to the flares and stays fooled. You carry a few flares and they reload one at a time. Shooting down a squadron leader gives you two flares back.</li></ul>
<p>Timing matters more than spamming. Flares only fool missiles that are already in the air, so dropping them during the lock-on wastes them. Wait for the launch warning, then drop them. Each missile you decoy counts toward missions.</p>
<p>A missile hit costs two hit points (three if you fly the Viper), so missiles are the main thing that ends flights early.</p>
</div>{shot("missile-flares", "Two missiles chase the player toward a spread of flares", "Two missiles launched. Flares out, and they're already turning away.")}</section>

<h2 id="rolls">Barrel rolls</h2>
<p>A fast sideways flick sends your jet into a barrel roll. While it's rolling, bullets and missiles pass straight through it, and it slides sideways to get out of harm's way. Rolls need to recharge between uses. The <strong>ROLL</strong> panel on the cockpit display fills up as it recharges and lights up blue with <strong>GO</strong> when a roll is ready. On a keyboard, press Q or E to roll.</p>
<p>Rolls are your emergency button: a well-timed roll even makes a missile fly straight past you, which is perfect when you're out of flares. They also get you out of a burst of bullets you can't steer around. Enemies roll too, especially the tougher ones, so don't be surprised when a jet in your sights spins out of the way.</p>

<section class="split" id="hud"><div>
<h2>Reading the HUD</h2>
<p>The bar along the top tells you everything at a glance:</p>
<ul><li><strong>Distance:</strong> how far you've flown this flight.</li>
<li><strong>Iron:</strong> the iron you've picked up this flight. It's banked the moment you collect it, so it's yours to keep even if you get shot down.</li>
<li><strong>Fuel:</strong> ten cells that slowly drain. They flash orange when you're running low.</li>
<li><strong>Health:</strong> one cell per hit point. Armor upgrades and heavier ships add more cells.</li>
<li><strong>Flares:</strong> how many you have ready.</li>
<li><strong>Rank:</strong> your pilot rank. Tap it to pause.</li>
<li><strong>Radio:</strong> your next radio support and how charged it is. When it's full, it turns gold and <strong>CALL IN</strong> lights up next to it. See <a href="#radio">Radio support</a>.</li>
<li><strong>Roll:</strong> fills up while your barrel roll recharges, and shows a blue <strong>GO</strong> when it's ready.</li></ul>
<p>Below the panel you'll see <strong>UPGRADE READY</strong> when you have enough iron to buy something at the next supply drop.</p>
</div>{shot("dogfight", "The player's jet with two enemy fighters on its tail", "Two fighters on your six, and the HUD showing distance, iron, fuel, health, flares, radio support and the roll.")}</section>

<h2 id="radio">Radio support</h2>
<p>Every enemy you shoot down charges your radio. The <strong>RADIO</strong> bar on the cockpit panel fills up and shows which support is on its way. A squadron leader charges it five times as much as a regular jet, and long combos add a bit extra. When the bar is full it turns gold: tap <strong>CALL IN</strong> (or the radio bar) to use it, or press <strong>R</strong> on a keyboard. After you use one, a new random support starts charging.</p>
<table class="stats"><thead><tr><th>Support</th><th>What it does</th></tr></thead><tbody>
<tr><td>Watch My Six</td><td>A friendly fighter flies with you for 15 seconds. The panel counts the seconds down.</td></tr>
<tr><td>Thunder Strike</td><td>Allied jets make a devastating strafing run across the sky.</td></tr>
<tr><td>Ghost Protocol</td><td>Enemy missiles lose their lock for 8 seconds.</td></tr>
<tr><td>Lifeline</td><td>A friendly aircraft drops off fuel and repairs.</td></tr>
<tr><td>Iron Rain</td><td>An allied aircraft fires a barrage of missiles.</td></tr>
<tr><td>Clear Skies</td><td>Wipes out every incoming enemy bullet and missile.</td></tr>
<tr><td>Return to Base</td><td>A supply drop: a chance to buy upgrades in the middle of a flight.</td></tr>
</tbody></table>
<p>Save it for when you need it. A gold radio bar is your way out of a squadron leader's missile volley.</p>

<h2 id="fuel">Fuel and health</h2>
<p><strong>Fuel</strong> burns the whole time you fly. A full standard tank lasts a little over 40 seconds on its own, so you need to keep grabbing the <strong>fuel canisters</strong> that drift down the screen. Each one refills a good chunk of the gauge. Running dry ends the flight, so when the cells start flashing, make fuel your top priority, even over a kill.</p>
<p><strong>Health</strong> is measured in hit points. A bullet costs one and a missile costs two (three on the Viper). After a hit you blink for a moment, untouchable, to give you time to recover. Getting hit also resets your combo.</p>
<p>Health is hard to win back on purpose. Glowing green <strong>health canisters</strong> are rare: a regular enemy drops one only about one time in twelve (a little more often when you're down to your last hit point), and squadron leaders always carry one. They drift slowly, so you can chase them. If you grab one at full health, you get 25 iron instead.</p>

<h2 id="iron">Earning iron</h2>
<p>Iron is what you spend on upgrades and new ships. You'll earn it from:</p>
<ul><li><strong>Iron canisters:</strong> trails of them float down throughout the flight. Upgrade the Magnet and they come to you.</li>
<li><strong>Kills:</strong> every jet you shoot down pays a bounty and drops a few canisters. Tougher jets pay more.</li>
<li><strong>Combos:</strong> each kill without getting hit raises your combo, which multiplies your score (up to ×8) and your kill bounties (up to ×3). A hit resets it to ×1.</li>
<li><strong>Reversals:</strong> kills during an overshoot pay 25% more.</li>
<li><strong>Distance:</strong> every kilometer flown pays a bonus, and it grows the farther you get.</li>
<li><strong>Missions:</strong> each one completed pays a bonus.</li></ul>

<section class="split" id="leaders"><div>
<h2>Squadron leaders and supply drops</h2>
<p>Every ten kills, a <strong>squadron leader</strong> joins the fight: a big, heavily armored jet with twin guns that fires missiles more often. Take it down and it showers you with iron and drops fuel and a health canister.</p>
<p>Right after a leader goes down, and every two kilometers, you get a <strong>supply drop</strong>, as long as you have enough iron to buy something. The fight pauses and you can buy upgrades that take effect immediately, mid-flight. Armor adds a hit point on the spot, and a bigger fuel tank tops you up. When you head back into the fight, you get a moment of safety, and any missiles still in the air lose track of you.</p>
</div>{shot("squadron-leader", "A squadron leader, a large dark red jet, behind the player", "A squadron leader on your tail. Twin guns, more missiles, and a lot more armor.")}</section>

<div class="shots two">{shot("supply-drop", "The supply drop upgrade screen", "A supply drop: buy upgrades mid-flight, then get back to the fight.")}{shot("missions", "The missions screen with three missions", "Missions: three at a time, each finished in a single flight.")}</div>

<h2 id="missions">Missions and ranks</h2>
<p>You always have three <strong>missions</strong>, such as shooting down a number of jets, decoying missiles with flares, flying a set distance, reaching a combo, or downing a squadron leader. Each must be finished within a single flight. Complete one and a new mission takes its place. Missions get harder, and their iron rewards bigger, the more of them you finish.</p>
<p>Every jet you shoot down also counts toward your <strong>rank</strong>, across all your flights:</p>
<table class="stats compact"><thead><tr><th>Rank</th><th>Jets downed</th></tr></thead><tbody>
<tr><td>Cadet</td><td>0</td></tr><tr><td>Wingman</td><td>5</td></tr><tr><td>Pilot</td><td>15</td></tr><tr><td>Captain</td><td>35</td></tr><tr><td>Major</td><td>70</td></tr><tr><td>Ace</td><td>120</td></tr><tr><td>Top Ace</td><td>200</td></tr><tr><td>Squadron Leader</td><td>350</td></tr><tr><td>Legend</td><td>600</td></tr></tbody></table>

<h2 id="tips">Tips from the hangar</h2>
<ol class="tips">
<li><strong>Don't sit still.</strong> Enemies aim where you're going to be, and they aim better the longer they sit on your tail. Keep weaving.</li>
<li><strong>Brake on purpose.</strong> When a jet settles in behind you, drag down hard. The overshoot is your best weapon, and reversal kills pay extra.</li>
<li><strong>Flare after the launch, not before.</strong> The red brackets and beeps mean a missile is coming. Get ready, and drop flares once it's in the air.</li>
<li><strong>Fuel first.</strong> A flight with full health still ends when the tank runs dry. Grab canisters even when it means skipping a kill.</li>
<li><strong>Keep the combo alive.</strong> Avoiding damage is worth more than you think, since the combo multiplies your score and iron.</li>
<li><strong>Spread your upgrades.</strong> Every upgrade you buy, of any kind, counts toward your jet's next evolution, and each evolution brings a free perk. See <a href="/guides/check-six/ships/">Ships &amp; upgrades</a>.</li>
<li><strong>Use the supply drops.</strong> Armor bought mid-flight heals you right away. If you're one hit from going down, it can save the run.</li>
</ol>

<div class="cta"><a class="btn" href="/check-six/">Play Check Six</a><a href="/guides/check-six/ships/">Next: Ships &amp; upgrades →</a></div>
"""
page("/guides/check-six/", "How to play Check Six: complete guide | FeroForge",
     "Learn Check Six: controls, the overshoot, beating missiles with flares, barrel rolls, fuel, health, iron, squadron leaders, supply drops, missions and ranks.",
     guide, section=True, og="dogfight")


# ---------------------------------------------------------------------------
# Check Six: ships & upgrades
# ---------------------------------------------------------------------------
def evo(ship):
    names = ["Base", "Radar Array", "Armor Plating", "Weapon Upgrade", "Engine Boost", "Advanced Systems"]
    return '<div class="evo">' + "".join(
        f'<figure><img src="/assets/check-six/ships/{ship}{i}.webp" alt="{ship.title()} at jet level {i}: {n}" width="160" height="160" loading="lazy"><figcaption>{i} · {n}</figcaption></figure>'
        for i, n in enumerate(names)) + "</div>"


costs = [60, 99, 163, 270, 445, 734, 1211, 1998]
ships = CS_TABS.format(a="", b=' aria-current="page"') + f"""
<div class="eyebrow">CHECK SIX · GUIDE</div>
<h1>Ships, upgrades and jet levels</h1>
<p class="lead">Everything you can buy with iron in Check Six: three ships with very different personalities, six upgrades, and the jet evolutions you unlock along the way. All stats here come straight from the game.</p>
<p class="byline">By FeroForge · Updated December 10, 2026</p>

<h2>The three ships</h2>
<p>Every pilot starts in the Falcon. The Bulwark and the Viper each cost 1,500 iron in the Hangar. Your upgrades and jet level carry over to whichever ship you fly, so switching never costs you progress.</p>
<div class="shipgrid">
<article><img src="/assets/check-six/ships/falcon0.webp" alt="The Falcon" width="160" height="160"><h3>Falcon</h3><small class="price">Free · your starting ship</small><p>The balanced all-rounder. It does everything reasonably well, which makes it the best ship for learning how the game plays.</p>
<dl class="bars"><dt>Armor</dt><dd>{pips(3)}</dd><dt>Firepower</dt><dd>{pips(3)}</dd><dt>Speed</dt><dd>{pips(3)}</dd><dt>Agility</dt><dd>{pips(3)}</dd><dt>Missile defense</dt><dd>{pips(3)}</dd></dl></article>
<article><img src="/assets/check-six/ships/bulwark0.webp" alt="The Bulwark" width="160" height="160"><h3>Bulwark</h3><small class="price">1,500 iron</small><p>Heavy armor and big shells. It can take a beating, but it's slow to turn and slow to fire, and it's a bigger target.</p>
<dl class="bars"><dt>Armor</dt><dd>{pips(5)}</dd><dt>Firepower</dt><dd>{pips(4)}</dd><dt>Speed</dt><dd>{pips(2)}</dd><dt>Agility</dt><dd>{pips(2)}</dd><dt>Missile defense</dt><dd>{pips(4)}</dd></dl></article>
<article><img src="/assets/check-six/ships/viper0.webp" alt="The Viper" width="160" height="160"><h3>Viper</h3><small class="price">1,500 iron</small><p>Blistering speed and quick rolls, but thin armor. Missiles tear right through it, so the Viper's game is dodging everything.</p>
<dl class="bars"><dt>Armor</dt><dd>{pips(1)}</dd><dt>Firepower</dt><dd>{pips(3)}</dd><dt>Speed</dt><dd>{pips(5)}</dd><dt>Agility</dt><dd>{pips(5)}</dd><dt>Missile defense</dt><dd>{pips(1)}</dd></dl></article>
</div>

<h3>Exact differences</h3>
<div class="tablewrap"><table class="stats"><thead><tr><th></th><th>Falcon</th><th>Bulwark</th><th>Viper</th></tr></thead><tbody>
<tr><td>Hit points</td><td>Standard</td><td>+2</td><td>−1</td></tr>
<tr><td>Top speed</td><td>Standard</td><td>20% slower</td><td>35% faster</td></tr>
<tr><td>Rate of fire</td><td>Standard</td><td>30% slower</td><td>15% faster</td></tr>
<tr><td>Damage per shot</td><td>Standard</td><td>60% more</td><td>Standard</td></tr>
<tr><td>Roll recharge</td><td>Standard</td><td>30% slower</td><td>About twice as fast</td></tr>
<tr><td>Flares carried</td><td>Standard</td><td>+1</td><td>−1</td></tr>
<tr><td>Missile hit</td><td>−2 hit points</td><td>−2 hit points</td><td>−3 hit points</td></tr>
<tr><td>Size as a target</td><td>Standard</td><td>Larger</td><td>Smaller</td></tr>
</tbody></table></div>
<p><strong>Which should you fly?</strong> If missiles keep ending your flights, the Bulwark's extra hit points and flare give you room for mistakes. If you've mastered rolls and overshoots, the Viper's speed and quick rolls let you chain kills faster than anything else, as long as you don't get caught.</p>

{shot("hangar", "The hangar screen showing the three ships with stat bars", "The Hangar: tap a ship to compare its stats, then buy it or fly it.")}

<h2>Upgrades</h2>
<p>There are six upgrades, each with eight levels. Buy them in the Hangar between flights, or at a supply drop in the middle of one, where they take effect immediately.</p>
<div class="tablewrap"><table class="stats"><thead><tr><th>Upgrade</th><th>What each level does</th></tr></thead><tbody>
<tr><td>Cannons</td><td>Fires about 10% faster per level. Level 3 adds damage to every shot, level 4 adds a second gun, and level 6 adds damage again.</td></tr>
<tr><td>Armor</td><td>+1 hit point per level.</td></tr>
<tr><td>Engine</td><td>A higher top speed, so you steer and dodge faster.</td></tr>
<tr><td>Flares</td><td>Flares reload faster with every level, and every second level lets you carry one more.</td></tr>
<tr><td>Fuel tank</td><td>+25 fuel capacity per level (a standard tank holds 100), so you can fly longer between canisters.</td></tr>
<tr><td>Magnet</td><td>Pulls nearby iron and fuel toward you from farther away with every level.</td></tr>
</tbody></table></div>
<p>Each upgrade costs the same at each level, whichever one you choose:</p>
<div class="tablewrap"><table class="stats compact"><thead><tr><th>Level</th>{"".join(f"<th>{i+1}</th>" for i in range(8))}</tr></thead><tbody><tr><td>Iron</td>{"".join(f"<td>{c:,}</td>" for c in costs)}</tr></tbody></table></div>
<p>Maxing out one upgrade costs {sum(costs):,} iron in total, so early on it pays to spread your iron around, which also levels up your jet faster.</p>

<h2>Jet levels</h2>
<p>Your jet evolves as you upgrade. Every upgrade you buy, of any kind, counts toward the next jet level, and each level gives you a free perk and a new look:</p>
<div class="tablewrap"><table class="stats"><thead><tr><th>Level</th><th>Name</th><th>Upgrades bought</th><th>Perk</th></tr></thead><tbody>
<tr><td>0</td><td>Base</td><td>0</td><td>Your starting fighter</td></tr>
<tr><td>1</td><td>Radar Array</td><td>3</td><td>Missile locks show sooner, giving you more time to react</td></tr>
<tr><td>2</td><td>Armor Plating</td><td>8</td><td>+1 hit point</td></tr>
<tr><td>3</td><td>Weapon Upgrade</td><td>15</td><td>Wing cannons: two extra lines of fire</td></tr>
<tr><td>4</td><td>Engine Boost</td><td>24</td><td>Rolls recharge 25% faster</td></tr>
<tr><td>5</td><td>Advanced Systems</td><td>36</td><td>Homing rocket pods that seek out enemies on their own</td></tr>
</tbody></table></div>
<p>Each ship has its own six-stage evolution:</p>
<h3>Falcon</h3>{evo("falcon")}
<h3>Bulwark</h3>{evo("bulwark")}
<h3>Viper</h3>{evo("viper")}

<div class="cta"><a class="btn" href="/check-six/">Play Check Six</a><a href="/guides/check-six/">← How to play</a></div>
"""
page("/guides/check-six/ships/", "Check Six ships, upgrades and jet levels | FeroForge",
     "Compare the Falcon, Bulwark and Viper, see every Check Six upgrade and its cost, and how your jet evolves through six levels.",
     ships, section=True, og="hangar")


# ---------------------------------------------------------------------------
# Privacy policy
# ---------------------------------------------------------------------------
privacy = """
<div class="eyebrow">LEGAL</div>
<h1>Privacy policy</h1>
<p class="lead">Short version: FeroForge doesn't collect your personal information, doesn't set tracking cookies, and doesn't track you. Your game progress stays on your own device.</p>
<p class="byline">Last updated December 13, 2026</p>

<h2>Who we are</h2>
<p>FeroForge is an independent game studio. This policy covers feroforge.com, including the games and tools hosted on it: Check Six, Flintwater, FeroPalette, FeroWrangler and the Colonial Companions page. If you have a question about it, see <a href="/contact/">Contact</a>.</p>

<h2>What we collect</h2>
<p><strong>Nothing about you.</strong> FeroForge has no accounts, sign-ups, comment forms or newsletters, and runs no analytics or tracking scripts. We don't sell or share data, because we don't have any to share.</p>
<p>If you email us, we see your email address and whatever you write, and we use it only to reply to you. We don't add you to any mailing list or share your message.</p>

<h2>What stays on your device</h2>
<p>Our games save your progress in your browser's own storage on your device, for example your Check Six iron, upgrades, ships, best scores and settings, or your Flintwater camp and stats. This data never leaves your device and we can't see it. You can delete it at any time by clearing this site's data in your browser settings. Doing so resets your progress. Images you open in FeroPalette or FeroWrangler are processed on your device and are never uploaded.</p>

<h2>Cookies</h2>
<p>FeroForge doesn't set any cookies of its own, and none for tracking or advertising.</p>

<h2>Hosting</h2>
<p>Like every website, our pages are delivered by a hosting provider. FeroForge is served through Cloudflare, and Colonial Companions is hosted on GitHub Pages. When your browser loads a page, these providers process technical information such as your IP address to deliver it and to protect the site from attacks. That's handled under their own privacy policies, and we don't use it to identify or track you.</p>

<h2>Everything is self-hosted</h2>
<p>Our pages load their scripts, styles, fonts and images from FeroForge itself, not from outside services, so visiting doesn't quietly send your information to anyone else. The site also uses a strict security policy that stops its pages from sending data to other websites.</p>

<h2>Links to other sites</h2>
<p>We link to a few other sites, like our profile on X and Colonial Companions on itch.io. Those sites have their own privacy policies, which apply once you go there.</p>

<h2>Children</h2>
<p>Our games are made to be enjoyed by everyone and we don't knowingly collect any information from anyone, including children.</p>

<h2>If this changes</h2>
<p>If we ever add something that handles data differently, such as optional ads in a game, we'll update this page first, explain it in plain language, and ask for your choice where the law or common sense calls for it. We'll never trick anyone into sharing information. The date at the top always shows the latest version.</p>
"""
page("/privacy/", "Privacy policy | FeroForge",
     "FeroForge's privacy policy: no accounts, no tracking, no cookies. Game progress stays on your own device.", privacy)


# ---------------------------------------------------------------------------
# Contact
# ---------------------------------------------------------------------------
contact = """
<div class="eyebrow">CONTACT</div>
<h1>Get in touch</h1>
<p class="lead">Questions, bug reports, ideas for our games, or just want to say hello? We'd love to hear from you.</p>
<div class="cards">
<a class="tile" href="mailto:feroforge@outlook.com"><strong>✉ feroforge@outlook.com</strong><small>Email us about anything: bugs, ideas, business</small></a>
<a class="tile" href="https://x.com/FeroForge" target="_blank" rel="noopener noreferrer"><strong>𝕏 @FeroForge</strong><small>Studio news and messages</small></a>
<a class="tile" href="https://x.com/PlayColonial" target="_blank" rel="noopener noreferrer"><strong>𝕏 @PlayColonial</strong><small>Colonial Companions updates</small></a>
<a class="tile" href="https://ferofish.itch.io/colonial-companions" target="_blank" rel="noopener noreferrer"><strong>itch.io ↗</strong><small>Colonial Companions game page and comments</small></a>
</div>
<h2>Reporting a bug</h2>
<p>It helps a lot to know which game you were playing, what device and browser you were using, and what happened just before the problem. A screenshot is always welcome.</p>
<h2>About FeroForge</h2>
<p>FeroForge is an independent game studio making games and tools for players and creators. Read more on our <a href="/about/">About page</a>.</p>
"""
page("/contact/", "Contact | FeroForge", "How to get in touch with FeroForge about our games and tools.", contact)

# ---------------------------------------------------------------------------
# About
# ---------------------------------------------------------------------------
about = """
<div class="eyebrow">ABOUT US</div>
<h1>About FeroForge</h1>
<p class="lead">FeroForge is an independent game studio. We make games we'd want to play ourselves, and free tools that make game development a little easier for everyone else.</p>

<h2>What we make</h2>
<div class="cards">
<a class="tile" href="/#home"><div class="eyebrow">COZY · IN DEVELOPMENT</div><strong>Colonial Companions</strong><small>A cozy colonial-era companion game. Care for George, cook, garden, fish and make a home. Play it free in your browser.</small></a>
<a class="tile" href="/#checksix"><div class="eyebrow">ARCADE · EARLY PREVIEW</div><strong>Check Six</strong><small>An endless jet dogfight built for phones. Shake the fighters on your tail, beat their missiles and get behind them.</small></a>
<a class="tile" href="/#flintwater"><div class="eyebrow">SURVIVAL · EARLY PREVIEW</div><strong>Flintwater</strong><small>A stone age survival game painted in ink and wash. Start with bare hands, hunt, fish and build, explore six lands where the animals live their own lives, fight through caves, win the trust of a wolf, and grow a camp into a village.</small></a>
<a class="tile" href="/guides/feropalette/"><div class="eyebrow">FREE CREATOR TOOL</div><strong>FeroPalette</strong><small>A pixel art color toolkit: build palettes and ramps, study shading, recolor sprites and check accessibility.</small></a>
</div>
<p>We're also working on our next game, a colony survival game that mixes base building, resource management and tower defense. You'll hear about it here first.</p>

<h2>Why we do it</h2>
<p>Independent developers, especially solo creators, have to be programmer, artist, designer and marketer all at once. A lot of time disappears into fighting tools instead of making the game. We want to cut those obstacles down with tools that are quick to learn, resources that are easy to find, and game assets that are affordable and well made.</p>
<p>We also believe games should be fun above everything else, and that the process of making them should be too. Everything we build starts from that idea.</p>

<h2>How we work</h2>
<ul>
<li><strong>Every game gets its own art.</strong> Characters, backgrounds and animations are made for each project, then tuned in the game until they feel right.</li>
<li><strong>Everything plays in your browser.</strong> No downloads, no installers and no accounts. Open a page and play.</li>
<li><strong>We build in the open.</strong> Our games go up early so players can try them while they grow. Development notes on our <a href="/news/">News page</a> and on X show what's changing and why.</li>
<li><strong>We respect your privacy.</strong> We don't run trackers or collect personal information, and your game progress stays on your own device. Our <a href="/privacy/">privacy policy</a> explains this in plain language.</li>
<li><strong>Transparency comes first.</strong> If we ever add something like optional ads to a game, we'll say so up front, explain how it works and let you choose. We will never trick anyone.</li>
</ul>

<h2>What we value</h2>
<div class="values"><article>Entertainment first</article><article>Accessibility</article><article>Independent creators</article><article>Respect for your time</article><article>Fair pricing</article><article>Creative freedom</article></div>

<h2>Say hello</h2>
<p>We love hearing from players and fellow developers. Email <a href="mailto:feroforge@outlook.com">feroforge@outlook.com</a>, follow <a href="https://x.com/FeroForge" target="_blank" rel="noopener noreferrer">@FeroForge on X</a>, or see all the ways to reach us on the <a href="/contact/">Contact page</a>.</p>
"""
page("/about/", "About FeroForge | Independent game studio",
     "FeroForge is an independent game studio making browser games like Colonial Companions, Check Six and Flintwater, and free creator tools like FeroPalette.", about)


# ---------------------------------------------------------------------------
# FeroPalette guide
# ---------------------------------------------------------------------------
fp = f"""
<nav class="guidetabs" aria-label="FeroPalette"><a href="/guides/feropalette/" aria-current="page">Guide</a><a href="/feropalette/" class="playlink">Open FeroPalette ↗</a></nav>
<div class="eyebrow">FEROPALETTE · GUIDE</div>
<h1>FeroPalette: a free pixel art color toolkit</h1>
<p class="lead">FeroPalette helps you choose colors for pixel art and game projects. Build palettes and shading ramps, generate a coordinated palette for a whole game, study how light falls on simple shapes, recolor sprites, and check your colors for contrast and color vision differences. It's free, needs no account, and runs entirely in your browser.</p>
<p class="byline">By FeroForge · Updated December 10, 2026 · About a 7 minute read</p>

<div class="toc"><strong>On this page</strong><a href="#basics">Color ramps in a nutshell</a><a href="#palette">Palette Studio</a><a href="#master">Master Palette Studio</a><a href="#gradient">Gradient Studio</a><a href="#shading">Shading Studio</a><a href="#library">Palette Library</a><a href="#sprite">Sprite Studio</a><a href="#preview">Preview &amp; Accessibility</a><a href="#projects">Saving and exporting</a><a href="#workflow">A simple workflow</a></div>

<h2 id="basics">Color ramps in a nutshell</h2>
<p>Most pixel art palettes are built from <strong>ramps</strong>: short rows of colors that run from dark to light, like the shades of a red apple from its shadow to its shine. A sprite usually uses a few ramps, one each for skin, clothes, metal and so on.</p>
<p>Good ramps have three things going for them. The steps between shades are clear, so shading reads well at small sizes. The darkest and lightest colors are far enough apart to give real contrast. And the hue shifts slightly along the ramp, usually toward warmer colors in the light and cooler colors in the shadow, which looks far more natural than simply adding black or white. FeroPalette's tools are built around these ideas.</p>

<h2 id="palette">Palette Studio</h2>
<p>Palette Studio is where most palettes start. Choose how to begin:</p>
<ul>
<li><strong>One Color:</strong> pick a key color and a color harmony (analogous, complementary, triadic, split complementary, monochrome or tetradic), choose how many ramps you want, and press <em>Build palette</em>.</li>
<li><strong>From Image:</strong> pull colors from a picture you like.</li>
<li><strong>HEX Codes:</strong> paste colors you already have and build ramps around them.</li>
</ul>
<p>Select any ramp to fine-tune it with sliders: the number of steps, the <strong>hue shift</strong> from shadow to highlight, how dark the darkest shade and how light the lightest shade are, the saturation, and how much the colors fade at the ends. FeroPalette shows the ramp's contrast ratio and whether its shades rise evenly in brightness.</p>
{wide("palette-studio", "Palette Studio showing five color ramps, sliders and shading spheres", "Palette Studio: five ramps built from one key color, with the selected ramp's sliders on the right.")}
<p>Below the ramps, the same colors are shown on shading spheres, a small pixel scene and pixel lettering, so you can judge them in use rather than as swatches. <em>Value check (grey)</em> shows the palette in greyscale, the quickest way to spot two shades that are too close together. The <strong>Palette intelligence</strong> panel previews warmer, cooler, lighter, darker or more muted versions of a ramp, flags unusually large gaps between shades, and points out repeated colors.</p>

<h2 id="master">Master Palette Studio</h2>
<p>Need colors for a whole game rather than one sprite? Master Palette Studio generates a complete palette with eight coordinated color families and 32 to 128 colors. Describe your game with a genre (fantasy, horror, cozy simulation, cyberpunk and more), a theme (forest, desert, space, colonial town, dungeon and others), a character type, a mood and an art style, then press <em>Generate master palette</em>. <em>Variation</em> gives you another take on the same brief.</p>
<p>If you already have a few colors you love, switch to <strong>Base Colors</strong>. FeroPalette keeps your anchor colors and fills the rest of the palette with colors that work with them.</p>
{wide("master-palette", "Master Palette Studio with genre, theme and mood options and a 32-color result", "A 32-color fantasy forest palette, previewed on a pixel scene.")}

<h2 id="gradient">Gradient Studio</h2>
<p>For a quick gradient, choose one base color, how many colors you want and a direction: lighter, darker, more or less saturated, or rotating the hue either way. The strength slider controls how far the gradient travels. Open <em>Advanced gradient controls</em> for finer control, or send the result straight to Palette Studio.</p>
{wide("gradient", "Gradient Studio making six orange shades from one color", "Six shades from a single orange, heading lighter.", 1200, 469)}

<h2 id="shading">Shading Studio</h2>
<p>Shading Studio is a lighting practice space. Pick a shape (sphere, cube, cylinder, cone, torus, pyramid, vase or barrel), a material (matte, metal or fabric) and a resolution, then drag around the preview to move the light. Watch how the highlight and the shadow edge move.</p>
<p>Three modes show different techniques. <strong>Hard</strong> uses clean bands of your ramp colors, <strong>Dither</strong> blends neighboring shades with checkered pixels, and <strong>Smooth</strong> blends freely for comparison. Hard and dither use only your ramp's colors, just like real pixel art. <em>Practice / reveal</em> lets you guess where the light is before checking, and you can export the result as a reference image. Nothing here changes your active palette.</p>
{wide("shading", "Shading Studio lighting a purple pixel sphere", "A 48-pixel sphere lit from the top left with six shades.")}

<h2 id="library">Palette Library</h2>
<p>The library holds over 500 ready-made palettes for materials, themes and moods, from campfire and blue flame to oak, pine and ocean. Search by name or material, sort by quality, and hide near-duplicates. Star the ones you like to find them again later, copy their HEX codes, or open them in Palette Studio to adapt them.</p>
<p>Each palette shows a <strong>quality estimate</strong> out of 100. It measures how wide the range from dark to light is and how well separated the shades are, not whether the colors are beautiful. That part is up to you.</p>
{wide("library", "The palette library showing flame and wood palettes on shaded spheres", "The library: every palette is shown on a shaded sphere so you can see it as a material.")}

<h2 id="sprite">Sprite Studio</h2>
<p>Sprite Studio works on your own artwork. Upload a PNG (best for sprites with transparency), JPEG or WebP, or try the robot or candle sample. It has four modes:</p>
<ul>
<li><strong>Recolor:</strong> try a new palette on the whole sprite, or change individual colors. Dark outlines can be protected so they stay dark.</li>
<li><strong>Color Fixer:</strong> clean up art by merging similar shades and adjusting saturation, contrast and hue, either across the sprite or for one color family. It can also even out the spacing in shading ramps and remove stray single pixels.</li>
<li><strong>Palette Match:</strong> map a sprite to a shared palette so it fits with the rest of your game's art.</li>
<li><strong>Batch Processing:</strong> apply the same palette match or cleanup to many images at once and download them all as a ZIP. Every image keeps its size and transparency.</li>
</ul>
<p>The original and the result are shown side by side, with undo, redo and zoom. Your original is never changed; you export the result as a new PNG.</p>
{wide("sprite", "Sprite Studio with the robot sample shown before and after recoloring", "Sprite Studio with the robot sample loaded and a set of palettes to try.")}

<h2 id="preview">Preview &amp; Accessibility</h2>
<p>Before you commit to a palette, see it in action. This page paints your colors onto sample scenes (a landscape, a village, a space station, a forest, or a character with equipment) in day, dusk or night lighting. You choose which of your colors are used for outlines, shadows, ground, midtones, accents and highlights.</p>
<p>It also checks your text colors against the widely used WCAG contrast guidelines, and simulates three common types of color blindness (protanopia, deuteranopia and tritanopia) plus greyscale. The simulations are approximate, so treat them as a helpful check rather than a guarantee. You can also import GIMP or Aseprite palette files here and compare two palettes to see which colors they share.</p>
{wide("preview", "A pixel landscape painted with the active palette, with color vision and lighting options", "Your palette on a sample landscape, with color vision and lighting options above it.")}

<h2 id="projects">Saving and exporting</h2>
<p>Export from Palette Studio as a list of HEX codes, a <strong>GPL</strong> file for Aseprite or GIMP, the <strong>Lospec</strong> HEX format, <strong>JSON</strong> for code, or a <strong>PNG</strong> of the ramps for any art program.</p>
<p>On the <strong>Projects</strong> page you can save named palettes and come back to them later. They're stored in your own browser, on your own device. Nothing is uploaded, and images you open in Sprite Studio are processed on your device too. Because clearing your browser data would delete saved projects, use <em>Export project backup</em> to keep a copy, and <em>Import project backup</em> to restore it, even on another computer.</p>

<h2 id="workflow">A simple workflow</h2>
<ol>
<li>Start in <strong>Master Palette Studio</strong> with your game's genre and mood, or in <strong>Palette Studio</strong> from one key color.</li>
<li>Tidy each ramp: check it with <em>Value check (grey)</em> and adjust the hue shift until the shadows and highlights feel natural.</li>
<li>Practice shading with those ramps in <strong>Shading Studio</strong>.</li>
<li>Test everything in <strong>Preview &amp; Accessibility</strong>, especially the text and UI colors.</li>
<li>Bring older art in line with <strong>Palette Match</strong> in Sprite Studio.</li>
<li>Export a GPL file for your art program and save a project backup.</li>
</ol>
<div class="cta"><a class="btn" href="/feropalette/">Open FeroPalette</a><a href="/#palette">Back to FeroPalette on the home page →</a></div>
"""
page("/guides/feropalette/", "FeroPalette guide: free pixel art palette and shading toolkit | FeroForge",
     "How to use FeroPalette, FeroForge's free pixel art color toolkit: palettes and ramps, master game palettes, gradients, shading practice, sprite recoloring and accessibility checks.", fp)


# ---------------------------------------------------------------------------
# News / development notes
# ---------------------------------------------------------------------------
news = """
<div class="eyebrow">NEWS</div>
<h1>News &amp; development notes</h1>
<p class="lead">What we're working on and what's changed in our games. For Colonial Companions, see the <a href="/#colonial">development journal</a>.</p>
<div class="cards">
<a class="tile" href="/news/flintwater-ink-and-wash/"><div class="eyebrow">FLINTWATER · DECEMBER 20, 2026</div><strong>Flintwater: ink and wash</strong><small>Every person, animal, building and menu redrawn in ink and soft colour, with painted ground and a parchment map.</small></a>
<a class="tile" href="/news/flintwater-wood-stone-crystal/"><div class="eyebrow">FLINTWATER · DECEMBER 19, 2026</div><strong>Flintwater: wood, stone and crystal</strong><small>Start with nothing, climb through three ages of gear, hunt with the wind, brew potions and poison, and explore a bigger valley.</small></a>
<a class="tile" href="/news/flintwater-caves/"><div class="eyebrow">FLINTWATER · DECEMBER 19, 2026</div><strong>Flintwater: into the caves</strong><small>Eight caves to discover, real-time combat, levels, perks and relics, a huntress to play as, and buildings you can turn.</small></a>
<a class="tile" href="/news/flintwater-village/"><div class="eyebrow">FLINTWATER · DECEMBER 19, 2026</div><strong>Flintwater: from a cave to a village</strong><small>Villagers who move in, bees and honey, paths worn by walking, better tools, real kitchens and a new carved-wood look.</small></a>
<a class="tile" href="/news/flintwater-living-valley/"><div class="eyebrow">FLINTWATER · DECEMBER 19, 2026</div><strong>Introducing Flintwater and its living valley</strong><small>Our new survival game: fishing, boats, archery, five lands, wildlife that lives its own life, and a wolf that can become your dog.</small></a>
<a class="tile" href="/news/check-six-cockpit-and-music/"><div class="eyebrow">CHECK SIX · DECEMBER 13, 2026</div><strong>A cleaner cockpit and a calmer soundtrack</strong><small>Radio support and the barrel roll move into the cockpit panel, three new flight tracks join the theme, and the music stays steady instead of speeding up.</small></a>
<a class="tile" href="/news/ferowrangler-launch/"><div class="eyebrow">FEROWRANGLER · DECEMBER 13, 2026</div><strong>Introducing FeroWrangler</strong><small>Our free sprite sheet tool: messy and AI-made sheets in, clean, lined-up, game-ready animations out.</small></a>
<a class="tile" href="/news/check-six-plane-animation/"><div class="eyebrow">CHECK SIX · DECEMBER 12, 2026</div><strong>Planes that bank and roll in 3D</strong><small>Jets that bank and barrel roll in 3D, live afterburners, smoke trails from damaged planes and sparks on every hit, and fairer missiles after the first boss.</small></a>
<a class="tile" href="/news/colonial-companions-museum-update/"><div class="eyebrow">COLONIAL COMPANIONS · DECEMBER 12, 2026</div><strong>The museum, the battlefield and the town</strong><small>Version 0.4: a museum with 30 real Revolutionary War artifacts to find, an old battlefield and a town to explore, Max's Shop, rain and snow, and a much faster download.</small></a>
<a class="tile" href="/news/check-six-flight-update/"><div class="eyebrow">CHECK SIX · DECEMBER 10, 2026</div><strong>Smoother dogfights, health drops and a new cockpit</strong><small>The biggest Check Six update so far: reworked flying, a proper overshoot, health canisters, a tougher opening, full screen on phones and a brand new HUD.</small></a>
</div>
"""
page("/news/", "News and development notes | FeroForge",
     "News and development notes from FeroForge: updates to Flintwater, Check Six, Colonial Companions and FeroPalette.", news)

post = """
<nav class="guidetabs" aria-label="Check Six"><a href="/news/">← All news</a><a href="/guides/check-six/">How to play</a><a href="/check-six/" class="playlink">Play Check Six ↗</a></nav>
<div class="eyebrow">CHECK SIX · DEVELOPMENT NOTES</div>
<h1>Smoother dogfights, health drops and a new cockpit</h1>
<p class="byline">By FeroForge · December 10, 2026 · About a 4 minute read</p>
<p class="lead">Check Six was fun from the start, but the fights felt stiff. This update was all about how the jet feels in your hands, plus a few things players kept asking for. Here's what changed and why.</p>

<h2>Flying with momentum</h2>
<p>Before, your jet went exactly where your finger went. It was precise, but it felt like dragging a sticker around the screen. Now the jet has momentum: it speeds up and slows down smoothly, and it banks into turns. Pushing up opens the throttle, with speed lines streaming past, and pulling down brakes, with puffs from the airbrakes. The jet still answers quickly, but it finally feels like it has weight.</p>

<h2>A real overshoot</h2>
<p>The heart of Check Six is the overshoot: brake hard so the enemy behind you flies past, then shoot them down. That moment used to be easy to miss. Now, when an enemy overshoots, it's held in yellow brackets for a short window, and time slows down briefly so you can react. Kill it inside the window and you get a <strong>REVERSAL</strong> bonus worth 25% more iron. The window gets shorter as the fight gets harder, so it stays a skill to master.</p>

<h2>Shots that land</h2>
<p>Your guns now get a gentle aim assist, nudging bullets toward an enemy that's nearly lined up. Hits show sparks and play a sound, and a solid hit pauses the action for a split second so you feel it connect. Behind the scenes, the game now checks collisions many more times each second, so fast bullets no longer pass through enemies.</p>

<h2>Health canisters</h2>
<p>Shot-down enemies sometimes drop a health canister that drifts down the screen. Fly through it to repair one point of damage. Canisters are rare, a little more likely when you're down to your last point of health, and squadron leaders always drop one. If you're already at full health, a canister gives you iron instead, so it's never wasted.</p>

<h2>A tougher first few minutes</h2>
<p>The opening was too easy: players cruised until the first squadron leader showed up. Enemies now arrive sooner, more of them can be on screen early, and they start shooting a little earlier. The extra pressure fades out after the first few minutes, so later stages play the same as before.</p>

<h2>Full screen on phones</h2>
<p>On phones, Check Six now switches to full screen and stays upright when you start flying, so the browser's bars don't eat into the sky. On iPhone, where websites can't go full screen, the game shows how to add it to your home screen for the same effect.</p>

<h2>A new cockpit display</h2>
<p>The heads-up display has been redrawn as a single cockpit panel showing your distance, iron, fuel cells, health cells and flares. The pilot button on the panel pauses the game.</p>

<h2>Faster and more private</h2>
<p>The game's fonts used to load from an outside service. They're now stored on FeroForge itself, so the game loads without contacting anyone else. Check Six still has no accounts, no tracking and no cookies. Your progress is saved only on your own device.</p>

<h2>What's next</h2>
<p>We're watching how the new opening feels and tuning the balance as players fly more. If something feels off, or you find a bug, <a href="/contact/">let us know</a>. For tips on all of the above, read the <a href="/guides/check-six/">how-to-play guide</a>.</p>
<div class="cta"><a class="btn" href="/check-six/">Play Check Six</a><a href="/news/">← All news</a></div>
"""
page("/news/check-six-flight-update/", "Check Six update: smoother dogfights, health drops and a new cockpit | FeroForge",
     "What's new in Check Six: momentum flying, a real overshoot with slow motion, aim assist, health canisters, a tougher opening, full screen on phones and a new HUD.", post, section=True, og="dogfight")

