---
layout: default
title: "Documentation Contract Study: method and reproduction"
description: "The exact protocol, inputs, scoring rules, limitations and reproduction steps for the synthetic Documentation Contract Study, version 0.2.0."
permalink: /research/executable-knowledge-architecture/method/
type: research_method
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
date: 2026-12-03
updated: 2026-12-03
last_modified_at: 2026-12-03
research_status: "Research in progress · synthetic experiments"
evidence_level: synthetic
primary_topic: documentation-engineering
tags: [documentation, research, markdown, context-engineering]
hide_global_cta: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/research/">Research</a></li>
    <li><a href="/research/executable-knowledge-architecture/">Documentation that can be checked</a></li>
    <li aria-current="page">Method</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Research method · Version 0.2.0</p>
    <h1>Documentation Contract Study: method and reproduction</h1>
    <p class="note-subtitle">What the experiment measures, how the comparisons work, and how to inspect every result.</p>
    <p><strong>Research in progress · synthetic experiments.</strong> Protocol dated <time datetime="2026-12-03">3 December 2026</time>. Human review is pending.</p>
    <p><a href="/research/executable-knowledge-architecture/">Read the research article</a> · <a href="/datasets/documentation-contracts/results.json">Open raw results</a> · <a href="/lab/documentation-contracts/">Try the browser workbench</a></p>
  </header>

  <div class="note-body" markdown="1">

This experiment measures serialized context size, exact evidence availability and classification of designed change cases. It makes no model calls and has no human participants or production connection. The results describe this implementation and its supplied fixtures.

## Inputs and development status

The [corpus](/datasets/documentation-contracts/corpus.json) contains 18 fictional records across commerce, SaaS, integration, data operations, support and ERP. Each contains an ID, ownership, status, effective date, source revision, explicit facts, purpose, rationale and an example.

The [task file](/datasets/documentation-contracts/tasks.json) has 42 questions: 36 decision tasks and six explanation tasks. Their labels require 141 evidence occurrences in total; the same fact required by two questions counts twice. All questions concern the supplied corpus. Unsupported-query handling is not evaluated.

The [change fixtures](/datasets/documentation-contracts/drift-events.json) contain 24 labeled cases. These include changed fields, harmless formatting, absent or incomplete evidence, date boundaries, conflicting snapshots and an explicitly flagged prose change.

These are **hand-authored development fixtures**. Implementation fixes and additional controls were made during the same development session. The evaluation is not preregistered or held out, and its cases are not a representative sample of enterprise documentation. Expected labels are kept separate from context construction, but that separation does not make the study an independent test of generalization.

## Five defined projections

Every projection receives the same source records. All retain title, source, status, effective date, owner and the complete fact strings. The differences below concern presentation and explanatory sections.

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Documentation projections and retained explanatory content">
  <table class="study-table__table">
    <thead><tr><th scope="col">Mode</th><th scope="col">Representation</th><th scope="col">Explanatory content</th></tr></thead>
    <tbody>
      <tr><th scope="row"><code>full_markdown</code></th><td>Markdown with headings and paragraphs</td><td>Purpose, rationale and example</td></tr>
      <tr><th scope="row"><code>concise_markdown</code></th><td>Compact Markdown lines</td><td>Rationale</td></tr>
      <tr><th scope="row"><code>core_markdown</code></th><td>Compact Markdown lines</td><td>None</td></tr>
      <tr><th scope="row"><code>compact_core</code></th><td>Compact JSON evidence array</td><td>None</td></tr>
      <tr><th scope="row"><code>task_bundle</code></th><td>Compact JSON evidence array</td><td>All three sections for explanation tasks; none for decision tasks</td></tr>
    </tbody>
  </table>
</div>

The equal-fields comparison between <code>core_markdown</code> and <code>compact_core</code> controls for serialization overhead. JSON is not assumed to use fewer tokens. The concise Markdown baseline retains rationale so the comparison includes a useful, shorter human-readable alternative.

The renderer sees the task kind, <code>decision</code> or <code>explanation</code>, supplied by the task file. It does not infer that kind from the question. Only <code>task_bundle</code> changes its content in response. No renderer receives the required evidence IDs, expected answer or correct record IDs. Thus the task label is an explicit input, while the answer labels remain confined to scoring.

## Shared retrieval and packing

BM25 ranks records using the same full Markdown text for every mode, with <code>k1=1.2</code> and <code>b=0.75</code>. Text is Unicode-normalized, lowercased and split into word tokens. Query terms are deduplicated. Scores sort descending; record ID resolves ties.

Each mode receives the **same top three candidate IDs**. There are no embeddings, query expansion, reranking, permission filters or temporal filters. This prevents a different retrieval system from explaining a projection's result.

The first comparison includes all three candidates without a budget. The budget comparison uses **256, 512 and 1,024 actual <code>cl100k_base</code> tokens**. In ranked order, the packer includes a whole record if the resulting context fits. Otherwise it skips that candidate and tries the next. It never considers a fourth candidate, splits an included record or optimizes combinations globally. An empty context is possible.

Counts include record-boundary comments and separators in the actual serialized context. They exclude the question, instructions, model response and tool messages. UTF-8 bytes are recorded separately. The published run uses <code>tiktoken 0.14.0</code>; it does not use a characters-per-token estimate.

Two controls have distinct purposes. **Full-corpus Markdown** includes all records and provides an evidence-availability ceiling without a budget. **Prefix clipping** takes the beginning of that corpus in file order, without retrieval. It is an intentionally weak negative control, not a baseline for competent RAG. Its Unicode-safe prefix stays within the measured budget; it is not guaranteed to be the longest possible BPE prefix.

## Exact evidence scoring

Each required ID, such as <code>COM-RET.exception</code>, resolves to a full expected evidence string. The scorer looks for that complete string within the retained block for <code>COM-RET</code>. Finding the same text in another record earns no credit. An identifier alone also earns no credit.

JSON evidence arrays are decoded before matching. Unicode NFC normalization and whitespace normalization remove formatting differences; punctuation, operators, qualifiers and case remain significant. This is exact normalized span matching, not semantic entailment. It may reject an accurate paraphrase, and it cannot establish that surrounding text is non-contradictory or that a reader will use a span correctly.

**Evidence retention** is the number of retained required occurrences divided by all required occurrences. **Complete-task rate** is the share of tasks for which every required span survives. The output also records context size, selected record IDs and missing evidence IDs for each task. Six explanation tasks expose the cost of omitting rationale or examples.

## Drift classification and abstention

The Python checker compares an approved policy with declared structured snapshot fields. Its version 1.0 field model is limited to <code>operator</code>, <code>value</code>, <code>unit</code> and <code>exceptions</code>. It checks schema version, scope, policy revision, effective date, observation date, completeness and the policy's explicit maximum evidence age. The fixtures use a 30-day maximum age. This is a fixture setting, not a recommended universal review period.

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Structured drift checker statuses">
  <table class="study-table__table">
    <thead><tr><th scope="col">Status</th><th scope="col">Meaning in this checker</th></tr></thead>
    <tbody>
      <tr><th scope="row"><code>ALIGNED</code></th><td>Comparable, sufficiently recent declared fields match.</td></tr>
      <tr><th scope="row"><code>DIVERGED</code></th><td>Comparable evidence differs in at least one declared field.</td></tr>
      <tr><th scope="row"><code>UNVERIFIED</code></th><td>Evidence or policy cannot support a comparison, including an unmapped change.</td></tr>
      <tr><th scope="row"><code>CONFLICT</code></th><td>Comparable snapshots disagree.</td></tr>
      <tr><th scope="row"><code>NOT_COMPARABLE</code></th><td>No snapshot matches the policy scope.</td></tr>
      <tr><th scope="row"><code>NOT_ACTIVE</code></th><td>The policy is not effective on the fixture's evaluation date.</td></tr>
    </tbody>
  </table>
</div>

Whitespace and dictionary-key order are normalized for comparison. Unknown schemas, incomplete extraction, stale evidence and explicitly flagged unmapped prose produce abstention. The checker does not discover arbitrary prose meaning; the fixture supplies the unresolved-prose flag. Matching fields do not verify runtime behavior or authenticate the source.

The coarse baseline alerts whenever the source revision differs. That is a review signal, not a semantic classifier. Exact status agreement is reported across all 24 fixtures. Binary precision and recall use only the 11 cases labeled <code>ALIGNED</code> or <code>DIVERGED</code>. The other 13 are excluded from binary scores so abstention and conflicts are not misrepresented as ordinary negatives. Perfect agreement on designed fixtures remains a functional result.

## Reproduce and inspect

Run these commands from a checkout of the site's repository. The published run used Python 3.12.16. Installing the tokenizer and downloading its vocabulary may require network access; the script fails if they are unavailable instead of estimating tokens.

```sh
python3 -m pip install tiktoken==0.14.0
python3 scripts/documentation_benchmark.py \
  --tokenizer cl100k_base \
  --output-dir reports/documentation-contracts
python3 -m unittest discover -s tests \
  -p test_documentation_benchmark.py
python3 -m unittest discover -s tests \
  -p test_documentation_adversarial.py
```

The output directory receives <code>results.json</code>, <code>results.md</code> and a rendered <code>corpus.md</code>. Omitting <code>--output-dir</code> writes into the dataset directory. The optional <code>--tokenizer utf8_bytes</code> runs a separate byte-budget experiment at 1,024, 2,048 and 4,096 bytes; its results are not token-budget measurements.

Inspect the [JSON results](/datasets/documentation-contracts/results.json), [readable output on GitHub](https://github.com/dkharlanau/dkharlanau.github.io/blob/main/datasets/documentation-contracts/results.md), [record schema](/datasets/documentation-contracts/schema.json), [raw benchmark source](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/scripts/documentation_benchmark.py), [raw renderer and checker](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/scripts/lib/documentation_contracts.py), and [raw unit checks](https://raw.githubusercontent.com/dkharlanau/dkharlanau.github.io/main/tests/test_documentation_benchmark.py).

### Published artifact checksums

SHA-256 identifies the files used for this result. The JSON output embeds the seven input/source hashes below. The final entry identifies the published result itself. A later run records its actual execution date and Python version, so its complete output hash can differ even when measured values agree.

```text
b4ff385233bf5b25d15bed1b7ad363e7e9fbe96e5287da5c2e1da394ade497e7  corpus.json
429809d663c99114d769a82884b0e3be07aa3631ebd3287fb78ba84e0537ae05  tasks.json
2b17d126538d6b04d19dffabfb179dc53afe10320b647f10d7d13ac20bcb9e04  drift-events.json
528ffe1392e7fe043bf11e9baebb8095f1a688c51cf6ac747896bff47aa43057  schema.json
57387038830cd6f9dba1a39a9e3753733354371037893e625eba2c818464db0e  scripts/documentation_benchmark.py
05b4f2afa9f49eeb6e08deac5cc4b1ff559066ea714fa0583200f80c11a1d983  scripts/lib/documentation_contracts.py
47342d10209d576134b85ed00ceaeb09a65d1f95fc2ba62ea0ae6a389694144d  tests/test_documentation_benchmark.py
14dc01fcc263f9668d26206ce2a2f6231a4ad1e50f523a8ce3edf09812ed758f  results.json
```

Dataset filenames in this block belong to <code>datasets/documentation-contracts/</code>. Compare the full input hashes before interpreting a reproduction mismatch; a branch URL may later serve a revised file.

## Interpretation and next actions

The [Documentation Contract Lab](/lab/documentation-contracts/) reads the same corpus, but uses a separate JavaScript renderer, simpler comparison rules and a **UTF-8 byte budget**. It works on the selected record; it does not run BM25 or the Python benchmark. Its context format and status labels differ. Browser output sizes should therefore not be compared directly with the benchmark's token counts.

The tool helps inspect record completeness and the consequences of changes. The Python scripts are the reference implementation for the published experiment. Neither implementation establishes automatic extraction quality, human understanding, model answer accuracy, maintenance savings or production freshness. Those require the subsequent studies described in the research article.

  </div>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
