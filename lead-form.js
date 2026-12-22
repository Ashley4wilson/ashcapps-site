// Sends the lead form on the service pages to the same Google Form as the homepage contact form.
// Each page's form carries the Google Form address and question numbers, so it also works without this script.
document.querySelectorAll('.lead-form').forEach(form => {
  const button = form.querySelector('button'), status = form.querySelector('.lead-status');
  form.addEventListener('submit', async e => {
    e.preventDefault();
    if (button.disabled) return;
    button.disabled = true; button.textContent = 'Sending...'; status.textContent = '';
    try {
      await fetch(form.action, { method: 'POST', mode: 'no-cors', body: new URLSearchParams(new FormData(form)) });
      form.innerHTML = '<p class="lead-done" role="status" tabindex="-1">Thank you. Your message is on its way.<small>Expect a reply within one business day.</small></p>';
      form.firstChild.focus();
    } catch (err) {
      button.disabled = false; button.textContent = 'Send message';
      status.textContent = 'Your message did not send. Check your connection and try again.';
    }
  });
});
