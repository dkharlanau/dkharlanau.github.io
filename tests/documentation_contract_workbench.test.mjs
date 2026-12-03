import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { validateRecord, renderMarkdown, renderContext, compileContext, compareEvidence, simulateEvidence, byteCount } from '../assets/js/documentation-contract-workbench.mjs';
const corpus = JSON.parse(readFileSync(new URL('../datasets/documentation-contracts/corpus.json', import.meta.url), 'utf8'));
const source = corpus.records[0];
const clone = (value) => JSON.parse(JSON.stringify(value));

test('every synthetic record validates and every full fact survives either projection', () => {
  for (const record of corpus.records) {
    assert.deepEqual(validateRecord(record), []);
    for (const fact of record.facts) {
      assert.ok(renderMarkdown(record).includes(fact.text), fact.id);
      assert.ok(renderContext(record, 'operate').includes(fact.text), fact.id);
      assert.ok(renderContext(record, 'explain').includes(fact.text), fact.id);
    }
  }
});
test('explanatory context is deliberately retained only for explanation tasks', () => {
  assert.ok(!renderContext(source, 'operate').includes(source.context.rationale));
  assert.ok(renderContext(source, 'explain').includes(source.context.rationale));
});
test('exact byte boundary succeeds; one byte less refuses without partial text', () => {
  const size = byteCount(renderContext(source));
  assert.equal(compileContext(source, 'operate', size).status, 'READY');
  const result = compileContext(source, 'operate', size - 1);
  assert.equal(result.status, 'INSUFFICIENT_BUDGET'); assert.equal(result.text, null);
  assert.throws(() => compileContext(source, 'operate', NaN));
});
test('UTF-8 measurement is not a character or token estimate', () => {
  assert.equal(byteCount('é'), 2); assert.equal(byteCount('🙂'), 4);
});
test('missing and conflicting evidence can never produce an aligned result', () => {
  assert.equal(compareEvidence(source, {state: 'missing', record: source}).status, 'UNKNOWN');
  assert.equal(compareEvidence(source, {state: 'conflict', record: source}).status, 'CONFLICT');
});
test('source revision mismatch remains a separate review requirement', () => {
  const evidence = simulateEvidence(source, 'remove_exception'); evidence.record.source.revision = 'unknown-revision';
  const result = compareEvidence(source, evidence);
  assert.equal(result.status, 'RECHECK_SOURCE'); assert.ok(result.differences.length > 0);
});
test('removing exception or negation is observable and cannot modify the reference', () => {
  const before = JSON.stringify(source);
  assert.equal(compareEvidence(source, simulateEvidence(source, 'remove_exception')).status, 'CHANGED');
  const evidence = {state: 'available', record: clone(source)};
  evidence.record.facts.find((fact) => fact.kind === 'exception').text = 'Personalized items may be auto-approved.';
  assert.equal(compareEvidence(source, evidence).status, 'CHANGED'); assert.equal(JSON.stringify(source), before);
});
test('only whitespace is normalized, not arbitrary rewording', () => {
  assert.equal(compareEvidence(source, simulateEvidence(source, 'format')).status, 'MATCHED_DECLARED_FIELDS');
  const evidence = {state: 'available', record: clone(source)};
  evidence.record.facts[0].text += ' Additional scope.';
  assert.equal(compareEvidence(source, evidence).status, 'CHANGED');
});
test('a narrative-only change requires review even if modeled facts match', () => {
  const evidence = {state: 'available', record: clone(source)}; evidence.record.context.rationale = 'A different reason.';
  assert.equal(compareEvidence(source, evidence).status, 'REVIEW_NARRATIVE');
});
test('schema checks reject duplicate facts, impossible dates and wrong identity', () => {
  const record = clone(source); record.facts.push(clone(record.facts[0]));
  assert.ok(validateRecord(record).some((error) => error.includes('Duplicate')));
  record.facts.pop(); record.effective_from = '2026-02-31';
  assert.ok(validateRecord(record).some((error) => error.includes('real ISO date')));
  const other = clone(source); other.source.id = 'UNRELATED';
  assert.equal(compareEvidence(source, {state:'available', record:other}).status, 'OUT_OF_SCOPE');
});
test('unapproved status cannot become approval by textual equality', () => {
  const record = clone(source); record.status = 'draft';
  assert.equal(compareEvidence(record, {state:'available', record}).status, 'REVIEW_REQUIRED');
});

test('unknown fields are rejected instead of silently omitted from a projection', () => {
  const record = clone(source); record.extra_condition = 'A critical condition outside the schema.';
  assert.ok(validateRecord(record).some((error) => error.includes('Unknown record field')));
  assert.throws(() => renderContext(record));
});
