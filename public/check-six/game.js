
{
'use strict';
const $ = id => document.getElementById(id), cv = $('cv'), cx = cv.getContext('2d');
let W = 0, H = 0, U = 1, DPR = 1;
function resize() { DPR = Math.min(3, devicePixelRatio || 1); W = document.body.clientWidth || innerWidth; H = innerHeight; /* the body is the phone-shaped play column */ cv.width = W * DPR; cv.height = H * DPR; U = Math.max(0.75, Math.min(W / 400, H / 760, 1.7)); cx.imageSmoothingEnabled = false; }
addEventListener('resize', resize); resize();
const rnd = (a, b) => a + Math.random() * (b - a), clamp = (v, a, b) => Math.max(a, Math.min(b, v)), dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);

/* ---------- save data (this device only) ---------- */
const SAVE_KEY = 'checksix.save.v1';
const UPGRADES = [
  ['gun', 'Cannons', 'Fire faster and hit harder'], ['armor', 'Armor', '+1 hit point'], ['engine', 'Engine', 'Steer faster'],
  ['flares', 'Flares', 'Carry more, reload sooner'], ['tank', 'Fuel tank', 'Fly longer between refuels'], ['magnet', 'Magnet', 'Pull in iron and fuel']];
const MAXLV = 8;
const fresh = () => ({ ship: 'falcon', owned: ['falcon'], coins: 0, best: 0, bestDist: 0, kills: 0, flights: 0, up: { gun: 0, armor: 0, engine: 0, flares: 0, tank: 0, magnet: 0 }, missions: null, mDone: 0, muted: false, tut: 0, musicVol: 50, sfxVol: 80 });
let S = fresh();
try { const v = JSON.parse(localStorage.getItem(SAVE_KEY)); if (v && typeof v === 'object') S = { ...fresh(), ...v, up: { ...fresh().up, ...(v.up || {}) } }; } catch (e) {}
const save = () => { try { localStorage.setItem(SAVE_KEY, JSON.stringify(S)); } catch (e) {} };
const cost = lv => Math.round(60 * Math.pow(1.65, lv));
const RANKS = [[0, 'Cadet'], [5, 'Wingman'], [15, 'Pilot'], [35, 'Captain'], [70, 'Major'], [120, 'Ace'], [200, 'Top Ace'], [350, 'Squadron Leader'], [600, 'Legend']];
const rankOf = k => RANKS.filter(r => k >= r[0]).pop()[1];
// the jet evolves as you upgrade; each level brings a perk that matches its name
const JET_LEVELS = [[0, 'Base', 'Your starting fighter'], [3, 'Radar Array', 'Missile locks show sooner'], [8, 'Armor Plating', '+1 hit point'], [15, 'Weapon Upgrade', 'Wing cannons: two extra lines of fire'], [24, 'Engine Boost', 'Rolls recharge 25% faster'], [36, 'Advanced Systems', 'Homing rocket pods']];
// three airframes; stats follow from how each one is built
const SHIPS = {
  falcon: { name: 'Falcon', art: 'jet', price: 0, blurb: 'Balanced all-rounder. Good at everything.', hp: 0, speed: 1, fire: 1, dmg: 1, roll: 1, missile: 2, flares: 0, hit: 24, size: 1,
    bars: { Armor: 3, Firepower: 3, Speed: 3, Agility: 3, 'Missile defense': 3 } },
  bulwark: { name: 'Bulwark', art: 'bulwark', price: 1500, blurb: 'Heavy armor and big shells. Slow to turn, slow to fire, and a bigger target.', hp: 2, speed: 0.8, fire: 1.3, dmg: 1.6, roll: 1.3, missile: 2, flares: 1, hit: 28, size: 1.1,
    bars: { Armor: 5, Firepower: 4, Speed: 2, Agility: 2, 'Missile defense': 4 } },
  viper: { name: 'Viper', art: 'viper', price: 1500, blurb: 'Blistering speed and quick rolls, but thin armor. Missiles tear right through it.', hp: -1, speed: 1.35, fire: 0.85, dmg: 1, roll: 0.55, missile: 3, flares: -1, hit: 20, size: 0.92,
    bars: { Armor: 1, Firepower: 3, Speed: 5, Agility: 5, 'Missile defense': 1 } } };
const ship = () => SHIPS[S.ship] || SHIPS.falcon;
const upgradesBought = () => Object.values(S.up).reduce((a, b) => a + b, 0);
const jetLevel = () => JET_LEVELS.filter(l => upgradesBought() >= l[0]).length - 1;

/* ---------- missions: always three, each finished in one flight ---------- */
const MTYPES = [
  { k: 'kills', t: n => `Shoot down ${n} jets`, n: d => 3 + d * 3 }, { k: 'decoys', t: n => `Decoy ${n} missiles with flares`, n: d => 2 + d * 2 },
  { k: 'dist', t: n => `Fly ${n.toLocaleString()} m`, n: d => 1500 + d * 1500 }, { k: 'coins', t: n => `Collect ${n} iron`, n: d => 40 + d * 40 },
  { k: 'combo', t: n => `Reach a x${n} combo`, n: d => 2 + Math.min(d, 6) }, { k: 'fuel', t: n => `Grab ${n} fuel cans`, n: d => 3 + d * 2 },
  { k: 'leaders', t: n => `Down ${n} squadron leader${n > 1 ? 's' : ''}`, n: d => 1 + Math.floor(d / 2) }, { k: 'nohit', t: n => `Down ${n} jets without a scratch`, n: d => 2 + d }, { k: 'rolls', t: n => `Dodge ${n} shots with barrel rolls`, n: d => 3 + d * 3 }];
function newMission(exclude) { const d = Math.floor(S.mDone / 3), pool = MTYPES.filter(m => !exclude.includes(m.k)), m = pool[Math.floor(Math.random() * pool.length)]; const n = m.n(d); return { k: m.k, n, text: m.t(n), reward: 50 + d * 30 }; }
if (!Array.isArray(S.owned) || !S.owned.includes('falcon')) S.owned = ['falcon', ...(Array.isArray(S.owned) ? S.owned : [])]; if (!SHIPS[S.ship] || !S.owned.includes(S.ship)) S.ship = 'falcon';
if (Array.isArray(S.missions)) S.missions.forEach(m => { m.reward = Math.min(m.reward, 50 + Math.floor(S.mDone / 3) * 30); });
if (!Array.isArray(S.missions) || S.missions.length !== 3) { S.missions = []; while (S.missions.length < 3) S.missions.push(newMission(S.missions.map(m => m.k))); save(); }

/* ---------- art ---------- */
const img = src => { const i = new Image(); i.src = src; return i; };
const ART = { jet: img('art/jet0.png'), ships: Object.fromEntries(['jet', 'bulwark', 'viper'].map(n => [n, [0, 1, 2, 3, 4, 5].map(i => img(`art/${n}${i}.png`))])), fireball: img('art/fireball.png'), clouds: [0, 1, 2, 3, 4, 5, 6, 7].map(i => img(`art/cloud${i}.png`)), fuel: img('art/fuel.png'), iron: img('art/iron.png'), enemy: img('art/enemy.png'), boss: img('art/boss.png'), boom: img('art/boom.png'), heal: img('art/heal.png'), missile: img('art/missile.png'), smoke: img('art/fx_smoke.png'), spark: img('art/fx_spark.png'), hitfx: img('art/fx_flash.png') };
// engine nozzles per ship and jet level, as fractions of the sprite: [centre x, flame top, flame tip, width]
const NOZ = {"jet":[[[0.423,0.82,0.991,0.089],[0.596,0.82,0.991,0.089]],[[0.411,0.813,0.995,0.082],[0.58,0.813,0.991,0.092]],[[0.407,0.799,0.996,0.087],[0.58,0.795,0.987,0.087]],[[0.41,0.798,0.987,0.091],[0.583,0.798,0.991,0.086]],[[0.401,0.803,0.996,0.102],[0.588,0.803,0.996,0.092]],[[0.119,0.849,0.898,0.034],[0.38,0.796,0.996,0.123],[0.57,0.796,0.996,0.128],[0.833,0.853,0.898,0.034]]],"bulwark":[[[0.385,0.812,0.995,0.102],[0.619,0.812,0.99,0.102]],[[0.381,0.816,0.996,0.099],[0.615,0.816,0.987,0.105]],[[0.386,0.821,0.987,0.112],[0.618,0.821,0.996,0.107]],[[0.381,0.818,0.991,0.1],[0.61,0.818,0.996,0.111]],[[0.387,0.813,0.991,0.108],[0.611,0.813,0.996,0.113]],[[0.377,0.801,0.996,0.107],[0.58,0.801,0.996,0.117]]],"viper":[[[0.385,0.79,0.99,0.116],[0.619,0.785,0.99,0.11]],[[0.386,0.798,0.986,0.114],[0.619,0.798,0.991,0.114]],[[0.396,0.805,0.991,0.105],[0.605,0.805,0.995,0.105]],[[0.392,0.806,0.991,0.104],[0.606,0.806,0.991,0.109]],[[0.363,0.805,0.991,0.102],[0.572,0.805,0.991,0.102]],[[0.376,0.812,0.988,0.101],[0.577,0.816,0.992,0.096]]]}, BLUE_FLAME = { jet: 5, bulwark: 5 };
// draw frame f of a horizontal sprite strip, centred at x,y, w wide
function frameOf(im, n, f, x, y, w, rot = 0) { if (!im.complete || !im.naturalWidth) return; const fw = im.naturalWidth / n, fh = im.naturalHeight, h = w * fh / fw; cx.save(); cx.translate(x, y); if (rot) cx.rotate(rot); cx.drawImage(im, (f % n) * fw, 0, fw, fh, -w / 2, -h / 2, w, h); cx.restore(); }
function boom(x, y, size) { if (G) G.booms.push({ x, y, s: size * U, t: 0 }); }
const tinted = {};
function enemySprite(tier) {
  if (tier === 4) return ART.boss; // squadron leader
  if (tinted[tier]) return tinted[tier]; const j = ART.enemy; if (!j.complete || !j.naturalWidth) return j;
  if (tier === 0) return (tinted[0] = j);
  // tougher tiers: same fighter, tinted so players learn to read the threat
  const c = document.createElement('canvas'); c.width = j.naturalWidth; c.height = j.naturalHeight; const g = c.getContext('2d');
  g.drawImage(j, 0, 0); g.globalCompositeOperation = 'source-atop'; g.fillStyle = ['', 'rgba(255,140,0,.28)', 'rgba(120,40,200,.34)', 'rgba(5,5,12,.45)'][tier]; g.fillRect(0, 0, c.width, c.height);
  return (tinted[tier] = c);
}
/* ---------- sound: tiny synth, no files ---------- */
// Everything is made on the fly with Web Audio: no sound files to download, and the music is our own composition.
// Effects and music each run through their own volume (Settings), then a master that "Mute all" switches off.
let AC = null, MASTER = null, SFXBUS = null, MUSBUS = null;
function buses(c) { AC = c; MASTER = c.createGain(); SFXBUS = c.createGain(); MUSBUS = c.createGain(); NOISE = null;
  const comp = (th, ratio, att, rel) => { const k = c.createDynamicsCompressor(); k.threshold.value = th; k.ratio.value = ratio; k.attack.value = att; k.release.value = rel; return k; };
  const glue = comp(-20, 4, 0.004, 0.15), make = c.createGain(); make.gain.value = 1.6; // squeezes the music so it hits hard without spiking
  MUSBUS.connect(glue).connect(make).connect(MASTER); SFXBUS.connect(MASTER);
  const lim = comp(-4, 20, 0.002, 0.1); lim.knee.value = 0; MASTER.connect(lim).connect(c.destination); } // a limiter so effects plus music never crackle
function audio() { if (!AC) { try { buses(new (window.AudioContext || window.webkitAudioContext)()); setVolumes(); } catch (e) { AC = null; } } if (AC && AC.state === 'suspended') AC.resume().catch(() => {}); return AC; }
function setVolumes() { if (!AC) return; const t = AC.currentTime, cv = v => Math.pow(clamp(v, 0, 100) / 100, 1.6); // a curve that feels even across the slider
  MASTER.gain.setTargetAtTime(S.muted ? 0 : 1, t, 0.03); SFXBUS.gain.setTargetAtTime(cv(S.sfxVol ?? 80) * 1.25, t, 0.03); MUSBUS.gain.setTargetAtTime(cv(S.musicVol ?? 50), t, 0.03); }
function tone(f, d, type = 'square', v = 0.06, slide = 0, at = 0, bus = null) { if (S.muted || !audio()) return; try { const o = AC.createOscillator(), g = AC.createGain(), t = at || AC.currentTime; o.type = type; o.frequency.setValueAtTime(f, t); if (slide) o.frequency.exponentialRampToValueAtTime(Math.max(30, f + slide), t + d); g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(0.0001, t + d); o.connect(g).connect(bus || SFXBUS); o.start(t); o.stop(t + d + 0.02); } catch (e) {} }
let NOISE = null;
function noise(d, v = 0.12, at = 0, bus = null, hp = 0) { if (S.muted || !audio()) return; try { if (!NOISE) { const n = AC.sampleRate * 1, b = AC.createBuffer(1, n, AC.sampleRate), x = b.getChannelData(0); for (let i = 0; i < n; i++) x[i] = Math.random() * 2 - 1; NOISE = b; }
  const t = at || AC.currentTime, s = AC.createBufferSource(), g = AC.createGain(); s.buffer = NOISE; g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(0.0001, t + d); let node = s;
  if (hp) { const f = AC.createBiquadFilter(); f.type = 'highpass'; f.frequency.value = hp; node = s.connect(f); } node.connect(g).connect(bus || SFXBUS); s.start(t, Math.random() * 0.5); s.stop(t + d + 0.02); } catch (e) {} }
/* ---------- music: original chiptune tracks, written for Check Six ----------
   Flight themes take turns (each plays a couple of loops, then hands over at the end of a phrase) so no tune wears
   out. Every flight opens with the Check Six theme. All of them share one tempo and one steady arrangement: calm in
   the menus, then drums and the lead melody in flight. A squadron leader brings in its own theme, in a minor key at
   the same pace. Notes are written as names ("E5"), '.' holds the previous note, '-' is a rest. */
const SONGS = {
  sixer: { name: 'Check Six', bpm: 150, roots: ['A2', 'F2', 'C3', 'G2'], chords: [['A4', 'C5', 'E5'], ['F4', 'A4', 'C5'], ['G4', 'C5', 'E5'], ['G4', 'B4', 'D5']],
    bass: 'RRORRRORRRORRROF', lead: [
      'E5 . E5 . A5 . E5 . G5 . E5 . D5 . C5 .', 'C5 . C5 . F5 . C5 . E5 . C5 . A4 . C5 .', 'G5 . G5 . E5 . C5 . D5 . E5 . G5 . A5 .', 'B5 . . . G5 . D5 . G5 . A5 . B5 . D6 .',
      'E5 . . D5 E5 . C5 . A4 . . . C5 . D5 .', 'C5 . . A4 C5 . F5 . E5 . D5 . C5 . . .', 'C5 . D5 . E5 . G5 . E5 . D5 . C5 . D5 .', 'D5 . . . B4 . D5 . G5 . . F5 D5 . B4 .'] },
  wingman: { name: 'Wingman', bpm: 150, roots: ['C3', 'G2', 'A2', 'F2'], chords: [['C5', 'E5', 'G5'], ['B4', 'D5', 'G5'], ['A4', 'C5', 'E5'], ['A4', 'C5', 'F5']],
    bass: 'R.ORR.ORR.ORR.OF', lead: [
      'E5 . G5 . C6 . G5 . E5 . G5 . D5 . C5 .', 'D5 . G5 . B5 . G5 . D5 . G5 . B4 . D5 .', 'C5 . E5 . A5 . E5 . C6 . B5 . A5 . E5 .', 'F5 . . . A5 . C6 . A5 . G5 . F5 . E5 .',
      'G5 . . E5 G5 . C6 . G5 . . . E5 . D5 .', 'D5 . . B4 D5 . G5 . F5 . E5 . D5 . . .', 'E5 . C5 . E5 . A5 . G5 . E5 . C5 . E5 .', 'F5 . . . E5 . . . D5 . . . G5 . B5 .'] },
  tailspin: { name: 'Tailspin', bpm: 150, roots: ['E2', 'C3', 'G2', 'D3'], chords: [['G4', 'B4', 'E5'], ['G4', 'C5', 'E5'], ['G4', 'B4', 'D5'], ['F#4', 'A4', 'D5']],
    bass: 'RRORRRORRRORRROF', lead: [
      'B5 . G5 . E5 . G5 . B5 . E6 . D6 . B5 .', 'C6 . G5 . E5 . G5 . C6 . E6 . D6 . C6 .', 'B5 . . . G5 . D5 . G5 . A5 . B5 . D6 .', 'A5 . . . F#5 . D5 . F#5 . A5 . D6 . A5 .',
      'E6 . . D6 E6 . B5 . G5 . . . B5 . D6 .', 'E6 . . D6 C6 . G5 . E5 . . . G5 . C6 .', 'D6 . B5 . G5 . B5 . D6 . E6 . D6 . B5 .', 'A5 . . . F#5 . . . E5 . F#5 . A5 . B5 .'] },
  bluesky: { name: 'Blue Sky', bpm: 150, roots: ['D3', 'A2', 'B2', 'G2'], chords: [['F#4', 'A4', 'D5'], ['E4', 'A4', 'C#5'], ['F#4', 'B4', 'D5'], ['G4', 'B4', 'D5']],
    bass: 'R.R.ROR.R.R.ROFO', lead: [
      'A5 . . . F#5 . A5 . D6 . . . C#6 . A5 .', 'C#6 . . . A5 . E5 . A5 . . . E5 . C#5 .', 'D5 . F#5 . B5 . . . A5 . F#5 . D5 . F#5 .', 'G5 . . . A5 . B5 . D6 . . . B5 . A5 .',
      'F#5 . F#5 . E5 . D5 . E5 . F#5 . A5 . . .', 'E5 . E5 . D5 . C#5 . D5 . E5 . A5 . . .', 'B5 . . . A5 . F#5 . D5 . F#5 . A5 . B5 .', 'D6 . . . B5 . . . G5 . A5 . B5 . C#6 .'] },
  boss: { name: 'Squadron Leader', bpm: 150, boss: true, roots: ['C3', 'G#2', 'D#3', 'A#2'], chords: [['C5', 'D#5', 'G5'], ['C5', 'D#5', 'G#5'], ['A#4', 'D#5', 'G5'], ['A#4', 'D5', 'F5']],
    bass: 'RRORRRORRRORRROF', lead: [
      'G5 . . . G5 . D#5 . G5 . C6 . A#5 . G5 .', 'G#5 . . . G#5 . D#5 . G#5 . C6 . A#5 . G#5 .', 'G5 . A#5 . D#6 . A#5 . G5 . A#5 . D#5 . G5 .', 'F5 . . . D5 . F5 . A#5 . . . A#5 . C6 .',
      'C6 . . A#5 C6 . G5 . D#5 . . . G5 . C6 .', 'C6 . . A#5 G#5 . D#5 . C5 . . . D#5 . G#5 .', 'A#5 . G5 . D#5 . G5 . A#5 . D#6 . D6 . A#5 .', 'D6 . . . C6 . . . A#5 . . . G5 . . .'] },
};
const FLIGHT = ['sixer', 'wingman', 'tailspin', 'bluesky'];
const NOTE = { C: 0, 'C#': 1, D: 2, 'D#': 3, E: 4, F: 5, 'F#': 6, G: 7, 'G#': 8, A: 9, 'A#': 10, B: 11 };
const midi = n => NOTE[n.slice(0, -1)] + 12 * (+n.slice(-1) + 1), hz = m => 440 * Math.pow(2, (m - 69) / 12);
for (const k in SONGS) { const s = SONGS[k]; s.r = s.roots.map(midi); s.c = s.chords.map(c => c.map(midi)); s.l = s.lead.map(row => row.split(' ').map(t => t === '.' ? -1 : t === '-' ? 0 : midi(t))); }
const DRUMS = { // k kick, s snare, h hats (x = closed, o = open); [menus, flight]
  k: ['x.......x.......', 'x.....x.x.......'], s: ['................', '....x.......x...'], h: ['x.x.x.x.x.x.x.x.', 'xxxxxxxxxxxxxxxx'] }, FILL = '....x...x.xxxxxx';
const MUS = { on: false, next: 0, step: 0, song: 'sixer', loops: 0, want: null, heat: 0.25, last: '' };
function pickFlight() { const pool = FLIGHT.filter(k => k !== MUS.last && k !== MUS.song); return pool[Math.floor(Math.random() * pool.length)] || 'sixer'; }
function musicStep(t) { const so = SONGS[MUS.song], sd = 60 / so.bpm / 4, i = MUS.step, bar = Math.floor(i / 16), s = i % 16, nb = so.r.length, c = bar % nb, B = MUSBUS;
  const lvl = MUS.heat >= 0.35 ? 1 : 0, fill = bar % 8 === 7 && lvl === 1; // two steady levels: menus and flight. The music never speeds up or piles on.
  const K = DRUMS.k[lvl], Sn = fill ? FILL : DRUMS.s[lvl], Hh = DRUMS.h[lvl];
  if (K[s] === 'x') tone(160, 0.17, 'sine', 0.34, -120, t, B);
  if (Sn[s] === 'x') { noise(0.14, fill && s > 8 ? 0.1 + (s - 8) * 0.008 : 0.15, t, B, 1400); tone(190, 0.07, 'triangle', 0.08, -60, t, B); }
  if (Hh[s] !== '.') noise(Hh[s] === 'o' ? 0.16 : 0.03, s % 2 ? 0.03 : 0.05, t, B, 7000);
  const bc = so.bass[s]; if (bc !== '.') { const r = so.r[c] + (bc === 'O' ? 12 : bc === 'F' ? 7 : 0); tone(hz(r), sd * 0.9, 'triangle', 0.22, 0, t, B); }
  const ch = so.c[c]; tone(hz(ch[s % 3]), sd * 0.85, 'square', 0.022, 0, t, B);
  if (lvl === 1) { const row = so.l[bar % so.l.length], n = row[s]; if (n > 0) { let len = 1; while (s + len < 16 && row[s + len] < 0) len++; const d = sd * len * 0.95;
    tone(hz(n), d, 'square', 0.042, 0, t, B); tone(hz(n) * 1.006, d, 'square', 0.018, 0, t, B); // a slightly detuned double makes it sing
  } }
  return sd; }
function musicTick() { if (!MUS.on || !AC || S.muted || (S.musicVol ?? 50) <= 0) { if (AC) MUS.next = AC.currentTime + 0.05; return; }
  // what the music should be doing right now
  const boss = state === 'play' && G && !G.over && G.enemies.some(e => e.leader), inFlight = (state === 'play' || state === 'paused') && G && !G.over;
  MUS.heat = inFlight && state !== 'paused' ? 0.5 : 0.25;
  if (boss && !SONGS[MUS.song].boss) MUS.want = 'boss'; else if (!boss && SONGS[MUS.song].boss) MUS.want = pickFlight();
  if (MUS.next < AC.currentTime) MUS.next = AC.currentTime + 0.05;
  while (MUS.next < AC.currentTime + 0.25) {
    const s16 = MUS.step % 16, so = SONGS[MUS.song], len = so.l.length * 16;
    if (s16 === 0 && MUS.want) { MUS.last = MUS.song; MUS.song = MUS.want; MUS.want = null; MUS.step = 0; MUS.loops = 0; } // switch on the beat
    MUS.next += musicStep(MUS.next); MUS.step++;
    if (MUS.step >= len) { MUS.step = 0; MUS.loops++; if (!so.boss && MUS.loops >= 2) MUS.want = pickFlight(); } } }
function startMusic() { if (MUS.on) return; if (!audio()) return; MUS.on = true; MUS.song = 'sixer'; MUS.next = AC.currentTime + 0.1; }
setInterval(musicTick, 60);
for (const ev of ['pointerdown', 'keydown']) addEventListener(ev, startMusic, { passive: true }); // browsers only allow sound after a tap or key press
const SFX = { shot: () => tone(880, 0.05, 'square', 0.02, -300), hit: () => { noise(0.25, 0.2); tone(120, 0.2, 'sawtooth', 0.08, -60); }, boom: () => { noise(0.6, 0.25); tone(90, 0.5, 'triangle', 0.12, -50); }, flare: () => { noise(0.3, 0.08); tone(1200, 0.3, 'sine', 0.04, 900); }, coin: () => tone(1320, 0.08, 'square', 0.03, 400), fuel: () => { tone(520, 0.1, 'triangle', 0.06, 300); tone(780, 0.15, 'triangle', 0.05, 200); }, warn: () => tone(1500, 0.09, 'square', 0.035), up: () => { tone(660, 0.1, 'square', 0.05); setTimeout(() => tone(990, 0.15, 'square', 0.05), 90); } };
const buzz = ms => { try { navigator.vibrate && navigator.vibrate(ms); } catch (e) {} };

/* ---------- world state ---------- */
let G = null, state = 'title', last = 0, hintT = 0;
const sky = { clouds: [] };
function seedClouds() { sky.clouds = []; for (let i = 0; i < 14; i++) sky.clouds.push(cloud(rnd(-0.2, 1.1) * H)); }
function cloud(y) { const layer = Math.random(); return { i: Math.floor(Math.random() * 8), x: rnd(-0.2, 1) * W, y, s: (1.4 + layer * 2.6) * U, v: (60 + layer * 260) * U, a: layer > 0.82 ? 0.55 : 0.95, front: layer > 0.82 }; }
seedClouds();

function earn(n) { G.coins += n; S.coins += n; mission('coins', G.coins); }
function startRun() {
  const up = S.up;
  const jl = jetLevel(), sh = ship();
  G = { jl, sh, rocketT: 2, rockets: [], t: 0, dist: 0, score: 0, kills: 0, coins: 0, decoys: 0, fuelCans: 0, leaders: 0, combo: 1, bestCombo: 1, cleanKills: 0, bestClean: 0, shake: 0, over: false,
    fx: [], p: { x: W / 2, y: H * 0.42, tx: W / 2, ty: H * 0.42, vx: 0, vy: 0, bank: 0, hp: Math.max(1, 3 + up.armor + (jl >= 2 ? 1 : 0) + sh.hp), maxHp: Math.max(1, 3 + up.armor + (jl >= 2 ? 1 : 0) + sh.hp), inv: 2, fire: 0, fuel: 100 + up.tank * 25, maxFuel: 100 + up.tank * 25, flares: Math.max(1, 3 + Math.floor(up.flares / 2) + sh.flares), maxFlares: Math.max(1, 3 + Math.floor(up.flares / 2) + sh.flares), flareT: 0, flareCd: 0, roll: 0, rollDir: 0, rollCd: 0 },
    enemies: [], bullets: [], booms: [], rollDodges: 0, ebullets: [], missiles: [], flares: [], pickups: [], parts: [], floaters: [], spawnT: 1.5, fuelT: 4, coinT: 2.5, nextLeader: 10, milestone: 1000, missileSeen: false, behindT: 0, sf: 1, slow: 0, slowCd: 0, hitstop: 0, tickT: 0, healPity: 0, healSeen: false, reversals: 0, special: pickSpecial(), charge: 0, allies: [], abullets: [], ghost: 0, wing: null, specialsUsed: 0 };
  state = 'play'; S.flights++; save(); show(null); $('hud').hidden = false; updSpecialBtn(); updHud(true);
  if (S.tut < 1) hint('Drag anywhere to fly. Keep moving!', 3.5);
}
const threat = () => G.kills * 0.35 + G.t / 18 + Math.min(3.5, G.kills * 0.4 + G.t / 25) * clamp((180 - G.t) / 90, 0, 1); // the extra makes the first 90 seconds tougher, then fades so the late game is unchanged

/* ---------- enemies: they get faster, aim better, and evade as the threat rises ---------- */
function spawnEnemy(leader = false) {
  const th = threat(), tier = leader ? 4 : clamp(Math.floor(th / 6), 0, 3), lv = th;
  const e = { x: rnd(0.15, 0.85) * W, y: H + 80 * U, vx: 0, vy: 0, tier, leader,
    hp: (leader ? 40 : [5, 8, 12, 16][tier]) * (1 + lv * 0.025), maxHp: 0,
    speed: (200 + Math.min(lv, 60) * 6 + (leader ? 60 : 0)) * U, dropBack: (70 + Math.min(lv, 60) * 3 + tier * 25) * U,
    aim: clamp(0.25 + lv * 0.035 + (leader ? 0.2 : 0), 0, 0.95), fireCd: rnd(1, 2), fireRate: clamp(1.7 - lv * 0.035, 0.4, 1.7) * (leader ? 0.7 : 1),
    burst: tier >= 2 || leader ? 3 : 1, missileRate: tier >= 1 || leader ? clamp(9 - lv * 0.08, 4.5, 9) * (leader ? 0.75 : 1) : Infinity, // gentler: late fights used to fire more missiles than flares could answer
    evade: tier >= 2 || leader, jink: 0, flash: 0, offset: rnd(-1, 1) };
  e.missileCd = isFinite(e.missileRate) ? rnd(3, 5) : Infinity; e.fireCd = rnd(1.3, 2); // a moment to react after each new jet arrives
  e.maxHp = e.hp; G.enemies.push(e);
  if (leader) banner('SQUADRON LEADER!');
}
function updEnemies(dt) {
  const p = G.p, n = G.enemies.length; G.missileGap = (G.missileGap || 0) - dt; if (G.lockBy && !G.enemies.includes(G.lockBy)) G.lockBy = null;
  G.enemies.forEach((e, i) => { e.slot = i - (n - 1) / 2; });
  for (const e of G.enemies) {
    const behind = e.y > p.y + 40 * U; // below the player on screen = on the player's tail
    e.lock = behind ? Math.min(1, (e.lock || 0) + dt / 8) : 0; // the longer they sit on your six, the better they aim
    let tx, ty;
    if (behind) { tx = p.x + p.vx * 0.25 * e.aim + e.offset * 30 * U + e.slot * 110 * U; ty = Math.min(p.y + (165 + e.tier * 10 + Math.abs(e.slot) * 45) * U, H - 46 * U); } // fly in a loose formation
    else if (e.wasBehind && e.y < p.y + 40 * U || e.exposed > 0) { // just overshot: exposed in front of your guns for a moment, wobbling as it recovers
      if (e.wasBehind) { e.exposed = 1.35 - Math.min(0.5, threat() * 0.01); if (G.slowCd <= 0) { G.slow = 0.28; G.slowCd = 4; } pop(e.x, e.y - 30 * U, 'OVERSHOOT!'); tone(520, 0.12, 'triangle', 0.05, 400); }
      e.exposed -= dt; tx = p.x + Math.sin(G.t * 2.2 + e.offset * 3) * 80 * U + e.slot * 90 * U; ty = Math.max(70 * U, p.y - (170 + Math.abs(e.slot) * 40) * U);
    }
    else { // overshot: try to drop back behind, jinking away from the player's guns
      e.jink -= dt; if (e.jink <= 0) { e.jink = rnd(0.5, 1.2); e.offset = (Math.random() < 0.5 ? -1 : 1) * (e.evade ? 1.6 : 0.6); }
      tx = clamp(p.x + e.offset * 120 * U, 30 * U, W - 30 * U); ty = Math.min(p.y + 200 * U, H - 46 * U);
      if (e.evade) for (const b of G.bullets) if (Math.abs(b.x - e.x) < 40 * U && b.y > e.y && b.y - e.y < 260 * U) { tx = e.x + (e.x < W / 2 ? 160 : -160) * U; if (!e.roll && (e.rollCd || 0) <= 0 && Math.random() < 0.04 + threat() * 0.001) { e.roll = 0.55; e.rollCd = 3; e.rollDir = e.x < W / 2 ? 1 : -1; } break; }
    }
    e.wasBehind = behind; if (behind) e.exposed = 0;
    for (const o of G.enemies) if (o !== e) { const dx = e.x - o.x, dy = e.y - o.y, d = Math.hypot(dx, dy); if (d < 95 * U) { tx += (dx >= 0 ? 1 : -1) * (95 * U - d) * 2; ty += (dy >= 0 ? 1 : -1) * (95 * U - d) * 0.5; } } // don't overlap
    tx = clamp(tx, 30 * U, W - 30 * U);
    const ax = clamp((tx - e.x) * 4 - e.vx * 2.2, -e.speed * 4, e.speed * 4); e.vx = clamp(e.vx + ax * dt, -e.speed, e.speed);
    e.bank = (e.bank || 0) + (clamp(e.vx / (e.speed || 1), -1, 1) * (e.leader ? 0.45 : 1) - (e.bank || 0)) * Math.min(1, dt * 6); // they lean into turns smoothly too
    if (e.hp < e.maxHp * 0.45) { e.smokeT = (e.smokeT || 0) - dt; if (e.smokeT <= 0) { e.smokeT = e.hp < e.maxHp * 0.2 ? 0.05 : 0.09; G.fx.push({ k: 'smoke', x: e.x + rnd(-8, 8) * U, y: e.y + 26 * U, vx: rnd(-15, 15) * U, vy: 150 * U, t: 0, life: 0.8, s: (e.leader ? 46 : 30) * U }); } } // damaged jets trail smoke
    const wantVy = clamp((ty - e.y) * 2.2, -e.speed * 0.9, e.dropBack); e.vy += (wantVy - e.vy) * Math.min(1, dt * 3);
    if (e.roll > 0) { e.roll = Math.max(0, e.roll - dt); e.x += e.rollDir * 380 * U * dt; } e.rollCd = (e.rollCd || 0) - dt;
    e.x += e.vx * dt; e.y += e.vy * dt; e.y = Math.min(e.y, H + 120 * U); e.flash = Math.max(0, e.flash - dt);
    // firing: only from behind, when roughly lined up
    e.fireCd -= dt; e.missileCd -= dt;
    const range = e.y - p.y; // too close to line up a shot: hold fire (keeps point-blank hits fair after a brake)
    if (behind && range > 120 * U && e.y < H - 10 * U && e.fireCd <= 0 && Math.abs(e.x - p.x) < (120 - e.aim * 60) * U) {
      e.fireCd = e.fireRate; e.burstLeft = e.burst; e.burstT = 0;
    }
    if (e.burstLeft > 0) { e.burstT -= dt; if (e.burstT <= 0) { e.burstT = 0.11; e.burstLeft--; enemyShot(e); } }
    // lock-on: brackets close around the player with rising beeps for LOCK_T seconds before launch
    const LOCK_T = clamp(1.1 - threat() * 0.004, 0.75, 1.1) + (G.jl >= 1 ? 0.3 : 0); // Radar Array spots locks sooner
    // only one jet locks at a time, with a breather after each launch and a cap on missiles in the air, so a flare can always answer them
    const live = G.missiles.filter(m => !m.target).length, cap = threat() < 30 ? 1 : 2;
    const canLock = G.lockBy === e || (!G.lockBy && G.missileGap <= 0 && live < cap);
    e.locking = canLock && behind && e.y < H && e.missileCd <= LOCK_T && isFinite(e.missileCd);
    if (e.locking) G.lockBy = e; else if (G.lockBy === e) G.lockBy = null;
    if (e.locking) { e.lockBeep = (e.lockBeep || 0) - dt; if (e.lockBeep <= 0) { e.lockBeep = 0.08 + e.missileCd * 0.18; tone(1100 + (LOCK_T - e.missileCd) * 900, 0.05, 'square', 0.04); } }
    else if (e.missileCd < LOCK_T && isFinite(e.missileCd)) e.missileCd = LOCK_T + 0.4; // lost the lock: start over
    if (e.locking && e.missileCd <= 0) { e.missileCd = e.missileRate; e.locking = false; G.lockBy = null; G.missileGap = clamp(3.2 - threat() * 0.03, 1.8, 3.2); const v = (260 + Math.min(threat(), 50) * 3) * U; G.missiles.push({ x: e.x, y: e.y - 40 * U, a: -Math.PI / 2, v: v * 0.35, vmax: v, turn: 2.1 + Math.min(threat(), 50) * 0.03, life: 4.8, target: null, smoke: 0, age: 0 }); SFX.warn(); setTimeout(SFX.warn, 140); setTimeout(SFX.warn, 280); buzz(60);
      if (!G.missileSeen && S.tut < 2) { G.missileSeen = true; hint('MISSILE! Tap the sky to drop flares and decoy it.', 4); } }
  }
}
function enemyShot(e) { if (e.leader && !e._twin) { e._twin = true; const x0 = e.x; for (const o of [-34, 34]) { e.x = x0 + o * U; enemyShot(e); } e.x = x0; e._twin = false; return; } const p = G.p, lead = Math.min(1, e.aim + e.lock * 0.4), sp = (330 + Math.min(threat(), 50) * 7) * U; const tt = Math.max(0.1, (e.y - p.y) / sp), px = p.x + p.vx * tt * lead + rnd(-1, 1) * (1 - lead) * 80 * U; const a = Math.atan2(p.y - e.y, px - e.x); G.ebullets.push({ x: e.x, y: e.y - 42 * U, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp }); }

/* ---------- the run loop ---------- */
function update(dt) {
  const g = G, p = g.p, up = S.up; g.t += dt; g.dist += dt * 42 * (g.sf || 1); p.inv = Math.max(0, p.inv - dt); g.shake = Math.max(0, g.shake - dt * 30);
  // steering: the jet chases the drag target
  // momentum on both axes, so the jet glides and banks instead of snapping to your finger
  p.tx = clamp(p.tx, 32 * U, W - 32 * U); // a target past the edge kept the jet leaning into the wall
  const maxV = (900 + up.engine * 120) * U * g.sh.speed, dx = p.tx - p.x, dy = p.ty - p.y;
  const wvx = clamp(dx * 11, -maxV, maxV), wvy = clamp(dy * 9, -maxV * 0.8, maxV * 0.8);
  p.vx += (wvx - p.vx) * Math.min(1, dt * 12); p.vy += (wvy - p.vy) * Math.min(1, dt * 10);
  p.x = clamp(p.x + p.vx * dt, 32 * U, W - 32 * U); p.y = clamp(p.y + p.vy * dt, H * 0.26, H * 0.84);
  p.bank += (clamp(p.vx / (700 * U), -1, 1) - p.bank) * Math.min(1, dt * 8);
  if (p.hp <= Math.max(1, p.maxHp * 0.34)) { p.smokeT = (p.smokeT || 0) - dt; if (p.smokeT <= 0) { p.smokeT = 0.07; g.fx.push({ k: 'smoke', x: p.x + rnd(-10, 10) * U, y: p.y + 34 * U, vx: rnd(-15, 15) * U, vy: 160 * U, t: 0, life: 0.75, s: 30 * U }); } }
  // throttle: high on screen = full speed, low = airbrakes. The sky speeds up and slows down with you
  g.sf = 1.18 - 0.6 * clamp((p.y - H * 0.26) / (H * 0.58), 0, 1);
  if (p.vy > 260 * U && Math.random() < 0.6) for (const s2 of [-1, 1]) g.parts.push({ x: p.x + s2 * 30 * U, y: p.y + 10 * U, vx: s2 * 40 * U, vy: 220 * U, r: 3 * U, life: 0.35, max: 0.35, c: 'smoke' });
  g.slowCd = Math.max(0, g.slowCd - dt); g.tickT -= dt;
  // fuel
  p.fuel -= dt * 2.3; if (p.fuel <= 0) return endRun('Out of fuel!');
  // flares reload
  if (p.flares < p.maxFlares) { p.flareT += dt; if (p.flareT >= Math.max(3.5, 7.5 - up.flares * 0.5)) { p.flareT = 0; p.flares++; updHud(); } }
  p.flareCd = Math.max(0, p.flareCd - dt);
  p.rollCd = Math.max(0, p.rollCd - dt); if (p.roll > 0) { p.roll = Math.max(0, p.roll - dt); p.x = clamp(p.x + p.rollDir * 420 * U * dt * (p.roll / ROLL_T + 0.3), 32 * U, W - 32 * U); }
  // cannons fire straight ahead all the time
  p.fire -= dt; if (p.fire <= 0) { p.fire = 0.2 * Math.pow(0.9, up.gun) * g.sh.fire; const dmg = (1 + Math.floor(up.gun / 3)) * g.sh.dmg; let tgt = null, bd = 1e9; for (const e of g.enemies) { const ry = p.y - e.y, rx = e.x - p.x; if (ry < 30 * U || Math.abs(rx) > ry * 0.25 + 34 * U) continue; const sc = Math.abs(rx) + ry * 0.2 - (e.exposed > 0 ? 200 * U : 0); if (sc < bd) { bd = sc; tgt = e; } } // gentle aim assist toward the jet in front of you
      for (const o of (up.gun >= 4 ? [-12, 12] : [0]).concat(g.jl >= 3 ? [-30, 30] : [])) { const bx = p.x + o * U, by = p.y - (Math.abs(o) > 20 ? 30 : 48) * U, sl = tgt ? clamp((tgt.x - bx) / Math.max(30 * U, by - tgt.y), -0.22, 0.22) : 0; g.bullets.push({ x: bx, y: by, vx: sl * 900 * U, dmg }); } if (Math.random() < 0.3) SFX.shot(); }
  if (g.jl >= 5) { g.rocketT -= dt; const ahead = g.enemies.filter(e => e.y < p.y - 40 * U); if (g.rocketT <= 0 && ahead.length) { g.rocketT = 2.2; for (const s2 of [-1, 1]) g.rockets.push({ x: p.x + s2 * 34 * U, y: p.y, a: -Math.PI / 2, v: 520 * U, life: 2.5 }); tone(700, 0.15, 'sawtooth', 0.03, -300); } }
  for (const r of g.rockets) { r.life -= dt; let best = null, bd = 1e9; for (const e of g.enemies) { const d = dist(r, e); if (d < bd) { bd = d; best = e; } } if (best) { const want = Math.atan2(best.y - r.y, best.x - r.x); let d = ((want - r.a + Math.PI * 3) % (Math.PI * 2)) - Math.PI; r.a += clamp(d, -4 * dt, 4 * dt); }
    r.x += Math.cos(r.a) * r.v * dt; r.y += Math.sin(r.a) * r.v * dt; if (Math.random() < 0.5) g.parts.push({ x: r.x, y: r.y, vx: 0, vy: 100 * U, r: 3 * U, life: 0.4, max: 0.4, c: 'smoke' });
    for (const e of g.enemies) if (!e.dead && Math.abs(r.x - e.x) < 34 * U && Math.abs(r.y - e.y) < 34 * U) { r.life = 0; e.hp -= r.dmg || 4; e.flash = 0.1; boom(r.x, r.y, r.dmg ? 80 : 60); if (e.hp <= 0) kill(e); } }
  g.rockets = g.rockets.filter(r => r.life > 0 && r.y > -40); g.enemies = g.enemies.filter(e => !e.dead);
  for (const b of g.bullets) { b.y -= 900 * U * dt; b.x += (b.vx || 0) * dt; } g.bullets = g.bullets.filter(b => b.y > -20 && !b.dead);
  for (const b of g.ebullets) { b.x += b.vx * dt; b.y += b.vy * dt; } g.ebullets = g.ebullets.filter(b => b.y > -30 && b.y < H + 60 && b.x > -30 && b.x < W + 30 && !b.dead);
  // spawning: more jets at once as the threat rises; a squadron leader every 10 kills
  g.spawnT -= dt; const maxE = Math.min(4, 1 + Math.floor((threat() + 4) / 11)); // a second jet joins around kill 4
  if (g.spawnT <= 0 && g.enemies.length < maxE) { g.spawnT = clamp(3.2 - threat() * 0.05, 1.1, 3.2); spawnEnemy(); }
  if (g.kills >= g.nextLeader && !g.enemies.some(e => e.leader)) { g.nextLeader += 10; spawnEnemy(true); }
  updEnemies(dt);
  // missiles home on the player, or on the nearest flare
  g.ghost = Math.max(0, g.ghost - dt);
  for (const m of g.missiles) {
    m.life -= dt;
    if (g.ghost > 0 && !m.target) { m.target = { x: m.x + Math.cos(m.a) * 3000 + rnd(-900, 900) * U, y: m.y + Math.sin(m.a) * 3000, life: 9 }; m.ghosted = true; m.counted = true; pop(m.x, m.y, 'LOST LOCK'); } // Ghost Protocol: the seeker loses you and wanders off
    // a missile pulled off by a flare stays fooled: when the flare burns out it flies on and fizzles
    if (m.target && m.target.life <= 0) { if (!m.counted) { m.counted = true; g.decoys++; mission('decoys', g.decoys); pop(m.x, m.y, 'DECOYED!'); } m.target = { x: m.x + Math.cos(m.a) * 3000, y: m.y + Math.sin(m.a) * 3000, life: 9 }; m.life = Math.min(m.life, 0.7); }
    let t = m.target || p;
    const want = Math.atan2(t.y - m.y, t.x - m.x); let d = ((want - m.a + Math.PI * 3) % (Math.PI * 2)) - Math.PI; m.a += clamp(d, -m.turn * dt, m.turn * dt);
    m.age = (m.age || 0) + dt; if (m.vmax && m.v < m.vmax) m.v = Math.min(m.vmax, m.v + m.vmax * dt * 0.9); // slow off the rail, then speeds up
    m.x += Math.cos(m.a) * m.v * dt; m.y += Math.sin(m.a) * m.v * dt; m.smoke -= dt;
    if (m.smoke <= 0) { m.smoke = 0.03; g.parts.push({ x: m.x - Math.cos(m.a) * 10 * U, y: m.y - Math.sin(m.a) * 10 * U, vx: 0, vy: 140 * U, r: 4 * U, life: 0.6, max: 0.6, c: 'smoke' }); }
    if (m.target && dist(m, m.target) < 18 * U) { m.life = 0; boom(m.x, m.y, 70); if (!m.counted) { m.counted = true; g.decoys++; mission('decoys', g.decoys); pop(m.x, m.y, 'DECOYED!'); } }
  }
  g.missiles = g.missiles.filter(m => m.life > 0 && m.y > -60 && m.y < H + 120);
  for (const f of g.flares) { f.x += f.vx * dt; f.y += f.vy * dt; f.vy += 60 * U * dt; f.life -= dt; if (Math.random() < 0.5) g.parts.push({ x: f.x, y: f.y, vx: rnd(-20, 20), vy: 120 * U, r: 3 * U, life: 0.35, max: 0.35, c: '#ffd166' }); }
  g.flares = g.flares.filter(f => f.life > 0);
  // pickups: fuel cans and coin trails drift past as you fly
  g.fuelT -= dt; if (g.fuelT <= 0) { g.fuelT = rnd(5.5, 8.5) + Math.min(threat(), 40) * 0.04; g.pickups.push({ k: 'fuel', x: rnd(0.12, 0.88) * W, y: -30 * U }); }
  g.coinT -= dt; if (g.coinT <= 0) { g.coinT = rnd(3, 5.5); const x0 = rnd(0.15, 0.85) * W, curve = rnd(-1, 1); for (let i = 0; i < 4; i++) g.pickups.push({ k: 'coin', v: 3, x: clamp(x0 + Math.sin(i * 0.8) * curve * 60 * U, 24, W - 24), y: -30 * U - i * 46 * U }); }
  const mag = (40 + up.magnet * 26) * U;
  for (const k of g.pickups) { if (k.home) { k.x += (p.x - k.x) * Math.min(1, dt * 5); k.y += (p.y - k.y) * Math.min(1, dt * 5); } else if (k.k === 'repair') { k.y += 95 * U * dt; k.x = clamp(k.x + Math.sin(g.t * 2 + k.ph) * 40 * U * dt, 30 * U, W - 30 * U); } else k.y += 170 * U * dt; const d = dist(k, p); if (d < mag + 60 * U * (up.magnet > 0)) { k.x += (p.x - k.x) * Math.min(1, dt * 8); k.y += (p.y - k.y) * Math.min(1, dt * 8); }
    if (d < 32 * U) { k.dead = true; if (k.k === 'fuel') { p.fuel = Math.min(p.maxFuel, k.full ? p.maxFuel : p.fuel + 38); g.fuelCans++; mission('fuel', g.fuelCans); SFX.fuel(); pop(k.x, k.y, '+FUEL'); }
      else if (k.k === 'repair') { SFX.up(); burst(p.x, p.y, 16, '#7dff4a'); if (p.hp < p.maxHp) { p.hp++; pop(k.x, k.y, '+1 HEALTH'); } else { earn(25); pop(k.x, k.y, 'FULL HEALTH +25 iron'); } updHud(true); } else { earn(k.v); SFX.coin(); } updHud(); } }
  g.pickups = g.pickups.filter(k => !k.dead && k.y < H + 40);
  updSpecials(dt);
  collide();
  for (const q of g.parts) { q.x += q.vx * dt; q.y += q.vy * dt; q.life -= dt; } g.parts = g.parts.filter(q => q.life > 0);
  for (const b of g.booms) { b.t += dt; b.y += 90 * U * dt; } g.booms = g.booms.filter(b => b.t < 0.7);
  for (const f of g.floaters) { f.y -= 50 * U * dt; f.life -= dt; } g.floaters = g.floaters.filter(f => f.life > 0);
  // tutorial nudge: if a jet has sat on your tail for a while, teach the brake
  if (g.enemies.some(e => e.y > p.y) && !g.kills) g.behindT += dt; else g.behindT = 0;
  if (g.behindT > 5 && S.tut < 3) { g.behindT = -99; hint('Drag DOWN hard to brake. They fly past, and your guns fire forward!', 4.5); }
  if (g.dist >= g.milestone) { banner(`${(g.milestone / 1000).toLocaleString()} KM!`); earn(10 + Math.floor(g.milestone / 1000) * 5); if (g.milestone % 2000 === 0) supplyDrop(`${g.milestone / 1000} km`); g.milestone += 1000; SFX.up(); }
  mission('dist', Math.floor(g.dist));
  g.score = Math.floor(g.dist) + g.kills * 0; // kills add score when they happen (with combo)
  updHud();
}
function collide() {
  const g = G, p = g.p, hitR = g.sh.hit * U;
  for (const e of g.enemies) {
    const hx = (e.leader ? 70 : 34) * U, hy = (e.leader ? 48 : 32) * U;
    if (!(e.roll > 0)) for (const b of g.bullets) if (!b.dead && Math.abs(b.x - e.x) < hx && Math.abs(b.y - e.y) < hy) { b.dead = true; e.hp -= b.dmg; e.flash = 0.08; if ((e.sparkT || 0) < g.t) { e.sparkT = g.t + 0.07; g.fx.push({ k: 'spark', x: b.x, y: b.y - 4 * U, vx: e.vx * 0.5, vy: 60 * U, t: 0, life: 0.38, s: (e.leader ? 40 : 30) * U, a: rnd(0, 6.28) }); } g.parts.push({ x: b.x, y: e.y + rnd(-10, 10) * U, vx: rnd(-90, 90) * U, vy: rnd(-40, 120) * U, r: 2.5 * U, life: 0.2, max: 0.2, c: '#fff3b0' }); if (g.tickT <= 0) { g.tickT = 0.06; tone(260 + Math.random() * 60, 0.03, 'square', 0.018); } if (e.hp <= 0 && !e.dead) kill(e); }
    // no ramming: when you brake, they overshoot at a different altitude
  }
  g.enemies = g.enemies.filter(e => !e.dead);
  if (p.roll > 0) { // shots pass through a rolling jet
    for (const b of g.ebullets) if (!b.rolled && Math.abs(b.x - p.x) < hitR && Math.abs(b.y - p.y) < hitR * 1.2) { b.rolled = true; g.rollDodges++; mission('rolls', g.rollDodges); if (g.rollDodges % 3 === 1) pop(p.x, p.y - 40 * U, 'DODGED!'); }
    for (const m of g.missiles) if (!m.target && !m.rolled && dist(m, p) < hitR * 1.1) { m.rolled = true; m.target = { x: m.x + Math.cos(m.a) * 2000, y: m.y + Math.sin(m.a) * 2000, life: 9 }; g.rollDodges++; mission('rolls', g.rollDodges); pop(p.x, p.y - 40 * U, 'DODGED!'); }
    return;
  }
  if (p.inv > 0) return;
  for (const b of g.ebullets) if (!b.dead && !b.rolled && Math.abs(b.x - p.x) < hitR && Math.abs(b.y - p.y) < hitR * 1.2) { b.dead = true; damage(1); return; }
  for (const m of g.missiles) if (!m.target && m.life > 0 && dist(m, p) < hitR * 1.1) { m.life = 0; boom(m.x, m.y, 90); damage(g.sh.missile); return; }
}
function kill(e) {
  const g = G; e.dead = true; g.hitstop = e.leader ? 0.14 : 0.06; g.kills++; S.kills++; g.cleanKills++; g.combo = Math.min(8, g.combo + 1); g.bestCombo = Math.max(g.bestCombo, g.combo); g.bestClean = Math.max(g.bestClean, g.cleanKills);
  const pts = (100 + e.tier * 50 + (e.leader ? 500 : 0)) * g.combo; g.kills_pts = (g.kills_pts || 0) + pts;
  boom(e.x, e.y, e.leader ? 190 : 130); burst(e.x, e.y, e.leader ? 40 : 18, '#ff9f1c'); g.shake = e.leader ? 14 : 8; SFX.boom(); buzz(40);
  // bounty: paid straight away, multiplied by your combo; a few loose coins to scoop up too
  const rev = e.exposed > 0, bounty = Math.round(((e.leader ? 60 : 9 + e.tier * 3) + Math.floor(threat() / 5)) * Math.min(g.combo, 3) * (rev ? 1.25 : 1)); earn(bounty); if (rev) { g.reversals++; pop(e.x, e.y - 44 * U, 'REVERSAL!'); }
  pop(e.x, e.y - 20 * U, `+${pts}`); pop(e.x, e.y + 8 * U, `+${bounty} iron`);
  const n = e.leader ? 14 : 3; for (let i = 0; i < n; i++) g.pickups.push({ k: 'coin', v: 1, x: e.x + rnd(-40, 40) * U, y: e.y + rnd(-40, 40) * U });
  if (e.leader) { g.leaders++; mission('leaders', g.leaders); g.pickups.push({ k: 'fuel', x: e.x, y: e.y }); if (g.p.flares < g.p.maxFlares) { g.p.flares = Math.min(g.p.maxFlares, g.p.flares + 2); pop(e.x, e.y + 26 * U, '+FLARES'); updHud(); } }
  g.healPity++; // health canisters are rare: leaders always carry one, other jets about 1 in 12
  if (e.leader || Math.random() < (g.p.hp <= 1 ? 0.15 : 0.08) || g.healPity >= 14) { g.healPity = 0; g.pickups.push({ k: 'repair', x: clamp(e.x, 40 * U, W - 40 * U), y: e.y, ph: rnd(0, 6) }); if (!g.healSeen) { g.healSeen = true; pop(e.x, e.y + 40 * U, 'HEALTH DROP!'); } }
  chargeSpecial((e.leader ? 5 : 1) + (g.combo >= 5 ? 0.5 : 0), e); // combat charges your special: leaders and long combos fill it faster
  if (e.leader) setTimeout(() => state === 'play' && supplyDrop('Squadron leader down'), 900);
  mission('kills', g.kills); mission('combo', g.combo); mission('nohit', g.cleanKills);
  if (S.tut < 3 && g.kills === 1) { S.tut = 3; save(); hint('Nice shot! Grab fuel cans so you never run dry.', 3.5); }
  else if (S.tut === 3 && g.kills === 2) hint('Flick left or right to barrel roll. Shots pass right through you!', 4);
  const r0 = rankOf(S.kills - 1), r1 = rankOf(S.kills); if (r0 !== r1) banner(`RANK UP: ${r1.toUpperCase()}`);
}
function damage(n) {
  const g = G, p = g.p; p.hp -= n; p.inv = 1.2; g.shake = 10; g.combo = 1; g.cleanKills = 0; SFX.hit(); buzz(120); burst(p.x, p.y, 14, '#ff5a36'); g.fx.push({ k: 'hit', x: p.x, y: p.y - 10 * U, vx: 0, vy: 0, t: 0, life: 0.22, s: 70 * U, a: 0 }, { k: 'spark', x: p.x + rnd(-14, 14) * U, y: p.y, vx: 0, vy: 80 * U, t: 0, life: 0.45, s: 40 * U, a: rnd(0, 6.28) }); updHud(true);
  if (p.hp <= 0) endRun('Shot down!');
}
/* barrel roll: a flick dodges sideways and shots pass through you while you spin */
const ROLL_T = 0.5;
function doRoll(dir) {
  if (state !== 'play' || !G) return; const p = G.p; if (p.roll > 0 || p.rollCd > 0) return;
  p.roll = ROLL_T; p.rollDir = dir; p.rollCd = p.rollMax = ROLL_T + Math.max(0.9, 2.4 - S.up.engine * 0.18) * (G.jl >= 4 ? 0.75 : 1) * G.sh.roll; const ntx = clamp(p.x + dir * 150 * U, 32 * U, W - 32 * U); if (drag) drag.sx += ntx - p.tx; p.tx = ntx;
  tone(300, 0.35, 'sawtooth', 0.03, 500); buzz(15);
  if (S.tut < 4 && S.tut >= 3) { S.tut = 4; save(); }
}
function dropFlares() {
  if (state !== 'play' || !G) return; const p = G.p; if (p.flares <= 0 || p.flareCd > 0) return;
  p.flares--; p.flareCd = 0.6; SFX.flare(); buzz(20);
  for (let i = 0; i < 4; i++) G.flares.push({ x: p.x, y: p.y + 20 * U, vx: (i - 1.5) * 90 * U, vy: rnd(80, 160) * U, life: 2.4 });
  for (const m of G.missiles) if (!m.target) { let best = null, bd = 1e9; for (const f of G.flares) { const d = dist(m, f); if (d < bd) { bd = d; best = f; } } m.target = best; }
  if (S.tut < 2) { S.tut = 2; save(); }
  updHud();
}
function endRun(why) {
  const g = G; if (g.over) return; g.over = true; state = 'over'; $('hint').hidden = true; clearTimeout(hintTO); g.missiles = []; g.ebullets = []; g.bullets = []; g.flares = []; g.pickups = []; g.rockets = []; boom(g.p.x, g.p.y, 180); burst(g.p.x, g.p.y, 30, '#ff9f1c'); SFX.boom(); buzz(200);
  const score = Math.floor(g.dist) + (g.kills_pts || 0); g.score = score;
  const isBest = score > S.best; S.best = Math.max(S.best, score); S.bestDist = Math.max(S.bestDist, Math.floor(g.dist));
  // finish missions
  let bonus = 0; const done = []; S.missions = S.missions.map(m => { if (m.done) { bonus += m.reward; S.mDone++; done.push(m); return null; } return m; }).filter(Boolean);
  while (S.missions.length < 3) S.missions.push(newMission(S.missions.map(m => m.k)));
  S.coins += bonus; save(); // flight iron was banked as it was collected
  setTimeout(() => {
    $('hud').hidden = true; $('specialTimer').textContent = ''; $('combo').textContent = '';
    $('overTitle').textContent = why; $('overNew').innerHTML = isBest ? '<p class="new">New best score!</p>' : '';
    $('oScore').textContent = score.toLocaleString(); $('oBest').textContent = S.best.toLocaleString(); $('oDist').textContent = `${Math.floor(g.dist).toLocaleString()} m`; $('oKills').textContent = g.kills;
    $('oCoins').textContent = `${g.coins}${bonus ? ` + ${bonus} mission bonus` : ''}`; save();
    $('oMis').innerHTML = done.map(m => `<li class="done"><span>✓ ${esc(m.text)}</span><em>+${m.reward} iron</em></li>`).join('') + S.missions.map(m => `<li><span>${esc(m.text)}</span><em>${m.reward} iron</em></li>`).join('');
    show('over');
  }, 900);
}
function mission(k, v) { for (const m of S.missions) if (m.k === k && !m.done && v >= m.n) { m.done = true; banner('MISSION COMPLETE!'); SFX.up(); } }

/* ---------- effects ---------- */
function burst(x, y, n, c) { for (let i = 0; i < n; i++) { const a = rnd(0, Math.PI * 2), s = rnd(60, 340) * U; G.parts.push({ x, y, vx: Math.cos(a) * s, vy: Math.sin(a) * s + 100 * U, r: rnd(2, 5) * U, life: rnd(0.3, 0.9), max: 0.9, c }); } }
function pop(x, y, s) { G.floaters.push({ x, y, s, life: 0.9 }); }
let banT; function banner(s) { const b = $('banner'); b.textContent = s; b.classList.add('on'); clearTimeout(banT); banT = setTimeout(() => b.classList.remove('on'), 1600); }
let hintTO; function hint(s, sec) { const h = $('hint'); h.textContent = s; h.hidden = false; clearTimeout(hintTO); hintTO = setTimeout(() => { h.hidden = true; }, sec * 1000); }

/* ---------- drawing ---------- */
function drawSky(dt) {
  const g = cx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0d62d7'); g.addColorStop(0.6, '#1977ec'); g.addColorStop(1, '#3d93f0'); cx.fillStyle = g; cx.fillRect(0, 0, W, H);
  const sf = state === 'play' && G ? G.sf : 0.35; for (const c of sky.clouds) { c.y += c.v * dt * sf; if (c.y > H + 120 * U) Object.assign(c, cloud(-140 * U)); }
}
function drawSpeedLines() { if (!G || state !== 'play' || G.sf < 1.04) return; const t = performance.now() / 1000, a = Math.min(0.35, (G.sf - 1.04) * 2.5); cx.strokeStyle = `rgba(255,255,255,${a})`; cx.lineWidth = 2 * U; cx.beginPath(); for (let i = 0; i < 10; i++) { const x = ((i * 0.6180339) % 1) * W, y = ((t * 1.4 + i * 0.377) % 1) * (H + 200 * U) - 100 * U; cx.moveTo(x, y); cx.lineTo(x, y + 70 * U * G.sf); } cx.stroke(); }
function drawClouds(front) { for (const c of sky.clouds) if (c.front === front) { const im = ART.clouds[c.i]; if (!im.complete || !im.naturalWidth) continue; cx.globalAlpha = c.a; cx.drawImage(im, c.x, c.y, im.naturalWidth * c.s * 0.5, im.naturalHeight * c.s * 0.5); } cx.globalAlpha = 1; }
// Jets are drawn in thin vertical strips with a little perspective, so a bank or a barrel roll turns the
// whole plane in 3D (the near wing grows, the far wing shrinks and darkens) instead of squashing it flat.
const DARK = new WeakMap(); // a dark silhouette of each sprite, made once, for shading and shadows
function darkOf(im) { let d = DARK.get(im); if (d) return d; const w = im.naturalWidth || im.width, h = im.naturalHeight || im.height; if (!w) return null;
  d = document.createElement('canvas'); d.width = w; d.height = h; const dc = d.getContext('2d'); dc.drawImage(im, 0, 0); dc.globalCompositeOperation = 'source-in'; dc.fillStyle = '#081432'; dc.fillRect(0, 0, w, h); DARK.set(im, d); return d; }
function drawJet(sprite, x, y, w, bank, flash, n = 1, f = 0, roll = 0, noz = null, thr = 0, blue = false) {
  const sw = (sprite.naturalWidth || sprite.width) / n, sh = sprite.naturalHeight || sprite.height; if (!sw) return; const h = w * sh / sw, sx = (f % n) * sw;
  const r = roll ? roll * roll * (3 - 2 * Math.abs(roll)) * Math.sign(roll) : 0; // eased spin
  const phi = roll ? r * Math.PI * 2 : bank * 0.75, c = Math.cos(phi), s = Math.sin(phi), D = 3; // D: how far the camera is, in jet widths
  const map = u => { const k = D / (D + u * s); return [u * c * k, k]; }; // u: -0.5 (left wing) to 0.5 (right wing)
  const N = Math.abs(phi) < 0.04 ? 1 : clamp(Math.round(w * Math.abs(c) / 6), 6, 28), dark = darkOf(sprite), strips = []; // strips about 6 screen px wide keep the edges smooth; level flight is one plain draw
  for (let i = 0; i < N; i++) { const [a0, k0] = map(i / N - 0.5), [a1, k1] = map((i + 1) / N - 0.5), wd = Math.abs(a1 - a0) * w; if (wd < 0.1) continue; strips.push([i, Math.min(a0, a1) * w, wd, h * (k0 + k1) / 2, (i + 0.5) / N]); }
  const blit = im => { for (const [i, xa, wd, hh] of strips) cx.drawImage(im, sx + sw * i / N, 0, sw / N, sh, xa, -hh / 2, wd + 0.6, hh); };
  cx.save(); cx.translate(x, y); cx.rotate(bank * 0.1);
  if (dark) { cx.globalAlpha = 0.16; cx.drawImage(dark, sx, 0, sw, sh, -w * Math.abs(c) * 0.45 + 10 * U, -h * 0.45 + 18 * U, w * Math.max(0.08, Math.abs(c)) * 0.9, h * 0.9); } // shadow on the clouds below
  cx.globalAlpha = 1; blit(sprite);
  // shading: the wing tipping away from the sun darkens, and the underside shows dark mid-roll
  const shade = Math.min(0.42, Math.abs(s) * 0.35), under = c < 0 ? -c * 0.4 : 0;
  if (dark && shade + under > 0.05) for (const [i, xa, wd, hh, u] of strips) { const t = s > 0 ? u : 1 - u; cx.globalAlpha = Math.min(0.75, shade * t * t + under); cx.drawImage(dark, sx + sw * i / N, 0, sw / N, sh, xa, -hh / 2, wd + 0.6, hh); }
  if (flash) { cx.globalCompositeOperation = 'lighter'; cx.globalAlpha = 0.6; blit(sprite); cx.globalCompositeOperation = 'source-over'; }
  cx.globalAlpha = 1;
  if (noz && Math.abs(c) > 0.15) { // live afterburners: flicker, and stretch out as you push the throttle up
    const t = performance.now() / 1000; cx.globalCompositeOperation = 'lighter';
    noz.forEach(([fx, top, tip, fw], i) => {
      const [a, kk] = map(fx - 0.5), nx = a * w, ny = (tip - 0.5) * h * kk, nw = fw * w * kk * Math.abs(c), fl = 0.75 + 0.25 * Math.sin(t * 38 + i * 2.1) + 0.12 * Math.sin(t * 61 + i);
      const len = h * (0.05 + 0.16 * thr) * fl * (fw > 0.05 ? 1 : 0.5), my = (top - 0.5) * h * kk;
      const g1 = cx.createRadialGradient(nx, (my + ny) / 2, 0, nx, (my + ny) / 2, nw * 1.6); g1.addColorStop(0, blue ? 'rgba(120,220,255,.45)' : 'rgba(255,200,90,.45)'); g1.addColorStop(1, 'rgba(255,120,20,0)');
      cx.globalAlpha = 0.6 + 0.4 * fl * (0.4 + thr * 0.6); cx.fillStyle = g1; cx.fillRect(nx - nw * 1.6, (my + ny) / 2 - nw * 1.6, nw * 3.2, nw * 3.2);
      const g2 = cx.createLinearGradient(0, ny - len * 0.4, 0, ny + len); g2.addColorStop(0, blue ? 'rgba(230,250,255,.95)' : 'rgba(255,250,210,.95)'); g2.addColorStop(0.35, blue ? 'rgba(80,190,255,.8)' : 'rgba(255,170,40,.8)'); g2.addColorStop(1, 'rgba(255,80,0,0)');
      cx.fillStyle = g2; cx.beginPath(); cx.moveTo(nx - nw * 0.38, ny - len * 0.4); cx.quadraticCurveTo(nx - nw * 0.3, ny + len * 0.4, nx, ny + len); cx.quadraticCurveTo(nx + nw * 0.3, ny + len * 0.4, nx + nw * 0.38, ny - len * 0.4); cx.fill();
    });
    cx.globalAlpha = 1; cx.globalCompositeOperation = 'source-over';
  }
  cx.restore();
}
function drawFx(under) { if (!G) return; // smoke from damaged jets (under the planes), sparks and hit flashes (over them)
  for (const q of G.fx) { if ((q.k === 'smoke') !== under) continue; const im = q.k === 'smoke' ? ART.smoke : q.k === 'spark' ? ART.spark : ART.hitfx, nf = q.k === 'hit' ? 4 : 8; if (!im.naturalWidth) continue;
    const a = q.t / q.life, fw = im.naturalWidth / nf, fh = im.naturalHeight, fi = Math.min(nf - 1, Math.floor(a * nf)), sz = q.s * (q.k === 'smoke' ? 1.5 : 1); // the smoke frames grow on their own
    cx.globalAlpha = q.k === 'smoke' ? 0.75 * (1 - a * a) : 1; cx.save(); cx.translate(q.x, q.y); if (q.a) cx.rotate(q.a); cx.drawImage(im, fi * fw, 0, fw, fh, -sz / 2, -sz * fh / fw / 2, sz, sz * fh / fw); cx.restore(); }
  cx.globalAlpha = 1; }
function stepFx(dt) { if (!G) return; for (const q of G.fx) { q.t += dt; q.x += q.vx * dt; q.y += q.vy * dt; } G.fx = G.fx.filter(q => q.t < q.life); if (G.fx.length > 160) G.fx.splice(0, G.fx.length - 160); }
function draw(dt) {
  cx.setTransform(DPR, 0, 0, DPR, 0, 0); drawSky(dt); drawClouds(false); drawSpeedLines();
  if (G) {
    const g = G, p = g.p; if (g.shake) cx.translate(rnd(-1, 1) * g.shake, rnd(-1, 1) * g.shake);
    for (const k of g.pickups) { if (k.k === 'coin') frameOf(ART.iron, 8, Math.floor(performance.now() / 90 + k.x * 0.1), k.x, k.y, (k.v > 1 ? 30 : 22) * U);
      else if (k.k === 'fuel') frameOf(ART.fuel, 8, Math.floor(performance.now() / 90 + k.x), k.x, k.y, 40 * U);
      else frameOf(ART.heal, 20, Math.floor(performance.now() / 70 + k.ph * 3), k.x, k.y, 62 * U); }
    for (const q of g.parts) { const a = q.life / q.max; cx.globalAlpha = q.c === 'smoke' ? a * 0.5 : a; cx.fillStyle = q.c === 'smoke' ? '#e9f1ff' : q.c; const r = q.c === 'smoke' ? q.r * (2 - a) : q.r; cx.fillRect(q.x - r, q.y - r, r * 2, r * 2); } cx.globalAlpha = 1;
    for (const f of g.flares) { cx.fillStyle = '#fff'; cx.beginPath(); cx.arc(f.x, f.y, 5 * U, 0, 7); cx.fill(); cx.globalAlpha = 0.35; cx.fillStyle = '#ffb703'; cx.beginPath(); cx.arc(f.x, f.y, 14 * U, 0, 7); cx.fill(); cx.globalAlpha = 1; }
    stepFx(dt); drawFx(true);
    for (const e of g.enemies) { const ew = e.leader ? 156 : 72 + e.tier * 4, bw = e.leader ? 104 : 52; drawJet(enemySprite(e.leader ? 4 : e.tier), e.x, e.y, ew * U, e.bank || 0, e.flash > 0, e.leader ? 1 : 8, Math.floor(performance.now() / 70 + e.offset * 9), e.roll > 0 ? (1 - e.roll / 0.55) * (e.rollDir || 1) : 0); if (e.hp < e.maxHp) { const by = e.y + ew * 0.48 * U; cx.fillStyle = '#0a2a66aa'; cx.fillRect(e.x - bw / 2 * U, by, bw * U, 5 * U); cx.fillStyle = '#ff5a36'; cx.fillRect(e.x - bw / 2 * U, by, bw * U * Math.max(0, e.hp / e.maxHp), 5 * U); } }
    const pulse = (Math.sin(performance.now() / 70) + 1) / 2;
    for (const e of g.enemies) if (e.exposed > 0) { const r = (e.leader ? 80 : 46) * U * (1 + (1 - Math.min(1, e.exposed)) * 0.15), L = 12 * U; cx.strokeStyle = e.exposed < 0.5 && pulse < 0.5 ? 'rgba(255,210,63,.4)' : '#ffd23f'; cx.lineWidth = 3 * U;
      for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { cx.beginPath(); cx.moveTo(e.x + sx * r, e.y + sy * (r - L)); cx.lineTo(e.x + sx * r, e.y + sy * r); cx.lineTo(e.x + sx * (r - L), e.y + sy * r); cx.stroke(); } }
    for (const m of g.missiles) { if (!m.target) { cx.strokeStyle = `rgba(255,40,30,${0.45 + pulse * 0.5})`; cx.lineWidth = 3 * U; cx.beginPath(); cx.arc(m.x, m.y, (22 + pulse * 6) * U, 0, 7); cx.stroke(); } frameOf(ART.missile, 8, Math.floor(performance.now() / 60), m.x, m.y, 24 * U, m.a + Math.PI / 2); }
    // lock-on brackets around the player while an enemy is locking
    const lk = g.enemies.filter(e => e.locking); if (lk.length && !g.over) { const prog = Math.max(...lk.map(e => 1 - Math.max(0, e.missileCd) / (1.1 + (g.jl >= 1 ? 0.3 : 0)))), r = (78 - prog * 34) * U, L = 14 * U; cx.strokeStyle = pulse > 0.5 ? '#ff2a1f' : '#ffd23f'; cx.lineWidth = 3.5 * U;
      for (const [sx, sy] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) { cx.beginPath(); cx.moveTo(p.x + sx * r, p.y + sy * (r - L)); cx.lineTo(p.x + sx * r, p.y + sy * r); cx.lineTo(p.x + sx * (r - L), p.y + sy * r); cx.stroke(); }
      for (const e of lk) { cx.strokeStyle = 'rgba(255,42,31,.35)'; cx.lineWidth = 1.5 * U; cx.setLineDash([6 * U, 6 * U]); cx.beginPath(); cx.moveTo(e.x, e.y); cx.lineTo(p.x, p.y); cx.stroke(); cx.setLineDash([]); } }
    cx.strokeStyle = '#fff3b0'; cx.lineWidth = 4 * U; cx.lineCap = 'round'; cx.beginPath(); for (const b of g.bullets) { const k2 = (b.vx || 0) / (900 * U); cx.moveTo(b.x + k2 * 9 * U, b.y - 9 * U); cx.lineTo(b.x - k2 * 5 * U, b.y + 5 * U); } cx.stroke(); cx.lineCap = 'butt';
    const fb = ART.fireball; for (const b of g.ebullets) { if (!fb.naturalWidth) { cx.fillStyle = '#ff3b1f'; cx.beginPath(); cx.arc(b.x, b.y, 5 * U, 0, 7); cx.fill(); continue; }
      const fw = fb.naturalWidth / 9, fh = fb.naturalHeight, w = 15 * U, h = w * fh / fw, f = 2 + Math.floor(performance.now() / 55 + b.x) % 6; // the head leads, the flame trails
      cx.save(); cx.translate(b.x, b.y); cx.rotate(Math.atan2(b.vy, b.vx) + Math.PI / 2); cx.drawImage(fb, f * fw, 0, fw, fh, -w / 2, -w * 0.45, w, h); cx.restore(); }
    for (const r of g.rockets) frameOf(ART.missile, 8, Math.floor(performance.now() / 60), r.x, r.y, (r.dmg ? 20 : 14) * U, r.a + Math.PI / 2);
    drawAllies();
    if (g.ghost > 0) { cx.strokeStyle = `rgba(143,208,255,${0.25 + pulse * 0.25})`; cx.lineWidth = 10 * U; cx.strokeRect(5 * U, 5 * U, W - 10 * U, H - 10 * U); }
    if (!g.over && (p.inv <= 0 || Math.floor(p.inv * 12) % 2)) { const js = ART.ships[g.sh.art][g.jl]; drawJet(js.naturalWidth ? js : ART.jet, p.x, p.y, 86 * U * g.sh.size * ((js.naturalWidth || 192) / 192), p.bank, false, 1, 0, p.roll > 0 ? (1 - p.roll / ROLL_T) * (p.rollDir || 1) : 0, NOZ[g.sh.art] && NOZ[g.sh.art][g.jl], clamp((g.sf - 0.58) / 0.6, 0, 1) * 0.8 + (p.vy < -200 * U ? 0.25 : 0), BLUE_FLAME[g.sh.art] === g.jl); }
    drawFx(false);
    // warning arrows for missiles still off-screen below, and for jets on your tail
    for (const m of g.missiles) if (!m.target && m.y > H - 30 * U) { const ax = clamp(m.x, 30 * U, W - 30 * U); cx.fillStyle = pulse > 0.5 ? '#ff2a1f' : '#fff'; cx.beginPath(); cx.moveTo(ax, H - 70 * U); cx.lineTo(ax - 22 * U, H - 34 * U); cx.lineTo(ax + 22 * U, H - 34 * U); cx.fill(); cx.fillStyle = '#0a2a66'; cx.font = `${12 * U}px "Pixel",monospace`; cx.textAlign = 'center'; cx.fillText('!', ax, H - 40 * U); }
    const incoming = g.missiles.some(m => !m.target) || lk.length; $('flaresHud').classList.toggle('alert', !!incoming && p.flares > 0); // the HUD flare count flashes red: drop them!
    if (incoming && !g.over) { cx.font = `${14 * U}px "Pixel",monospace`; cx.textAlign = 'center'; cx.fillStyle = '#0a2a66'; const msg = g.missiles.some(m => !m.target) ? 'MISSILE! FLARE OR ROLL' : 'MISSILE LOCK'; cx.fillText(msg, W / 2 + 2, H * 0.62 + 2); cx.fillStyle = pulse > 0.5 ? '#ff3b1f' : '#ffd23f'; cx.fillText(msg, W / 2, H * 0.62); }
    for (const b of g.booms) frameOf(ART.boom, 16, Math.min(15, Math.floor(b.t / 0.7 * 16)), b.x, b.y, b.s);
    cx.font = `700 ${16 * U}px UI,sans-serif`; cx.textAlign = 'center';
    for (const f of g.floaters) { cx.globalAlpha = Math.min(1, f.life * 2); cx.fillStyle = '#0a2a66'; cx.fillText(f.s, f.x + 2, f.y + 2); cx.fillStyle = '#fff'; cx.fillText(f.s, f.x, f.y); } cx.globalAlpha = 1;
    if (p.fuel < p.maxFuel * 0.22 && !g.over && Math.floor(g.t * 4) % 2) { cx.fillStyle = '#ffd23f'; cx.font = `${12 * U}px "Pixel",monospace`; cx.fillText('LOW FUEL', W / 2, H * 0.2); }
  } else { // title screen: a lone jet cruising
    const t = performance.now() / 1000, ph = (t % 6) / 6, tj = ART.ships[ship().art][jetLevel()]; drawJet(tj && tj.naturalWidth ? tj : ART.jet, W / 2 + Math.sin(t * 0.8) * 60 * U, H * 0.8 + Math.sin(t * 1.3) * 10 * U, 86 * U, Math.cos(t * 0.8) * 0.6, false, 1, 0, ph > 0.9 ? (ph - 0.9) * 10 : 0, NOZ[ship().art] && NOZ[ship().art][jetLevel()], 0.6, BLUE_FLAME[ship().art] === jetLevel());
  }
  drawClouds(true);
}


/* ---------- specials: rare radio crates dropped by shot-down jets. Carry one at a time, call it in when you need it ---------- */
const SPECIALS = [
  { k: 'six', tag: 'WINGMAN', name: 'Watch My Six', short: 'WATCH MY SIX', desc: 'Friendly fighter assists for 15 seconds' },
  { k: 'thunder', tag: 'THUNDER', name: 'Thunder Strike', short: 'THUNDER STRIKE', desc: 'Allied jets perform a devastating strafing run' },
  { k: 'ghost', tag: 'GHOST', name: 'Ghost Protocol', short: 'GHOST PROTOCOL', desc: 'Enemy missiles temporarily lose tracking' },
  { k: 'lifeline', tag: 'LIFELINE', name: 'Lifeline', short: 'LIFELINE', desc: 'Friendly aircraft delivers fuel and repairs' },
  { k: 'rain', tag: 'IRON RAIN', name: 'Iron Rain', short: 'IRON RAIN', desc: 'Allied aircraft launches a barrage of missiles' },
  { k: 'clear', tag: 'CLEAR SKY', name: 'Clear Skies', short: 'CLEAR SKIES', desc: 'Clears incoming enemy projectiles' },
  { k: 'rtb', tag: 'RTB', name: 'Return to Base', short: 'RETURN TO BASE', desc: 'A chance to visit the upgrade menu' }];
const SPEC = Object.fromEntries(SPECIALS.map(x => [x.k, x]));
const SIX_T = 15, GHOST_T = 8;
const CHARGE_MAX = 14; // about 14 kills, or fewer with squadron leaders and long combos
function pickSpecial(not) { const pool = SPECIALS.filter(x => x.k !== not); return pool[Math.floor(Math.random() * pool.length)].k; }
const specialReady = () => !!(G && G.charge >= CHARGE_MAX);
function chargeSpecial(n, at) {
  const g = G, was = specialReady(); g.charge = Math.min(CHARGE_MAX, g.charge + n); updSpecialBtn();
  if (!was && specialReady()) { SFX.up(); buzz(40); banner(`${SPEC[g.special].short} READY`); if (at) burst(g.p.x, g.p.y, 16, '#8fd0ff');
    if (!S.specialSeen) { S.specialSeen = true; save(); hint(`${SPEC[g.special].name}: ${SPEC[g.special].desc}. Tap CALL IN on the panel up top to use it!`, 4.5); } }
}
function updSpecialBtn() { // the RADIO row of the cockpit panel: charge meter with the support's name, and the call-in button
  const b = $('radioBar'), c = $('callBtn'), on = !!(G && G.special && state === 'play');
  b.classList.toggle('none', !on); if (!on) { b.style.setProperty('--c', 0); b.classList.remove('ready'); c.classList.remove('ready'); $('specialName').textContent = 'NONE YET'; $('specialTop').textContent = '----'; return; }
  const ready = specialReady(), pct = Math.floor(G.charge / CHARGE_MAX * 100); b.classList.toggle('ready', ready); c.classList.toggle('ready', ready); b.style.setProperty('--c', (G.charge / CHARGE_MAX).toFixed(3));
  $('specialName').textContent = SPEC[G.special].tag; $('specialTop').textContent = ready ? 'CALL IN' : pct + '%';
  const lab = ready ? `Call in ${SPEC[G.special].name}` : `${SPEC[G.special].name} charging, ${pct} percent`; b.setAttribute('aria-label', lab); c.setAttribute('aria-label', lab); }
// an allied jet: the player's own ship, painted blue
function ally(x, y, vx, vy, extra = {}) { const a = { x, y, vx, vy, t: 0, life: 6, w: 70, ...extra }; G.allies.push(a); return a; }
function useSpecial(force) {
  if (!G || state !== 'play' || G.over) return; const g = G, p = g.p, k = force || g.special; if (!k || (!force && !specialReady())) return;
  g.charge = 0; g.special = pickSpecial(k); g.specialsUsed++; updSpecialBtn(); tone(600, 0.12, 'square', 0.05, 400); setTimeout(() => tone(900, 0.15, 'square', 0.05, 300), 120); buzz(30);
  const nm = SPEC[k].short;
  if (k === 'six') { g.wing = ally(p.x - 90 * U, H + 80 * U, 0, 0, { kind: 'wing', life: SIX_T + 2, fire: 0.5, side: p.x > W / 2 ? -1 : 1 }); banner(`${nm}: WINGMAN INBOUND`); }
  else if (k === 'thunder') { for (const [i, fx] of [0.2, 0.5, 0.8].entries()) ally(fx * W, H + (110 + i * 60) * U, 0, -1250 * U, { kind: 'strafe', life: 2.4, w: 78, hits: new Set() }); banner(`${nm}!`); SFX.boom(); }
  else if (k === 'ghost') { g.ghost = GHOST_T; for (const e of g.enemies) e.locking = false; banner(`${nm}: MISSILES BLIND`); tone(200, 0.5, 'sine', 0.06, 800); }
  else if (k === 'lifeline') { ally(-80 * U, p.y - 190 * U, 400 * U, 0, { kind: 'supply', life: 4, dropped: false }); banner(`${nm} INBOUND`); }
  else if (k === 'rain') { ally(-80 * U, Math.max(90 * U, p.y - 260 * U), 560 * U, 0, { kind: 'rain', life: 3.2, shots: 12, fire: 0.15 }); banner(`${nm}!`); }
  else if (k === 'clear') {
    for (const b of g.ebullets) { burst(b.x, b.y, 4, '#ffffff'); b.dead = true; }
    for (const m of g.missiles) { boom(m.x, m.y, 60); m.life = 0; }
    g.ebullets = []; g.missiles = []; for (const e of g.enemies) { e.burstLeft = 0; e.fireCd = Math.max(e.fireCd, 1.5); if (isFinite(e.missileCd)) e.missileCd = Math.max(e.missileCd, 3); e.locking = false; }
    g.flash = 1; banner(`${nm}!`); SFX.boom();
  }
  else if (k === 'rtb') { banner('RETURN TO BASE'); setTimeout(() => state === 'play' && supplyDrop('Return to base', true), 400); }
}
function updSpecials(dt) {
  const g = G, p = g.p; g.flash = Math.max(0, (g.flash || 0) - dt * 2);
  for (const a of g.allies) {
    a.t += dt;
    if (a.kind === 'wing') { // flies beside you and shoots at whatever is closest, front or behind
      const leaving = a.t > SIX_T, tx = leaving ? a.x : clamp(p.x + a.side * 95 * U, 36 * U, W - 36 * U), ty = leaving ? -200 * U : p.y + 30 * U;
      a.vx += ((tx - a.x) * 6 - a.vx * 3) * dt; a.vy += ((ty - a.y) * (leaving ? 2 : 6) - a.vy * 3) * dt; a.x += a.vx * dt; a.y += a.vy * dt;
      a.fire -= dt; let tgt = null, bd = 1e9; for (const e of g.enemies) { const d = dist(a, e); if (d < bd && e.y > 0 && e.y < H) { bd = d; tgt = e; } }
      if (!leaving && a.fire <= 0 && tgt) { a.fire = 0.16; const ang = Math.atan2(tgt.y - a.y, tgt.x - a.x), sp = 1000 * U; g.abullets.push({ x: a.x + Math.cos(ang) * 30 * U, y: a.y + Math.sin(ang) * 30 * U, vx: Math.cos(ang) * sp, vy: Math.sin(ang) * sp, dmg: 1.5 }); if (Math.random() < 0.3) SFX.shot(); }
      if (leaving && a.y < -120 * U) a.life = 0; else a.life = 99;
      $('specialTimer').textContent = leaving ? '' : `${Math.ceil(SIX_T - a.t)}s`;
    } else if (a.kind === 'strafe') { // a line of tracers rakes every jet it passes
      a.y += a.vy * dt; a.life -= dt; if (Math.random() < 0.9) g.abullets.push({ x: a.x + rnd(-26, 26) * U, y: a.y - 40 * U, vx: 0, vy: -1500 * U, dmg: 0, fx: true });
      for (const e of g.enemies) if (!a.hits.has(e) && !e.dead && Math.abs(e.y - a.y) < 50 * U && Math.abs(e.x - a.x) < W * 0.22) { a.hits.add(e); e.hp -= e.leader ? e.maxHp * 0.5 : 999; e.flash = 0.2; boom(e.x, e.y, 70); if (e.hp <= 0) kill(e); }
      if (a.y < -150 * U) a.life = 0;
    } else if (a.kind === 'supply') { // swoops over and drops a full fuel can and repairs that fly straight to you
      a.x += a.vx * dt; a.life -= dt; if (!a.dropped && a.x > p.x) { a.dropped = true; g.pickups.push({ k: 'fuel', full: true, home: true, x: a.x, y: a.y + 20 * U }); for (let i = 0; i < 2; i++) g.pickups.push({ k: 'repair', home: true, x: a.x + (i ? 20 : -20) * U, y: a.y + 20 * U, ph: rnd(0, 6) }); pop(a.x, a.y + 40 * U, 'FUEL & REPAIRS!'); SFX.fuel(); }
      if (a.x > W + 120 * U) a.life = 0;
    } else if (a.kind === 'rain') { // crosses the sky ripple-firing homing missiles
      a.x += a.vx * dt; a.life -= dt; a.fire -= dt;
      if (a.shots > 0 && a.fire <= 0 && a.x > 20 * U) { a.fire = 0.12; a.shots--; g.rockets.push({ x: a.x, y: a.y + 20 * U, a: Math.PI / 2 + rnd(-0.6, 0.6), v: 560 * U, life: 3, dmg: 8 }); tone(500, 0.08, 'sawtooth', 0.03, -200); }
      if (a.x > W + 120 * U) a.life = 0;
    }
  }
  g.allies = g.allies.filter(a => a.life > 0); if (g.wing && !g.allies.includes(g.wing)) { g.wing = null; $('specialTimer').textContent = ''; }
  if (g.ghost > 0) { $('specialTimer').textContent = `${Math.ceil(g.ghost)}s`; g.tk = 'ghost'; } else if (!g.wing && g.tk === 'ghost') { $('specialTimer').textContent = ''; g.tk = ''; }
  for (const b of g.abullets) { b.x += b.vx * dt; b.y += b.vy * dt; if (b.fx) continue;
    for (const e of g.enemies) if (!e.dead && !b.dead && Math.abs(b.x - e.x) < (e.leader ? 70 : 34) * U && Math.abs(b.y - e.y) < (e.leader ? 48 : 32) * U) { b.dead = true; e.hp -= b.dmg; e.flash = 0.08; if (e.hp <= 0) kill(e); } }
  g.abullets = g.abullets.filter(b => !b.dead && b.y > -40 && b.y < H + 40 && b.x > -40 && b.x < W + 40); g.enemies = g.enemies.filter(e => !e.dead);
}
const blueCache = new Map();
function blueJet(im) { // the player's jet with its red paint swapped for blue (cached per sprite)
  if (blueCache.has(im)) return blueCache.get(im); const w = im.naturalWidth || im.width, h = im.naturalHeight || im.height; if (!w) return im;
  const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); x.drawImage(im, 0, 0);
  try { const d = x.getImageData(0, 0, w, h), a = d.data; for (let i = 0; i < a.length; i += 4) { const r = a[i], gg = a[i + 1], b = a[i + 2]; if (r > gg + 25 && r > b + 25) { a[i] = Math.round(b * 0.6); a[i + 1] = Math.round(gg * 0.9 + (r - gg) * 0.35); a[i + 2] = r; } } x.putImageData(d, 0, 0); } catch (err) { return im; }
  blueCache.set(im, c); return c;
}
function drawAllies() {
  const g = G; if (!g.allies.length && !g.abullets.length) return; const js = ART.ships[g.sh.art][g.jl], im = blueJet(js.naturalWidth ? js : ART.jet);
  cx.strokeStyle = '#9fe0ff'; cx.lineWidth = 3 * U; cx.lineCap = 'round'; cx.beginPath(); for (const b of g.abullets) { const l = Math.hypot(b.vx, b.vy) || 1; cx.moveTo(b.x, b.y); cx.lineTo(b.x - b.vx / l * 14 * U, b.y - b.vy / l * 14 * U); } cx.stroke(); cx.lineCap = 'butt';
  cx.save();
  for (const a of g.allies) { cx.save(); cx.translate(a.x, a.y); const flip = a.kind === 'supply' || a.kind === 'rain' ? Math.PI / 2 : 0; cx.rotate(flip); drawJet(im, 0, 0, a.w * U * ((im.width || 192) / 192), clamp((a.vx || 0) / 700, -1, 1) * (flip ? 0 : 1), false); cx.restore(); }
  cx.restore();
  if (g.flash > 0) { cx.fillStyle = `rgba(255,255,255,${g.flash * 0.5})`; cx.fillRect(0, 0, W, H); }
}

/* ---------- HUD ---------- */
let hudCache = {};
function updHud(force) {
  if (!G) return; const p = G.p, set = (id, v) => { if (force || hudCache[id] !== v) { hudCache[id] = v; $(id).textContent = v; } };
  set('dist', Math.min(999999, Math.floor(G.dist)).toLocaleString('en-US')); set('coins', String(Math.min(99999, G.coins))); set('flaresHud', String(p.flares)); const rk = rankOf(S.kills).toUpperCase(); if (force || hudCache.rank !== rk) { hudCache.rank = rk; $('rank').textContent = rk; $('rank').className = rk.length > 9 ? 'long' : rk.length > 5 ? 'mid' : ''; }
  $('combo').textContent = G.combo > 1 ? `COMBO x${G.combo}` : '';
  const hpKey = p.hp + '/' + p.maxHp; if (force || hudCache.hp !== hpKey) { hudCache.hp = hpKey; $('hp').innerHTML = Array.from({ length: p.maxHp }, (_, i) => `<i class="${i < p.hp ? 'on' : ''}"></i>`).join(''); $('hp').classList.toggle('low', p.hp <= 1); }
  const cells = Math.ceil(clamp(p.fuel / p.maxFuel, 0, 1) * 10); if (force || hudCache.cells !== cells) { hudCache.cells = cells; [...$('fuel').children].forEach((c, i) => c.classList.toggle('on', i < cells)); } $('fuel').classList.toggle('low', p.fuel < p.maxFuel * 0.22);
  { const rr = p.rollCd <= 0, rv = $('rollVal'); rv.classList.toggle('ready', rr); rv.style.setProperty('--r', rr ? 1 : clamp(1 - p.rollCd / (p.rollMax || 1), 0, 1).toFixed(2)); } const ur = canAfford(); if (hudCache.ur !== ur) { hudCache.ur = ur; $('upReady').hidden = !ur; }
}

/* ---------- input: drag to fly, tap to flare ---------- */
let drag = null; const FLICK = 1.8; // px per ms
cv.addEventListener('pointerdown', e => { if (state !== 'play') return; e.preventDefault(); drag = { id: e.pointerId, x: e.clientX, y: e.clientY, t: performance.now(), moved: 0, sx: G.p.tx, sy: G.p.ty }; try { cv.setPointerCapture(e.pointerId); } catch (err) {} });
cv.addEventListener('pointermove', e => { if (!drag || e.pointerId !== drag.id || state !== 'play') return;
  const now = e.timeStamp || performance.now(), fdt = Math.max(4, now - (drag.lt || now - 16)), fvx = (e.clientX - (drag.lx ?? drag.x)) / fdt; drag.lt = now; drag.lx = e.clientX;
  drag.vx = (drag.vx || 0) * 0.5 + fvx * 0.5; if (Math.abs(drag.vx) > FLICK && !drag.rolled) { drag.rolled = true; doRoll(Math.sign(drag.vx)); } // a flick is a fast sideways swipe
  if (Math.abs(drag.vx) < 0.5) drag.rolled = false;
  const dx = e.clientX - drag.x, dy = e.clientY - drag.y; drag.moved = Math.max(drag.moved, Math.hypot(dx, dy)); const k = 1.35; G.p.tx = clamp(drag.sx + dx * k, 20, W - 20); G.p.ty = clamp(drag.sy + dy * k, H * 0.26, H * 0.84); });
const endDrag = e => { if (!drag || e.pointerId !== drag.id) return; if (drag.moved < 12 && performance.now() - drag.t < 260) dropFlares(); else if (!drag.rolled && Math.abs(drag.vx || 0) > FLICK * 0.8) doRoll(Math.sign(drag.vx)); drag = null; };
cv.addEventListener('pointerup', endDrag); cv.addEventListener('pointercancel', () => { drag = null; });
for (const id of ['radioBar', 'callBtn']) $(id).addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); useSpecial(); });
const keys = {};
addEventListener('keydown', e => { if (e.target && e.target.type === 'range') return; keys[e.key] = true; if (e.key === ' ' || e.key === 'f') { e.preventDefault(); dropFlares(); } if (e.key === 'r' || e.key === 'R') useSpecial(); if (e.key === 'q' || e.key === 'Q') doRoll(-1); if (e.key === 'e' || e.key === 'E') doRoll(1); if (e.key === 'Escape' || e.key === 'p') togglePause(); if (e.key === 'c' || e.key === 'C' || e.key === 'Enter') { e.preventDefault(); useSpecial(); } });
addEventListener('keyup', e => { keys[e.key] = false; });
function keySteer(dt) { if (!G || state !== 'play') return; const s = 520 * U * dt, p = G.p; if (keys.ArrowLeft || keys.a) p.tx -= s; if (keys.ArrowRight || keys.d) p.tx += s; if (keys.ArrowUp || keys.w) p.ty -= s; if (keys.ArrowDown || keys.s) p.ty += s; p.tx = clamp(p.tx, 20, W - 20); p.ty = clamp(p.ty, H * 0.26, H * 0.84); }

/* ---------- screens ---------- */
const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
function show(id) { for (const s of ['title', 'over', 'hangar', 'missions', 'paused', 'supply', 'settings']) $(s).hidden = s !== id; if (id === 'title') titleInfo(); if (id === 'hangar') drawHangar(); if (id === 'missions') drawMissions(); }
function titleInfo() { $('bestLine').textContent = S.best ? `BEST ${S.best.toLocaleString()} · ${rankOf(S.kills).toUpperCase()} · ${S.coins} IRON` : ''; }
let viewShip = null;
function drawShips() {
  viewShip = viewShip || S.ship; const lv = jetLevel();
  $('ships').innerHTML = Object.entries(SHIPS).map(([k, sh]) => `<button class="shipc" role="listitem" data-ship="${k}" aria-pressed="${k === viewShip}"><img src="art/${sh.art}${lv}.png" alt=""><b>${sh.name}</b><span>${k === S.ship ? 'Flying' : S.owned.includes(k) ? 'Owned' : sh.price.toLocaleString() + ' iron'}</span></button>`).join('');
  const sh = SHIPS[viewShip], owned = S.owned.includes(viewShip);
  $('ships').insertAdjacentHTML('afterend', '');
  let info = document.getElementById('shipInfo'); if (!info) { info = document.createElement('div'); info.id = 'shipInfo'; $('ships').after(info); }
  info.className = 'shipinfo';
  info.innerHTML = `<p><b>${sh.name}.</b> ${sh.blurb}</p>` + Object.entries(sh.bars).map(([n, v]) => `<div class="stat"><span>${n}</span><span>${'<i class="on"></i>'.repeat(v)}${'<i></i>'.repeat(5 - v)}</span></div>`).join('') +
    (viewShip === S.ship ? '' : owned ? `<button class="shipbtn" data-fly="${viewShip}">Fly the ${sh.name}</button>` : `<button class="shipbtn" data-buy="${viewShip}" ${S.coins < sh.price ? 'disabled' : ''}>Buy for ${sh.price.toLocaleString()} iron</button>`);
}
$('hangar').addEventListener('click', e => {
  const c = e.target.closest('[data-ship]'); if (c) { viewShip = c.dataset.ship; drawHangar(); return; }
  const f = e.target.closest('[data-fly]'); if (f) { S.ship = f.dataset.fly; save(); SFX.up(); drawHangar(); return; }
  const b = e.target.closest('[data-buy]'); if (b && !b.disabled) { const k = b.dataset.buy, sh = SHIPS[k]; if (S.coins < sh.price || S.owned.includes(k)) return; S.coins -= sh.price; S.owned.push(k); S.ship = k; save(); SFX.up(); banner(`NEW SHIP: ${sh.name.toUpperCase()}!`); drawHangar(); }
});
function drawHangar() {
  $('hCoins').textContent = S.coins.toLocaleString(); drawShips();
  const lv = jetLevel(), L = JET_LEVELS[lv], nx = JET_LEVELS[lv + 1], have = upgradesBought();
  $('jetCard').innerHTML = `<div class="jetcard"><img src="art/${ship().art}${lv}.png" alt="Your ${ship().name} at level ${lv}"><div><span class="lv">LEVEL ${lv}</span><h3>${L[1]}</h3><p>${lv ? L[2] : 'Buy upgrades to evolve your jet'}</p>${nx ? `<p style="margin-top:6px">Next: <b>${nx[1]}</b>. ${nx[2]}. ${nx[0] - have} more upgrade${nx[0] - have === 1 ? '' : 's'}.</p><div class="bar"><b style="width:${Math.round((have - L[0]) / (nx[0] - L[0]) * 100)}%"></b></div>` : '<p style="margin-top:6px">Fully evolved!</p>'}</div></div>`;
  $('ups').innerHTML = upgradeList();
}
function upgradeList() {
  return UPGRADES.map(([k, name, desc]) => { const lv = S.up[k], c = cost(lv), max = lv >= MAXLV;
    return `<div class="up"><h3>${name}</h3><p>${desc}</p><div class="pips">${Array.from({ length: MAXLV }, (_, i) => `<i class="${i < lv ? 'on' : ''}"></i>`).join('')}</div><button class="buy" data-k="${k}" ${max || S.coins < c ? 'disabled' : ''}>${max ? 'MAX' : c.toLocaleString()}</button></div>`; }).join('');
}
const canAfford = () => UPGRADES.some(([k]) => S.up[k] < MAXLV && S.coins >= cost(S.up[k]));
/* supply drop: a checkpoint after each squadron leader and every 2 km - spend iron, then back to the fight */
function supplyDrop(why, force) {
  if (!G || G.over) return; if (!canAfford() && !force) { banner('SUPPLY DROP: SAVE MORE IRON'); return; }
  state = 'supply'; drag = null; $('supplyWhy').textContent = why; drawSupply(); show('supply'); SFX.up(); buzz(30);
}
function drawSupply() { $('sCoins').textContent = S.coins.toLocaleString(); $('sUps').innerHTML = upgradeList(); }
$('sUps').addEventListener('click', e => { const b = e.target.closest('.buy'); if (b && !b.disabled) buyUpgrade(b.dataset.k, drawSupply); });
$('supplyGo').onclick = () => { state = 'play'; show(null); G.p.inv = Math.max(G.p.inv, 1.5); G.ebullets = []; for (const m of G.missiles) if (!m.target) m.target = { x: m.x, y: m.y + 3000, life: 9 }; last = performance.now(); hint('Back in the fight!', 1.5); };
function applyUpgrade(k) { if (!G || G.over) return; const p = G.p;
  if (k === 'armor') { p.maxHp++; p.hp++; } if (k === 'tank') { p.maxFuel += 25; p.fuel += 25; } if (k === 'flares' && S.up.flares % 2 === 0) { p.maxFlares++; p.flares++; } updHud(true); }
function buyUpgrade(k, rerender) { const c = cost(S.up[k]); if (S.coins < c || S.up[k] >= MAXLV) return; const before = jetLevel(); S.coins -= c; S.up[k]++; save(); SFX.up(); if (state === 'supply') applyUpgrade(k); rerender();
  if (jetLevel() > before) { const L = JET_LEVELS[jetLevel()]; if (G && state === 'supply') { G.jl = jetLevel(); if (G.jl === 2) { G.p.maxHp++; G.p.hp++; } } banner(`JET LEVEL ${jetLevel()}: ${L[1].toUpperCase()}!`); } }
$('ups').addEventListener('click', e => { const b = e.target.closest('.buy'); if (b && !b.disabled) buyUpgrade(b.dataset.k, drawHangar); });
function drawMissions() { $('mList').innerHTML = S.missions.map(m => `<li><span>${esc(m.text)}</span><em>${m.reward} iron</em></li>`).join(''); const nx = RANKS.find(r => r[0] > S.kills); $('rankLine').textContent = `Rank: ${rankOf(S.kills)} · ${S.kills} jets downed${nx ? ` · ${nx[0] - S.kills} more for ${nx[1]}` : ''}`; }
function togglePause() { if (state === 'play') { state = 'paused'; show('paused'); } else if (state === 'paused') { state = 'play'; show(null); last = performance.now(); } }
$('playBtn').onclick = startRun; $('againBtn').onclick = startRun; $('hangarFly').onclick = startRun;
$('hangarBtn').onclick = () => show('hangar'); $('overHangar').onclick = () => show('hangar'); $('missionsBtn').onclick = () => show('missions');
$('hangarBack').onclick = () => show(G && state === 'over' ? 'over' : 'title'); $('missionsBack').onclick = () => show('title');
$('overHome').onclick = () => { G = null; state = 'title'; show('title'); };
$('pauseBtn').onclick = togglePause; $('resumeBtn').onclick = togglePause;
$('quitBtn').onclick = () => { state = 'play'; show(null); endRun('Flight ended'); };
// Full screen on phones. Android goes full screen on the first tap (a browser only allows it
// straight from a tap) and stays upright; the button gets you back if you leave it. iPhones don't
// let websites go full screen, so iPhone players get a tip to add the game to the home screen.
const fsRoot = document.documentElement;
const fsReq = fsRoot.requestFullscreen || fsRoot.webkitRequestFullscreen;
const canFull = !!fsReq && (document.fullscreenEnabled || document.webkitFullscreenEnabled) !== false;
const isFull = () => !!(document.fullscreenElement || document.webkitFullscreenElement);
const installed = matchMedia('(display-mode: fullscreen), (display-mode: standalone)').matches || navigator.standalone === true;
function goFull() {
  if (!canFull || isFull()) return;
  try {
    Promise.resolve(fsReq.call(fsRoot, { navigationUI: 'hide' })).then(() => {
      try { screen.orientation.lock('portrait').catch(() => {}); } catch (e) {}
    }).catch(() => {});
  } catch (e) {}
}
function fullUi() { $('fsBtn').hidden = !canFull || isFull() || installed; setTimeout(resize, 50); }
$('fsBtn').onclick = goFull;
document.addEventListener('fullscreenchange', fullUi); document.addEventListener('webkitfullscreenchange', fullUi);
if (matchMedia('(pointer: coarse)').matches && !installed) addEventListener('pointerdown', goFull, { capture: true, once: true });
if (/iPhone|iPod/.test(navigator.userAgent) && !installed && !canFull) $('iosTip').hidden = false;
fullUi();
// Settings: music and effects volume, and mute. Opened from the title screen or the pause menu; the flight stays paused meanwhile.
let settingsFrom = 'title';
function drawSettings() { for (const [k, id] of [['musicVol', 'music'], ['sfxVol', 'sfx']]) { const v = S[k] ?? (k === 'musicVol' ? 50 : 80), r = $(id + 'Vol'); r.value = v; r.style.setProperty('--v', v + '%'); $(id + 'Val').textContent = v ? v + '%' : 'Off'; } $('muteBtn').textContent = `Mute all: ${S.muted ? 'on' : 'off'}`; }
function openSettings(from) { settingsFrom = from; show('settings'); drawSettings(); }
$('soundBtn').onclick = () => openSettings('title');
$('pauseSettings').onclick = () => openSettings('paused');
$('settingsDone').onclick = () => { save(); if (document.activeElement) document.activeElement.blur(); show(state === 'paused' ? 'paused' : settingsFrom === 'paused' ? null : 'title'); };
for (const [k, id] of [['musicVol', 'music'], ['sfxVol', 'sfx']]) $(id + 'Vol').addEventListener('input', e => { S[k] = +e.target.value; drawSettings(); setVolumes(); if (k === 'sfxVol') { const n = performance.now(); if (n - (window.__lastPing || 0) > 120) { window.__lastPing = n; SFX.coin(); } } });
$('musicVol').addEventListener('change', save); $('sfxVol').addEventListener('change', save);
$('muteBtn').onclick = () => { S.muted = !S.muted; save(); audio(); setVolumes(); drawSettings(); if (!S.muted) SFX.coin(); };
document.addEventListener('visibilitychange', () => { if (document.hidden && state === 'play') togglePause(); save(); });

/* ---------- main loop ---------- */
function frame(now) {
  const dt = Math.min(0.05, (now - last) / 1000 || 0); last = now;
  if (state === 'play' && G) { let sdt = dt; if (G.hitstop > 0) { G.hitstop -= dt; sdt *= 0.1; } else if (G.slow > 0) { G.slow -= dt; sdt *= 0.45; }
    keySteer(dt); const n = Math.max(1, Math.ceil(sdt * 120)); for (let i = 0; i < n && state === 'play' && !G.over; i++) update(sdt / n); }
  else if (state === 'over' && G) { for (const q of G.parts) { q.x += q.vx * dt; q.y += q.vy * dt; q.life -= dt; } G.parts = G.parts.filter(q => q.life > 0); for (const b of G.booms) b.t += dt; G.booms = G.booms.filter(b => b.t < 0.7); }
  draw(state === 'paused' ? 0 : dt);
  requestAnimationFrame(frame);
}
setInterval(() => { if (state === 'play') save(); }, 5000); // bank iron even if the app is closed mid-flight
show('title'); requestAnimationFrame(frame);
window.__checksix = { get G() { return G; }, get S() { return S; }, update, startRun, dropFlares, spawnEnemy, useSpecial, chargeSpecial, CHARGE_MAX, SPECIALS, supplyDrop, get state() { return state; }, musicStep, MUS, SONGS, offlineAudio: c => buses(c) }; // used by the automated tests
}
