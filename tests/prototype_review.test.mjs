import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { readFileSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { tmpdir } from 'node:os';
import { cases, choices } from '../agent-skills/skills/prototype-review/scripts/brief.mjs';
import { checkHarness, harnessText } from '../agent-skills/skills/prototype-review/scripts/harness.mjs';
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

const inspectPlan = nets => checkHarness({ board: 'pico', nets }, catalog);
const plan = () => JSON.parse(readFileSync(new URL('references/harness.json', root)));

test('Nano ESP32 uses explicit labels or GPIO numbers, with a separate wireless cue path', () => {
  const example = sample('beacon');
  assert.ok(has(example, 'pin-led', 'check'));
  assert.ok(has(example, 'freshness', 'check'));
  assert.match(example.test, /expiry/);
  assert.ok(has(sample('beacon', { board: 'pico', pin: 15 }), 'board'));
  assert.ok(has(sample('beacon', { board: 'esp32', pinUse: 'adc', pin: 25 }), 'adc2-radio'));
  const labels = [44, 43, 5, 6, 7, 8, 9, 10, 17, 18, 21, 38, 47, 48, 1, 2, 3, 4, 11, 12, 13, 14];
  for (const [i, gp] of labels.entries()) {
    const label = i < 14 ? 'D' + i : 'A' + (i - 14);
    const a = sample('beacon', { pin: label.toLowerCase() });
    assert.equal(a.brief.pin, label);
    assert.deepEqual(a.checks, sample('beacon', { pin: 'GPIO' + gp }).checks);
    assert.ok(a.checks.some(row => row.text.includes(label + ' maps to GPIO' + gp + '.')));
    assert.equal(a.stops, 0);
  }
  for (const pin of ['GPIO0', 'GPIO45', 'GPIO46', 'GPIO19', 'A8', 'D14']) assert.ok(has(sample('beacon', { pin }), 'pin-header'));
  for (const pin of [3, '3', 'gpio06', ' D3', ['D3'], true, 'D3.0', 'GP3', 'GPIO-1']) {
    assert.throws(() => sample('beacon', { pin }), /label/);
  }
  assert.ok(has(sample('beacon', { pin: 'GPIO3' }), 'pin-boot', 'check'));
  assert.ok(has(sample('beacon', { pin: 'D3', signal: 'digital5' }), 'board'));
  assert.ok(has(sample('beacon', { pin: 'A4', pinUse: 'adc' }), 's3-adc2', 'check'));
  assert.ok(has(sample('beacon', { pin: 'D13', pinUse: 'adc' }), 'pin-header'));
  const pair = { board: 'nano-esp32', signal: 'i2c33', pin: 'A4', clockPin: 'GPIO12' };
  assert.equal(sample('bus', pair).stops, 0);
  assert.ok(has(sample('bus', { ...pair, clockPin: 'GPIO11' }), 'bus-shared'));
});

test('Pico header positions match each signal and reject non-signal contacts', () => {
  for (const board of ['pico', 'pico-w']) {
    for (const [gp, header] of [[0,1],[1,2],[2,4],[3,5],[4,6],[5,7],[6,9],[7,10],[8,11],[9,12],
      [10,14],[11,15],[12,16],[13,17],[14,19],[15,20],[16,21],[17,22],[18,24],[19,25],
      [20,26],[21,27],[22,29],[26,31],[27,32],[28,34]]) {
      const check = headerPin => run({ board, goal: 'general', pinUse: 'output', pin: gp, headerPin });
      assert.ok(!has(check(header), 'pin-position'));
      assert.ok(has(check(40), 'pin-position'));
      assert.match(markdown(check(40)), /Position 40 is VBUS/);
    }
    assert.match(markdown(sample('screen', { board, clockHeaderPin: 30 })), /Position 30 is RUN/);
    assert.ok(has(sample('bus', { board, signal: 'i2c33', headerPin: 6, clockHeaderPin: 6 }), 'pin-position'));
  }
  for (const patch of [{ headerPin: 0 }, { headerPin: 41 }, { clockHeaderPin: 2.5 }, { pin: 19, clockPin: '' },
    { board: 'pi5' }, { board: 'esp32', headerPin: null, clockHeaderPin: null }]) {
    assert.throws(() => sample('screen', patch));
  }
  assert.throws(() => run({ goal: 'general', board: 'pico', headerPin: 1 }));
  assert.throws(() => run({ goal: 'general', board: 'pico', pinUse: 'output', pin: 1, clockHeaderPin: 2 }));
});

test('hardware SPI checks every exposed TX/SCK combination including cross-controller pairs', () => {
  const valid = [[[3, 7, 19], [2, 6, 18, 22]], [[11, 15, 27], [10, 14, 26]]];
  for (const board of ['pico', 'pico-w']) {
    for (let pin = 0; pin < 30; pin++) {
      for (let clockPin = 0; clockPin < 30; clockPin++) {
        const r = run({ board, goal: 'general', pinUse: 'spi', pin, clockPin });
        const bus = valid.findIndex(([data, clock]) => data.includes(pin) && clock.includes(clockPin));
        assert.equal(r.stops === 0, bus !== -1, [board, pin, clockPin].join(' '));
        if (bus !== -1) assert.ok(r.checks.some(c => c.text.includes('Check SPI' + bus + ' selection')));
      }
    }
  }
});

test('one side loses the full offset, even when the total looks adequate', () => {
  const data = { openingMm: 16, partMm: 12, accessMm: 3 };
  assert.match(sample('case', { ...data, offsetMm: 0 }).math[2], /0.5 mm/);
  assert.ok(has(sample('case', { ...data, offsetMm: 0.5 }), 'fit-offset'));
  assert.ok(has(sample('case', { ...data, offsetMm: 0.501 }), 'fit-offset'));
  assert.ok(!has(sample('case', { ...data, offsetMm: 0.499 }), 'fit-offset'));
  assert.match(sample('case', { ...data, offsetMm: 0.5, partMm: 12.001 }).math[2], /-0\.0005 mm/);
  assert.ok(has(sample('case', { accessMm: null, offsetMm: 1 }), 'fit-missing', 'check'));
  assert.throws(() => sample('case', { offsetMm: -1 }));
});

test('cable plan resolves aliases and conflicts independently of route proximity', () => {
  const original = plan();
  const a = checkHarness(original, catalog);
  assert.equal(a.stops, 2);
  assert.ok(has(a, 'pin-owner') && has(a, 'pin-position'));
  assert.deepEqual(a.contacts[0].centreMm, [8.89, -13.97]);
  assert.equal(a.contacts[0].distanceMm, 19.344);
  assert.deepEqual(a.contacts[0].closest, [19]);
  assert.ok(has(a, 'route-tip', 'check'));
  original.nets[0].headerPin = 25;
  assert.equal(checkHarness(original, catalog).stops, 1);
  original.nets.pop();
  assert.equal(checkHarness(original, catalog).stops, 0);
  const input = { id: 'a', pinUse: 'input', pin: 0, tipMm: [-8.89, 24.13] };
  assert.equal(inspectPlan([input]).contacts[0].distanceMm, 0);
  assert.ok(!has(inspectPlan([input]), 'route-tip', 'check'));
  const tie = inspectPlan([{ ...input, tipMm: [0, 24.13] }]);
  assert.deepEqual(tie.contacts[0].closest, [1, 40]);
  assert.ok(has(tie, 'route-tip', 'check'));
  assert.match(harnessText(tie), /40 \(VBUS\)/);
  const signal = { id: 'in', pinUse: 'input', pin: 'D4' };
  const shared = checkHarness({ board: 'nano-esp32', nets: [signal, { id: 'out', pinUse: 'output', pin: 'GPIO7' }] }, catalog);
  assert.ok(has(shared, 'pin-owner'));
  assert.match(harnessText(shared), /GPIO7 is already claimed/);
  assert.ok(has(inspectPlan([{ id: 'hidden', pinUse: 'input', pin: 23 }]), 'pin-header'));
  for (const patch of [{ pin: null }, { id: 'a b' }, { id: '<b>' }, { pinUse: 'none' }, { supply: 'usb' },
    { tipMm: [0] }, { tipMm: [0, '1'] }, { tipMm: [1e8, 0] }, { tipMm: [null, 0] }, { clockTipMm: [0,0] }]) {
    assert.throws(() => inspectPlan([{ ...input, ...patch }]));
  }
  for (const nets of [[], 'none', [null], Array(41).fill(input), [input, input]]) assert.throws(() => inspectPlan(nets));
  assert.throws(() => checkHarness({ board: 'pi5', nets: [input] }, catalog));
  assert.throws(() => checkHarness({ board: 'nano-esp32', nets: [{ ...signal, tipMm: [0, 1] }] }, catalog));
  assert.throws(() => checkHarness({ ...plan(), extra: 1 }, catalog));
  assert.throws(() => checkHarness(plan(), { ...catalog, version: 2 }));
});

test('the cable CLI accepts files and stdin without executing data', () => {
  for (const [args, input] of [[['references/harness.json'], ''], [['-'], JSON.stringify(plan())]]) {
    const cli = spawnSync(process.execPath, ['scripts/run.mjs', '--harness', ...args, '--json'],
      { cwd: fileURLToPath(root), input, encoding: 'utf8' });
    assert.equal(cli.status, 0, cli.stderr);
    assert.deepEqual(JSON.parse(cli.stdout), checkHarness(plan(), catalog));
  }
  const bad = spawnSync(process.execPath, ['scripts/run.mjs', '--harness', '-'],
    { cwd: fileURLToPath(root), input: '{"nets":[]}', encoding: 'utf8' });
  assert.equal(bad.status, 2);
  assert.equal(bad.stdout, '');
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
