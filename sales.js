// Shows a dated offer only between its start and end times. The code itself stops working in Stripe on the same date.
document.querySelectorAll('.s-offer[data-from]').forEach(o => {
  const now = Date.now();
  o.hidden = !(now >= Date.parse(o.dataset.from) && now < Date.parse(o.dataset.until));
});
// Shop support email. The address is put together only when someone presses the button, so spam bots reading the page don't find it.
// Without this script, the link to the contact form stays.
document.querySelectorAll('.s-support').forEach(s => {
  const b = document.createElement('button');
  b.type = 'button'; b.textContent = 'Show our support email';
  b.addEventListener('click', () => {
    const at = ['support', ['ashcappsmedia', 'com'].join('.')].join(String.fromCharCode(64));
    const a = document.createElement('a');
    a.href = 'mail' + 'to:' + at; a.textContent = at;
    s.replaceChildren(a); a.focus();
  });
  s.replaceChildren(b);
});
