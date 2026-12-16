---
layout: solution-study
breadcrumb_label: Integration cutover with one writer
study_sections:
- id: problem
  label: Routing and comparison
- id: architecture
  label: Systems and ownership
- id: walkthrough
  label: Cutover rehearsal
  exercise: true
- id: pilot-test
  label: Failure tests
- id: study-title
  label: Practice questions
title: Migrating an order integration with one live writer
description: Test an order integration migration with recorded traffic, semantic comparison and one authorised
  sender. Rehearse a rollback with an order in flight.
permalink: /labs/solution-architecture-bytes/integration-cutover/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of public sources and the proposed design. The scenario and pilot size are illustrative.
  The failure examples and acceptance criteria are proposed for a future pilot.
search_intent: Migrating an order integration with one live writer architecture, alternatives, failure tests
  and pilot size
career_impact: mapped
career_skills:
- delivery-release
- integration-recovery
tags:
- enterprise-architecture
- solution-design
- distributed-systems
- event-driven
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: '2026-07-24'
  organisation: Cornwall Council
  kind: Procurement award
  finding: Cornwall Council published an award renewing its Boomi Integration Platform licence.
  question: How could a large company demonstrate that one interface can switch without repeating a business
    transaction?
source_links:
- title: Cornwall Council · Boomi integration platform renewal
  url: https://procontract.due-north.com/ContractsRegister/ViewContractDetails?contractId=be511433-6e87-f111-813c-005056b64545
- title: Pact · Verifying consumer contracts
  url: https://docs.pact.io/getting_started/verifying_pacts
- title: Boomi · Integration product overview
  url: https://boomi.com/platform/integration/
related:
- /labs/solution-architecture-bytes/processor-settlement/
- /labs/solution-architecture-bytes/field-installation-orchestration/
# ai-discovery-managed:start
primary_topic: "solution-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--integration-cutover.json"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Reconciling payouts across payment processors and a bank"
    url: "/labs/solution-architecture-bytes/processor-settlement/"
  - type: "related_topic"
    title: "Orchestrating field installations with Salesforce and Camunda"
    url: "/labs/solution-architecture-bytes/field-installation-orchestration/"
# ai-discovery-managed:end
---
# Migrating an order integration with one live writer

{% include labs/solution-byline.html %}

Both integration routes return success for order O81. The fulfilment desk sees two shipments. I would ask the migration team to point to the record that gave each route permission to send.
{: .journal-lead}

[Cornwall Council’s Boomi licence renewal]({{ page.source_links[0].url }}) records a buyer’s continuing investment in integration middleware. My question begins after a company has chosen its platform. A retailer moves one order interface to a managed integration platform while retaining the existing order and fulfilment systems. The migration has to preserve the meaning of an order and the result of every submission in flight.

## Give the order one identity across the switch
{: #problem}

Capture a redacted set of real message shapes. Compare currency, line units, ship-to and cancellation meaning with fulfilment staff. A valid field can still contain the wrong account. [Pact provider verification]({{ page.source_links[1].url }}) can check the response cases a consumer declares. Replay the business fixtures as a separate comparison so the team can see whether both valid messages produce the intended order.

Record a single authority to send per order partition, with a monotonically increasing routing revision. Both paths feed the same controlled submission step. The candidate mapper can produce a comparison record without access to the fulfilment write interface. The bridge keeps a stable business reference per order operation so it can look up an uncertain result before retrying.

## The paths join before the write
{: #architecture}

The order service and fulfilment service remain authoritative for their own records. [Boomi Integration]({{ page.source_links[2].url }}) supplies connectors and mapping infrastructure as one candidate. I would build the business comparison and the routing decision around the company’s interface, using separate permission for the live submission step.

{% include labs/solution-architecture.html %}

A routing flag alone has a race. A worker may read it just before the switch and submit just after. I would pause intake for the affected partition, drain or reconcile claimed operations and fence stale workers at the bridge. Every path that can create a fulfilment order must use that gate. An unreconciled submission is a duplicate risk. If fulfilment cannot recognise a repeated operation or confirm the outcome, hold the order and assign it to an operator.

## Switch back with O81 still in flight
{: #walkthrough}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">A lost acknowledgement arrives at the worst moment</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Compare</strong><span>Ship-to differs</span><small>Keep the incumbent active. Ask fulfilment which location the customer approved.</small></li>
    <li><strong>Switch</strong><span>O81 is claimed</span><small>Drain the old route and record the owner of each claimed operation.</small></li>
    <li><strong>Timeout</strong><span>Target reply lost</span><small>Look up O81 at fulfilment. Preserve the recorded outcome before reopening intake.</small></li>
    <li><strong>Rollback</strong><span>Next order uses old mapping</span><small>Route new operations to the incumbent. Reconcile existing claims without replaying them blindly.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

## The acceptance test is a business count
{: #pilot-test}

Start with one distribution channel and a fulfilment sandbox. Kill a worker after the target commits but before the bridge saves the reply. Send the same order operation after restart and confirm one fulfilment record. Test a rollback with a batch queued and a cancellation waiting behind an order. Use HTTP responses to diagnose problems. Judge the cutover by the outcome visible to the customer.

Rehearse complete reconciliation with an operations owner. They should be able to take any input reference and identify its mapping version, send authority and fulfilment record. A planned pause is the simpler option when Fulfilment can absorb the backlog. An existing iPaaS with usable routing and replay may already supply most of the mechanics for a gradual cutover. The extra bridge is justified only where those controls cannot cover the old and new paths together.
