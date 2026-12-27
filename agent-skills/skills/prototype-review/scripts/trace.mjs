// Compare supplied evidence for a deliberate press and one acknowledgement per arrival.
// No firmware execution. Physical identities and expectations must come from outside the counter.
const valid = (ok, message) => { if (!ok) throw Error(message); };
const label = x => typeof x === 'string' && /^[\p{L}\p{N}][\p{L}\p{N} ._-]{0,63}$/u.test(x) && x === x.trim();
const count = x => Number.isSafeInteger(x) && x >= 0;
const record = (x, fields, name) => valid(x && typeof x === 'object' && !Array.isArray(x) &&
  Object.keys(x).every(k => fields.includes(k)), 'Check the fields in ' + name + '.');

function validate(data) {
  record(data, ['target', 'tested', 'source', 'sampleMs', 'reportMs', 'runs'], 'the trace');
  valid(label(data.target) && (data.tested === null || label(data.tested)), 'Identify the target and tested builds. Use null for an unknown tested build.');
  valid(['example', 'plan', 'simulation', 'bench'].includes(data.source), 'Choose example, plan, simulation or bench evidence.');
  for (const key of ['sampleMs', 'reportMs']) {
    if (key in data) valid(count(data[key]) && data[key] > 0, key + ' must be a positive whole number of milliseconds.');
  }
  valid(Array.isArray(data.runs) && data.runs.length >= 1 && data.runs.length <= 16, 'Provide 1 to 16 runs.');
  const names = new Set();
  let size = 0;
  for (const run of data.runs) {
    record(run, ['name', 'steps'], 'a run');
    valid(label(run.name) && !names.has(run.name), 'Use distinct short run names.');
    names.add(run.name);
    valid(Array.isArray(run.steps) && run.steps.length > 0, 'Each run needs steps.');
    size += run.steps.length;
    valid(size <= 16384, 'Use at most 16384 steps in total.');
    let last = -1;
    for (const [i, s] of run.steps.entries()) {
      const where = run.name + ', step ' + (i + 1);
      record(s, ['ms', 'ref', 'sensor', 'down', 'ready', 'expect', 'actual', 'reset'], where);
      valid(count(s.ms) && s.ms > last, where + ' needs a strictly increasing time in ms.');
      last = s.ms;
      valid(s.ref === null || s.ref === '-' || label(s.ref), where + ' needs an independent arrival label, - or null.');
      valid(['present', 'clear', 'invalid', 'unreported'].includes(s.sensor), where + ' needs a sensor state.');
      valid([true, false, null].includes(s.ready) && [true, false, null].includes(s.down) &&
        (!('reset' in s) || typeof s.reset === 'boolean'), where + ' needs valid button, readiness and reset values.');
      valid([0, 1, null].includes(s.expect) && (s.actual === null || (count(s.actual) && s.actual <= 10000)),
        where + ' needs event deltas or null. Expect 0 or 1 and record up to 10000 actual events.');
      valid(data.source !== 'plan' || s.actual === null, 'A plan must leave all actual results null.');
    }
  }
}

// Compare only the recorded stimulus, up to and including the decision.
// Later differences cannot supply the information that was missing then.
function compareInputs(a, b) {
  for (let i = 0; i < Math.min(a.steps.length, b.steps.length); ++i) {
    const x = a.steps[i], y = b.steps[i];
    if (x.ms !== y.ms) return { runs: [a.name, b.name], times: [x.ms, y.ms] };
    if (x.sensor !== y.sensor || x.sensor === 'unreported' ||
        x.down === null || x.down !== y.down || !!x.reset !== !!y.reset) return;
    if (x.expect !== null && y.expect !== null && x.expect !== y.expect) {
      return { runs: [a.name, b.name], ms: x.ms, expected: [x.expect, y.expect] };
    }
  }
  if (a.steps.length !== b.steps.length) {
    const end = Math.min(a.steps.length, b.steps.length);
    return { runs: [a.name, b.name], times: [a.steps[end]?.ms ?? null, b.steps[end]?.ms ?? null] };
  }
}

function inspect(run) {
  const issues = [];
  const expected = new Set(), seen = new Set();
  let down = null, press = null, goal = null, actual = null, unknown = 0;
  for (const s of run.steps) {
    const issue = id => issues.push({ id, ms: s.ms, ref: s.ref });
    const identified = s.ref !== null && s.ref !== '-';
    if (s.reset || !s.down) press = null;
    if (press?.ready && press.sensor === 'present' && (s.ready === false || ['invalid', 'clear'].includes(s.sensor) ||
        (s.ref !== null && press.ref !== null && press.ref !== s.ref))) press.interrupted = true;
    if (!s.reset && s.down && down === false) press = { ref: s.ref, ready: s.ready, sensor: s.sensor };
    down = s.down;
    if (s.expect === null || s.actual === null || s.ref === null || s.sensor === 'unreported' ||
        s.ready === null || s.down === null) ++unknown;
    if (s.expect !== null) goal = (goal ?? 0) + s.expect;
    if (s.expect === 1) {
      if (s.ref === '-' || expected.has(s.ref)) issue('check-expectation');
      if (identified) expected.add(s.ref);
    }
    if (s.actual === null) continue;
    actual = (actual ?? 0) + s.actual;
    if (s.expect !== null && s.actual !== s.expect) issue(s.actual < s.expect ? 'missed' : 'extra');
    if (!s.actual) continue;
    if (s.actual > 1 || seen.has(s.ref)) issue('duplicate');
    if (identified) seen.add(s.ref);
    if (s.ref === '-') issue('empty');
    if (s.sensor === 'invalid' || s.sensor === 'clear') issue('no-presence');
    if (s.ready === false) issue('no-offer');
    if (!press) issue('no-fresh-press');
    else {
      if (press.ready === false || ['invalid', 'clear'].includes(press.sensor)) issue('early-press');
      if (press.interrupted) issue('interrupted-press');
      if (press.ref !== null && s.ref !== null && press.ref !== s.ref) issue('changed-arrival');
    }
    press = null;
  }
  return { name: run.name, steps: run.steps.length, knownExpected: goal, knownActual: actual, unknown, issues };
}

export function checkTrace(data) {
  validate(data);
  const { source, target, tested, sampleMs, reportMs } = data;
  const runs = data.runs.map(inspect);
  const ambiguous = [], unaligned = [];
  for (const [i, run] of data.runs.entries()) {
    for (const other of data.runs.slice(i + 1)) {
      const conflict = compareInputs(run, other);
      if (conflict?.times) unaligned.push(conflict);
      else if (conflict) ambiguous.push(conflict);
    }
  }
  const limits = [];
  if (unaligned.length) limits.push('Some runs have different timestamps. Align both records before comparing input histories. Preserve unknowns.');
  if (tested !== target) limits.push('The tested build is different or unknown. Repeat on the target before attributing results to it.');
  if (reportMs > sampleMs) limits.push('A latest-value report every ' + reportMs + ' ms can hide samples taken every ' + sampleMs + ' ms. Check a timestamped event log.');
  if (runs.some(r => r.unknown)) limits.push('Some fields are unknown. Totals include only supplied values.');
  if (source === 'plan') limits.push('This plan has no observations.');
  const finding = ambiguous.length || runs.some(r => r.issues.length);
  const decision = finding ? 'Review discrepancies' : limits.length ? 'Evidence incomplete' : 'Consistent on these steps only';
  return { source, target, tested, decision, runs, ambiguous, unaligned, limits };
}

const explain = {
  'check-expectation': 'Check the reference and expected count for this arrival.',
  missed: 'Fewer acknowledgements than expected.',
  extra: 'More acknowledgements than expected.',
  duplicate: 'Repeated acknowledgement for one arrival or step.',
  empty: 'Acknowledgement while the reference was empty.',
  'no-presence': 'Acknowledgement with a clear or invalid reading.',
  'no-offer': 'Acknowledgement without an active offer.',
  'no-fresh-press': 'No unused press edge in the record.',
  'early-press': 'The press started before a valid offer.',
  'interrupted-press': 'The offer or arrival changed while the button was held.',
  'changed-arrival': 'The arrival changed during the press.'
};

export function traceText(report) {
  const lines = [report.decision, 'Source · ' + report.source + '   Target · ' + report.target +
    '   Tested · ' + (report.tested ?? 'unknown'), ...report.limits];
  for (const pair of report.unaligned) {
    const mismatch = pair.times.map(t => t === null ? 'end of record' : t + ' ms');
    lines.push(pair.runs.join(' / ') + ' · Steps no longer align (' + mismatch.join(' / ') + ').');
  }
  for (const pair of report.ambiguous) {
    lines.push(pair.runs.join(' / ') + ' · Same logged inputs through ' + pair.ms + ' ms require different decisions. Check for missing inputs or revise the claim.');
  }
  for (const r of report.runs) {
    lines.push('', r.name + ' · expected ' + (r.knownExpected ?? 'unknown') + ' · acknowledged ' + (r.knownActual ?? 'unknown') +
      ' · steps with unknowns ' + r.unknown);
    for (const item of r.issues) lines.push(item.ms + ' ms · ' + explain[item.id]);
  }
  lines.push('', 'Only the supplied rows were compared. Verify the labels, timing, build and physical behaviour separately. Keep power disconnected.');
  return lines.join('\n');
}
