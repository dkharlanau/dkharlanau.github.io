---
layout: course-lesson
title: "AI Can Translate Code. Can It Preserve the Whole Business Process?"
description: "Practical AI Engineer lesson about legacy modernization, graph lineage, parity testing, applied to synthetic SAP decisions and reproducible evaluation."
permalink: /labs/ai-ready/video-lessons/graph-first-legacy-modernization/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review business parity and dependency evidence beyond code symbols; vendor scale and duration remain reported claims. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "legacy modernization business parity testing and dependency graphs"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [integration-ownership, integration-recovery, ai-data-governance]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--graph-first-legacy-modernization.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
  - type: "same_domain"
    title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
    url: "/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/"
  - type: "same_domain"
    title: "One Changed Cell, One Defensible Decision"
    url: "/labs/ai-ready/video-lessons/evidence-for-every-data-cell/"
# ai-discovery-managed:end
---
# AI Can Translate Code. Can It Preserve the Whole Business Process?

**Before replacing old code, agree on what the business must still be able to do.** A translated program can calculate exactly the same number and still break the process that depends on it.

## The invoice that matched until finance opened it

Imagine that a team replaces part of an old billing system. On the first test, both versions return an invoice for one hundred and twenty euros. The comparison report says the amounts match. The next morning, finance tries to match the invoice to the customer and fails. The old system exported a customer reference with two zeros at the front. The new code treated the reference as a number and removed the zeros. Nothing changed in the calculation, but the receiving system no longer recognized the customer.

I would take that invoice and follow it past the point where the new program finishes. Check the record the receiving system actually reads, not just the text returned by the calculation. Does the reference still identify the same customer? Does the amount arrive in the same currency and with the expected rounding? If the interface returns no reply, can we tell whether the old or new system posted it? The first comparison tells us whether the code produced the same total. Those other checks tell us whether finance can still do its work.

Start with a small map. Draw the input, the calculation, the message and the receiving application. Write down which connection you have seen in a trace or confirmed with the people who run the systems. Mark any connection that is only a hypothesis. An assistant can help find places in the code that refer to the customer number, but that's a list of places to inspect. It can't tell you from the names alone which consumer matters at month end or whether an old export is still used.

## Decide what should change on purpose

Now change one fact. Suppose the old system sometimes posted the same invoice twice if the receiving service saved it but the reply was lost. Should the new system do that too? No, not if finance confirms that each approved invoice must produce just one posting. Keeping the leading zeros preserves a business agreement. Keeping two postings preserves a fault. Both behaviors happen in the old system, so you cannot derive the expected answer by copying everything it does.

I'd make that distinction explicit in the test cases. For the customer reference, keep the exact string the receiver recognizes. For replay, run the same approved invoice again and check there is still one business effect. Use the agreed requirement as the expected result before comparing either version. If the old output disagrees with it, record the difference as an intentional correction. If the team hasn't agreed what ought to happen, don't hide that gap by making whichever implementation is easiest the answer key.

Here is how I would review the first few cases. An ordinary invoice should reach the correct customer with the agreed total. A candidate that keeps the amount but changes the reference must fail. A candidate that stops a known duplicate may pass even though its outcome differs from the legacy output. That is what people mean by business parity in this lesson. It means preserving the behavior people rely on and proving the changes they intentionally chose.

## Replace one route before replacing the whole process

I would compare the two outputs on the same cases without letting both systems post a real invoice. Start with a narrow group; pick one where the team can find the downstream record and knows who owns it. If the result is good enough to switch, make it clear where new work will go and who can turn the route back. Keep a record of invoices that were already sent, because switching back doesn't undo them. Reconcile those effects before anyone tries to replay them.

For a first proof, a small table of expected results and a basic test runner are enough. A service trace can help when the handoff crosses several applications. If the consumer is operated by a different team, a contract test can check that both sides still agree about a particular interaction. Neither a trace nor a green contract test proves that finance has reconciled the right invoice. Keep that last check visible in the pilot.

The question I'd take to a migration review is **what must stay the same, what are we changing on purpose, and where can someone see the result?** If the answer stops at “the new code runs,” you haven't yet tested the work the business needs to keep doing.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. The old and new systems both produce the same invoice total, but only one reaches reconciliation. Explain how you would choose between preserving the existing behavior and correcting it.

<details>
<summary>What to listen for in your answer</summary>
<p>Follow both outputs to the consumer and compare identifiers, timing and effects, including replay. Keep a leading zero if the agreed interface treats it as part of the identifier. If legacy behavior is disputed, get the expected result from the owner before baking it into tests.</p>
</details>

**Parity problem.** Translated code can return the same value and still emit the wrong event, assign it to the wrong order, or post twice. Compare business effects across the old and new paths before retiring the old one.

In [How We Mapped a 35-Million-Line Mainframe in 4 Days](https://aietalks.com/talks/how-we-mapped-a-35-million-line-mainframe-in-4-days), Stephen Chin (Neo4j) and Neeraj Deshmukh (Blitzy) describe mapping a legacy estate as a graph. The reported speed and scale come from the presenters. The transferable idea is to find dependencies and test observable outcomes as you go.

## Translation is not modernization

A function can return the same value for one input while the new system breaks the business process.

| Layer | What must remain equivalent | Typical missed dependency |
| --- | --- | --- |
| Calculation | Formula, decimals, rounding, currency | Changed precision or rounding behavior |
| Data | Layout, types, field meaning, identity | Numeric string treated as a number |
| Flow | Batch sequence, triggers, idempotency | Different processing order |
| Side effects | Database updates, events, status flags | Missing update to a second table |
| Interfaces | Output structure and error contracts | Downstream system rejects a changed payload |
| Operations | Scheduling, restart, recovery | A retry doubles a posting |

The speakers advocate extracting semantic relations from source code and metadata and using a knowledge graph to give agents **small, relevant slices** of the complete estate. The graph is not proof that all relationships were discovered. It is a tool for making missing dependencies inspectable.

## Apply the method to an SAP migration

**SAP practice case:** A legacy ERP feeds a new S/4HANA order-to-cash process. A migration team wants to move only customer and sales order data.

A dependency walk may discover other business objects that change the result: sales-area data, partner functions, route inputs, open deliveries, pricing records, billing references, credit dependencies and FI handoffs. The relevant objects are **landscape and scenario dependent**; do not assume each exists in every deployment.

Instead of asking an agent to "map everything", start from one concrete question:

> What must be true before a migrated sales order can be processed and billed correctly?

Model relationships with four required properties: source reference, relation type, owning system, and observation/effective date. Every inferred edge stays marked **unverified** until supported by configuration, data or a test.

## Parity testing: compare the business effects

For each practice case, run both implementations or an approved reference model and compare:

1. Input normalization, customer/material identity and effective dates.
2. Output values and field-level differences.
3. Generated document relationships or events.
4. Persisted status changes.
5. Error behavior and recovery path.
6. Numeric precision, currency and rounding.

"Compiled successfully" is weaker than "same business result." Even value equality in one test is weaker than equivalence across process variants.

## A useful graph contract

~~~yaml
change: legacy-billing-rule-modernization
nodes:
  - {id: input, kind: source_record}
  - {id: calculate, kind: business_rule}
  - {id: post, kind: accounting_effect}
edges:
  - {from: input, to: calculate, type: consumes, status: observed}
  - {from: calculate, to: post, type: produces, status: unverified}
checks:
  - output_value_parity
  - rounding_parity
  - side_effect_parity
~~~

This is a teaching sketch, not SAP configuration or a Neo4j import format.

## 60-minute practical exercise

Take a **practice** legacy rule with three upstream inputs and two downstream outputs. Draw the smallest graph that proves its impact. Then deliberately change precision or the execution order and add a regression test that catches the difference.

If you need a visual, [Visual Workbench](https://github.com/dkharlanau/visual-workbench) can be the projection layer. For relationship semantics and transformation dependencies, inspect the existing [Data Relationship Map](https://github.com/dkharlanau/data-relationship-map) and [Transformation Graph](https://github.com/dkharlanau/transformation-graph) first.

Use the leading-zero example as the first regression: keep the amount unchanged and let only the customer identifier lose its zero. The comparison must flag the changed identifier and its affected consumer, even though the total still matches.

### Try it: preserve the reference, fix the duplicate

Download the [Python comparator](/assets/examples/billing-parity/parity_check.py) and [three practice cases](/assets/examples/billing-parity/cases.json) into the same folder. Run `python3 parity_check.py`. No network, ERP, or model is needed. The expected values were set separately from both recorded outputs using the stated teaching rule: one approved invoice has one posting, and the customer reference is a string.

Before running it, decide which mismatch should hold the candidate. The normal case should match; the lost leading zeros should produce `HOLD` and exit code 1; the approved duplicate fix should match even though the legacy record does not. Now repair only the candidate reference to `0042` in the second case and rerun. The three candidate rows should match and the command should exit 0. This checks a comparison against prepared records, not production billing or delivery to a finance system.

For a real switch, start with a [small dependency map](https://mermaid.js.org/syntax/flowchart.html) and compare it with an observed [service trace](https://opentelemetry.io/docs/concepts/signals/traces/). Use [consumer contract verification](https://docs.pact.io/implementation_guides/python/docs/provider) if teams deploy the interface separately. Keep the downstream reconciliation check: an interface contract is evidence about specified interactions, not proof that finance can use the posting.

**Architect question:** What would convince you that an AI-generated modernization plan covers a business process rather than just code symbols?

Related: [SAP Enterprise](/labs/enterprise-context/) · [Graph Engineering](/labs/ai-ready/video-lessons/graph-engineering-execution-context/) · [Source transcript](https://ainotes.us/summary/how-we-mapped-a-35-million-line-mainframe-in-4-days-stephen-chin-neo4j-neeraj).

**Remember:** Match the process outcome, not just the function output.

**Source boundary:** Mapping scale, duration and vendor workflow are reported by the presenters. The SAP migration case is a practice example, not a certification of process parity.

*Agent-reviewed educational interpretation; SAP cases are for practice. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with an invoice that cannot reconcile, an explicitly approved duplicate correction, and a testable switch between billing routes. Added a downloadable practice comparator.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a leading-zero invoice example to show why matching totals is not enough.</span></li>
</ul>
