#!/usr/bin/env python3
"""Flag passages for a human ear edit; never score or certify a manuscript."""
from __future__ import annotations
import argparse
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def spoken_candidate(body, item):
    fragment = item['url'].partition('#')[2]
    if fragment:
        html_anchor = re.search(r'<h[1-6]\b[^>]*\bid=[\"\']' + re.escape(fragment) + r'[\"\'][^>]*>.*?</h[1-6]>', body, re.I | re.S)
        section_anchor = re.search(r'<section\b[^>]*\bid=[\"\']' + re.escape(fragment) + r'[\"\'][^>]*>', body, re.I)
        md_anchor = re.search(r'^\{:\s*#' + re.escape(fragment) + r'\s*\}\s*$', body, re.M)
        if html_anchor:
            body = body[html_anchor.end():]
        elif section_anchor:
            body = body[section_anchor.end():]
        elif md_anchor:
            body = body[md_anchor.end():]
        else:
            return None
    stop = re.escape(item['stop_before'])
    # Only a section boundary, never a mention of the same phrase in narration.
    boundaries = [m.start() for pattern in (
        r'^#{1,6}\s*' + stop + r'[^\n]*$',
        r'^\*\*' + stop + r'[^*\n]*\*\*',
        r'<h[1-6]\b[^>]*>\s*' + stop + r'[^<]*</h[1-6]>',
    ) for m in re.finditer(pattern, body, re.I | re.M)]
    if not boundaries:
        return None
    body = body[:min(boundaries)]
    body = re.sub(r'(?ms)^\s*(`{3,}|~{3,})[^\n]*\n.*?^\s*\1\s*$', '', body)
    body = re.sub(r'<(?:figure|details|pre|nav)\b[^>]*>.*?</(?:figure|details|pre|nav)>', '', body, flags=re.I | re.S)
    body = re.sub(r'\{%.*?%\}|\{\{.*?\}\}|^\{:[^}]+\}\s*$', '', body, flags=re.S | re.M)
    body = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', body)
    body = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', body)
    body = re.sub(r'^#{1,6}\s+[^\n]*$', '', body, flags=re.M)
    body = re.sub(r'<h[1-6]\b[^>]*>.*?</h[1-6]>', '', body, flags=re.I | re.S)
    body = re.sub(r'<[^>]+>', ' ', body)
    return ' '.join(html.unescape(body).replace('**', '').split())


def findings(text):
    words = len(re.findall(r"\b[\w]+(?:['’.-][\w]+)*\b", text))
    sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text) if s.strip()]
    frequent = {phrase: len(re.findall(r'\b' + phrase + r'\b', text, re.I)) for phrase in ('I would', 'imagine', 'suppose', 'let us', 'the point is')}
    long_sentences = [s for s in sentences if len(s.split()) > 35]
    visual_only = [s for s in sentences if re.search(r'\b(?:as you can see|diagram below|table above|shown below)\b', s, re.I)]
    return {'candidate_words_approx': words, 'repeated_transitions': frequent,
            'long_sentences_over_35_words': len(long_sentences),
            'long_sentence_examples': long_sentences[:2],
            'visual_reference_examples': visual_only[:2]}


def audit(root=ROOT):
    groups = json.loads((root / '_data/podcast_reading_list.json').read_text())['groups']
    out = []
    for group in groups:
        for item in group['items']:
            _, body = (root / item['source']).read_text().split('\n---\n', 1)
            spoken = spoken_candidate(body, item)
            out.append({'url': item['url'], 'declared_spoken_words': item['words'],
                        'status': 'manual boundary review needed' if spoken is None else 'editorial signals only',
                        **(findings(spoken) if spoken else {})})
    return {'scope': 'Approximate text heuristics; verify each boundary and read the manuscript aloud. These flags are not a pass, failure, or listening result.', 'items': out}


def main():
    p = argparse.ArgumentParser(); p.add_argument('--output', type=Path); args = p.parse_args()
    result = json.dumps(audit(), ensure_ascii=False, indent=2) + '\n'
    if args.output:
        args.output.write_text(result, encoding='utf-8')
    else:
        print(result, end='')

if __name__ == '__main__':
    main()
