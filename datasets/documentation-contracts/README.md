# Documentation Contract Study — reproducible fixtures

Version 0.2.0, protocol date 3 December 2026. This directory contains a public synthetic development experiment for the [research article](/research/executable-knowledge-architecture/). The [browser workbench](/lab/documentation-contracts/) is a separate teaching tool. It does not execute the Python benchmark or reproduce its token counts.

The experiment asks two bounded questions:

1. How much exact task evidence remains available under different document projections and context budgets?
2. Can a declared schema distinguish a mapped configuration difference from missing, old, conflicting or incomparable evidence?

It does not measure LLM answers, human reading quality, production behaviour or maintenance savings. All policies, teams, thresholds and identifiers are invented. ERP examples are custom fictional requirements, not claims about standard SAP configuration. The retention examples are fictional policy settings, not legal guidance.

## Files and ownership

| File | Purpose |
|---|---|
| `corpus.json` | Canonical hand-authored corpus: 18 records across six domains |
| `schema.json` | JSON Schema for the corpus; research fixture schema, not a standard |
| `corpus.md` | Generated full Markdown projection; edit the JSON and regenerate |
| `tasks.json` | 42 fixed tasks with separately declared required evidence IDs |
| `drift-events.json` | 24 explicitly labelled structured-change fixtures |
| `results.json` | Full metrics, hashes, per-task missing evidence, retrieved IDs and drift states |
| `results.md` | Generated result table and scope explanation |
| `requirements.txt` | Exact tokenizer package version used in this run |
| `../../scripts/documentation_benchmark.py` | Ranking, packing, independent scoring and reporting |
| `../../scripts/lib/documentation_contracts.py` | Projection and mapped-field comparison functions |
| `../../tests/test_documentation_benchmark.py` | Standard-library regression checks with independent small fixtures |

The `context` field keeps purpose, rationale and a worked example. Each `facts` item has a stable ID, kind, full text and critical flag. Status, source revision, effective date and owner become evidence spans during compilation. The compact profiles retain every rule fact; they never drop a specific exception because a task's expected answer omits it.

## Run the experiment

From the repository root:

```sh
python3 -m venv .venv-documentation
.venv-documentation/bin/python -m pip install -r datasets/documentation-contracts/requirements.txt
PYTHONDONTWRITEBYTECODE=1 .venv-documentation/bin/python scripts/documentation_benchmark.py --tokenizer cl100k_base
PYTHONDONTWRITEBYTECODE=1 .venv-documentation/bin/python -m unittest discover -s tests -p test_documentation_benchmark.py
```

The first tokenizer load may download its vocabulary. A missing dependency or vocabulary fails explicitly. The program never replaces real token counts with estimates. The recorded run used tiktoken 0.14.0, `cl100k_base`, and Python 3.12.16. The exact Python version and execution date are also included in `results.json`.

An optional UTF-8-byte experiment is available, but it uses different units and budgets. Keep its output separate:

```sh
python3 scripts/documentation_benchmark.py --tokenizer utf8_bytes --output-dir /tmp/documentation-byte-results
```

## What is compared

All projections start from the same records. The BM25 ranker indexes the full Markdown, with fixed `k1=1.2`, `b=0.75`, and three candidates per query. It receives only the question and corpus. The renderer receives the record and the declared task kind. The required evidence IDs never enter ranking, projection or packing.

- **Full Markdown** retains metadata, rule facts, purpose, rationale and example.
- **Concise Markdown** keeps metadata, rule facts and rationale.
- **Core Markdown** keeps metadata and rule facts.
- **Compact core JSON** keeps exactly the same evidence as core Markdown, providing a control for serialization overhead.
- **Task bundle** keeps the compact core for decision tasks and adds all narrative context for explanation tasks. The task kind is supplied by the fixture; this experiment does not test intent classification.

The first comparison uses the same three retrieved records without a size budget. The second uses 256, 512 and 1,024 actual `cl100k_base` tokens. A ranked first-fit packer includes whole records and skips a record that does not fit. An included record is never cut before its exception or provenance. This is a simple fixed policy, not an optimized retrieval system.

The full unfiltered corpus provides an evidence ceiling. A prefix-clipped corpus is shown only as a weak negative control, not as the main alternative to structured documentation.

## What the scores mean

A required item earns credit only when its complete normalized text survives inside the correct record. Whitespace and Unicode normalization do not remove negation, comparison operators or exceptions. Compact JSON is decoded before scoring, and its internal record ID must match its container.

**Evidence retention** is the number of retained required evidence instances divided by all required instances. **Complete tasks** require every expected evidence item for that task. Neither measure means a human or model answered correctly. A model could misuse available evidence, and a paraphrase could preserve meaning while failing this deliberately strict exact-span metric.

Six tasks require rationale or a worked example. They make the loss from a rule-only projection visible. All tasks refer to the known corpus; unknown questions, incomplete user requests and unsupported domains are not tested.

The fixtures were created during development, not preregistered or held out from the implementation team. They were not sampled from an enterprise population. There are no confidence intervals or statistical claims of general superiority.

## What the drift states mean

The checker compares approved policy with mapped configuration fields. Supported schema version, nonempty metadata, real ISO dates, matching scope and policy revision, complete extraction, and a declared maximum evidence age are prerequisites. The fixtures use a 30-day evidence-age limit as an invented test setting.

`ALIGNED` means the mapped values match in comparable evidence within that window. It never establishes runtime behaviour. `DIVERGED` means at least one mapped field differs. `UNVERIFIED` covers missing, stale, partial or unsupported evidence and unmapped prose changes. `CONFLICT` records disagreement between comparable snapshots. `NOT_COMPARABLE` and `NOT_ACTIVE` keep scope and effective-time boundaries separate.

A missing field in a snapshot marked `complete` is treated as a deletion. A partial extraction must state `coverage: partial` and receives `UNVERIFIED` instead. The checker relies on that coverage declaration; it does not prove that an upstream adapter extracted everything.

The source-revision baseline raises a review alarm when a source revision changes. It is not a semantic checker. Binary precision and recall are calculated only over the 11 designed cases with an aligned/diverged ground truth. The other 13 states are reported separately. Perfect agreement on designed fixtures is a functional result, not estimated real-world detection quality.

## Main interpretation

Core Markdown and compact JSON preserve the same evidence; Markdown is slightly smaller in this corpus. The useful change is selecting appropriate content, retaining provenance and keeping exceptions attached to rules. Switching file formats alone does not deliver those properties.

A task bundle retained the same evidence as retrieved full Markdown at a lower median context size. At a 512-token budget both completed 41 of 42 evidence sets. The remaining failure was a retrieval miss, which compression did not fix. The core-only projections lost evidence needed by explanation questions.

A next evaluation needs an independently authored corpus, a frozen test set, stronger retrieval baselines, real models with fixed versions and settings, and a human task study. Measure extraction errors, authoring time and review effort before making an operating-cost claim.
