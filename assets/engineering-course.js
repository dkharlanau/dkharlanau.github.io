// The static page has the first observation and a link to the full comparison.
(() => {
  const replay = document.querySelector('.ae-replay');
  if (replay) {
    const times = replay.querySelector('fieldset');
    const draw = () => {
      const selected = times.querySelector('input:checked').value;
      for (const frame of replay.querySelectorAll('[data-moment]')) {
        frame.hidden = frame.dataset.moment !== selected;
        if (!frame.hidden) replay.dataset.quality = frame.dataset.result;
      }
    };
    times.addEventListener('change', draw);
    draw();
    times.hidden = false;
  }
  for (const nav of document.querySelectorAll('.ae-contents')) {
    const panel = nav.querySelector('details');
    const narrow = window.matchMedia('(max-width: 57.5rem)');
    const adapt = () => { panel.open = !narrow.matches; };
    adapt();
    narrow.addEventListener('change', adapt);
    panel.addEventListener('click', event => {
      if (narrow.matches && event.target.closest('a')) panel.open = false;
    });
    panel.addEventListener('keydown', event => {
      if (event.key === 'Escape' && panel.open) {
        panel.open = false;
        panel.querySelector('summary').focus();
      }
    });
  }
})();

// Mirror experiments.py for the two approved English passages in this exercise.
for (const desk of document.querySelectorAll('.ae-search')) {
  const query = desk.querySelector('input');
  const slots = desk.querySelector('select');
  const words = text => new Set(text.toLowerCase().match(/[a-z0-9]+/g) || []);
  const rows = Array.from(desk.querySelectorAll('li'), row => ({
    id: row.querySelector('strong').textContent,
    terms: words(row.querySelector('span').textContent),
    detail: row.querySelector('small')
  }));
  const update = () => {
    const terms = words(query.value);
    const ranked = rows.map(row => ({...row, hits: [...row.terms].filter(term => terms.has(term))}))
      .sort((a, b) => b.hits.length - a.hits.length);
    const kept = ranked.filter(row => row.hits.length).slice(0, Number(slots.value));
    for (const row of ranked) {
      const result = kept.includes(row) ? 'Included' : row.hits.length ? 'No space' : 'No match';
      row.detail.textContent = result + ' · ' + row.hits.length + (row.hits.length ? ' (' + row.hits.join(', ') + ')' : '');
    }
    const missing = {Q2a: 'Who must act?', Q2b: 'What happens to the count?'};
    desk.querySelector('[role=status]').textContent = kept.length === 2
      ? 'Q2a + Q2b reached the writer. Draft one sentence covering both instructions.'
      : kept.length ? kept[0].id + ' reached the writer. Still unanswered — ' + missing[kept[0].id]
        : 'No evidence reached the writer. Leave both questions open.';
  };
  query.addEventListener('input', update);
  slots.addEventListener('change', update);
  desk.querySelector('button').addEventListener('click', () => {
    query.value = query.defaultValue;
    slots.selectedIndex = 0;
    update();
    query.focus();
  });
  update();
  desk.hidden = false;
}
