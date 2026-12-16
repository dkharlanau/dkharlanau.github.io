---
layout: solution-study
breadcrumb_label: Demand and supply planning
study_sections:
  - id: two-numbers
    label: Demand and capacity
  - id: architecture
    label: Systems and ownership
  - id: release-the-plan
    label: Release flow
    exercise: true
  - id: rehearsal
    label: Change of plan
  - id: study-title
    label: Practice questions
title: "From a promotion forecast in SAP IBP to a plant plan"
description: "Design an SAP IBP and S/4HANA planning pilot. Follow a promotion through demand review, a packing constraint and the release of planned requirements."
permalink: /labs/solution-architecture-bytes/supply-planning/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "From a promotion forecast in SAP IBP to a plant plan architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - integration-ownership
  - logistics-inventory
  - lead-decision
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-12-07"
  organisation: "Unilever"
  kind: "Hiring brief"
  finding: "The planner has to turn an agreed forecast into a feasible supply plan across two markets."
  question: "What should reach the plant if Sales expects 1,500 packs and the line can finish 1,200?"
source_links:
  - title: "Unilever · Integrated Planner, Cambodia and Laos"
    url: https://careers.unilever.com/en/job/phnom-penh/integrated-planner/34155/103636711072
  - title: "SAP IBP · What-if analyses"
    url: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/252c83bbf8184915a56d4cdd0917ef06/aa7171c1f43b4060aeaf57183c648282.html
  - title: "SAP IBP 2611 · Integration with S/4HANA Cloud Public Edition"
    url: https://help.sap.com/docs/SAP_INTEGRATED_BUSINESS_PLANNING/da797ae2bf6246d58abd417f24915d55/1a7b8b7f4cec41b080abe5ab219ded15.html?locale=en-US&state=PRODUCTION&version=2611
  - title: "NHS Blood and Transplant · Supply chain planning market engagement"
    url: https://www.find-tender.service.gov.uk/Notice/076276-2025
related:
  - /labs/solution-architecture-bytes/stock-analytics/
  - /labs/solution-architecture-bytes/supplier-collaboration/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--supply-planning.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Can a Power BI stock report keep up with SAP transfers?"
    url: "/labs/solution-architecture-bytes/stock-analytics/"
  - type: "related_topic"
    title: "Supplier collaboration across a procurement network"
    url: "/labs/solution-architecture-bytes/supplier-collaboration/"
# ai-discovery-managed:end
---
# From a promotion forecast in SAP IBP to a plant plan

{% include labs/solution-byline.html %}

I would take two numbers into the planning meeting and defend both of them. Sales expects to sell 1,500 packs. The plant can finish 1,200. Which number belongs in SAP?
{: .journal-lead}

A [planning role at Unilever]({{ page.source_links[0].url }}) puts forecast bias, stock and execution in the same job. A very different buyer, [NHS Blood and Transplant]({{ page.source_links[3].url }}), asked the market about modelling alternatives across a supply network. I chose SAP for a fictional promotion to explore how those decisions reach a plant.

## The price of making the numbers agree
{: #two-numbers}

Suppose a retailer wants a promotion next week. A normal week takes 1,000 packs. Sales has evidence for 500 extra. The constraint is a packaging slot. There is no opening stock, no inbound transfer and no firm order in this example.

If I let the plant overwrite the demand plan with 1,200, next month’s review will struggle to explain the missing 300. If every store sells out, sales history alone will make the smaller forecast look excellent.

I would keep the commercial forecast, the feasible supply quantity and the open shortfall visible side by side. [SAP IBP scenarios]({{ page.source_links[1].url }}) let the team explore alternatives. Give scenario authors permission to model alternatives. Reserve the release decision for the named planner.

## Which quantity crosses into S/4HANA?
{: #architecture}

I would label the interface with a business noun before discussing its schedule. Here it carries weekly demand. Substituting available capacity would erase the shortage the planner needs to see.

{% include labs/solution-architecture.html %}

If B receives 200 while A still shows 1,500, the interface has briefly created 1,700 packs of demand. I would stop the next run, read back both destinations and repair the missing change. The commercial forecast remains 1,500.

## One promotion, two plants and one release
{: #release-the-plan}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Promotion P7 before any production order is released</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Sales</strong><span>1,500 packs</span><small>Keep the base of 1,000 and the promotional uplift of 500 separately.</small></li>
    <li><strong>Supply review</strong><span>1,200 feasible</span><small>Model the packaging limit. Record the missing 300 and name the buyer who will seek capacity.</small></li>
    <li><strong>Planning lead</strong><span>Approve version 3</span><small>Freeze the demand figure, week, unit and plant allocation. Keep the alternative private.</small></li>
    <li><strong>S/4HANA</strong><span>Read back demand</span><small>Reconcile requirements by plant and week. Review proposed supply against the capacity gap.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

I am assuming a material planned against a demand forecast. The planner keeps production releases under manual review. SAP documents [Cloud Integration flows for Public Edition]({{ page.source_links[2].url }}) that return planning figures as planned independent requirements. For this pilot I would send **1,500 units of demand** and keep the capacity exception open. A customer commitment follows its own availability check.

If the company instead sends an approved production programme, I would revisit that interface. That choice changes the quantity, the owner and the acceptance test.

## A second plant offers 200 packs
{: #rehearsal}

Now move 200 of the 1,500 to the second plant. Reconcile the original plant’s 1,300 and the new plant’s 200 to the same decision. Simulate a failure on the second leg. Pausing the affected planning run costs time at both sites, but proceeding with a partial release risks losing 200 units of demand. I would reconcile both plants before restarting.

Ask Sales to find the remaining 100 in the exception list. Then introduce a real order against the forecast and check consumption under the material’s planning strategy. Counting the order twice can cost more than the original shortage.
