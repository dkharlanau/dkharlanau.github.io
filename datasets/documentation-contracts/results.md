# Documentation benchmark results

Synthetic development experiment, version 0.2.0. Protocol date: 2026-12-03; executed: 2026-12-03.

**Measured:** exact evidence availability and serialized context size; structured drift fixture behaviour. **Not measured:** LLM answer quality, human productivity, production freshness or operating cost.

Corpus: 18 records in 6 domains; 42 fixed tasks, including 6 explanation tasks; 24 drift cases.

Measurement: cl100k_base (tokens); tiktoken 0.14.0.

## Same retrieved records, no context budget

All five projections receive the same BM25 top-three record IDs. Differences here describe representation and included evidence, not improved retrieval.

| Projection | Median context tokens | Evidence retained | Complete tasks |
|---|---:|---:|---:|
| full_markdown | 687 | 140/141 (99.3%) | 41/42 |
| concise_markdown | 459.5 | 138/141 (97.9%) | 39/42 |
| core_markdown | 355 | 132/141 (93.6%) | 35/42 |
| compact_core | 365 | 132/141 (93.6%) | 35/42 |
| task_bundle | 370.5 | 140/141 (99.3%) | 41/42 |

Full unfiltered Markdown is the ceiling: 4152 tokens, 141/141 evidence items, 42/42 complete tasks.

## Shared retrieval and context budgets

Each projection uses ranked first-fit packing of complete records from the same three candidates. A candidate that does not fit is skipped. Scope and exceptions are never cut from an included record.

| Budget (tokens) | Projection | Median actual tokens | Evidence retained | Complete tasks |
|---:|---|---:|---:|---:|
| 256 | full_markdown | 226 | 87.2% | 34/42 |
| 256 | concise_markdown | 154 | 88.7% | 34/42 |
| 256 | core_markdown | 234 | 92.2% | 34/42 |
| 256 | compact_core | 239 | 92.2% | 34/42 |
| 256 | task_bundle | 235 | 95.7% | 38/42 |
| 512 | full_markdown | 451 | 99.3% | 41/42 |
| 512 | concise_markdown | 456 | 97.9% | 39/42 |
| 512 | core_markdown | 355 | 93.6% | 35/42 |
| 512 | compact_core | 365 | 93.6% | 35/42 |
| 512 | task_bundle | 370.5 | 99.3% | 41/42 |
| 1024 | full_markdown | 687 | 99.3% | 41/42 |
| 1024 | concise_markdown | 459.5 | 97.9% | 39/42 |
| 1024 | core_markdown | 355 | 93.6% | 35/42 |
| 1024 | compact_core | 365 | 93.6% | 35/42 |
| 1024 | task_bundle | 370.5 | 99.3% | 41/42 |

## Prefix clipping: negative control

This clips the full corpus in fixed file order without retrieval. It is intentionally weak and is not a substitute for the retrieved Markdown baseline.

| Budget (tokens) | Evidence retained | Complete tasks |
|---:|---:|---:|
| 256 | 9.2% | 3/42 |
| 512 | 13.5% | 5/42 |
| 1024 | 26.2% | 10/42 |

## Structured drift fixtures

Expected state matched in 24/24 designed cases. Only 11 cases have a binary aligned/diverged ground truth. The other 13 cases test abstention, conflict or scope/time boundaries and are excluded from binary precision/recall.

| Method on decisive fixtures | TP | FP | TN | FN | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|
| Mapped-field checker | 7 | 0 | 4 | 0 | 100.0% | 100.0% |
| Source-revision alarm | 6 | 3 | 1 | 1 | 66.7% | 85.7% |

These are functional checks on designed examples. The source-revision alarm is useful for starting a review; it does not claim to identify semantic divergence. The mapped-field checker only knows the declared schema.

## Limits

- Designed, hand-authored development fixtures, not a representative or hidden test set.
- No LLM, production system, user study, elapsed maintenance effort, API cost, or semantic answer accuracy measured.
- Exact evidence availability cannot prove that a model or a person will use it correctly.
- Compact projections use prestructured records; extraction and authoring costs are not included.
- The fixed lexical retriever has no hybrid search, query expansion, reranker, access controls, or temporal filtering.
- The compact-core profile deliberately omits rationale and examples; explanation tasks expose that loss.
- The structured drift checker knows mapped fields and explicitly abstains for unmapped prose; it cannot judge arbitrary text.
- Perfect designed-case drift agreement is a functional fixture result, not real-world precision or recall.
- Context token counts exclude prompts, questions, responses and pricing; other tokenizers give different counts.
- No statistical generalization or confidence interval is claimed for this designed corpus.

## Reproduce

```sh
python3 -m pip install tiktoken==0.14.0
python3 scripts/documentation_benchmark.py --tokenizer cl100k_base
python3 -m unittest discover -s tests -p test_documentation_benchmark.py
```

The JSON result includes corpus, task, event, scorer and renderer SHA-256 hashes, exact missing evidence IDs, selected record IDs and every scored case. Task gold is used only after context construction.
