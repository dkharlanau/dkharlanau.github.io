import { createHash } from 'node:crypto';
import { readFileSync, existsSync, realpathSync } from 'node:fs';
import { resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = realpathSync(fileURLToPath(new URL('../../', import.meta.url)));
export function read(name) {
  const path = resolve(root, name);
  if (!path.startsWith(root + sep) || realpathSync(path) !== path) throw Error('Invalid workspace path');
  return readFileSync(path, 'utf8');
}
const json = path => JSON.parse(read(path));
const has = name => existsSync(resolve(root, name));
const origin = 'https://dkharlanau.github.io/';

export function loadWorkspace() {
  const { skills, workflows } = json('ai/skill-map.json');
  for (const [id, s] of Object.entries(skills)) {
    if (!/^[a-z0-9-]+$/.test(id) || s.path !== 'agent-skills/skills/' + id + '/SKILL.md') throw Error('Invalid skill path');
    s.body = read(s.path);
    if (createHash('sha256').update(s.body).digest('hex') !== s.sha256) throw Error('Skill checksum mismatch for ' + id);
  }
  if (workflows.some(w => w.skills.some(s => !Object.hasOwn(skills, s)))) throw Error('A workflow has an unknown skill');
  const articles = json('ai/verified-pages.json').entries
    .filter(a => a.verified === true && a.status === 'reviewed' && a.url.startsWith(origin))
    .map(({ title, url, description, tags }) => ({ title, url, description, tags: tags || [] }));
  if (has('ai/markdown-clusters.json')) {
    const files = new Map(json('ai/markdown-clusters.json').entries.map(a => [a.canonical_url, a.source_file]));
    for (const a of articles) {
      const path = files.get(a.url);
      if (path && /^[\w/.-]+\.md$/.test(path) && !path.includes('..') && has(path)) a.file = path;
    }
  }
  const decisions = json('ai/rag/decisions.json').entries;
  const index = has('SNAPSHOT.json') ? 'ai/decision-evidence.json' : '_site/assets/decision-evidence.json';
  const full = has(index);
  // A clean GitHub copy already has checked passages and the reviewed catalogue.
  // Do not mine raw Markdown, drafts, private folders or unreviewed page bodies.
  const corpus = full ? json(index) : { version: 1, decisions, pages: decisions.map(d => {
    const [url, anchor] = d.url.split('#');
    return { url, title: d.title, sections: [{ anchor, heading: d.question, paragraphs: [d.excerpt] }] };
  }) };
  const eligible = new Set(articles.map(a => a.url));
  const same = (a, b) => a.replaceAll('’', "'") === b.replaceAll('’', "'");
  if (corpus.version !== 1 || corpus.pages.some(p => !eligible.has(p.url)) ||
      corpus.decisions.length !== decisions.length || corpus.decisions.some((d, i) =>
        !eligible.has(d.url.split('#')[0]) || !same(JSON.stringify(d), JSON.stringify(decisions[i])))) {
    throw Error('Evidence differs from the reviewed catalogue. Rebuild the snapshot.');
  }
  const passages = corpus.pages.reduce((n, p) => n + p.sections.reduce((m, s) => m + s.paragraphs.length, 0), 0);
  const stats = { articles: articles.length, passages, decisions: decisions.length,
    skills: Object.keys(skills).length, workflows: workflows.length, full };
  return { articles, skills, workflows, method: read('scripts/decision-desk/METHOD.md'), corpus, stats };
}
