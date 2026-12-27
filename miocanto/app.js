// Demo na stronie. Dane (nuty SVG, ramki, czasy, nazwy plików) są w demo/<język>/demo.js, zrobionym z wyników programu.
{
const D = window.DEMO, T = D.text, $ = id => document.getElementById(id);
const audio = new Audio(), sample = new Audio();
audio.preload = sample.preload = 'none';
let voice = 'A', speed = 'tempo', fixed = false, notes = [], raf = 0;

const pressed = (box, test) => box.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', test(b)));
const button = (text, data) => {
  const b = document.createElement('button');
  b.type = 'button'; b.textContent = text; Object.assign(b.dataset, data);
  return b;
};

// ---- wybór głosu (nagłówek i krok 3)
$('hero-sheet').innerHTML = D.score;
$('voice-sheet').innerHTML = D.score;
const pickers = ['hero-voices', 'voices', 'phone-voices'].map($), film = $('film');
for (const box of pickers) {
  for (const v of 'SATB') box.append(button(T.voices[v], {v}));
  box.addEventListener('click', e => { if (e.target.dataset.v) setVoice(e.target.dataset.v); });
}
function setVoice(v) {
  if (v !== voice) { stop(); fixed = false; }
  voice = v;
  for (const box of [$('hero-sheet'), $('voice-sheet')]) {
    box.dataset.v = v;
    box.querySelectorAll('.v' + v).forEach(g => g.parentNode.append(g));   // wspólna nuta dwóch głosów: wybrany na wierzchu
  }
  for (const box of pickers) pressed(box, b => b.dataset.v === v);
  const V = D.voices[v], get = $('film-get');
  film.poster = `${D.media}film_${v}.jpg`; film.src = get.href = D.media + V.files.film;
  get.download = V.files.film;
  get.dataset.size = V.sizes.film;
  setFix(fixed ? '4' : '8');
  showPart();
}

// ---- kroki
const steps = [...document.querySelectorAll('[data-step]')], panels = [...document.querySelectorAll('[data-panel]')];
function go(k, focus) {
  steps.forEach((b, i) => {
    b.parentNode.classList.toggle('done', i < k);
    i === k ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current');
  });
  panels.forEach((p, i) => { p.hidden = i !== k; });
  if (k !== 4) stop();
  if (focus) {
    const top = $('steps').getBoundingClientRect().top;
    if (top < 0 || top > innerHeight * .6) $('steps').scrollIntoView();
    const h = panels[k].querySelector('h3');
    h.tabIndex = -1; h.focus({preventScroll: true});
  }
}
steps.forEach((b, i) => b.addEventListener('click', () => go(i, false)));
document.querySelectorAll('[data-go]').forEach(b => b.addEventListener('click', () => go(+b.dataset.go, true)));

// ---- krok 2: ramki taktów
D.boxes.forEach((b, k) => {
  const i = document.createElement('i');
  i.textContent = k + 1; i.style.setProperty('--k', k);
  ['left', 'top', 'width', 'height'].forEach((p, j) => { i.style[p] = b[j] + '%'; });
  $('page').append(i);
});

// ---- krok 4: poprawka
{
  const [x, y, w, h] = D.boxes[D.check.measure - 1], c = $('crop');
  c.style.backgroundImage = `url(${D.media}page.jpg)`;
  c.style.width = `min(100%, ${Math.round(300 * w * D.ratio / h)}px)`;
  c.style.aspectRatio = `${w * D.ratio} / ${h}`;
  c.style.backgroundSize = `${1e4 / w}%`;
  c.style.backgroundPosition = `${100 * x / (100 - w)}% ${100 * y / (100 - h)}%`;
}
function setFix(dur) {
  const c = D.check.voices[voice][dur], f = $('flag');
  fixed = dur === '4';
  $('fix-sheet').innerHTML = c.svg;
  $('fix-sheet').classList.toggle('bad', !fixed);
  f.classList.toggle('ok', fixed);
  f.textContent = fixed ? T.fixed : T.says.replace('{0}', c.flags[0]);
  pressed($('fixes'), b => b.dataset.dur === dur);
}
$('fixes').addEventListener('click', e => { if (e.target.dataset.dur) setFix(e.target.dataset.dur); });

// ---- krok 5: odtwarzanie z podświetlaniem nuty
function showPart() {
  const box = $('part-sheet'), V = D.voices[voice];
  box.innerHTML = D.parts[voice];
  notes = [...box.querySelectorAll('.n')].map(g => ({g, t: +g.dataset.t}));
  $('listen-h').textContent = T.listen[voice];
  $('files').replaceChildren(...T.files.map(([key, label]) => {
    const li = document.createElement('li'), a = document.createElement('a'), s = document.createElement('span');
    a.href = D.media + V.files[key]; a.download = V.files[key]; a.textContent = label;
    s.textContent = V.sizes[key]; a.append(s); li.append(a);
    return li;
  }));
  load(0);
}
const factor = () => speed === 'wolno' ? D.voices[voice].slow : 1;
const toQuarter = s => (s * factor() - D.voices[voice].start) / D.voices[voice].sec_per_quarter;
const toSeconds = q => (q * D.voices[voice].sec_per_quarter + D.voices[voice].start) / factor();
const length = () => audio.duration || D.voices[voice].seconds[speed];

function load(at, play) {
  audio.src = D.media + D.voices[voice].files[speed];
  audio.currentTime = at;
  if (play) start(); else paint(at);
}
function start() {
  sample.pause();
  audio.play().catch(err => { if (err.name !== 'AbortError') $('audio-msg').textContent = T.noaudio; });
}
function stop() { audio.pause(); sample.pause(); }
let mark = -1;
function paint(sec) {
  const q = toQuarter(sec) + .02;
  let now = -1;
  for (const n of notes) if (n.t <= q && n.t > now) now = n.t;
  if (now !== mark || !sec) {
    notes.forEach(n => n.g.classList.toggle('now', n.t === now));
    mark = now;
  }
  $('seek').value = Math.round(1000 * sec / length());
}
const tick = () => { paint(audio.currentTime); raf = audio.paused ? 0 : requestAnimationFrame(tick); };
audio.addEventListener('play', () => { $('play').classList.add('on'); $('play').setAttribute('aria-label', T.pause); if (!raf) tick(); });
audio.addEventListener('play', () => film.pause());
sample.addEventListener('play', () => film.pause());
film.addEventListener('play', stop);
audio.addEventListener('pause', () => { $('play').classList.remove('on'); $('play').setAttribute('aria-label', T.play); });
for (const ev of ['seeking', 'timeupdate']) audio.addEventListener(ev, () => paint(audio.currentTime));
audio.addEventListener('ended', () => { audio.currentTime = 0; paint(0); });
$('play').addEventListener('click', () => audio.paused ? start() : audio.pause());
$('seek').addEventListener('input', e => { audio.currentTime = e.target.value / 1000 * length(); paint(audio.currentTime); });
$('part-sheet').addEventListener('click', e => {
  const g = e.target.closest('.n');
  if (g) { audio.currentTime = Math.max(0, toSeconds(+g.dataset.t)); start(); }
});
$('speed').addEventListener('click', e => {
  const s = e.target.dataset.speed;
  if (!s || s === speed) return;
  const q = toQuarter(audio.currentTime), playing = !audio.paused, zero = !audio.currentTime;
  speed = s;
  pressed($('speed'), b => b.dataset.speed === s);
  load(zero ? 0 : Math.max(0, toSeconds(q)), playing);
});
Object.entries(T.sounds).forEach(([k, name]) => $('sounds').append(button(name, {sound: k})));
pressed($('sounds'), () => false);
$('sounds').addEventListener('click', e => {
  const k = e.target.dataset.sound;
  if (!k) return;
  const again = e.target.getAttribute('aria-pressed') === 'true';
  audio.pause(); sample.pause();
  if (again) return;
  sample.src = D.media + D.sounds[k];
  sample.play().catch(err => { if (err.name !== 'AbortError') $('audio-msg').textContent = T.noaudio; });
  pressed($('sounds'), b => b.dataset.sound === k);
});
for (const ev of ['pause', 'ended']) sample.addEventListener(ev, () => { if (sample.paused) pressed($('sounds'), () => false); });

setVoice('A');
go(0, false);

// ---- formularz: tylko przygotowuje e-mail w programie pocztowym czytelnika, strona niczego nie wysyła ani nie zapisuje
const form = $('mail-form'), text = form.elements.message, address = form.dataset.user + '@' + form.dataset.host;
let letter = '';
document.querySelector('[data-mail]').textContent = address;
text.addEventListener('input', () => text.setCustomValidity(''));
form.addEventListener('submit', e => {
  e.preventDefault();
  $('mail-status').hidden = true;
  if (!form.reportValidity()) return;
  const name = form.elements.name.value.trim(), topic = form.elements.topic.value;
  letter = [T.mail.hello, '', text.value.trim(), '', ...(name ? [`${T.mail.name}: ${name}`] : []), `(${T.mail.from})`].join('\n');
  const url = `mailto:${address}?subject=${encodeURIComponent('MioCanto: ' + topic)}&body=${encodeURIComponent(letter.replace(/\n/g, '\r\n'))}`;
  // dłuższych odnośników niż 2048 znaków niektóre przeglądarki w Windows po cichu nie otwierają
  if (url.length > 2000) { text.setCustomValidity(T.mail.long); text.reportValidity(); return; }
  $('mail-open').href = url;
  $('mail-status').hidden = false;
  if (!form.hasAttribute('data-preview')) location.href = url;      // data-preview: tylko sprawdzanie strony
});
for (const [id, what] of [['copy-mail', () => address], ['copy-text', () => letter]]) {
  const b = $(id), label = b.textContent;
  b.addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(what()); b.textContent = T.mail.copied; setTimeout(() => { b.textContent = label; }, 1600); }
    catch { getSelection().selectAllChildren(document.querySelector('[data-mail]')); }
  });
}
}
