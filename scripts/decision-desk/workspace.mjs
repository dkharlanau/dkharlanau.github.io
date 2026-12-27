// Shared by the offline web view and the terminal. All query processing is local.
import { createDesk } from '../../assets/decision-engine.mjs';

const common = new Set('an it is to if of at or be on so by in do we me up was has the are how about which and with have after should would from what for can does will this without before our first when whom use'.split(' '));
function words(text) {
  return [...new Set((text.toLowerCase().match(/[\p{L}\d]+/gu) || [])
    .filter(w => w.length > 1 && !common.has(w))
    .map(w => w.length > 4 ? w.replace(/s$/, '') : w))];
}

function rank(rows, query, fields, limit) {
  const keys = words(query);
  if (!query.trim()) return rows.slice(0, limit);
  return rows.map(row => {
    const [name, description] = fields(row);
    const label = new Set(words(name));
    const body = new Set(words(description));
    const score = keys.reduce((n, k) => n + (label.has(k) ? 5 : body.has(k) ? 1 : 0), 0);
    return { row, score };
  }).filter(x => x.score).sort((a, b) => b.score - a.score).slice(0, limit).map(x => x.row);
}

// These are reading routes, not claims of evidence or automatic execution.
const caseSkills = {
  refund: ['business-rule-ownership-analysis', 'control-design'],
  timeout: ['api-contract-troubleshooting', 'integration-contract-change-review', 'interface-ownership'],
  retrieval: ['ai-evaluation-guardrail-testing', 'agent-skill-evaluation'],
  'api-or-event': ['solution-option-evaluation', 'integration-contract-change-review'],
  'integration-cost': ['solution-option-evaluation', 'non-functional-requirements'],
  pilot: ['enterprise-ai-deployment-review', 'ai-evaluation-guardrail-testing'],
  rollback: ['release-readiness', 'failure-mode-resilience-review'],
  citation: ['ai-evaluation-guardrail-testing', 'research-with-coverage'],
  migration: ['data-migration-validation', 'data-reconciliation'],
  revisit: ['architecture-decision-record', 'architecture-fitness-review']
};
const caseWorkflows = { migration: 'migration', 'api-or-event': 'architecture', 'integration-cost': 'architecture',
  revisit: 'architecture', pilot: 'evaluation', retrieval: 'evaluation', citation: 'evaluation' };

export function workspace(data) {
  const decide = createDesk(data.corpus);
  const skills = Object.values(data.skills);
  const workflow = id => data.workflows.find(w => w.id === id);
  function find(query, limit = 5) {
    const review = query.trim() ? decide(query) : null;
    if (review?.status === 'boundary') return { review, skills: [], articles: [], workflows: [] };
    const linked = (caseSkills[review?.id] || []).map(id => data.skills[id]).filter(Boolean);
    const matched = rank(skills, query, s => [s.title + ' ' + s.tags.join(' '), s.outputs.join(' ')], limit);
    const routes = review?.id ? [workflow(caseWorkflows[review.id])].filter(Boolean) :
      rank(data.workflows, query, w => [
        w.id + ' ' + w.task,
        [w.input, ...w.skills, ...data.skills[w.skills[0]].tags].join(' ')
      ], limit);
    return {
      review,
      skills: [...new Set([...linked, ...matched])].slice(0, limit),
      articles: rank(data.articles, query, a => [a.title, a.tags.join(' ') + ' ' + a.description], limit),
      workflows: routes
    };
  }
  function brief(query, flowId) {
    const r = find(query, 3);
    if (!query.trim()) throw Error('Enter a public or fictional question.');
    if (r.review.status === 'boundary') return r.review.message;
    const lines = ['# Decision review', query, data.method];
    if (r.review.message) lines.push(r.review.message);
    if (r.review.choices) return [...lines, ...r.review.choices].join('\n\n');
    if (r.review.points) {
      lines.push('## Guided interpretation', ...r.review.points.map(p => p.text + ' [' + p.source + ']'), r.review.probe);
    }
    if (r.review.sources) {
      lines.push('## Quoted evidence');
      for (const [i, s] of r.review.sources.slice(0, 3).entries()) {
        lines.push('[' + (i + 1) + '] ' + s.title + '\n' + s.url + '\n\n> ' + s.excerpt);
      }
    } else lines.push('No passage was selected. Keep the conclusion open.');
    const flow = flowId ? workflow(flowId) : r.workflows[0];
    if (flowId && !flow) throw Error('Unknown workflow. Run workflows to list the available IDs.');
    if (flow) lines.push('## Suggested workflow · ' + flow.id, flow.task, 'Inputs needed — ' + flow.input, 'Expected result — ' + flow.result);
    const steps = flow ? flow.skills.map(k => data.skills[k]) : r.skills;
    if (steps.length) lines.push('## Skills to read in this folder', ...steps.map((s, i) => (i + 1) + '. ' + s.title + ' — ' + s.path));
    if (r.articles.length) lines.push('## Further reading · verify before citing', ...r.articles.map(a =>
      a.title + '\n' + a.url + (a.file ? '\n' + a.file : '')));
    return lines.join('\n\n');
  }
  return { find, brief, workflow };
}
