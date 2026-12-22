// Shop page: open product previews in place. Without this script the links open the image itself.
(() => {
  const links = document.querySelectorAll('.gx-peek a');
  if (!links.length || !window.HTMLDialogElement) return;
  const box = document.createElement('dialog');
  box.className = 'gx-view';
  const close = document.createElement('button');
  close.type = 'button'; close.setAttribute('aria-label', 'Close preview'); close.textContent = '\u00d7';
  const img = document.createElement('img');
  box.append(img, close);
  document.body.append(box);
  links.forEach(a => a.addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    img.src = a.href; img.alt = a.querySelector('img').alt;
    box.setAttribute('aria-label', img.alt);
    box.showModal();
  }));
  close.addEventListener('click', () => box.close());
  box.addEventListener('click', e => { if (e.target === box) box.close(); });
})();
