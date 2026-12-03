#!/usr/bin/env node
/** Reproduce the synthetic documentation-contract benchmark with Node only. */
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { resolve, dirname } from 'node:path';
import {
  AS_OF, validateContract, contractProjection, flattenFacts, stableStringify,
  makeSnapshot, compareEvidence, evaluateRule, renderFullMarkdown,
  renderCompactMarkdown, renderContractJSON, parseContractMarkdown,
  serializeRepresentations, buildTaskBundle, countText, assessSourceChange,
} from '../assets/js/documentation-research-core.mjs';

const ROOT = fileURLToPath(new URL('../', import.meta.url));
const DATA = resolve(ROOT, 'datasets/documentation-research/v1');
const checkOnly = process.argv.includes('--check');
const clone = value => JSON.parse(JSON.stringify(value));
const digest = value => createHash('sha256').update(value).digest('hex');
const round = value => Math.round(value * 1e6) / 1e6;
const read = name => JSON.parse(readFileSync(resolve(DATA, name), 'utf8'));
const corpus = read('corpus.json');
const scenarios = read('scenarios.json').cases;
const changes = read('changes.json').events;
const tasks = read('tasks.json').tasks;
const index = new Map(corpus.records.map(record => [record.id, record]));
const outputs = new Map();

if (index.size !== corpus.records.length) throw new Error('Duplicate corpus IDs.');
for (const record of corpus.records) {
  const errors = validateContract(record);
  if (errors.length) throw new Error(`${record.id}: ${errors.join(' ')}`);
  for (const id of record.dependencies) if (!index.has(id)) throw new Error(`${record.id}: unknown dependency ${id}.`);
}

function setPath(target, path, value, remove = false) {
  const parts = path.split('.');
  if (parts.some(part => ['__proto__', 'prototype', 'constructor'].includes(part))) throw new Error('Unsafe fixture path.');
  let cursor = target;
  for (const part of parts.slice(0, -1)) {
    if (!cursor || typeof cursor[part] !== 'object') throw new Error(`Unknown fixture path: ${path}`);
    cursor = cursor[part];
  }
  if (remove) delete cursor[parts.at(-1)];
  else cursor[parts.at(-1)] = clone(value);
}

function applyPatch(target, patch = {}, deletes = []) {
  for (const [path, value] of Object.entries(patch)) setPath(target, path, value);
  for (const path of deletes) setPath(target, path, null, true);
  return target;
}

function evaluateCase(record, scenario) {
  if (scenario.target === 'rule') return evaluateRule(record, scenario.input);
  const snapshot = applyPatch(makeSnapshot(record), scenario.snapshot_patch, scenario.snapshot_delete);
  if (scenario.snapshot_state) snapshot.state = scenario.snapshot_state;
  return compareEvidence(record, snapshot);
}

function matchesExpected(actual, expected) {
  return Object.entries(expected).every(([key, value]) => stableStringify(actual[key]) === stableStringify(value));
}

const serializers = {
  full_markdown: { render: renderFullMarkdown, parse: parseContractMarkdown },
  concise_markdown: { render: renderCompactMarkdown, parse: parseContractMarkdown },
  contract_json: { render: renderContractJSON, parse: JSON.parse },
};
const serialized = serializeRepresentations(corpus.records);
const representationFiles = { full_markdown: 'representations/full.md', concise_markdown: 'representations/concise.md', contract_json: 'representations/contracts.json' };
for (const [name, text] of Object.entries(serialized)) outputs.set(representationFiles[name], text);

const scenarioResults = [];
const factResults = [];
const representationResults = {};
for (const [name, functions] of Object.entries(serializers)) {
  const parsed = new Map();
  let expectedFacts = 0;
  let retainedFacts = 0;
  for (const record of corpus.records) {
    const restored = functions.parse(functions.render(record));
    parsed.set(record.id, restored);
    const facts = flattenFacts(contractProjection(record));
    const actual = new Map(flattenFacts(restored));
    const checks = facts.map(([path, value]) => ({ path, expected: value, actual: actual.get(path), passed: actual.get(path) === value }));
    expectedFacts += checks.length;
    retainedFacts += checks.filter(check => check.passed).length;
    factResults.push({ representation: name, contract_id: record.id, expected: checks.length, retained: checks.filter(check => check.passed).length, failed_fields: checks.filter(check => !check.passed) });
  }
  let passed = 0;
  for (const scenario of scenarios) {
    if (!parsed.has(scenario.contract_id)) throw new Error(`Unknown scenario contract ${scenario.contract_id}.`);
    const actual = evaluateCase(parsed.get(scenario.contract_id), scenario);
    const success = matchesExpected(actual, scenario.expected);
    if (success) passed++;
    scenarioResults.push({ representation: name, id: scenario.id, contract_id: scenario.contract_id, kind: scenario.kind, target: scenario.target, expected: scenario.expected, actual, passed: success });
  }
  const counts = countText(serialized[name]);
  representationResults[name] = {
    file: representationFiles[name], sha256: digest(serialized[name]), ...counts,
    bytes_vs_full: round(counts.utf8_bytes / countText(serialized.full_markdown).utf8_bytes),
    critical_declared_facts: { retained: retainedFacts, expected: expectedFacts },
    reference_cases: { passed, total: scenarios.length },
  };
}

const selectionResults = [];
for (const task of tasks) {
  const bundle = buildTaskBundle(corpus.records, task.query);
  const expected = new Set(task.expected_ids);
  const actual = new Set(bundle.selected_ids);
  const truePositive = [...actual].filter(id => expected.has(id)).length;
  const falsePositive = [...actual].filter(id => !expected.has(id)).length;
  const falseNegative = [...expected].filter(id => !actual.has(id)).length;
  const path = `representations/tasks/${task.id}.md`;
  const fullPath = `representations/tasks/${task.id}-full.md`;
  const fullText = corpus.records.filter(record => actual.has(record.id)).map(renderFullMarkdown).join('\n\n---\n\n') + (actual.size ? '\n' : '');
  outputs.set(path, bundle.markdown);
  outputs.set(fullPath, fullText);
  selectionResults.push({
    id: task.id, query: task.query, expected_ids: task.expected_ids, selected_ids: bundle.selected_ids,
    dependency_ids: bundle.dependency_ids, missing_ids: bundle.missing_ids, status: bundle.status,
    passed: bundle.status === 'READY' && falsePositive === 0 && falseNegative === 0,
    relevant_selected: truePositive, irrelevant_selected: falsePositive, relevant_missing: falseNegative,
    ...countText(bundle.markdown),
    bytes_vs_complete_concise_corpus: round(countText(bundle.markdown).utf8_bytes / representationResults.concise_markdown.utf8_bytes),
    file: path, sha256: digest(bundle.markdown),
    full_file: fullPath, full_sha256: digest(fullText), full_utf8_bytes: countText(fullText).utf8_bytes, full_words: countText(fullText).words,
    compact_bytes_vs_same_selected_full_records: round(countText(bundle.markdown).utf8_bytes / countText(fullText).utf8_bytes),
  });
}

function changeEnvelopes(reference, event) {
  const change = event.change;
  const beforeRecord = clone(reference);
  if (change.source_scope) Object.assign(beforeRecord.scope, change.source_scope);
  const afterRecord = applyPatch(clone(beforeRecord), change.patch, change.delete_fields);
  const envelope = record => ({ scope: clone(record.scope), source_revision: record.source.revision, state: 'available', record, text: renderFullMarkdown(record) });
  const before = envelope(beforeRecord);
  if (change.delete_record) return { before, after: null };
  const after = envelope(afterRecord);
  if (change.after_state) after.state = change.after_state;
  if (change.source_revision) after.source_revision = change.source_revision;
  if (change.conflicting_candidate_patch) after.candidates = [clone(afterRecord), applyPatch(clone(afterRecord), change.conflicting_candidate_patch)];
  switch (change.text_transform) {
    case undefined: break;
    case 'trailing_newline': after.text += '\n'; break;
    case 'line_endings': after.text = after.text.replaceAll('\n', '\r\n'); break;
    case 'extra_blank_lines': after.text = after.text.replaceAll('\n\n', '\n\n\n'); break;
    case 'trailing_spaces': after.text = after.text.replaceAll('\n', '  \n'); break;
    default: throw new Error(`Unknown text transform ${change.text_transform}.`);
  }
  return { before, after };
}

const changeResults = [];
const detectorResults = {};
for (const method of ['checksum', 'structured', 'hybrid']) {
  let tp = 0, fp = 0, fn = 0, tn = 0;
  const missed = [], extra = [];
  const categories = {};
  for (const event of changes) {
    const reference = index.get(event.contract_id);
    if (!reference) throw new Error(`Unknown change contract ${event.contract_id}.`);
    const { before, after } = changeEnvelopes(reference, event);
    const beforeHash = digest(stableStringify(before));
    const afterHash = digest(stableStringify(after));
    const prediction = assessSourceChange(reference, before, after, { method, changed: beforeHash !== afterHash });
    const expected = event.expected.requires_review;
    const actual = prediction.alert;
    const outcome = expected ? actual ? 'true_positive' : 'false_negative' : actual ? 'false_positive' : 'true_negative';
    if (outcome === 'true_positive') tp++;
    if (outcome === 'false_positive') { fp++; extra.push(event.id); }
    if (outcome === 'false_negative') { fn++; missed.push(event.id); }
    if (outcome === 'true_negative') tn++;
    const category = categories[event.category] ??= { total: 0, review_required: 0, alerts: 0, correct: 0 };
    category.total++; category.review_required += Number(expected); category.alerts += Number(actual); category.correct += Number(expected === actual);
    changeResults.push({ method, id: event.id, contract_id: event.contract_id, category: event.category, expected: event.expected, prediction, outcome, before_sha256: beforeHash, after_sha256: afterHash });
  }
  detectorResults[method] = {
    true_positive: tp, false_positive: fp, false_negative: fn, true_negative: tn,
    precision: tp + fp ? round(tp / (tp + fp)) : null,
    recall: tp + fn ? round(tp / (tp + fn)) : null,
    review_candidates: tp + fp,
    missed_event_ids: missed, extra_review_event_ids: extra, categories,
  };
}

const inputFiles = ['corpus.json', 'scenarios.json', 'changes.json', 'tasks.json'];
const sourceHashes = Object.fromEntries(inputFiles.map(name => [name, digest(readFileSync(resolve(DATA, name)))]));
sourceHashes['assets/js/documentation-research-core.mjs'] = digest(readFileSync(resolve(ROOT, 'assets/js/documentation-research-core.mjs')));
sourceHashes['scripts/benchmark_documentation.mjs'] = digest(readFileSync(fileURLToPath(import.meta.url)));

const allPassed = scenarioResults.every(item => item.passed) && factResults.every(item => item.retained === item.expected) && selectionResults.every(item => item.passed);
const results = {
  meta: { ...corpus.meta, source_path: 'datasets/documentation-research/v1/results.json' },
  benchmark: 'Documentation Contracts Under Change', version: '1.0', as_of: AS_OF,
  scope: 'Deterministic author-created synthetic contract and change-triage experiment. No LLM, human-subject study, production system, latency, cost, or productivity measurement.',
  oracle_boundary: 'Literal fixture expectations are separate from evaluated functions. Authors created both; there is no independent external review, hidden holdout, or statistical population claim.',
  counts: { contracts: corpus.records.length, domains: new Set(corpus.records.map(record => record.domain)).size, scenarios: scenarios.length, changes: changes.length, context_tasks: tasks.length },
  word_count_method: "Unicode letter/number groups; internal apostrophes and hyphens are retained. This is not a tokenizer.",
  representations: representationResults,
  fidelity_boundary: 'All three serializations use a fixed declared-field grammar. Retention concerns declared contract facts only; omitted narrative may contain unmodeled meaning. Case counts are regression outcomes, not language understanding accuracy.',
  selection: {
    boundary: 'Exact task IDs and scope are supplied. Required dependency expansion is measured separately from equal-scope compaction; this is not a retrieval-quality benchmark. Every task includes a full-prose file for the same selected record IDs.',
    passed: selectionResults.filter(item => item.passed).length, total: selectionResults.length,
    relevant_selected: selectionResults.reduce((sum, item) => sum + item.relevant_selected, 0),
    relevant_missing: selectionResults.reduce((sum, item) => sum + item.relevant_missing, 0),
    irrelevant_selected: selectionResults.reduce((sum, item) => sum + item.irrelevant_selected, 0),
    task_results: selectionResults,
  },
  change_detection: {
    unit: 'One source change event affecting one declared contract. True means a change needs a review for the target scope; alerts are review candidates, not proof that policy must change.',
    checksum_definition: 'SHA-256 of the source envelope: text, parsed contract, scope, source revision, evidence state, and conflicting candidates when present.',
    required_reviews: changes.filter(event => event.expected.requires_review).length,
    no_review_required: changes.filter(event => !event.expected.requires_review).length,
    detectors: detectorResults,
    uncertainty: 'The chosen class mix fixes these precision values. Counts do not estimate production prevalence or give a statistical performance claim.',
  },
  verification: { representation_cases_and_selection_passed: allPassed, runtime_behavior: 'NOT_TESTED', authoring_and_migration_effort: 'NOT_MEASURED' },
  source_sha256: sourceHashes,
};

const withMeta = (name, data) => ({ meta: { ...corpus.meta, source_path: `datasets/documentation-research/v1/${name}` }, ...data });
outputs.set('results.json', JSON.stringify(results, null, 2) + '\n');
outputs.set('results-scenarios.json', JSON.stringify(withMeta('results-scenarios.json', { cases: scenarioResults }), null, 2) + '\n');
outputs.set('results-facts.json', JSON.stringify(withMeta('results-facts.json', { records: factResults }), null, 2) + '\n');
outputs.set('results-changes.json', JSON.stringify(withMeta('results-changes.json', { events: changeResults }), null, 2) + '\n');
outputs.set('results.md', [
  '# Documentation Contracts Under Change: v1 results',
  '',
  'Synthetic deterministic experiment, dated 3 December 2026. No LLM or human performance was measured. The exact source hashes and per-case outcomes are available in the JSON files.',
  '',
  '## Equal-scope representations',
  '',
  '| Representation | UTF-8 bytes | Word groups | Declared facts retained | Reference cases passed |',
  '| --- | ---: | ---: | ---: | ---: |',
  ...Object.entries(representationResults).map(([name, value]) => `| ${name} | ${value.utf8_bytes} | ${value.words} | ${value.critical_declared_facts.retained}/${value.critical_declared_facts.expected} | ${value.reference_cases.passed}/${value.reference_cases.total} |`),
  '',
  'These views contain the same declared contracts. Full Markdown also contains useful rationale, examples, and limits. The omitted prose is not claimed to be semantically redundant. JSON is minified; human-readable fenced JSON is a separate UI format.',
  '',
  '## Source change triage',
  '',
  '| Detector | Relevant alerts | Extra reviews | Missed relevant changes | Correctly ignored | Precision | Recall |',
  '| --- | ---: | ---: | ---: | ---: | ---: | ---: |',
  ...Object.entries(detectorResults).map(([name, value]) => `| ${name} | ${value.true_positive} | ${value.false_positive} | ${value.false_negative} | ${value.true_negative} | ${(100 * value.precision).toFixed(1)}% | ${(100 * value.recall).toFixed(1)}% |`),
  '',
  'The structured detector misses four meaningful prose-only changes. The hybrid escalates unknown text edits, including eight benign edits. The checksum detects every changed source envelope but also asks for review of four unrelated scopes. Precision depends on this deliberately balanced event mixture.',
  '',
  '## Task selection',
  '',
  `${selectionResults.filter(item => item.passed).length}/${selectionResults.length} explicit-ID tasks included their expected dependency sets. This is deterministic graph expansion, not semantic search. Task bundles contain fewer contracts and must not be called a lossless replacement for the whole corpus.`,
  '',
  '## Reproduce',
  '',
  '```sh', 'node scripts/benchmark_documentation.mjs', 'node scripts/benchmark_documentation.mjs --check', 'node --test tests/documentation_research.test.mjs', '```',
  '',
  'Exact tokenizer measurements, when present in token-results.json, are a separate reproducible step. Byte and word counts here are not token estimates.',
  '',
].join('\n'));

const differences = [];
for (const [relative, content] of outputs) {
  const path = resolve(DATA, relative);
  if (existsSync(path) && readFileSync(path, 'utf8') === content) continue;
  if (checkOnly) differences.push(relative);
  else { mkdirSync(dirname(path), { recursive: true }); writeFileSync(path, content); }
}
if (differences.length) {
  console.error(`Generated benchmark outputs differ: ${differences.join(', ')}`);
  process.exitCode = 1;
} else if (!allPassed) {
  console.error('A representation, reference case, or task selection check failed. Inspect the raw results.');
  process.exitCode = 1;
} else {
  console.log(JSON.stringify({ mode: checkOnly ? 'check' : 'write', contracts: corpus.records.length, reference_cases_per_representation: scenarios.length, source_changes: changes.length, context_tasks: tasks.length, all_contract_checks_passed: allPassed, detector_counts: Object.fromEntries(Object.entries(detectorResults).map(([key, value]) => [key, { tp: value.true_positive, fp: value.false_positive, fn: value.false_negative, tn: value.true_negative }])) }, null, 2));
}
