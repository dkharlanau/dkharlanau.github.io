// Enhance an existing worked example. Keep the article and its evidence intact.
(() => {
  const add = (parent, tag, name, text) => {
    const el = document.createElement(tag);
    el.className = 'study-comparison__' + name;
    if (text) el.textContent = text;
    parent.append(el);
    return el;
  };
  const number = text => /^\d{1,5}$/.test(text) ? Number(text) : NaN;
  const percent = fraction => (100 * fraction) + '%';

  function trace(plot, intro, cases) {
    const stages = intro.dataset.stages?.split('|') ?? [];
    if (stages.length < 2 || stages.some(s => !s.trim()) ||
        cases.some(c => !c.finding || (c.at !== '?' && !stages[number(c.at)]))) return;
    const path = add(plot, 'div', 'path');
    const rail = add(path, 'div', 'rail');
    const labels = stages.map(s => add(path, 'span', 'stage', s));
    const marker = add(rail, 'span', 'marker');
    path.style.setProperty('--stages', stages.length);
    return c => {
      const at = number(c.at);
      labels.forEach((label,i) => label.classList.toggle('is-current', i === at));
      marker.hidden = c.at === '?';
      marker.style.left = percent((at || 0) / (stages.length - 1));
      if (intro.previousElementSibling?.classList.contains('study-comparison-heading')) return c.finding;
      return (stages[at] ? stages[at] + '. ' : '') + c.finding;
    };
  }

  function measure(plot, intro, cases) {
    const maximum = number(intro.dataset.max);
    const unit = intro.dataset.unit?.trim();
    if (!maximum || !unit || cases.some(c => !c.finding || !(number(c.value) <= maximum))) return;
    const legend = add(plot, 'div', 'legend');
    const value = add(legend, 'b', 'age');
    const remainder = intro.dataset.remainder?.trim();
    if (intro.hasAttribute('data-remainder') && (!remainder || remainder === unit)) return;
    // Named partitions only work when the first N members share the result.
    const members = intro.dataset.members?.split('|').map(s => s.trim());
    if (members && (!remainder || members.length !== maximum || maximum > 4 ||
        new Set(members).size !== maximum || members.some(s => !s || s.length > 8))) return;
    const comparison = intro.dataset.benchmark !== undefined;
    const benchmark = number(intro.dataset.benchmark);
    const caption = intro.dataset.benchmarkLabel?.trim();
    if (comparison && (remainder || !caption || !(benchmark > 0 && benchmark <= maximum))) return;
    const bound = add(legend, 'span', 'bound', comparison ? caption + ' ' + benchmark : 'Scale 0–' + maximum);
    const bar = add(plot, 'div', 'bar');
    if (remainder) bar.classList.add('study-comparison__partition');
    const fill = add(bar, 'div', 'fill');
    const parts = [];
    if (members) {
      const row = add(plot, 'div', 'members');
      for (const member of members) {
        const cell = add(row, 'div', 'member');
        add(cell, 'strong', 'key', member);
        parts.push(add(cell, 'span', 'outcome'));
      }
    }
    if (comparison) {
      bound.classList.add('study-comparison__benchmark');
      add(bar, 'span', 'limit').style.left = percent(benchmark / maximum);
    }
    return c => {
      value.textContent = c.value + ' ' + unit;
      fill.style.transform = 'scaleX(' + number(c.value) / maximum + ')';
      if (remainder) bound.textContent = (maximum - number(c.value)) + ' ' + remainder;
      parts.forEach((part, i) => {
        const included = i < number(c.value);
        part.textContent = included ? unit : remainder;
        part.parentElement.classList.toggle('is-included', included);
      });
      // The plot already displays both numbers and is hidden from assistive
      // technology. Announce them once with the finding in the live region.
      const result = document.createDocumentFragment();
      const amounts = document.createElement('span');
      amounts.className = 'visually-hidden';
      amounts.textContent = value.textContent + (remainder || comparison ? ', ' + bound.textContent : '') + '. ';
      result.append(amounts, c.finding);
      return result;
    };
  }

  function quantity(plot, intro, cases) {
    const total = number(intro.querySelector('data')?.value);
    if (!total || cases.some(c => !c.finding || !(number(c.early) + number(c.later) <= total))) return;
    const bars = ['Day 5', 'Day 10'].map(day => {
      const row = add(plot, 'div', 'amount');
      add(row, 'span', 'day', day);
      const bar = add(row, 'div', 'bar');
      return {fill:add(bar, 'div', 'fill'), value:add(row, 'b', 'value')};
    });
    return c => {
      const amounts = [number(c.early), number(c.early) + number(c.later)];
      bars.forEach(({fill,value}, i) => {
        fill.style.transform = 'scaleX(' + amounts[i] / total + ')';
        value.textContent = amounts[i] + ' / ' + total;
      });
      return amounts[0] + ' by day 5, ' + amounts[1] + ' by day 10. ' + c.finding;
    };
  }

  function limit(plot, intro, cases) {
    const age = number(intro.previousElementSibling?.querySelector('data')?.value);
    const max = Math.max(age, ...cases.map(c => number(c.limit)));
    if (!max || !cases.every(c => number(c.limit) > 0)) return;
    const axis = add(plot, 'div', 'scale');
    const text = add(axis, 'div', 'legend');
    add(text, 'b', 'age', 'Data age · ' + age + ' min');
    const bound = add(text, 'span', 'bound');
    const bar = add(axis, 'div', 'bar');
    add(bar, 'div', 'fill').style.width = percent(age / max);
    const mark = add(bar, 'span', 'limit');
    return c => {
      const limit = number(c.limit);
      bound.textContent = 'Limit · ' + limit + ' min';
      mark.style.left = percent(limit / max);
      const delta = limit - age;
      return c.case + ' allows ' + limit + ' minutes. The data is ' + age + ' minutes old. ' +
        (delta < 0 ? 'Too old by ' + -delta + ' minutes.' : delta + ' minutes left.');
    };
  }

  // Native disclosures stay independent. When a keyboard user opens one on
  // a narrow screen, reveal its first answer line without moving focus or
  // closing another answer. A reader who has scrolled away is not followed.
  document.addEventListener('toggle', event => {
    const details = event.target;
    if (!(details instanceof HTMLDetailsElement) || !details.open ||
        !details.matches('.study-answer') || !matchMedia('(max-width: 40rem)').matches) return;
    const summary = details.querySelector(':scope > summary');
    if (!summary || document.activeElement !== summary || !summary.matches(':focus-visible')) return;
    requestAnimationFrame(() => {
      if (!details.open || document.activeElement !== summary) return;
      const body = details.querySelector('.study-answer__body');
      const first = body?.querySelector('p, th, li') || body;
      if (!first) return;
      const box = summary.getBoundingClientRect();
      const edge = document.querySelector('.site-header')?.getBoundingClientRect().bottom || 0;
      if (box.top < edge || box.bottom > innerHeight) return;
      const line = parseFloat(getComputedStyle(first).lineHeight) || first.getBoundingClientRect().height;
      const needed = first.getBoundingClientRect().top + line + 8 - innerHeight;
      const available = box.top - edge - 8;
      const shift = Math.min(needed, available);
      if (shift > 0) window.scrollBy({top:shift, behavior:'instant'});
    });
  }, true);

  for (const intro of document.querySelectorAll('[data-study-compare]')) {
    const build = {trace, quantity, limit, measure}[intro.dataset.studyCompare];
    const cases = [];
    for (let el = intro.nextElementSibling; el && !el.matches('h2,h3,[data-study-compare]'); el = el.nextElementSibling) {
      if (el.hasAttribute('data-case')) cases.push(el.dataset);
      for (const item of el.querySelectorAll('[data-case]')) cases.push(item.dataset);
    }
    if (!build || !intro.dataset.question || cases.length < 2 ||
        cases.some(c => !c.case) || new Set(cases.map(c => c.case)).size !== cases.length) continue;
    const panel = document.createElement('div');
    panel.className = 'study-comparison';
    // A wide layout can settle over several frames. Only follow a choice
    // that was in view when resizing began, never one the reader left behind.
    let panelVisible = false;
    let resizing;
    let stopFollowing;
    function keepFocusVisible() {
      const button = document.activeElement;
      if (!panel.contains(button)) return;
      const rect = button.getBoundingClientRect();
      const edge = document.querySelector('.site-header')?.getBoundingClientRect().bottom || 0;
      if (rect.top < edge || rect.bottom > innerHeight) {
        button.scrollIntoView({block:'center', behavior:'instant'});
      }
    }
    function stop() {
      resizing?.disconnect();
      resizing = null;
      clearTimeout(stopFollowing);
    }
    function followResize() {
      if (!panel.contains(document.activeElement) || (!panelVisible && !resizing)) return;
      if (!resizing && 'ResizeObserver' in window) {
        resizing = new ResizeObserver(keepFocusVisible);
        resizing.observe(document.body);
      }
      keepFocusVisible();
      clearTimeout(stopFollowing);
      stopFollowing = setTimeout(stop, 300);
    }
    add(panel, 'strong', 'title', intro.dataset.question);
    const controls = add(panel, 'div', 'controls');
    controls.setAttribute('role', 'group');
    controls.setAttribute('aria-label', intro.dataset.question);
    const plot = add(panel, 'div', 'plot');
    plot.setAttribute('aria-hidden', 'true');
    const show = build(plot, intro, cases);
    if (!show) continue;
    const answer = add(panel, 'div', 'answer');
    answer.setAttribute('role', 'status');
    answer.setAttribute('aria-atomic', 'true');
    function select(choice) {
      buttons.forEach((button,i) => button.setAttribute('aria-pressed', String(i === choice)));
      answer.replaceChildren(show(cases[choice]));
    }
    const buttons = cases.map((c, i) => {
      const button = add(controls, 'button', 'choice', c.case);
      button.type = 'button';
      button.addEventListener('click', () => select(i));
      return button;
    });
    select(0);
    intro.after(panel);
    panel.addEventListener('focusin', event => {
      // A pointer can press a partly visible button. Moving it before
      // pointerup loses the click. Keyboard focus still needs clearance.
      if (event.target.matches(':focus-visible')) keepFocusVisible();
    });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(entries => {
        panelVisible = entries[entries.length - 1].isIntersecting;
      }).observe(panel);
      window.addEventListener('resize', followResize);
      panel.addEventListener('focusout', stop);
      for (const event of ['wheel', 'touchstart', 'pointerdown', 'keydown']) {
        window.addEventListener(event, stop, {passive:true});
      }
    }
  }
})();
