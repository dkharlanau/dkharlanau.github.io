import { cases, choices, measures, parseBrief } from '../../agent-skills/skills/prototype-review/scripts/brief.mjs';
import { review, markdown } from '../../agent-skills/skills/prototype-review/scripts/review.mjs';

const byId = id => document.getElementById(id);
const node = (tag, ...children) => {
  const el = document.createElement(tag);
  el.append(...children);
  return el;
};
const refLink = ({ label, url }) => {
  const a = node('a', label);
  a.href = url;
  return a;
};
const disclosure = (title, ...children) => node('details', node('summary', title), ...children);
const list = values => node('ul', ...values.map(item => node('li', item)));

function boardGuide({ boards, sources }) {
  for (const board of Object.values(boards)) {
    const [title, url] = sources[board.refs[0]];
    const name = node('th', refLink({ label: board.name, url }), node('br'), board.model,
      node('br'), board.logic + ' V logic');
    name.scope = 'row';
    name.setAttribute('role', 'rowheader');
    name.querySelector('a').title = title;
    const row = node('tr', name);
    row.setAttribute('role', 'row');
    for (const [key, text] of [['Useful for', board.fit], ['What to check', board.watch]]) {
      const cell = node('td', text);
      cell.dataset.label = key;
      cell.setAttribute('role', 'cell');
      row.append(cell);
    }
    byId('board-rows').append(row);
  }
  byId('board-matrix').hidden = false;
}

const titles = {
  goal: 'What must it do?', board: 'Board under review', context: 'Who will use it?',
  supply: 'Power source', signal: 'Signal at the board', load: 'Output or load', pinUse: 'Pin role'
};

// Native select controls clip their selected text instead of wrapping it.
// Keep short menu labels here. Reports use the complete descriptions in brief.mjs.
const menuLabels = {
  goal: { vision: 'Linux camera app', fit: 'Enclosure and access' },
  context: { bench: 'Supervised bench', product: 'Product or public use',
    child: 'Child access or small parts', critical: 'Medical, vehicle or safety' },
  supply: { usb: 'Isolated low voltage', dual: 'USB and a second feed',
    battery: 'Cells, pack or charging', mains: 'Mains or high energy' },
  load: { motor: 'Motor or coil with driver', direct: 'Motor or coil on GPIO', heat: 'Heater or high current' },
  examples: { counter: 'Wi-Fi inspection counter', swap: 'LED swap from R3 to R4', case: 'Plug trapped by case' }
};

function createFields({ boards }) {
  const options = Object.entries(boards).map(([id, board]) => [id, board.name]);
  const groups = {
    setup: ['goal', 'board', 'context', 'supply', 'signal', 'load'],
    pin: ['pinUse', 'pin', 'clockPin', 'pinMa'],
    rail: ['sourceMa', 'pathMa', 'boardMa', 'extraMa'],
    fit: ['openingMm', 'partMm', 'accessMm']
  };
  const menu = { ...choices, board: { compare: 'Choose from my kit', unknown: 'Other or unidentified', ...Object.fromEntries(options) } };
  for (const [group, names] of Object.entries(groups)) {
    for (const key of names) {
      const field = node('div');
      field.className = 'dc-field';
      const label = node('label', titles[key] || measures[key]);
      const control = node(menu[key] ? 'select' : 'input');
      control.name = key;
      control.id = label.htmlFor = 'project-' + key;
      if (menu[key]) {
        for (const [value, title] of Object.entries(menu[key])) {
          control.add(new Option(menuLabels[key]?.[value] || title, value));
        }
      } else {
        control.type = 'text';
        control.inputMode = ['pin', 'clockPin'].includes(key) ? 'numeric' : 'decimal';
        control.maxLength = 10;
        control.placeholder = 'Unknown';
      }
      field.append(label, control);
      if (key === 'board' || key === 'supply') {
        const hint = node('small');
        hint.id = control.id + '-hint';
        control.setAttribute('aria-describedby', hint.id);
        if (key === 'supply') hint.textContent = 'For exposed wiring, choose mains or high energy. Keep clear and seek qualified help.';
        field.append(hint);
      }
      byId(group + '-fields').append(field);
    }
  }
  for (const [id, name] of options) {
    const box = node('input');
    box.type = 'checkbox';
    box.name = 'kit';
    box.value = id;
    byId('kit').append(node('label', box, name));
  }
  for (const [id, example] of Object.entries(cases)) {
    byId('review-case').add(new Option(menuLabels.examples[id] || example.name, id));
  }
  byId('review-case').add(new Option('My own project', 'new'));
}

function compare(previous, current, boards) {
  if (!previous) return [];
  const fields = { board: 'Board', kit: 'Kit', goal: 'Task', context: 'Use', supply: 'Power source',
    signal: 'Signal', load: 'Load', pinUse: 'Pin role', ...measures };
  const label = (id, value) => {
    if (id === 'kit') return value.map(k => boards[k].name).join(', ') || 'All boards';
    if (id === 'board') return boards[value]?.name || (value === 'compare' ? 'Comparison' : 'Unidentified');
    return choices[id]?.[value] ?? value ?? 'Unknown';
  };
  const changes = [];
  for (const [id, field] of Object.entries(fields)) {
    const a = label(id, previous.brief[id]);
    const b = label(id, current.brief[id]);
    if (a !== b) changes.push(field + ' · ' + a + ' → ' + b);
  }
  if (!changes.length) return [];
  const stops = r => r.checks.filter(c => c.level === 'stop').map(c => c.text);
  const before = stops(previous);
  const after = stops(current);
  for (const reason of before) {
    if (!after.includes(reason)) changes.push('Earlier warning · ' + reason);
  }
  if (after.some(text => !before.includes(text))) changes.push('The revised design has new stop conditions. Review each one before proceeding.');
  changes.push('A change can remove a warning by removing the input. Recheck any missing evidence.');
  return changes;
}

function showReview(result, changes) {
  const r = result;
  const body = byId('review-body');
  byId('review-title').textContent = r.decision;
  byId('review-jump').textContent = 'View review · ' + r.decision;
  byId('review-status').textContent = r.subject;
  body.replaceChildren();
  const issue = node('div');
  issue.className = 'callout ' + (r.stops ? 'callout--warning' : 'callout--important');
  issue.append(node('strong', r.stops ? 'Stop before connecting power' : 'Keep power disconnected'));
  const alerts = r.checks.filter(row => row.level === 'stop').map(row => row.text);
  if (alerts.length) issue.append(alerts.length === 1 ? node('p', alerts[0]) : list(alerts));
  else issue.append(node('p', 'This review covers only the declared constraints. Electrical and mechanical safety still need separate evidence.'));
  body.append(issue);
  if (changes.length) body.append(node('h3', 'What changed'), list(changes));
  for (const line of r.math) body.append(node('p', node('strong', 'Calculated · '), line));
  const candidate = r.alternatives.find(row => row.id === r.candidate);
  if (candidate) {
    const title = r.brief.board === 'compare' ? 'First option' : 'Alternative';
    body.append(node('p', node('strong', title + ' · ' + candidate.name + '. '), candidate.fit, ' ', candidate.caution));
  }
  const holds = r.checks.filter(row => row.level === 'check').map(row => row.text);
  if (r.board) holds.unshift(r.board.watch);
  if (holds.length) body.append(disclosure('What still needs checking (' + holds.length + ')', list(holds)));
  if (r.alternatives.length) {
    const all = disclosure('Compare the boards (' + r.alternatives.length + ')',
      node('p', 'These options are filtered by the job and signal. Check every pin, power path and fit again if you change boards.'));
    for (const board of r.alternatives) {
      all.append(node('p', node('strong', board.name + ' · '), board.conflicts.join(' ') || [board.fit, board.caution, board.watch].filter(Boolean).join(' ')));
    }
    body.append(all);
  }
  body.append(node('h3', 'Next unpowered check'), node('p', r.next), node('p', r.alternative),
    disclosure('Test plan and tools', node('p', r.tools), node('p', r.test),
      node('p', 'Record the actual result separately. This test has not been run.')),
    disclosure('Lessons and primary sources', list(r.lessons.map(refLink)),
      node('p', 'Reference snapshot · ' + r.checked + '. Recheck the exact revision.'),
      list(r.sources.map(refLink))));
  byId('review-text').textContent = markdown(r, changes);
  byId('review-export').hidden = false;
}

function download(name, text, type) {
  const url = URL.createObjectURL(new Blob([text], { type }));
  const a = node('a');
  a.href = url;
  a.download = name;
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function start(catalog) {
  const form = byId('review-form');
  const control = name => form.elements.namedItem(name);
  const scenario = byId('review-case');
  const remember = byId('keep-review');
  const mode = byId('review-mode');
  const status = byId('comparison-status');
  const picker = byId('review-import');
  let result;
  let previous;
  const blank = { goal: 'general', board: 'compare' };

  createFields(catalog);
  boardGuide(catalog);

  function update() {
    const pairing = control('pinUse').value === 'bus';
    control('clockPin').parentElement.hidden = !pairing;
    if (!pairing) control('clockPin').value = '';
    control('pin').labels[0].textContent = pairing ? 'SDA pin number' : measures.pin;
    const board = catalog.boards[control('board').value];
    control('board').nextElementSibling.textContent = board ? board.model + ' · ' + board.logic + ' V logic' :
      control('board').value === 'compare' ? 'Limit the comparison below or leave the full guide available.' : 'Confirm markings before using pin numbers.';
    const fields = new FormData(form);
    const brief = Object.fromEntries(fields.entries());
    brief.kit = fields.getAll('kit');
    byId('copy-status').textContent = '';
    try {
      result = review(brief, catalog);
      showReview(result, compare(previous, result, catalog.boards));
    } catch (error) {
      result = null;
      byId('review-title').textContent = 'Check the input';
      byId('review-jump').textContent = 'Review incomplete · Check the input';
      byId('review-status').textContent = error.message;
      byId('review-body').replaceChildren(node('p', 'Keep power disconnected. The review is incomplete.'));
      byId('review-export').hidden = true;
      byId('review-text').textContent = '';
    }
    remember.disabled = !result && !previous;
  }

  function load(input, id, description) {
    const b = parseBrief(input, catalog.boards);
    scenario.value = id;
    previous = null;
    status.textContent = '';
    remember.textContent = 'Compare a change';
    for (const key of ['board', ...Object.keys(choices), ...Object.keys(measures)]) {
      control(key).value = b[key] ?? '';
    }
    for (const box of form.querySelectorAll('[name="kit"]')) box.checked = b.kit.includes(box.value);
    for (const detail of form.querySelectorAll('details')) detail.open = false;
    byId('kit-details').open = b.kit.length > 0 && b.board === 'compare';
    byId('pin-details').open = b.pin != null || b.pinMa != null;
    byId('rail-details').open = ['sourceMa', 'pathMa', 'boardMa', 'extraMa'].some(k => k in b);
    byId('fit-details').open = b.goal === 'fit' || Object.keys(b).some(k => k.endsWith('Mm'));
    byId('kit-details').querySelector('summary').textContent = 'Boards in your kit' + (b.kit.length ? ' (' + b.kit.length + ')' : '');
    byId('import-status').textContent = '';
    mode.textContent = description + ' Checks run in this tab. Save a file to keep your work.';
    update();
  }

  function selectCase(id) {
    if (id === 'new') load(blank, id, 'Start with known facts and leave gaps blank.');
    else load(cases[id].brief, id, 'Illustrative values only. Change a field to recalculate.');
  }

  scenario.addEventListener('change', () => selectCase(scenario.value));
  byId('new-brief').addEventListener('click', () => {
    selectCase('new');
    control('goal').focus();
  });
  form.addEventListener('input', event => {
    if (event.target === picker) return;
    let note = 'Review updates as you edit. Keep power disconnected.';
    if (event.target === control('board')) {
      for (const key of ['pin', 'clockPin', 'pathMa', 'boardMa', 'partMm']) control(key).value = '';
      control('pinUse').value = 'none';
      note = 'Board changed. Recheck pins, current limits and fit. Board-specific entries were cleared.';
    }
    if (event.target.name === 'kit') {
      const count = form.querySelectorAll('[name="kit"]:checked').length;
      byId('kit-details').querySelector('summary').textContent = 'Boards in your kit' + (count ? ' (' + count + ')' : '');
    }
    if (event.target === control('pinUse') && event.target.value === 'none') control('pin').value = '';
    const origin = scenario.value === 'new' ? 'Your project. ' : 'Edited example. ';
    mode.textContent = origin + note + ' Checks stay in this tab.';
    if (event.target === control('goal') && control('goal').value === 'fit') byId('fit-details').open = true;
    update();
  });
  form.addEventListener('submit', event => {
    event.preventDefault();
    update();
    byId('review-output').focus();
    byId('review-output').scrollIntoView({ block: 'start' });
  });
  remember.addEventListener('click', () => {
    previous = previous ? null : result;
    remember.textContent = previous ? 'End comparison' : 'Compare a change';
    status.textContent = previous ? 'First result kept in this tab. Change one constraint, then view the review.' : 'Comparison cleared.';
    update();
  });
  picker.addEventListener('change', async () => {
    const file = picker.files[0];
    if (!file) return;
    try {
      if (file.size > 16384) throw Error('Choose a project file smaller than 16 KB.');
      load(JSON.parse(await file.text()), 'new', 'Imported inputs are unverified.');
      control('goal').focus();
    } catch (error) {
      byId('import-status').textContent = 'Project unchanged. ' + (error instanceof SyntaxError ? 'Choose valid project JSON.' : error.message);
    } finally {
      picker.value = '';
    }
  });
  byId('save-review').addEventListener('click', () => {
    if (result) download('prototype-review.md', byId('review-text').textContent, 'text/markdown');
  });
  byId('save-input').addEventListener('click', () => {
    if (result) download('project.json', JSON.stringify(result.brief, null, 2) + '\n', 'application/json');
  });
  selectCase('counter');
  byId('review-loading').hidden = true;
  byId('review-workspace').hidden = false;
}

try {
  const url = new URL('../../agent-skills/skills/prototype-review/references/boards.json', import.meta.url);
  const response = await fetch(url);
  if (!response.ok) throw Error('Board guide unavailable.');
  start(await response.json());
} catch {
  byId('review-loading').prepend('The interactive guide could not load. ');
}

// The trace is a separate review. A missing example must not disable board checks.
async function startTrace() {
  const base = new URL('../../agent-skills/skills/prototype-review/', import.meta.url);
  const [{ checkTrace, traceText }, response] = await Promise.all([
    import(new URL('scripts/trace.mjs', base)), fetch(new URL('references/trace.json', base))
  ]);
  if (!response.ok) return;
  const example = await response.json();
  const rule = byId('trace-rule');
  const picker = byId('trace-import');
  const status = byId('trace-status');
  const output = byId('trace-output');
  const result = byId('trace-result');
  let revision = 0;
  let current = null;

  function clear() {
    revision++;
    current = null;
    result.hidden = true;
    output.textContent = '';
    status.textContent = '';
  }

  function show(data, isExample) {
    const report = checkTrace(data);
    const affected = report.runs.reduce((n, row) => n + new Set(row.issues.map(item => item.ms)).size, 0);
    current = data;
    if (isExample) {
      status.textContent = report.runs[0].knownActual === 2
        ? 'One box stays · 2 counted instead of 1. The second press counts the same box twice.'
        : 'A second box arrives · 1 counted instead of 2. The second box goes uncounted.';
    } else {
      const pairs = report.ambiguous.length;
      status.textContent = report.decision + ' · ' + report.source + '. ' +
        affected + (affected === 1 ? ' step needs' : ' steps need') + ' review. ' +
        (pairs ? pairs + (pairs === 1 ? ' pair has' : ' pairs have') +
          ' matching inputs and different targets.' : 'Inspect the recorded steps and limits below.');
    }
    output.textContent = traceText(report);
    byId('trace-details').open = !isExample;
    result.hidden = false;
  }

  function choose() {
    clear();
    picker.value = '';
    byId('trace-file').hidden = rule.value !== 'file';
    if (rule.value === 'file') {
      status.textContent = 'Choose the example trace or a file in the same format.';
      return;
    }
    const data = structuredClone(example);
    for (const run of data.runs) run.steps.at(-1).actual = Number(rule.value);
    show(data, true);
  }

  rule.addEventListener('change', choose);
  picker.addEventListener('change', async () => {
    clear();
    const file = picker.files[0];
    const request = revision;
    status.textContent = file ? 'Checking trace…' : 'Choose a trace file.';
    if (!file) return;
    try {
      if (file.size > 4194304) throw Error('Choose a trace file up to 4 MB.');
      const data = JSON.parse(await file.text());
      if (request === revision) show(data, false);
    } catch (error) {
      if (request !== revision) return;
      status.textContent = 'Trace unavailable. ' + (error instanceof SyntaxError ? 'Choose valid JSON.' : error.message);
      picker.value = '';
    }
  });
  byId('save-trace').addEventListener('click', () => {
    if (current) download('trace.json', JSON.stringify(current, null, 2) + '\n', 'application/json');
  });
  byId('save-trace-report').addEventListener('click', () => {
    if (current) download('trace.txt', output.textContent, 'text/plain');
  });
  choose();
  byId('trace-workspace').hidden = false;
}

startTrace().catch(() => { byId('trace-workspace').hidden = true; });
