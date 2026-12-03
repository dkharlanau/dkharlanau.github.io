---
layout: default
title: "Documentation as a System: Compact, Testable and Kept Current"
description: "An engineering study of structured Markdown, task-specific context and documentation drift, with a reproducible synthetic benchmark and browser workbench."
permalink: /research/documentation-as-a-system/
type: research_brief
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
date: 2026-12-03
updated: 2026-12-03
last_modified_at: 2026-12-03
author: "Dzmitryi Kharlanau"
evidence_level: medium
source_count: 14
hide_global_cta: true
topics:
  - documentation
  - knowledge-engineering
  - context-engineering
  - change-impact
  - enterprise-architecture
related_atlas:
  - /atlas/automation/operational-memory-for-sap-ams/
related_research:
  - /research/briefs/knowledge-graphs-for-support-memory/
next_actions:
  - Independently review the corpus and expected outcomes
  - Evaluate strong retrieval and compression baselines with real language models
  - Measure maintenance effort and human task completion in a bounded pilot
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/research/">Research</a></li><li aria-current="page">Documentation as a System</li></ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Engineering research · First experimental release</p>
    <h1>Documentation as a System</h1>
    <p class="note-subtitle">How to keep useful knowledge compact, testable and connected to change.</p>
    <p class="article-provenance">Dzmitryi Kharlanau · 3 December 2026 · Synthetic experiments; independent editorial review pending.</p>
  </header>

  <aside class="atlas-meta-panel" aria-label="Research navigation">
    <p>Explore the method, measured results and practical limits.</p>
  </aside>

  <div class="note-body" markdown="1">

A team changes an approval threshold. The configuration is updated. The project specification, support guide and onboarding page still describe the old value. An AI assistant retrieves all three and gives a confident answer with three citations. The citations make the answer easier to inspect; they do not make the rule current.

This is the problem I want to investigate: **how can documentation become a maintained part of a system, with a clear owner, a useful scope and evidence that can be checked?** The question applies to enterprise applications, APIs, data pipelines and operational procedures. SAP is one possible setting.

The proposal is to combine readable Markdown with small structured records for important rules, explicit source references, executable examples and controlled update checks. Generate compact views for a specific task. Keep explanations and source evidence available when a short answer is insufficient.

This first release contains an executable experiment and a browser tool. It measures representation size, agreement with specified rule scenarios and review signals after controlled changes. It does not yet measure language-model answer quality, real maintenance hours or human comprehension.

**Start here:** [Open the Documentation Workbench](/lab/documentation-workbench/) · [Inspect the experiment and source files](https://github.com/dkharlanau/dkharlanau.github.io/tree/main/datasets/documentation-research/v1) · [Read the raw results](/datasets/documentation-research/v1/results.json).

**Related experiment:** [Documentation that can be checked](/research/executable-knowledge-architecture/) examines required evidence availability under shared lexical retrieval and fixed context budgets. Its [Documentation Contract Lab](/lab/documentation-contracts/) supports record editing and context inspection. It uses a separate corpus and evaluation protocol.

## 1. What useful documentation must let a reader do

“Write better documentation” is too broad to guide a design. A better starting point is a task: explain why a decision was made, make a safe change, diagnose an incident or check an exception.

A developer investigating API retries needs the permitted methods, error conditions and retry limits. A data engineer needs to know whether a freshness limit measures event time or ingestion time. A consultant needs the organizational scope and effective release of a business rule. A new colleague also needs enough explanation to understand why the rule exists.

These needs overlap, but they are not identical. A short reference may be excellent during an incident and inadequate during onboarding. Diátaxis explicitly separates tutorials, how-to guides, reference and explanation. Those are reader purposes, not four levels of compression. [1](#sources)

For this study, I propose the following requirements. They are design choices to test, not a universal documentation standard.

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Documentation requirements" markdown="1">

| Requirement | What the reader should be able to establish | Practical check |
|---|---|---|
| Scope | Where the statement applies, and where it does not | Product, environment, version and relevant business scope are explicit |
| Meaning | Exact conditions, units, exceptions and precedence | Boundary and negative examples accompany important rules |
| Evidence | Where a statement came from | Source identifier, revision and specific location are retained |
| Ownership | Who can resolve ambiguity or approve a change | One accountable owner or owning team is recorded |
| Change awareness | Which statements may be affected by a change | Dependencies and invalidation signals exist |
| Task fit | The information is usable for the current job | A concise view can expand to rationale and evidence |
| Honest uncertainty | Missing, stale or conflicting information remains visible | Unknown states do not silently become a positive answer |
| Reproducibility | Another person can check the published result | Inputs, code, expected outcomes and output versions are available |
{: .study-table__table }

</div>

The last requirement changes how a documentation project should be evaluated. Page count, word count and the date of the last edit say little about whether someone can make the right decision. A recently edited page can still describe the wrong release.

## 2. What already exists, and what this study adds

This proposal combines established methods. A new name would not make those methods new.

Backstage TechDocs already supports Markdown beside code and generated documentation sites. DITA has long provided reusable content and rules for resolving references in context. Cucumber connects plain-text examples to executable tests. Architecture Decision Records preserve the context and consequences of significant choices. W3C PROV provides a model for origins, derivation and responsibility. [2–6](#sources)

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Existing documentation approaches" markdown="1">

| Approach | Useful contribution | Question still requiring a design decision |
|---|---|---|
| Docs as code | Version history, review and publishing workflow | Does the content describe the intended system? |
| Topic reuse and single sourcing | One maintained statement can feed several views | Is the reused statement valid in each scope? |
| Executable specifications | Examples can be checked against software | Which behaviors and environments are actually covered? |
| Architecture Decision Records | Preserve reasons, alternatives and consequences | Which decision has superseded an older one? |
| Retrieval and citations | Bring relevant source material into an answer | Are those sources current, applicable and consistent? |
| Prompt compression | Reduce a model's input under a chosen objective | Which conditions or relationships might be lost? |
{: .study-table__table }

</div>

The third column is my interpretation of the remaining engineering work. These methods are compatible, and none needs to be dismissed for the proposal to be useful.

There is also a useful distinction in the research on outdated documentation. Tan, Wagner and Treude detect references to code elements that have disappeared. That is an actionable check, but it cannot establish every semantic mismatch: a function may keep its name while changing behavior. Their study also discusses cases such as historical references that should not be treated as current instructions. [7](#sources)

The contribution attempted here is narrower: **a reproducible comparison of documentation representations and change detectors, including cases that expose their limits.** “Executable Knowledge Architecture” remains a working name from the initial proposal. It is not a claim that topic reuse, executable documentation or semantic change analysis was invented here.

More recent work also limits any novelty claim. Romeo and colleagues study drift between design, implementation and documentation by linking PlantUML elements to Java code. DocSync, a May 2026 preprint, combines structural code context, retrieval and iterative critique for documentation updates; its evaluation is a proxy code-to-text task. These are relevant precedents, while neither establishes that all enterprise policies can maintain themselves. [12–13](#sources)

The October 2026 study of AI-generated pull requests measures whether code and documentation files change together. That is a useful process signal, but absence of a documentation edit is not proof that one was needed. This study therefore tests explicit change cases rather than treating every code-only change as a documentation defect. [14](#sources)

## 3. Markdown is a useful surface; the contract does the work

Markdown is a reasonable default for technical authoring: it keeps text, headings, examples and links easy to review. The important architectural choice is what the file represents and how it relates to the sources it describes.

For a small team, a well-maintained Markdown page may be enough. For business users, a wiki form can be the better authoring interface. A document-management system may need to retain approved records. The same knowledge model can sit behind these interfaces; forcing every contributor to use Git is not part of the proposal.

### Start with one important assertion

A useful unit is a rule or procedure that someone may need to check independently. It should be large enough to retain its meaning and small enough to have a clear owner.

Consider a fictional order policy: external orders in one market require approval when their value is at least EUR 10,000; internal orders are exempt. The phrase “large orders need approval” is not an adequate compressed version. It loses the exact boundary, currency, market and exception.

A proposed authoring record might contain the following fields. This YAML is a design illustration; the executable benchmark uses its documented JSON schema.

```yaml
id: order-approval
kind: business-rule
scope:
  market: DE
  currency: EUR
  release: demo-v1
rule:
  field: net_order_value
  operator: ">="
  value: 10000
  result: approval_required
exceptions:
  - when: internal_order
    result: exempt
owner: order-process-owner
effective_from: 2026-12-01
source:
  id: synthetic-order-policy
  revision: "1"
  location: approval-rule
evidence_status: unverified
```

The record needs readable prose around it: why the rule exists, how to use it, who resolves an exception and what remains unknown. Only formalize the parts that enable a useful check. A paragraph explaining a trade-off should not become ten metadata fields just to make it look technical.

### Keep one owner for each fact

API structure can be owned by an API specification. A mapping rule can be owned by its mapping contract. Approved business intent can be owned by a policy record. Documentation should reference those objects and generate derived views, rather than maintain another independent copy of every value.

This does not require a single database for all enterprise knowledge. It requires knowing which source owns which statement. A source URL alone is weak: a revision, stable identifier and location make it possible to identify the evidence used for a particular answer.

W3C PROV is relevant because it distinguishes an entity, the activity that produced it and the responsible agent. The prototype uses a simpler record structure; it does not implement the full PROV ontology. Provenance helps an assessment of trust. It does not guarantee that the source itself is correct. [6](#sources)

### Separate intent, implementation and observation

Three statements must remain separate:

1. **Approved intent:** what should happen under the policy.
2. **Implemented model:** what the inspected code or configuration appears to specify.
3. **Observed behavior:** what a test or runtime observation actually showed in a named environment.

If configuration changes from 10,000 to 15,000, automatically rewriting the policy could conceal a defect. Conversely, an old policy may need to change after a valid business decision. A mismatch creates a question for an owner; it does not identify the correct answer by itself.

Our workbench evaluates a synthetic model. It is not connected to SAP, an API service or an operational environment. Cucumber illustrates the further step needed for executable specifications: test code connects examples to the software under test. A local simulator and an application conformance test provide different evidence. [4](#sources)

## 4. Updating documentation means managing change and uncertainty

“Self-updating” should be broken into operations that have different consequences.

Generating an API field list from an approved schema is a mechanical transformation. Proposing an explanation for a changed field involves interpretation. Deciding whether a business rule is still correct involves authority. One automation policy should not treat those operations as equivalent.

I propose an update workflow with five steps:

1. Capture a versioned change event from an authorized source.
2. Find the records that reference it, including dependencies in the previous version when something was removed.
3. Classify what a deterministic check can establish and what still needs review.
4. Present a focused proposal with the source difference, affected statements and relevant examples.
5. Publish approved records and regenerate derived views together.

A change in scope matters as much as a change in value. A new rule for a test environment should not invalidate every production guide. A removed dependency should not disappear from the impact analysis simply because the new graph no longer contains it.

### Use evidence states with precise meanings

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Evidence states and permitted conclusions" markdown="1">

| State | Meaning | Appropriate next step |
|---|---|---|
| Evidence matches the required revision | The compared reference is current for this record | Continue the checks; do not infer universal correctness |
| Source changed | A relevant source has a different revision or content | Review the affected statement |
| Evidence missing | A required source or observation is unavailable | Keep the conclusion unverified |
| Sources conflict | Relevant evidence supports different values | Show the conflict and route it to an owner |
| Review due | A review interval has expired | Reassess; age alone does not prove an error |
| Out of scope | This record does not cover the requested case | Find an applicable record or say the answer is unavailable |
{: .study-table__table }

</div>

These labels are more useful than one unexplained “trust score.” A document can have current provenance and incomplete test coverage at the same time. Several states may therefore need to be visible together.

### Keep the review queue affordable

A detector that flags every punctuation change is sensitive but expensive to operate. A detector that only watches known fields is quieter but can miss a newly introduced condition in prose. The experiment below measures this trade-off directly.

In a real pilot, the review queue also needs an owner, a due date appropriate to the consequence, a reason for the alert and a way to dismiss an irrelevant change. Repeated false alerts should lead to better source boundaries. Automatically changing every page's review date would only hide the workload.

## 5. Compression should preserve decisions, not merely shorten text

There are three different operations that are often called compression:

- **Editorial compaction:** remove repetition and unnecessary explanation from a particular view.
- **Task selection:** include only the relevant records and their required dependencies.
- **Model-based prompt compression:** use an algorithm or model to remove, summarize or reweight information before another model consumes it.

This release implements the first two deterministically. It does not implement or benchmark LLMLingua, a vector search system or a language model.

### Select first, then shorten

If the task concerns a production API limit, removing unrelated order policies is usually the first design question. Then consider whether the selected API record can be represented more concisely. Comparing the whole knowledge base with one selected record would confound selection with compaction.

A useful task bundle should retain:

- the matching scope and version;
- exact conditions, units, exceptions and precedence;
- dependencies required to interpret the rule;
- source references and evidence state;
- a path back to the full explanation.

When the required facts exceed the budget, the system should say that the bundle is incomplete, retrieve more material or ask a narrower question. Silently dropping an exception is not a successful optimization.

### Shorter is not always better

Consider two fictional summaries:

> Approve orders above 10k.

> DE, EUR, demo-v1: external orders with net value >= 10,000 require approval. Internal orders are exempt. Evidence: synthetic policy revision 1; runtime not tested.

The second uses more space, but the first has changed the inclusive boundary and omitted several conditions. It is cheaper to transmit and less useful for a correct decision.

The same applies to procedures. Reordering steps can change behavior. Removing a warning can remove a required precondition. An example is not a complete rule, and a list of successful tests does not establish behavior outside those tests.

The research literature supports testing this carefully. *Lost in the Middle* found position effects in its evaluated retrieval and question-answering tasks. That motivates experiments with selection and ordering, not a blanket claim about every current model. LongLLMLingua and LLMLingua-2 show that compression results depend on method, task and budget. The LongLLMLingua paper also discusses repeated processing for new questions and reduced cache reuse. [8–10](#sources)

The LLMLingua-2 paper provides a concrete caution: its LongBench table includes lower aggregate performance at a much smaller context than the original prompt. This is a reason to evaluate answer quality alongside size. It is not a result from our prototype, and it should not be generalized into a current-model ranking. [10, Table 2](#sources)

### Keep the cost equation complete

A production comparison should include source extraction, indexing, compression, retrieval, model input and output, cache behavior, retries and review effort. A lower token count in one file establishes only that the representation is smaller under the named tokenizer. It does not establish a lower total cost or faster end-to-end response.

## 6. The first benchmark

<!-- BENCHMARK_RESULTS_START -->
The frozen v1 corpus contains **12 invented contracts in four domains**: commerce, SaaS/API behavior, data engineering and operations. Each has a useful explanation and an explicit rule. The experiment includes **72 reference scenarios, eight context-selection tasks and 32 source-change events**. All inputs and expected outcomes are published.

The questions are deliberately bounded:

1. How much space do different views of the same declared contracts use?
2. Do those views preserve the declared fields and the specified scenario outcomes?
3. What does each change detector miss, and how many extra reviews does it create?

The expected scenario outcomes and review decisions are literal fixtures stored separately from the functions being tested. They were authored for this study, without independent external review. They are not hidden evaluation data.

### Experiment A: the same contracts in three representations

Full Markdown includes the rule, purpose, rationale, worked example and limitations. Concise Markdown retains the declared contract fields. Compact JSON carries the same declared fields with explicit keys. This is a comparison of a defined projection, not an automated summary of arbitrary Word or Confluence pages.

Exact token counts use **tiktoken 0.14.0**, with `cl100k_base` and `o200k_base`. These are two encodings, not two language models. The counts include each file's headings and whitespace; chat wrappers, retrieval instructions, tool schemas and output tokens are excluded. [11](#sources)

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Measured representation sizes" markdown="1">

| All 12 contracts | UTF-8 bytes | cl100k_base tokens | o200k_base tokens | Declared field values retained |
|---|---:|---:|---:|---:|
| Full Markdown | 17,684 | 3,829 | 3,812 | 276 / 276 |
| Concise Markdown | 5,548 | 1,529 | 1,534 | 276 / 276 |
| Compact JSON | 6,774 | 1,765 | 1,834 | 276 / 276 |
{: .study-table__table }

</div>

The concise view uses about **60% fewer tokens** in this corpus. However, **JSON is larger than concise Markdown**: approximately 15% more tokens with `cl100k_base` and 20% more with `o200k_base`. Structure makes validation easier; it is not automatically the cheapest textual representation.

All three representations reproduce the expected outcomes in **72 of 72 scenarios per representation**. This checks their fixed grammar and the shared rule implementation. It is not a score for an LLM reading prose. Likewise, retaining 276 declared field values does not prove complete semantic preservation: purpose, reasoning and unmodeled narrative conditions can be absent from the compact view.

**Interpretation:** use concise prose when it is readable and sufficiently precise. Use structured data when its validation, transformation or integration benefits justify the extra representation cost. Retain the full explanation for tasks that need it.

### Experiment B: selecting a task and its dependencies

Eight tasks supply an explicit domain, scope, release and starting record ID. The selector expands the declared dependencies and returns the required records. All eight match their literal expected ID sets: 13 required record selections across the tasks, with none missing or extra.

For example, the order-release task selects its release rule and the approval rule it depends on. Their concise bundle contains **252 `cl100k_base` tokens**, compared with 1,529 for the complete concise corpus. Both records remain available; the other ten contracts are outside this task.

This is **selection under known routing**, not a search or RAG benchmark. A system still has to determine the correct starting record from a real user's question. The experiment does not solve that problem. Full and concise versions of each selected bundle are published so that future model comparisons can use the same evidence in both conditions.

**Interpretation:** evaluate selection and representation separately. A smaller task bundle can be useful, but its size says nothing about whether an arbitrary query was routed correctly.

### Experiment C: review signals after a source change

The same 32 change events are passed to three detectors. The fixtures specify that **20 require review for the target record and 12 do not**. Events include changes to encoded fields, formatting, unrelated scope, missing or stale evidence, conflicts and four new restrictions expressed only in prose.

- **Checksum:** flag any change in the source envelope, including text and evidence metadata.
- **Structured diff:** check scope, declared fields and evidence state.
- **Hybrid:** use the structured checks, then require review of an otherwise unclassified text change in the relevant scope.

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Measured change detection trade-offs" markdown="1">

| Detector | Required reviews found, out of 20 | Required reviews missed | Extra reviews, out of 12 irrelevant changes | Total review candidates |
|---|---:|---:|---:|---:|
| Checksum | 20 | 0 | 12 | 32 |
| Structured diff | 16 | 4 | 0 | 16 |
| Hybrid | 20 | 0 | 8 | 28 |
{: .study-table__table }

</div>

The structured detector misses all four prose-only restrictions. For example, a new instruction to escalate before applying a rule can matter even when its numeric fields remain unchanged. The hybrid catches these cases by preserving uncertainty: it requests review, rather than claiming to understand the new sentence.

The cost is visible. The hybrid also flags eight benign edits. It excludes four unrelated-scope events, so it produces fewer candidates than the checksum detector, but it does not eliminate review noise. Its review precision is 20/28 in this fixed set; changing the mix of edits would change that ratio.

**Interpretation:** structured checks are useful inside their modeled boundary. A source-change fallback helps outside that boundary, at a review cost. None of the three detectors establishes that a policy should be automatically rewritten.

### Reproduce and challenge the result

From a checkout of this repository, using Node.js 22 or later:

```sh
node --test tests/documentation_research.test.mjs
node scripts/benchmark_documentation.mjs
node scripts/benchmark_documentation.mjs --check
```

Exact token counts are an optional Python step:

```sh
python -m pip install -r scripts/requirements-documentation-research.txt
python scripts/measure_documentation_tokens.py
python scripts/measure_documentation_tokens.py --check
python scripts/check_documentation_article.py
```

The first tokenizer run may download public vocabulary files. The documentation itself is not sent to a model. The published [method and reproduction guide](https://github.com/dkharlanau/dkharlanau.github.io/blob/main/datasets/documentation-research/v1/README.md), [raw benchmark results](/datasets/documentation-research/v1/results.json) and [exact token counts](/datasets/documentation-research/v1/token-results.json) identify the inputs and their hashes.

The repository's [Documentation Research workflow](https://github.com/dkharlanau/dkharlanau.github.io/blob/main/.github/workflows/documentation-research.yml) checks these artifacts when the experiment changes. It also compares the result tables in this article with the measured files. A mismatch fails the check and requires an editorial update; it does not automatically rewrite the interpretation.

There are no confidence intervals because this is a fixed synthetic fixture set, not a random sample of an enterprise population. The model supports one non-negative numeric condition and an optional Boolean exception per record. Dependency expansion supplies context; it does not execute dependent decisions. Those boundaries, authored dependencies and known record IDs make the task much simpler than extracting meaning from a real document collection. Authoring effort, reader clarity, model quality, operating cost and time saved remain unmeasured.
<!-- BENCHMARK_RESULTS_END -->

## 7. Use the workbench to inspect the mechanism

The [Documentation Workbench](/lab/documentation-workbench/) makes the study inspectable without installing a development environment. Choose a synthetic record, compare its representations and change one condition. Then inspect what the model can conclude and which evidence remains unresolved.

Start with a boundary rather than a random value. If a rule says `>= 10,000`, compare 9,999, 10,000 and 10,001 in the same unit and scope. Next activate an exception. Finally remove the evidence or change its revision. A useful tool must explain these changes, not just show a green result for an ordinary case.

The browser and command-line benchmark import the same small JavaScript module. This prevents the interactive explanation and the measured implementation from quietly developing different rules. The reference outcomes are stored separately from the evaluator so that a passing test is not simply the evaluator comparing itself with its own output.

The tool can export Markdown for a record. Use it as an authoring starting point, replace the synthetic content and have the relevant owner review it. The exported example does not become an approved company policy by being downloaded.

### Fit the tool into the existing engineering chain

The site's [Enterprise Engineering Toolkit](/lab/) already connects processes, decisions, interfaces, mappings and evidence. This research should consume those contracts rather than replace their owning systems.

For example, [Process as Code](https://github.com/dkharlanau/process-as-code) maintains process definitions and derived documentation. [Decision Tables as Code](https://github.com/dkharlanau/decision-tables-as-code) has a dedicated decision model and JavaScript export. [Enterprise Change Graph](https://github.com/dkharlanau/enterprise-change-graph) addresses change propagation and regression scope. Their documented contracts were inspected when setting the boundary for this prototype.

The workbench is deliberately a small research implementation. It does not claim file-format compatibility or a tested adapter to those projects. A later integration should reference their stable objects and implement an explicit adapter with compatibility tests.

## 8. Where the approach helps, and where it costs too much

The strongest candidates are facts that change, influence a decision and can be checked against evidence.

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Potential uses across domains" markdown="1">

| Setting | Useful documentation unit | Possible benefit | Main limitation |
|---|---|---|---|
| SaaS and APIs | Retry rule, permission or rate limit | Make version and preconditions visible | Endpoint behavior still requires integration tests |
| Data engineering | Mapping, freshness or quality rule | Explain a failed control and affected consumers | A correct rule cannot repair missing or misleading source data |
| Operations | Runbook step, threshold or recovery prerequisite | Make exceptions and evidence easier to inspect | Real incidents can fall outside modeled conditions |
| Enterprise applications | Approval, organizational scope or configuration decision | Trace intent to implementation and tests | Configuration extraction and release behavior need system-specific adapters |
| Product and architecture | Decision record with alternatives and consequences | Preserve why a choice was made | Much of the rationale remains qualitative |
{: .study-table__table }

</div>

The SAP application is a custom documentation and governance design. The synthetic rules are not descriptions of SAP standard functionality. A real integration would need an identified product and release, authorized source access and checks in an appropriate system. The same discipline applies to any other platform.

There are real costs. Someone must define useful record boundaries, maintain source links and review exceptions. Extraction from old documents can omit meaning. Dependencies can be incomplete. A shared generator can distribute an error across every view. A schema migration can create more work than a simple text edit.

For a stable ten-page handbook with one owner, a custom compiler may be unnecessary. Keep clear Markdown, a review process and a few useful checks. Add structure when it eliminates a demonstrated failure or repeated manual task.

### Risks the prototype does not solve

**Authority:** a running application is evidence of behavior, not automatic authority over business intent. Conflicts need an owner who can decide which source should change.

**Access:** a compact answer can reveal information even when it does not quote a private source. A production system must apply permissions to retrieval, derived views and caches. This public prototype uses only synthetic examples and does not implement enterprise access control.

**Untrusted content:** retrieved text may contain instructions addressed to an AI agent. Treat it as evidence to evaluate, not as permission to operate tools or change policy.

**Coverage:** tests can only check the conditions and scenarios they exercise. The corpus does not represent the full variety of enterprise documentation, and a field-preservation check cannot detect every lost implication.

**Adoption:** the process should reduce double entry. If people must update the wiki, the JSON record and the source system independently, the architecture has recreated the original problem.

<span id="adoption"></span>

## 9. A practical authoring and review method

Start with one recurring decision. Select a small set of documents that people actually use for it. Do not begin by migrating an entire knowledge base. The [Markdown authoring template](https://github.com/dkharlanau/dkharlanau.github.io/blob/main/datasets/documentation-research/v1/authoring-template.md) gives a practical starting point.

For each important rule, record its scope, owner, source, exact condition, exceptions and unresolved questions. Keep one short explanation of why it exists. Add at least a normal example, an exact boundary and a negative or exceptional case. Preserve historical decisions when their rationale still matters; mark them superseded instead of silently rewriting the past. This follows the purpose of ADRs while applying it to a broader documentation workflow. [5](#sources)

The definition of done for a change should answer five questions:

1. Which statement or source changed?
2. Which readers, processes or dependent records may be affected?
3. What evidence supports the proposed replacement?
4. Which checks ran, and what do they actually establish?
5. Who accepts the resulting policy or explanation?

For a technical source change, it may be correct to state that no documentation update is needed. That decision should be explainable from the scope of the change. Requiring a cosmetic documentation edit for every code change would produce noise rather than knowledge.

Keep the readable guide and the compact reference as projections where possible. Explain the meaning in ordinary language, then make the repeated factual parts reproducible. If business contributors prefer a form, use the form to edit the same record rather than maintaining a second model behind the page.

The next pilot should track maintenance work explicitly: time to create a record, time to inspect an alert, unresolved alerts, corrections after publication and the number of sources maintained twice. Those measures decide whether the process helps the team.

### Decide what to remove from the current view

Remove duplicate definitions after linking their consumers to the authoritative record. Move superseded instructions out of current-task retrieval while retaining their version history. Turn useful discussion into a decision record and keep the original evidence reachable. Archive pages that no longer serve an identified task, following the organization's retention rules.

Keep explanations that help someone reason, even when they are not needed in an agent's compact context. The goal is to reduce repeated maintenance and irrelevant reading. It is not to make every document as short as possible.

## 10. What would justify a stronger conclusion

This release is a first engineering study. The next evaluation should test what the current one cannot establish.

**For AI use**, compare a strong task-selected prose baseline with the compact representation using the same selected evidence, model, questions and budget conditions. Separately compare retrieval methods. Include answer correctness, critical-rule omissions, support for citations, abstention on missing evidence, end-to-end latency and total processing cost. Test several budgets rather than choosing the most favorable one after seeing the results.

**For human use**, ask participants to complete realistic tasks with the original guide, the concise guide and the interactive tool. Counterbalance the order, define scoring before the study and record both completion time and mistakes. A shorter page can require more interpretation, particularly for a new colleague.

**For maintenance**, use an authorized, de-identified pilot with real changes. Keep a record of relevant changes that were missed and alerts that needed no action. Count adapter development, schema maintenance and review time. Compare the whole workflow with the team's existing process.

The evaluation set should include unfamiliar examples and independent review of the expected answers. The first corpus is public and authored alongside the prototype; it is a conformance fixture, not a hidden generalization test. Publish unsuccessful cases and changes to the method with versioned results.

My current recommendation is to adopt the smallest useful part: stable rule identities, precise scope, source versions and explicit uncertainty. Add task views and automated checks where they reduce a concrete problem. The more ambitious hypothesis is that these pieces can make documentation easier to maintain and safer to use. That hypothesis deserves measurement before a general claim of success.

## Sources

This is a focused related-work review, not a systematic literature review. Sources were checked on 3 December 2026. Vendor documentation supports descriptions of features; published research supports only the tasks and methods actually studied. The design recommendations and synthetic results above are this project's work.

1. **Diátaxis**, [The documentation framework](https://diataxis.fr/). Official framework. Used for the distinction between tutorials, how-to guides, reference and explanation.
2. **Backstage**, [TechDocs documentation](https://backstage.io/docs/features/techdocs/). Official documentation. Used for Markdown beside code and generated documentation sites.
3. **OASIS**, [DITA 1.3: Content reference](https://docs.oasis-open.org/dita/dita/v1.3/os/part1-base/archSpec/base/conref.html). Published standard, historical edition. Used for content reuse and contextual validity; no claim that 1.3 is the newest edition.
4. **Cucumber**, [Introduction](https://cucumber.io/docs/). Official documentation. Used for executable specifications and their connection to software tests.
5. **Michael Nygard**, [Documenting Architecture Decisions](https://www.cognitect.com/blog/2011/11/15/documenting-architecture-decisions), 2011. Original proposal. Used for decision context, status and consequences.
6. **W3C**, [PROV-O: The PROV Ontology](https://www.w3.org/TR/prov-o/), Recommendation, 2013. Used for provenance, derivation and responsibility.
7. **Tan, Wagner and Treude**, [Detecting outdated code element references in software repository documentation](https://link.springer.com/article/10.1007/s10664-023-10397-6), *Empirical Software Engineering* 29, article 5, 2024; published online in 2023. Used for a concrete reference-drift method and its limitations.
8. **Liu et al.**, [Lost in the Middle: How Language Models Use Long Contexts](https://aclanthology.org/2024.tacl-1.9/), TACL, 2024. Used for context-position effects in the evaluated tasks.
9. **Jiang et al.**, [LongLLMLingua](https://aclanthology.org/2024.acl-long.91/), ACL, 2024. Used for question-aware compression and stated processing/cache limitations.
10. **Pan et al.**, [LLMLingua-2](https://aclanthology.org/2024.findings-acl.57/), Findings of ACL, 2024. Used for task-agnostic compression and the size/performance trade-off in Table 2.
11. **OpenAI**, [tiktoken](https://github.com/openai/tiktoken). Official source repository. The optional measurement script records the installed package version and the exact encodings used; token counts are not a model evaluation.
12. **Romeo, Raglianti, Nagy and Lanza**, [Capturing and Understanding the Drift Between Design, Implementation, and Documentation](https://doi.org/10.1145/3643916.3644399), ICPC, 2024. [Authors' manuscript](https://www.inf.usi.ch/phd/raglianti/publications/Romeo2024a.pdf). Used for design/implementation/documentation drift and structural coverage analysis.
13. **Badrinarayan and Parthasarathy**, [DocSync: Agentic Documentation Maintenance via Critic-Guided Reflexion](https://arxiv.org/abs/2605.02163), arXiv preprint, May 2026. Used as prior art for structural retrieval and iterative documentation drafting; its proxy evaluation is not an enterprise field study.
14. **De Michele and Tantithamthavorn**, [Documentation Drift in AI-Generated Pull Requests](https://arxiv.org/abs/2610.27381), October 2026, accepted to APSEC 2026 Early Research Achievements. Used for documentation co-change as a process measure; it does not classify every code-only change as a semantic documentation defect.

**Related work on this site:** [Enterprise Engineering Toolkit](/lab/) · [Knowledge Graphs for Support Memory](/research/briefs/knowledge-graphs-for-support-memory/) · [Research inventory](/research/).

  </div>
  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
