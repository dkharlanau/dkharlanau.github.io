import { workspace } from './workspace.mjs';

const el = id => document.getElementById(id);
const results = el('results'), input = el('query'), notice = el('notice');
function node(tag, text, className) {
  const item = document.createElement(tag);
  if (text) item.textContent = text;
  if (className) item.className = className;
  return item;
}
function action(text, onClick) {
  const button = node('button', text);
  button.type = 'button';
  button.addEventListener('click', onClick);
  return button;
}
function source(url) {
  const a = node('a', 'Original section ↗');
  a.href = url;
  a.target = '_blank';
  a.rel = 'noopener noreferrer';
  return a;
}
function detail(title, ...contents) {
  const box = node('details');
  box.append(node('summary', title), ...contents);
  return box;
}

// Render headings and prose as text. Never interpret skill content as HTML.
function instructions(text) {
  const section = node('div');
  const body = text.replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n/, '');
  for (const line of body.split(/\r?\n/)) {
    if (!line.trim() || line.startsWith('# ')) continue;
    const heading = /^#{2,4} (.+)/.exec(line);
    section.append(heading ? node('h3', heading[1]) : node('p', line));
  }
  return section;
}

async function start() {
  const data = await (await fetch('/library.json')).json();
  const { find, brief } = workspace(data);
  const { articles, skills, workflows, passages, full } = data.stats;
  const inventory = [articles + ' articles', skills + ' skills', workflows + ' workflows',
    passages.toLocaleString('en-US') + (full ? ' indexed passages' : ' case excerpts')].join(' · ');
  const pages = new Map(data.corpus.pages.map(p => [p.url, p]));
  const views = ['Overview', 'Articles', 'Skills', 'Workflows', 'Method'];
  let current = views[0], query = '', limit = 12;
  const nav = views.map(name => action(name, () => show(name)));
  el('views').append(...nav);
  function show(view, q = input.value.trim(), more = false) {
    if (more) limit += 12;
    else limit = 12;
    current = view;
    query = q;
    input.value = q;
    nav.forEach(b => b.setAttribute('aria-pressed', String(b.textContent === view)));
    notice.textContent = inventory;
    results.replaceChildren();
    if (view === 'Method') {
      results.append(node('h2', 'How to review a decision'), instructions(data.method.split('\n').slice(2).join('\n')));
      return;
    }
    const all = view === 'Overview';
    const found = find(q, all ? 3 : limit + 1);
    const r = found.review;
    if (r?.status === 'boundary') {
      results.append(node('p', r.message));
      return;
    }
    if (q) notice.textContent = 'Local results · ' + (full ? 'Indexed passages and catalogue' : 'Catalogue and cases');
    const sample = text => action(text, () => {
      show('Overview', text);
      results.focus();
    });
    function copy(flowId) {
      const label = flowId ? 'Copy this workflow brief' : 'Copy decision brief';
      return action(label, async e => {
        const button = e.currentTarget;
        const text = brief(query || data.workflows.find(w => w.id === flowId).task, flowId);
        try {
          await navigator.clipboard.writeText(text);
          button.textContent = 'Copied';
          notice.textContent = 'Brief copied. Review it before sharing.';
          setTimeout(() => { button.textContent = label; }, 2000);
        } catch { results.prepend(node('pre', text)); }
      });
    }
    if (all && !q) {
      results.append(node('h2', 'Start with a case'));
      for (const d of data.corpus.decisions) {
        const box = detail(d.exercise.label, node('p', d.exercise.scenario), sample(d.question));
        results.append(box);
      }
      return;
    }
    if (all && r) {
      results.append(node('h2', r.points ? 'Guided interpretation' : r.sources ? 'Matching evidence' : 'Reading notes'));
      if (r.message) results.append(node('p', r.message));
      for (const text of r.choices || []) results.append(sample(text));
      for (const p of r.points || []) results.append(node('p', p.text + ' [' + p.source + ']'));
      if (r.probe) results.append(node('blockquote', r.probe));
      for (const [i, s] of (r.sources || []).slice(0, 3).entries()) {
        const box = detail('[' + (i + 1) + '] ' + s.title, node('blockquote', s.excerpt), source(s.url));
        if (!i) box.open = true;
        results.append(box);
      }
      if (!r.choices) {
        const toolbar = node('div', '', 'actions');
        toolbar.append(copy(), action('Read the brief', () => {
          const box = detail('Brief for an assistant', node('pre', brief(q)));
          box.open = true;
          toolbar.replaceChildren(copy(), box);
        }));
        results.append(toolbar);
      }
    }
    const skill = s => detail(s.title, node('p', s.path, 'meta'), instructions(s.body));
    function group(name, items, render) {
      if ((!all && name !== view) || !items.length) return;
      results.append(node('h2', name), ...items.slice(0, limit).map(render));
      if (!all && items.length > limit) results.append(action('Show more', () => show(view, q, true)));
    }
    group('Workflows', found.workflows, w => detail(w.task, node('p', w.input), node('p', w.result),
      ...w.skills.map(id => skill(data.skills[id])), copy(w.id)));
    group('Skills', found.skills, skill);
    group('Articles', found.articles, a => {
      const link = source(a.url);
      link.textContent = 'Open article ↗';
      const box = detail(a.title, node('p', a.description), link);
      if (a.file) box.append(node('p', a.file, 'meta'));
      const page = pages.get(a.url);
      if (page) box.addEventListener('toggle', () => {
        if (!box.open || box.querySelector('details')) return;
        box.append(node('h3', 'Selected passages'));
        for (const s of page.sections) {
          box.append(detail(s.heading, ...s.paragraphs.map(p => node('p', p)), source(a.url + '#' + s.anchor)));
        }
      });
      return box;
    });
    if (!results.children.length) results.append(node('p', 'No match in this collection. Clear the search to browse it.'));
  }
  for (const q of ['Can I retry an order after a timeout?', 'IDoc status 03', 'Are matching row counts enough to approve a migration?', 'AI pilot']) {
    el('desk-samples').append(action(q, () => { show('Overview', q); results.focus(); }));
  }
  el('search').addEventListener('submit', e => { e.preventDefault(); show('Overview'); });
  input.addEventListener('search', () => { if (!input.value) show(current, ''); });
  el('search').querySelector('button').disabled = input.disabled = false;
  show('Overview');
}
start().catch(() => { notice.textContent = 'Could not load the local workspace. Run the verify command to check the files.'; });
