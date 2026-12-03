let makeSnapshot;
let compareEvidence;
let evaluateRule;
let renderFullMarkdown;
let renderCompactMarkdown;

const root = document.getElementById('documentation-workbench');
const element = (name) => document.getElementById(`dw-${name}`);
const clone = (value) => JSON.parse(JSON.stringify(value));
const display = (value) => value === undefined ? 'Not supplied' : value === null ? 'None' : typeof value === 'string' ? value : JSON.stringify(value);
const byteCount = (text) => new TextEncoder().encode(text).length;
const numberFormat = new Intl.NumberFormat('en');
const operators = new Set(['>=', '>', '<=', '<', '==', '!=']);

let records = [];
let record;
let snapshot;
let candidateDocument;
let asOf = '2026-12-03';
let lastComparison;

function tableRow(cells, heading = true) {
  const row = document.createElement('tr');
  cells.forEach((value, index) => {
    const cell = document.createElement(index === 0 && heading ? 'th' : 'td');
    if (index === 0 && heading) cell.scope = 'row';
    cell.textContent = display(value);
    row.append(cell);
  });
  return row;
}

function setError(name, message) {
  const target = element(name);
  target.textContent = message;
  target.hidden = !message;
}

function numericInput(raw) {
  const normalized = raw.trim();
  if (!normalized || normalized.length > 40 || !/^\d+(?:\.\d+)?$/.test(normalized)) {
    throw new Error('Enter a non-negative plain decimal, without commas, exponents or a sign.');
  }
  // Keep the literal decimal for the shared exact-decimal evaluator.
  return normalized;
}

function thresholdInput(raw) {
  const literal = numericInput(raw);
  const canonical = (text) => {
    const [whole, fraction = ''] = text.split('.');
    const head = whole.replace(/^0+(?=\d)/, '');
    const tail = fraction.replace(/0+$/, '');
    return head + (tail ? `.${tail}` : '');
  };
  const numeric = Number(literal);
  // Match the fixture's number type only when its decimal survives conversion.
  return Number.isFinite(numeric) && canonical(String(numeric)) === canonical(literal)
    ? numeric : literal;
}

function sourceDocumentFor(candidate) {
  const result = clone(record);
  result.scope = clone(candidate.scope);
  result.rule = clone(candidate.rule);
  result.exception = clone(candidate.exception);
  result.source.revision = candidate.source_revision;
  return result;
}

function resetCandidate() {
  snapshot = makeSnapshot(record);
  candidateDocument = clone(record);
}

function describeChange() {
  const mode = element('change').value;
  const field = element('value-field');
  const input = element('change-value');
  const settings = {
    threshold: {
      label: `Candidate threshold (${record.rule.unit})`,
      value: String(record.rule.threshold + Math.max(1, Math.abs(record.rule.threshold) * 0.5)),
      help: `Reference threshold: ${record.rule.threshold} ${record.rule.unit}. Use a decimal point.`,
      description: 'Keep the original rule and change the threshold in a candidate snapshot.',
      inputMode: 'decimal',
    },
    operator: {
      label: 'Candidate comparison operator',
      value: record.rule.operator === '>=' ? '>' : '>=',
      help: 'Supported operators: >=, >, <=, <, == and !=.',
      description: 'A boundary change can affect values exactly at the threshold even when the number stays the same.',
      inputMode: 'text',
    },
    unit: {
      label: 'Candidate unit',
      value: record.rule.unit === 'EUR' ? 'USD' : 'different-unit',
      help: `Reference unit: ${record.rule.unit}. No unit conversion is inferred.`,
      description: 'The same numeric value can mean something different when its unit changes.',
      inputMode: 'text',
    },
    scope: {
      label: 'Candidate market or scope',
      value: record.scope.market === 'DE' ? 'FR' : 'different-scope',
      help: `Reference scope: ${record.scope.market}. Scope labels match exactly.`,
      description: 'Evidence from another scope may not be valid evidence for this rule.',
      inputMode: 'text',
    },
    prose: {
      label: 'Candidate note outside the rule fields',
      value: 'Escalate this case to the owner before applying the rule.',
      help: 'This changes the source note while leaving modeled fields unchanged.',
      description: 'A structured field check cannot interpret every change in free text. Inspect the source text as well.',
      inputMode: 'text',
    },
  };
  const notes = {
    unchanged: 'Compare an unchanged synthetic snapshot with its reference. Matching fields do not establish runtime correctness.',
    exception: record.exception ? `Remove the exception for ${record.exception.field}. The original record keeps it.` : 'This record has no exception to remove. Choose another change or another record.',
    missing: 'Mark the source as unavailable. The checker must ignore the retained reference values and show missing evidence.',
    stale: 'Use a source revision that differs from the reference. Old or mismatched evidence cannot support a current claim.',
    conflict: 'Mark the source as conflicting. A conflict requires resolution before its content can be trusted.',
  };
  field.hidden = !settings[mode];
  input.required = Boolean(settings[mode]);
  input.disabled = !settings[mode];
  input.removeAttribute('aria-invalid');
  if (settings[mode]) {
    element('value-label').textContent = settings[mode].label;
    input.value = settings[mode].value;
    input.inputMode = settings[mode].inputMode;
    element('value-help').textContent = settings[mode].help;
  }
  element('change-help').textContent = settings[mode]?.description ?? notes[mode];
  setError('input-error', '');
}

function selectRecord() {
  record = records.find((item) => item.id === element('record').value);
  if (!record) throw new Error('The selected record is unavailable.');
  resetCandidate();
  element('record-summary').textContent = record.prose.purpose;
  const exceptionText = record.exception
    ? `${record.exception.field} = ${display(record.exception.equals)}: ${record.exception.result}`
    : 'No exception defined';
  const facts = [
    ['Rule ID and domain', `${record.id} · ${record.domain}`],
    ['Scope', `Market: ${record.scope.market}; environment: ${record.scope.environment}; release: ${record.scope.release}`],
    ['Exact condition', `${record.rule.field} ${record.rule.operator} ${record.rule.threshold} ${record.rule.unit}`],
    ['When the condition matches', record.rule.on_match],
    ['When it does not match', record.rule.on_miss],
    ['Exception', exceptionText],
    ['Dependencies', record.dependencies.length ? record.dependencies.join(', ') : 'None declared'],
    ['Owner', record.owner],
    ['Reference source', `${record.source.id} · revision ${record.source.revision}`],
    ['Dates', `Effective from ${record.effective_from}; review by ${record.review_by}`],
  ];
  element('facts').replaceChildren(...facts.map((row) => tableRow(row)));
  const full = renderFullMarkdown(record);
  const compact = renderCompactMarkdown(record);
  element('markdown').textContent = full;
  element('compact').textContent = compact;
  const fullBytes = byteCount(full);
  const compactBytes = byteCount(compact);
  const delta = fullBytes - compactBytes;
  element('size-comparison').textContent = `Readable Markdown: ${numberFormat.format(fullBytes)} bytes. Compact context: ${numberFormat.format(compactBytes)} bytes. The compact view is ${numberFormat.format(Math.abs(delta))} bytes ${delta >= 0 ? 'smaller' : 'larger'} for this record.`;
  element('change').value = 'unchanged';
  element('scenario-value').value = String(record.rule.threshold);
  element('scenario-label').textContent = `${record.rule.field} (${record.rule.unit})`;
  element('scenario-exception').value = 'no';
  element('scenario-exception').disabled = !record.exception;
  element('download-status').textContent = '';
  describeChange();
  renderComparison();
}

function compareCandidate(event) {
  event?.preventDefault();
  const mode = element('change').value;
  const input = element('change-value');
  setError('input-error', '');
  input.removeAttribute('aria-invalid');
  try {
    const next = makeSnapshot(record);
    let nextDocument = clone(record);
    if (mode === 'threshold') next.rule.threshold = thresholdInput(input.value);
    else if (mode === 'operator') {
      const value = input.value.trim();
      if (!operators.has(value)) throw new Error('Choose a supported operator: >=, >, <=, <, == or !=.');
      next.rule.operator = value;
    } else if (mode === 'unit') {
      const value = input.value.trim();
      if (!value) throw new Error('Enter an explicit unit. The tool does not infer one.');
      next.rule.unit = value;
    } else if (mode === 'scope') {
      const value = input.value.trim();
      if (!value) throw new Error('Enter an explicit scope. Empty text is not a wildcard.');
      next.scope.market = value;
    } else if (mode === 'exception') {
      if (!record.exception) throw new Error('This record has no exception to remove. Choose another change.');
      next.exception = null;
    } else if (mode === 'missing') next.state = 'missing';
    else if (mode === 'stale') next.source_revision = `${record.source.revision}-older`;
    else if (mode === 'conflict') next.state = 'conflict';
    else if (mode === 'prose') {
      const value = input.value.trim();
      if (!value) throw new Error('Enter the candidate note.');
      nextDocument.prose.note = value;
    }
    if (mode !== 'prose') nextDocument = sourceDocumentFor(next);
    snapshot = next;
    candidateDocument = nextDocument;
    renderComparison();
  } catch (error) {
    setError('input-error', `${error.message} The last valid comparison remains below.`);
    input.setAttribute('aria-invalid', 'true');
  }
}

function renderComparison() {
  lastComparison = compareEvidence(record, snapshot, { asOf });
  const proseChanged = renderFullMarkdown(record) !== renderFullMarkdown(candidateDocument)
    && JSON.stringify(record.prose) !== JSON.stringify(candidateDocument.prose);
  const descriptions = {
    CONFIG_ALIGNED: ['Modeled fields match', 'The available snapshot matches the reference for the checked fields. This does not verify actual runtime behavior.'],
    DRIFT_DETECTED: ['A modeled difference needs review', 'At least one checked field differs. Check the approved intent and the candidate evidence before deciding which one needs correction.'],
    UNVERIFIED: ['Evidence is insufficient', 'A current comparison cannot be established from the supplied evidence. Do not turn missing or outdated evidence into an approved rule.'],
    SOURCE_CONFLICT: ['Conflicting evidence needs an owner', 'The available sources disagree. Keep the conflict visible until an authorized owner resolves it.'],
    OUT_OF_SCOPE: ['This evidence belongs to a different scope', 'Check the market, environment and release. Evidence for another scope cannot confirm this record.'],
  };
  const [title, explanation] = descriptions[lastComparison.status] ?? ['Unknown evidence state', 'The checker returned an unsupported state. Inspect the output before using it.'];
  element('result-title').textContent = proseChanged ? 'Modeled fields match; the source note changed' : title;
  const reasons = lastComparison.reasons?.length ? ` ${lastComparison.reasons.join(' ')}` : '';
  element('result-text').textContent = (proseChanged
    ? 'The field comparison cannot explain this prose change. Review the changed note before treating the reference as current.'
    : explanation) + reasons;
  const isAligned = lastComparison.status === 'CONFIG_ALIGNED' && !proseChanged;
  element('result').className = `callout ${isAligned ? 'callout--note' : 'callout--important'}`;
  const differences = lastComparison.differences.map((item) => [item.path, item.expected, item.actual]);
  if (proseChanged) differences.push(['prose.note (outside the modeled rule)', record.prose.note, candidateDocument.prose.note]);
  element('differences').replaceChildren(...differences.map((row) => tableRow(row)));
  element('diff-region').hidden = differences.length === 0;
  element('detector-note').textContent = proseChanged
    ? 'Source text comparison: changed. Structured rule comparison: unchanged. This is a deliberate blind-spot example: fields alone cannot capture every business meaning in prose.'
    : `Reference date for this synthetic check: ${asOf}. A field comparison reports the limits of the supplied evidence; it does not choose a new business policy.`;
  element('inspection').textContent = JSON.stringify({
    reference_id: record.id,
    comparison_date: asOf,
    candidate_snapshot: snapshot,
    ...(proseChanged ? { candidate_note: candidateDocument.prose.note, source_text_changed: true } : {}),
    check: lastComparison,
  }, null, 2);
  renderScenario();
}

function renderScenario(event) {
  event?.preventDefault();
  setError('scenario-error', '');
  element('scenario-value').removeAttribute('aria-invalid');
  try {
    const value = numericInput(element('scenario-value').value);
    const input = {
      ...record.scope,
      value,
      unit: record.rule.unit,
      exception: record.exception ? (element('scenario-exception').value === 'yes' ? record.exception.equals : !record.exception.equals) : false,
    };
    const expected = evaluateRule(record, input);
    let candidateText = 'not evaluated because the evidence is missing, conflicting or unverified';
    if (snapshot.state === 'available' && !['UNVERIFIED', 'SOURCE_CONFLICT'].includes(lastComparison.status)) {
      const configured = evaluateRule(candidateDocument, input);
      candidateText = configured.result ?? configured.status;
    }
    element('scenario-output').textContent = `Reference model: ${expected.result ?? expected.status}. Candidate model: ${candidateText}. These are single-rule outcomes; dependencies are not executed. Actual runtime: not tested.`;
  } catch (error) {
    setError('scenario-error', error.message);
    element('scenario-value').setAttribute('aria-invalid', 'true');
    element('scenario-output').textContent = 'No scenario result: correct the input first.';
  }
}

function download(text, filename, contentType) {
  const blob = new Blob([text], { type: contentType });
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = filename;
  document.body.append(link);
  link.click();
  link.remove();
  window.setTimeout(() => URL.revokeObjectURL(url), 1000);
  element('download-status').textContent = `${filename} prepared from the unchanged synthetic reference. Candidate edits are excluded.`;
}

async function start() {
  try {
    ({ makeSnapshot, compareEvidence, evaluateRule, renderFullMarkdown, renderCompactMarkdown } = await import('./documentation-research-core.mjs'));
    const response = await fetch(root.dataset.corpusUrl, { credentials: 'same-origin' });
    if (!response.ok) throw new Error(`The corpus could not be loaded (${response.status}).`);
    const corpus = await response.json();
    if (!Array.isArray(corpus.records) || !corpus.records.length) throw new Error('The corpus contains no records.');
    records = corpus.records;
    asOf = corpus.meta.as_of ?? '2026-12-03';
    element('record').replaceChildren(...records.map((item) => {
      const option = document.createElement('option');
      option.value = item.id;
      option.textContent = `${item.domain} — ${item.title}`;
      return option;
    }));
    element('record').addEventListener('change', selectRecord);
    element('change').addEventListener('change', describeChange);
    element('change-form').addEventListener('submit', compareCandidate);
    element('scenario-form').addEventListener('submit', renderScenario);
    element('reset').addEventListener('click', () => {
      element('change').value = 'unchanged';
      describeChange();
      resetCandidate();
      renderComparison();
    });
    element('download-record').addEventListener('click', () => download(
      `<!-- Synthetic research fixture. Not production policy. -->\n\n${renderFullMarkdown(record)}`,
      `${record.id.toLowerCase()}-reference.md`,
      'text/markdown;charset=utf-8',
    ));
    element('download-context').addEventListener('click', () => download(
      `<!-- Synthetic research fixture. Not production policy. -->\n\n${renderCompactMarkdown(record)}`,
      `${record.id.toLowerCase()}-context.md`,
      'text/markdown;charset=utf-8',
    ));
    selectRecord();
    element('interactive').hidden = false;
    element('loading').textContent = `${records.length} synthetic records loaded. All comparisons run in your browser.`;
  } catch (error) {
    element('loading').textContent = `${error.message} The study and corpus links remain available below.`;
    element('loading').setAttribute('role', 'alert');
  }
}

if (root) start();
