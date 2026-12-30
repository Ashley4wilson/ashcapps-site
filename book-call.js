// Opens booking in a panel at the side when someone presses a link to /call, so they stay on the page they were reading.
// tools/build-menu.js puts a few lines in the top of each page that load this file and remember a press made before it arrives.
// Without it, in an old browser, or with "open in new tab", the link goes to the booking page.
(() => {
  const PAGE = '/call', BASE = document.currentScript.src;
  if (!window.HTMLDialogElement ) return;
  const linkFrom = t => t.closest && t.closest(`a[href="${PAGE}"]`);

  // The booking files load once
  let files;
  const load = () => files = files || Promise.all([
    new Promise((ok, no) => { const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = new URL('booking.css?v=3', BASE); l.onload = ok; l.onerror = no; document.head.append(l); }),
    new Promise((ok, no) => { const s = document.createElement('script'); s.src = new URL('booking.js?v=3', BASE); s.onload = ok; s.onerror = no; document.head.append(s); })
  ]);
  for (const e of ['pointerover', 'touchstart', 'focusin']) document.addEventListener(e, x => { if (linkFrom(x.target)) load().catch(() => {}); }, { passive: true });

  let pop, again, opener;
  function build() {
    pop = document.createElement('dialog');
    pop.className = 'bk-pop'; pop.setAttribute('aria-labelledby', 'bkTitle');
    pop.innerHTML = '<div class="bk-bar"><p class="bk-title" id="bkTitle">Book a free 15-minute call</p><button type="button" class="bk-x" aria-label="Close"><svg width="20" height="20" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 3l14 14M17 3L3 17" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button></div><div class="bk"></div>';
    document.body.append(pop);
    pop.querySelector('.bk-x').addEventListener('click', () => pop.close());
    // A press on the page beside the panel closes it. What was typed is still there if they open it again.
    let outside = false;
    pop.addEventListener('pointerdown', e => { outside = e.target === pop; });
    pop.addEventListener('click', e => { if (outside && e.target === pop) pop.close(); });
    pop.addEventListener('close', () => {
      document.documentElement.classList.remove('bk-lock'); document.body.style.paddingRight = '';
      if (history.state && history.state.booking) history.back();
      const back = opener && opener.offsetParent && !opener.closest('[inert]') ? opener : document.querySelector('.sx-mb, .menu-btn');
      if (back) back.focus({ preventScroll: true });
    });
    // The Back button on a phone closes the window, not the page
    addEventListener('popstate', () => { if (pop.open) pop.close(); });
  }
  function open() {
    if (!pop) build();
    if (pop.open) return;
    pop.showModal();
    document.body.style.paddingRight = innerWidth - document.documentElement.clientWidth + 'px';   // Keeps the page from jumping when its scroll bar goes away
    document.documentElement.classList.add('bk-lock');
    history.pushState({ booking: true }, '');
    if (again) again(); else again = startBooking(pop.querySelector('.bk'), pop);
  }
  document.addEventListener('click', e => {
    const a = linkFrom(e.target);
    if (!a || e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault(); bookCall(a);
  });
  window.bookCall = a => { opener = a; load().then(open).catch(() => { location.href = PAGE; }); };
  if (window.bookSoon) bookCall(window.bookSoon);

  // Once the page has loaded, get the booking files and the open times ready, so the panel fills right away
  const ready = () => {
    document.querySelectorAll(`a[href="${PAGE}"]`).forEach(a => a.setAttribute('aria-haspopup', 'dialog'));
    if (!(navigator.connection && navigator.connection.saveData)) load().then(() => bookingTimes()).catch(() => {});
  };
  document.readyState === 'complete' ? ready() : addEventListener('load', ready);
})();
