(() => {
  const directory = document.querySelector('.pro-register');
  if (!directory) return;
  const form = directory.querySelector('form');
  const search = form.querySelector('input');
  const subject = form.querySelector('select');
  const more = directory.querySelector('.pro-more');
  const status = directory.querySelector('[role="status"]');
  const rows = [...directory.querySelectorAll('li[data-category]')];
  const pageSize = 10;
  let limit = pageSize;
  function render() {
    const terms = search.value.trim().toLowerCase().split(/\s+/);
    let total = 0;
    for (const row of rows) {
      const text = row.textContent.toLowerCase();
      const match = (!subject.value || row.dataset.category === subject.value) && terms.every(term => text.includes(term));
      if (match) total += 1;
      row.hidden = !match || total > limit;
    }
    more.hidden = total <= limit;
    status.textContent = total ? `Showing ${Math.min(total, limit)} of ${total} records` : 'No matching credentials. Try another name or subject.';
  }
  function filter() { limit = pageSize; render(); }
  search.addEventListener('input', filter);
  subject.addEventListener('change', filter);
  form.addEventListener('submit', event => event.preventDefault());
  more.addEventListener('click', () => {
    const shown = rows.filter(row => !row.hidden).length;
    limit += pageSize;
    render();
    const firstNew = rows.filter(row => !row.hidden)[shown];
    if (firstNew) {
      const target = firstNew.querySelector('a') || firstNew;
      if (target === firstNew) target.tabIndex = -1;
      target.focus();
    }
  });
  form.hidden = false;
  render();
})();
