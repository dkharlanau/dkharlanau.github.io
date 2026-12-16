(() => {
  const contents = document.querySelector('.solution-study__nav details');
  if (!contents) return;
  const summary = contents.querySelector('summary');
  const readingTime = document.querySelector('[data-reading-time]');
  if (readingTime) {
    const words = document.querySelector('.solution-study__body').innerText.trim().split(/\s+/).length;
    readingTime.textContent = 'About ' + Math.max(1, Math.round(words / 200)) + ' min read';
    readingTime.hidden = false;
  }
  summary.dataset.location = '';
  const wide = window.matchMedia('(min-width: 64rem)');
  const links = [...contents.querySelectorAll('ol a')];
  const targets = links.map(link => document.getElementById(link.hash.slice(1)));
  const fitMenu = () => { contents.open = wide.matches; };
  fitMenu();
  wide.addEventListener('change', fitMenu);
  contents.addEventListener('click', event => {
    if (!wide.matches && event.target.closest('a')) contents.open = false;
  });

  let active;
  function highlightSection() {
    const marker = Math.max(145, Math.min(window.innerHeight * .35, 220));
    const current = links[targets.findLastIndex(heading => heading && heading.getBoundingClientRect().top <= marker)];
    if (active === current) return;
    active?.removeAttribute('aria-current');
    current?.setAttribute('aria-current', 'location');
    summary.dataset.location = current?.textContent || '';
    active = current;
  }
  highlightSection();
  window.addEventListener('scroll', highlightSection, { passive: true });
  window.addEventListener('resize', highlightSection);
})();

(() => {
  const brief = document.querySelector('.proposal');
  if (!brief) return;
  const button = brief.querySelector('.proposal__download');

  function download() {
    const article = brief.closest('article');
    const text = element => element.textContent.trim().replace(/\s+/g, ' ');
    const lines = ['# ' + text(article.querySelector('h1')), '', text(article.querySelector('.journal-byline a')) + ' · Independent design study · ' + text(article.querySelector('time')),
      '', text(article.querySelector('.journal-lead'))];
    const context = article.querySelector('.journal-lead + p');
    if (context?.querySelector('a[href^="https://"]')) {
      lines.push('', '## Research context', '', text(context));
    }
    const design = article.querySelector('.study-architecture');
    if (design) {
      lines.push('', '## System connections', '', text(design.previousElementSibling), '');
      const diagram = design.querySelector('figure') || article.querySelector('.mobile-flow');
      for (const transfer of diagram.querySelectorAll('li')) {
        lines.push('- ' + text(transfer));
      }
      lines.push('', '## What exists and what we would build', '');
      const appendTable = table => {
        const rows = [...table.rows].map(row => [...row.cells].map(cell => text(cell).replace(/\|/g, '\\|')));
        rows.splice(1, 0, rows[0].map(() => '---'));
        lines.push(...rows.map(row => '| ' + row.join(' | ') + ' |'));
      };
      appendTable(design.querySelector('table'));
      for (let el = design.nextElementSibling; el && !el.matches('h2, figure, aside'); el = el.nextElementSibling) {
        if (el.matches('p, h3, blockquote, pre')) {
          const prefix = el.matches('h3') ? '### ' : el.matches('blockquote') ? '> ' : '';
          lines.push('', prefix + text(el));
        } else if (el.querySelector('table')) {
          lines.push('', text(el.querySelector('caption')), '');
          appendTable(el.querySelector('table'));
        }
      }
    }
    for (const el of brief.querySelectorAll('h2, h3, p, dt, dd')) {
      if (el.closest('details')) continue;
      const prefix = el.matches('h2') ? '## ' : el.matches('dt, h3') ? '### ' : '';
      lines.push('', prefix + text(el));
    }
    lines.push('', '## Pilot size guide', '');
    for (const item of brief.querySelectorAll('.study-size-scale > div')) {
      lines.push('- ' + [...item.children].map(text).join(' — '));
    }
    lines.push('', '## Architecture walkthrough', '');
    for (const el of article.querySelectorAll('.atlas-process-map li')) {
      lines.push('- ' + [...el.children].map(text).join(' · '));
    }
    const choice = article.querySelector('.study-choice');
    if (choice) {
      lines.push('', '## Workshop question', '', text(choice.querySelector('h2, h3, p')));
      for (const option of choice.querySelectorAll('details')) {
        lines.push('', '### ' + text(option.querySelector('summary')), '', text(option.querySelector('p')));
      }
    }
    lines.push('', '## Evidence to verify', '');
    for (const link of document.querySelectorAll('.knowledge-trust-sources a')) {
      lines.push('- [' + text(link.firstElementChild) + '](' + link.href + ')');
    }
    const file = new Blob([lines.join('\n') + '\n'], {type: 'text/markdown;charset=utf-8'});
    const link = document.createElement('a');
    link.href = URL.createObjectURL(file);
    link.download = brief.dataset.study + '-workshop.md';
    link.click();
    setTimeout(() => URL.revokeObjectURL(link.href), 30000);
  }

  button.addEventListener('click', download);
  button.hidden = false;
})();
