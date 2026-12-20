"""Builds the website version of Flintwater into public/flintwater/ from the game's source folder.

    python3 tools/build_flintwater.py path/to/Flintwater/source

The game ships as one offline HTML file. Here it is split into a script, a stylesheet, art and two
fonts, and every inline click handler becomes an event listener, so it runs under the strict
security policy in public/_headers (scripts only from this site, no network requests).
The source folder is the "source" folder inside Flintwater.zip.
"""
import hashlib, json, re, sys
from pathlib import Path
from PIL import Image
from fontTools.ttLib import TTFont

SRC = Path(sys.argv[1])
OUT = Path(__file__).resolve().parent.parent / "public" / "flintwater"
ORDER = "logic render solid world ground angling beasts ecology hunt waters archery dog camp life kit bees village fight grow cave hints wildgear squatch river rooted ages ui".split()
(OUT / "art").mkdir(parents=True, exist_ok=True)
(OUT / "fonts").mkdir(exist_ok=True)

PAGES = sorted(p.stem for p in SRC.glob("atlas_*.webp"))  # the sprite sheet comes in pages
for old in list((OUT / "art").glob("*")) + [f for f in (OUT / "fonts").glob("*.woff")]:
    old.unlink()
for name in (*PAGES, "terrain", "cave", "title", "title_tall", "title_logo", "rock"):  # already packed by the game's own build
    (OUT / "art" / f"{name}.webp").write_bytes((SRC / f"{name}.webp").read_bytes())
for src, dst in (("YoungSerif-Regular.ttf", "youngserif.woff"), ("Lora-Bold.ttf", "lora.woff")):
    f = TTFont(SRC / src)
    f.flavor = "woff"
    f.save(OUT / "fonts" / dst)
tag = hashlib.sha256(b"".join(p.read_bytes() for p in sorted((OUT / "art").glob("*.webp")))).hexdigest()[:8]

atlas = json.loads((SRC / "atlas.json").read_text())
atlas["terrain"], atlas["cave"] = (f"art/{n}.webp?v={tag}" for n in ("terrain", "cave"))
atlas["img"] = [f"art/{n}.webp?v={tag}" for n in PAGES]
js = "\n".join((SRC / f"{n}.js").read_text() for n in ORDER)
html = (SRC / "index.html").read_text().replace("%LOGO%", f"art/title_logo.webp?v={tag}")
css = (SRC / "style.css").read_text().replace("/*KIT*/", (SRC / "kit.css").read_text())  # carved wood kit, small enough to stay inline

# inline handlers -> data-do="n", run by one listener
calls = []
def swap(m):
    code = m.group(1)
    if code not in calls:
        calls.append(code)
    return f'data-do="{calls.index(code)}"'
html = re.sub(r'onclick="([^"]+)"', swap, html)
js = re.sub(r'onclick="([^"]+)"', swap, js)
js = ("const ATLAS = " + json.dumps(atlas, separators=(",", ":")) + ";\n" + js +
      "\n/* page buttons */\nconst DO = [" + ", ".join(f"() => {c}" for c in calls) + "];\n"
      "document.addEventListener('click', (e) => {\n  const b = e.target.closest?.('[data-do]');\n  if (b && !b.disabled) DO[b.dataset.do]();\n});\n")
css = (css.replace("data:font/woff2;base64,%FONT%", "fonts/youngserif.woff").replace("data:font/woff2;base64,%BODY%", "fonts/lora.woff")
       .replace("%TITLE%", f"art/title.webp?v={tag}").replace("%TITLETALL%", f"art/title_tall.webp?v={tag}").replace("%ROCK%", f"art/rock.webp?v={tag}"))
assert "%" + "FONT" not in css and "onclick=" not in html + js

def slim(code):
    """Drops whole-line and block comments that start a line, and indentation. Never touches a line
    inside a backtick string, so the game reads the same text."""
    out, tick, block = [], False, False
    for line in code.split("\n"):
        bare = line.strip()
        if block:
            block = "*/" not in bare
            continue
        if not tick:
            if bare.startswith("/*"):
                if "*/" not in bare:
                    block = True
                    continue
                if bare.endswith("*/"):
                    continue
            if not bare or bare.startswith("//"):
                continue
        ticks = len(re.sub(r"\\.", "", line).replace("'`'", "").split("`")) - 1
        out.append(line if tick else bare)
        if ticks % 2:
            tick = not tick
    return "\n".join(out)
full = len(js)
js = slim(js)
print(f"script {full // 1024} KB -> {len(js) // 1024} KB")
v = hashlib.sha256((js + css).encode()).hexdigest()[:8]
html = re.sub(r"<style>.*?</style>", f'<link rel="stylesheet" href="game.css?v={v}">', html, flags=re.S)
html = re.sub(r"<script>.*?</script>", f'<script src="game.js?v={v}"></script>', html, flags=re.S)
html = html.replace("<title>Flintwater</title>", """<title>Flintwater | FeroForge</title>
<meta name="description" content="Flintwater: an ink and wash stone age survival game. Fish, build, hunt with a bow, wear your own paths, brew potions and climb from bare hands to crystal. Free to play in your browser.">
<link rel="canonical" href="https://feroforge.com/flintwater/">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="manifest" href="manifest.webmanifest">
<link rel="apple-touch-icon" href="icon-180.png">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Flintwater">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="theme-color" content="#2b1b16">""")
(OUT / "index.html").write_text(html)
(OUT / "game.js").write_text(js)
(OUT / "game.css").write_text(css)

# icons: the caveman and his dog, on meadow green
Q, PH = atlas["q"], atlas["ph"]
sheets = [Image.open(SRC / f"{n}.webp").convert("RGBA") for n in PAGES]
def cut(n):
    x, y, w, h, ax, ay = atlas["g"][n]
    k, y = y // PH, y % PH
    return sheets[k].crop((x * Q, y * Q, (x + w) * Q, (y + h) * Q)), ax * Q, ay * Q
icon = Image.new("RGBA", (128, 128), "#8a8f52")
for n, x, y in (("dog_s0", 88, 114), ("idle_s0", 40, 116)):
    im, ax, ay = cut(n)
    icon.alpha_composite(im, (max(0, x - ax), max(0, y - ay)))
for s in (180, 192, 512):
    icon.resize((s, s), Image.LANCZOS).convert("RGB").save(OUT / f"icon-{s}.png", optimize=True)
(OUT / "manifest.webmanifest").write_text(json.dumps({
    "name": "Flintwater", "short_name": "Flintwater", "description": "A stone age survival story.", "start_url": "./", "scope": "./",
    "display": "fullscreen", "display_override": ["fullscreen", "standalone"], "background_color": "#2b1b16", "theme_color": "#2b1b16",
    "icons": [{"src": f"icon-{s}.png", "sizes": f"{s}x{s}", "type": "image/png"} for s in (192, 512)]}, indent=2))
print("handlers:", calls)
for p in sorted(OUT.rglob("*")):
    if p.is_file():
        print(f"{p.stat().st_size // 1024:6} KB  {p.relative_to(OUT)}")
