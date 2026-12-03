# Documentation Contracts Under Change: v1 results

Synthetic deterministic experiment, dated 3 December 2026. No LLM or human performance was measured. The exact source hashes and per-case outcomes are available in the JSON files.

## Equal-scope representations

| Representation | UTF-8 bytes | Word groups | Declared facts retained | Reference cases passed |
| --- | ---: | ---: | ---: | ---: |
| full_markdown | 17684 | 2526 | 276/276 | 72/72 |
| concise_markdown | 5548 | 667 | 276/276 | 72/72 |
| contract_json | 6774 | 786 | 276/276 | 72/72 |

These views contain the same declared contracts. Full Markdown also contains useful rationale, examples, and limits. The omitted prose is not claimed to be semantically redundant. JSON is minified; human-readable fenced JSON is a separate UI format.

## Source change triage

| Detector | Relevant alerts | Extra reviews | Missed relevant changes | Correctly ignored | Precision | Recall |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| checksum | 20 | 12 | 0 | 0 | 62.5% | 100.0% |
| structured | 16 | 0 | 4 | 12 | 100.0% | 80.0% |
| hybrid | 20 | 8 | 0 | 4 | 71.4% | 100.0% |

The structured detector misses four meaningful prose-only changes. The hybrid escalates unknown text edits, including eight benign edits. The checksum detects every changed source envelope but also asks for review of four unrelated scopes. Precision depends on this deliberately balanced event mixture.

## Task selection

8/8 explicit-ID tasks included their expected dependency sets. This is deterministic graph expansion, not semantic search. Task bundles contain fewer contracts and must not be called a lossless replacement for the whole corpus.

## Reproduce

```sh
node scripts/benchmark_documentation.mjs
node scripts/benchmark_documentation.mjs --check
node --test tests/documentation_research.test.mjs
```

Exact tokenizer measurements, when present in token-results.json, are a separate reproducible step. Byte and word counts here are not token estimates.
