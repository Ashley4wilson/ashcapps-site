// Shows a dated offer only between its start and end times. The code itself stops working in Stripe on the same date.
document.querySelectorAll('.s-offer[data-from]').forEach(o => {
  const now = Date.now();
  o.hidden = !(now >= Date.parse(o.dataset.from) && now < Date.parse(o.dataset.until));
});
