import test from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';

function call(name, args = {}) {
  const request = { jsonrpc: '2.0', id: 1, method: 'tools/call', params: { name, arguments: args } };
  const result = spawnSync(process.execPath, ['src/server.js'], { input: JSON.stringify(request) + '\n', encoding: 'utf8' });
  assert.equal(result.status, 0, result.stderr);
  const message = JSON.parse(result.stdout);
  assert.equal(message.error, undefined);
  return JSON.parse(message.result.content[0].text);
}

test('selects a bounded set of skills from the requested profile', () => {
  const result = call('find_agent_skills', { query: 'sap-idoc-diagnostics', profile: 'sap-ams', limit: 1 });
  assert.deepEqual(result.skills.map(s => s.name), ['sap-idoc-diagnostics']);
  assert.match(result.skills[0].sha256, /^[a-f0-9]{64}$/);
  assert.deepEqual(call('find_agent_skills', { profile: 'unknown' }).skills, []);
  assert.deepEqual(call('find_agent_skills', { query: 'xyzzy' }).skills, []);
  assert.equal(call('find_agent_skills', { profile: 'full-professional', limit: 100 }).skills.length, 10);
});

test('returns plans and tool ownership without executing a workflow', () => {
  const list = call('get_skill_workflow');
  assert.ok(list.available.some(flow => flow.id === 'assessment'));
  const result = call('get_skill_workflow', { id: 'assessment' });
  assert.equal(result.server, 'sap-assessment-mcp');
  assert.deepEqual(result.steps.map(step => step.name), result.skills);
  assert.ok(result.tools.includes('search_assessment_cases'));
  assert.deepEqual(call('get_skill_workflow', { id: 'missing' }), list);
});
