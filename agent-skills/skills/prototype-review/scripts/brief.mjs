// The browser and the offline reviewer accept the same small, explicit vocabulary.
export const choices = {
  goal: {
    general: 'Other prototype or repair',
    cue: 'Local inspection cue',
    network: 'Wireless reporting',
    remote: 'Wireless status light',
    timing: 'Timed pulse capture',
    vision: 'Camera with Linux software',
    fit: 'Housing and service access'
  },
  context: {
    unknown: 'Use conditions unknown',
    bench: 'Supervised tabletop model',
    product: 'Product or public installation',
    child: 'Child use or accessible small parts',
    critical: 'Medical, vehicle or protective function'
  },
  supply: {
    unknown: 'Power path unknown',
    usb: 'One isolated low-voltage source',
    dual: 'USB plus another power feed',
    battery: 'Loose cells, pack design or charging',
    mains: 'Mains, high energy or exposed wiring'
  },
  signal: {
    unknown: 'Signal levels unknown',
    none: 'No external signal',
    digital33: '3.3 V digital input to board',
    digital5: '5 V digital input to board',
    i2c33: 'I²C pulled up to 3.3 V',
    i2c5: 'I²C pulled up to 5 V',
    analog33: 'Analogue up to 3.3 V',
    analog5: 'Analogue up to 5 V'
  },
  load: {
    unknown: 'Load unknown',
    logic: 'Logic or onboard cue only',
    led: 'External LED with resistor',
    servo: 'Hobby servo',
    motor: 'Motor, coil or solenoid with driver',
    direct: 'Motor or coil directly on GPIO',
    heat: 'Heater or high-current load'
  },
  pinUse: {
    none: 'Skip this check',
    input: 'Digital input',
    output: 'Digital output',
    adc: 'Analogue input',
    bus: 'I²C pair (SDA and SCL)',
    spi: 'Pico SPI (TX and SCK)'
  }
};

export const measures = {
  pin: 'Logical pin number',
  clockPin: 'Clock pin',
  headerPin: 'Header position on drawing',
  clockHeaderPin: 'Clock header position',
  pinMa: 'Peak per output pin (mA)',
  sourceMa: 'Source rating (mA)',
  pathMa: 'Weakest path rating (mA)',
  boardMa: 'Board peak (mA)',
  extraMa: 'Other simultaneous peaks (mA)',
  openingMm: 'Minimum opening (mm)',
  partMm: 'Maximum part width (mm)',
  accessMm: 'Total access allowance (mm)',
  offsetMm: 'Centre offset (mm)'
};

export const cases = {
  counter: {
    name: 'Wireless inspection counter',
    brief: { goal: 'network', context: 'bench', board: 'esp32', kit: ['uno-r3', 'esp32', 'pico-w'],
      supply: 'usb', signal: 'analog33', load: 'logic', pinUse: 'adc', pin: 25 }
  },
  bus: {
    name: 'A 5 V sensor on a Pico W',
    brief: { goal: 'cue', context: 'bench', board: 'pico-w', supply: 'usb', signal: 'i2c5', load: 'logic', pinUse: 'bus', pin: 4, clockPin: 5 }
  },
  beacon: {
    name: 'Remote status light',
    brief: { goal: 'remote', context: 'bench', board: 'nano-esp32', supply: 'usb', signal: 'none',
      load: 'logic', pinUse: 'output', pin: 'D13' }
  },
  screen: {
    name: 'Pico display cable',
    brief: { goal: 'general', context: 'bench', board: 'pico', supply: 'usb', signal: 'unknown',
      load: 'logic', pinUse: 'spi', pin: 19, clockPin: 18, headerPin: 19, clockHeaderPin: 24 }
  },
  swap: {
    name: 'Move an LED from R3 to R4',
    brief: { goal: 'cue', context: 'bench', board: 'uno-r4', kit: ['uno-r3', 'uno-r4'],
      supply: 'usb', signal: 'none', load: 'led', pinUse: 'output', pin: 8, pinMa: 12 }
  },
  servo: {
    name: 'A servo and a reset',
    brief: { goal: 'cue', context: 'bench', board: 'uno-r3', supply: 'usb', signal: 'none', load: 'servo',
      sourceMa: 1000, pathMa: 500, boardMa: 90, extraMa: 780 }
  },
  case: {
    name: 'A plug trapped by the case',
    brief: { goal: 'fit', context: 'bench', board: 'pi5', supply: 'unknown', signal: 'none', load: 'logic',
      openingMm: 14.2, partMm: 13.6, accessMm: 1.5 }
  },
  kit: {
    name: 'Choose from three boards',
    brief: { goal: 'timing', context: 'bench', board: 'compare', kit: ['uno-r3', 'pico', 'pi5'],
      supply: 'usb', signal: 'digital33', load: 'logic' }
  }
};

export const goals = {
  general: {
    order: ['uno-r3', 'pico', 'uno-r4', 'pico-w', 'esp32', 's3', 'nano-esp32', 'pi5'],
    first: 'Draw the path from one input to the action it should cause. Mark the point where the observed or proposed behaviour first differs from the requirement.',
    alternative: 'Try a paper control or a replay of the input first. Choose hardware only after identifying the timing, interfaces and load the job needs.',
    test: 'Compare one expected input, a missing input and a restart. Record what a person should see in each case. Require an explicit unknown state if the evidence is lost.',
    tools: 'A block diagram, the part markings, a pinout and an expected trace beside the observed one.',
    lessons: ['what-the-circuit-is-doing', 'build-for-the-day-it-fails']
  },
  cue: {
    order: ['uno-r3', 'pico', 'uno-r4', 'pico-w', 'esp32', 's3', 'nano-esp32', 'pi5'],
    first: 'Move one box by hand. A paper cue should offer one inspection, even if the same box stays at the mark.',
    alternative: 'Try a fixed mark and a printed action first. A controller earns its place if the operator needs a changing cue.',
    test: 'Replay clear, present, present, missing, restart and present. Expect one offer. After the gap, require a fresh clear before rearming.',
    tools: 'Paper cards, a ruler, a position reference and a trace of state changes.',
    lessons: ['from-readings-to-states', 'a-cue-someone-can-understand']
  },
  network: {
    order: ['esp32', 'pico-w', 's3', 'nano-esp32', 'pi5', 'uno-r3', 'uno-r4', 'pico'],
    first: 'Give a confirmed inspection an ID. Remove the network in a simulation and replay that ID twice.',
    alternative: 'Keep a local log if nobody needs a live count. Add a gateway only when another person needs timely updates.',
    test: 'Expect one record per confirmed ID, zero completions from presence alone and a visible pending state until receipt. Recheck after a restart.',
    tools: 'A synthetic event log, a local replay script and a record of acknowledgements.',
    lessons: ['from-a-signal-to-a-business-event', 'build-for-the-day-it-fails']
  },
  remote: {
    order: ['pico-w', 'nano-esp32', 'esp32', 's3', 'pi5', 'uno-r3', 'uno-r4', 'pico'],
    first: 'Trace one synthetic update through the exact sender build, receiver settings and visible output. Which versions can actually produce this cue?',
    alternative: 'Compare a local status display with a remote lamp. Keep the local version if silence could be mistaken for a good reading.',
    test: 'Time from the last valid observation and again from sender shutdown. Delay a reply, miss updates past expiry, then restore the same cue. Count visible transitions and check for a repeated cue.',
    tools: 'A build manifest, a simulated clock and a log of sends, accepted updates, expiry and output changes.',
    lessons: ['timing-without-freezing-the-device', 'a-cue-someone-can-understand']
  },
  timing: {
    order: ['pico', 'pico-w', 'uno-r3', 'uno-r4', 'esp32', 's3', 'nano-esp32', 'pi5'],
    first: 'Write down the shortest valid pulse, the longest allowed delay and what a missed edge means.',
    alternative: 'Start with a hardware counter. Consider programmable I/O if the edge pattern exceeds the counter’s capabilities.',
    test: 'Replay a burst, a gap and a counter wrap with recorded timestamps. Require the expected count and flag stale data. Compare with an independent timing trace later.',
    tools: 'A timestamped fixture first. A logic analyser with compatible input ratings can later verify the edge timing.',
    lessons: ['timing-without-freezing-the-device', 'when-a-reading-can-be-trusted']
  },
  vision: {
    order: ['pi5', 'pico', 'esp32', 's3', 'nano-esp32', 'pico-w', 'uno-r3', 'uno-r4'],
    first: 'Use synthetic frames. Write down what a camera adds beyond a switch and which data may leave the device.',
    alternative: 'If a single beam can answer the question, drop the camera and compare a small local controller. Keep timing-critical control independent of Linux.',
    test: 'Replay a stale frame, an obscured view and a restart. Expect an unknown state and no fresh count. Check the result against independent labels.',
    tools: 'Prepared images, a local replay harness, a frame-age log and a retention policy.',
    lessons: ['compare-the-rule-before-choosing-ai', 'when-a-reading-can-be-trusted']
  },
  fit: {
    order: [],
    first: 'Make a full-size paper opening. Include the plug body, cable exit and removal path before fixing the board position.',
    alternative: 'Compare a removable tray with a larger cut-out. Choose the tray if it preserves protection and makes the connector serviceable.',
    test: 'Use a disconnected full-size mock-up. Insert and remove the largest plug without forcing, bending sharply or covering the cue. Record the smallest gap.',
    tools: 'Card, a ruler or calipers, a plug outline and a section through the tightest clearance.',
    lessons: ['shape-is-part-of-the-interface', 'from-cardboard-to-cad']
  }
};

export function parseBrief(input, boards) {
  if (!input || typeof input !== 'object' || Array.isArray(input)) throw Error('Expected one project object.');
  for (const name of Object.keys(input)) {
    if (!['board', 'kit'].includes(name) && !Object.hasOwn(choices, name) && !Object.hasOwn(measures, name)) {
      throw Error('Unknown field. Use the project JSON exported by this review.');
    }
  }
  const brief = { board: 'unknown', kit: [], pinUse: 'none', context: 'unknown',
    supply: 'unknown', signal: 'unknown', load: 'unknown', ...input };
  const known = key => typeof key === 'string' && Object.hasOwn(boards, key);
  if (!known(brief.board) && !['unknown', 'compare'].includes(brief.board)) throw Error('Unknown board. Choose the unidentified option.');
  if (!Array.isArray(brief.kit) || !brief.kit.every(known) || new Set(brief.kit).size !== brief.kit.length) {
    throw Error('Choose distinct, supported boards for the kit.');
  }
  for (const [key, options] of Object.entries(choices)) {
    if (typeof brief[key] !== 'string' || !Object.hasOwn(options, brief[key])) throw Error('Choose a valid ' + key + '.');
  }
  for (const [key, label] of Object.entries(measures)) {
    const value = brief[key];
    if (value === '' || value == null) {
      delete brief[key];
      continue;
    }
    // Use thousandths of the displayed unit so a boundary cannot round into a pass.
    const isPin = key === 'pin' || key === 'clockPin';
    if (isPin && brief.board === 'nano-esp32') {
      if (typeof value !== 'string' || !/^(?:[DA]|GPIO)(?:0|[1-9]\d?)$/i.test(value)) {
        throw Error('On Nano ESP32 enter a label like D3 or A2, or a native GPIO like GPIO6. A bare number depends on the API and pin numbering setting.');
      }
      brief[key] = value.toUpperCase();
      continue;
    }
    if (['headerPin', 'clockHeaderPin'].includes(key)) {
      if (!['pico', 'pico-w'].includes(brief.board) || !['number', 'string'].includes(typeof value)
          || !/^(?:[1-9]|[1-3]\d|40)$/.test(String(value))) {
        throw Error('Use a physical Pico header position from 1 to 40, or leave the field blank.');
      }
      brief[key] = Number(value);
      continue;
    }
    if (!['number', 'string'].includes(typeof value) || !/^\d{1,6}(?:\.\d{1,3})?$/.test(String(value))
      || (isPin && (!Number.isInteger(Number(value)) || Number(value) > 99))
      || (Number(value) === 0 && !['extraMa', 'pin', 'clockPin', 'accessMm', 'offsetMm'].includes(key))) {
      throw Error('Check ' + label + '. ' + (isPin ? 'Enter an integer from 0 to 99.' :
        'Use a decimal point and up to three decimal places. Leave unknowns blank.'));
    }
    brief[key] = Number(value);
  }
  if (('pin' in brief) !== (brief.pinUse !== 'none')) throw Error('Enter both a pin number and its role, or leave both unset.');
  if ('pin' in brief && !known(brief.board)) throw Error('Choose an exact board before testing a pin number.');
  if (brief.pinUse === 'spi' && !['pico', 'pico-w'].includes(brief.board)) {
    throw Error('The hardware SPI pair check covers the first-generation Pico and Pico W only.');
  }
  if (('clockPin' in brief) !== ['bus', 'spi'].includes(brief.pinUse)) {
    throw Error('Supply both lines for a pair, SDA and SCL for I²C or TX and SCK for SPI. Leave the clock blank for a single pin.');
  }
  if (('headerPin' in brief && !('pin' in brief)) || ('clockHeaderPin' in brief && !('clockPin' in brief))) {
    throw Error('Enter a logical GP number for each header position on the drawing.');
  }
  if (brief.pinUse === 'bus' && !brief.signal.startsWith('i2c') && brief.signal !== 'unknown') {
    throw Error('Select the I²C pull-up voltage or unknown levels for a bus check.');
  }
  return brief;
}
