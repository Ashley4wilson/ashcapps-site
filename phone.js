// Phones only: long lists start short and long sections open with a tap.
// On a computer, or if this file fails to load, everything simply shows in full.
(() => {
  const small = matchMedia('(max-width: 699px)');
  if (!small.matches) return;
  const $ = s => [...document.querySelectorAll(s)], undo = [];

  // The floating "Book a free call" button steps aside when a Buy button or a form box is behind it
  const call = document.querySelector('#fab, #sxFab');
  if (call) {
    const under = new Set();
    const io = new IntersectionObserver(es => {
      es.forEach(e => under[e.isIntersecting ? 'add' : 'delete'](e.target));
      call.classList.toggle('pf-aside', under.size > 0);
    }, { rootMargin: '-86% 0px 0px -45%' });
    $('main a[href*="buy.stripe.com"], main input, main select, main textarea, main form button').forEach(x => io.observe(x));
  }

  // Hide everything after the first few, behind a button
  const more = (sel, keep, label) => {
    const rest = $(sel).slice(keep);
    if (rest.length < 2) return;
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'pm-b'; b.textContent = label(rest.length);
    const show = () => { rest.forEach(x => x.classList.remove('pm-off')); b.remove(); };
    rest.forEach(x => x.classList.add('pm-off'));
    rest[0].parentElement.after(b);
    b.addEventListener('click', () => { show(); rest[0].tabIndex = -1; rest[0].focus({ preventScroll: true }); });
    undo.push(show);
  };
  more('#work .quotes > figure', 3, n => `Show ${n} more quotes`);
  more('#founder .press-groups > *', 1, () => 'Show more press');

  // Close a section under its heading. The words stay findable with the browser's "find on page".
  const folds = [];
  const fold = (head, nodes, open) => {
    const box = document.createElement('div'), b = document.createElement('button'), label = document.createElement('i');
    box.className = 'pf'; box.id = 'pf-' + (folds.length + 1);
    nodes[0].before(box); box.append(...nodes);
    b.type = 'button'; b.className = 'pf-b'; b.setAttribute('aria-controls', box.id);
    label.append(...head.childNodes); b.append(label); head.append(b); head.classList.add('pf-h');
    const f = { head, box, set(on) { b.setAttribute('aria-expanded', on); if (on) box.removeAttribute('hidden'); else box.setAttribute('hidden', 'until-found'); } };
    b.addEventListener('click', () => f.set(b.getAttribute('aria-expanded') !== 'true'));
    box.addEventListener('beforematch', () => f.set(true));
    f.set(open); folds.push(f);
  };
  const until = (head, stop) => { const out = []; for (let n = head.nextElementSibling; n && !n.matches(stop); n = n.nextElementSibling) out.push(n); return out; };

  $('.brief > h2').forEach((h, i) => { const body = until(h, 'h2'); if (body.length) fold(h, body, i === 0); });
  $('.art > h3.cat').forEach(h => { const body = until(h, 'h2, h3'); if (body.length) fold(h, body, false); });
  $('#services .serve > h3').forEach(h => fold(h, until(h, 'h3'), false));
  $('.ct .t').forEach(t => fold(t.querySelector('h2'), [...t.children].filter(c => !c.matches('.th')), false));
  if (!folds.length && !undo.length) return;
  if (folds.length) document.documentElement.classList.add('pf-on');

  // A search in the Civic Toolkit opens every topic that matches, and clearing it closes them again
  const cols = document.querySelector('.ct .cols');
  if (cols) {
    let was = cols.classList.contains('hit');
    if (was) folds.forEach(f => f.set(true));
    new MutationObserver(() => { const hit = cols.classList.contains('hit'); if (hit !== was) { was = hit; folds.forEach(f => f.set(hit)); } }).observe(cols, { attributes: true, attributeFilter: ['class'] });
  }

  // A link to a spot inside a closed section opens that section first
  const goTo = hash => {
    let el; try { el = hash.length > 1 && document.getElementById(decodeURIComponent(hash.slice(1))); } catch {}
    const f = el && folds.find(x => x.box.contains(el) || x.head === el || (el.contains(x.head) && el.matches('.t')));
    if (f) f.set(true);
    return f && el;
  };
  document.addEventListener('click', e => { const a = e.target.closest('a[href^="#"]'); if (a) goTo(a.hash); }, true);
  addEventListener('hashchange', () => { const el = goTo(location.hash); if (el) el.scrollIntoView(); });
  const first = goTo(location.hash);
  if (first && !cols) {
    let moved = false;
    ['touchstart', 'wheel', 'keydown'].forEach(ev => addEventListener(ev, () => { moved = true; }, { once: true, passive: true }));
    // The browser may still be gliding to where the section used to be, so line it up more than once
    const root = document.documentElement; root.style.scrollBehavior = 'auto';
    const line = () => { if (!moved) first.scrollIntoView(); };
    addEventListener('load', () => document.fonts.ready.then(() => { line(); setTimeout(line, 300); setTimeout(() => { line(); root.style.scrollBehavior = ''; }, 900); }));
  }

  // Turned sideways or printed: show everything
  const all = () => { folds.forEach(f => f.set(true)); undo.forEach(u => u()); };
  small.addEventListener('change', () => { if (!small.matches) { all(); document.documentElement.classList.remove('pf-on'); } });
  addEventListener('beforeprint', all);
})();
