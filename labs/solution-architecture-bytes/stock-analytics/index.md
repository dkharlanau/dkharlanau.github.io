---
layout: solution-study
breadcrumb_label: Network stock dashboard
study_sections:
  - id: stock-definition
    label: What counts
  - id: architecture
    label: Systems and ownership
  - id: cutoff
    label: Data flow
    exercise: true
  - id: late-receipt
    label: Late corrections
  - id: study-title
    label: Practice questions
title: "Can a Power BI stock report keep up with SAP transfers?"
description: "Plan an inventory reporting platform with Microsoft Fabric, Power BI and SAP S/4HANA. Trace a transfer through mismatched refreshes and a failed data load."
permalink: /labs/solution-architecture-bytes/stock-analytics/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "Microsoft Fabric inventory reporting with SAP S/4HANA, Power BI design and pilot size"
career_impact: mapped
career_skills:
  - integration-observability
  - logistics-inventory
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-12-09"
  organisation: "Unilever"
  kind: "Hiring brief"
  finding: "An Italian planning team needs to balance stock and packaging capacity across warehouses and external partners."
  question: "How can a planner tell whether 40 cartons are in transit or counted at both sites?"
source_links:
  - title: "Unilever · Stock Balancing and Repacking Planning Specialist, Italy"
    url: https://careers.unilever.com/en/job/rome/stock-balancing-and-repacking-planning-specialist-italy/34155/104384187072
  - title: "Microsoft Fabric · OData connector capabilities"
    url: https://learn.microsoft.com/en-us/fabric/data-factory/connector-odata-overview
  - title: "Microsoft Fabric · How Direct Lake works"
    url: https://learn.microsoft.com/fabric/fundamentals/direct-lake-how-it-works
  - title: "South West London ICB · Technology Enablement contract details"
    url: https://www.find-tender.service.gov.uk/Notice/012646-2026
related:
  - /labs/solution-architecture-bytes/supply-planning/
  - /labs/solution-architecture-bytes/migration-reconciliation/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--stock-analytics.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "From a promotion forecast in SAP IBP to a plant plan"
    url: "/labs/solution-architecture-bytes/supply-planning/"
  - type: "related_topic"
    title: "Migration reconciliation: prove the load before cutover"
    url: "/labs/solution-architecture-bytes/migration-reconciliation/"
# ai-discovery-managed:end
---
# Can a Power BI stock report keep up with SAP transfers?

{% include labs/solution-byline.html %}

A van leaves the warehouse with 40 cartons. By the time it arrives the company appears to own 40 more than it made. I would ask for the timestamps behind the dashboard before asking anyone to recount.
{: .journal-lead}

[Unilever’s planning brief]({{ page.source_links[0].url }}) describes moving stock between locations and coordinating outside repackers. For the reporting side I found a useful comparison in a [South West London contract notice]({{ page.source_links[3].url }}). It sets out ambitious refresh targets for Microsoft Fabric and Power BI and explicitly leaves performance to be proven. The distribution network below is my own example.

## Draw the journey before choosing the refresh rate
{: #stock-definition}

The distributor owns 100 cartons at A and none at its packing partner B. A dispatches 40. Ownership stays with the distributor. The network total should be 100 before, during and after the move.

For the receiving team I would show physical receipts. For the planner I would publish a separate balance by location, including goods in transit. I would keep the decision to confirm an order in S/4HANA. Each of those questions has a different tolerance for delay.

The data flow starts with a released SAP extract and the partner’s receipt file. The partner’s reporting identity needs access only to its site. I would test that constraint on exports too. Before choosing the [Fabric OData connector]({{ page.source_links[1].url }}), test authentication, paging and change tracking against the actual SAP endpoint. If it cannot deliver a reproducible extract, cost a supported export to a landing area.

## Which balance is safe to publish?
{: #architecture}

Put the latest file from each location on the screen. They can both be genuine and still describe different points in the journey. I would display a common cutoff beside every published balance.

{% include labs/solution-architecture.html %}

A reports 60 after dispatch. B corrects its receipt from 40 to 38. I would show 98 at the sites and two under investigation, with a link to the earlier 100-unit view. Assigning those two to available stock would be a business decision disguised as arithmetic.

## Where 140 comes from
{: #cutoff}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">The same 40 cartons appear at both sites in a mixed snapshot</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Warehouse A</strong><span>09:00 · 100</span><small>The last available extract predates the loading of the van.</small></li>
    <li><strong>Transfer T8</strong><span>09:20 · 40 leave</span><small>The dispatch exists in SAP but its extract is late.</small></li>
    <li><strong>Partner B</strong><span>11:00 · 40 arrive</span><small>The receipt file reaches the lakehouse first. Simply summing both snapshots would give 140.</small></li>
    <li><strong>Published balance</strong><span>60 + 40 = 100</span><small>Wait for the dispatch evidence. Publish the aligned balance with a common cutoff.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

The lakehouse stores both raw batches with their source times. My transformation matches each transfer line to its departures and receipts up to one agreed cutoff. It writes a complete version of the balance and publishes it only after the control totals pass. On a load failure, keep the last complete balance visible. Substituting zero would hide a missing site.

In [Power BI Direct Lake]({{ page.source_links[2].url }}), framing determines which table versions the model sees. That still leaves the team responsible for the business cutoff. The cost of this choice is waiting for the slowest partner. To limit the risk of acting on stale stock, I would put the last reconciled time and the late source beside the total, even on an exported report.

## What if only 38 arrive?
{: #late-receipt}

At noon the partner corrects its receipt to 38. Rebuild the affected transfer from the retained events. The planner can explain 60 at A, 38 at B and two awaiting investigation. The receiving supervisor owns the shortage. Finance decides how to treat a confirmed loss.

I would preserve the version that showed 40 received. Otherwise a planner who acted at 11:30 will have no way to explain the decision when someone opens the report tomorrow.
