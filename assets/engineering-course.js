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
