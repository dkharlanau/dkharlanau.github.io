---
layout: solution-study
breadcrumb_label: Returns and repair depot
study_sections:
  - id: which-pump-belongs-to-whom
    label: Depot intake
  - id: architecture
    label: Systems and ownership
  - id: two-paths-through-the-depot
    label: Document flow
    exercise: true
  - id: when-the-labels-move
    label: Recovery test
  - id: study-title
    label: Practice questions
title: Customer returns and in-house repair in SAP S/4HANA
description: Follow two serialised products through inspection, credit and paid repair. Compare depot options and
  scope an SAP returns and service pilot.
permalink: /labs/solution-architecture-bytes/returns-and-repair/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent editorial review of linked product scope and illustrative decisions. No customer deployment,
  delivery metrics or tenant tests are claimed.
search_intent: Customer returns and in-house repair in SAP S/4HANA architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - sales-o2c
  - logistics-production-quality
  - lead-decision
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Customer Returns Processing
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/ef17554b70b946e588cf4fb378fa4622.html
  - title: Repair Quotation
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/adbae5bcd5994f159bf2847a11397b61/b0927d12a0c44b25a35aefbec44485e2.html
related:
  - /labs/solution-architecture-bytes/field-service-billing/
  - /labs/solution-architecture-bytes/enterprise-document-management/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--returns-and-repair.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "From field service dispatch to billing in SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/field-service-billing/"
  - type: "related_topic"
    title: "Document management for 65,000 users: architecture and sizing"
    url: "/labs/solution-architecture-bytes/enterprise-document-management/"
# ai-discovery-managed:end
---
# Customer returns and in-house repair in SAP S/4HANA

{% include labs/solution-byline.html %}

Two identical pumps arrive in the same crate. One is an unopened return. The other has spent three years in a boiler room and its owner wants a repair quote. The receiving clerk scans the crate once.
{: .journal-lead}

I would ask for two labels before asking for a new returns portal. The customer has one shipment, the depot has two objects and Finance may end up owing money on one while collecting it on the other.

## Which pump belongs to whom?
{: #which-pump-belongs-to-whom}

My first requirement is a way to account for the unit in our custody even when we cannot read its plate. Give it a temporary intake reference, photograph the label under the depot’s access policy and hold it for inspection. Never guess the serial from the second pump.

For this example the manufacturer runs SAP S/4HANA Cloud Public Edition. I would walk through [customer returns processing]({{ page.source_links[0].url }}) with the refund clerk and [repair quotations]({{ page.source_links[1].url }}) with the service manager. One describes inspection and follow-up choices. The other explains the quotation and what acceptance can trigger for the repair object. I would test the handoff in this release before pricing any automatic integration between them.

## Where a shared intake splits in two
{: #architecture}

One physical crate is a useful label for the driver. I would keep it out of the rule that decides who gets a refund. That decision needs the inspected unit.

{% include labs/solution-architecture.html %}

Decline the quote for P22 after Finance credits P21. I would expect a collection decision for P22 and no change to P21. If someone has to reopen the credit to arrange collection, the crate has become the wrong unit of work.

## Two paths through the depot
{: #two-paths-through-the-depot}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">One crate, two financial outcomes</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Intake</strong><span>Crate C14</span><small>The clerk records serials P21 and P22 against the customer and original references.</small></li>
    <li><strong>Inspection</strong><span>Two decisions</span><small>The inspector approves P21 for return and sends P22 to diagnosis. Both remain traceable to C14.</small></li>
    <li><strong>Sales and service</strong><span>Credit and quote</span><small>The refund clerk releases the eligible credit. Service records a quote for P22 and waits for consent.</small></li>
    <li><strong>Depot release</strong><span>Separate evidence</span><small>The depot sees the stock decision for P21 and the repair or collection instruction for P22.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

I would let the depot start with a controlled link between serial, inspection and service object. That choice costs a few minutes at intake. It also lets us measure how often the owner changes the request after diagnosis. If the customer declines the quote, agree who pays for collection and which record proves the pump left the bench.

## When the labels move
{: #when-the-labels-move}

Ask a colleague to exchange the labels after inspection. At release the clerk scans the actual plate and the intake label. A mismatch opens a hold. Only a second authorised person can resolve it. The workshop needs permission to read the repair request, while Finance controls credit release.

The expensive failure is a credit against the unit that leaves the building after a paid repair. For recovery I would keep the original scan, the inspector’s decision and the subsequent correction together. If the depot cannot reconstruct that chain for a single crate, automating more intake creates a larger financial risk.
