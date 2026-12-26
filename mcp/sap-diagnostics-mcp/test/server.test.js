import test from 'node:test';
import { readFileSync } from 'node:fs';
import { matchPassage, readingPrompt } from '../src/decision-search.mjs';
import assert from 'node:assert/strict';
import {spawnSync} from 'node:child_process';
test('server advertises MCP tools', () => { const r=spawnSync('node',['src/server.js'],{input:'{"jsonrpc":"2.0","id":1,"method":"tools/list"}\n',encoding:'utf8'}); assert.equal(r.status,0); assert.match(r.stdout,/search_diagnostics/); });

test('decision lookup cites the relevant section and withholds ambiguous matches', () => {
  const queries = [
    'Who should approve a refund?', 'AI', 'refund approval and migration row counts',
    'Where is the nearest station?', '', 'x'.repeat(241)
  ];
  const input = queries.map((query, id) => JSON.stringify({
    jsonrpc: '2.0', id, method: 'tools/call',
    params: { name: 'find_decision_passage', arguments: { query } }
  })).join('\n') + '\n';
  const response = spawnSync('node', ['src/server.js'], { input, encoding: 'utf8' });
  assert.equal(response.status, 0);
  const results = response.stdout.trim().split('\n').map(line => JSON.parse(JSON.parse(line).result.content[0].text));
  assert.match(results[0].passage.url, /returns-and-repair\/#architecture$/);
  assert.match(results[0].passage.excerpt, /inspector/);
  assert.deepEqual(results.map(result => result.status), [
    'matched', 'no_clear_match', 'no_clear_match', 'no_clear_match', 'invalid_query', 'invalid_query'
  ]);
  for (const result of results.slice(1)) assert.equal(result.passage, null);
});

test('each decision example has one match and a prompt with its evidence', () => {
  const file = new URL('../../../ai/rag/decisions.json', import.meta.url);
  const { entries } = JSON.parse(readFileSync(file, 'utf8'));
  assert.ok(entries.length > 0);
  for (const entry of entries) {
    assert.equal(matchPassage(entries, entry.question.toUpperCase()), entry);
    const prompt = readingPrompt(entry);
    for (const part of [entry.excerpt, entry.url, entry.check]) assert.ok(prompt.includes(part));
  }
  for (const query of ['approve credit', 'preapproved refunds', 'integration', '']) {
    assert.equal(matchPassage(entries, query), null);
  }
});
