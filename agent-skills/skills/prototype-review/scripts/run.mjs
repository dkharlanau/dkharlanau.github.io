#!/usr/bin/env node
import { readFileSync } from 'node:fs';
import { cases } from './brief.mjs';
import { checkHarness, harnessText } from './harness.mjs';
import { checkTrace, traceText } from './trace.mjs';
import { review, markdown } from './review.mjs';

const json = file => JSON.parse(readFileSync(file, 'utf8'));
const boards = () => json(new URL('../references/boards.json', import.meta.url));
const args = process.argv.slice(2);
const structured = args[args.length - 1] === '--json';
if (structured) args.pop();
try {
  if (args[0] === '--list' && args.length === 1) {
    for (const [key, value] of Object.entries(cases)) console.log(key, '·', value.name);
  } else if (args[0] === '--harness' && args.length === 2) {
    const report = checkHarness(json(args[1] === '-' ? 0 : args[1]), boards());
    console.log(structured ? JSON.stringify(report, null, 2) : harnessText(report));
  } else if (args[0] === '--trace' && args.length === 2) {
    const report = checkTrace(json(args[1] === '-' ? 0 : args[1]));
    console.log(structured ? JSON.stringify(report, null, 2) : traceText(report));
  } else {
    const example = args.length === 2 && args[0] === '--case' && Object.hasOwn(cases, args[1]);
    if (!example && (args.length !== 1 || args[0].startsWith('--'))) {
      throw Error('Use --list, --case NAME, --harness FILE, --trace FILE, a project JSON path or - for stdin. Append --json for structured output.');
    }
    const input = example ? cases[args[1]].brief : json(args[0] === '-' ? 0 : args[0]);
    const result = review(input, boards());
    console.log(structured ? JSON.stringify(result, null, 2) : markdown(result));
  }
} catch (error) {
  console.error(error instanceof SyntaxError ? 'Invalid project JSON.' : error.message);
  process.exitCode = 2;
}
