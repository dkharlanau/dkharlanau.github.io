"""Replay the paired library experiment against the clean, frozen source tree."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE.parents[4] / 'scripts'))
from library_evidence import Library, accepted, load_sources, read_json
from retrieval_benchmark import rank


def grade(library, case, method):
    rows = library.search(case['question'], case['mode'], method)
    first = rows[0] if rows else None
    emit = accepted(first)
    passage = first[3] if first else None
    keys = case['sources']
    top = [row[1] for row in rows[:3]]
    correct = bool(top and top[0] in keys)
    supported = bool(correct and emit and all(re.search(pattern, passage.text, re.I) for pattern in case['support']))
    return dict(id=case['id'], split=case['split'], method=method, top3=top, expected=bool(keys),
                hit1=correct, hit3=bool(set(top) & set(keys)), accepted=emit, supported=supported,
                location=passage.location if passage else None, quote=passage.text if passage else None)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('corpus', type=Path)
    parser.add_argument('--split', choices=['development', 'held-out', 'all'], default='all')
    parser.add_argument('--brief', action='store_true', help='print one line per query and method')
    args = parser.parse_args()
    fixture = read_json(HERE / 'cases.json')
    revision = subprocess.check_output(['git', '-C', args.corpus, 'rev-parse', 'HEAD'], text=True).strip()
    if revision != fixture['corpus_revision'] or subprocess.check_output(
            ['git', '-C', args.corpus, 'status', '--porcelain', '--untracked-files=no']):
        parser.error('Use a clean tracked checkout at ' + fixture['corpus_revision'])
    library = Library(load_sources(args.corpus))
    cases = [c for c in fixture['cases'] if args.split in ('all', c['split'])]
    results = [grade(library, c, method) for c in cases for method in ('metadata', 'passage')]
    if args.brief:
        print('case method first-expected top3-expected accepted passage-supported first-source')
        for r in results:
            print(r['id'], r['method'], r['hit1'], r['hit3'], r['accepted'], r['supported'],
                  next(iter(r['top3']), '-'))
        return
    entries = read_json(args.corpus / 'ai/markdown-clusters.json')['entries']
    docs = [dict(id=e['source_file'], text=' '.join([e['title'], e['description'], *e['tags']])) for e in entries]
    concepts = read_json(args.corpus / HERE.parent.relative_to(HERE.parents[4]) / 'concepts.json')
    probes = {c['id']: c['question'] for c in cases if c['id'] in ('idoc', 'compact', 'bike', 'process')}
    if 'compact' in probes:
        probes.update(compact_keywords='compact documentation', bike_keywords='bicycle repair')
    smoke = {key: {mode: rank(question, docs, concepts, mode)[:3] for mode in ('lexical', 'vector', 'hybrid')}
             for key, question in probes.items()}
    print(json.dumps(dict(revision=revision, inventory=Counter(s.kind for s in library.sources),
                          reader_sources=sum(s.eligible for s in library.sources), results=results,
                          teaching_smoke=smoke), indent=2))


if __name__ == '__main__':
    main()
