import { createServer } from 'node:http';
import { existsSync, readFileSync } from 'node:fs';
import { createDesk } from '../../assets/decision-engine.mjs';
import { startModel, answer } from './model.mjs';

const read = name => readFileSync(new URL('../../' + name, import.meta.url), 'utf8');
const [binary, weights] = process.argv.slice(2);
if (!binary || !weights) throw Error('Supply paths to a local llama-server and GGUF model.');
const port = Number(process.env.DESK_PORT || 4201);
const host = '127.0.0.1:' + port;
const origin = 'http://' + host;
const snapshot = existsSync(new URL('../../SNAPSHOT.json', import.meta.url));
const corpus = JSON.parse(read(snapshot ? 'ai/decision-evidence.json' : '_site/assets/decision-evidence.json'));
const review = createDesk(corpus);
const html = '<!doctype html><html lang="en" data-desk="model"><meta charset="utf-8">' +
  '<meta name="viewport" content="width=device-width, initial-scale=1"><title>Ask the library · Local AI</title>' +
  '<link rel="stylesheet" href="/assets/css/tokens.css"><link rel="stylesheet" href="/assets/decision-desk.css">' +
  '<main class="page-content">' + read('_includes/decision-desk.html') + '</main></html>';
const files = new Map([['/', ['text/html', html]]]);
for (const name of ['assets/css/tokens.css', 'assets/decision-desk.css', 'assets/decision-desk.mjs',
  'assets/decision-engine.mjs', 'mcp/sap-diagnostics-mcp/src/decision-search.mjs']) {
  files.set('/' + name, [name.endsWith('.css') ? 'text/css' : 'text/javascript', read(name)]);
}

let idle, engine, busy = false;
function unload() {
  engine?.close();
  engine = null;
}
async function ask(question, previous) {
  const result = review(question, previous);
  if (!result.sources) return result;
  clearTimeout(idle);
  try {
    if (!engine) {
      engine = startModel(binary, weights);
      await engine.ready();
    }
    const reply = await answer(engine, result, question, previous);
    if (reply.fallback) unload();
    return reply;
  } catch {
    unload();
    return { ...result, fallback: true };
  } finally {
    idle = setTimeout(unload, 15 * 60 * 1000);
  }
}

const server = createServer(async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('Content-Security-Policy', "default-src 'self'; object-src 'none'; frame-ancestors 'none'; form-action 'none'; base-uri 'none'");
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Referrer-Policy', 'no-referrer');
  const end = (code, mime = 'text/plain', data = '') => {
    res.writeHead(code, { 'Content-Type': mime + '; charset=utf-8' });
    res.end(data);
  };
  if (req.headers.host !== host || (req.headers.origin && req.headers.origin !== origin)) return end(403);
  if (req.method === 'GET' && files.has(req.url)) return end(200, ...files.get(req.url));
  if (req.url !== '/answer' || req.method !== 'POST') return end(404);
  if (req.headers.origin !== origin || req.headers['content-type'] !== 'application/json') return end(403);
  if (busy) return end(429);
  let payload;
  try {
    let data = '';
    req.setEncoding('utf8');
    for await (const chunk of req) {
      data += chunk;
      if (data.length > 9000) return end(413);
    }
    payload = JSON.parse(data);
  } catch { return end(400); }
  const { question, previous = '' } = payload || {};
  if (typeof question !== 'string' || typeof previous !== 'string' || question.length > 700 || previous.length > 700) return end(400);
  if (busy) return end(429);
  busy = true;
  try { end(200, 'application/json', JSON.stringify(await ask(question, previous))); }
  catch { end(500); }
  finally { busy = false; }
});
server.requestTimeout = 15000;
server.listen(port, '127.0.0.1', () => console.log('Decision Desk at ' + origin + '/ · Press Ctrl+C to stop.'));
for (const signal of ['SIGINT', 'SIGTERM', 'SIGHUP']) {
  process.once(signal, () => { unload(); process.exit(0); });
}
