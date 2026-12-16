// Only an explicit Save writes a case identifier. No reading history or prices.
(() => {
  const key = 'dk.solution-architecture.saved.v1';
  const buttons = [...document.querySelectorAll('button[data-save]')];
  if (!buttons.length) return;

  const notice = document.createElement('p');
  notice.className = 'study-save-notice';
  notice.setAttribute('role', 'status');
  document.querySelector('#content').append(notice);
  let timer;
  function message(text) {
    notice.textContent = text;
    clearTimeout(timer);
    timer = setTimeout(() => { notice.textContent = ''; }, 3500);
  }

  let local = true;
  let saved = new Set();
  function read() {
    if (!local) return;
    try {
      const items = JSON.parse(localStorage.getItem(key) || '[]');
      saved = new Set(Array.isArray(items) ? items.filter(id => typeof id === 'string') : []);
    } catch {
      local = false;
    }
  }
  function sync() {
    read();
    for (const button of buttons) {
      const active = saved.has(button.dataset.save);
      button.setAttribute('aria-pressed', active);
      button.querySelector('span').textContent = active ? 'Saved' : 'Save';
      button.title = active ? 'Remove from saved studies' : 'Save in this browser';
      button.hidden = false;
    }
    document.querySelectorAll('[data-saved-count]').forEach(el => {
      const count = buttons.filter(button => saved.has(button.dataset.save)).length;
      el.textContent = count ? ' (' + count + ')' : '';
    });
    const info = document.querySelector('.solution-library__saved');
    if (info && !local) info.textContent = 'Browser storage is unavailable. Saved studies last only on this page.';
    document.dispatchEvent(new Event('study-saves-changed'));
  }

  for (const button of buttons) {
    button.addEventListener('click', () => {
      read();
      const id = button.dataset.save;
      const remove = saved.has(id);
      if (remove) saved.delete(id);
      else saved.add(id);
      if (local) {
        try {
          if (saved.size) localStorage.setItem(key, JSON.stringify([...saved]));
          else localStorage.removeItem(key);
        } catch {
          local = false;
        }
      }
      sync();
      message(!local ? 'Storage unavailable. Changes apply to this page only.'
        : remove ? 'Removed from saved studies.' : 'Saved in this browser.');
    });
  }
  window.addEventListener('storage', event => {
    if (event.key === key || event.key === null) sync();
  });
  window.addEventListener('pageshow', event => { if (event.persisted) sync(); });
  sync();
})();
