// Shopping cart: adds "Add to cart" next to each Buy button, and a cart button at the top of the page.
// Without this file, the Buy buttons still go straight to checkout. Loaded by menu.js.
// One item goes to its own Stripe page. Two or more go to one Stripe checkout made by the Product delivery script.
// A new product or price has to change in three places: here, in the Product delivery script, and in Stripe.
(() => {
  const API = 'https://script.google.com/macros/s/AKfycbyQI0uHzg5tDUhaJiGfTiQcaPnhdqIlKPWGWixTa_W6_tEXkIGFGlVvywJYCEKl7JKL/exec';
  const KEEP = 14 * 864e5;          // Forget a cart nobody has touched for two weeks
  const BASE = document.currentScript.src, at = f => new URL(f, BASE).href;
  const ITEMS = {                   // key: [name, price, code in the Stripe link, small picture]
    grants: ['Grant writing course', 97, '8x2fZh7PMcWzbXodPw4AU0C', 'grant-writing-course'],
    fundraising: ['Fundraising and PR course', 97, 'bJedR9eea6yb7H8dPw4AU0F', 'fundraising-course'],
    launchpad: ["The Grant Writer's Launchpad", 37, '5kQ3cv8TQ6yb4uW12K4AU0y', 'grant-writers-launchpad'],
    tracker: ['Grant and Donor Tracker Kit', 17, '8x214n2vs4q3aTk8vc4AU0G', 'grant-donor-tracker-kit'],
    events: ['Fundraising Event and Marketing Kit', 27, 'cNifZh7PM8Gj1iK8vc4AU0H', 'fundraising-event-marketing-kit'],
    nonprofit: ['Start a Nonprofit Tracker', 27, 'aFacN5fie09Ne5w5j04AU0I', 'start-a-nonprofit-tracker'],
    checklist: ['Form 1023-EZ Line-by-Line Checklist', 27, 'fZu28r4DA6yb3qSfXE4AU0A', 'form-1023-ez-checklist'],
    toolkit: ["The Nonprofit Operator's Toolkit", 67, '8x25kD5HEbSvaTk7r84AU0x', 'nonprofit-operators-toolkit'],
    bundle: ['Both ebooks: the Launchpad and the Toolkit', 89, '14A9AT1ro8Gjd1s7r84AU0B', 'launchpad-toolkit-bundle']
  };
  if (!window.HTMLDialogElement) return;

  // ---- What is in the cart ----
  let mine = [];
  const read = () => {
    try {
      const c = JSON.parse(localStorage.getItem('ac_cart')) || {};
      mine = Date.now() - c.at < KEEP ? c.items.filter((k, i, a) => Object.hasOwn(ITEMS, k) && a.indexOf(k) === i) : [];
    } catch { mine = []; }
  };
  const save = () => {
    try { mine.length ? localStorage.setItem('ac_cart', JSON.stringify({ at: Date.now(), items: mine })) : localStorage.removeItem('ac_cart'); } catch {}
    draw();
  };
  // Never charge twice for the same ebook, and give the bundle price when both ebooks are in the cart. The script checks this again.
  const tidy = picked => {
    const has = new Set(picked), notes = [];
    if (has.has('launchpad') && has.has('toolkit') && !has.has('bundle')) {
      has.add('bundle');
      if (!has.has('grants')) notes.push('You picked both ebooks, so you get the $89 bundle price and save $15.');
    }
    if (has.has('bundle')) { has.delete('launchpad'); has.delete('toolkit'); }
    if (has.has('grants') && (has.has('launchpad') || has.has('bundle'))) {
      if (has.delete('bundle')) has.add('toolkit');
      has.delete('launchpad');
      notes.push("The grant writing course includes The Grant Writer's Launchpad, so you don't pay for it twice.");
    }
    return { keys: Object.keys(ITEMS).filter(k => has.has(k)), notes };
  };
  const covers = { bundle: ['launchpad', 'toolkit', 'bundle'], toolkit: ['toolkit', 'bundle'], grants: ['grants', 'launchpad'] };
  const link = k => 'https://buy.stripe.com/' + ITEMS[k][2] + '?client_reference_id=cart';
  const count = (name, keys) => {
    if (typeof gtag === 'function') gtag('event', name, { currency: 'USD', value: keys.reduce((t, k) => t + ITEMS[k][1], 0), items: keys.map(k => ({ item_id: k, item_name: ITEMS[k][0], price: ITEMS[k][1] })) });
  };

  // ---- Pieces on the page ----
  const el = (tag, props, ...kids) => { const n = Object.assign(document.createElement(tag), props); n.append(...kids); return n; };
  const css = el('link', { rel: 'stylesheet', href: at('cart.css') });
  const said = el('p', { className: 'c-said' }); said.setAttribute('role', 'status');

  const adds = [];
  function addButton(k) {
    const b = el('button', { type: 'button', className: 'c-add' });
    b.addEventListener('click', () => {
      if (mine.includes(k)) return open(b);
      mine.push(k); save(); count('add_to_cart', [k]);
      const n = tidy(mine).keys.length;
      said.textContent = ITEMS[k][0] + ' added. ' + n + (n === 1 ? ' item' : ' items') + ' in your cart.';
    });
    adds.push([b, k]);
    return b;
  }
  function place() {
    const key = a => Object.keys(ITEMS).find(k => a.href.includes('/' + ITEMS[k][2]));
    document.querySelectorAll('main a[href*="buy.stripe.com"]').forEach(a => {
      const k = key(a);
      if (!k) return;
      if (a.matches('.gx-card')) {
        // The whole card is a link, and a button can't sit inside a link, so the card becomes a box that holds both
        const card = el('div', { className: a.className + ' c-card' });
        a.className = 'c-hit'; a.replaceWith(card); card.append(a, addButton(k));
      } else if (a.matches('.s-pick a')) {
        const two = el('div', { className: 'c-two' });
        a.replaceWith(two); two.append(a, addButton(k));
      } else if (a.matches('.s-buy, .sx-btn')) {
        const two = el('div', { className: 'c-pair' });
        a.replaceWith(two); two.append(a, addButton(k));
      }
    });
  }

  const num = el('b'), top = el('button', { type: 'button', className: 'c-top', hidden: true });
  top.innerHTML = '<svg width="24" height="24" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 4h2.8l2.3 11h10.6l2.1-8H6"/><circle cx="9" cy="19.2" r="1.3"/><circle cx="17" cy="19.2" r="1.3"/></svg>';
  top.append(num);
  top.addEventListener('click', () => open(top));

  // ---- The cart itself ----
  const box = el('dialog', { className: 'c-box' }); box.setAttribute('aria-labelledby', 'cTitle');
  const title = el('h2', { id: 'cTitle', tabIndex: -1 }, 'Your cart'), shut = el('button', { type: 'button', className: 'c-x' });
  shut.setAttribute('aria-label', 'Close cart');
  shut.innerHTML = '<svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 3l14 14M17 3L3 17" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>';
  const list = el('ul'), notes = el('div', { className: 'c-notes' }), sum = el('p', { className: 'c-sum' });
  const pay = el('button', { type: 'button', className: 'c-pay' }), oops = el('div', { className: 'c-oops' }); oops.setAttribute('role', 'alert');
  const fine = el('p', { className: 'c-fine' }, 'Have a code? Enter it on the next page. You pay through Stripe and everything arrives by email within a few minutes. No refunds on digital products.');
  const keep = el('button', { type: 'button', className: 'c-keep' }, 'Keep shopping');
  const foot = el('div', { className: 'c-foot' }, sum, pay, oops, fine);
  box.append(el('div', { className: 'c-head' }, title, shut), list, notes, foot, keep);
  let from, outside = false;
  function open(b) { from = b; oops.replaceChildren(); draw(); if (!box.open) box.showModal(); title.focus(); document.documentElement.classList.add('c-lock'); }
  shut.addEventListener('click', () => box.close());
  keep.addEventListener('click', () => box.close());
  box.addEventListener('pointerdown', e => { outside = e.target === box; });
  box.addEventListener('click', e => { if (outside && e.target === box) box.close(); });
  box.addEventListener('close', () => {
    document.documentElement.classList.remove('c-lock');
    const back = from && from.offsetParent ? from : document.querySelector('#topbar a');
    if (back) back.focus({ preventScroll: true });
  });

  function draw() {
    const { keys, notes: say } = tidy(mine);
    adds.forEach(([b, k]) => {
      const on = mine.includes(k);
      b.textContent = on ? 'In cart' : 'Add to cart';
      b.classList.toggle('on', on);
      b.setAttribute('aria-label', (on ? 'In cart, open your cart: ' : 'Add to cart: ') + ITEMS[k][0]);
    });
    top.hidden = !keys.length;
    num.textContent = keys.length;
    top.setAttribute('aria-label', 'Open your cart, ' + keys.length + (keys.length === 1 ? ' item' : ' items'));
    list.replaceChildren(...keys.map(k => {
      const [name, price, , pic] = ITEMS[k];
      const x = el('button', { type: 'button' }, 'Remove'); x.setAttribute('aria-label', 'Remove ' + name);
      x.addEventListener('click', () => {
        const drop = k === 'grants' ? ['grants'] : covers[k] || [k];
        const spot = keys.indexOf(k);
        mine = mine.filter(m => !drop.includes(m)); oops.replaceChildren(); save();
        said.textContent = name + ' removed.';
        const left = list.querySelectorAll('button');
        (left[Math.min(spot, left.length - 1)] || title).focus();
      });
      return el('li', {}, el('img', { src: at('img/shop/' + pic + '-thumb.jpg'), width: 64, height: 64, alt: '' }), el('div', {}, el('h3', {}, name), x), el('b', {}, '$' + price));
    }));
    notes.replaceChildren(...say.map(t => el('p', {}, t)));
    foot.hidden = !keys.length;
    title.textContent = keys.length ? 'Your cart' : 'Your cart is empty';
    sum.replaceChildren('Total ', el('b', {}, '$' + keys.reduce((t, k) => t + ITEMS[k][1], 0)));
    ready();
  }
  const ready = () => { pay.disabled = false; pay.textContent = 'Go to checkout'; };

  // ---- Checkout ----
  pay.addEventListener('click', async () => {
    const { keys } = tidy(mine);
    if (!keys.length) return;
    count('begin_checkout', keys);
    pay.disabled = true; pay.textContent = 'Opening checkout'; oops.replaceChildren();
    if (keys.length === 1) { location.href = link(keys[0]); return; }
    const stop = new AbortController(), t = setTimeout(() => stop.abort(), 25000);
    try {
      const r = await fetch(API, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ items: keys }), signal: stop.signal });
      const out = await r.json();
      if (!/^https:\/\/checkout\.stripe\.com\//.test(out.url)) throw 0;
      location.href = out.url;
    } catch {
      ready();
      oops.replaceChildren(el('p', {}, 'Checkout did not open. Please try again. You can also buy your items one at a time:'),
        el('ul', {}, ...keys.map(k => el('li', {}, el('a', { href: link(k) }, ITEMS[k][0])))));
    } finally { clearTimeout(t); }
  });

  // ---- Start ----
  css.onload = () => {
    read(); place();
    const bar = document.querySelector('#topbar .bar, #topbar .sx-bar'), menu = bar && bar.querySelector('.mm');
    if (menu) menu.after(top);
    document.body.append(box, said);
    draw();
    if (location.hash === '#cart' && mine.length) open(top);
  };
  document.head.append(css);
  addEventListener('storage', e => { if (e.key === 'ac_cart' || e.key === null) { read(); draw(); } });
  addEventListener('pageshow', e => { if (e.persisted) { read(); draw(); } });   // Back from checkout
})();
