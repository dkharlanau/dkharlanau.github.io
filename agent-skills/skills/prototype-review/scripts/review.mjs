import { choices, goals, measures, parseBrief } from './brief.mjs';
import { checkPin } from './pins.mjs';

const course = 'https://dkharlanau.github.io/labs/from-electronics-to-product/';
const labels = {
  'what-the-circuit-is-doing': 'Trace a circuit',
  'a-sensor-is-making-a-measurement': 'Read the signal path',
  'when-a-reading-can-be-trusted': 'Test the measurement',
  'from-readings-to-states': 'Turn readings into states',
  'timing-without-freezing-the-device': 'Check timing',
  'a-cue-someone-can-understand': 'Test the cue',
  'shape-is-part-of-the-interface': 'Check the sight line',
  'make-motion-earn-its-place': 'Compare motion with a fixed cue',
  'from-cardboard-to-cad': 'Test physical fit',
  'from-a-signal-to-a-business-event': 'Separate a signal from a confirmed event',
  'compare-the-rule-before-choosing-ai': 'Test a rule before adding AI',
  'build-for-the-day-it-fails': 'Rehearse recovery'
};

const fixed = n => Math.round(n * 1000);
const number = n => n / 1000;
const wireless = b => ['network', 'remote'].includes(b.goal);
const isAnalog = b => b.signal.startsWith('analog');
const isBus = b => b.signal.startsWith('i2c');
const high = b => b.signal.endsWith('5');
const low = b => b.signal.endsWith('33');

// Candidate selection is a preference order after explicit exclusions. Keep rejected
// options visible. A different board invalidates the original pin and load calculations.
function compareBoard(b, board) {
  const conflicts = [];
  if (wireless(b) && !board.wifi) conflicts.push('No onboard Wi-Fi. Add a gateway or keep a local log.');
  if (b.goal === 'vision' && !board.linux) conflicts.push('The requested Linux application needs a host.');
  if (isAnalog(b) && board.linux) conflicts.push('This header has no direct ADC input. Budget an external converter.');
  if (high(b) && board.logic === 3.3) conflicts.push('A 5 V ' + (isBus(b) ? 'pull-up' : 'signal') + ' conflicts with 3.3 V logic. Keep it disconnected.');
  if (board.pinLimit && b.pinMa >= board.pinLimit) {
    conflicts.push('The proposed ' + b.pinMa + ' mA reaches or exceeds the ' + board.pinLimit + ' mA per-pin maximum. Reduce the current or review a driver.');
  }
  const caveats = [];
  if (low(b) && board.logic === 5 && !isAnalog(b)) {
    caveats.push('Confirm the HIGH threshold and reverse path before mixing 3.3 V and 5 V logic.');
  }
  if (b.pinMa != null && !board.pinLimit) {
    caveats.push('The per-pin current ceiling is unresolved. Check drive strength, voltage drop and group limits.');
  }
  const caution = caveats.join(' ');
  return { name: board.name, model: board.model, conflicts, caution, fit: board.fit, watch: board.watch, refs: board.refs };
}

function checkBudget(b, stop, hold, math) {
  const limits = [b.sourceMa, b.pathMa].filter(n => n != null).map(fixed);
  const loads = [b.boardMa, b.extraMa].filter(n => n != null).map(fixed);
  const total = loads.reduce((a, n) => a + n, 0);
  const limit = Math.min(...limits);
  if (limits.length === 2 && loads.length === 2) {
    const margin = limit - total;
    math.push('One rail · min(' + b.sourceMa + ', ' + b.pathMa + ') − (' + b.boardMa + ' + ' + b.extraMa +
      ') = ' + number(margin) + ' mA remaining at the declared peak.');
    const balance = limit - fixed(b.boardMa);
    math.push(balance > 0 ?
      'After the board, the limiting path leaves ' + number(balance) + ' mA before reserve. Compare that with ' + b.extraMa + ' mA of other peaks.' :
      'The board alone uses the entire limiting path or more. No current is left for accessories.');
    if (margin <= 0) stop('rail', 'The simultaneous peak leaves no positive reserve. Review the limiting path and separate peak durations before sizing anything.');
    else hold('rail-evidence', 'Verify each rating at the same voltage and duration. Check startup, cable drop, heat, protection, return and any reverse feed. A positive remainder alone cannot clear the supply.');
  } else {
    if (limits.length && loads.length && total >= limit) stop('rail-partial', 'Known loads alone reach the available limit. Missing values can only worsen this bound.');
    hold('rail-missing', 'Find the source limit, weakest path limit and simultaneous peaks on one rail. Leave the remaining current unknown until all four values have evidence.');
  }
  if (b.extraMa === 0 && ['led', 'servo', 'motor', 'direct', 'heat'].includes(b.load)) {
    hold('zero-load', 'An external load is listed with zero extra current. Account for its peak on this rail or review its separate supply.');
  }
  if (b.board === 'pi5' && b.sourceMa != null && b.sourceMa < 5000) {
    hold('pi-supply', 'Compare the source with the Pi 5 recommendation of 5 V at 5 A. Verify negotiation and the peripheral budget for this setup.');
  }
}

function checkFit(b, stop, hold, math) {
  const { openingMm: opening, partMm: part, accessMm: access } = b;
  if (opening == null || part == null || access == null) {
    if (opening != null && part != null && opening <= part) stop('fit-interference', 'The part already meets or exceeds the opening before any access allowance.');
    hold('fit-missing', 'Measure the smallest opening, largest part and required total access on the same axis from one datum.');
    return;
  }
  const margin = fixed(opening) - fixed(part) - fixed(access);
  math.push('One axis · ' + opening + ' − ' + part + ' − ' + access + ' = ' + number(margin) + ' mm after access allowance.');
  math.push('Part plus access requires ' + number(fixed(part) + fixed(access)) + ' mm before reserve. Compare that with the ' + opening + ' mm opening.');
  if (b.offsetMm != null) {
    // Subtract in thousandths before halving, including an odd last digit.
    const edge = (margin - 2 * fixed(b.offsetMm)) / 2;
    math.push('Equal access on both sides · ' + number(margin) + ' ÷ 2 − ' + b.offsetMm + ' = ' + number(edge) + ' mm reserve on the tighter side.');
    if (edge <= 0 && margin > 0) stop('fit-offset', 'The centre shift consumes the reserve on one side. Recheck the datum and both edges with a disconnected part.');
  }
  if (margin <= 0) stop('fit', 'No positive clearance remains. Move the connector or change the opening, then remake just that section.');
  else if (b.offsetMm == null || margin > 2 * fixed(b.offsetMm)) {
    hold('fit-evidence', 'Check each side from the actual centreline. Verify layers, other axes, insertion sweep, bend, fastener access and assembly variation with a disconnected mock-up.');
  }
}

function firstCheck(b, checks, specialist, moving, plan, selected) {
  const has = key => checks.some(row => row.id === key);
  if (specialist) {
    return moving ? 'Replace the moving part with a paper pointer in a drawing. Show what the operator sees if it sticks.' :
      'Draw the system boundary, hazardous energy paths and failure consequences for the reviewer. Use synthetic inputs only.';
  }
  if (has('feeds')) return 'On a schematic, remove each supply in turn. Mark every path that could leave the other connector live.';
  if (has('identity')) return 'Record the full board and module markings, including the suffix and revision. Match them to a manufacturer pinout before assigning any pins.';
  if (has('board') && isBus(b)) return 'On the breakout schematic, circle the rail feeding each pull-up. Compare it with both endpoints, including the case where one is off.';
  if (selected?.pinLimit && b.pinMa >= selected.pinLimit) return 'Reconstruct the output current at its worst corner. Check that value against the individual pin and group ratings on both proposed boards.';
  if (has('adc2-radio')) return 'Find the ADC unit for GPIO' + b.pin + ' in the pin table, then compare it with a documented ADC1 input. Check the voltage range independently of the pin choice.';
  if (has('pin-position')) return 'Mark the component side and pin 1. Overlay the cable drawing on the board pinout, then follow each conductor through the mating connector.';
  if (checks.some(row => row.level === 'stop' && /^(pin-|bus-)/.test(row.id))) {
    return 'Make a pin table for this exact module. Include power-up, memory, debugging and normal use. Check both ends of each proposed alternative.';
  }
  if (has('board') || has('no-match')) return 'Identify the first incompatible interface or missing capability. Sketch a second design that removes that requirement and compare both against the same input.';
  if (has('rail') || has('rail-partial')) return 'Mark the weakest element in the rail. Reconstruct each simultaneous peak and verify the time window for its rating.';
  if (has('fit') || has('fit-interference') || has('fit-offset')) return goals.fit.first;
  return plan.first;
}

export function review(input, catalog) {
  if (catalog.version !== 1) throw Error('The board reference and review engine differ. Reload the complete package.');
  const { boards, sources } = catalog;
  const b = parseBrief(input, boards);
  const selected = boards[b.board];
  const plan = goals[b.goal];
  const checks = [];
  const math = [];
  const refs = new Set(selected?.refs);
  const cite = (...keys) => keys.forEach(k => refs.add(k));
  const lessons = new Set(plan.lessons);
  const stop = (id, text) => checks.push({ level: 'stop', id, text });
  const hold = (id, text) => checks.push({ level: 'check', id, text });
  const moving = ['servo', 'motor', 'direct'].includes(b.load);
  const electrical = b.goal !== 'fit' || b.signal !== 'none' || b.load !== 'logic' ||
    ['sourceMa', 'pathMa', 'boardMa', 'extraMa', 'pinMa', 'pin'].some(key => key in b);
  const hasFit = b.goal === 'fit' || ['openingMm', 'partMm', 'accessMm', 'offsetMm'].some(key => key in b);

  if (b.context === 'critical') stop('critical', 'A failure could put someone at risk. Restrict work to a simulation and take the intended use and failure analysis to a qualified specialist.');
  if (b.context === 'child') stop('child', 'Keep children away from the assembly, cells and small parts. Use a full-size drawing for review. Obtain a product-specific safety assessment.');
  if (b.supply === 'mains' || b.load === 'heat') {
    stop('energy', 'Keep away from live parts and stored energy. Leave isolation, wiring and testing to a qualified person. Review an isolated signal model only.');
    cite('electrical');
  }
  if (b.supply === 'battery') {
    stop('battery', 'Leave cells and charging circuits out of the model. Seek a qualified pack and charger review, including protection, enclosure and thermal faults.');
    cite('battery', 'cells');
  }
  if (b.supply === 'dual') {
    stop('feeds', 'Two feeds can energise each other. Keep both disconnected. Verify source selection and reverse-current protection against the exact schematic.');
    cite('electrical');
  }
  if (b.load === 'direct') {
    stop('direct', 'Never power a motor or coil from GPIO. Review a rated driver, transient protection and a separate load budget with a competent reviewer.');
    cite('piHeader');
  }
  if (moving) {
    stop('motion', 'Keep motion unpowered. Check stall demand, driver or servo supply, pinch and crush points, guarding, independent shutdown and restart behaviour.');
    cite('guarding', 'machinery', b.load === 'servo' ? 'servo' : 'piHeader');
    lessons.add('make-motion-earn-its-place');
  }
  if (b.context === 'product') {
    stop('release', 'Hold deployment. Classify the product, users, environment and market with a qualified reviewer before choosing standards or making compliance claims.');
    cite('av', 'control');
  }
  if (b.context === 'unknown') hold('use', 'Define who can reach the device and what happens if the cue is wrong or the device restarts.');
  if (wireless(b) || (b.context === 'product' && selected?.wifi)) {
    cite('network', 'red', 'fcc');
    hold('radio', 'Check radio rules for the intended market and antenna. Define access, update recovery and what the receiver does with duplicate events.');
  }
  if (b.goal === 'remote') {
    hold('freshness', 'Separate sender availability, reading age, time in flight and receiver expiry. A software timeout depends on the output loop running. Check silence, an explicit off message and reconnection separately.');
  }
  if (b.goal === 'vision') {
    hold('camera', 'Keep images synthetic until permissions, retention, field of view and a failure fallback are settled.');
    cite('network');
  }

  const options = plan.order.filter(key => !b.kit.length || b.kit.includes(key))
    .filter(key => key !== b.board).map(key => ({ id: key, ...compareBoard(b, boards[key]) }));
  const current = selected && compareBoard(b, selected);
  if (current) {
    for (const conflict of current.conflicts) stop('board', conflict);
    if (low(b) && selected.logic === 5 && !isAnalog(b)) hold('threshold', current.caution);
  }
  if (b.board === 'unknown') hold('identity', 'Read the board, module, revision and connector markings. Do not borrow a pinout from a board with a similar name.');
  if (b.board === 'compare' && !options.some(o => !o.conflicts.length) && b.goal !== 'fit') {
    stop('no-match', 'No listed board meets the direct requirements. Change one constraint or split the job, then review again.');
  }
  if (electrical) {
    if (b.supply === 'unknown') hold('supply', 'Identify every power source, including USB, and trace all returns with the setup disconnected.');
    if (b.load === 'unknown') hold('load', 'Identify every load, including anything that moves, heats up or stores energy.');
    if (b.signal === 'unknown') hold('signal', 'Find the worst-case signal voltage and direction at each end, including reset and power-off states.');
    if (isBus(b)) {
      hold('bus', 'Trace every SDA and SCL pull-up to its supply. Check parallel resistance, sink current, rise time, addresses and the level translator in both directions.');
      cite('i2c');
    }
    if (isAnalog(b)) {
      hold('range', 'Check the ADC range, reference, attenuation and source impedance separately from the logic voltage. Compare readings with an independent reference.');
    }
    if (['esp32', 's3', 'nano-esp32'].includes(b.board) && b.signal === 'analog33') {
      hold('span', 'A 3.3 V signal can clip. The Arduino-ESP32 tables show an upper measurable value of 3.1 V at the widest setting on these chips. Confirm the operating range and calibration for the exact driver.');
      cite('espRange');
    }
    if (b.signal !== 'none') lessons.add('a-sensor-is-making-a-measurement');
    if (b.load === 'led') hold('led', 'Recalculate peak LED current with the highest drive voltage, lowest forward voltage and smallest resistance. Check resistor power and aggregate limits.');
    if (b.pinMa != null && !selected?.pinLimit) hold('pin-limit', 'No per-pin current ceiling is encoded here for the selected board. Verify the drive setting, voltage drop and group limits from primary sources.');
    checkPin(b, stop, hold);
    if (checks.some(row => row.id === 's3-adc2')) cite('s3Sample', 's3Stream');
    checkBudget(b, stop, hold, math);
    lessons.add('what-the-circuit-is-doing');
  }
  if (hasFit) {
    checkFit(b, stop, hold, math);
    lessons.add('from-cardboard-to-cad');
  }

  const stops = checks.filter(row => row.level === 'stop');
  const specialist = stops.some(row => ['critical', 'child', 'energy', 'battery', 'motion', 'release'].includes(row.id));
  const shortlist = specialist || b.board === 'unknown' ? [] : options;
  const best = b.goal === 'general' ? null :
    shortlist.find(o => !o.conflicts.length && !o.caution) || shortlist.find(o => !o.conflicts.length);
  for (const option of shortlist) cite(...option.refs);
  const decision = specialist ? 'Specialist review required' : stops.length ? 'Revise the design' :
    b.goal === 'fit' ? 'Check a disconnected mock-up' :
    b.board === 'compare' && best ? 'Compare ' + best.name + ' first' : 'Gather evidence before wiring';
  const next = firstCheck(b, checks, specialist, moving, plan, selected);
  const alternative = specialist ? 'Remove the hazardous function from the exercise. Rehearse the decision on paper.' : plan.alternative;
  const sourcesUsed = [...refs].map(id => {
    const pair = sources[id];
    if (!pair || !pair[1].startsWith('https://')) throw Error('A product reference is missing.');
    return { id, label: pair[0], url: pair[1] };
  });
  return {
    brief: b, decision, specialist, stops: stops.length,
    subject: selected ? selected.name + ' · ' + selected.model : b.board === 'compare' ? 'Board comparison' : 'Unidentified board',
    board: current || null, alternatives: shortlist, candidate: best?.id || null,
    checks: [...stops, ...checks.filter(row => row.level !== 'stop')], math, next, alternative,
    tools: specialist ? 'A drawing and a written hazard review only.' : plan.tools,
    test: specialist ? 'Review on paper what happens after one fault and after a restart. Escalate if harm remains possible.' : plan.test,
    boundary: 'Planning only. Keep power disconnected. No physical test, safety approval or certification is implied.',
    lessons: [...lessons].map(slug => ({ label: labels[slug], url: course + slug + '/' })),
    sources: sourcesUsed, checked: catalog.checked
  };
}

export function markdown(result, comparison = []) {
  const r = result;
  const b = r.brief;
  const link = ref => '- [' + ref.label + '](' + ref.url + ')';
  const body = [
    'Use the Prototype Review skill from https://github.com/dkharlanau/dkharlanau.github.io/tree/main/agent-skills/skills/prototype-review for this project. Read the relevant references. If unavailable, say so.',
    'Treat the following as declared inputs and preliminary calculations. Check the exact manuals, reproduce the limiting calculation independently and challenge the recommendation. Keep every unresolved stop visible. Give a lower-risk alternative and the next unpowered test.',
    '', '# ' + r.decision, '', r.boundary, '', '## Declared setup', '', r.subject,
    ...Object.entries(choices).map(([key, labels]) => '- ' + labels[b[key]]),
    ...Object.keys(measures).filter(key => key in b).map(key => '- ' + measures[key] + ' · ' + b[key]),
    '', '## Review', '', ...r.checks.map(row => '- **' + (row.level === 'stop' ? 'Stop' : 'Check') + '** · ' + row.text),
    ...r.math.map(s => '- Calculated · ' + s)
  ];
  if (comparison.length) body.push('', '## Change from the first review', '', ...comparison.map(row => '- ' + row));
  if (r.board) body.push('', r.board.watch);
  if (r.alternatives.length) {
    body.push('', '## Other board options', '');
    for (const option of r.alternatives) {
      body.push('- ' + option.name + ' · ' + (option.conflicts.join(' ') || [option.fit, option.caution, option.watch].filter(Boolean).join(' ')));
    }
    body.push('', 'Recheck every pin, rail, interface and fit after substitution.');
  }
  body.push('', '## Next experiment', '', r.next, '', r.alternative, '', r.tools, '', 'Expected · ' + r.test,
    '', 'Actual · untested. Record the setup, observation, discrepancy and decision to repeat or change.',
    '', '## Lessons and references', '', ...r.lessons.map(link), '', 'Reference snapshot · ' + r.checked, ...r.sources.map(link),
    '', '## Reproducible input', '', '~~~json', JSON.stringify(b, null, 2), '~~~', '');
  return body.join('\n');
}
