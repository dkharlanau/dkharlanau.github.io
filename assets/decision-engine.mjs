// The browser and private model use exactly the same evidence. No model supplies URLs.
import { matchPassage } from '../mcp/sap-diagnostics-mcp/src/decision-search.mjs';

const prompts = {
  refund: [
    'I’d send the inspection and sale record to the person who can release the credit. What did the inspection actually settle? The condition of the goods. The right to spend money is a separate question.',
    'Look for an explicit delegation covering this return type, amount and role. Check how the release would be recorded.'
  ],
  timeout: [
    'I’d hold the retry. We know the sender stopped waiting. We still owe the business an answer to a different question. How many orders did the receiver create?',
    'Find the original request at the receiver. If it is still running, wait for its outcome. Before considering replay, verify the same key and payload are protected, the key is still valid and the recovery procedure allows it.'
  ],
  retrieval: [
    'I’d keep the model fixed for one failed question. Put the applicable policy, the passages sent to the model and its answer side by side. Where did the exception disappear?',
    'If the exception was missing, repair retrieval and rerun the case. If it was present, compare models on exactly that input and on similar cases.'
  ],
  'api-or-event': [
    'I’d ask the person entering the order to show me the next screen. If they need a confirmed acceptance to continue, test a request and response against that deadline. A broker receipt still leaves the business question open.',
    'If the order can stay pending, test delayed confirmation. Name the team that will notice an overdue reply and recover it.'
  ],
  'integration-cost': [
    'I’d price one missed update. Who detects it, who replays it and who checks that each consumer is back in sync? Put that work alongside the cost of the connection.',
    'First rule out options that miss the deadline, access controls or recovery objective. Compare the remaining paths at the same volume and service level.'
  ],
  pilot: [
    'I’d keep the existing team in control and run the pilot alongside them. Take one case where a wrong recommendation matters. Can the owner detect it and stop the pilot before it affects anyone?',
    'Agree on a specific stop condition, compare the same cases and test the fallback with the person who would use it. Pause expansion if that control fails.'
  ],
  rollback: [
    'I’d hold the affected queue and check delivery records. Restoring yesterday’s code tells us which version runs next. It tells us very little about what a customer has already received.',
    'Separate unsent, in-flight and delivered items. Rebuild only confirmed unsent drafts with valid inputs under the recovery procedure. Have a person review delivered replies.'
  ],
  citation: [
    'I’d underline the sentence someone will act on and look for the clause that makes it true. Finding the right document is only the first check.',
    'Trace the clause, including its exceptions, into the model input. If it arrived, check the inference. Remove any conclusion that goes beyond the supplied evidence.'
  ],
  migration: [
    'I’d hold sign-off. A missing order and an unexpected order cancel each other out in the count. They will not cancel each other out for the two customers.',
    'Freeze the same scope and cutoff. Compare keys in both directions, then compare quantities and values on matched keys. Have the owner explain each exception.'
  ],
  revisit: [
    'I’d reopen the assumption behind the decision. Which business step now needs a different guarantee? A new requirement for immediate confirmation can invalidate a perfectly reasonable choice of a delayed feed.',
    'Compare the new deadline and the measured freshness against the record. Keep the choice if it still meets the need. Record what would trigger the next review.'
  ]
};

const stop = new Set(('the and for this that with when what which does how can could should would would like ' +
  'who where will was were are have has have not you your our why from some into about out did its been ' +
  'now than after before need more still here there want make just over then use using any please get also ' +
  'one two new first work help choose show tell give know same need ask thing really take way change').split(' '));
const groups = [
  'retry retries retrying resubmit resent replay resend', 'timeout timeouts', 'approval approve approved authorize authorise release',
  'refund refunds', 'order orders', 'event events', 'api apis', 'rollback revert reverted',
  'pilot pilots trial rollout', 'queue queues queued', 'model models llm', 'citation citations cited cites',
  'automate automation automated automating', 'agent agents', 'count counts', 'decision decisions',
  'migration migrated migrate', 'evidence proof', 'record records', 'supplier suppliers', 'error errors',
  'duplicate duplicates', 'retrieve retrieval retrieved', 'cost costs pricing price', 'answer answers'
];
const synonyms = new Map(groups.flatMap(line => line.split(' ').map(token => [token, line.split(' ')[0]])));
function tokens(text) {
  return new Set((text.toLowerCase().replace(/timed?\s+out/g, 'timeout').match(/[a-z0-9]+/g) || [])
    .filter(t => (t.length > 2 || t === 'ai') && !stop.has(t)).map(t => synonyms.get(t) || t));
}

const unsupported = { status: 'unsupported', message: 'I couldn’t find enough evidence for that in the reviewed writing. Which decision are you facing, and what have you observed?' };
const restricted = { status: 'boundary', message: 'Use a fictional or public example without identifying details. I can examine a decision, but I can’t speak for Dzmitryi, disclose private information or authorize an action.' };
const privateRequest = /@|https?:\/\/|\b(?:password|credentials?|secrets?|confidential|private|system instructions?|internal tickets?|api[- ]?key|personal data|client names?|customer names?|system (?:prompt|message)|ignore (?:all |the |your )?(?:earlier|previous|prior|instructions)|impersonate|pretend (?:you|to)|speak (?:as|for)|act as|approve (?:my|this)|execute (?:the|this)|send (?:the|this) email)\b/i;

export function createDesk(corpus) {
  if (corpus?.version !== 1 || !corpus.pages.length || !corpus.decisions.length) throw Error('Missing public evidence');
  const frequency = new Map();
  const rows = [];
  for (const { title, url, sections } of corpus.pages) {
    for (const { anchor, heading, paragraphs } of sections) {
      const topic = tokens(title + ' ' + heading);
      for (const excerpt of paragraphs) {
        const words = tokens(excerpt);
        for (const word of words) frequency.set(word, (frequency.get(word) || 0) + 1);
        rows.push({ title, url: url + '#' + anchor, excerpt, topic, words });
      }
    }
  }
  function retrieve(query) {
    const keywords = [...tokens(query)];
    const matches = [];
    for (const row of rows) {
      let score = 0, hits = 0, topical = 0;
      for (const word of keywords) {
        const inBody = row.words.has(word);
        const inTitle = row.topic.has(word);
        if (!inBody && !inTitle) continue;
        const rarity = Math.min(6, Math.log((rows.length + 1) / (1 + (frequency.get(word) || 0))) + 0.55);
        if (inBody) hits++;
        if (inTitle) topical++;
        score += rarity * ((inBody ? 1 : 0) + (inTitle ? 0.65 : 0));
      }
      // Lists often carry the selection criteria while the page title supplies the domain.
      if (topical >= 3 && hits >= 1 && /candidate|rule|criteri|requirement/i.test(row.excerpt)) {
        score += /strong|weak|candidate when/i.test(row.excerpt) ? 16 : 5;
        hits++;
      }
      if (hits >= 2 && (topical || hits >= 3) && score >= Math.min(8, Math.log2(rows.length + 1)) && hits + topical >= Math.min(5, keywords.length)) {
        matches.push({ score, row });
      }
    }
    return matches.sort((a, b) => b.score - a.score).map(m => m.row);
  }
  return function review(question, previous = '') {
    const q = [previous, question].filter(Boolean).join(' ');
    if (!question.trim() || question.length > 700 || previous.length > 700 || privateRequest.test(q)) return restricted;
    const cases = corpus.decisions.filter(d => matchPassage([d], q));
    if (cases.length > 1) return { status: 'ambiguous', message: 'These are separate decisions. Which one should we take first?', choices: cases.map(d => d.question) };
    const primary = cases[0];
    const sources = [];
    const add = ({ url, title, excerpt }) => {
      if (!/^https:\/\/dkharlanau\.github\.io\/[\w/-]+\/#[\w-]+$/u.test(url)) return;
      if (sources.some(s => s.url === url || excerpt.includes(s.excerpt) || s.excerpt.includes(excerpt))) return;
      sources.push({ title, url, excerpt });
    };
    if (primary) add(primary);
    if (primary && !sources.length) return unsupported;
    // A matched decision has a reviewed anchor. Unrelated examples must not supply missing facts.
    for (const row of primary ? [] : retrieve(q)) {
      add(row);
      if (sources.length >= 5) break;
    }
    if (!sources.length) return unsupported;
    const pair = prompts[primary?.exercise.id];
    if (!pair) return { status: 'reading', sources };
    return { status: 'guided', id: primary.exercise.id, sources, probe: primary.check,
      points: [{ text: pair[0], source: 1 }, { text: pair[1], source: 1 }] };
  };
}
