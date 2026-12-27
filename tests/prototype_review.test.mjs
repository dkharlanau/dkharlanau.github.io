import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { readFileSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { tmpdir } from 'node:os';
import { cases, choices } from '../agent-skills/skills/prototype-review/scripts/brief.mjs';
import { checkTrace, traceText } from '../agent-skills/skills/prototype-review/scripts/trace.mjs';
import { review, markdown } from '../agent-skills/skills/prototype-review/scripts/review.mjs';

const root = new URL('../agent-skills/skills/prototype-review/', import.meta.url);
const catalog = JSON.parse(readFileSync(new URL('references/boards.json', root)));
const run = b => review(b, catalog);
const sample = (name, patch = {}) => run({ ...cases[name].brief, ...patch });
const has = (r, id, level = 'stop') => r.checks.some(c => c.level === level && c.id === id);

test('the same local case reaches the offline runner and the browser engine', () => {
  for (const [id, row] of Object.entries(cases)) {
    const result = run(row.brief);
    const cli = spawnSync(process.execPath, [fileURLToPath(new URL('scripts/run.mjs', root)), '--case', id, '--json'],
      { cwd: tmpdir(), encoding: 'utf8' });
    assert.equal(cli.status, 0, cli.stderr);
    assert.deepEqual(JSON.parse(cli.stdout), result);
    assert.deepEqual(run(result.brief), result);
    assert.ok(markdown(result).includes(JSON.stringify(result.brief, null, 2)));
    for (const lesson of result.lessons) {
      const src = new URL('..' + new URL(lesson.url).pathname.slice(0, -1) + '.md', import.meta.url);
      assert.ok(existsSync(src), lesson.url);
    }
  }
});

test('radio interference depends on ADC bank, family and workload', () => {
  assert.ok(has(sample('counter'), 'adc2-radio'));
  for (const change of [{ pin: 32 }, { goal: 'cue' }, { pinUse: 'input' }, { board: 's3', pin: 15 }]) {
    const r = sample('counter', change);
    assert.ok(!has(r, 'adc2-radio'));
  }
  assert.ok(has(sample('counter', { goal: 'cue' }), 'adc2', 'check'));
  assert.ok(has(sample('counter', { pin: 0 }), 'pin-boot', 'check'));
  assert.ok(has(sample('counter', { pin: 35, pinUse: 'output' }), 'pin-input'));
  assert.ok(has(sample('counter', { pin: 9, pinUse: 'input' }), 'pin-flash'));
  assert.ok(has(sample('counter', { pin: 37, pinUse: 'input' }), 'pin-header'));
  assert.ok(has(sample('counter', { board: 's3', pin: 19 }), 'pin-usb', 'check'));
  assert.ok(has(sample('counter', { board: 's3', pin: 38, pinUse: 'output' }), 'pin-led', 'check'));
});

test('a board swap invalidates the current assumption even at the ceiling', () => {
  for (const [id, limit] of [['uno-r3', 20], ['uno-r4', 8]]) {
    assert.ok(has(sample('swap', { board: id, pinMa: limit }), 'board'));
    assert.ok(!has(sample('swap', { board: id, pinMa: limit - .001 }), 'board'));
  }
  assert.ok(has(sample('swap'), 'board'));
  assert.ok(!has(sample('swap', { board: 'uno-r3' }), 'board'));
  assert.ok(has(sample('swap', { board: 'pico' }), 'pin-limit', 'check'));
});

test('high input levels and I²C pull-ups are screened on every 3.3 V board', () => {
  for (const id of ['pico', 'pico-w', 'esp32', 's3', 'pi5']) {
    for (const signal of ['digital5', 'i2c5', 'analog5']) {
      const r = run({ board: id, signal, goal: 'cue' });
      assert.ok(has(r, 'board'), id + ' ' + signal);
      if (signal === 'i2c5') assert.ok(r.sources.some(s => s.id === 'i2c'));
    }
  }
  assert.ok(has(sample('bus', { board: 'uno-r4', signal: 'i2c33' }), 'threshold', 'check'));
  assert.ok(has(sample('bus', { clockPin: 4 }), 'bus-shared'));
  assert.ok(has(sample('bus', { clockPin: 7 }), 'bus-pico'));
  assert.ok(!has(sample('bus', { signal: 'i2c33' }), 'bus-pico'));
  assert.ok(has(sample('bus', { board: 'esp32', clockPin: 34 }), 'pin-input'));
  assert.ok(has(sample('bus', { board: 'uno-r3', pin: 5, clockPin: 4 }), 'bus-uno'));
  assert.ok(has(sample('bus', { board: 'pi5', pin: 0, clockPin: 1 }), 'pin-id'));
});

test('combined hazards stay visible and suppress shortcuts or board substitution', () => {
  const r = sample('servo', { board: 's3', context: 'child', signal: 'i2c5', pin: 35, clockPin: 36, pinUse: 'bus' });
  for (const id of ['child', 'motion', 'rail', 'board', 'pin-memory']) assert.ok(has(r, id));
  assert.equal(r.checks.filter(c => c.id === 'pin-memory').length, 2);
  assert.equal(r.candidate, null);
  assert.deepEqual(r.alternatives, []);
  assert.match(r.math[0], /-370 mA/);
  for (const patch of [{ context: 'critical' }, { context: 'product' }, { supply: 'mains' },
    { supply: 'battery' }, { load: 'heat' }, { load: 'direct' }, { load: 'motor' }]) {
    const result = sample('kit', patch);
    assert.ok(result.specialist);
    assert.equal(result.alternatives.length, 0);
    assert.equal(result.candidate, null);
  }
  assert.ok(has(sample('kit', { supply: 'dual' }), 'feeds'));
});

test('one rail and one axis use exact boundaries and never credit a missing input', () => {
  assert.ok(has(sample('servo', { boardMa: undefined }), 'rail-partial'));
  assert.equal(sample('servo', { boardMa: undefined }).math.length, 0);
  assert.equal(sample('servo', { pathMa: '' }).math.length, 0);
  assert.ok(has(sample('servo', { boardMa: 250.001, extraMa: 249.999 }), 'rail'));
  assert.ok(!has(sample('servo', { boardMa: 250, extraMa: 249.999 }), 'rail'));
  assert.match(sample('case').math[0], /-0\.9 mm/);
  assert.ok(has(sample('case', { openingMm: 15.1 }), 'fit'));
  assert.ok(!has(sample('case', { openingMm: 15.101 }), 'fit'));
  assert.ok(has(sample('case', { openingMm: 10, accessMm: null }), 'fit-interference'));
  assert.equal(sample('case', { accessMm: null }).math.length, 0);
});

test('compare only declared options, keep unknown identities separate and avoid invented ownership', () => {
  const r = sample('kit');
  assert.equal(r.candidate, 'pico');
  assert.deepEqual(r.alternatives.map(o => o.id).sort(), ['pi5', 'pico', 'uno-r3']);
  assert.equal(sample('kit', { goal: 'vision' }).candidate, 'pi5');
  assert.ok(has(sample('kit', { goal: 'network', kit: ['uno-r3', 'pico'] }), 'no-match'));
  assert.ok(has(run({ goal: 'vision', board: 'pi5', signal: 'analog33' }), 'board'));
  assert.ok(has(run({ goal: 'cue' }), 'identity', 'check'));
  assert.equal(run({ goal: 'cue' }).alternatives.length, 0);
  assert.equal(sample('kit', { goal: 'fit' }).candidate, null);
});

test('bad imports, nonfinite data and ambiguous units fail closed', () => {
  for (const patch of [{ pin: -1 }, { pin: 1.1 }, { sourceMa: Infinity }, { sourceMa: NaN },
    { signal: 'toString' }, { supply: '__proto__' }, { kit: ['s3', 's3'] }, { kit: ['clone'] },
    { board: 'constructor' }, { pinMa: true }, { kit: null }, { load: ['logic'] }, { extraMa: '1A' },
    { accessMm: '0.0001' }, { pathMa: 0 }, { pinUse: 'none' }, { pinUse: 'bus' }, { privateNotes: 'a' }]) {
    assert.throws(() => sample('counter', patch), Error);
  }
  for (const record of [[], '123', null, {}, JSON.parse('{"goal":"cue","__proto__":{}}')]) assert.throws(() => run(record));
  assert.throws(() => review({ goal: 'cue' }, { ...catalog, version: 2 }));
});

test('cross-product of supported workloads and interfaces always exposes the evidence boundary', () => {
  for (const [board, card] of Object.entries(catalog.boards)) {
    for (const goal of Object.keys(choices.goal)) {
      for (const signal of Object.keys(choices.signal)) {
        const r = run({ board, goal, signal });
        assert.ok(r.checks.length > 0);
        assert.ok(r.sources.every(source => source.url.startsWith('https://')));
        assert.ok(card.refs.every(id => r.sources.some(source => source.id === id)));
        assert.ok(!r.alternatives.some(o => o.id === board));
        assert.ok(r.lessons.every(l => l.label));
        assert.match(markdown(r), /untested/);
      }
    }
  }
});

test('a removed radio conflict leaves the analogue range open and distinguishes the S3 driver', () => {
  const classic = sample('counter', { pin: 32 });
  assert.ok(has(classic, 'span', 'check'));
  assert.ok(classic.sources.some(s => s.id === 'espRange'));
  assert.match(sample('counter', { pin: 27 }).next, /GPIO27/);
  const s3 = sample('counter', { board: 's3', pin: 11 });
  assert.ok(!has(s3, 'adc2-radio'));
  assert.ok(has(s3, 's3-adc2', 'check'));
  assert.ok(s3.sources.some(s => s.id === 's3Stream'));
  assert.ok(!has(sample('counter', { board: 's3', pin: 10 }), 's3-adc2', 'check'));
});

test('reverse bounds, conservative shortlists and next steps reflect the declared problem', () => {
  assert.match(sample('servo').math[1], /410 mA/);
  assert.match(sample('servo', { boardMa: 501 }).math[1], /board alone/);
  assert.match(sample('case').math[1], /15\.1 mm/);
  assert.match(sample('bus').next, /pull-up/);
  assert.match(sample('swap').next, /worst corner/);
  const generic = run({ goal: 'general', board: 'compare', kit: ['pico'], pinMa: 12 });
  assert.equal(generic.candidate, null);
  assert.match(generic.alternatives[0].caution, /unresolved/);
  assert.match(run({ goal: 'general' }).next, /markings/);
  assert.match(markdown(generic, ['Pin changed']), /Pin changed/);
});

test('invalid command input yields no design report', () => {
  for (const input of ['{', '{"board":"esp32"}', '{"goal":"cue","sourceMa":"5V"}']) {
    const cli = spawnSync(process.execPath, [fileURLToPath(new URL('scripts/run.mjs', root)), '-', '--json'],
      { encoding: 'utf8', input });
    assert.equal(cli.status, 2);
    assert.equal(cli.stdout, '');
    assert.ok(cli.stderr);
  }
});

const trace = () => JSON.parse(readFileSync(new URL('references/trace.json', root)));
const issues = run => run.issues.map(f => f.id);
const single = () => {
  const data = trace();
  data.runs = data.runs.slice(1);
  data.reportMs = data.sampleMs;
  data.runs[0].steps = data.runs[0].steps.slice(0, 3);
  return data;
};

test('identical input histories can force a duplicate or a missed arrival', () => {
  for (const choice of [0, 1]) {
    const data = trace();
    for (const run of data.runs) run.steps.at(-1).actual = choice;
    const { runs, ambiguous } = checkTrace(data);
    assert.deepEqual(issues(runs[0]), choice ? ['extra', 'duplicate'] : []);
    assert.deepEqual(issues(runs[1]), choice ? [] : ['missed']);
    assert.deepEqual(ambiguous, [{ ms: 500, runs: data.runs.map(r => r.name), expected: [0, 1] }]);
  }
});

test('the first differing decision uses only its prefix and rejects unaligned comparisons', () => {
  const data = trace(), last = data.runs[1].steps.at(-1);
  data.runs[1].steps.push({ ...last, ms: 600, actual: 0, expect: 0, down: false });
  assert.equal(checkTrace(data).ambiguous.length, 1);
  last.ms = 510;
  const misaligned = checkTrace(data);
  assert.equal(misaligned.ambiguous.length, 0);
  assert.deepEqual(misaligned.unaligned[0].times, [500, 510]);
  last.ms = 500;
  const partial = structuredClone(data);
  partial.runs[1].steps.length = 5;
  const incomplete = checkTrace(partial);
  assert.deepEqual(incomplete.unaligned[0].times, [500, null]);
  assert.ok(incomplete.limits.length);
  for (const change of [{ down: true }, { sensor: 'clear' }, { reset: true }, { sensor: 'unreported' }]) {
    const copy = structuredClone(data);
    Object.assign(copy.runs[1].steps[3], change);
    assert.equal(checkTrace(copy).ambiguous.length, 0);
  }
});

test('a fresh press needs a current arrival from initial edge through acceptance', () => {
  const data = single(), steps = data.runs[0].steps;
  const held = steps.at(-1);
  assert.deepEqual(issues(checkTrace(data).runs[0]), []);
  steps.splice(2, 0, { ...held, ms: 195, expect: 0, actual: 0, ready: false });
  assert.deepEqual(issues(checkTrace(data).runs[0]), ['early-press']);
  steps[2].ready = true;
  steps.splice(3, 0, { ...steps[2], ms: 198, sensor: 'invalid' });
  assert.deepEqual(issues(checkTrace(data).runs[0]), ['interrupted-press']);
  held.ref = 'B';
  assert.ok(issues(checkTrace(data).runs[0]).includes('changed-arrival'));
  held.ref = '-';
  held.sensor = 'invalid';
  held.ready = false;
  held.expect = 0;
  const flags = issues(checkTrace(data).runs[0]);
  for (const id of ['empty', 'no-presence', 'no-offer', 'extra']) assert.ok(flags.includes(id));
});

test('a reset cannot erase independent identities or turn a held button into a new press', () => {
  const data = single(), steps = data.runs[0].steps;
  const last = steps.at(-1);
  steps.push({ ...last, ms: 250, reset: true, expect: 0, actual: 0 },
    { ...last, ms: 300, expect: 0 });
  assert.deepEqual(issues(checkTrace(data).runs[0]), ['extra', 'duplicate', 'no-fresh-press']);
  steps.at(-1).expect = 1;
  assert.ok(issues(checkTrace(data).runs[0]).includes('check-expectation'));
});

test('the same final total can hide a duplicate and a missed acknowledgement', () => {
  const data = trace();
  data.runs = data.runs.slice(1);
  const run = data.runs[0];
  run.steps[2].actual = 2;
  run.steps.at(-1).actual = 0;
  const [r] = checkTrace(data).runs;
  assert.equal(r.knownExpected, r.knownActual);
  assert.deepEqual(issues(r), ['extra', 'duplicate', 'missed']);
});

test('plans, missing evidence, sparse latest-value reports and other builds stay open', () => {
  const data = single();
  assert.equal(checkTrace(data).limits.length, 0);
  data.tested = 'Other target';
  data.reportMs *= 3;
  assert.equal(checkTrace(data).limits.length, 2);
  data.source = 'plan';
  assert.throws(() => checkTrace(data));
  for (const s of data.runs[0].steps) s.actual = null;
  const result = checkTrace(data);
  assert.equal(result.runs[0].knownActual, null);
  assert.equal(result.runs[0].unknown, 3);
  assert.equal(result.limits.length, 4);
  assert.match(traceText(result), /acknowledged unknown/);
  const incomplete = single();
  incomplete.runs[0].steps[1].ref = null;
  assert.equal(checkTrace(incomplete).runs[0].unknown, 1);
});

test('trace rows reject malformed flags, repeated time, unsafe labels and outsize inputs', () => {
  for (const patch of [{ ms: -1 }, { ms: 0 }, { actual: -1 }, { expect: true }, { down: 1 },
    { ready: 'false' }, { ref: '<b>' }, { sensor: 'probably' }, { reset: 0 }, { payload: 42 }]) {
    const data = single();
    Object.assign(data.runs[0].steps[1], patch);
    assert.throws(() => checkTrace(data));
  }
  const data = single();
  for (const patch of [{ runs: [] }, { runs: Array(17).fill(data.runs[0]) }, { reportMs: 0 },
    { target: '\n' }, { runs: [...data.runs, ...data.runs] }, { source: 'verified' }]) {
    assert.throws(() => checkTrace({ ...data, ...patch }));
  }
  data.runs[0].steps = Array(16385).fill(data.runs[0].steps[0]);
  assert.throws(() => checkTrace(data), /16384/);
});

test('offline trace CLI accepts stdin, agrees with the shared engine and fails closed', () => {
  const cli = input => spawnSync(process.execPath,
    [fileURLToPath(new URL('scripts/run.mjs', root)), '--trace', '-', '--json'],
    { cwd: tmpdir(), encoding: 'utf8', input });
  const data = trace();
  const result = cli(JSON.stringify(data));
  assert.equal(result.status, 0, result.stderr);
  assert.deepEqual(JSON.parse(result.stdout), checkTrace(data));
  for (const bad of ['{', '{}', 'null', JSON.stringify(cases.counter.brief)]) {
    assert.equal(cli(bad).status, 2);
  }
});
