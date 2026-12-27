// Screen independent signal assignments. Geometry is optional and never proves connectivity.
import { parseBrief } from './brief.mjs';
import { checkPin, endpoint, positionName } from './pins.mjs';

const record = (v, fields) => v !== null && typeof v === 'object' && !Array.isArray(v)
  && Object.keys(v).every(k => fields.includes(k));
const fields = ['pinUse', 'pin', 'clockPin', 'headerPin', 'clockHeaderPin'];
const round = n => Math.round(n * 1000) / 1000;

function compareTip(header, tip) {
  if (!header || !Array.isArray(tip) || tip.length !== 2 ||
      !tip.every(v => Number.isFinite(v) && Math.abs(v) <= 10000)) {
    throw Error('Use two finite Pico drawing coordinates in mm relative to the board centre, within ±10,000 mm.');
  }
  // Pico Rev3 and Pico W Rev3, figure 3. Component side, centred on the PCB, USB at +Y.
  const pads = Array.from({ length: 40 }, (_, i) => {
    const n = i + 1;
    const row = n <= 20 ? n - 1 : 40 - n;
    const x = n <= 20 ? -8.89 : 8.89;
    const y = round(24.13 - 2.54 * row);
    return { n, xy: [x, y], gap: Math.hypot(tip[0] - x, tip[1] - y) };
  });
  const target = pads[header - 1];
  // Flag a nearer alternative or a tie without asserting continuity or a fabrication tolerance.
  const nearest = Math.min(...pads.map(p => p.gap));
  const closest = pads.filter(p => p.gap - nearest < 1e-9).map(p => p.n);
  return { tipMm: tip, centreMm: target.xy, distanceMm: round(target.gap), closest };
}

export function checkHarness(input, catalog) {
  if (catalog.version !== 1 || !record(input, ['board', 'nets']) ||
      !['pico', 'pico-w', 'nano-esp32'].includes(input.board) || !catalog.boards[input.board]) {
    throw Error('Choose one supported harness board and supply its nets. See the interface review.');
  }
  const { board, nets } = input;
  if (!Array.isArray(nets) || !nets.length || nets.length > 40) throw Error('Use 1 to 40 signal assignments.');
  const ids = new Set();
  const owners = new Map();
  const contacts = [];
  const checks = [];
  for (const net of nets) {
    if (!record(net, ['id', ...fields, 'tipMm', 'clockTipMm']) || typeof net.id !== 'string' ||
        !/^[A-Za-z][A-Za-z0-9-]{0,31}$/.test(net.id) || ids.has(net.id)) {
      throw Error('Use unique short IDs, letters, digits and hyphens, and only documented signal fields.');
    }
    const { id, tipMm, clockTipMm, ...values } = net;
    ids.add(id);
    const b = parseBrief({ ...values, board, goal: 'general' }, catalog.boards);
    if (b.pin == null || ('clockTipMm' in net && b.clockPin == null)) {
      throw Error('Supply a role and pin for every assignment. A clock tip needs a clock pin.');
    }
    const emit = level => (code, text) => checks.push({ level, id: code, net: id, text });
    const stop = emit('stop'), hold = emit('check');
    checkPin(b, stop, hold);
    const roles = b.pinUse === 'spi' ? ['TX', 'SCK'] : b.pinUse === 'bus' ? ['SDA', 'SCL'] : [b.pinUse];
    for (const [i, role] of roles.entries()) {
      const pin = i ? b.clockPin : b.pin;
      const point = endpoint(board, pin);
      const tip = i ? clockTipMm : tipMm;
      if (tip !== undefined && !point?.header) throw Error('Tip coordinates require a supported Pico signal position.');
      if (!point) continue; // checkPin already reported the unsupported pad.
      const { key } = point;
      const owner = owners.get(key);
      if (owner && owner !== id) stop('pin-owner', key + ' is already claimed by ' + owner + '. List a shared bus once and reconcile independent owners from reset.');
      if (!owner) owners.set(key, id);
      const drawing = tip !== undefined ? compareTip(point.header, tip) : {};
      if (drawing.closest?.some(n => n !== point.header)) {
        const pads = drawing.closest.map(n => n + ' (' + positionName(n) + ')').join(', ');
        hold('route-tip', key + ' is ' + drawing.distanceMm + ' mm from the drawn tip. Closest on the plan · ' + pads + '. Verify orientation and each branch. Proximity cannot prove a connection.');
      }
      contacts.push({ id, role, ...point, ...drawing });
    }
  }
  const card = catalog.boards[board];
  return {
    board: card.name, model: card.model, contacts, checks, stops: checks.filter(c => c.level === 'stop').length,
    boundary: 'Keep power disconnected. Compare signal positions with both connector faces. A drawing offset is a planar distance to a pad, rounded to 0.001 mm. It cannot establish continuity, cable length or fit. Review rails, returns, startup and motion separately.',
    sources: card.refs.map(k => catalog.sources[k])
  };
}

export function harnessText(r) {
  const lines = [r.board + ' · ' + r.model, r.stops + (r.stops === 1 ? ' stop condition' : ' stop conditions'), r.boundary, ''];
  for (const c of r.contacts) {
    const coords = c.centreMm ? ' · centre [' + c.centreMm.join(', ') + '] mm · offset ' + c.distanceMm + ' mm' : '';
    lines.push(c.id + ' / ' + c.role + ' · ' + c.key + ' · ' + (c.label || 'position ' + c.header) + coords);
  }
  for (const check of r.checks) lines.push(check.level.toUpperCase() + ' · ' + check.net + ' · ' + check.text);
  return [...lines, '', ...r.sources.map(([title, url]) => title + ' · ' + url)].join('\n');
}
