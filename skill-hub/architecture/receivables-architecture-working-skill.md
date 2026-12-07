---
layout: default
title: "Receivables Architecture — SAP Collections Working Skill"
description: "Design and defend a receivables operating model with SAP Collections, dunning, disputes, cash application, data ownership and measurable acceptance."
permalink: /skill-hub/architecture/receivables-architecture-working-skill/
author: Dzmitryi Kharlanau
last_modified_at: 2026-12-07
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
tags:
  - solution-architecture
  - sap-fscm
  - receivables-management
  - order-to-cash
  - process-design
related:
  - /atlas/sap/sap-collections-management/
  - /atlas/concepts/order-to-cash/
  - /skill-hub/architecture/architecture-decision-record-working-skill/
  - /skill-hub/architecture/solution-architecture-review-working-skill/
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/skill-hub/">Skill Hub</a></li><li><a href="/skill-hub/architecture/">Architecture</a></li><li aria-current="page">Receivables Architecture</li></ol></nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Skill Hub / Solution architecture</p>
    <h1>Design the work that turns receivables into cash.</h1>
    <p class="note-subtitle">A practical working skill for SAP SD, FI and enterprise architects: decide whether to implement Collections Management, design its boundaries and prove that the next action is correct.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>
  <div class="note-body" markdown="1">

## What this skill is for

Produce a defensible receivables architecture decision, not a feature list. The output is a short decision record, a responsibility map, a collection policy, an integration and security contract, and a set of acceptance scenarios.

Prerequisites: basic SD billing, FI-AR open items, payment terms, clearing and Business Partner concepts. Read the [SAP Collections Management architecture guide](/atlas/sap/sap-collections-management/) for product mechanisms, configuration boundaries and release-specific sources.

Use the skill during fit-to-standard workshops, a shared-service-center design, a receivables modernization project, an incident review or an SAP Lead interview. Do not use it to justify introducing a module before understanding why customers pay late.

## 1. Discover the actual constraint

Ask the finance manager, collections team, SD process owner and cash application team to show one overdue account each. Request anonymized evidence in the project environment; use synthetic records for public training.

| Discovery question | Evidence to request | Decision affected |
|---|---|---|
| Why is payment late? | Aging by reason, unresolved disputes, unmatched receipts, invoice corrections | Capability selection |
| How is the next customer chosen? | Current queue and rules; examples of wasted contacts | Collection strategy |
| Who contacts customers? | Team map, languages, countries, company codes, coverage hours | Collection organization |
| What is the accounting source? | ERP inventory, example FI item and BP mapping | Integration topology |
| How fresh must balances be? | Payment arrival patterns and campaign times | Synchronization SLA |
| What can stop or modify a reminder? | Approved communication, dispute and escalation policy | Dunning coordination |
| Who can make commitments or adjustments? | Authority matrix and audit requirements | Security and segregation of duties |
| Which edition and scope are available? | Installed release, activated scope, entitlement, relevant SAP documentation | Feasibility and migration |

If a stakeholder says, “we need automatic reminders,” ask what happens after a reminder fails. If no human decisions, promises or dispute follow-up are needed, a full collection implementation may add little value.

## 2. Draw the responsibility flow

For each state transition, identify the writer, readers, business owner and evidence. The target model should answer:

- What creates and changes a financial receivable?
- What decides whether an account is actionable?
- Where are contact history, promises and tasks recorded?
- Who resolves a price or logistics discrepancy?
- Who approves dunning holds, financial adjustments and credit decisions?
- What proves that a payment has actually been assigned and cleared?

Make a small system context map covering SD billing, FI-AR, cash application, collections, disputes, credit and MDG. Mark external services only if they satisfy a real requirement. Do not draw a direct integration arrow if the information is already available through the financial source.

## 3. Choose the smallest solution that addresses the bottleneck

Compare three viable options using actual requirements:

| Option | Strength | Trade-off or rejection condition |
|---|---|---|
| Improve FI-AR, dunning and current operating process | Low change and integration cost | Cannot adequately support complex prioritization and structured follow-up if those are material requirements |
| SAP standard Collections Management or 7MA, as applicable | Integrated collections operating model | Requires organization, master data, job, training and governance effort; migration risks vary by edition |
| Centralized external collections or bounded extension | Can address cross-ERP or proven channel gaps | Adds identity, security, consistency, reconciliation, support and lifecycle costs |

Select a candidate only after checking deployment scope. For a Public Edition tenant evaluating 7MA, investigate the documented migration impact on both classic collections and dispute management before recommending activation. For a classic implementation, verify collection profile, group, segment and worklist dependencies.

Record why the preferred option fits, which alternatives were rejected and what evidence would reverse the decision.

## 4. Define the collection policy

Start with one segment and one simple, reviewable policy. Distinguish:

- eligibility: whether an account should be considered;
- priority: how soon an action is justified;
- routing: who owns the action;
- hold or follow-up: when contacting now is inappropriate;
- financial truth: which source confirms the open amount.

Create a decision table before configuring the system. Include disputed amounts, valid and broken promises, unmatched payments, missing assignments, risk flags and future-due items. The business owner must approve both the desired rules and exceptions.

Translate this policy to the supported standard mechanism in the selected edition. Do not pretend that a spreadsheet scoring formula is a delivered SAP strategy.

## 5. Design the integration, security and recovery contract

For each integration, capture source and target, business key and currency, timestamp, direction, expected volume, latency, responsible owner, error handling and replay semantics. Identify the FI open-item reconciliation cutoff.

Specify authorization boundaries by legal entity, collection responsibility and data sensitivity. Restrict financial adjustments, rule changes and customer communications to approved roles. Do not give a collector unnecessary authority to clear receivables or change credit limits. External or AI components must use verified supported interfaces and least-privilege access.

Example acceptance thresholds for a pilot (illustrative, not SAP defaults): all in-scope company codes reconcile to the agreed FI cutoff; no duplicate outbound action on replay; stale data older than the agreed window prevents an automated customer message; every exception is assigned or visible for triage. Agree the actual numeric freshness and recovery targets with the process owner.

Plan recovery before integration build. Decide how to catch a missing delta, rebuild a collection view, reconcile a reversal and suspend customer outreach during a failure. Preserve original transaction evidence.

## 6. Practical workshop: should we implement Collections Management?

All data in this exercise are synthetic.

A B2B equipment distributor runs three company codes, DE01, NL01 and PL01, in one S/4HANA landscape. Five collectors work from email and Excel. Germany and the Netherlands share English-speaking collectors; Poland has local language and escalation rules.

There are 8,000 active business customers, 24,000 open invoice items and EUR 2 million overdue at a fixed reporting cutoff. Amounts below are a non-overlapping analysis of that overdue balance, already converted using a common reporting rate.

| Primary reason | Amount | Share |
|---|---:|---:|
| Unallocated customer receipts | EUR 600,000 | 30% |
| Pricing, delivery or billing disputes | EUR 500,000 | 25% |
| Missed promises or absent follow-up | EUR 700,000 | 35% |
| Other late payments | EUR 200,000 | 10% |

The board wants lower DSO. The finance manager wants SAP Collections Management. Sales wants automatic order blocks after missed promises. IT proposes a custom BTP application because users dislike the existing interface. The SAP edition is not yet confirmed.

Your task:

1. Identify which problems Collections Management can address directly, indirectly, or not at all.
2. Propose a segment and team model. Explain when to separate countries and legal entities.
3. Define a contact policy for a partially disputed invoice and a payment posted on account.
4. Explain why a broken promise should not automatically block sales without an approved credit policy.
5. Select a pilot, compare standard and custom options, name what remains unknown and propose evidence for go/no-go.
6. Prepare a two-minute recommendation in English.

### One possible design

Investigate cash application first: an unallocated receipt is not a new collection opportunity. Establish a dispute-resolution process with SD and logistics because a collection call does not fix an invoice defect. At the same time, pilot standard collections for the missed-promise/follow-up population because it demonstrates a plausible operational gap.

Consider a shared collection segment for DE01 and NL01, subject to company-code assignment, access and communication requirements; treat PL01 separately if its policy requires separate handling. The FI documents remain in their own company codes. Validate cross-country identity and the user's authorized scope. The available edition, activation status and license are open decisions, so do not select BFC versus 7MA yet.

Do not approve the proposed custom app until a standard fit-to-standard demonstration exposes a measurable unmet requirement. Do not wire a broken promise to an automatic order block unless the credit process owner approves an explicit rule and the target behavior has been verified.

### Transfer exercise: change one condition

Now a second ERP contains another legal entity, the same customer has a different ID, and a new payment can arrive ten minutes after worklist generation. What changes?

A strong answer adds governed cross-system identity, source-level item keys, freshness and reconciliation controls, and explicit ownership of outbound tasks. It does not automatically require replacing the standard collector interface. If the accounting integration cannot establish timely, authorized data, reduce or suspend automatic outreach until the evidence is reliable.

## 7. Decision record to produce

| Field | What a useful answer contains |
|---|---|
| Business objective | Reduce a measurable recovery bottleneck without increasing wrong contacts |
| Baseline | Comparable overdue cohort, DSO, disputes, unmatched cash, collector effort |
| Scope | Edition, company codes, customer types, initial pilot |
| Decision | Preferred capability and why it fits |
| Alternatives | Simpler dunning, process improvement, standard, external/custom as relevant |
| Organization | Segment and team design, BP assignment owner |
| Integration | Accounting source, data keys, synchronization and recovery |
| Controls | Permissions, communication policy, credit and adjustment authority |
| Proof | Positive, negative, partial-payment, dispute, stale-data and replay scenarios |
| Open decisions | Unknown facts, evidence needed, owner and due date |

A decision record with all fields filled is not necessarily good. It must show the reasoning that connects the evidence to the recommendation.

## 8. Acceptance and mastery

Demonstrate each capability rather than merely reading a lesson.

| Capability | Evidence of mastery |
|---|---|
| Understand | Explain the invoice-to-cash loop and distinguish AR balance, worklist, promise and clearing |
| Reason | Diagnose a missing or stale customer using one item, the BP assignment and job chronology |
| Decide | Compare simpler dunning, standard collections and an extension against the scenario's constraints |
| Explain | Deliver a two-minute professional recommendation with release boundaries and trade-offs |
| Act | Produce an executable test plan with FI reconciliation, authorized owner and failure recovery |

Score each capability 0 (missing), 1 (partial), or 2 (demonstrated). A suggested training threshold is 8/10 with no zero score in reasoning or action. This is a self-assessment rubric, not an SAP certification. Hands-on practice in the target release is required for configuration mastery.

### Sandbox practice

If a suitably configured non-production system is available, use a test customer with one overdue invoice, one partially disputed amount and one incoming payment. Capture the FI state, collection assignment, worklist result, promise, evaluation and final clearing. Vary one condition at a time. Do not post in production or activate a new collection solution simply for this exercise.

## Limitations and further reading

The workshop is simulated, and the decision is conditional on the edition, actual financial evidence and supported configuration. The synthetic allocations do not represent measured customer results. Verify current SAP behavior using the source-backed [technical guide](/atlas/sap/sap-collections-management/), [SAP Learning course](https://learning.sap.com/courses/detailing-dispute-and-collections-management) and [Public Edition 7MA setup guidance](https://help.sap.com/docs/SAP_S4HANA_CLOUD/918bca53037f408f91a2295d04ac16bc/2dc763811754417dad108fdc11208f6b.html).

For broader architecture practice, use [Solution Architecture Review](/skill-hub/architecture/solution-architecture-review-working-skill/) and [Architecture Decision Record](/skill-hub/architecture/architecture-decision-record-working-skill/).

  </div>
  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
