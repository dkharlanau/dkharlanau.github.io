---
layout: solution-study
breadcrumb_label: Condition-based maintenance
study_sections:
  - id: time-series
    label: Equipment history
  - id: architecture
    label: Systems and ownership
  - id: notification
    label: Alert flow
    exercise: true
  - id: feedback
    label: Maintenance feedback
  - id: study-title
    label: Practice questions
title: "From a sensor alert to an SAP maintenance decision"
description: "Design a condition monitoring pilot with SAP Asset Performance Management and S/4HANA. Test equipment swaps, delayed readings and maintenance follow-up."
permalink: /labs/solution-architecture-bytes/condition-monitoring/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "From a sensor alert to an SAP maintenance decision architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - logistics-master-data
  - integration-observability
  - integration-recovery
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-02-04"
  organisation: "Sellafield Ltd"
  kind: "Prior information notice"
  finding: "The organisation announced an intended procurement of condition monitoring services. The notice leaves the technology choice open."
  question: "If an old reading arrives after a machine swap, which equipment record should receive it?"
source_links:
  - title: "Sellafield Ltd · Condition Monitoring prior information notice"
    url: https://www.find-tender.service.gov.uk/Notice/010075-2026
  - title: "SAP Asset Performance Management · Indicator monitoring"
    url: https://help.sap.com/docs/SAP_APM/8c95dca44fda4d56a17f6494f421758d/99f729b0b8af46cf93b7af817f734076.html?locale=en-US&version=Cloud
  - title: "SAP Asset Performance Management · Create a maintenance notification from an alert"
    url: https://help.sap.com/docs/SAP_APM/8c95dca44fda4d56a17f6494f421758d/b99cf82efca846b2ae27aa22d2b823a4.html
related:
  - /labs/solution-architecture-bytes/engineering-drawings/
  - /labs/solution-architecture-bytes/production-execution/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--condition-monitoring.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Which drawing belongs on an SAP maintenance order?"
    url: "/labs/solution-architecture-bytes/engineering-drawings/"
  - type: "related_topic"
    title: "Shop floor execution with SAP Digital Manufacturing"
    url: "/labs/solution-architecture-bytes/production-execution/"
# ai-discovery-managed:end
---
# From a sensor alert to an SAP maintenance decision

{% include labs/solution-byline.html %}

The temperature reading is real. The machine on the dashboard is real. The trouble is that they were never in the same place at the same time.
{: .journal-lead}

A [condition monitoring notice from Sellafield Ltd]({{ page.source_links[0].url }}) gave me a starting point. It describes a service requirement. I chose a separate example from a packaging plant where a sensor stays at a station while the motor is replaced. I want to know when a reading is good enough to justify maintenance work.

## The sensor stays. The motor moves.
{: #time-series}

Station P4 has a fixed sensor. At 09:00 the maintenance team replaces motor E17 with E22. At 09:10 a delayed batch arrives with readings taken at 08:55. A lookup of the current installation would put E17’s history on a new motor.

For this plant I would retain the raw values in the existing historian. The integration service reads the installation history from the approved asset register and resolves the equipment at measurement time. Store the sensor, timestamp, unit, quality flag and mapping version. If two installation periods overlap, send the observation for review.

I would send selected indicators into SAP Asset Performance Management through a supported ingestion path, subject to checking the tenant. [Indicator monitoring]({{ page.source_links[1].url }}) gives the analyst a way to inspect readings and alerts. The plant’s equipment controls remain independent of this reporting path.

## Which motor generated the readings?
{: #architecture}

I would take the current equipment number off the dashboard and replay yesterday’s file. Can the integration still identify which motor was installed at the time?

{% include labs/solution-architecture.html %}

At 09:10 the replay still belongs to E17. If installation history resolves only to a date, both E17 and E22 are plausible. I would send the batch for review and ask the planner for the swap record before associating it with either machine.

## Eight readings can describe one event
{: #notification}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Assign a delayed observation to the motor installed when it was measured</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Historian</strong><span>08:55 · P4</span><small>Keep the original time and quality flag for each of eight readings.</small></li>
    <li><strong>Asset register</strong><span>09:00 · swap</span><small>End the installation of E17 at P4. Record the start of E22 with the same clock convention.</small></li>
    <li><strong>Monitoring</strong><span>09:10 · late batch</span><small>Resolve the earlier readings to E17 and group the related observations for review.</small></li>
    <li><strong>Maintenance</strong><span>One investigation</span><small>Check for existing work on E17. Attach the accepted SAP notification number and record the finding.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

I would run this in observation mode first. A reliability engineer checks whether the event is already under investigation. SAP documents a [manual notification route from an alert]({{ page.source_links[2].url }}) that can return the S/4HANA notification number. Give the analyst permission to inspect indicators. Reserve notification creation for the engineer responsible for that equipment family.

A notification records a need for investigation. The planner decides whether to create work and where it belongs. If E17 has already gone to the repair bench, sending a crew to P4 wastes a trip and leaves the original question open.

## What did the inspection find?
{: #feedback}

The cheapest option is to group all readings in a fixed time window. The risk is that a single window straddles an equipment swap. I would close the group at each installation change, then simulate a network failure across that boundary and replay the batch.

Ask the technician to classify the finding against the original episode. A loose sensor, a confirmed equipment issue and an inconclusive inspection have different implications for the next review. I would count repeated alerts against a single finding separately from new findings.

Before investing in prediction, inspect a sample of maintenance jobs that had no preceding alert. A dashboard built only from alerts can tell a convincing story while omitting every problem the system missed.
