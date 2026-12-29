import { createDesk } from './decision-engine.mjs';

const byId = id => document.getElementById('desk-' + id);
const node = (tag, text, className) => {
  const el = document.createElement(tag);
  if (text) el.textContent = text;
  if (className) el.className = className;
  return el;
};
const form = byId('form'), input = byId('input'), output = byId('answer'), status = byId('status');
const submit = form.querySelector('[type="submit"]'), reset = form.querySelector('[type="reset"]');
const local = document.documentElement.dataset.desk === 'model' && location.hostname === '127.0.0.1';
const label = form.querySelector('label');
let original = '', review, busy = false;

// The submit lock serializes first use. Cache only a successfully initialized desk.
async function openLibrary(question, previous) {
  const response = await fetch('/assets/decision-evidence.json', {
    credentials: 'omit', signal: AbortSignal.timeout?.(30000)
  });
  if (!response.ok) throw Error();
  const corpus = await response.json();
  review = createDesk(corpus);
  byId('method').prepend('Matches ' + corpus.decisions.length + ' worked decisions and searches ' +
    corpus.pages.length + ' reviewed pages. ');
  return review(question, previous);
}

function action(text, click) {
  const button = node('button', text);
  button.type = 'button';
  button.addEventListener('click', click);
  return button;
}

function sample(question) {
  return action(question, () => {
    if (busy) return;
    form.reset();
    input.value = question;
    form.requestSubmit();
  });
}

function fresh() {
  original = '';
  byId('original').hidden = true;
  byId('original').textContent = '';
  label.textContent = 'What are you deciding?';
  submit.textContent = 'Ask the library';
  reset.hidden = true;
  output.replaceChildren();
  output.hidden = true;
  status.textContent = '';
  input.focus();
}

function cite(source, index) {
  const details = node('details');
  details.id = 'passage-' + index;
  const link = node('a', 'Read this section ↗');
  link.href = source.url;
  link.target = '_blank';
  link.rel = 'noopener noreferrer';
  link.setAttribute('aria-label', 'Read ' + source.title + ' in a new tab');
  details.append(node('summary', '[' + index + '] ' + source.title), node('blockquote', source.excerpt), link);
  return details;
}

function show(result, question) {
  const generated = result.status === 'draft';
  const heading = node('h2', generated ? 'A provisional answer' : result.points ? 'How I’d approach it' :
    result.sources ? 'Related passages' : 'Let’s narrow it down');
  heading.id = 'desk-answer-title';
  output.replaceChildren(heading);
  if (result.fallback) output.append(node('p', 'The local model couldn’t provide a checked draft. Showing the library material instead.', 'desk-note'));
  if (result.message) output.append(node('p', result.message));
  if (result.choices) {
    const choices = node('div', '', 'desk-choices');
    choices.append(...result.choices.map(sample));
    output.append(choices);
  }
  if (result.sources) {
    const sources = result.points ? result.sources.slice(0, generated ? result.sources.length : 1) : result.sources.slice(0, 3);
    const citations = sources.map((source, i) => cite(source, i + 1));
    output.append(node('p', generated ? 'Local AI draft. Check each inference against the passage it cites.' :
      result.points ? 'A guided response based on a Decision Library case.' :
      'These passages may help. I don’t have a worked answer for this exact question.', 'desk-note'));
    for (const [i, point] of (result.points || []).entries()) {
      if (i) output.append(node('h3', i === 1 ? 'What to check' : 'What would change the call'));
      const p = node('p', point.text);
      const link = node('a', '[' + point.source + ']');
      const citation = citations[point.source - 1];
      link.href = '#' + citation.id;
      link.setAttribute('aria-label', 'Show source ' + point.source);
      link.addEventListener('click', e => {
        e.preventDefault();
        citation.open = true;
        citation.querySelector('summary').focus({ preventScroll: true });
        citation.scrollIntoView({ block: 'center' });
      });
      p.append(' ', link);
      output.append(p);
    }
    if (result.probe) output.append(node('p', result.probe, 'desk-probe'));
    const controls = node('div', '', 'desk-actions');
    if (local) controls.append(action('Change one fact', () => {
      if (busy) return;
      original ||= question;
      label.textContent = 'What new fact should I consider?';
      byId('original').textContent = original;
      byId('original').hidden = false;
      input.value = '';
      input.placeholder = 'Describe one change to the original situation.';
      submit.textContent = 'Reconsider';
      input.focus();
      form.scrollIntoView({ block: 'center' });
    }));
    controls.append(action('Copy with sources', async () => {
      const content = [generated ? 'AI draft for review' : 'Decision Library reading notes',
        ...((result.points || []).map(p => p.text + ' [' + p.source + ']')), result.probe, 'Sources',
        ...sources.map((s, i) => '[' + (i + 1) + '] ' + s.title + '\n“' + s.excerpt + '”\n' + s.url)];
      try {
        await navigator.clipboard.writeText(content.filter(Boolean).join('\n\n'));
        status.textContent = 'Copied the reading notes with source links.';
      } catch { status.textContent = 'Clipboard unavailable. Select the text to copy it.'; }
    }));
    citations[0].open = true;
    output.append(controls, node('h3', 'Sources'), ...citations);
  }
  output.hidden = false;
  output.focus({ preventScroll: true });
  output.scrollIntoView({ block: 'start' });
}

function lock(value) {
  busy = value;
  input.readOnly = value;
  submit.disabled = reset.disabled = value;
  byId('samples').querySelectorAll('button').forEach(button => { button.disabled = value; });
}

form.addEventListener('reset', () => {
  input.placeholder = 'Our order timed out. Is it safe to retry?';
  fresh();
});

form.addEventListener('submit', async event => {
  event.preventDefault();
  const question = input.value.trim();
  if (busy || !question) return;
  lock(true);
  reset.hidden = false;
  output.hidden = true;
  status.textContent = local ? 'Checking the passages and drafting on this Mac…' : 'Looking for evidence…';
  try {
    const result = await review(question, original);
    status.textContent = '';
    show(result, question);
  } catch {
    status.textContent = 'The evidence is unavailable. Try again or open the Decision Library.';
  } finally { lock(false); }
});

async function setup() {
  if (local) {
    byId('privacy').textContent = 'Local AI on this Mac. Use public or fictional details. No chat history is saved.';
    byId('method').prepend('The local model receives matching passages, your question and any change you add to it. Each change revisits the original question. ');
    review = async (question, previous) => {
      const response = await fetch('/answer', { method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question, previous }), signal: AbortSignal.timeout(85000) });
      if (!response.ok) throw Error();
      return response.json();
    };
  } else {
    byId('privacy').textContent = 'Guided answers and article search, in this browser. Use public or fictional details only.';
    byId('method').prepend('The library loads on your first question. No AI service receives your question. ');
    review = openLibrary;
    const download = node('a', 'Download the offline library (ZIP)');
    download.href = '/assets/downloads/decision-library.zip';
    download.download = 'decision-library.zip';
    const takeaway = node('p');
    takeaway.append(download);
    byId('samples').parentElement.append(takeaway, node('p', 'Unzip the folder and run node desk.mjs with Node 22 or later. Includes the decision method, skills and local search.'));
  }
  const questions = ['Can I retry an order after a timeout?', 'Should we upgrade the model or fix retrieval?',
    'Which SAP support tasks should we automate first?', 'Are matching row counts enough to approve a migration?'];
  byId('samples').append(...questions.map(sample));
  submit.disabled = input.disabled = false;
  status.textContent = '';
}

status.textContent = 'Opening the library…';
setup().catch(() => { status.textContent = 'Couldn’t open the evidence. Read the linked Decision Library instead.'; });
