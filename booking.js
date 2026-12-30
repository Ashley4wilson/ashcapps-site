// Booking a call, on its own page (call.html) and in the side panel that book-call.js opens on every other page. It asks a private script for open times and sends it bookings, new times and cancellations.
// The hours, days off and limits are not here: they are in the private "Booking settings" Google Sheet.
// box is the element to fill. popup is the panel around it, if there is one. In the panel, links open a new tab so nobody loses the page.
{
// API is the address that reads the calendar and saves bookings. BACKUP is the page people get if it does not answer.
const API = 'https://script.google.com/macros/s/AKfycbySNQqE4BllPFnAwuVkGv8v7ocEkSx03Fuh1xOa3C1xkuJt4z5f1n3DQSiHpCIgxAsm/exec';
const BACKUP = 'https://calendar.app.google/ZpVCTYMzuvkgQRvSA';

async function ask(body) {
  const stop = new AbortController(), t = setTimeout(() => stop.abort(), 45000);
  try {
    // Plain text on purpose: the script can't answer the extra question browsers ask before sending JSON
    const r = await fetch(API, body ? { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(body), signal: stop.signal } : { signal: stop.signal });
    return await r.json();
  } finally { clearTimeout(t); }
}

// The open times take the script a second or more, so the last answer is kept for 10 minutes, also from page to page.
// The script checks the calendar again before it books, so an old answer can't double-book.
const KEEP = 'bk_times';
let asking;
const saved = () => { try { const s = JSON.parse(sessionStorage.getItem(KEEP)); return s && Date.now() - s.at < 6e5 ? s : null; } catch (e) { return null; } };
const forget = () => { try { sessionStorage.removeItem(KEEP); } catch (e) {} };
const askTimes = () => asking = asking || ask().then(r => {
  if (!r.ok) throw new Error(r.message);
  try { sessionStorage.setItem(KEEP, JSON.stringify({ at: Date.now(), r })); } catch (e) {}
  return r;
}).finally(() => { asking = null; });
// book-call.js calls this when a page has loaded, before anyone presses a button
window.bookingTimes = () => saved() ? null : askTimes();

window.startBooking = (box, popup) => {
  const away = popup ? { target: '_blank', rel: 'noopener' } : {};
  let slots = [], forms = [], minutes = 15, day = '', month = '', change = null, typed = {}, notice = '';
  let zone = 'America/New_York';
  try { zone = Intl.DateTimeFormat().resolvedOptions().timeZone || zone; } catch (e) {}

  const el = (tag, props, ...kids) => {
    const n = document.createElement(tag);
    for (const k in props || {}) k in n && k !== 'list' ? n[k] = props[k] : n.setAttribute(k, props[k]);
    n.append(...kids.filter(k => k != null && k !== false));
    return n;
  };
  const fmt = (d, o, tz) => new Intl.DateTimeFormat('en-US', { timeZone: tz || zone, ...o }).format(new Date(d));
  const key = d => { const p = Object.fromEntries(new Intl.DateTimeFormat('en-US', { timeZone: zone, year: 'numeric', month: '2-digit', day: '2-digit' }).formatToParts(new Date(d)).map(x => [x.type, x.value])); return `${p.year}-${p.month}-${p.day}`; };
  const longDay = d => fmt(d, { weekday: 'long', month: 'long', day: 'numeric' });
  const time = d => fmt(d, { hour: 'numeric', minute: '2-digit' });
  const zoneName = (d, tz) => { const p = new Intl.DateTimeFormat('en-US', { timeZone: tz, timeZoneName: 'longGeneric' }).formatToParts(new Date(d)).find(x => x.type === 'timeZoneName'); return p ? p.value : tz; };
  const count = name => { try { gtag('event', name); } catch (e) {} };

  // Shows a new screen. On every screen after the first, the heading gets the focus so screen readers announce it.
  let shown = false;
  function show(...kids) {
    box.replaceChildren(...kids); picking = false;
    const h = box.querySelector('h2');
    if (shown && h) { h.tabIndex = -1; h.focus({ preventScroll: true }); if (popup) popup.scrollTop = 0; else if (box.getBoundingClientRect().top < 0) box.scrollIntoView(); }
    shown = true;
  }

  const wait = text => show(el('p', { className: 'bk-wait', role: 'status' }, text));
  const backup = () => show(
    el('h2', {}, 'Our calendar did not load'),
    el('p', {}, 'You can still book. Use our backup calendar, or try this page again.'),
    el('div', { className: 'bk-row' }, el('a', { className: 'sx-btn', href: BACKUP, ...away }, 'Open the backup calendar'), el('button', { type: 'button', className: 'bk-text', onclick: load }, 'Try again')));

  let picking = false;       // True while only the calendar, or its error, is on screen
  const use = r => { slots = r.slots; minutes = r.minutes; forms = r.forms; };
  async function load() {
    const old = saved();
    if (old) { use(old.r); pick(); if (Date.now() - old.at > 6e4) freshen(); return; }
    wait('Looking for open times.');
    try { use(await askTimes()); pick(); }
    catch (e) { backup(); picking = true; }
  }
  // Swaps in newer times behind the calendar, without moving anyone's place
  async function freshen() {
    try {
      const r = await askTimes(), same = String(r.slots) === String(slots);
      use(r);
      if (picking && !same) { const a = document.activeElement; pick(box.contains(a) && a.id || undefined); }
    } catch (e) {}
  }

  // ---- Pick a day and a time ----
  function pick(focus) {
    if (!slots.length) return show(el('h2', {}, 'No open times right now'), el('p', {}, 'Send us a note and we will find a time with you.'),
      el('div', { className: 'bk-row' }, el('a', { className: 'sx-btn', href: '/index.html#contact', ...away }, 'Send a note')));
    const days = new Map();
    slots.forEach(s => { const k = key(s); days.has(k) ? days.get(k).push(s) : days.set(k, [s]); });
    if (!days.has(day)) day = [...days.keys()][0];
    const months = [...new Set([...days.keys()].map(k => k.slice(0, 7)))];
    if (!months.includes(month)) month = day.slice(0, 7);
    const at = months.indexOf(month), [y, m] = month.split('-').map(Number);
    const turn = (step, label, sign) => el('button', { type: 'button', id: 'bk' + step, 'aria-label': label, disabled: !months[at + step], onclick: () => { month = months[at + step]; day = [...days.keys()].find(k => k.startsWith(month)); pick('bk' + step); } }, sign);

    const body = el('tbody');
    const lead = new Date(Date.UTC(y, m - 1, 1)).getUTCDay(), last = new Date(Date.UTC(y, m, 0)).getUTCDate();
    for (let i = 0; i < lead + last; i++) {
      if (i % 7 === 0) body.append(el('tr'));
      const d = i - lead + 1, k = `${month}-${String(d).padStart(2, '0')}`;
      body.lastChild.append(el('td', {}, d < 1 ? '' : days.has(k)
        ? el('button', { type: 'button', id: 'd' + k, 'aria-pressed': k === day, 'aria-label': `${longDay(days.get(k)[0])}, ${days.get(k).length} open`, onclick: () => { day = k; pick('d' + k); } }, String(d))
        : String(d)));
    }
    const zones = [...new Set([zone, 'America/New_York', 'America/Chicago', 'America/Denver', 'America/Phoenix', 'America/Los_Angeles', 'America/Anchorage', 'Pacific/Honolulu', 'America/Puerto_Rico'])];
    const say = notice; notice = '';
    show(el('div', { className: 'bk-grid' },
      el('div', {},
        el('h2', {}, change ? 'Pick a new time' : 'Pick a day'),
        say && el('p', { className: 'bk-err', role: 'alert' }, say),
        change && el('p', {}, `Your call is now set for ${longDay(change.start)} at ${time(change.start)}.`),
        el('div', { className: 'bk-month' }, turn(-1, 'Month before', '‹'), el('b', { 'aria-live': 'polite' }, new Intl.DateTimeFormat('en-US', { timeZone: 'UTC', month: 'long', year: 'numeric' }).format(Date.UTC(y, m - 1, 15))), turn(1, 'Next month', '›')),
        el('table', { className: 'bk-days' }, el('thead', {}, el('tr', {}, ...['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].map(d => el('th', { scope: 'col' }, d)))), body)),
      el('div', {},
        el('h2', {}, longDay(days.get(day)[0])),
        el('p', {}, `${minutes} minutes, by video, free`),
        el('ul', { className: 'bk-times' }, ...days.get(day).map(s => el('li', {}, el('button', { type: 'button', onclick: () => change ? confirmMove(s) : form(s) }, time(s))))),
        el('div', { className: 'bk-zone' }, el('label', { htmlFor: 'bkZone' }, 'Times are shown in'),
          el('select', { id: 'bkZone', onchange: e => { zone = e.target.value; day = month = ''; pick('bkZone'); } }, ...zones.map(z => el('option', { value: z, selected: z === zone }, `${zoneName(days.get(day)[0], z)} (${fmt(Date.now(), { hour: 'numeric', minute: '2-digit' }, z)} now)`)))),
        change && el('div', { className: 'bk-row' }, el('button', { type: 'button', className: 'bk-text', onclick: manage }, 'Keep my current time')))));
    picking = !change;
    const f = focus && document.getElementById(focus);
    if (f && !f.disabled) f.focus({ preventScroll: true });
  }

  const chosen = s => {
    const home = time(s) === fmt(s, { hour: 'numeric', minute: '2-digit' }, 'America/New_York') && key(s) === new Intl.DateTimeFormat('en-CA', { timeZone: 'America/New_York' }).format(new Date(s));
    return el('p', { className: 'bk-pick' }, el('b', {}, `${longDay(s)} at ${time(s)}`), `${zoneName(s, zone)}, ${minutes} minutes`, home ? null : ` (${fmt(s, { hour: 'numeric', minute: '2-digit' }, 'America/New_York')} Eastern)`);
  };

  // ---- Details ----
  const list = (id, first, options, now) => el('select', { id: 'bk_' + id, name: id }, el('option', { value: '' }, first), ...options.map(o => el('option', { value: o, selected: o === now }, o)));
  function form(s) {
    const field = (name, label, tag, more) => el('div', {}, el('label', { htmlFor: 'bk_' + name }, label), el(tag, { id: 'bk_' + name, name, required: true, value: typed[name] || '', ...more }));
    const err = el('p', { className: 'bk-err', role: 'alert' }), send = el('button', { type: 'submit', className: 'sx-btn' }, 'Book this call');
    // The two questions under this list follow what the person picks. They can be skipped.
    const more = el('div', { className: 'bk-more' });
    const need = list('need', 'Choose one', forms.map(x => x.need), typed.need);
    const questions = () => {
      const k = forms.find(x => x.need === need.value);
      more.replaceChildren(...(k ? k.ask : []).map((a, i) => { const id = 'answer' + i, old = typed.need === need.value ? typed[id] || '' : ''; return el('div', {}, el('label', { htmlFor: 'bk_' + id }, a.q + ' (optional)'), a.pick ? list(id, 'Choose one', a.pick, old) : el('input', { id: 'bk_' + id, name: id, maxLength: 300, value: old })); }));
    };
    need.addEventListener('change', questions); questions();
    const f = el('form', { noValidate: true },
      el('div', { className: 'bk-two' }, field('name', 'Your name', 'input', { autocomplete: 'name', maxLength: 80 }), field('email', 'Email', 'input', { type: 'email', autocomplete: 'email', maxLength: 200 })),
      el('div', {}, el('label', { htmlFor: 'bk_org' }, 'Organization or business (optional)'), el('input', { id: 'bk_org', name: 'org', autocomplete: 'organization', maxLength: 120, value: typed.org || '' })),
      el('div', {}, el('label', { htmlFor: 'bk_need' }, 'What do you need help with?'), need), more,
      field('topic', 'What would you like to talk about?', 'textarea', { maxLength: 1000 }),
      el('div', { className: 'bk-hp', 'aria-hidden': 'true' }, el('label', { htmlFor: 'bk_website' }, 'Leave this empty'), el('input', { id: 'bk_website', name: 'website', tabIndex: -1, autocomplete: 'off' })),
      err, el('div', { className: 'bk-row' }, send, el('button', { type: 'button', className: 'bk-text', onclick: () => { keep(); pick(); } }, 'Pick another time')),
      el('p', { className: 'bk-fine' }, 'We use this only to set up your call. Read our ', el('a', { href: '/privacy.html', target: '_blank', rel: 'noopener' }, 'privacy page'), '.'));
    const keep = () => { typed = Object.fromEntries(new FormData(f)); };
    const wrong = (name, text) => { err.textContent = text; const i = f.elements[name]; if (i) { i.setAttribute('aria-invalid', 'true'); i.focus(); } };
    f.addEventListener('input', e => { e.target.removeAttribute('aria-invalid'); err.textContent = ''; });
    f.addEventListener('submit', async e => {
      e.preventDefault();
      if (send.disabled) return;
      keep(); err.textContent = '';
      if (!typed.name.trim()) return wrong('name', 'Please add your name.');
      if (!/^\S+@\S+\.\S{2,}$/.test(typed.email.trim())) return wrong('email', 'Please check your email address.');
      if (!typed.need) return wrong('need', 'Please choose what you need help with.');
      if (!typed.topic.trim()) return wrong('topic', 'Please tell us what you would like to talk about.');
      send.disabled = true; send.textContent = 'Booking your call';
      let r;
      try { r = await ask({ action: 'book', start: s, ...typed, answers: [typed.answer0, typed.answer1] }); }
      catch (x) { r = { message: 'We could not tell if your booking went through. Please check your email for a confirmation before you try again.' }; }
      if (r.ok) { typed = {}; count('call_booked'); return done('Your call is booked', r); }
      if (r.code === 'taken') { notice = r.message; return refresh(s); }
      send.disabled = false; send.textContent = 'Book this call'; wrong(r.code, r.message);
    });
    show(el('h2', {}, 'Your details'), chosen(s), f);
  }

  async function refresh(gone) {
    slots = slots.filter(x => x !== gone); forget();
    try { slots = (await askTimes()).slots.filter(x => x !== gone); } catch (e) {}
    pick();
  }

  function done(title, r) {
    forget();
    if (r.link) change = null;
    show(el('h2', {}, title), chosen(r.start),
      el('p', { style: 'margin-top:20px' }, r.mailed === false ? 'We could not send your confirmation email, so please save the video link below.' : 'We sent the details to your email, with a calendar file and a link to change or cancel. If you don\'t see it in a few minutes, check your spam folder.'),
      el('div', { className: 'bk-row' }, r.video && el('a', { className: 'bk-text', href: r.video, target: '_blank', rel: 'noopener' }, 'Your video link'), r.link && el('a', { className: 'bk-text', href: r.link.replace(/^[^#]*/, ''), onclick: e => { e.preventDefault(); const h = e.currentTarget.hash; if (!popup) history.replaceState(null, '', h); start(h); } }, 'Change or cancel')));
  }

  // ---- Change or cancel, from the private link in the email ----
  async function open(id, token) {
    wait('Looking for your call.');
    try {
      const r = await ask({ action: 'find', id, token });
      if (!r.ok) return missing(r.message);
      change = { id, token, start: r.start, video: r.video }; manage();
    } catch (e) { missing('We could not load your call. Please try again in a few minutes.'); }
  }
  const missing = text => { change = null; show(el('h2', {}, 'Your call'), el('p', {}, text), el('div', { className: 'bk-row' }, el('button', { type: 'button', className: 'sx-btn', onclick: fresh }, 'Book a call'))); };
  const fresh = () => { change = null; if (!popup) history.replaceState(null, '', location.pathname + location.search); load(); };

  function manage() {
    show(el('h2', {}, 'Your call'), chosen(change.start),
      el('div', { className: 'bk-row' }, el('button', { type: 'button', className: 'sx-btn', onclick: load }, 'Pick a new time'), change.video && el('a', { className: 'bk-text', href: change.video, target: '_blank', rel: 'noopener' }, 'Your video link'), el('button', { type: 'button', className: 'bk-text', onclick: confirmCancel }, 'Cancel this call')));
  }
  function sure(title, start, yes, back, act) {
    const err = el('p', { className: 'bk-err', role: 'alert' }), go = el('button', { type: 'button', className: 'sx-btn' }, yes);
    go.addEventListener('click', async () => {
      go.disabled = true; err.textContent = '';
      try { const r = await act(); if (r && !r.ok) { go.disabled = false; err.textContent = r.message; } }
      catch (e) { go.disabled = false; err.textContent = 'That did not go through. Please try again.'; }
    });
    show(el('h2', {}, title), chosen(start), err, el('div', { className: 'bk-row' }, go, el('button', { type: 'button', className: 'bk-text', onclick: back[1] }, back[0])));
  }
  const confirmMove = s => sure('Move your call to this time?', s, 'Yes, move it', ['Pick another time', () => pick()], async () => {
    const r = await ask({ action: 'move', id: change.id, token: change.token, start: s });
    if (r.code === 'taken') { notice = r.message; await refresh(s); return; }
    if (r.ok) done('Your call has a new time', r);
    return r;
  });
  const confirmCancel = () => sure('Cancel this call?', change.start, 'Yes, cancel it', ['Keep my call', manage], async () => {
    const r = await ask({ action: 'cancel', id: change.id, token: change.token });
    if (r.ok) forget(), missing('Your call is canceled. You can book another one any time.');
    return r;
  });

  function start(hash) {
    const m = (hash || '').match(/^#change=([\w]+)\.([a-f0-9]+)$/);
    m ? open(m[1], m[2]) : load();
  }
  start(popup ? '' : location.hash);
  if (!popup) addEventListener('hashchange', () => { if (/^#change=/.test(location.hash)) start(location.hash); });
  // The panel calls this when it opens again: fresh times on the calendar, but a half-filled form stays as it was
  return () => { if (picking) load(); };
};
if (document.getElementById('book')) startBooking(document.getElementById('book'));
}
