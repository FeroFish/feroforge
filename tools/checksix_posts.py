"""Check Six development posts written after pages.py. Shares the header, menu and footer from pages.py.
Run:  python3 tools/checksix_posts.py"""
from pathlib import Path
src = (Path(__file__).resolve().parent / "pages.py").read_text()
exec(src.split("# ---------------------------------------------------------------------------")[0])  # HEAD, FOOT, page(), shot(), VERSION

TABS = """<nav class="guidetabs" aria-label="Check Six"><a href="/news/">← All news</a><a href="/guides/check-six/">How to play</a><a href="/check-six/" class="playlink">Play Check Six ↗</a></nav>"""

post = TABS + f"""
<div class="eyebrow">CHECK SIX · DEVELOPMENT NOTES</div>
<h1>A cleaner cockpit and a calmer soundtrack</h1>
<p class="byline">By FeroForge · December 13, 2026 · About a 3 minute read</p>
<p class="lead">Two things in Check Six were pulling your eyes away from the fight: the barrel roll and radio support lived in their own little boxes, and the music kept getting louder and busier until it drowned everything out. This update fixes both.</p>

<section class="split"><div>
<h2>Radio and Roll join the cockpit panel</h2>
<p>The cockpit panel at the top of the screen has a new bottom row, drawn to match the rest of it.</p>
<ul>
<li><strong>Radio</strong> shows the support you're charging, like <em>Wingman</em> or <em>Iron Rain</em>, with a meter that fills as you shoot jets down. When it's full it turns gold.</li>
<li><strong>Call in</strong> sits at the end of the row. It lights up when your radio is ready: tap it (or the radio bar) to call in support. While a wingman flies with you, it counts the seconds down. On a keyboard, press R.</li>
<li><strong>Roll</strong> fills up while your barrel roll recharges and shows a blue <em>GO</em> when it's ready.</li>
</ul>
<p>The floating ROLL tag and the big radio button in the corner are gone, so nothing covers the sky anymore.</p>
</div>{shot("dogfight", "The cockpit panel with the new Radio and Roll row, and two enemy fighters behind the player", "The new bottom row: Radio with its charge meter, Roll, and Call in.")}</section>

<h2>Music that stays fun</h2>
<p>The last update made the music build up as fights got harder: busier drums, faster runs and crashes, and a pounding boss theme. It was too much. Now the soundtrack keeps the same steady, catchy feel from the first second to the last:</p>
<ul>
<li>Every flight starts with the Check Six theme.</li>
<li>Three new tracks in the same style, <em>Wingman</em>, <em>Tailspin</em> and <em>Blue Sky</em>, take turns with it so it doesn't get repetitive.</li>
<li>Squadron leaders still get their own theme, now in a darker key at the same easy pace instead of a wall of noise.</li>
</ul>
<p>The music and sound effects sliders in Settings work just like before.</p>

<h2>New screenshots</h2>
<p>The screenshots on the Check Six page and in the <a href="/guides/check-six/">how-to-play guide</a> now show the game as it looks today, with the 3D banking, smoke trails and the new cockpit panel. The guide also has a new section on <a href="/guides/check-six/#radio">radio support</a>.</p>

<h2>What's next</h2>
<p>We'd love to hear how the new music feels over a long flight. If something's off, <a href="/contact/">let us know</a>.</p>
<div class="cta"><a class="btn" href="/check-six/">Play Check Six</a><a href="/news/">← All news</a></div>
"""
page("/news/check-six-cockpit-and-music/", "Check Six update: a cleaner cockpit and a calmer soundtrack | FeroForge",
     "Check Six's radio support and barrel roll move into the cockpit panel, three new flight tracks join the theme, and the music stays steady instead of speeding up.", post, section=True, og="dogfight")
