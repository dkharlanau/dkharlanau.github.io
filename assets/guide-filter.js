// Enhance the server-rendered list in place. The search stays on this page.
for (const directory of document.querySelectorAll('.reviewed-directory')) {
  const controls = directory.querySelector('.reviewed-directory__filter');
  const input = controls.querySelector('input');
  const status = controls.querySelector('[role="status"]');
  const guides = Array.from(directory.querySelectorAll('li'), item => ({
    item, text: item.textContent.toLowerCase()
  }));
  if (!guides.length) continue;

  function filter() {
    const terms = input.value.toLowerCase().trim().split(/\s+/);
    let count = 0;
    for (const { item, text } of guides) {
      item.hidden = !terms.every(term => text.includes(term));
      if (!item.hidden) count++;
    }
    status.textContent = count ? count + ' of ' + guides.length + ' guides' : 'No matches. Try fewer words.';
  }

  controls.hidden = false;
  input.addEventListener('input', filter);
  window.addEventListener('pageshow', filter);
  filter();
}
