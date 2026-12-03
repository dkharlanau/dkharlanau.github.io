---
layout: default
title: "Documentation that can be checked"
description: "An engineering study of compact documentation: Markdown, structured facts, versioned evidence, reproducible experiments and a browser workbench."
permalink: /research/executable-knowledge-architecture/
type: research_article
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
date: 2026-12-03
updated: 2026-12-03
last_modified_at: 2026-12-03
research_status: "Research in progress · synthetic experiments"
evidence_level: synthetic
source_count: 14
primary_topic: documentation-engineering
topics:
  - documentation-engineering
  - context-engineering
  - knowledge-maintenance
  - executable-specifications
  - enterprise-architecture
tags:
  - documentation
  - research
  - markdown
  - context-engineering
hide_global_cta: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/research/">Research</a></li>
    <li aria-current="page">Documentation that can be checked</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Companion study · Evidence retention</p>
    <h1>Documentation that can be checked</h1>
    <p class="note-subtitle">Compact, living knowledge for people and AI, built from explicit rules and evidence.</p>
    <p><strong>Research in progress · synthetic experiments.</strong> Updated <time datetime="2026-12-03">3 December 2026</time>. This work awaits human review. Examples are fictional; the prototype has no connection to a production system.</p>
    <p><a href="/lab/documentation-contracts/">Open the Documentation Contract Lab</a> · <a href="/research/executable-knowledge-architecture/method/">Inspect the method</a> · <a href="/datasets/documentation-contracts/results.json">Read the experiment output</a></p>
  </header>

  <div class="note-body" markdown="1">

A useful document helps someone make a decision and check why it is reasonable. That becomes difficult when a rule is spread across a specification, a ticket, a configuration export and several conversations. A shorter summary may make the reading easier while hiding the condition that changes the answer.

The proposal explored here is to maintain **small, owned knowledge records**, keep their sources and versions, and generate different views for different tasks. Markdown provides a readable authoring and publishing surface. Structured fields make selected facts checkable. Change events tell an owner where new evidence needs attention.

**Companion study.** [Documentation as a System](/research/documentation-as-a-system/) evaluates executable rule scenarios, dependency selection from known record IDs, and review signals after source changes. This study examines exact evidence retention across five document views, using shared lexical retrieval and fixed context budgets. The studies use different synthetic corpora and scoring rules; their percentages are not directly comparable.

The working name is **Executable Knowledge Architecture**. Its components build on established practices. The contribution of this research is a reference design, an inspectable tool and reproducible experiments on specific questions. It is not yet evidence of better decisions in a real company.

## Start with the decision a reader must make

Consider a fictional online shop. Its reference rule allows a return request within 30 calendar days of delivery, including day 30, provided the item is unused. Personalized items require manual review. A support agent needs to decide what to do with a personalized item delivered 12 days ago.

“Returns are accepted within 30 days” is short and fluent. It cannot support that decision safely. The exception, start date and item condition are part of the rule. A useful compact view must keep them together.

Now imagine a system setting changes the return window to 45 days. Three questions appear: was the business policy changed, was the implementation changed by mistake, or does the setting apply to a different market? Updating the page to say 45 days would resolve the textual disagreement without resolving the business question.

This suggests three separate quality requirements: **the reader receives the relevant information, the information preserves its meaning, and its evidence matches the stated scope and version**. A search engine, a summarizer and a change detector contribute to different parts of that problem.

Research supports treating maintenance as an engineering concern. Theunissen and colleagues identify out-of-sync documentation among the challenges of continuous development. Tan and colleagues demonstrate a narrower automated check: finding references to code elements that have disappeared from a repository. That check can reveal useful errors, but it does not establish whether a business explanation is correct. [Mapping study](https://doi.org/10.1016/j.infsof.2021.106733) · [Outdated-reference study](https://link.springer.com/article/10.1007/s10664-023-10397-6)

The same care is needed with AI evidence. A 2026 study reports documentation-file co-change in AI-authored pull requests. Its authors explicitly state that this measure cannot determine whether a documentation update was needed or whether its content was correct. “A file changed” and “knowledge remains reliable” are different observations. [Study and limitations](https://arxiv.org/html/2610.27381v1)

## What the existing approaches already solve

Several useful foundations exist. The design should reuse them and address the gaps between them.

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Established documentation approaches and their practical limits">
  <table class="study-table__table">
    <thead><tr><th scope="col">Approach</th><th scope="col">Practical value</th><th scope="col">Additional work required</th></tr></thead>
    <tbody>
      <tr><th scope="row"><a href="https://backstage.io/docs/features/techdocs/">Docs as Code / TechDocs</a></th><td>Review and version Markdown beside code; publish readable pages.</td><td>Decide which changes affect which facts and whether an update is correct.</td></tr>
      <tr><th scope="row"><a href="https://diataxis.fr/">Diátaxis</a></th><td>Separate tutorials, how-to guides, reference and explanation.</td><td>Connect those views to maintained facts and evidence.</td></tr>
      <tr><th scope="row"><a href="https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions">Architecture decision records</a></th><td>Preserve a decision, its context, status and consequences.</td><td>Check whether the current implementation follows the accepted decision.</td></tr>
      <tr><th scope="row"><a href="https://cucumber.io/docs/bdd/">Executable examples / BDD</a></th><td>Check agreed behavior through concrete examples.</td><td>Maintain coverage, test environments and explanations outside those examples.</td></tr>
      <tr><th scope="row"><a href="https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html">Retrieval-augmented generation</a></th><td>Bring external information into a model's context.</td><td>Control source quality, authorization, version selection and conflicts.</td></tr>
      <tr><th scope="row"><a href="https://aclanthology.org/2024.acl-long.91/">Prompt compression</a></th><td>Reduce input while retaining information useful for a task.</td><td>Measure which conditions survive and whether decisions remain correct.</td></tr>
    </tbody>
  </table>
</div>

These approaches are complementary. A tutorial may need a patient explanation; a support task may need five precise conditions. An architecture decision needs its history, while an API reference needs the relevant release. Forcing all four into the same short template would remove useful differences.

The proposed system therefore has several views and a shared underlying record. Existing platforms can remain entry points. A team could continue reading through Confluence, publish from Git, or use a form for business authors. The important implementation decision is which record owns each fact and how changes reach its readers.

## Use Markdown around a small fact contract

Markdown is a reasonable default for readable technical material. A defined dialect such as CommonMark makes its basic syntax predictable. It does not define ownership, approval, expiry or the meaning of a rule; those need an explicit contract. YAML front matter is an additional convention, so the project must specify its parser and supported fields. [CommonMark specification](https://spec.commonmark.org/0.31.2/)

A **fact contract** states what a record must contain and what readers may rely on. For a decision rule, the minimum useful content is identity, scope, conditions, exceptions, units, source revision and ownership. Add implementation evidence, tests and effective dates when the task requires them.

Here is an illustrative authoring form for the fictional shop policy. It is not consumer-law guidance or a claim about a real business.

```markdown
---
id: RET-001
owner: returns-policy-owner
status: proposed
scope: demonstration-shop / physical-goods
source_id: fictional-returns-policy
source_revision: "3"
effective_from: 2026-11-01
---

## Rule
Accept a return request within 30 calendar days of confirmed
delivery, including day 30, when the item is unused.

## Exception
Personalized items require manual review. Do not auto-approve.

## Reason
Start at delivery so shipping time does not reduce the window.

## Check examples
Unused standard item on day 30: eligible under this rule.
Personalized item on day 12: manual review required.
Missing delivery date: insufficient information.
```

The rule and its explanation have different jobs. Conditions need precise boundaries; the reason explains the design choice. Both remain available, but a particular context bundle may need only one of them. Stable fact identifiers can connect the condition and exception to their sources without repeating them across pages.

Use **one owned record for each fact within a given scope and version**. A different market or release can legitimately have a different rule. A generated guide should refer to the relevant record; it should not create another manually maintained copy of the threshold.

JSON Schema can validate required fields, types and allowed values after the authoring format is parsed. A schema cannot confirm that a cited policy actually says what the record claims. That requires source comparison and review. [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12)

The reference design allows either a Markdown editor with structured metadata or a form that writes the same record. The prototype's storage and rendering choices are documented in the method. It does not establish which editing experience authors prefer.

## How authors maintain one shared record

Start authoring with a question that someone must answer: “Can this item be returned?”, “May this job be retried?” or “Which mapping applies to this release?” Then write the complete answer and identify the evidence. A document without a reader task tends to collect information without a clear stopping point.

An authoring workflow can stay small:

1. **Choose the scope.** Identify the process, audience, product or system version, and organizational boundary.
2. **Write the decision and exceptions.** Include units, exact comparisons and missing-input behavior. Mark genuine uncertainty explicitly.
3. **Attach the authoritative source.** Record its identity and revision, plus a precise section or field when available.
4. **Add examples that could disprove the rule.** Include a boundary, an exception and an unsupported case.
5. **Request the appropriate review.** The policy owner accepts business intent; technical reviewers assess the implementation evidence.
6. **Publish derived views.** Preserve the accepted version and link any later replacement.

“Author” and “owner” need not be the same person. An analyst can prepare the record, an engineer can attach test evidence, and a process owner can approve the rule. The owner must be a maintained responsibility, with a way to transfer it when people change roles.

The lifecycle should distinguish proposed, accepted, disputed, superseded and retired records. These are proposed states for this design, not an industry standard. An unresolved conflict must remain visible in generated views. Replacing a rule should preserve the earlier version for historical questions.

Avoid asking people to maintain the same field in several places. If an interface schema already defines a field type, reference or generate it. Write the explanation of why the interface exists and which exceptions matter. Where several systems claim authority, record who resolves that disagreement instead of inventing a universal source ranking.

Start with a small contract and add requirements when a real failure exposes a gap. A stable glossary entry needs less machinery than a release-specific payment rule. Excessive mandatory fields can turn documentation into another queue of incomplete forms.

## What an automatic update may change

“Self-updating” needs an operating definition. This design proposes automatic evidence collection, impact checks and rebuilding of derived views. Acceptance of a changed business rule remains an authorized decision.

For each important rule, keep three separate statements:

- **Intended:** what the accepted requirement says should happen.
- **Implemented:** what inspected code, configuration or another implementation artifact indicates.
- **Observed:** what a named test or runtime observation actually demonstrated, in a stated environment and time window.

In the returns example, the accepted policy may say 30 days and the inspected setting 45 days. A runtime test could still reject an item after day 30 because another check applies. Reporting all three gives the reviewer something to investigate. A single green “up to date” label would conceal that uncertainty.

A source change starts an impact check. A changed threshold, removed exception or altered schema can identify dependent records. A changed checksum is useful too, but it only proves that bytes changed. Formatting edits can trigger it, while a structural comparison can miss meaning that exists only in prose. Using both reveals different classes of uncertainty.

The evidence record should state what was checked, against which source revision, and when. A recent page edit is weak evidence of current meaning. A record can instead report “checked against release R”, “source revision changed since checking”, “source unavailable” or “conflicting evidence”.

Effective dates and review dates also differ. A new policy can be approved today and apply next month. A review due date asks an owner to check the record; it does not automatically invalidate the policy. Explicit expiry is appropriate for temporary instructions, exceptions or time-limited approvals. The system should preserve those distinctions.

Provenance has established foundations in W3C PROV. A small implementation can record source, revision, derivation and responsible role without adopting the full ontology or a graph database. These links make evidence inspectable; they do not prove that the source is true. [PROV-O](https://www.w3.org/TR/prov-o/)

Finally, access rules must follow derived content. A compact extract can disclose the same restricted fact as the original document. Authorization needs to be enforced before returning source content or assembling a context bundle; a label inside the generated text is insufficient. [OWASP guidance on retrieval and embedding risks](https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/)

## Compile the context required for a task

The useful optimization target is **the smallest context that supports the task while retaining its necessary conditions and evidence**. A universal percentage reduction would ignore differences between tasks.

For the return decision, the compact view needs the applicable scope, window, start date, item condition, exception and source revision. For a discussion about changing the policy, the rationale and history also matter. A newcomer learning the process may need an example and a full explanation.

The proposed documentation compiler performs a short sequence: validate records; select the authorized scope and version; retrieve relevant records; include required dependencies and exceptions; render the requested view; and attach the source references. It should report missing information and conflicts instead of filling them with plausible text.

Treat a rule and its necessary exception as one unit during selection. If the unit cannot fit into the context budget, the system can request more context, divide the task or return an insufficient-context result. Cutting the last sentence to meet a token limit is a poor default when that sentence changes the decision.

Some repetition is avoidable. Repeated introductions, duplicate definitions and irrelevant release history can be excluded from a task view while remaining in the source. Other apparent repetition is useful: keeping the unit beside a threshold prevents the number from being reused incorrectly.

Long-context research provides a reason to test these choices. *Lost in the Middle* finds position-sensitive performance on its evaluated tasks. *LongLLMLingua* reports benefits from its compression method on specified benchmarks. Neither establishes that removing words always improves decisions, or that every current model behaves the same way. [Long-context study](https://aclanthology.org/2024.tacl-1.9/) · [Compression study](https://aclanthology.org/2024.acl-long.91/)

This first prototype uses explicit records and deterministic transformations. Automatic extraction from arbitrary prose is a later research question. Its cost and error rate must be measured rather than hidden behind the assumption that clean records already exist.

## What the experiments measure

The first evaluation separates three questions that are often combined into a vague “documentation quality” score. All use synthetic inputs. The [method page](/research/executable-knowledge-architecture/method/) defines the corpus, transformations, tokenizer, budgets, checks and reproduction steps. The [machine-readable results](/datasets/documentation-contracts/results.json) preserve the run output.

### Representation cost for the same records

How much input does each defined representation require? Compare readable prose or Markdown, structured records and compact views generated from the same underlying information. Count tokens with a named tokenizer and report what each view retains or leaves out.

A representation may save tokens by removing rationale, metadata or examples. That is useful for some tasks and harmful for others. Report such omissions beside the size result. Byte count and word count can help inspect the output, but they are not substitutes for tokenizer measurements.

### Retrieval under a fixed context budget

Can the selected context include the facts needed for a question? Use the same lexical retrieval method across the compared representations, with fixed input budgets. Check required facts against predefined question-level expectations, including exceptions and scope conditions.

This isolates a representation-and-selection effect. It does not measure the accuracy of an answering model. A retrieved fact can still be misunderstood; a missing fact can sometimes be guessed. The experiment scores the evidence made available, with its definition of completeness stated explicitly.

### Detection of known changes

Which controlled changes does each check identify? Compare checks against labeled fixtures such as changed values, altered boundaries, removed exceptions, changed source revisions and missing evidence. Include harmless changes and changes outside the structured model so false alerts and blind spots remain visible.

Expected outcomes must be specified independently of the checker being evaluated. Report individual failures as well as totals. A check that catches all supplied cases has passed those cases; unknown changes in real documentation remain an open question.

### Results for the context-budget experiment

The published run uses **18 fictional records across six domains, 42 fixed questions and 24 change fixtures**. Six questions need an explanation or example. The scorer checks 141 required evidence instances across those questions. Token counts use `cl100k_base` with `tiktoken 0.14.0`.

The following comparison gives every representation the **same three records selected by BM25**, without a context limit. A complete task means that every required evidence string is present in the correct record. It does not mean that an AI answered correctly.

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Measured representation size and evidence completeness for 42 synthetic tasks">
<table class="study-table__table">
<thead><tr><th scope="col">Representation</th><th scope="col">Median tokens</th><th scope="col">Evidence retained</th><th scope="col">Complete tasks</th></tr></thead>
<tbody>
<tr><th scope="row">Full Markdown</th><td>687</td><td>140 / 141</td><td>41 / 42</td></tr>
<tr><th scope="row">Concise Markdown</th><td>459.5</td><td>138 / 141</td><td>39 / 42</td></tr>
<tr><th scope="row">Core Markdown</th><td>355</td><td>132 / 141</td><td>35 / 42</td></tr>
<tr><th scope="row">Core JSON, same evidence</th><td>365</td><td>132 / 141</td><td>35 / 42</td></tr>
<tr><th scope="row">Bundle selected by task type</th><td>370.5</td><td>140 / 141</td><td>41 / 42</td></tr>
</tbody>
</table>
</div>

![Two measured comparisons: full Markdown uses a median 687 tokens and supports 41 of 42 complete evidence sets; the task-aware bundle uses 370.5 tokens and also supports 41. Core Markdown and JSON support 35 because they omit explanations.](/assets/img/research/documentation-context-tradeoff.svg)

Three findings change the design recommendation. **First, JSON is not automatically smaller:** the two core views carry identical evidence, but their median sizes are 355 tokens in Markdown and 365 in JSON. Choose a serialization for its tooling and readability, then measure it.

**Second, removing explanation has a cost.** Both core views retain complete evidence for 35 questions. The task-aware bundle keeps explanation for the six questions that need it and reaches 41. The task category is supplied to this renderer; automatic task classification has not been evaluated.

**Third, the benefit depends on the budget.** At 256 tokens, the task-aware bundle contains complete evidence for 38 of 42 questions, compared with 34 for full retrieved Markdown. At 512 tokens, both reach 41. Increasing the budget to 1,024 does not fix the remaining retrieval miss. In question Q28, the retriever finds a public incident-update rule but misses a related statement explaining that an acknowledgement target is not a restoration deadline. Changing the serialization cannot recover that missing source. Providing the entire corpus uses 4,152 tokens and contains all required evidence for all 42 questions.

A separate clipping control simply takes the start of the corpus. At 512 tokens it supports five complete questions. This is a demonstration of why arbitrary truncation can lose evidence; the meaningful baseline is retrieved Markdown. No state-of-the-art summarizer or complete RAG answering system was benchmarked.

The drift checker returned the expected state in **24 of 24 designed fixtures**. Seven of the eleven fixtures with a decisive answer contain a modeled difference; four are aligned. The remaining thirteen concern missing or conflicting evidence, scope, time or other reasons to withhold an alignment claim. A source-revision alarm caught six of the seven modeled differences and also raised three alarms on aligned fixtures. Those alarms may still be useful requests to review the source; they do not prove semantic divergence.

Adversarial review exposed false alignment on malformed or incomplete evidence during development. Input validation was tightened before the published run. These fixtures are therefore a **development suite**, with useful failure cases and reproducible checks, rather than an unseen test of general accuracy. [Inspect every case and the input hashes](/datasets/documentation-contracts/results.json).


These experiments can establish token counts, defined evidence retention and behavior on known change fixtures. They cannot yet establish human productivity, real LLM decision accuracy, lower operating cost or conformity of a production implementation. Those questions need separate evidence.

## Try the Documentation Contract Lab

The [Documentation Contract Lab](/lab/documentation-contracts/) makes the record and its generated views inspectable. Use it with the method and results rather than treating a successful example as a general guarantee.

Start with one question. Identify the condition that determines the answer, then look for the exception, unit and scope. Compare the readable and compact forms. Ask whether someone receiving only the compact form could still identify when the rule does not apply.

Then consider a change. Which evidence would establish that the accepted rule should change? Which evidence would show an implementation defect? What remains unknown? Those distinctions are the practical purpose of the tool.

The prototype is a research instrument. Production adapters, an enterprise authorization service, automatic source extraction and operational monitoring require additional implementation and evaluation.

## Where this is useful, and where it is expensive

The strongest starting point is a small collection of frequently used rules whose mistakes have a visible consequence. The following are proposed applications, not measured deployments.

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Possible documentation contracts across business and engineering domains">
  <table class="study-table__table">
    <thead><tr><th scope="col">Domain</th><th scope="col">Useful record</th><th scope="col">Condition easy to lose</th></tr></thead>
    <tbody>
      <tr><th scope="row">Commerce</th><td>Return or refund rule</td><td>Item exception, market, start date and approval authority</td></tr>
      <tr><th scope="row">SaaS</th><td>Plan limit or feature entitlement</td><td>Legacy contract, effective date and account-specific exception</td></tr>
      <tr><th scope="row">Integration</th><td>Retry and error-handling rule</td><td>Idempotency, retryable error class and maximum attempts</td></tr>
      <tr><th scope="row">Data engineering</th><td>Field mapping or quality check</td><td>Null handling, unit conversion and source precedence</td></tr>
      <tr><th scope="row">Support</th><td>Diagnostic or recovery instruction</td><td>Preconditions, escalation boundary and rollback evidence</td></tr>
      <tr><th scope="row">ERP</th><td>Organization-specific business rule</td><td>Company, sales area, release and distinction between standard and custom behavior</td></tr>
    </tbody>
  </table>
</div>

Adoption should follow the work. Choose one recurring question and collect its current sources. Resolve ownership and conflicting definitions before automating extraction. Build the record, a readable view and a few independent check cases. Then connect one real change signal and observe how much review it creates.

Keep the existing reading route during the pilot. Authors should not need to remember which of two parallel specifications to update. When a generated page replaces a copied rule, make the owning record visible and provide a clear correction path.

There are real costs. Initial conversion requires interpretation. Schemas require maintenance. Source adapters can fail after upgrades. Review requests consume attention. Highly structured records can be slower to write, and fragmented facts can make the overall process harder to understand. Keeping narrative context and good navigation is part of the design.

Some material will gain little from this approach: a stable introductory guide, an exploratory design discussion, or a small team document that changes rarely. Formalize the facts where checks and reuse repay the effort. Preserve ordinary prose where it communicates better.

Connections to process and change-impact models could extend the design later. An adapter could link a rule to a process step or regression scope. That integration is not implemented here; the first study does not require a new graph platform.

## Research limits and next actions

The next stage should test questions that synthetic structural checks cannot answer.

For an **LLM study**, freeze a task set and independently prepared expected answers. Compare credible full-document retrieval with the structured approach using the same model, instructions and access to sources. Record model version, settings, actual input tokens, latency, cost, refusals and repeated-run variation. Score wrong confident answers and lost exceptions separately from ordinary omissions.

For a **human study**, ask readers to resolve realistic questions under different documentation conditions. Balance task order and prior knowledge. Measure answer correctness, completion time, confidence and the evidence used. Include authors and reviewers too: a system that helps readers while greatly increasing maintenance work may be a poor trade.

For a **maintenance pilot**, record real changes, detected issues, false alerts, time to resolution and owner effort. Keep detection separate from correction. An alert arriving quickly has little value if nobody can decide what it means.

The design should be challenged with unfamiliar domains, conflicting sources, changing permissions, absent evidence and useful information hidden in prose. Publish unsuccessful cases and revise the contract when it fails. A result that favors a simpler baseline is useful evidence.

The practical recommendation at this stage is to begin with one maintainable record and one question whose answer matters. Keep its conditions complete, make its evidence visible, and attach a check to the event that can invalidate it. A concise view then becomes an output of maintained knowledge. That is a concrete foundation for testing whether documentation can become easier to trust and cheaper to keep useful.

## Sources and evidence limits

This targeted review uses **14 primary sources**, checked on 3 December 2026. It is not a systematic review. Research papers support specific observations; specifications define contracts; tool documentation explains available approaches. The proposed architecture and adoption recommendations are the author's synthesis.

1. **Theunissen, van Heesch and Avgeriou — [A mapping study on documentation in Continuous Software Development](https://doi.org/10.1016/j.infsof.2021.106733), 2022.** Research synthesis of challenges, practices and tools. Its literature window ends in 2019; it does not compare modern enterprise platforms.
2. **Tan, Wagner and Treude — [Detecting outdated code element references](https://link.springer.com/article/10.1007/s10664-023-10397-6), online 2023; journal volume 2024.** Empirical reference checks. Its definition covers references to removed code elements, not all semantic drift.
3. **De Michele and Tantithamthavorn — [Documentation Drift in AI-Generated Pull Requests](https://arxiv.org/abs/2610.27381), 2026.** Early research paper; arXiv record states APSEC acceptance. Measures documentation-file co-change, with no equivalent human baseline.
4. **Liu et al. — [Lost in the Middle](https://aclanthology.org/2024.tacl-1.9/), TACL 2024.** Long-context experiments on specified models and tasks. Does not describe every current model.
5. **Jiang et al. — [LongLLMLingua](https://aclanthology.org/2024.acl-long.91/), ACL 2024.** Evaluated prompt-compression method. Reported gains are benchmark-specific and do not guarantee preservation of enterprise rules.
6. **Lewis et al. — [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html), NeurIPS 2020.** Original RAG study. Its evaluation does not establish governance of enterprise source material.
7. **MacFarlane — [CommonMark 0.31.2](https://spec.commonmark.org/0.31.2/), 2024.** Versioned Markdown syntax. Front matter and knowledge semantics require additional conventions.
8. **JSON Schema — [Draft 2020-12](https://json-schema.org/draft/2020-12), specification update 2022.** Structured validation vocabulary. Schema validity is not factual correctness.
9. **Procida — [Diátaxis](https://diataxis.fr/), maintained framework.** Guidance for tutorials, how-to guides, reference and explanation. It is not a comparative benchmark.
10. **Nygard — [Documenting Architecture Decisions](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions), 2011.** Original ADR method and experience report. Preserves reasoning without verifying implementation.
11. **Backstage — [TechDocs documentation](https://backstage.io/docs/features/techdocs/), maintained documentation.** Markdown and docs-like-code publishing. Capability documentation does not establish business outcomes.
12. **Cucumber — [Behaviour-Driven Development](https://cucumber.io/docs/bdd/), maintained documentation.** Collaboration and executable examples. Coverage is bounded by the examples and tested environment.
13. **W3C — [PROV-O](https://www.w3.org/TR/prov-o/), Recommendation, 2013.** Provenance vocabulary. Derivation links do not certify truth or authenticity.
14. **OWASP — [LLM08:2025 Vector and Embedding Weaknesses](https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/), 2025 edition.** Retrieval security guidance. It does not certify the prototype's security.

  </div>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
