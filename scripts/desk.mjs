#!/usr/bin/env node
import { createServer } from 'node:http';
import { loadWorkspace, read } from './decision-desk/files.mjs';
import { workspace } from './decision-desk/workspace.mjs';

const usage = [
  'node scripts/desk.mjs                         open a local workspace at http://127.0.0.1:4203/',
  'node scripts/desk.mjs search "IDoc status 03" [--json]',
  'node scripts/desk.mjs ask "Should we retry an order after a timeout?"',
  'node scripts/desk.mjs brief "IDoc status 03, no receiver record" --workflow idoc',
  'node scripts/desk.mjs skills [query] | skill <id> | workflows | workflow <id>',
  'node scripts/desk.mjs method | verify'
].join('\n');

function serve(data) {
  const port = Number(process.env.WORKSPACE_PORT || 4203);
  if (!Number.isInteger(port) || port < 1024 || port > 65535) throw Error('Invalid workspace port');
  const host = '127.0.0.1:' + port;
  const files = new Map([['/', ['text/html', read('scripts/decision-desk/workspace.html')]],
    ['/library.json', ['application/json', JSON.stringify(data)]]]);
  for (const file of ['assets/css/tokens.css', 'assets/decision-desk.css', 'assets/decision-engine.mjs',
    'scripts/decision-desk/workspace.mjs', 'scripts/decision-desk/view.mjs', 'scripts/decision-desk/workspace.css',
    'mcp/sap-diagnostics-mcp/src/decision-search.mjs']) {
    files.set('/' + file, [file.endsWith('.css') ? 'text/css' : 'text/javascript', read(file)]);
  }
  const server = createServer((req, res) => {
    res.setHeader('Cache-Control', 'no-store');
    res.setHeader('Content-Security-Policy', "default-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'; object-src 'none'");
    res.setHeader('Referrer-Policy', 'no-referrer');
    res.setHeader('Cross-Origin-Resource-Policy', 'same-origin');
    res.setHeader('X-Content-Type-Options', 'nosniff');
    if (req.headers.host !== host || (req.headers.origin && req.headers.origin !== 'http://' + host)) {
      res.writeHead(403).end();
      return;
    }
    const file = files.get(req.url);
    if (req.method !== 'GET' || !file) return res.writeHead(404).end();
    res.writeHead(200, { 'Content-Type': file[0] + '; charset=utf-8' }).end(file[1]);
  });
  server.on('error', error => {
    console.error(error.code === 'EADDRINUSE' ? 'Port in use. Choose another WORKSPACE_PORT.' : error.message);
    process.exitCode = 1;
  });
  server.listen(port, '127.0.0.1', () => console.log('Open http://' + host + '/ · Ctrl+C to stop'));
}

function main([command = 'web', ...args]) {
  if (['--help', 'help', '-h'].includes(command)) return console.log(usage);
  const data = loadWorkspace();
  const json = args.at(-1) === '--json';
  if (json) args.pop();
  const at = args.indexOf('--workflow');
  const workflowId = at < 0 ? null : args.splice(at, 2)[1];
  if (at >= 0 && (command !== 'brief' || !workflowId)) throw Error('Use brief "question" --workflow <id>');
  const query = args.join(' ').trim();
  if (query.length > 700) throw Error('Use a question of 700 characters or fewer.');
  const emit = (value, text) => console.log(json ? JSON.stringify(value, null, 2) : text);
  if (command === 'web') return serve(data);
  if (command === 'verify') return emit(data.stats, Object.entries(data.stats).map(([k, v]) => k + ' ' + v).join(' · '));
  if (command === 'method') return emit(data.method, data.method);
  const { find, brief, workflow } = workspace(data);
  if (command === 'brief') {
    const result = brief(query, workflowId);
    return emit(result, result);
  }
  if (command === 'workflows') return emit(data.workflows, data.workflows.map(w => w.id + ' — ' + w.task).join('\n'));
  if (command === 'workflow') {
    const flow = workflow(query);
    if (!flow) throw Error('Unknown workflow. Run workflows for the list.');
    return emit(flow, [flow.task, flow.input, ...flow.skills.map(s => data.skills[s].path), flow.result].join('\n'));
  }
  if (command === 'skill') {
    if (!Object.hasOwn(data.skills, query)) throw Error('Unknown skill. Run skills for the list.');
    const skill = data.skills[query];
    return emit(skill, skill.body);
  }
  if (!['ask', 'search', 'skills'].includes(command) || (!query && command !== 'skills')) throw Error(usage);
  const { review, articles, skills, workflows } = find(query, command === 'skills' ? data.stats.skills : 5);
  if (review?.status === 'boundary') return emit(review, review.message);
  const summaries = skills.map(({ name, title, path }) => ({ name, title, path }));
  const skillText = summaries.map(s => s.name + ' — ' + s.title);
  if (command === 'skills') return emit(summaries, skillText.join('\n') || 'No matching skill.');
  const lines = [review.message, ...review.choices || [], ...review.points?.map(p => p.text + ' [' + p.source + ']') || [],
    review.probe, ...review.sources?.slice(0, 3).map((s, i) => '[' + (i + 1) + '] ' + s.title + '\n' + s.url + '\n> ' + s.excerpt) || []];
  if (command === 'ask') return emit(review, lines.filter(Boolean).join('\n\n'));
  const more = [...articles.map(a => a.title + '\n' + a.url + (a.file ? '\n' + a.file : '')), ...skillText,
    ...workflows.map(w => w.id + ' — ' + w.task)];
  return emit({ review, articles, skills: summaries, workflows }, [...lines, ...more].filter(Boolean).join('\n\n'));
}

try { main(process.argv.slice(2)); }
catch (error) { console.error(error.message); process.exitCode = 1; }
