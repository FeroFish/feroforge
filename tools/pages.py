"""Builds FeroForge's standalone pages (guides, privacy, contact) into public/.

Each page shares the same header, menu and footer as the home page, and uses only
style.css (no scripts), so it works under the site's strict security policy.
Edit the page text below, then run:  python3 tools/pages.py
"""
from pathlib import Path

PUBLIC = Path(__file__).resolve().parent.parent / "public"
VERSION = "v0.57.0"

HEAD = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="https://feroforge.com{path}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="article">{og_image}
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta name="theme-color" content="#080b09"><link rel="stylesheet" href="/style.css"></head>
<body class="docpage"><header><a class="brand" href="/"><img src="/assets/emblem.webp" alt=""><strong>Fero<span>Forge</span></strong></a><nav aria-label="Main navigation"><a href="/#home">Home</a><a href="/#colonial">Colonial Companions</a><a href="/#checksix"{cs}>Check Six</a><a href="/#palette">FeroPalette</a><a href="/#about">About</a></nav><a class="social" href="https://x.com/FeroForge" target="_blank" rel="noopener noreferrer" aria-label="FeroForge on X">𝕏</a></header>
<main class="doc">"""

FOOT = """</main><footer><img src="/assets/emblem.webp" alt=""><span>© 2026 FeroForge · {version}</span><span class="footlinks"><a href="/guides/check-six/">Check Six guide</a><a href="/privacy/">Privacy</a><a href="/contact/">Contact</a><a href="https://x.com/FeroForge" target="_blank" rel="noopener noreferrer">𝕏 @FeroForge</a></span></footer></body></html>
"""

CS_TABS = """<nav class="guidetabs" aria-label="Check Six guides"><a href="/guides/check-six/"{a}>How to play</a><a href="/guides/check-six/ships/"{b}>Ships &amp; upgrades</a><a href="/check-six/" class="playlink">Play Check Six ↗</a></nav>"""


def shot(name, alt, caption):
    return (f'<figure class="shot"><img src="/assets/check-six/{name}.webp" alt="{alt}" width="540" height="1080" loading="lazy">'
            f'<figcaption>{caption}</figcaption></figure>')


def page(path, title, desc, body, section=False, og=None):
    og_image = f'<meta property="og:image" content="https://feroforge.com/assets/check-six/{og}.webp">' if og else ""
    html = HEAD.format(title=title, desc=desc, path=path, og_image=og_image,
                       cs=' aria-current="page"' if section else "") + body + FOOT.format(version=VERSION)
    out = PUBLIC / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    print("wrote", out.relative_to(PUBLIC))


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
<p class="byline">By FeroForge · Updated December 10, 2026 · About a 6 minute read</p>

<div class="toc"><strong>On this page</strong><a href="#goal">The goal</a><a href="#controls">Controls</a><a href="#six">Checking your six: the overshoot</a><a href="#missiles">Missiles and flares</a><a href="#rolls">Barrel rolls</a><a href="#hud">Reading the HUD</a><a href="#fuel">Fuel and health</a><a href="#iron">Earning iron</a><a href="#leaders">Squadron leaders and supply drops</a><a href="#missions">Missions and ranks</a><a href="#tips">Tips from the hangar</a></div>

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
<li><strong>Flares:</strong> tap to drop a spread of flares. Any missile that's chasing you swaps to the flares and stays fooled. You carry a few flares and they slowly reload one at a time.</li></ul>
<p>Timing matters more than spamming. Flares only fool missiles that are already in the air, so dropping them during the lock-on wastes them. Wait for the launch warning, then drop them. Each missile you decoy counts toward missions.</p>
<p>A missile hit costs two hit points (three if you fly the Viper), so missiles are the main thing that ends flights early.</p>
</div>{shot("missile-flares", "Two missiles chase the player toward a spread of flares", "Two missiles launched. Flares out, and they're already turning away.")}</section>

<h2 id="rolls">Barrel rolls</h2>
<p>A fast sideways flick sends your jet into a barrel roll. While it's rolling, bullets and missiles pass straight through it, and it slides sideways to get out of harm's way. Rolls need to recharge between uses. The <strong>ROLL</strong> light under the HUD glows blue when one is ready.</p>
<p>Rolls are your emergency button: a well-timed roll even makes a missile fly straight past you, which is perfect when you're out of flares. They also get you out of a burst of bullets you can't steer around. Enemies roll too, especially the tougher ones, so don't be surprised when a jet in your sights spins out of the way.</p>

<section class="split" id="hud"><div>
<h2>Reading the HUD</h2>
<p>The bar along the top tells you everything at a glance:</p>
<ul><li><strong>Distance:</strong> how far you've flown this flight.</li>
<li><strong>Iron:</strong> the iron you've picked up this flight. It's banked the moment you collect it, so it's yours to keep even if you get shot down.</li>
<li><strong>Fuel:</strong> ten cells that slowly drain. They flash orange when you're running low.</li>
<li><strong>Health:</strong> one cell per hit point. Armor upgrades and heavier ships add more cells.</li>
<li><strong>Flares:</strong> how many you have ready.</li>
<li><strong>Pilot:</strong> tap it to pause.</li></ul>
<p>Below the bar you'll see the ROLL light, your current rank, and <strong>UPGRADE READY</strong> when you have enough iron to buy something at the next supply drop.</p>
</div>{shot("dogfight", "The player's jet with two enemy fighters on its tail", "Two fighters on your six, and the HUD showing distance, iron, fuel, health and flares.")}</section>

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
<p class="byline">Last updated December 10, 2026</p>

<h2>Who we are</h2>
<p>FeroForge is an independent game studio. This policy covers feroforge.com, including the games and tools hosted on it: Check Six, FeroPalette and the Colonial Companions page. If you have a question about it, see <a href="/contact/">Contact</a>.</p>

<h2>What we collect</h2>
<p><strong>Nothing about you.</strong> FeroForge has no accounts, sign-ups, comment forms or newsletters, and runs no analytics or tracking scripts. We don't sell or share data, because we don't have any to share.</p>
<p>If you email us, we see your email address and whatever you write, and we use it only to reply to you. We don't add you to any mailing list or share your message.</p>

<h2>What stays on your device</h2>
<p>Our games save your progress in your browser's own storage on your device, for example your Check Six iron, upgrades, ships, best scores and settings. This data never leaves your device and we can't see it. You can delete it at any time by clearing this site's data in your browser settings. Doing so resets your progress.</p>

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
<p>FeroForge is an independent game studio making games and tools for players and creators. Read more on our <a href="/#about">About page</a>.</p>
"""
page("/contact/", "Contact | FeroForge", "How to get in touch with FeroForge about our games and tools.", contact)
