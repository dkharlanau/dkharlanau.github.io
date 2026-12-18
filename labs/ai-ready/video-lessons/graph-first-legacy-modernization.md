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

**Before replacing old code, agree on what people and connected systems must still see afterward.** The new calculation can be right while the wider business process breaks.

A team replaces part of its billing system. On the first test, both versions produce an invoice for one hundred and twenty euros. That looks like a match until the finance team tries to reconcile the invoice the next morning. The old system exported a customer number with a zero at the front. The new code treated it as a number and dropped the zero. The invoice amount never changed, but the receiving system could no longer match the record to the customer.

I would start with one invoice and follow it past the point where the new code finishes. Compare the amount, the customer reference and the record the next system actually reads. Then repeat the test with a failure and a restart. If a retry sends the same posting twice, the happy-path result was never enough. When it is hard to see who reads a field, draw a small dependency map around that output. Mark any connection you have only inferred so nobody mistakes the diagram for proof.

There is also a choice to make when the old system itself produces a disputed result. Ask the owner to agree what should happen before using the old output as the expected answer. We are trying to preserve what the business depends on, not every quirk of the implementation. A good first test catches a lost customer reference even when the totals on both screens still agree.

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

**Architect question:** What would convince you that an AI-generated modernization plan covers a business process rather than just code symbols?

Related: [SAP Enterprise](/labs/enterprise-context/) · [Graph Engineering](/labs/ai-ready/video-lessons/graph-engineering-execution-context/) · [Source transcript](https://ainotes.us/summary/how-we-mapped-a-35-million-line-mainframe-in-4-days-stephen-chin-neo4j-neeraj).

**Remember:** Match the process outcome, not just the function output.

**Source boundary:** Mapping scale, duration and vendor workflow are reported by the presenters. The SAP migration case is a practice example, not a certification of process parity.

*Agent-reviewed educational interpretation; SAP cases are for practice. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a leading-zero invoice example to show why matching totals is not enough.</span></li>
</ul>
