"""Turns Google AdSense on or off for FeroForge in one step.

    python3 tools/ads.py on ca-pub-1234567890123456
    python3 tools/ads.py off
    python3 tools/ads.py status

What "on" does:
  * adds Google's AdSense code (Auto ads) to the head of FeroForge's content pages: home, about,
    contact, privacy, guides and news. It is never added to the games and tools
    (Check Six, Flintwater, FeroPalette, FeroWrangler, Colonial Companions), which keep their locked-down
    security policies, so ads can't run inside them or see what players open.
  * writes public/ads.txt with your publisher ID.
  * loosens the content pages' security policy (public/_headers) just enough for Google's ad and
    consent-message servers.
  * swaps the privacy policy's "no ads, no cookies" wording for an Advertising section, so the
    policy stays true.
"off" puts everything back exactly as it is now.

After turning ads on: in AdSense, set up Privacy & messaging (the European regulations message,
so visitors in the EEA, UK and Switzerland are asked for consent), then open the site with the
browser console open and look for "Content Security Policy" errors.
"""
import re, sys
from pathlib import Path

PUBLIC = Path(__file__).resolve().parent.parent / "public"
NO_ADS = ("feropalette", "ferowrangler", "check-six", "flintwater", "404.html")   # games, tools and error page
MARK, END = "<!--ads-->", "<!--/ads-->"

CSP_OFF = "Content-Security-Policy: default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; frame-src 'self' https://ferofish.github.io; connect-src 'none'; manifest-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'; object-src 'none'"
G = "https://*.google.com https://*.googlesyndication.com https://*.doubleclick.net https://*.gstatic.com https://*.adtrafficquality.google"
CSP_ON = ("Content-Security-Policy: default-src 'none'; "
          f"script-src 'self' https://pagead2.googlesyndication.com https://fundingchoicesmessages.google.com {G}; "
          f"style-src 'self' 'unsafe-inline' {G}; img-src 'self' data: https:; font-src https://*.gstatic.com; "
          f"frame-src 'self' https://ferofish.github.io {G}; connect-src 'self' {G}; "
          "manifest-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'; object-src 'none'")

PRIVACY = [  # (wording without ads, wording with ads)
    ("Short version: FeroForge doesn't collect your personal information, doesn't set tracking cookies, and doesn't track you. Your game progress stays on your own device.",
     "Short version: FeroForge doesn't collect your personal information itself. Some of our pages show ads from Google, which uses cookies. Our games and tools never show ads, and your game progress and the images you open stay on your own device."),
    ("FeroForge has no accounts, sign-ups, comment forms or newsletters, and runs no analytics or tracking scripts. We don't sell or share data, because we don't have any to share.",
     "FeroForge has no accounts, sign-ups, comment forms or newsletters, and runs no analytics scripts of its own. We don't sell data. Our content pages show ads from Google AdSense; see Advertising and cookies below."),
    ("<h2>Cookies</h2>\n<p>FeroForge doesn't set any cookies of its own, and none for tracking or advertising.</p>",
     "<h2>Advertising and cookies</h2>\n<p>FeroForge doesn't set any cookies of its own. Our home page, guides, news and information pages show ads served by Google AdSense. Third-party vendors, including Google, use cookies to serve ads based on your previous visits to this website and other websites. Google's use of advertising cookies enables it and its partners to serve ads to you based on your visits to FeroForge and/or other sites on the internet.</p>\n<p>You can opt out of personalised advertising in <a href=\"https://adssettings.google.com\" target=\"_blank\" rel=\"noopener noreferrer\">Google's Ads Settings</a>, or opt out of some third-party vendors' use of cookies for personalised advertising at <a href=\"https://www.aboutads.info\" target=\"_blank\" rel=\"noopener noreferrer\">aboutads.info</a>. Learn <a href=\"https://policies.google.com/technologies/partner-sites\" target=\"_blank\" rel=\"noopener noreferrer\">how Google uses information from sites that use its services</a>. Visitors in the European Economic Area, the UK and Switzerland are asked for consent before personalised ads are shown, and can change their choice at any time.</p>\n<p>Ads never run inside our games and tools (Check Six, Flintwater, FeroPalette, FeroWrangler and Colonial Companions).</p>"),
    ("Our pages load their scripts, styles, fonts and images from FeroForge itself, not from outside services, so visiting doesn't quietly send your information to anyone else. The site also uses a strict security policy that stops its pages from sending data to other websites.",
     "Our games and tools load their scripts, styles, fonts and images from FeroForge itself, and a strict security policy stops them from sending data to any other website. Our other pages also load Google's advertising code, as described above."),
]
DATE_OFF = "Last updated December 13, 2026"


def pages():
    for f in sorted(PUBLIC.rglob("*.html")):
        rel = f.relative_to(PUBLIC).as_posix()
        if not any(rel.startswith(x) for x in NO_ADS):
            yield f


def on(client):
    if not re.fullmatch(r"ca-pub-\d{16}", client):
        sys.exit("Publisher ID should look like ca-pub-1234567890123456 (from AdSense > Account > Account information).")
    tag = (f'{MARK}<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={client}" '
           f'crossorigin="anonymous"></script>{END}')
    off(quiet=True)
    for f in pages():
        s = f.read_text()
        f.write_text(s.replace("</head>", tag + "</head>", 1))
    (PUBLIC / "ads.txt").write_text(f"google.com, {client.replace('ca-', '')}, DIRECT, f08c47fec0942fa0\n")
    h = PUBLIC / "_headers"; s = h.read_text()
    assert CSP_OFF in s, "_headers changed: update CSP_OFF in tools/ads.py"
    h.write_text(s.replace(CSP_OFF, CSP_ON, 1))
    swap(PUBLIC / "privacy" / "index.html", 0, 1)
    swap(Path(__file__).resolve().parent / "pages.py", 0, 1)
    print("Ads ON for", client, "- now set up Privacy & messaging in AdSense, deploy, and check the console for CSP errors.")


def off(quiet=False):
    for f in pages():
        s = f.read_text()
        s2 = re.sub(re.escape(MARK) + ".*?" + re.escape(END), "", s, flags=re.S)
        if s2 != s: f.write_text(s2)
    (PUBLIC / "ads.txt").unlink(missing_ok=True)
    h = PUBLIC / "_headers"; h.write_text(h.read_text().replace(CSP_ON, CSP_OFF))
    swap(PUBLIC / "privacy" / "index.html", 1, 0)
    swap(Path(__file__).resolve().parent / "pages.py", 1, 0)
    if not quiet: print("Ads OFF: no ad code, no ads.txt, strict security policy and the no-ads privacy policy restored.")


def swap(path, a, b):
    s = path.read_text()
    for pair in PRIVACY:
        s = s.replace(pair[a], pair[b])
    path.write_text(s)


def status():
    n = sum(MARK in f.read_text() for f in pages())
    print(f"ad code on {n} pages; ads.txt {'present' if (PUBLIC / 'ads.txt').exists() else 'absent'}; "
          f"CSP {'ads' if CSP_ON in (PUBLIC / '_headers').read_text() else 'strict'}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    on(sys.argv[2]) if cmd == "on" and len(sys.argv) > 2 else off() if cmd == "off" else status()
