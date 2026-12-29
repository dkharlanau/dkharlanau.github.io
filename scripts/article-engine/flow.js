// Project a Visual Workbench style ordered process or checkpoint tree into HTML.
// Layout belongs to CSS. Branch order comes from nodes, never the order of edges.
function dkFlow(b, helpers) {
  function check(ok, message) {
    if (!ok) throw new Error('Flow: ' + message);
  }
  function record(x, name, fields) {
    check(x && typeof x === 'object' && !Array.isArray(x), name + ' must be an object.');
    for (const key of Object.keys(x)) {
      check(fields.includes(key), name + ' has an unsupported field "' + key + '".');
    }
  }
  function id(value, name) {
    check(typeof value === 'string' && /^[a-zA-Z0-9][a-zA-Z0-9_-]{0,79}$/.test(value),
      name + ' needs an ID of 1–80 letters, digits, underscores or hyphens, starting with a letter or digit.');
    return value;
  }
  function text(value, name, max, optional = false) {
    if (optional && value === undefined) return '';
    check(typeof value === 'string' && (optional || value.trim().length),
      name + ' needs ' + (optional ? 'text.' : 'nonempty text.'));
    check(value.length <= max, name + ' exceeds ' + max + ' characters.');
    check(!/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/.test(value),
      'Remove control characters from ' + name + '.');
    return value.trim();
  }
  check(b && typeof b === 'object' && ['process', 'decision'].includes(b.kind),
    'Choose process or decision.');
  check(helpers && typeof helpers.esc === 'function', 'Missing HTML escaper.');
  const esc = value => helpers.esc(value).replaceAll('{', '&#123;').replaceAll('}', '&#125;');
  const tree = b.kind === 'decision';
  const min = tree ? 3 : 2;
  check(Array.isArray(b.nodes) && b.nodes.length >= min && b.nodes.length <= 24,
    'A ' + b.kind + ' needs ' + min + '–24 nodes.');
  check(Array.isArray(b.edges) && b.edges.length <= 24 * 24, 'Supply a compact list of edges.');
  const nodes = new Map();
  for (const [position, n] of b.nodes.entries()) {
    const name = 'Node ' + (position + 1);
    record(n, name, ['id', 'label', 'note', 'owner']);
    const key = id(n.id, name);
    check(!nodes.has(key), 'Duplicate node ID "' + key + '".');
    nodes.set(key, {
      key, position,
      label: text(n.label, name + ' label', 120),
      owner: text(n.owner, name + ' owner', 80, true),
      note: text(n.note, name + ' note', 500, true),
      parent: null, children: [], via: '', depth: 0
    });
  }
  for (const [i, edge] of b.edges.entries()) {
    const name = 'Edge ' + (i + 1);
    record(edge, name, ['from', 'to', 'label']);
    const from = nodes.get(id(edge.from, name + ' source'));
    const to = nodes.get(id(edge.to, name + ' target'));
    check(from, name + ' names unknown source "' + edge.from + '".');
    check(to, name + ' names unknown target "' + edge.to + '".');
    check(from !== to, name + ' loops back to "' + to.key + '".');
    check(from.position < to.position, name + ' points backwards. Put parents before their children and remove cycles.');
    check(to.parent !== from, 'Duplicate edge from "' + from.key + '" to "' + to.key + '".');
    check(!to.parent, 'Node "' + to.key + '" has multiple parents. Split a join into separate views.');
    if (!tree) check(to.position === from.position + 1, 'A process must connect consecutive nodes. Check ' + name.toLowerCase() + '.');
    to.parent = from;
    to.via = text(edge.label, name + ' label', 100, true);
    from.children.push(to);
  }
  const ordered = Array.from(nodes.values());
  const root = ordered[0];
  let forks = 0, depth = 0;
  for (const n of ordered) {
    // A single parent, strictly earlier in the ordered list, proves reachability.
    check(n === root || n.parent, 'Disconnected node "' + n.key + '". Connect it to a preceding node.');
    if (n.parent) n.depth = n.parent.depth + 1;
    depth = Math.max(depth, n.depth);
    if (n.children.length < 2) continue;
    forks++;
    const labels = new Set();
    n.children.sort((a, z) => a.position - z.position);
    for (const child of n.children) {
      check(child.via, 'Label every branch from "' + n.key + '", including the one to "' + child.key + '".');
      const label = child.via.normalize('NFKC').toLowerCase().replace(/\s+/g, ' ');
      check(!labels.has(label), 'Duplicate branch label "' + child.via + '" at "' + n.key + '".');
      labels.add(label);
    }
  }
  if (tree) {
    check(forks, 'A decision needs at least one fork. For a single path choose process.');
    check(depth <= 8, 'Split the decision into paths of at most eight edges.');
  }
  function body(n) {
    let note = n.note ? '<span class="dkv-flow-note">' + esc(n.note) + '</span>' : '';
    if (n.note.length > 100) {
      note = '<details class="dkv-flow-more"><summary>Details<span class="dkv-flow-sr"> for ' +
        esc(n.label) + '</span></summary>' + note + '</details>';
    }
    return '<div class="dkv-flow-body"><strong class="dkv-flow-name">' + esc(n.label) + '</strong>' +
      (n.owner ? '<span class="dkv-flow-owner">' + esc(n.owner) + '</span>' : '') +
      note + '</div>';
  }
  function process() {
    return '<ol class="dkv-run" role="list" data-steps="' + ordered.length + '">' +
      ordered.map(n => {
        const via = n.children[0]?.via;
        return '<li class="dkv-run-step" data-node="' + n.key + '">' +
          '<span class="dkv-step-index" aria-hidden="true">' + (n.position + 1) + '</span>' +
          body(n) + (via ? '<span class="dkv-step-link"><span aria-hidden="true">→ </span>' +
            '<span class="dkv-flow-sr">To next step </span>' + esc(via) + '</span>' : '') + '</li>';
      }).join('') + '</ol>';
  }
  function decision(n) {
    const options = n.children.length;
    const split = n === root && depth <= 3 && [2, 3].includes(options);
    return '<div class="dkv-fork-node" data-node="' + n.key + '" data-routes="' + options + '">' +
      (n.via ? '<span class="dkv-fork-edge">' + esc(n.via) + '</span>' : '') +
      body(n) + '</div>' +
      (options ? '<ul class="dkv-fork-children" role="list" data-split="' + (split ? options : 0) + '">' +
        n.children.map(child => '<li class="dkv-fork-way">' + decision(child) + '</li>').join('') + '</ul>' : '');
  }
  return '<div class="dkv-flow" data-vwb-kind="' + (tree ? 'checkpoint-flow' : 'process') + '">' +
    (tree ? '<div class="dkv-fork">' + decision(root) + '</div>' : process()) + '</div>';
}
if(typeof module!=='undefined')module.exports=dkFlow;
