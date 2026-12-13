FeroForge v0.54.0 — deployment candidate
Upload the extracted contents to a new GitHub repository named feroforge. Cloudflare Workers: build command blank, deploy command npx wrangler deploy. The wrangler config serves public/ only. No game binaries are uploaded; the existing GitHub Pages game is embedded. Keep the old site until preview is verified. Test game load, mobile rotation, fullscreen, audio, save/reload and updates on actual devices. Browser storage may be partitioned or blocked in an iframe; existing saves may not transfer. The game itself is unchanged. FeroPalette source is preserved unchanged in public/feropalette/index.html. Journal entries are editorial starter entries, not verified release notes. No external social scripts.

v0.54.1 security and performance: the game loads only after Play is pressed (desktop no longer downloads it on page open); _headers adds a strict Content-Security-Policy and other security headers (FeroPalette gets its own policy and cannot send data anywhere); wrangler serves 404.html for missing pages; journal entries carry their own dates; fixed "FeroPallette" typo.

v0.56.0 Check Six: the jet dogfight game has its own page (#checksix, menu link and a home-page card) and lives in public/check-six/. It loads only after Play is pressed; phones open it on its own page. Everything is self-hosted (script, styles, art, and two OFL fonts, Silkscreen and Outfit, with their licenses in check-six/fonts/), so no visitor data goes to Google or anyone else. _headers gives it its own strict policy: scripts only from this site, no network requests, framed only by FeroForge. Saves (scores, iron, upgrades) stay in the player's browser. Added to sitemap.xml.

v0.56.1 Check Six full screen: on phones the game goes full screen on the first tap (Android and other browsers that allow it) and stays upright, with a Full screen button to get back. iPhones don't allow websites to go full screen, so iPhone players get a tip to add the game to the home screen, where it opens with no browser bar (check-six/manifest.webmanifest, icons). Built from the game source with jetgame tools/build_feroforge.py.

v0.56.2 Check Six: the opening is tougher (missile jets and a second jet arrive sooner, the first jets fire a bit more), easing back to the old curve after the first few minutes.

v0.56.3 Check Six: new HUD art (distance, iron, fuel, health bar, flares, and a Pilot button that pauses).

v0.57.0 Guides and info pages: /guides/check-six/ (how to play) and /guides/check-six/ships/ (ships, upgrades, jet levels) with game screenshots in assets/check-six/, plus /privacy/ and /contact/. Built by tools/pages.py (edit the text there and rerun). Check Six section on the home page has a screenshot strip and guide links; footer links on every page. All added to sitemap.xml.
v0.58.0 - About page, FeroPalette guide with screenshots, News page with Check Six development notes, footer links, sitemap.
v0.59.0 - Colonial Companions journal: entries can carry a screenshot and there is an Update filter; first Update entry (Dec 11: tap off menus to close them, George speaks up at the pond) with assets/colonial/pond-bait-stolen.webp. Every game update gets an Update entry in site.js.
v0.59.1 - Colonial Companions Dec 11 journal entry: added the fishing reward, garden, well and phone pond fixes.
v0.60.0 - Colonial Companions journal: "A bigger world, with birds and bunnies" update entry with assets/colonial/meadow-bunny.webp.
v0.61.0 - Colonial Companions journal: Dec 12 update (museum, battlefield, road into town, drifting clouds) with assets/colonial/museum-battlefield.webp.
v0.62.0 - Colonial Companions journal: Dec 12 "Step inside the museum" update with assets/colonial/museum-inside.webp.
v0.63.0 - Colonial Companions journal: Dec 12 "Fill the museum, rain and snow, and faster loading" update with assets/colonial/rain-farm.webp.
v0.63.1 - Colonial Companions Dec 12 entry: battlefield flags wave; Declaration painting tap fix.
v0.64.0 - Colonial Companions 0.4: news post (news/colonial-companions-museum-update/), home lead/version/current focus updated, journal entry for Max's Shop and the new tree, battlefield picture refreshed, sitemap; all footers show v0.64.0.

v0.65.0 Check Six plane animation: jets bank and barrel roll in 3D (drawn in perspective strips with shading; replaces the squash and the canvas filter that Safari ignored), enemies lean into turns smoothly, live afterburners at each ship's nozzles that stretch with the throttle, smoke trails from badly damaged jets, sparks on hits and a hit flash (effect frames cut from the Fighter Jet Damage sheet into check-six/art/fx_*.png), and the jet no longer stays banked against the screen edge. News post news/check-six-plane-animation/, home tile, sitemap.

v0.65.1 Check Six difficulty: missiles no longer outpace flares after the first squadron leader. One jet locks at a time, a 1.8-3.2 s gap follows each launch, at most 1 homing missile in the air (2 once threat reaches 30), gentler missile-rate curve (min 4.5 s per jet, leaders 0.75x). Flares reload in 7.5 s (was 9), down to 3.5 s with upgrades, and a squadron leader kill gives 2 flares back. Measured with a stationary invincible player over 60 s: late game went from up to 60 missiles a minute (7 at once) to about 19 (2 at once). Guide and news post updated.

v0.65.2 Check Six on wide screens: the game plays in a phone-shaped column (width min(100vw, 60dvh)) centred on a dark backdrop, so computers and sideways tablets get the same fight as phones. body is the column (transform makes fixed overlays stay inside it), the canvas reads its width from body, and the CSS vw sizes use the column width. Phones in portrait are unchanged.

v0.66.0 Check Six music and settings: an original 8-bar chiptune theme (A minor, Am F C G, 132 bpm) synthesised live with Web Audio and looped, so no audio files and the strict CSP is unchanged. Settings screen (title and pause menu) with Music and Sound effects sliders and Mute all, saved with the player's progress; sound effects and music run through separate gain buses. Arrow keys on a focused slider don't steer the jet.
