// The title, the list of rooms, the menu, and starting it all up. The rooms themselves are in rooms/.
import { META } from './scenes.js';
import { img, setMeta, loadAll, toCss, cam } from './stage.js';
import { sfx, fart, unlock, setMuted } from './audio.js';
import { $, S, X, T, F, view, az, sel, busy, spin, trans, room, HS, store, best, clock, record, peekSave, title, chrome, box, closeBox, back, turn, askHint, openRoom, start, quitTo, begin, setS, bar, go, pics, pt, hooks } from './engine.js';
import { drawOut } from './outside.js';
import { ROOMS } from './rooms/index.js';
import { TITLE } from './theme.js';

title.draw = drawOut;

// ---------- the list of rooms
function rooms() {
  if (self.tootStale) { try { sessionStorage.setItem('toot-list', '1'); } catch { } return location.reload(); }   // a new version is waiting (pwa.js)
  const b = best(), L = $('list'); L.textContent = '';
  ROOMS.forEach((r, i) => {
    const s = peekSave(r), going = s && s.seen.intro && !s.f.won, e = document.createElement('button'); e.className = 'room' + (b[r.id] ? ' done' : ''); e.dataset.id = r.id;
    e.innerHTML = `<img src="${self.ART?.[`art/thumb/${r.id}.webp`] || `art/thumb/${r.id}.webp`}" alt=""><b><i>${i + 1}</i> ${r.name}</b><small>${going ? `Keep going · ${clock(s.secs)}` : b[r.id] ? `Escaped in ${clock(b[r.id].secs)}` : 'Not escaped yet'}</small><span class="p"></span>`;
    e.onclick = () => { unlock(); play(r, e); }; L.append(e);
  });
  if (ROOMS.length < 6) L.append(Object.assign(document.createElement('p'), { textContent: 'More rooms are brewing…' }));
  $('rooms').classList.add('on'); document.body.classList.add('choosing');
}
const closeRooms = () => { $('rooms').classList.remove('on'); document.body.classList.remove('choosing'); };
let opening = null;
async function play(r, e) {
  if (opening === r) return; opening = r; sfx.pop(); fart('small'); for (const q of document.querySelectorAll('.room')) q.classList.toggle('loading', q === e);
  try { const m = (await r.open()).default; if (await openRoom(m, p => e.style.setProperty('--p', p))) { closeRooms(); await start(false); } }
  catch (err) { console.error(err); e.querySelector('small').textContent = 'Couldn’t load it. Tap to try again'; }
  e.classList.remove('loading'); if (opening === r) opening = null;
}
const leaveRoom = hooks.leave = () => { quitTo(); rooms(); };

// ---------- menu and sound
function menu() {
  sfx.tap(); const st = matchMedia('(display-mode: standalone)').matches || navigator.standalone, inRoom = view !== 'title';
  box(`<h2>${inRoom ? room.name : TITLE.replace('&', '&amp;')}</h2>${inRoom && !F().won ? `<p class="sub">Your time: ${clock(S.secs)}</p>` : ''}<p>Swipe to turn the room. Tap things to look closer. To use something you’re carrying, tap it, then tap where it goes. Stuck? The green light bulb gives hints.</p><button id="snd">${soundLabel()}</button>${inRoom ? '<button id="torooms" class="ghost">Choose another room</button><button id="restart" class="ghost">Start this room over</button>' : ''}${st ? '' : '<p class="tip">On an iPhone: tap Share, then <b>Add to Home Screen</b> to play full screen.</p>'}`);
  $('snd').onclick = () => { mute(!muted()); $('snd').textContent = soundLabel(); }; const r = $('restart'), t = $('torooms'); if (t) t.onclick = () => { sfx.tap(); leaveRoom(); }; if (r) r.onclick = () => { if (r.dataset.sure) start(true); else { r.dataset.sure = 1; r.textContent = 'Really start over? Tap again'; } };
}
const muted = () => store('toot-mute') === '1', soundLabel = () => muted() ? 'Sound is off' : 'Sound is on', mute = m => { store('toot-mute', m ? '1' : '0'); setMuted(m); document.body.classList.toggle('muted', m); $('mute').setAttribute('aria-pressed', m); if (!m) { unlock(); setTimeout(() => fart('small'), 60); } };

async function boot() {
  document.title = TITLE; setMeta({ out: META.out }); chrome();
  // A time from before there was a list of rooms still counts.
  const old = peekSave(ROOMS[0]); if (old && old.f.won) record('hut', old.secs, old.hints);
  try { const got = await loadAll(['out', 'out__open', 'fly', 'icon'], p => $('load').style.setProperty('--p', p)); for (const n in got) img['@' + n] = got[n]; } catch { $('load').outerHTML = '<button id="retry">Couldn’t load everything. Try again</button>'; $('retry').onclick = () => location.reload(); return; }
  pics.gusicon = img['@icon'].src; document.body.classList.add('ready');
  $('play').onclick = () => { unlock(); sfx.pop(); fart('small'); rooms(); }; $('unroom').onclick = () => { sfx.tap(); closeRooms(); }; $('back').onclick = back; $('hint').onclick = () => { unlock(); askHint(); }; $('menu').onclick = $('menu2').onclick = () => { unlock(); if (!busy) menu(); }; $('mute').onclick = () => { unlock(); mute(!muted()); };
  $('left').onclick = () => { unlock(); turn(-1); }; $('right').onclick = () => { unlock(); turn(1); }; $('x').onclick = closeBox; $('veil').onclick = e => { if (e.target === $('veil')) closeBox(); }; document.body.classList.toggle('muted', muted()); setMuted(muted()); chrome();
  try { if (sessionStorage.getItem('toot-list')) { sessionStorage.removeItem('toot-list'); rooms(); } } catch { }
}
begin(); boot();
// Used by tests/ only.
window.__game = { S, X, get room() { return room; }, get view() { return view; }, get az() { return az; }, get busy() { return busy || !!trans || !!spin; }, get HS() { return HS; }, get sel() { return sel; }, get T() { return T; }, toCss, pt, cam, go, ROOMS, vines: () => room.testing.vines(), mute: () => setMuted(true), async peek(id, s, v) { const r = ROOMS.find(q => q.id === id), m = (await r.open()).default; await openRoom(m); closeRooms(); const up = start(true); setS({ ...(typeof m.fresh === 'function' ? m.fresh() : structuredClone(m.fresh || {})), f: {}, inv: [], got: {}, toots: 0, burps: 0, hints: 0, secs: 0, ...s, seen: { intro: 1, tap: 1 } }); bar(); await up; return go(v); } };
