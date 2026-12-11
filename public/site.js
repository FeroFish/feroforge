'use strict';
const $=id=>document.getElementById(id), game=$('game'), player=$('player'), gate=$('gate');
const url='https://ferofish.github.io/colonial-companions/';
const mobile=matchMedia('(pointer: coarse)').matches||/Android|iPhone|iPad|iPod/i.test(navigator.userAgent)||innerWidth<=760;
let loaded=false, full=false;
// iPhones don't let websites go full screen (only iPads do), so iPhone visitors in the
// browser get a tip. Opened from the home screen, the page runs with no browser bar.
const iphone=/iPhone|iPod/.test(navigator.userAgent);
const installed=matchMedia('(display-mode: fullscreen), (display-mode: standalone)').matches||navigator.standalone===true;
if(iphone&&!installed)$('tip').hidden=false;
function load(){if(!loaded){player.src=url;loaded=true;}player.hidden=false;gate.hidden=true;$('expand').hidden=false;}
// Full screen must be requested straight from a tap, or the browser refuses it.
function goFullscreen(){const r=game.requestFullscreen||game.webkitRequestFullscreen;if(!r)return Promise.resolve();try{return Promise.resolve(r.call(game,{navigationUI:'hide'})).catch(()=>{});}catch(e){return Promise.resolve();}}
function enter(){load();full=true;game.classList.add('full');document.body.classList.add('lock');$('exit').hidden=false;
  goFullscreen().then(()=>{if(mobile&&screen.orientation&&screen.orientation.lock)screen.orientation.lock('landscape').catch(()=>{});});
  scrollTo(0,0);}
function leave(){full=false;game.classList.remove('full');document.body.classList.remove('lock');$('exit').hidden=true;
  if(screen.orientation&&screen.orientation.unlock)try{screen.orientation.unlock();}catch(e){}
  const fe=document.fullscreenElement||document.webkitFullscreenElement;if(fe===game)(document.exitFullscreen||document.webkitExitFullscreen).call(document);}
function cancel(){$('rotate').hidden=true;$('cancel').hidden=true;$('play').hidden=false;}
// The game (~120 MB) loads only after the visitor presses Play. On phones it opens
// full screen straight away (the game itself asks to be turned sideways if needed).
$('play').onclick=()=>{if(mobile)enter();else load();};$('cancel').onclick=cancel;$('exit').onclick=leave;$('expand').onclick=enter;
function fsChange(){if(full&&!(document.fullscreenElement||document.webkitFullscreenElement)&&!mobile){full=false;game.classList.remove('full');document.body.classList.remove('lock');$('exit').hidden=true;}}
document.addEventListener('fullscreenchange',fsChange);document.addEventListener('webkitfullscreenchange',fsChange);addEventListener('keydown',e=>{if(e.key==='Escape'&&full)leave();});
function route(){const id=['home','colonial','checksix','palette','about'].includes(location.hash.slice(1))?location.hash.slice(1):'home';if(id!=='home'&&full)leave();document.querySelectorAll('.page').forEach(p=>p.hidden=p.id!==id);document.querySelectorAll('nav a').forEach(a=>{if(a.hash==='#'+id)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');});if(id==='palette'&&!$('paletteframe').hasAttribute('src'))$('paletteframe').src='feropalette/';scrollTo(0,0);}
addEventListener('hashchange',route);route();
// [category, date, title, body, optional picture {src, alt, w, h}] — newest first.
// Every game update gets an 'Update' entry here listing what changed.
const entries=[['Update','DEC 11, 2026','A bigger world, with birds and bunnies','The farm is about 60% wider, with the well, garden, bulletin board, rocking chair, Christmas tree, chopping block and house spread out so it feels less crowded. The new stretch of countryside joins the old one seamlessly. The scenery is now in layers: little birds fly behind the trees and fence, and a bunny hops through the meadow behind the fence, ducking behind the pine and the big oak. At the pond there are birds over the far bank too, and a bunny hopping along the water\'s edge behind the rocks. Also fixed: long speech bubbles now wrap neatly, and the catch card no longer covers the record tag.',{src:'assets/colonial/meadow-bunny.webp',alt:'A bunny hopping in the meadow behind the fence',w:1280,h:720}],['Update','DEC 11, 2026','Easier menus, fairer fishing and a chattier George','Tap anywhere off a menu (inventory, shop and the rest) to close it, instead of pressing its button again. At the pond, George now tells you when a fish steals your bait, when you strike too soon or too late, or when the line snaps, so you know why the bobber came back. Every catch now gives exactly 1 fish plus a few coins for its size (1 for a little sunfish, up to 5 for a giant pike). The "Hold to power up" banner at the pond is gone, and the pond no longer gets cut off on some phones. The garden is easier to tap on a phone, and the well looks the same standing on its own as it does when George is drawing water. The in-game Info scroll now shows just the latest update.',{src:'assets/colonial/pond-bait-stolen.webp',alt:'George on the dock saying a fish stole his bait',w:1280,h:720}],['News','DEC 6, 2026','Welcome to the development journal','Follow development progress, upcoming features, improvements and bug fixes as the game continues to grow.'],['Development','DEC 6, 2026','Mobile experience','Work is focused on improving landscape gameplay and fullscreen controls.'],['Development','DEC 6, 2026','Transition to Godot','Development continues on the Godot version of Colonial Companions.'],['Roadmap','DEC 6, 2026','Everyday life','Future plans include cooking, crafting, home decoration and companion activities.']];
function filter(category){$('entries').replaceChildren();document.querySelectorAll('#filters button').forEach(b=>b.setAttribute('aria-pressed',String(b.textContent===category)));const selected=entries.filter(e=>category==='All'||e[0]===category);if(!selected.length){$('entries').textContent='No verified bug fixes have been posted yet.';return;}for(const [type,date,title,body,pic] of selected){const a=document.createElement('article');for(const [tag,value,cls] of [['div',type.toUpperCase()+' · '+date,'eyebrow'],['h2',title,''],['p',body,'']]){const el=document.createElement(tag);el.textContent=value;el.className=cls;a.append(el);}if(pic){const img=document.createElement('img');img.src=pic.src;img.alt=pic.alt;img.width=pic.w;img.height=pic.h;img.loading='lazy';img.className='entryshot';a.append(img);}$('entries').append(a);}}
for(const name of ['All','Update','News','Development','Bug fixes','Roadmap']){const b=document.createElement('button');b.textContent=name;b.onclick=()=>filter(name);$('filters').append(b);}filter('All');

// Check Six loads only when Play is pressed. Phones open it on its own page (it's an upright, full-screen game).
$('jetplay').onclick=()=>{if(mobile){location.href='check-six/';return;}const f=$('jetframe');if(!f.hasAttribute('src'))f.src='check-six/';f.hidden=false;$('jetgate').hidden=true;f.focus();};
$('backtop').onclick=()=>{window.scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'});};
