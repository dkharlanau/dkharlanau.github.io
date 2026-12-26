// Whole words only. A topic on its own is not enough to select a decision.
export function matchPassage(entries, query) {
  const words = new Set(query.toLowerCase().match(/[\p{L}\p{N}]+/gu) || []);
  const matches = entries.filter(({ concepts }) =>
    concepts.length >= 2 && concepts.every(group => group.some(word => words.has(word)))
  );
  return matches.length === 1 ? matches[0] : null;
}

export function readingPrompt(passage) {
  return [
    'Use this public excerpt as evidence. Cite its URL, separate the example from my situation and identify missing facts. Do not speak for the author or approve any action.',
    '',
    passage.question,
    '“' + passage.excerpt + '”',
    passage.title,
    passage.url,
    '',
    'Question to consider',
    passage.check,
  ].join('\n');
}
