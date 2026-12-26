#!/usr/bin/env node
import { readFileSync } from 'node:fs';
import { matchPassage, readingPrompt } from '../mcp/sap-diagnostics-mcp/src/decision-search.mjs';

const query = process.argv.slice(2).join(' ').trim();
if (!query || query.length > 240) {
  console.error('Usage: node scripts/ask-library.mjs "Your decision question"');
  process.exit(2);
}
const { entries } = JSON.parse(readFileSync(new URL('../ai/rag/decisions.json', import.meta.url), 'utf8'));
const passage = matchPassage(entries, query);
console.log(JSON.stringify(passage
  ? { status: 'matched', passage, prompt: readingPrompt(passage) }
  : { status: 'no_clear_match', passage: null }, null, 2));
