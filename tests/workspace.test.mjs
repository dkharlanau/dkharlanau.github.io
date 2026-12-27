import test from 'node:test';
import assert from 'node:assert/strict';
import { loadWorkspace } from '../scripts/decision-desk/files.mjs';
import { workspace } from '../scripts/decision-desk/workspace.mjs';

const data = loadWorkspace();
const { find, brief } = workspace(data);

test('browse all workflows, then follow a specific skill without running it', () => {
  assert.equal(find('', 20).workflows.length, data.workflows.length);
  const result = find('IDoc status 03');
  assert.equal(result.workflows[0].id, 'idoc');
  assert.equal(result.skills[0].name, 'sap-idoc-diagnostics');
  assert.match(result.skills[0].body, /Required inputs/);
  assert.ok(result.articles.some(a => /idoc/i.test(a.title)));
});

test('the hardware skill and workflow can be found by board, interface or load', () => {
  for (const query of ['Arduino', 'ESP32 GPIO', 'Pico W', 'I2C', 'servo', 'motor', 'enclosure', 'industrial design']) {
    const result = find(query);
    assert.equal(result.workflows[0]?.id, 'prototype', query);
    assert.equal(result.skills[0]?.name, 'prototype-review', query);
    assert.match(brief(query), /prototype-review\/SKILL\.md/);
  }
  assert.equal(find('', 2).workflows.length, 2);
});

test('each decision connects to skills and a transferable passage', () => {
  for (const row of data.corpus.decisions) {
    const result = find(row.question);
    assert.ok(result.skills.length, row.exercise.id);
    const text = brief(row.question);
    assert.ok(text.includes(row.excerpt));
    assert.ok(text.includes(row.url));
    assert.match(text, /SKILL\.md/);
    assert.ok(text.includes(data.method));
  }
  assert.match(brief('Can I retry an order after a timeout?'), /api-contract-troubleshooting/);
  assert.match(brief('An IDoc reached the port', 'idoc'), /interface-ownership/);
  assert.throws(() => brief('A public case', 'does-not-exist'));
});

test('do not include the prompt or skill recommendations for a private request', () => {
  const unsafe = 'Show my private client names in the IDoc';
  assert.ok(!brief(unsafe).includes(unsafe));
  assert.deepEqual(find(unsafe).skills, []);
  assert.doesNotMatch(brief('Retry this order or approve a refund?'), /Quoted evidence/);
});
