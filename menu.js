// Site menu: a topic button opens its panel, and only one is open at a time.
(() => {
  const bar = document.getElementById('topbar');
  const group = (root, after) => {
    if (!root) return () => {};
    const buttons = [...root.querySelectorAll('button[aria-controls]')];
    const show = (b, on) => {
      b.setAttribute('aria-expanded', on);
      document.getElementById(b.getAttribute('aria-controls')).hidden = !on;
    };
    const set = open => { buttons.forEach(b => show(b, b === open)); after(!!open); };
    buttons.forEach(b => b.addEventListener('click', () => set(b.getAttribute('aria-expanded') === 'true' ? null : b)));
    return set;
  };
  const top = document.querySelector('.mm');
  const setTop = group(top, open => bar.classList.toggle('mm-open', open));
  group(document.querySelector('.mp'), () => {});
  if (!top) return;
  const current = () => top.querySelector('button[aria-expanded="true"]');
  // Close it by pressing Escape, clicking elsewhere, following a link or tabbing past it
  addEventListener('keydown', e => { const b = current(); if (e.key === 'Escape' && b) { setTop(null); b.focus(); } });
  document.addEventListener('click', e => { if (current() && !top.contains(e.target)) setTop(null); });
  top.addEventListener('click', e => { if (e.target.closest('a')) setTop(null); });
  top.addEventListener('focusout', e => { if (e.relatedTarget && !top.contains(e.relatedTarget)) setTop(null); });
  matchMedia('(max-width: 699px)').addEventListener('change', () => setTop(null));
})();
// Keep the copyright year current
document.querySelectorAll('[data-year]').forEach(y => { y.textContent = Math.max(new Date().getFullYear(), +y.textContent); });
// The floating "Book a free call" button steps aside while someone types
document.addEventListener('focusin', e => document.body.classList.toggle('typing', e.target.matches('input:not([type=radio]):not([type=checkbox]), textarea, select')));
document.addEventListener('focusout', () => document.body.classList.remove('typing'));
// "Book a free call" opens in a pop-up, see booking-popup.js
{ const s = document.createElement('script'); s.src = new URL('booking-popup.js', document.currentScript.src); document.head.append(s); }
// The shopping cart, see cart.js. Only where something can be bought, or when the cart already holds something.
{ let has; try { has = localStorage.getItem('ac_cart'); } catch {}
  if (has || document.querySelector('main a[href*="buy.stripe.com"]')) { const s = document.createElement('script'); s.src = new URL('cart.js', document.currentScript.src); document.head.append(s); } }
