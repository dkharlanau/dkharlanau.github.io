---
layout: solution-study
breadcrumb_label: Shop floor execution
study_sections:
  - id: who-can-release-the-next-operation
    label: Line authority
  - id: architecture
    label: Systems and ownership
  - id: follow-a-shift-of-100-pieces
    label: Production flow
    exercise: true
  - id: the-last-confirmation-is-missing
    label: Shift recovery
  - id: study-title
    label: Practice questions
title: Shop floor execution with SAP Digital Manufacturing
description: Plan a one-line MES pilot with SAP Digital Manufacturing and S/4HANA. Test production confirmations,
  scrap, shift handover and recovery after an outage.
permalink: /labs/solution-architecture-bytes/production-execution/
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
search_intent: Shop floor execution with SAP Digital Manufacturing architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - logistics-production-quality
  - integration-recovery
  - integration-observability
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Integration of Transaction Data
    url: https://help.sap.com/docs/sap-digital-manufacturing/integration-guide/integration-of-transaction-data
  - title: Monitoring Integration Messages
    url: https://help.sap.com/docs/sap-digital-manufacturing/execution/monitoring-integration-messages
  - title: Digital Manufacturing procurement, section II
    url: https://www.find-tender.service.gov.uk/Notice/033232-2023/PDF#page=3
related:
  - /labs/solution-architecture-bytes/idoc-reprocessing/
  - /labs/solution-architecture-bytes/offline-mobile-operations/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--production-execution.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "SAP IDoc status 51 after a resend. Is it safe to reprocess?"
    url: "/labs/solution-architecture-bytes/idoc-reprocessing/"
  - type: "related_topic"
    title: "Offline mobile operations around SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/offline-mobile-operations/"
# ai-discovery-managed:end
---
# Shop floor execution with SAP Digital Manufacturing

{% include labs/solution-byline.html %}

The shift supervisor has counted 94 good pieces and six rejects. SAP shows 80 good pieces. The night shift is at the door. Which number would you put on the handover sheet?
{: .journal-lead}

A public [Digital Manufacturing procurement]({{ page.source_links[2].url }}) included replacement of an existing manufacturing execution system (MES). My first question in a replacement workshop would be what the old system lets a shift finish when the ERP connection fails. The plant below is a design exercise.

## Who can release the next operation?
{: #who-can-release-the-next-operation}

My working assumption is that the plant has approved a limited continuation procedure for an already released operation. Local equipment controls and safety decisions stay with the plant. If online authorisation is a requirement for every step, stop here and redesign the outage procedure with the plant owner.

SAP’s [transaction data integration guide]({{ page.source_links[0].url }}) describes sending production orders from S/4HANA to SAP Digital Manufacturing and returning yield confirmations. I would test scrap, reversals and component consumption separately. A yield example tells me very little about which posting will consume the last box of components.

## Which record lets a supervisor close the shift?
{: #architecture}

I want the supervisor to be able to answer two questions after a network interruption. What actually came off the line? Which quantities have already reached the production order?

{% include labs/solution-architecture.html %}

Imagine the first 80 and the last 14 are visible in SAP but the six scrap pieces appear only on paper. The arithmetic on the line is complete. The order still needs investigation. I would reconcile the missing category before repeating a combined message.

## Follow a shift of 100 pieces
{: #follow-a-shift-of-100-pieces}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Reconcile production order P44 before closing the shift</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Production planning</strong><span>Order for 100</span><small>Release the correct routing version and unit. The line acknowledges its worklist.</small></li>
    <li><strong>First run</strong><span>80 good</span><small>The supervisor matches the first operation confirmation with its ERP reference.</small></li>
    <li><strong>Connection loss</strong><span>14 good and 6 scrap</span><small>The line records the remaining counts under the approved fallback. Mark the posting outcome as unknown.</small></li>
    <li><strong>Shift handover</strong><span>100 accounted for</span><small>Compare the local log, messages and ERP confirmations. Close only after yield, scrap and consumption reconcile.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

I would give support read access to the [Integration Message Dashboard]({{ page.source_links[1].url }}) and ask them to distinguish a delivery failure from a business rejection. Then I would switch the ERP user to a restricted role and verify that viewing a message conveys no permission to correct production.

## The last confirmation is missing
{: #the-last-confirmation-is-missing}

The obvious option is to send the missing 14 again. First find out whether ERP committed the work and lost the reply. If consumption posts automatically with confirmation, a second post risks consuming components twice. Give the supervisor a reference to the original run, operation, count and correction history.

I would run a second rehearsal with a routing change while the line is disconnected. Require an explicit decision on the old worklist. An MES that recovers quantities but loses the method used to make them leaves Quality with a much harder investigation.
