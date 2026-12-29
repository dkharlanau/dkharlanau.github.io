// An optional projection of a same-day calculation. The list owns the facts.
(() => {
  const motion = matchMedia('(prefers-reduced-motion: reduce)');

  function enhance(figure) {
    const list = figure.querySelector('.atlas-process-map__steps');
    if (!list || list.children.length < 2) return;
    const steps = [];
    for (const row of list.children) {
      const time = row.querySelector('strong time')?.textContent.trim();
      const reason = row.querySelector('span')?.textContent.trim();
      if (!reason || !/^([01]\d|2[0-3]):[0-5]\d$/.test(time)) return;
      const [hours, minutes] = time.split(':').map(Number);
      const value = hours * 60 + minutes;
      const previous = steps.at(-1);
      if (previous && previous.value <= value) return;
      steps.push({row, time, reason, value});
    }
    const end = steps.length - 1;
    const range = steps[0].value - steps[end].value;
    const position = i => (steps[i].value - steps[end].value) / range;
    const make = (tag, name, parent) => {
      const el = document.createElement(tag);
      el.className = name;
      parent.append(el);
      return el;
    };
    const clock = document.createElement('div');
    clock.className = 'backward-clock';
    const status = make('div', 'backward-clock__status', clock);
    status.setAttribute('role', 'status');
    status.setAttribute('aria-atomic', 'true');
    const equation = make('b', 'backward-clock__equation', status);
    const reason = make('div', 'backward-clock__reason', status);
    const rail = make('div', 'backward-clock__rail', clock);
    rail.setAttribute('aria-hidden', 'true');
    steps.forEach(({time}, i) => {
      const tick = make('span', 'backward-clock__tick', rail);
      tick.textContent = time;
      tick.style.left = position(i) * 100 + '%';
    });
    const progress = make('div', 'backward-clock__progress', rail);
    const controls = make('div', 'backward-clock__controls', clock);
    function button(label, action, style = 'secondary') {
      const btn = make('button', 'btn btn--' + style, controls);
      btn.type = 'button';
      btn.textContent = label;
      btn.addEventListener('click', action);
      return btn;
    }

    let index = 0;
    let frame = 0;
    let elapsed = 0;
    let last;
    const back = button('Back', () => step(-1));
    const play = button('Play', toggle, 'primary');
    const next = button('Next', () => step(1));
    function draw(fraction) {
      progress.style.width = (1 - fraction) * 100 + '%';
    }
    function show(i) {
      steps[index].row.removeAttribute('aria-current');
      index = i;
      const {row, time, value} = steps[i];
      row.setAttribute('aria-current', 'step');
      const prev = steps[i - 1];
      equation.textContent = prev ? prev.time + ' − ' + (prev.value - value) + ' min = ' + time : time;
      reason.textContent = steps[i].reason;
      back.setAttribute('aria-disabled', String(i === 0));
      next.setAttribute('aria-disabled', String(i === end));
      draw(position(i));
      elapsed = 0;
    }
    function pause() {
      cancelAnimationFrame(frame);
      frame = 0;
      play.textContent = index === end ? 'Replay' : elapsed ? 'Resume' : 'Play';
    }
    function step(delta) {
      if (!steps[index + delta]) return;
      show(index + delta);
      pause();
    }
    function tick(now) {
      elapsed += now - last;
      last = now;
      // Hold each calculation long enough to read before tracing the interval.
      const hold = index === 0 ? 350 : 2150;
      const t = Math.min(1, Math.max(0, (elapsed - hold) / 850));
      draw(position(index) + (position(index + 1) - position(index)) * t);
      if (t === 1) show(index + 1);
      if (index === end) pause();
      else frame = requestAnimationFrame(tick);
    }
    function toggle() {
      if (frame) return pause();
      if (motion.matches) return;
      if (index === end) show(0);
      play.textContent = 'Pause';
      last = performance.now();
      frame = requestAnimationFrame(tick);
    }
    function syncMotion() {
      show(index);
      pause();
      play.hidden = motion.matches;
    }
    motion.addEventListener('change', syncMotion);
    document.addEventListener('visibilitychange', () => {
      if (document.hidden) pause();
    });
    syncMotion();
    list.before(clock);
    // At high zoom or with tightly spaced times, retain the two endpoints.
    const ticks = [...rail.querySelectorAll('.backward-clock__tick')];
    new ResizeObserver(() => {
      const gap = Math.min(...ticks.slice(1).map((tick, i) =>
        ticks[i].offsetLeft - tick.offsetLeft - (ticks[i].offsetWidth + tick.offsetWidth) / 2));
      for (const tick of ticks.slice(1, -1)) tick.style.visibility = gap < 4 ? 'hidden' : '';
    }).observe(rail);
  }

  document.querySelectorAll('.atlas-process-map[data-backward-clock]').forEach(enhance);
})();
