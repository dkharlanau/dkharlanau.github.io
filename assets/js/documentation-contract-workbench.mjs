/* Deterministic documentation projections. No network writes or model calls. */
export const byteCount = (value) => new TextEncoder().encode(value).length;
const normalize = (value) => String(value).replace(/\s+/gu, ' ').trim();
const copy = (value) => JSON.parse(JSON.stringify(value));
const nonempty = (value) => typeof value === 'string' && value.trim().length > 0;

export function validateRecord(record) {
  const errors = [];
  if (!record || typeof record !== 'object' || Array.isArray(record)) return ['A record must be a JSON object.'];
  const rejectUnknown = (value, allowed, label) => {
    if (value && typeof value === 'object' && !Array.isArray(value)) for (const key of Object.keys(value)) if (!allowed.includes(key)) errors.push(`Unknown ${label} field ${key}; this projection would omit it.`);
  };
  rejectUnknown(record, ['id', 'domain', 'title', 'owner', 'status', 'effective_from', 'source', 'context', 'facts'], 'record');
  rejectUnknown(record.source, ['id', 'revision'], 'source');
  rejectUnknown(record.context, ['purpose', 'rationale', 'example'], 'context');
  for (const key of ['id', 'domain', 'title', 'owner', 'status', 'effective_from']) {
    if (!nonempty(record[key])) errors.push(`${key} must be nonempty text.`);
  }
  if (!['approved', 'draft', 'superseded', 'unknown', 'conflict'].includes(record.status)) errors.push('status must be approved, draft, superseded, unknown or conflict.');
  if (typeof record.effective_from === 'string') {
    const date = new Date(`${record.effective_from}T00:00:00Z`);
    if (!/^\d{4}-\d{2}-\d{2}$/.test(record.effective_from) || Number.isNaN(date.valueOf()) || date.toISOString().slice(0, 10) !== record.effective_from) errors.push('effective_from must be a real ISO date (YYYY-MM-DD).');
  }
  if (!record.source || !nonempty(record.source.id) || !nonempty(record.source.revision)) errors.push('source needs an ID and an explicit revision.');
  if (!record.context || !['purpose', 'rationale', 'example'].every((key) => nonempty(record.context[key]))) errors.push('context needs purpose, rationale and example text.');
  if (!Array.isArray(record.facts) || record.facts.length < 1 || record.facts.length > 100) errors.push('facts must contain 1–100 entries.');
  else {
    const seen = new Set();
    record.facts.forEach((fact, index) => {
      if (!fact || !nonempty(fact.id) || !nonempty(fact.kind) || !nonempty(fact.text) || typeof fact.critical !== 'boolean') {
        errors.push(`Fact ${index + 1} needs id, kind, text and a true/false critical flag.`);
        return;
      }
      rejectUnknown(fact, ['id', 'kind', 'text', 'critical'], 'fact');
      if (seen.has(fact.id)) errors.push(`Duplicate fact ID: ${fact.id}.`);
      seen.add(fact.id);
      if (!fact.id.startsWith(`${record.id}.`)) errors.push(`Fact ${fact.id} must start with the record ID followed by a dot.`);
    });
    if (!record.facts.some((fact) => fact?.kind === 'scope')) errors.push('At least one fact must declare the scope.');
  }
  return errors;
}

function check(record) {
  const errors = validateRecord(record);
  if (errors.length) throw new Error(errors.join(' '));
}

export function renderMarkdown(record) {
  check(record);
  const lines = [
    '---', `id: ${JSON.stringify(record.id)}`, `title: ${JSON.stringify(record.title)}`,
    `domain: ${JSON.stringify(record.domain)}`, `owner: ${JSON.stringify(record.owner)}`,
    `status: ${JSON.stringify(record.status)}`, `effective_from: ${JSON.stringify(record.effective_from)}`,
    `source_id: ${JSON.stringify(record.source.id)}`, `source_revision: ${JSON.stringify(record.source.revision)}`,
    '---', '', `# ${record.title}`, '', '## Purpose', '', record.context.purpose,
    '', '## Rules and scope', '',
    ...record.facts.map((fact) => `- [${fact.id}] (${fact.kind}${fact.critical ? '; critical' : ''}) ${fact.text}`),
    '', '## Why this decision exists', '', record.context.rationale,
    '', '## Example', '', record.context.example, '',
  ];
  return lines.join('\n');
}

export function renderContext(record, purpose = 'operate') {
  check(record);
  if (!['operate', 'explain'].includes(purpose)) throw new Error('Unknown task purpose.');
  const lines = [
    `${record.id}: ${record.title}`, `Domain: ${record.domain}; owner: ${record.owner}.`,
    `Status: ${record.status}; effective from: ${record.effective_from}.`,
    `Source: ${record.source.id}@${record.source.revision}.`,
    ...record.facts.map((fact) => `[${fact.id}] ${fact.kind}${fact.critical ? ' (critical)' : ''}: ${fact.text}`),
  ];
  if (purpose === 'explain') lines.push(`Purpose: ${record.context.purpose}`, `Rationale: ${record.context.rationale}`, `Example: ${record.context.example}`);
  return `${lines.join('\n')}\n`;
}

export function compileContext(record, purpose, budget) {
  if (!Number.isSafeInteger(budget) || budget < 100 || budget > 100000) throw new Error('Use a whole-number byte budget from 100 to 100,000.');
  const text = renderContext(record, purpose);
  const requiredBytes = byteCount(text);
  return { status: requiredBytes > budget ? 'INSUFFICIENT_BUDGET' : 'READY', budgetBytes: budget, requiredBytes,
    text: requiredBytes > budget ? null : text,
    omissions: purpose === 'operate' ? ['context.purpose', 'context.rationale', 'context.example'] : [] };
}

export function compareEvidence(reference, evidence) {
  check(reference);
  if (!evidence || evidence.state === 'missing') return { status: 'UNKNOWN', differences: [], reason: 'The source is unavailable. No current comparison is possible.' };
  if (evidence.state === 'conflict') return { status: 'CONFLICT', differences: [], reason: 'The supplied sources disagree. An owner must resolve the conflict.' };
  if (evidence.state !== 'available') return { status: 'UNKNOWN', differences: [], reason: 'The evidence state is not recognized.' };
  const candidate = evidence.record;
  const errors = validateRecord(candidate);
  if (errors.length) return { status: 'INVALID_EVIDENCE', differences: [], reason: errors.join(' ') };
  if (reference.id !== candidate.id || reference.source.id !== candidate.source.id) return { status: 'OUT_OF_SCOPE', differences: [], reason: 'The record or source ID differs. This is not evidence for the same reference.' };
  const differences = [];
  const field = (path, before, after) => { if (normalize(before) !== normalize(after)) differences.push({ field: path, before, after }); };
  for (const key of ['domain', 'owner', 'title', 'status', 'effective_from']) field(key, reference[key], candidate[key]);
  const before = new Map(reference.facts.map((fact) => [fact.id, fact]));
  const after = new Map(candidate.facts.map((fact) => [fact.id, fact]));
  for (const id of new Set([...before.keys(), ...after.keys()])) {
    const a = before.get(id); const b = after.get(id);
    if (!a || !b) differences.push({ field: id, before: a?.text ?? null, after: b?.text ?? null });
    else { field(id, a.text, b.text); field(`${id}.kind`, a.kind, b.kind); field(`${id}.critical`, a.critical, b.critical); }
  }
  const narrative = [];
  for (const key of ['purpose', 'rationale', 'example']) if (normalize(reference.context[key]) !== normalize(candidate.context[key])) narrative.push(key);
  if (reference.source.revision !== candidate.source.revision) return { status: 'RECHECK_SOURCE', differences, narrative, reason: 'The source revision differs. A revision label alone does not show whether it is older, newer or applicable.' };
  if (reference.status !== 'approved' || candidate.status !== 'approved') return { status: 'REVIEW_REQUIRED', differences, narrative, reason: 'At least one record is not approved. Matching text cannot grant approval.' };
  if (differences.length) return { status: 'CHANGED', differences, narrative, reason: 'Declared fields differ. Inspect the changes and their sources before changing the approved rule.' };
  if (narrative.length) return { status: 'REVIEW_NARRATIVE', differences, narrative, reason: 'The rule fields match, but explanatory text changed. A person must assess whether that changes meaning.' };
  return { status: 'MATCHED_DECLARED_FIELDS', differences, narrative, reason: 'The supplied fields match after whitespace normalization. This does not authenticate the source or verify application behavior.' };
}

export function simulateEvidence(record, mode, replacement = '') {
  const candidate = copy(record);
  if (mode === 'missing' || mode === 'conflict') return { state: mode };
  if (mode === 'remove_exception') {
    const index = candidate.facts.findIndex((fact) => fact.kind === 'exception');
    if (index < 0) throw new Error('This record has no explicit exception to remove. Choose a different example.');
    candidate.facts.splice(index, 1);
  } else if (mode === 'change_fact') {
    if (!nonempty(replacement)) throw new Error('Enter the replacement condition.');
    const fact = candidate.facts.find((item) => ['condition', 'rule'].includes(item.kind));
    if (!fact) throw new Error('This record has no condition field to change.');
    fact.text = replacement.trim();
  } else if (mode === 'revision') candidate.source.revision = `${candidate.source.revision}-different`;
  else if (mode === 'format') candidate.facts.forEach((fact) => { fact.text = `  ${fact.text.replace(/ /g, '  ')}  `; });
  else if (mode !== 'same') throw new Error('Unknown change condition.');
  return { state: 'available', record: candidate };
}

async function mount(root) {
  const el = (name) => document.getElementById(`dc-${name}`);
  let records = []; let active; let selectedId; let compiled;
  function announceError(message) { el('editor-error').textContent = message; el('editor-error').hidden = !message; }
  function factTable(record) {
    const wrapper = document.createElement('div'); wrapper.className = 'table-scroll study-table'; wrapper.tabIndex = 0; wrapper.setAttribute('role', 'region'); wrapper.setAttribute('aria-label', 'Facts kept in every context');
    const table = document.createElement('table'); table.className = 'study-table__table';
    const caption = document.createElement('caption'); caption.textContent = 'The information that must survive shortening'; table.append(caption);
    const head = document.createElement('thead'); const header = document.createElement('tr');
    for (const label of ['Kind', 'Exact statement']) { const th = document.createElement('th'); th.scope = 'col'; th.textContent = label; header.append(th); } head.append(header); table.append(head);
    const body = document.createElement('tbody');
    for (const fact of record.facts) { const row = document.createElement('tr'); const th = document.createElement('th'); th.scope = 'row'; th.textContent = fact.kind; const td = document.createElement('td'); td.textContent = fact.text; row.append(th, td); body.append(row); } table.append(body); wrapper.append(table);
    el('fact-view').replaceChildren(wrapper);
  }
  function renderProjection() {
    const markdown = renderMarkdown(active); el('markdown').textContent = markdown;
    try {
      compiled = compileContext(active, el('purpose').value, Number(el('budget').value));
      const enough = compiled.status === 'READY';
      el('budget-result').textContent = enough ? `The complete selected view fits: ${compiled.requiredBytes.toLocaleString()} of ${compiled.budgetBytes.toLocaleString()} bytes.` : `Insufficient budget: this view needs ${compiled.requiredBytes.toLocaleString()} bytes. Increase the budget or choose a narrower source record. No partial rule is returned.`;
      el('context').textContent = enough ? compiled.text : JSON.stringify({ status: compiled.status, required_bytes: compiled.requiredBytes, budget_bytes: compiled.budgetBytes }, null, 2);
      el('sizes').textContent = `Full Markdown: ${byteCount(markdown).toLocaleString()} bytes. Selected context: ${compiled.requiredBytes.toLocaleString()} bytes before the budget check.`;
      el('omissions').textContent = compiled.omissions.length ? 'Omitted from this operating view: purpose, rationale and example. Choose “Explain or change the decision” when those are needed. Every supplied fact remains.' : 'This view includes all facts and all three explanatory sections.';
      el('download-context').disabled = !enough;
    } catch (error) {
      compiled = null; el('budget-result').textContent = error.message; el('context').textContent = ''; el('download-context').disabled = true;
    }
  }
  function renderComparison() {
    try {
      const evidence = simulateEvidence(active, el('change').value, el('change-text').value);
      const result = compareEvidence(active, evidence);
      const titles = { UNKNOWN: 'Evidence is missing', CONFLICT: 'Resolve the source conflict', INVALID_EVIDENCE: 'Evidence does not meet the record structure', OUT_OF_SCOPE: 'Evidence belongs to a different record', RECHECK_SOURCE: 'Recheck the source revision', REVIEW_REQUIRED: 'Approval is still required', CHANGED: 'A declared field changed', REVIEW_NARRATIVE: 'Review the changed explanation', MATCHED_DECLARED_FIELDS: 'The declared fields match' };
      el('diff-heading').textContent = titles[result.status]; el('diff-message').textContent = result.reason;
      const items = result.differences.map((difference) => { const li = document.createElement('li'); li.textContent = `${difference.field}: ${difference.before ?? '(absent)'} → ${difference.after ?? '(removed)'}`; return li; });
      el('diff-items').replaceChildren(...items);
      el('diff-json').textContent = JSON.stringify({ evidence, result, actual_runtime: 'NOT_TESTED' }, null, 2);
    } catch (error) { el('diff-heading').textContent = 'Cannot compare this change'; el('diff-message').textContent = error.message; el('diff-items').replaceChildren(); el('diff-json').textContent = ''; }
  }
  function refresh() {
    el('editor').value = JSON.stringify(active, null, 2); factTable(active); renderProjection();
    el('change').value = 'same'; el('change-field').hidden = true; renderComparison(); el('download-status').textContent = '';
  }
  function apply(value) { check(value); active = copy(value); announceError(''); refresh(); }
  function download(text, suffix, type) {
    const blob = new Blob([text], { type }); const url = URL.createObjectURL(blob); const link = document.createElement('a');
    link.href = url; link.download = `${active.id.replace(/[^a-zA-Z0-9._-]/g, '_')}${suffix}`; document.body.append(link); link.click(); link.remove(); setTimeout(() => URL.revokeObjectURL(url), 1000);
    el('download-status').textContent = `Prepared ${link.download}.`;
  }
  const response = await fetch(root.dataset.corpus, { credentials: 'omit' });
  if (!response.ok) throw new Error(`The examples could not be loaded (HTTP ${response.status}).`);
  const corpus = await response.json();
  if (corpus.synthetic !== true || !Array.isArray(corpus.records)) throw new Error('The example collection is not the expected synthetic corpus.');
  records = corpus.records; records.forEach(check);
  for (const record of records) { const option = document.createElement('option'); option.value = record.id; option.textContent = `${record.domain} · ${record.title}`; el('example').append(option); }
  const initial = records.find(record => record.id === 'SUP-COMM') ?? records[0];
  selectedId = initial.id;
  el('example').value = selectedId;
  apply(initial);
  el('example').addEventListener('change', () => { selectedId = el('example').value; apply(records.find((record) => record.id === selectedId)); });
  el('purpose').addEventListener('change', renderProjection); el('budget').addEventListener('input', renderProjection);
  el('apply').addEventListener('click', () => { try { apply(JSON.parse(el('editor').value)); } catch (error) { announceError(`${error.message} The last valid record remains active.`); } });
  el('reset').addEventListener('click', () => apply(records.find((record) => record.id === selectedId)));
  el('import').addEventListener('change', async () => {
    const file = el('import').files[0]; if (!file) return;
    try { if (file.size > 200000) throw new Error('The selected file exceeds 200 KB.'); apply(JSON.parse(await file.text())); el('editor-details').open = true; }
    catch (error) { announceError(`${error.message} The last valid record remains active.`); }
    finally { el('import').value = ''; }
  });
  el('change').addEventListener('change', () => { el('change-field').hidden = el('change').value !== 'change_fact'; el('change-text').value = 'This candidate condition requires manual review for every case.'; });
  el('compare').addEventListener('click', renderComparison);
  el('download-md').addEventListener('click', () => download(renderMarkdown(active), '.md', 'text/markdown;charset=utf-8'));
  el('download-context').addEventListener('click', () => { if (compiled?.status === 'READY') download(compiled.text, '.context.txt', 'text/plain;charset=utf-8'); });
  el('download-json').addEventListener('click', () => download(`${JSON.stringify(active, null, 2)}\n`, '.json', 'application/json'));
  el('load-state').textContent = ''; el('load-state').hidden = true; el('controls').hidden = false;
}
if (typeof document !== 'undefined') {
  const root = document.getElementById('dc-workbench');
  if (root) mount(root).catch((error) => { document.getElementById('dc-load-state').textContent = `${error.message} Refresh to try again, or read the linked study and source records.`; });
}
