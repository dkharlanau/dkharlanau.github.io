// One typed matrix drives both the visual and the exact, script-free study table.
function dkMeasures(b, helpers) {
  'use strict';
  const {esc, uid} = helpers || {};
  const requireValue = (ok, message) => {
    if (!ok) throw new Error('Measures: ' + message);
  };
  requireValue(typeof esc === 'function' && typeof uid === 'string' && /^[A-Za-z][A-Za-z0-9_.:-]*$/.test(uid), 'supply an HTML escape function and a safe, unique id');
  requireValue(b && ['table', 'bar', 'line'].includes(b.kind), 'choose table, bar or line');
  const {kind, columns, rows, decimals = 0} = b;
  const chart = kind !== 'table';
  const plain = (t, limit) => typeof t === 'string' && t.trim().length > 0 && t.length <= limit && !/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/.test(t);
  const canonical = t => t.trim().normalize('NFKC').toLowerCase().replace(/\s+/g, ' ');
  const validNumber = n => Number.isFinite(n) && Math.abs(n) <= Number.MAX_SAFE_INTEGER;
  requireValue(plain(b.title, 400), 'provide a short descriptive title');
  requireValue(b.unit === undefined || b.unit === '' || plain(b.unit, 32), 'use a short unit, such as EUR');
  const unit = (b.unit || '').trim();
  requireValue(Number.isInteger(decimals) && decimals >= 0 && decimals <= 3, 'decimals must be an integer from 0 to 3');
  requireValue(Array.isArray(columns) && columns.length >= 2 && columns.length <= (chart ? 4 : 12), chart ? 'supply a label and 1–3 series' : 'provide 2–12 columns');
  requireValue(Array.from(columns).every(c => plain(c, 150)), 'name each column');
  requireValue(new Set(columns.map(canonical)).size === columns.length, 'column names must be unique');
  requireValue(Array.isArray(rows) && rows.length >= (chart ? 2 : 1) && rows.length <= (chart ? 32 : 256), chart ? 'a chart needs 2–32 rows' : 'a table needs 1–256 rows');
  const labels = new Set();
  for (const [n, row] of rows.entries()) {
    requireValue(Array.isArray(row) && row.length === columns.length, 'row ' + (n+1) + ' needs exactly ' + columns.length + ' cells');
    requireValue(plain(row[0], 240) || validNumber(row[0]), 'supply a row label in row ' + (n+1));
    const key = canonical(String(row[0]));
    requireValue(!labels.has(key), 'duplicate row label at row ' + (n+1));
    labels.add(key);
    for (let j = 1; j < row.length; j++) {
      const cell = row[j];
      requireValue(validNumber(cell) || (!chart && plain(cell, 3000)), 'row ' + (n+1) + ', column ' + (j+1) + (chart ? ' needs a finite numeric value within safe range' : ' needs text or a finite number'));
    }
  }

  const title = esc(b.title);
  const names = columns.slice(1);
  const values = rows.flatMap(row => row.slice(1));
  // A requested decimal count is a minimum for the table. Never round away
  // a distinction, e.g. a small charge that would otherwise appear to be zero.
  const exact = new Intl.NumberFormat('en-GB', {minimumFractionDigits: decimals, maximumFractionDigits: 20});
  function format(n) {
    if (n === 0) return exact.format(0);
    const s = exact.format(n);
    return Number(s.replaceAll(',', '')) === n ? s : String(n);
  }
  function cell(n) {
    if (typeof n !== 'number') return esc(n);
    const number = format(n);
    if (!unit) return number;
    if (unit === '%') return number + '%';
    if (['€', '£', '$', '¥'].includes(unit)) return (n < 0 ? '−' : '') + unit + format(Math.abs(n));
    return number + ' ' + esc(unit);
  }
  function table() {
    const th = columns.map(c => '<th scope="col">' + esc(c) + '</th>').join('');
    const tr = rows.map(([label, ...rest]) => {
      const td = rest.map((v,i) => '<td data-label="' + esc(names[i]) + '">' + cell(v) + '</td>').join('');
      return '<tr><th scope="row">' + esc(String(label)) + '</th>' + td + '</tr>';
    }).join('');
    return '<div class="table-scroll study-table study-table--compact dkv-measure-table" role="region" tabindex="0" aria-label="' + title + '">' +
      '<table class="study-table__table" aria-label="' + title + '"><thead><tr>' + th + '</tr></thead><tbody>' + tr + '</tbody></table></div>';
  }
  if (!chart) return table();

  // A common zero baseline is essential for mixed signs. Line scales use a
  // short sequence of whole, half or quarter steps, rounded outwards.
  let low = Math.min(0, ...values), high = Math.max(0, ...values);
  if (low === high) high = 1;
  const span = high - low;
  requireValue(span >= 1e-15, 'rescale these tiny numbers using a smaller unit');
  const pct = x => +(100 * Math.max(0, Math.min(1, x))).toFixed(7);
  const xPct = i => pct(i / (rows.length - 1));
  const series = i => 'dkv-ms-' + (i + 1);
  const legend = '<div class="dkv-mkey">' +
    names.map((name,i) => '<span class="' + series(i) + '"><i aria-hidden="true"></i>' + esc(name) + '</span>').join('') +
    (unit ? '<span class="dkv-munit">' + esc(unit) + '</span>' : '') + '</div>';

  function bars() {
    const baseline = pct(-low / span);
    const digits = Math.min(18, Math.max(4, ...values.map(v => format(v).length)));
    return '<div class="dkv-mbars" style="--dkv-zero:' + baseline + '%;--dkv-digits:' + digits + 'ch">' +
      rows.map(([label, ...data]) => {
        const tracks = data.map((n,i) => {
          const offset = pct((Math.min(n, 0) - low) / span);
          const width = pct(Math.abs(n) / span);
          return '<div class="dkv-mrow ' + series(i) + '"><div class="dkv-mtrack"><span style="left:' +
            offset + '%;width:' + width + '%"></span></div><strong>' + format(n) + '</strong></div>';
        }).join('');
        return '<div class="dkv-mgroup"><div class="dkv-mlabel">' + esc(String(label)) + '</div><div>' + tracks + '</div></div>';
      }).join('') + '</div>';
  }

  // Labels stay in HTML so changing the width never scales the type. The
  // quantitative geometry alone scales with the plot. End ticks are anchored.
  function categories(level, capacity) {
    const count = Math.min(capacity, rows.length), last = rows.length - 1;
    const indexes = Array.from({length:count}, (_,i) => Math.round(last * i / (count-1)));
    const labels = indexes.map((n,i) => {
      const r = Math.min(n - (indexes[i-1] ?? -Infinity), (indexes[i+1] ?? Infinity) - n);
      const a = 1 + Math.max(0, 2*n-r), b = 1 + Math.min(2*last, 2*n+r);
      return '<span style="grid-column:' + a + ' / ' + b + '">' + esc(String(rows[n][0])) + '</span>';
    }).join('');
    return '<div class="dkv-mx dkv-mx-' + level + '" style="grid-template-columns:repeat(' + 2*last + ',minmax(0,1fr))">' + labels + '</div>';
  }
  function lines() {
    const rough = span / 4, power = Math.pow(10, Math.floor(Math.log10(rough)));
    const step = power * [1,2,2.5,5,10].find(k => k * power >= rough);
    const bottom = Math.floor(low / step), top = Math.ceil(high / step);
    const yPct = n => pct((top - n/step) / (top-bottom));
    const compact = new Intl.NumberFormat('en-GB', {notation:'compact', maximumFractionDigits:2});
    function tick(n) {
      if (!n) return '0';
      const short = Number(n.toPrecision(6));
      if (Math.abs(short) < 0.001 || Math.abs(short) >= 1e12) return short.toExponential().replace('e+', 'e');
      return Math.abs(short) >= 10000 ? compact.format(short) : short.toLocaleString('en-GB', {maximumFractionDigits:6});
    }
    const axis = [], grid = [], paths = [], dots = [];
    for (let t = top; t >= bottom; t--) {
      const y = pct((top-t)/(top-bottom));
      axis.push('<span style="top:' + y + '%">' + tick(t*step) + '</span>');
      grid.push('<span class="dkv-mgrid' + (t === 0 ? ' dkv-mzero' : '') + '" style="top:' + y + '%"></span>');
    }
    for (const [i,name] of names.entries()) {
      const points = rows.map((row,j) => {
        const x = xPct(j), y = yPct(row[i+1]);
        const label = esc(String(row[0])) + ' · ' + esc(name) + ' · ' + cell(row[i+1]);
        dots.push('<span class="dkv-mpoint ' + series(i) + '" style="left:' + x + '%;top:' + y + '%" title="' + label + '"></span>');
        return x + ',' + y;
      }).join(' ');
      paths.push('<polyline class="' + series(i) + '" points="' + points + '" fill="none" vector-effect="non-scaling-stroke" stroke-linejoin="round" stroke-width="2.5"/>');
    }
    const len = Math.max(...rows.map(r => String(r[0]).length));
    const digits = Math.max(...Array.from({length:top-bottom+1}, (_,i) => tick((top-i)*step).length));
    return '<div class="dkv-mline" style="--dkv-ticks:' + digits + 'ch"><div class="dkv-my">' + axis.join('') + '</div>' +
      '<div class="dkv-mplot">' + grid.join('') +
      '<svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">' + paths.join('') + '</svg>' + dots.join('') + '</div>' +
      categories('small', len<=5 ? 3 : 2) + categories('medium', len<=6 ? 5 : 3) + categories('wide', len<=7 ? 7 : 5) +
      '<span class="dkv-mxname">' + esc(columns[0]) + '</span></div>';
  }

  const desc = (kind==='bar' ? 'Grouped bars' : 'Line chart in row order') + ' for ' + rows.length + ' categories. ' +
    names.join(', ') + (unit ? ' in ' + unit : '') + '. Exact data follows.';
  return '<div class="dkv-measures dkv-m-' + kind + '" data-series="' + names.length + '">' +
    '<div role="img" aria-label="' + title + '. ' + esc(desc) + '" aria-describedby="' + uid + '-numbers">' +
    legend + (kind==='bar' ? bars() : lines()) + '</div>' +
    '<details class="dkv-mdata"><summary>View exact values</summary><div id="' + uid + '-numbers">' + table() + '</div></details></div>';
}
if(typeof module!=='undefined')module.exports=dkMeasures;
