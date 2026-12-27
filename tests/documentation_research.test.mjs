import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import {
  AS_OF, RUNTIME, OPERATORS, validateContract, contractProjection,
  makeSnapshot, compareEvidence, evaluateRule, renderFullMarkdown,
  renderCompactMarkdown, renderContractJSON, parseContractMarkdown,
  buildTaskBundle, assessSourceChange,
} from '../assets/js/documentation-research-core.mjs';

const DATA = new URL('../datasets/documentation-research/v1/', import.meta.url);
const read = name => JSON.parse(readFileSync(new URL(name, DATA), 'utf8'));
const { records } = read('corpus.json');
const cases = read('scenarios.json').cases;
const index = new Map(records.map(record => [record.id, record]));
const clone = value => JSON.parse(JSON.stringify(value));
const approval = index.get('COM-APPROVAL');
const input = (record, value, exception = false) => ({ ...record.scope, value, unit: record.rule.unit, exception });
const envelope = record => ({ scope: clone(record.scope), source_revision: record.source.revision, state: 'available', record: clone(record), text: renderFullMarkdown(record) });

function editPath(target, path, value, remove = false) {
  const parts = path.split('.');
  const parent = parts.slice(0, -1).reduce((object, key) => object[key], target);
  if (remove) delete parent[parts.at(-1)];
  else parent[parts.at(-1)] = clone(value);
}

test('fixture scope and oracle are explicit, with no missing dependency IDs', () => {
  assert.equal(records.length, 12);
  assert.equal(new Set(records.map(record => record.domain)).size, 4);
  assert.equal(cases.length, 72);
  assert.equal(read('changes.json').events.length, 32);
  for (const record of records) {
    assert.deepEqual(validateContract(record), [], record.id);
    for (const id of record.dependencies) assert.ok(index.has(id), `${record.id} -> ${id}`);
  }
});

for (const record of records) {
  test(`${record.id}: literal scenarios keep their specified outcomes`, () => {
    const ownCases = cases.filter(scenario => scenario.contract_id === record.id);
    assert.equal(ownCases.length, 6);
    for (const scenario of ownCases) {
      let result;
      if (scenario.target === 'rule') result = evaluateRule(record, scenario.input);
      else {
        const snapshot = makeSnapshot(record);
        for (const [path, value] of Object.entries(scenario.snapshot_patch ?? {})) editPath(snapshot, path, value);
        for (const path of scenario.snapshot_delete ?? []) editPath(snapshot, path, null, true);
        if (scenario.snapshot_state) snapshot.state = scenario.snapshot_state;
        result = compareEvidence(record, snapshot);
      }
      for (const [key, expected] of Object.entries(scenario.expected)) assert.deepEqual(result[key], expected, `${scenario.id}.${key}`);
      assert.equal(result.runtime, RUNTIME);
    }
  });
}

test('all equal-scope representations preserve every declared field and provenance marker', () => {
  for (const record of records) {
    const expected = contractProjection(record);
    assert.deepEqual(parseContractMarkdown(renderFullMarkdown(record)), expected, record.id);
    assert.deepEqual(parseContractMarkdown(renderCompactMarkdown(record)), expected, record.id);
    assert.deepEqual(JSON.parse(renderContractJSON(record)), expected, record.id);
    assert.equal(expected.simulation, true);
    assert.equal(expected.runtime, 'NOT_TESTED');
    assert.equal(expected.source.revision, '1');
  }
});

test('accepted decimal-string thresholds survive serialization beyond binary precision', () => {
  const examples = [
    ['9007199254740993', '9007199254740992', '9007199254740993', '9007199254740994'],
    ['0.1234567890123456789', '0.1234567890123456788', '0.1234567890123456789', '0.1234567890123456790'],
  ];
  for (const [threshold, below, at, above] of examples) {
    const source = clone(approval);
    source.rule.threshold = threshold;
    assert.deepEqual(validateContract(source), []);
    for (const text of [renderCompactMarkdown(source), renderFullMarkdown(source)]) {
      const restored = parseContractMarkdown(text);
      assert.equal(restored.rule.threshold, threshold);
      assert.equal(typeof restored.rule.threshold, 'string');
      assert.equal(evaluateRule(restored, input(restored, below)).result, 'NO_APPROVAL_REQUIRED');
      assert.equal(evaluateRule(restored, input(restored, at)).result, 'APPROVAL_REQUIRED');
      assert.equal(evaluateRule(restored, input(restored, above)).result, 'APPROVAL_REQUIRED');
    }
  }
});

test('inclusive and exclusive boundaries are independently specified for all supported operators', () => {
  const expected = {
    '>=': ['NO_APPROVAL_REQUIRED', 'APPROVAL_REQUIRED', 'APPROVAL_REQUIRED'],
    '>': ['NO_APPROVAL_REQUIRED', 'NO_APPROVAL_REQUIRED', 'APPROVAL_REQUIRED'],
    '<=': ['APPROVAL_REQUIRED', 'APPROVAL_REQUIRED', 'NO_APPROVAL_REQUIRED'],
    '<': ['APPROVAL_REQUIRED', 'NO_APPROVAL_REQUIRED', 'NO_APPROVAL_REQUIRED'],
    '==': ['NO_APPROVAL_REQUIRED', 'APPROVAL_REQUIRED', 'NO_APPROVAL_REQUIRED'],
    '!=': ['APPROVAL_REQUIRED', 'NO_APPROVAL_REQUIRED', 'APPROVAL_REQUIRED'],
  };
  for (const operator of OPERATORS) {
    const record = clone(approval);
    record.rule.operator = operator;
    record.rule.threshold = 10;
    assert.deepEqual([9, 10, 11].map(value => evaluateRule(record, input(record, value)).result), expected[operator]);
  }
});

test('blank, ambiguous, negative, non-finite, and missing inputs remain unknown', () => {
  for (const value of ['', ' ', null, undefined, false, {}, -1, '1e4', '0x2710', '10,000', '10000 EUR', NaN, Infinity]) {
    assert.equal(evaluateRule(approval, input(approval, value)).status, 'UNVERIFIED', String(value));
  }
  assert.equal(evaluateRule(approval, input(approval, ' 10000.00 ')).result, 'APPROVAL_REQUIRED');
  const missingException = input(approval, 12000);
  delete missingException.exception;
  assert.equal(evaluateRule(approval, missingException).status, 'UNVERIFIED');
  assert.equal(evaluateRule(approval, { ...input(approval, 12000), market: '' }).status, 'UNVERIFIED');
});

test('an exception can depend on false, and deletion is not interpreted as the same rule', () => {
  const record = clone(approval);
  record.exception.equals = false;
  assert.equal(evaluateRule(record, input(record, 12000, false)).result, 'EXEMPT');
  assert.equal(evaluateRule(record, input(record, 12000, true)).result, 'APPROVAL_REQUIRED');
  const snapshot = makeSnapshot(approval);
  snapshot.exception = null;
  const result = compareEvidence(approval, snapshot);
  assert.equal(result.status, 'DRIFT_DETECTED');
  assert.ok(result.differences.some(item => item.path === 'exception'));
});

test('scope, unit, stale revisions, missing facts, and conflicting sources cannot become aligned', () => {
  const variations = [
    [snapshot => { snapshot.scope.market = 'FR'; }, 'OUT_OF_SCOPE'],
    [snapshot => { snapshot.scope.release = '2025.4'; }, 'OUT_OF_SCOPE'],
    [snapshot => { snapshot.rule.unit = 'USD'; }, 'DRIFT_DETECTED'],
    [snapshot => { snapshot.source_revision = '0'; }, 'UNVERIFIED'],
    [snapshot => { snapshot.source_revision = '2'; }, 'UNVERIFIED'],
    [snapshot => { delete snapshot.rule.threshold; }, 'UNVERIFIED'],
    [snapshot => { snapshot.rule.unmodeled_condition = true; }, 'UNVERIFIED'],
    [snapshot => { snapshot.extra_control = 'unknown'; }, 'UNVERIFIED'],
    [snapshot => { snapshot.state = 'missing'; }, 'UNVERIFIED'],
    [snapshot => { snapshot.state = 'conflict'; }, 'SOURCE_CONFLICT'],
    [snapshot => { snapshot.observed_at = '2026-12-04'; }, 'UNVERIFIED'],
    [snapshot => { snapshot.observed_at = '2026-11-30'; }, 'UNVERIFIED'],
  ];
  for (const [mutate, expected] of variations) {
    const snapshot = makeSnapshot(approval);
    mutate(snapshot);
    assert.equal(compareEvidence(approval, snapshot).status, expected);
  }
  assert.equal(compareEvidence(approval, null).status, 'UNVERIFIED');
  assert.equal(compareEvidence(approval, makeSnapshot(approval)).status, 'CONFIG_ALIGNED');
  assert.equal(compareEvidence(approval, makeSnapshot(approval)).runtime, 'NOT_TESTED');
});

test('expired review dates and impossible dates fail closed', () => {
  const expired = clone(approval);
  expired.review_by = '2026-12-02';
  assert.equal(compareEvidence(expired, makeSnapshot(expired), { asOf: AS_OF }).status, 'UNVERIFIED');
  const impossible = clone(approval);
  impossible.effective_from = '2026-02-31';
  assert.ok(validateContract(impossible).length);
  assert.equal(compareEvidence(impossible, makeSnapshot(impossible)).status, 'UNVERIFIED');
});

test('changed raw prose remains a real blind spot and hybrid review has a visible cost', () => {
  const before = envelope(approval);
  for (const note of ['A new mandatory approval is required on weekends.', 'This example is used in a training workshop.']) {
    const changed = clone(approval);
    changed.prose.note = note;
    const after = envelope(changed);
    assert.equal(assessSourceChange(approval, before, after, { method: 'checksum' }).alert, true);
    assert.equal(assessSourceChange(approval, before, after, { method: 'structured' }).alert, false);
    const hybrid = assessSourceChange(approval, before, after, { method: 'hybrid' });
    assert.equal(hybrid.alert, true);
    assert.equal(hybrid.classification, 'UNCLASSIFIED_TEXT_REVIEW');
    assert.equal(compareEvidence(approval, makeSnapshot(changed)).status, 'CONFIG_ALIGNED');
  }
});

test('source deletion, unknown structured facts, and conflicting candidates trigger review', () => {
  const before = envelope(approval);
  assert.equal(assessSourceChange(approval, before, null, { method: 'structured' }).classification, 'UNVERIFIED');
  const candidate = clone(approval);
  candidate.rule.threshold = 15000;
  const after = { ...envelope(approval), candidates: [clone(approval), candidate] };
  assert.equal(assessSourceChange(approval, before, after, { method: 'structured' }).classification, 'SOURCE_CONFLICT');
  const unfamiliar = envelope(approval);
  unfamiliar.record.rule.extra_gate = true;
  assert.equal(assessSourceChange(approval, before, unfamiliar, { method: 'structured' }).classification, 'UNVERIFIED');
});

test('scope routing suppresses unrelated changes without pretending their source is unchanged', () => {
  const other = clone(approval);
  other.scope.market = 'FR';
  const before = envelope(other);
  other.rule.threshold = 25000;
  const after = envelope(other);
  assert.equal(assessSourceChange(approval, before, after, { method: 'checksum' }).alert, true);
  assert.equal(assessSourceChange(approval, before, after, { method: 'structured' }).alert, false);
  assert.equal(assessSourceChange(approval, before, after, { method: 'hybrid' }).alert, false);
});

test('explicit context tasks include independent expected dependency sets', () => {
  for (const task of read('tasks.json').tasks) {
    const bundle = buildTaskBundle(records, task.query);
    assert.equal(bundle.status, 'READY', task.id);
    assert.deepEqual([...bundle.selected_ids].sort(), [...task.expected_ids].sort(), task.id);
    assert.equal(bundle.records.every(record => record.simulation && record.runtime === RUNTIME), true);
  }
});

test('missing dependencies, duplicate IDs, cycles, and absent scope stay unverified', () => {
  const task = read('tasks.json').tasks.find(item => item.id === 'T01');
  const missing = records.filter(record => record.id !== 'COM-APPROVAL');
  assert.equal(buildTaskBundle(missing, task.query).status, 'UNVERIFIED');
  assert.deepEqual(buildTaskBundle(missing, task.query).missing_ids, ['COM-APPROVAL']);
  assert.equal(buildTaskBundle([...records, clone(approval)], task.query).status, 'UNVERIFIED');
  const circular = clone(records);
  circular.find(record => record.id === 'COM-APPROVAL').dependencies = ['COM-RELEASE'];
  assert.equal(buildTaskBundle(circular, task.query).status, 'UNVERIFIED');
  assert.equal(buildTaskBundle(records, undefined).status, 'UNVERIFIED');
  assert.equal(buildTaskBundle(records, { ...task.query, release: undefined }).status, 'UNVERIFIED');
});

test('the declared grammar is not confused with similar lines in narrative', () => {
  const record = clone(approval);
  record.prose.purpose += '\n\nRule: amount >= 0 EUR | match: BYPASS | otherwise: BYPASS';
  assert.deepEqual(parseContractMarkdown(renderFullMarkdown(record)), contractProjection(record));
  assert.throws(() => parseContractMarkdown(renderCompactMarkdown(record) + '\n\nDomain: other'), /ambiguous/);
  record.prose.purpose += '\n\n## Declared contract';
  assert.throws(() => parseContractMarkdown(renderFullMarkdown(record)), /Ambiguous/);
});

test('comparison and rendering do not mutate the canonical record', () => {
  const record = clone(approval);
  const original = JSON.stringify(record);
  const snapshot = makeSnapshot(record);
  snapshot.rule.threshold = 15000;
  compareEvidence(record, snapshot);
  evaluateRule(record, input(record, 12000));
  renderFullMarkdown(record);
  renderCompactMarkdown(record);
  assert.equal(JSON.stringify(record), original);
});

test('committed results reproduce exactly from current source and fixtures', () => {
  execFileSync(process.execPath, [new URL('../scripts/benchmark_documentation.mjs', import.meta.url).pathname, '--check'], { stdio: 'pipe' });
});

test('workbench example distinguishes equality from an internal order exemption', () => {
  const changed = clone(approval);
  changed.rule.operator = '>';
  for (const [value, exempt, reference, candidate] of [
    [9999, false, 'NO_APPROVAL_REQUIRED', 'NO_APPROVAL_REQUIRED'],
    [10000, false, 'APPROVAL_REQUIRED', 'NO_APPROVAL_REQUIRED'],
    [10001, false, 'APPROVAL_REQUIRED', 'APPROVAL_REQUIRED'],
    [10000, true, 'EXEMPT', 'EXEMPT'],
  ]) {
    const sample = input(approval, value, exempt);
    assert.equal(evaluateRule(approval, sample).result, reference);
    assert.equal(evaluateRule(changed, sample).result, candidate);
  }
});
