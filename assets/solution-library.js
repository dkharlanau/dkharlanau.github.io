(() => {
  const library = document.querySelector('.solution-library');
  const views = library.querySelector('.solution-library__views');
  const tools = library.querySelector('.solution-library__tools');
  const tracks = library.querySelector('.solution-library__tracks');
  const groups = ['track', 'topic'];
  const search = tools.querySelector('input');
  const area = tools.querySelector('select[name=area]');
  const size = tools.querySelector('select[name=size]');
  const scale = [...size.options].map(option => option.value);
  const key = library.querySelector('.study-size-key');
  const sort = tools.querySelector('select[name=sort]');
  const grid = library.querySelector('.solution-library__grid');
  const paths = library.querySelector('#reading-paths');
  const research = library.querySelector('#market-signals');
  const saved = library.querySelector('.solution-library__saved');
  const empty = library.querySelector('.solution-library__empty');
  const status = library.querySelector('[role=status]');
  const entries = [...grid.children].map(card => ({
    card, terms: [card.dataset.domain, card.querySelector('h3').textContent,
      card.querySelector('p').textContent, card.querySelector('small').textContent,
      card.dataset.search].join(' ').toLowerCase()
  }));
  const params = new URLSearchParams(location.search);
  const sections = { paths, research };
  const linkedSection = Object.keys(sections).find(key => location.hash === '#' + sections[key].id);
  let view = linkedSection || params.get('view');
  if (!['paths', 'research', 'saved'].includes(view)) view = 'studies';
  search.value = params.get('q') || '';
  if (['low', 'high'].includes(params.get('sort'))) sort.value = params.get('sort');
  if ([...area.options].some(option => option.value === params.get('area'))) area.value = params.get('area');
  const selected = {};
  for (const key of groups) {
    const options = [...tracks.querySelectorAll('[data-' + key + ']')];
    selected[key] = options.some(button => button.dataset[key] === params.get(key)) ? params.get(key) : '';
    options.forEach(button => button.addEventListener('click', () => {
      selected[key] = button.dataset[key];
      update();
    }));
  }

  if (scale.includes(params.get('size'))) size.value = params.get('size');

  function update() {
    const section = sections[view];
    const showingSaved = view === 'saved';
    for (const button of views.querySelectorAll('button')) {
      button.setAttribute('aria-pressed', button.dataset.view === view);
    }
    views.hidden = false;
    tools.hidden = tracks.hidden = !!section;
    key.hidden = section === paths;
    grid.hidden = !!section;
    for (const panel of Object.values(sections)) panel.hidden = panel !== section;
    saved.hidden = !showingSaved;
    for (const button of tracks.querySelectorAll('button')) {
      const key = groups.find(name => name in button.dataset);
      button.setAttribute('aria-pressed', button.dataset[key] === selected[key]);
    }
    const words = search.value.trim().toLowerCase().split(/\s+/);
    const ordered = entries.slice();
    if (sort.value !== 'index') {
      const direction = sort.value === 'low' ? 1 : -1;
      ordered.sort((a, b) => direction * (scale.indexOf(a.card.dataset.size) - scale.indexOf(b.card.dataset.size)));
    }
    let count = 0;
    let savedCount = 0;
    ordered.forEach(({ card, terms }, i) => {
      const isSaved = card.querySelector('[data-save]').getAttribute('aria-pressed') === 'true';
      if (isSaved) savedCount++;
      card.hidden = (showingSaved && !isSaved)
        || (selected.track && selected.track !== card.dataset.platform)
        || (selected.topic && selected.topic !== card.dataset.focus)
        || (area.value && area.value !== card.dataset.domain)
        || (size.value && size.value !== card.dataset.size)
        || !words.every(word => terms.includes(word));
      if (!card.hidden) count++;
      if (grid.children[i] !== card) grid.insertBefore(card, grid.children[i]);
    });
    const firstSave = showingSaved && !savedCount;
    empty.hidden = !!section || count > 0;
    empty.querySelector('span').textContent = firstSave
      ? 'Use Save on a case to build your reading list.' : 'No studies match these filters.';
    empty.querySelector('button').textContent = firstSave ? 'Browse all studies' : 'Clear filters';
    status.textContent = section ? section.querySelectorAll('article').length + (section === paths ? ' pairs' : ' sources')
      : count + (count === 1 ? ' study' : ' studies');

    const url = new URL(location.href);
    for (const [key, value] of [['view', view === 'studies' ? '' : view], ['area', area.value],
      ...Object.entries(selected),
      ['size', size.value], ['q', search.value], ['sort', sort.selectedIndex ? sort.value : '']]) {
      if (value) url.searchParams.set(key, value);
      else url.searchParams.delete(key);
    }
    if (linkedSection && view !== linkedSection && url.hash === '#' + sections[linkedSection].id) url.hash = 'proposals';
    if (url.href !== location.href) history.replaceState(history.state, '', url);
  }

  views.addEventListener('click', event => {
    const button = event.target.closest('[data-view]');
    if (!button) return;
    view = button.dataset.view;
    update();
  });
  search.addEventListener('input', update);
  area.addEventListener('change', update);
  size.addEventListener('change', update);
  sort.addEventListener('change', update);
  empty.querySelector('button').addEventListener('click', () => {
    if (view === 'saved' && !library.querySelector('[data-save][aria-pressed=true]')) view = 'studies';
    search.value = '';
    area.value = '';
    for (const group of groups) selected[group] = '';
    size.value = '';
    sort.selectedIndex = 0;
    update();
    search.focus();
  });
  document.addEventListener('study-saves-changed', () => {
    if (view !== 'saved') return;
    const active = document.activeElement;
    update();
    if (active.closest('[data-save]') && active.closest('article').hidden) {
      (grid.querySelector('article:not([hidden]) [data-save]') || empty.querySelector('button')).focus();
    }
  });
  update();
})();
