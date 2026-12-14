"""Builds the FeroWrangler guide and launch post. Shares the header, menu and footer from pages.py.
Run:  python3 tools/ferowrangler_pages.py"""
from pathlib import Path
src = (Path(__file__).resolve().parent / "pages.py").read_text()
exec(src.split("# ---------------------------------------------------------------------------")[0])  # HEAD, FOOT, page(), VERSION


def fig(name, alt, caption, w=1200, h=750):
    return (f'<figure class="shot wide"><img src="/assets/ferowrangler/{name}.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy">'
            f'<figcaption>{caption}</figcaption></figure>')


TABS = """<nav class="guidetabs" aria-label="FeroWrangler"><a href="/guides/ferowrangler/"{a}>Guide</a><a href="/news/ferowrangler-launch/"{b}>Launch notes</a><a href="/ferowrangler/" class="playlink">Open FeroWrangler ↗</a></nav>"""

guide = TABS.format(a=' aria-current="page"', b="") + f"""
<div class="eyebrow">FEROWRANGLER · GUIDE</div>
<h1>How to use FeroWrangler</h1>
<p class="lead">FeroWrangler turns a messy sprite sheet into clean, lined-up animations you can drop straight into a game. This guide covers every step, from opening a sheet to exporting it for your engine, plus tips for the sheets image generators make.</p>
<p class="byline">By FeroForge · Updated December 13, 2026 · About a 7 minute read</p>

<div class="toc"><strong>On this page</strong><a href="#what">What it does</a><a href="#start">Quick start</a><a href="#find">Finding frames</a><a href="#hand">Fixing frames by hand</a><a href="#lineup">Lining frames up</a><a href="#clean">Cleaning up</a><a href="#export">Exporting</a><a href="#engines">Using it in your engine</a><a href="#ai">Tips for AI-made sheets</a><a href="#privacy">Your files stay private</a></div>

<h2 id="what">What it does</h2>
<p>A sprite sheet is one image holding every frame of a character's animations. Getting one to play nicely in a game usually means an evening of cutting frames out by hand, nudging each one so the character doesn't jitter, and padding them all to the same size. Sheets from image generators add more work: name plaques, "WALK – 8 FRAMES" title bars, big portraits, soft see-through edges and frames that slowly change size.</p>
<p>FeroWrangler does that work for you. It finds every frame, groups the frames into animations row by row, skips anything that isn't a frame, plants each character's feet in the same spot in every frame, makes every frame the same size and cleans the edges. You check the result, fix anything you want by hand, and export.</p>
{fig("before-after", "The same walk cycle cut on a plain grid and after FeroWrangler", "Left: frames cut on a plain grid wobble and keep a red halo. Right: the same frames after FeroWrangler.", 1000, 640)}

<h2 id="start">Quick start</h2>
<ol>
<li>Open <a href="/ferowrangler/">FeroWrangler</a>. It works best on a computer.</li>
<li>Drop a sprite sheet onto the page, paste one with <strong>Ctrl+V</strong>, or click <strong>click to open</strong>. PNG, WebP and JPEG all work. No sheet handy? Click <strong>Try a character sheet</strong>.</li>
<li>Look over the animation cards below the sheet. Each one plays its animation, and the frames are numbered on the sheet in the same colour.</li>
<li>Give each animation a name (walk, run, idle) and a speed.</li>
<li>Click <strong>Sheet PNG</strong> and <strong>GIFs</strong> to download.</li>
</ol>
{fig("welcome", "FeroWrangler's welcome screen with two example sheets", "The welcome screen. The two example buttons load a sheet straight away.")}

<h2 id="find">Finding frames</h2>
<p>FeroWrangler works out the background on its own: transparent pixels, one solid colour, or a painted backdrop with panels. If it guesses wrong, change <strong>Background</strong> in the left panel. The other settings in <strong>Find frames</strong>:</p>
<table class="stats"><thead><tr><th>Setting</th><th>What it does</th></tr></thead><tbody>
<tr><td>Edge cut-off</td><td>How see-through a pixel can be and still count. Raise it to drop faint halos; lower it if thin details go missing.</td></tr>
<tr><td>Colour tolerance</td><td>How different from the background a pixel must be, for solid and painted backgrounds.</td></tr>
<tr><td>Attach loose bits within</td><td>Small separate pieces (a hat, a sword tip, a spark) join the nearest frame within this distance.</td></tr>
<tr><td>Ignore specks smaller than</td><td>Tiny dots below this size are treated as dust.</td></tr>
<tr><td>Skip labels, boxes and big portraits</td><td>Leaves out name plaques, title bars and oversized character art.</td></tr>
<tr><td>Layout</td><td><em>Automatic</em> reads rows and splits them at gaps, labels and panel borders. <em>One animation per row</em> treats each row as one animation. <em>Separate sprites</em> cuts out props and icons one by one. <em>Fixed grid</em> takes columns and rows you type in and makes every cell a frame at exactly the cell size.</td></tr>
</tbody></table>
<p>When a sheet has a title bar like "EXPLOSION – 16 FRAMES", FeroWrangler reads the number and cuts that row into exactly that many frames. Long single-row strips are counted automatically too.</p>
{fig("panel-sheet", "A painted sheet with eleven labelled panels of spaceship animations, every frame boxed", "A painted panel sheet: 88 frames in 11 animations found automatically, each shown with its title bar.")}

<h2 id="hand">Fixing frames by hand</h2>
<p>Automatic detection gets most sheets right, and you can fix the rest directly on the sheet. Every change can be undone.</p>
<table class="stats"><thead><tr><th>To do this</th><th>Do this</th></tr></thead><tbody>
<tr><td>Add a frame</td><td>Drag a box on empty space. It joins the animation on that row.</td></tr>
<tr><td>Select frames</td><td>Click a box. Shift-click to pick several.</td></tr>
<tr><td>Move or resize</td><td>Drag a selected box, or drag one of its corners.</td></tr>
<tr><td>Delete a box</td><td>Press <kbd>Delete</kbd> or click <strong>Delete box</strong>.</td></tr>
<tr><td>Leave a frame out</td><td>Press <kbd>L</kbd>, or double-click it in the animation's strip.</td></tr>
<tr><td>Split a box</td><td>Type a number next to <strong>Split into</strong> and press <kbd>S</kbd>.</td></tr>
<tr><td>Merge boxes</td><td>Select two or more in the same animation and press <kbd>M</kbd>.</td></tr>
<tr><td>Move frames to another animation</td><td>Use <strong>Move to…</strong> above the sheet.</td></tr>
<tr><td>Wrong number of frames in a row</td><td>Type the right number in <strong>re-cut into</strong> on the animation's card.</td></tr>
<tr><td>Undo or redo</td><td><kbd>Ctrl</kbd>+<kbd>Z</kbd> and <kbd>Ctrl</kbd>+<kbd>Y</kbd>. This includes setting changes.</td></tr>
</tbody></table>

<h2 id="lineup">Lining frames up</h2>
<p>A character jitters when each frame sits a few pixels differently in its cell. The <strong>Anchor</strong> setting decides which point stays fixed:</p>
<ul>
<li><strong>Smart</strong> (the default) keeps the feet on the ground and the head and body steady. Best for characters.</li>
<li><strong>Feet</strong> keeps the bottom centre fixed.</li>
<li><strong>Centre</strong> and <strong>Centre of mass</strong> suit things that float or spin.</li>
<li><strong>Keep original positions</strong> leaves frames where they were drawn, which is right for effects that move on purpose.</li>
</ul>
<p>Each animation card shows a <em>wobble</em> number: how far the top of the sprite drifts from frame to frame. Lower is steadier. Tick <strong>onion</strong> on a card to see the previous frame faintly behind the current one.</p>
{fig("character-sheet", "A character sheet with a portrait and plaques; eight animations found and lined up", "A character sheet with a portrait and name plaques: 41 frames in 8 animations, each labelled with its plaque.")}

<h2 id="clean">Cleaning up</h2>
<ul>
<li><strong>Crisp edges</strong> turns soft, see-through fringes into a clean outline that matches the sprite.</li>
<li><strong>Remove stray pixels</strong> deletes lone dots left over from the cut-out.</li>
<li><strong>Fix size drift</strong> scales back frames that grew or shrank slightly, which image generators often do. Real pose changes, like crouching, are left alone.</li>
<li><strong>Limit colours</strong> puts every frame on one shared palette of 4 to 128 colours.</li>
<li><strong>True pixel size</strong> shrinks "pixel art" drawn with big blurry blocks down to its real pixels, so it's crisp and small.</li>
<li><strong>⇋ Mirror</strong> on an animation's card adds a flipped copy, so walk right becomes walk left.</li>
</ul>
{fig("explosion-strip", "An explosion strip cut into sixteen evenly spaced frames", "An explosion strip: 16 frames counted automatically and kept where they were drawn.")}

<h2 id="export">Exporting</h2>
<p>The free version on FeroForge exports:</p>
<ul>
<li><strong>Sheet PNG</strong>: a clean sprite sheet, one row per animation, every frame the same size.</li>
<li><strong>GIFs</strong>: a looping preview GIF of each animation.</li>
</ul>
<p>The free version exports the first two animations of a sheet. The <a href="https://ferofish.itch.io/" target="_blank" rel="noopener noreferrer">full version on itch.io</a> exports every animation and adds Godot SpriteFrames and a ready-made Godot scene, engine-ready JSON with frame times and pivot points, each frame as its own PNG, and an all-in-one zip.</p>
<p>Everything you export is yours to use in any project, free or commercial.</p>

<h2 id="engines">Using it in your engine</h2>
<p>Every frame on the exported sheet is the same size, so any engine can slice it with a simple grid. The frame size is shown in the bar above the sheet and on each animation card.</p>
<ul>
<li><strong>Godot 4</strong>: add an AnimatedSprite2D, create a new SpriteFrames, click <em>Add frames from sprite sheet</em>, and enter the columns and rows. Set the texture filter to Nearest for pixel art.</li>
<li><strong>Unity</strong>: set the sprite's mode to Multiple, open the Sprite Editor, and slice by cell size.</li>
<li><strong>GameMaker</strong>: import the sheet as a sprite strip, or use Import Strip Image with the frame size.</li>
<li><strong>Phaser</strong>: load it with <code>this.load.spritesheet(key, url, {{ frameWidth, frameHeight }})</code>.</li>
</ul>

<h2 id="ai">Tips for AI-made sheets</h2>
<ul>
<li>Ask the image generator for a plain or transparent background and gaps between frames. FeroWrangler handles painted panels, but clean sheets come out cleanest.</li>
<li>If the generator writes "8 FRAMES" in a title bar, keep it: FeroWrangler uses the number.</li>
<li>Generated sheets often draw fewer frames than the label says. Check each card, and use <strong>re-cut into</strong> or the hand tools if a row is off.</li>
<li>Turn on <strong>Fix size drift</strong> if a character slowly grows or shrinks across an animation.</li>
<li>Many sites, including itch.io, ask you to say when game art was made with AI. Check the rules where you publish.</li>
</ul>

<h2 id="privacy">Your files stay private</h2>
<p>FeroWrangler runs entirely in your browser. Your sheets are never uploaded, there are no accounts, and the page is locked so it can't send data to any website. See our <a href="/privacy/">privacy policy</a>.</p>
<div class="cta"><a class="btn" href="/ferowrangler/">Open FeroWrangler</a><a href="/#wrangler">Back to FeroWrangler on the home page →</a></div>
"""
page("/guides/ferowrangler/", "FeroWrangler guide: clean up and line up sprite sheets | FeroForge",
     "How to use FeroWrangler, FeroForge's free sprite sheet tool: find every frame, skip labels, line animations up, clean edges and export for Godot, Unity, GameMaker and Phaser.", guide)

post = TABS.format(a="", b=' aria-current="page"') + f"""
<div class="eyebrow">FEROWRANGLER · LAUNCH NOTES</div>
<h1>Introducing FeroWrangler: messy sprite sheets in, game-ready animations out</h1>
<p class="byline">By FeroForge · December 13, 2026 · About a 3 minute read</p>
<p class="lead">We built FeroWrangler because we needed it ourselves. The character sheets for Colonial Companions and the effects for Check Six kept arriving with labels, uneven spacing and soft edges, and cutting them up by hand was eating whole evenings. Now it takes seconds.</p>
{fig("before-after", "Before and after: a jittery walk cycle and the same cycle cleaned up", "The same eight frames: cut on a grid (left) and wrangled (right).", 1000, 640)}

<h2>Built and tested on our own games</h2>
<p>Every rule in FeroWrangler came from a real sheet. We tested it on seven Colonial Companions character sheets (41 frames in 8 animations each, found automatically, including the plaques and portraits), our prop sheets, the Check Six explosion, spark, smoke and enemy strips, and two painted panel sheets from an image generator with 72 and 88 frames. It now gets all of them right, and it also handles JPEGs on white, 4K sheets and tiny 32-pixel pixel art.</p>

<h2>What it does</h2>
<ul>
<li>Finds every frame, even when frames touch or effects break into pieces.</li>
<li>Skips labels, title bars, panel borders and portraits, and reads "8 FRAMES" from a title.</li>
<li>Keeps characters' feet planted and bodies steady, with every frame the same size.</li>
<li>Turns soft edges into a clean outline, removes stray pixels, fixes size drift, mirrors animations and limits colours.</li>
<li>Lets you fix anything by hand on the sheet, with full undo.</li>
</ul>

<h2>Free here, full version on itch.io</h2>
<p>FeroWrangler is free to use on FeroForge, exporting a clean sheet and GIFs. A full version with Godot, JSON and per-frame exports is on <a href="https://ferofish.itch.io/" target="_blank" rel="noopener noreferrer">itch.io</a>, and it helps us keep making free tools.</p>

<h2>Private by design</h2>
<p>Like everything on FeroForge, FeroWrangler runs on your own device. Nothing you open is uploaded.</p>

<h2>Tell us what breaks</h2>
<p>If a sheet doesn't come out right, <a href="/contact/">send it our way</a>. Odd sheets are how FeroWrangler gets better.</p>
<div class="cta"><a class="btn" href="/ferowrangler/">Try FeroWrangler</a><a href="/guides/ferowrangler/">Read the guide →</a></div>
"""
page("/news/ferowrangler-launch/", "Introducing FeroWrangler: clean up messy sprite sheets for free | FeroForge",
     "FeroWrangler is FeroForge's free sprite sheet tool: it finds every frame, skips labels, lines animations up and cleans edges, all in your browser.", post)
