/**
 * Documentation Contracts v1: deterministic research subset.
 * Synthetic examples only. No SAP connector, LLM, or operational action.
 * This module has no dependencies and is shared by Node and the browser.
 */
export const AS_OF = '2026-12-03';
export const OPERATORS = Object.freeze(['>=', '>', '<=', '<', '==', '!=']);
export const RUNTIME = 'NOT_TESTED';

const clone = value => JSON.parse(JSON.stringify(value));
const own = (object, key) => Object.prototype.hasOwnProperty.call(object ?? {}, key);
const plain = value => value !== null && typeof value === 'object' && !Array.isArray(value);
const missing = value => value === undefined ? null : value;
const stamp = value => typeof value === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(value) && !Number.isNaN(Date.parse(value)) && new Date(value).toISOString().slice(0, 10) === value;
const textValue = value => typeof value === 'string' && value.length > 0 && !/[\r\n|]/.test(value);
const identifier = value => typeof value === 'string' && /^[A-Za-z0-9][A-Za-z0-9_.:/-]*$/.test(value);

export function stableStringify(value) {
  if (Array.isArray(value)) return `[${value.map(stableStringify).join(',')}]`;
  if (plain(value)) return `{${Object.keys(value).sort().map(key => `${JSON.stringify(key)}:${stableStringify(value[key])}`).join(',')}}`;
  return JSON.stringify(value);
}

/** Decimal comparison avoids a binary floating point step for accepted inputs. */
function decimal(value) {
  if (typeof value !== 'number' && typeof value !== 'string') return null;
  if (typeof value === 'number' && !Number.isFinite(value)) return null;
  const source = String(value).trim();
  if (source.length > 40 || !/^\+?\d+(?:\.\d+)?$/.test(source)) return null;
  const [whole, fraction = ''] = source.replace(/^\+/, '').split('.');
  return { coefficient: BigInt(whole + fraction), scale: fraction.length };
}

function compareDecimals(left, right) {
  const scale = Math.max(left.scale, right.scale);
  const a = left.coefficient * 10n ** BigInt(scale - left.scale);
  const b = right.coefficient * 10n ** BigInt(scale - right.scale);
  return a < b ? -1 : a > b ? 1 : 0;
}

function checkKeys(object, allowed, path, errors) {
  if (!plain(object)) {
    errors.push(`${path} must be an object.`);
    return;
  }
  for (const key of Object.keys(object)) {
    if (!allowed.includes(key)) errors.push(`Unclassified field: ${path}.${key}.`);
  }
}

function validateSemantics(record) {
  const errors = [];
  checkKeys(record?.scope, ['market', 'environment', 'release'], 'scope', errors);
  for (const key of ['market', 'environment', 'release']) {
    if (!identifier(record?.scope?.[key])) errors.push(`Missing or invalid scope.${key}.`);
  }
  checkKeys(record?.rule, ['field', 'operator', 'threshold', 'unit', 'on_match', 'on_miss'], 'rule', errors);
  for (const key of ['field', 'unit', 'on_match', 'on_miss']) {
    if (!textValue(record?.rule?.[key])) errors.push(`Missing or invalid rule.${key}.`);
  }
  for (const key of ['field', 'on_match', 'on_miss']) if (!identifier(record?.rule?.[key])) errors.push(`rule.${key} must be an identifier without spaces.`);
  if (!OPERATORS.includes(record?.rule?.operator)) errors.push('Unsupported rule.operator.');
  if (decimal(record?.rule?.threshold) === null) errors.push('rule.threshold must be a non-negative plain decimal.');
  if (typeof record?.rule?.threshold === 'string' && record.rule.threshold !== record.rule.threshold.trim()) errors.push('A stored decimal threshold must not contain surrounding whitespace.');
  if (!own(record, 'exception')) errors.push('The exception field must be explicit, including null when none applies.');
  else if (record.exception !== null) {
    checkKeys(record.exception, ['field', 'equals', 'result'], 'exception', errors);
    if (!identifier(record.exception?.field) || !identifier(record.exception?.result)) errors.push('Incomplete exception or invalid exception identifiers.');
    if (typeof record.exception?.equals !== 'boolean') errors.push('exception.equals must be boolean in this research subset.');
  }
  return errors;
}

export function validateContract(record) {
  if (!plain(record)) return ['The contract is missing or is not an object.'];
  const errors = validateSemantics(record);
  checkKeys(record, ['id', 'title', 'domain', 'scope', 'rule', 'exception', 'dependencies', 'owner', 'source', 'effective_from', 'review_by', 'simulation', 'runtime', 'prose'], 'contract', errors);
  for (const key of ['id', 'title', 'domain', 'owner']) {
    if (!textValue(record[key])) errors.push(`Missing or invalid ${key}.`);
  }
  for (const key of ['id', 'domain']) if (!identifier(record[key])) errors.push(`${key} must be an identifier without spaces.`);
  if (record.id === 'none') errors.push('The ID none is reserved for the empty dependency list.');
  checkKeys(record.source, ['id', 'revision'], 'source', errors);
  if (!textValue(record.source?.id) || !textValue(record.source?.revision)) errors.push('Source ID and revision are required.');
  if (!Array.isArray(record.dependencies) || record.dependencies.some(id => !identifier(id) || id === 'none')) errors.push('dependencies must be an array of non-reserved IDs.');
  else if (new Set(record.dependencies).size !== record.dependencies.length) errors.push('Duplicate dependency IDs.');
  if (!stamp(record.effective_from) || !stamp(record.review_by) || record.effective_from > record.review_by) errors.push('Invalid effective/review dates.');
  if (record.simulation !== true || record.runtime !== RUNTIME) errors.push('Research records must retain simulation=true and runtime=NOT_TESTED.');
  if (record.prose !== undefined) {
    checkKeys(record.prose, ['purpose', 'rationale', 'example', 'limits', 'note'], 'prose', errors);
    for (const key of ['purpose', 'rationale', 'example', 'limits', 'note']) {
      if (typeof record.prose?.[key] !== 'string') errors.push(`Missing prose.${key}.`);
    }
  }
  return errors;
}

/** Explicit declared facts; narrative is kept separately, never called lossless. */
export function contractProjection(record) {
  return Object.fromEntries(['id', 'title', 'domain', 'scope', 'rule', 'exception', 'dependencies', 'owner', 'source', 'effective_from', 'review_by', 'simulation', 'runtime'].map(key => [key, clone(record[key])]));
}

export function flattenFacts(value, prefix = '') {
  if (Array.isArray(value)) return [[prefix, stableStringify(value)]];
  if (plain(value)) return Object.keys(value).sort().flatMap(key => flattenFacts(value[key], prefix ? `${prefix}.${key}` : key));
  return [[prefix, stableStringify(value)]];
}

export function diffObjects(expected, actual, path = '') {
  if (stableStringify(expected) === stableStringify(actual)) return [];
  if (plain(expected) && plain(actual)) {
    return [...new Set([...Object.keys(expected), ...Object.keys(actual)])].sort().flatMap(key => diffObjects(expected[key], actual[key], path ? `${path}.${key}` : key));
  }
  return [{ path: path || '(record)', expected: missing(expected), actual: missing(actual) }];
}

function scopeMatches(left, right) {
  return ['market', 'environment', 'release'].every(key => left?.[key] === right?.[key]);
}

export function makeSnapshot(record) {
  return {
    state: 'available',
    scope: clone(record.scope),
    source_revision: record.source.revision,
    rule: clone(record.rule),
    exception: clone(record.exception),
    observed_at: AS_OF,
  };
}

/** Alignment concerns the encoded configuration model, never actual runtime. */
export function compareEvidence(record, snapshot, { asOf = AS_OF } = {}) {
  const result = (status, reasons, differences = []) => ({ status, differences, reasons, runtime: RUNTIME });
  const invalid = validateContract(record);
  if (invalid.length) return result('UNVERIFIED', invalid);
  if (!stamp(asOf)) return result('UNVERIFIED', ['The assessment date is invalid.']);
  if (!snapshot || snapshot.state === 'missing') return result('UNVERIFIED', ['Configuration evidence is missing; stored values do not prove current behavior.']);
  if (snapshot.state === 'conflict') return result('SOURCE_CONFLICT', ['Evidence sources disagree. Select an authoritative resolution before using either as verified.']);
  const problems = [];
  checkKeys(snapshot, ['state', 'scope', 'source_revision', 'rule', 'exception', 'observed_at'], 'snapshot', problems);
  if (snapshot.state !== 'available') problems.push('Unknown evidence state.');
  problems.push(...validateSemantics(snapshot));
  if (!stamp(snapshot.observed_at) || snapshot.observed_at > asOf) problems.push('The observation date is absent, invalid, or in the future.');
  if (snapshot.observed_at < record.effective_from) problems.push('Evidence predates this contract.');
  if (problems.length) return result('UNVERIFIED', problems);
  if (asOf < record.effective_from || asOf > record.review_by) return result('UNVERIFIED', ['This contract is not effective yet or its declared review date has passed.']);
  if (!scopeMatches(record.scope, snapshot.scope)) return result('OUT_OF_SCOPE', ['Evidence belongs to a different market, environment, or release.'], diffObjects(record.scope, snapshot.scope, 'scope'));
  if (snapshot.source_revision !== record.source.revision) return result('UNVERIFIED', ['Evidence is tied to a different policy revision. A newer source is not automatic approval.'], diffObjects(record.source.revision, snapshot.source_revision, 'source_revision'));
  const differences = [
    ...diffObjects(record.rule, snapshot.rule, 'rule'),
    ...diffObjects(record.exception, snapshot.exception, 'exception'),
  ];
  return differences.length
    ? result('DRIFT_DETECTED', ['The encoded configuration differs from the approved synthetic contract. Review the cause before changing policy.'], differences)
    : result('CONFIG_ALIGNED', ['The declared fields match. Free prose, dependencies, source authenticity, and actual runtime still require separate checks.']);
}

/** Single-rule model: dependency outcomes are deliberately not inferred. */
export function evaluateRule(record, input) {
  const result = (status, value, reasons) => ({ status, result: value, reasons, runtime: RUNTIME });
  const invalid = validateContract(record);
  if (invalid.length) return result('UNVERIFIED', 'UNVERIFIED', invalid);
  if (!plain(input)) return result('UNVERIFIED', 'UNVERIFIED', ['Input is missing.']);
  if (['market', 'environment', 'release'].some(key => !textValue(input[key]))) return result('UNVERIFIED', 'UNVERIFIED', ['Market, environment, and release are required.']);
  if (!scopeMatches(record.scope, input)) return result('OUT_OF_SCOPE', 'OUT_OF_SCOPE', ['The rule does not cover this scope.']);
  if (!textValue(input.unit)) return result('UNVERIFIED', 'UNVERIFIED', ['The measurement unit is required.']);
  if (input.unit !== record.rule.unit) return result('OUT_OF_SCOPE', 'OUT_OF_SCOPE', ['No implicit unit or currency conversion is allowed.']);
  const value = decimal(input.value);
  if (value === null) return result('UNVERIFIED', 'UNVERIFIED', ['Use a non-negative plain decimal; blank, ambiguous, exponent, and non-finite inputs are rejected.']);
  if (record.exception !== null) {
    if (typeof input.exception !== 'boolean') return result('UNVERIFIED', 'UNVERIFIED', ['The exception condition is unknown.']);
    if (input.exception === record.exception.equals) return result('DECIDED', record.exception.result, ['The explicit exception takes priority over the numeric condition.']);
  }
  const comparison = compareDecimals(value, decimal(record.rule.threshold));
  const matched = { '>=': comparison >= 0, '>': comparison > 0, '<=': comparison <= 0, '<': comparison < 0, '==': comparison === 0, '!=': comparison !== 0 }[record.rule.operator];
  return result('DECIDED', matched ? record.rule.on_match : record.rule.on_miss, [
    `The single declared condition ${record.rule.field} ${record.rule.operator} ${record.rule.threshold} ${record.rule.unit} is ${matched ? 'true' : 'false'}.`,
    ...(record.dependencies.length ? ['Required dependencies must be checked separately; this is not an end-to-end operational decision.'] : []),
  ]);
}

export function renderCompactMarkdown(record) {
  const { scope, rule, exception, source } = record;
  return [
    `# ${record.id} — ${record.title}`,
    `Domain: ${record.domain}`,
    `Scope: market=${scope.market}; environment=${scope.environment}; release=${scope.release}`,
    `Rule: ${rule.field} ${rule.operator} ${JSON.stringify(rule.threshold)} ${rule.unit} | match: ${rule.on_match} | otherwise: ${rule.on_miss}`,
    exception === null ? 'Exception: none' : `Exception: ${exception.field} = ${JSON.stringify(exception.equals)} | result: ${exception.result}`,
    `Dependencies: ${record.dependencies.length ? record.dependencies.join(', ') : 'none'}`,
    `Owner: ${record.owner}`,
    `Source: ${source.id} | revision: ${source.revision}`,
    `Effective: ${record.effective_from} | review by: ${record.review_by}`,
    'Status: synthetic contract; actual runtime NOT_TESTED.',
  ].join('\n\n');
}

export const renderConciseMarkdown = renderCompactMarkdown;

export function renderFullMarkdown(record) {
  const compact = renderCompactMarkdown(record);
  const [heading, ...facts] = compact.split('\n\n');
  return [
    heading,
    'This is an invented documentation example for a reproducible experiment. It is not a product specification or a production policy.',
    '## Purpose', record.prose.purpose,
    '## Declared contract', facts.join('\n\n'),
    '## Reasoning', record.prose.rationale,
    '## Worked example', record.prose.example,
    '## Limits and open questions', record.prose.limits,
    record.prose.note,
  ].join('\n\n');
}

export function renderContractJSON(record) {
  return JSON.stringify(contractProjection(record));
}

export function renderContractMarkdown(record) {
  return `\`\`\`json\n${JSON.stringify(contractProjection(record), null, 2)}\n\`\`\``;
}

/** This parser handles only our published fixed grammar, not arbitrary prose. */
export function parseContractMarkdown(text) {
  let declared = text;
  const sections = [...text.matchAll(/^## Declared contract$/gm)];
  if (sections.length > 1) throw new Error('Ambiguous declared-contract sections.');
  if (sections.length) {
    const start = sections[0].index + sections[0][0].length;
    const end = text.indexOf('\n\n## Reasoning', start);
    if (end < 0) throw new Error('Missing declared-contract section boundary.');
    declared = text.split('\n', 1)[0] + '\n' + text.slice(start, end);
  }
  const find = expression => {
    const matches = [...declared.matchAll(new RegExp(expression.source, expression.flags + 'g'))];
    if (matches.length !== 1) throw new Error(`Missing or ambiguous declared field: ${expression.source}`);
    return matches[0];
  };
  const title = find(/^# ([^\n]+?) — ([^\n]+)$/m);
  const scope = find(/^Scope: market=([^;\n]+); environment=([^;\n]+); release=([^\n]+)$/m);
  const rule = find(/^Rule: (\S+) (>=|<=|==|!=|>|<) (\S+) (.+?) \| match: (\S+) \| otherwise: (\S+)$/m);
  const exception = find(/^Exception: ([^\n]+)$/m)[1];
  const exceptionParts = exception === 'none' ? null : exception.match(/^(\S+) = (true|false) \| result: (\S+)$/);
  if (exception !== 'none' && !exceptionParts) throw new Error('Unrecognized exception syntax.');
  const dependencies = find(/^Dependencies: ([^\n]+)$/m)[1];
  const source = find(/^Source: ([^\n]+?) \| revision: ([^\n]+)$/m);
  const dates = find(/^Effective: (\S+) \| review by: (\S+)$/m);
  find(/^Status: synthetic contract; actual runtime NOT_TESTED\.$/m);
  return {
    id: title[1], title: title[2], domain: find(/^Domain: ([^\n]+)$/m)[1],
    scope: { market: scope[1], environment: scope[2], release: scope[3] },
    rule: { field: rule[1], operator: rule[2], threshold: JSON.parse(rule[3]), unit: rule[4], on_match: rule[5], on_miss: rule[6] },
    exception: exceptionParts === null ? null : { field: exceptionParts[1], equals: exceptionParts[2] === 'true', result: exceptionParts[3] },
    dependencies: dependencies === 'none' ? [] : dependencies.split(', '),
    owner: find(/^Owner: ([^\n]+)$/m)[1], source: { id: source[1], revision: source[2] },
    effective_from: dates[1], review_by: dates[2],
    simulation: true, runtime: RUNTIME,
  };
}

export function countText(text) {
  return { utf8_bytes: new TextEncoder().encode(text).length, words: (text.match(/[\p{L}\p{N}]+(?:['’\-][\p{L}\p{N}]+)*/gu) ?? []).length };
}

export function serializeRepresentations(records) {
  return {
    full_markdown: records.map(renderFullMarkdown).join('\n\n---\n\n') + '\n',
    concise_markdown: records.map(renderCompactMarkdown).join('\n\n---\n\n') + '\n',
    contract_json: JSON.stringify({ dataset: 'documentation-contracts-v1', as_of: AS_OF, records: records.map(contractProjection) }) + '\n',
  };
}

/** Selection is measured separately from compaction; explicit routing, no search. */
export function buildTaskBundle(records, query) {
  query = query ?? {};
  const errors = [];
  for (const key of ['domain', 'market', 'environment', 'release']) if (!textValue(query?.[key])) errors.push(`Missing query.${key}.`);
  const index = new Map();
  for (const record of records) {
    if (index.has(record.id)) errors.push(`Duplicate contract ID: ${record.id}.`);
    index.set(record.id, record);
  }
  const matched = record => record.domain === query.domain && scopeMatches(record.scope, query);
  const requested = Array.isArray(query?.ids) ? [...new Set(query.ids)] : records.filter(matched).map(record => record.id);
  const selected = new Set();
  const dependencyIds = new Set();
  const missingIds = new Set();
  const active = new Set();
  function visit(id, dependency = false) {
    if (active.has(id)) { errors.push(`Required dependency cycle at ${id}.`); return; }
    if (selected.has(id)) return;
    const record = index.get(id);
    if (!record || !scopeMatches(record.scope, query) || (!dependency && record.domain !== query.domain)) { missingIds.add(id); return; }
    const invalid = validateContract(record);
    if (invalid.length) { errors.push(...invalid.map(error => `${id}: ${error}`)); return; }
    selected.add(id);
    if (dependency) dependencyIds.add(id);
    active.add(id);
    for (const dep of record.dependencies) visit(dep, true);
    active.delete(id);
  }
  if (!errors.length) requested.forEach(id => visit(id));
  const chosen = records.filter(record => selected.has(record.id));
  return {
    status: errors.length || missingIds.size ? 'UNVERIFIED' : chosen.length ? 'READY' : 'EMPTY',
    query: clone(query ?? {}), selected_ids: chosen.map(record => record.id), dependency_ids: [...dependencyIds].sort(), missing_ids: [...missingIds].sort(), errors,
    records: chosen.map(contractProjection),
    markdown: chosen.map(renderCompactMarkdown).join('\n\n---\n\n') + (chosen.length ? '\n' : ''),
    json: JSON.stringify({ scope: query, records: chosen.map(contractProjection) }),
  };
}

/**
 * Source-change triage, not natural-language interpretation.
 * The caller computes changed from an exact source-envelope checksum.
 */
export function assessSourceChange(reference, before, after, { method = 'hybrid', changed = stableStringify(before) !== stableStringify(after) } = {}) {
  if (!['checksum', 'structured', 'hybrid'].includes(method)) throw new Error('Unknown change detector.');
  const answer = (alert, classification, differences = []) => ({ alert, classification, differences, affected_ids: alert ? [reference.id] : [], runtime: RUNTIME });
  if (!changed) return answer(false, 'NO_CHANGE');
  if (method === 'checksum') return answer(true, 'SOURCE_CHANGED_REVIEW');
  const relevant = envelope => envelope && scopeMatches(reference.scope, envelope.scope);
  if (!relevant(before) && !relevant(after)) return answer(false, 'UNRELATED_SCOPE');
  if (!after || after.state === 'missing' || !after.record) return answer(true, 'UNVERIFIED');
  if (after.state === 'conflict') return answer(true, 'SOURCE_CONFLICT');
  if (Array.isArray(after.candidates)) {
    const candidates = after.candidates.filter(candidate => scopeMatches(reference.scope, candidate.scope));
    if (candidates.some(candidate => validateContract(candidate).length)) return answer(true, 'UNVERIFIED');
    if (candidates.length > 1 && candidates.some(candidate => stableStringify(contractProjection(candidate)) !== stableStringify(contractProjection(candidates[0])))) return answer(true, 'SOURCE_CONFLICT');
  }
  if (after.state !== 'available' || after.source_revision !== reference.source.revision) return answer(true, 'UNVERIFIED');
  const invalid = validateContract(after.record);
  if (invalid.length) return answer(true, 'UNVERIFIED', invalid.map(reason => ({ path: '(schema)', expected: 'recognized contract', actual: reason })));
  const differences = before?.record ? diffObjects(contractProjection(before.record), contractProjection(after.record)) : [{ path: '(record)', expected: null, actual: 'new record' }];
  if (differences.length) return answer(true, 'DECLARED_FIELDS_CHANGED', differences);
  return method === 'hybrid' ? answer(true, 'UNCLASSIFIED_TEXT_REVIEW') : answer(false, 'NO_DECLARED_FIELD_CHANGE');
}
