---
layout: solution-study
breadcrumb_label: Field service to billing
study_sections:
  - id: what-counts-as-a-completed-job
    label: Dispatch scope
  - id: architecture
    label: Systems and ownership
  - id: follow-the-van-and-the-invoice
    label: Visit flow
    exercise: true
  - id: the-part-comes-back-on-monday
    label: Billing correction
  - id: study-title
    label: Practice questions
title: From field service dispatch to billing in SAP S/4HANA
description: Trace two field visits through SAP Field Service Management, Cloud Integration and S/4HANA. Scope
  a pilot for actual work, corrections and billing.
permalink: /labs/solution-architecture-bytes/field-service-billing/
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
search_intent: From field service dispatch to billing in SAP S/4HANA architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - sales-billing
  - integration-patterns
  - integration-recovery
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Integration with SAP Field Service Management
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/6ef7f849fed34f95adfc449f29835255/eb4920859bdd4f4ab8581bfe366ab2d3.html
  - title: Billing of Service Transactions
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/adbae5bcd5994f159bf2847a11397b61/6dbc27b83bff4dcc9dac0631df46b226.html
  - title: United Utilities, field service planning requirement
    url: https://www.find-tender.service.gov.uk/Notice/078893-2025/PDF#page=1
related:
  - /labs/solution-architecture-bytes/offline-mobile-operations/
  - /labs/solution-architecture-bytes/returns-and-repair/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--field-service-billing.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Offline mobile operations around SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/offline-mobile-operations/"
  - type: "related_topic"
    title: "Customer returns and in-house repair in SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/returns-and-repair/"
# ai-discovery-managed:end
---
# From field service dispatch to billing in SAP S/4HANA

{% include labs/solution-byline.html %}

The technician closes the call on Friday. On Monday she brings back the replacement motor, still sealed. Before anybody opens the invoice, I want to know where we recorded the difference between a part taken and a part fitted.
{: .journal-lead}

There is a real buying question behind this exercise. [United Utilities described a need to replace field planning and scheduling for above-ground assets]({{ page.source_links[2].url }}). I have added the two visits and the billing problem to explore a design choice. The buyer notice establishes the scheduling need. The SAP landscape here is my example.

## What counts as a completed job?
{: #what-counts-as-a-completed-job}

I would bring dispatch, stores and billing into the same workshop. Dispatch needs to know that the technician is free. Stores wants the motor back in the van or on the shelf. Billing needs approved time and chargeable material under the contract. Those decisions can happen on different days.

For this pilot S/4HANA owns the released service order. SAP documents [integration with SAP Field Service Management]({{ page.source_links[0].url }}) through Cloud Integration, including the return of effort and material data. I would verify the specific order type, approval configuration and return mappings in both tenants. The [release for billing]({{ page.source_links[1].url }}) remains a separate control in the proposed flow.

## Which visit lines belong on the bill?
{: #architecture}

I would follow the 75-minute line all the way back to the office. A second copy can mean another visit, a correction or a retry. The amount alone cannot tell Billing which one it is.

{% include labs/solution-architecture.html %}

I would replay V2 unchanged, then send a correction from 75 to 65 minutes. The first pass should leave 120 minutes. After the authorised correction the expected total is 110. Ask Billing to show the adjustment and the original line.

## Follow the van and the invoice
{: #follow-the-van-and-the-invoice}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Order S88 requires two visits and one customer bill</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Service office</strong><span>Order S88</span><small>Send the released work and site reference to dispatch. Limit the technician’s permissions to assigned work.</small></li>
    <li><strong>Dispatch</strong><span>Visit V1</span><small>A technician diagnoses the fault in 45 minutes and schedules a second visit.</small></li>
    <li><strong>Field service</strong><span>Visit V2</span><small>Record 75 minutes and the part’s actual use. Retain the visit reference on each approved line.</small></li>
    <li><strong>Billing review</strong><span>120 minutes</span><small>Match approved effort to the order. Hold the motor line until stores confirms the return.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

The requirement that changes the pilot scope is correction after approval. I would key the interface by visit, line and revision. If the original 75 minutes comes back during recovery, a repeated message should add zero minutes. A genuine change from 75 to 90 needs a visible adjustment and a responsible approver.

## The part comes back on Monday
{: #the-part-comes-back-on-monday}

Give Billing a test invoice that already includes the motor. The service manager must show the evidence for the unused part. Finance then selects the approved correction procedure and keeps the original bill visible. A silent edit to the visit would leave a gap at month end.

If every contract is fixed price, I would reopen the choice of billing trigger. Visit effort may still matter for margin analysis, but the risk moves to milestone acceptance. I would ask the customer for three contracts and three disputed invoices before sizing that option.
