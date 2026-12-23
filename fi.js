// Fraunces draws the top of a large "f" into the dot of a following "i".
// In large Fraunces text only, use a sturdier optical size and add a hairline gap after any f that comes before an i.
(() => {
  const run = () => {
    for (const el of document.querySelectorAll('body *')) {
      const cs = getComputedStyle(el);
      if (!/Fraunces/.test(cs.fontFamily) || parseFloat(cs.fontSize) < 24) continue;
      if (cs.fontVariationSettings === 'normal') el.style.fontVariationSettings = "'opsz' 32";
      for (const node of [...el.childNodes]) {
        if (node.nodeType !== 3 || !/f(?=[iíï])/.test(node.nodeValue)) continue;
        const frag = document.createDocumentFragment();
        node.nodeValue.split(/(f(?=[iíï]))/).forEach(part => {
          if (part === 'f') { const s = document.createElement('span'); s.className = 'fi-gap'; s.textContent = 'f'; s.style.marginRight = '.05em'; frag.append(s); }
          else if (part) frag.append(part);
        });
        node.replaceWith(frag);
      }
    }
  };
  let t;
  const later = () => { clearTimeout(t); t = setTimeout(run, 120); };
  (document.fonts ? document.fonts.ready : Promise.resolve()).then(() => { run(); new MutationObserver(later).observe(document.body, { childList: true, subtree: true }); });
})();
