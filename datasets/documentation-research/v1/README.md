# Documentation Contracts Under Change

A reproducible synthetic experiment for [Documentation as a System](https://dkharlanau.github.io/research/documentation-as-a-system/). The [Documentation Workbench](https://dkharlanau.github.io/lab/documentation-workbench/) uses the same JavaScript core and records.

**Dataset version:** 1.0. **Fixed assessment date:** 3 December 2026. **Study status:** author-created exploratory engineering experiment; no independent external review or hidden evaluation set.

## What this experiment asks

Can a small documentation contract produce shorter views while retaining its declared facts? How do change detectors trade unnecessary review against missed meaning? What happens when a new restriction exists only in prose?

The corpus contains twelve invented rules in commerce, SaaS/API, data engineering, and operations. The values do not describe a client, a commercial product, standard SAP behavior, or a recommended production policy. Every exported record carries `simulation: true` and `runtime: "NOT_TESTED"`.

This is a representation and regression experiment. It does not measure LLM answer accuracy, human understanding, retrieval quality, financial savings, or operational reliability.

## Reproduce the results

Run these commands from the repository root with Node.js 18 or newer. The reported run used Node.js 24.22.3. No third-party JavaScript packages are required.

```sh
node scripts/benchmark_documentation.mjs
node scripts/benchmark_documentation.mjs --check
node --test tests/documentation_research.test.mjs
```

The first command writes deterministic outputs. The second checks that the current source reproduces them exactly. The tests also cover cases outside the twelve examples, including precise decimal-string boundaries, missing fields, ambiguous Markdown labels, dependency cycles, and stale evidence.

Exact tokenizer measurements are an optional separate step:

```sh
python3 scripts/measure_documentation_tokens.py
```

That script records its tokenizer version, encoding names, and source hashes in `token-results.json`. The byte and word-group counts in the Node benchmark are not token estimates.

## Files and boundaries

| File | Role |
| --- | --- |
| `corpus.json` | Canonical synthetic records, explanations, scope, provenance, and required dependencies |
| `contract.schema.json` | Structural schema for one record or its declared-field projection; the shared core also enforces semantic checks |
| `scenarios.json` | Seventy-two literal expected outcomes, authored separately from the evaluated functions |
| `changes.json` | Thirty-two controlled source changes with explicit review expectations |
| `tasks.json` | Eight tasks with supplied record IDs, scope, and expected dependency sets |
| `representations/full.md` | Full Markdown with useful rationale, examples, and limits |
| `representations/concise.md` | The same declared contracts in a concise, fixed Markdown grammar |
| `representations/contracts.json` | The same declared contracts as minified JSON |
| `representations/tasks/` | Matched full and concise files containing the same selected record IDs for each task |
| `results.json` | Aggregate counts, source hashes, file hashes, and limits |
| `results-scenarios.json` | Every expected and actual scenario outcome, for all three representations |
| `results-facts.json` | Per-record retention of declared facts |
| `results-changes.json` | Every change, detector decision, error category, and source fingerprint |
| `results.md` | Generated human-readable result tables |
| `authoring-template.md` | A practical authoring template; not a fixture or a measured representation |

The implementation is `assets/js/documentation-research-core.mjs`. Both the browser and the Node runner import it. The benchmark never receives an expected answer as an input to a rule or detector.

## Comparison 1: equal-scope representations

All three views are generated from the same twelve declared contracts. Full Markdown contains additional explanations that may help readers understand the rules. The concise and JSON views omit that narrative intentionally.

The test parses the fixed Markdown grammar or JSON and compares every declared fact with the canonical record. It then runs the same seventy-two literal reference scenarios. There are twenty-three checked fact paths per record, including scope, operator, threshold, unit, exception, dependencies, ownership, dates, source revision, and simulation/runtime markers. An array of dependency IDs is counted as one fact path.

| Representation | UTF-8 bytes | Word groups | Declared facts retained | Reference outcomes |
| --- | ---: | ---: | ---: | ---: |
| Full Markdown | 17,684 | 2,526 | 276/276 | 72/72 |
| Concise Markdown | 5,548 | 667 | 276/276 | 72/72 |
| Minified JSON | 6,774 | 786 | 276/276 | 72/72 |

Concise Markdown uses 68.6% fewer bytes than the full view in this corpus. Minified JSON uses 22.1% more bytes than concise Markdown. Structure has a representation cost; JSON is not automatically the smallest format.

These results establish fidelity for the declared contract fields and scenarios. They do not establish lossless compression of arbitrary prose. A restriction that was never placed in the model may disappear from a compact view. The change experiment makes that failure visible.

Byte counts use UTF-8. Word groups use Unicode letters and numbers, retaining internal apostrophes and hyphens. Formatting and metadata remain included in the files that are counted. No filler paragraphs were added to enlarge the full-document baseline.

## Comparison 2: task selection, with a matched control

The eight tasks supply exact record IDs, domain, market, environment, and release. The selector adds required dependencies. It is a deterministic graph expansion, not a search engine.

Every task has two outputs: `T01.md` is concise, and `T01-full.md` contains the full text of the **same selected records**. This allows two separate comparisons:

1. Whole corpus versus selected records: less context because the task covers fewer contracts.
2. Full versus concise text of the same selected records: less narrative around an unchanged declared contract.

All eight tasks contain their specified dependency sets: thirteen required record occurrences selected, zero missing, and zero unrelated additions. This does not establish that natural-language retrieval would find the right records. A missing dependency, duplicate ID, invalid scope, or dependency cycle produces an unverified bundle in the implementation tests.

## Comparison 3: change detection

The source envelope contains text, a parsed record, scope, source revision, evidence state, and any competing source candidates. All detectors receive the same before/after envelopes. They do not receive event descriptions, category labels, or expected outcomes.

The checksum baseline compares SHA-256 fingerprints of the entire envelope. The structured detector checks relevant declared fields and evidence. The hybrid uses the same structured checks, then asks for review when changed text remains unclassified. It does not pretend to understand that text.

| Change class | Events | Expected action for the target contract |
| --- | ---: | --- |
| Encoded semantic changes | 8 | Review the affected contract |
| Cosmetic or non-normative edits | 8 | No semantic review needed |
| Different scope or release | 4 | Do not flag this target contract |
| Missing, deleted, malformed, or stale evidence | 4 | Mark the affected knowledge unverified |
| Conflicting in-scope candidates | 4 | Preserve the conflict for resolution |
| New restrictions only in prose | 4 | Review meaning outside the schema |

Twenty events require review and twelve do not, according to the literal fixture labels.

| Detector | Relevant alerts | Extra reviews | Missed changes | Correctly ignored | Precision | Recall |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Source checksum | 20 | 12 | 0 | 0 | 62.5% | 100% |
| Scoped structured diff | 16 | 0 | 4 | 12 | 100% | 80% |
| Hybrid review | 20 | 8 | 0 | 4 | 71.4% | 100% |

The structured detector misses all four prose-only restrictions. The hybrid catches them as review candidates and also escalates eight benign edits. The checksum is broad enough to flag all changed envelopes, including four unrelated scopes.

Precision is `relevant alerts / all alerts`. Recall is `relevant alerts / all events requiring review`. These values depend on the deliberately chosen event mixture. They are not estimates of production prevalence. A review candidate is not proof that policy should be changed, and fewer alerts are not a measured saving in working time.

## What the core supports

The research subset has one non-negative decimal comparison, one optional boolean exception, an exact scope, and explicit dependencies. It supports `>`, `>=`, `<`, `<=`, `==`, and `!=`. Units and currencies must match; the core never converts them silently.

Use a decimal string when binary number precision is insufficient. Stored thresholds such as `"9007199254740993"` and `"0.1234567890123456789"` retain their type and precision through the Markdown and JSON views. The evaluator compares accepted decimal strings with integer arithmetic. It does not accept ambiguous separators, exponents, non-finite values, or negative quantities. This is a deliberately bounded grammar, not a general financial or rules engine.

`evaluateRule` evaluates one declared rule. It does not execute its dependencies. `compareEvidence` compares the declared configuration fields and keeps missing, conflicting, expired, and out-of-scope evidence visible. `CONFIG_ALIGNED` never means runtime verified. The fixed assessment date makes this experiment reproducible; a real service needs actual observation times and a domain-specific freshness policy.

The Markdown parser understands only the published fixed grammar. It is not a natural-language extraction system. The prototype does not ingest Confluence, establish source authenticity, resolve conflicting authorities, or approve business-rule changes.

## Interpretation and next study

The useful result is a boundary: declared rules can produce compact, testable views, but automation needs an explicit path for unknown meaning. A smaller context and fewer alerts are useful only when the omitted information is understood.

The next study should use an independently reviewed corpus, realistic document editing history, a strong retrieval baseline, and actual human or model tasks. It should measure migration and authoring effort, critical-error rate, review time, and maintenance after changes. Those costs are not measured here.

This core is a small research adapter, not a replacement for the existing [Process as Code](https://github.com/dkharlanau/process-as-code) source contract or [Decision Tables as Code](https://github.com/dkharlanau/decision-tables-as-code) runtime. A larger experiment should investigate those contracts before expanding another engine.

The dataset follows the repository's [dataset license](https://dkharlanau.github.io/legal/datasets/). No DOI or third-party endorsement is assigned to this experiment.
