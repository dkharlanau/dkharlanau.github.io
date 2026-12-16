---
layout: solution-study
breadcrumb_label: Rebooking a disrupted trip
study_sections:
- id: problem
  label: Recovery terms
- id: architecture
  label: Systems and ownership
- id: walkthrough
  label: Replay T61
  exercise: true
- id: pilot-test
  label: Test the reversal
- id: study-title
  label: Practice questions
title: Rebooking a disrupted trip with Temporal and Python
description: Trace a disrupted trip through Temporal and two partner APIs. Decide when a timeout requires
  investigation and when a confirmed booking can be reversed.
permalink: /labs/solution-architecture-bytes/trip-recovery/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of public sources and the proposed design. The scenario and pilot size are illustrative.
  No implementation or measured result is claimed.
search_intent: Rebooking a disrupted trip with Temporal and Python architecture, alternatives, failure tests
  and pilot size
career_impact: mapped
career_skills:
- integration-recovery
- integration-ownership
tags:
- enterprise-architecture
- solution-design
- distributed-systems
- workflow
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: '2026-11-12'
  organisation: Temporal
  kind: Design example
  finding: Temporal uses a disrupted journey to illustrate how a workflow can carry out a traveller’s selected
    option across several systems.
  question: How does a travel desk preserve the original itinerary while one supplier’s reply is missing?
source_links:
- title: Temporal · Recovering from a disrupted trip
  url: https://temporal.io/blog/who-needs-workflows-when-you-have-agents
- title: Learn Temporal · Trip booking in Python
  url: https://learn.temporal.io/tutorials/python/trip-booking-app/
- title: Temporal · Activity idempotency and retries
  url: https://temporal.io/blog/idempotency-and-durable-execution
related:
- /labs/solution-architecture-bytes/subscription-access/
- /labs/solution-architecture-bytes/catalogue-stream/
# ai-discovery-managed:start
primary_topic: "solution-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--trip-recovery.json"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Subscription access with Stripe Entitlements and AWS Lambda"
    url: "/labs/solution-architecture-bytes/subscription-access/"
  - type: "related_topic"
    title: "Keeping marketplace search current with Kafka and OpenSearch"
    url: "/labs/solution-architecture-bytes/catalogue-stream/"
# ai-discovery-managed:end
---
# Rebooking a disrupted trip with Temporal and Python

{% include labs/solution-byline.html %}

The traveller has a room in Lisbon, a new flight that might exist and an old flight that still works. I would ask the operations desk which reservation it is prepared to give up first.
{: .journal-lead}

[Temporal uses a disrupted trip]({{ page.source_links[0].url }}) to explain the difference between exploring options and executing a choice. I want to follow the less comfortable part of that example. A supplier has taken a request and the connection closes before the response arrives.

## Start with the operator’s authority
{: #problem}

For this pilot the original ticket stays valid until a separate exchange. The proposed hotel allows a free cancellation before 18:00. The flight partner accepts a client reference and offers a lookup. I would obtain those three terms in writing before designing the recovery steps.

A traveller selects itinerary B. Store that exact version, the agreed fare ceiling and the expiry of the offer. If a later quote exceeds the ceiling, the operator needs a new decision. A retry must never imply consent to different terms.

## One workflow and two independent booking records
{: #architecture}

I would start from the [Python booking tutorial]({{ page.source_links[1].url }}) and replace the assumption that every error deserves an immediate reversal. Each supplier activity needs a way to find an existing reservation after an uncertain result.

{% include labs/solution-architecture.html %}

Durable execution helps the workflow remember which steps completed. The airline still controls its reservation. I would read [Temporal’s discussion of idempotency]({{ page.source_links[2].url }}) alongside the supplier contract and test how long the supplier retains our key.

I would put a constraint on the supplier interface. The lookup identity can read the reservation but has no permission to cancel it. The desk owner has to show that the operator handling T61 is authorised for this agency and fare. I would try the same reference from another agency and expect no itinerary details.

## Fifteen minutes before free cancellation ends
{: #walkthrough}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">A workflow restart and a disappearing flight response</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>17:30</strong><span>Room H8 confirmed</span><small>The workflow stores the booking receipt and the local 18:00 cutoff.</small></li>
    <li><strong>17:40</strong><span>Airline timeout</span><small>Keep the original flight. Record the uncertain result against T61-B and schedule a lookup.</small></li>
    <li><strong>17:45</strong><span>Worker restarts</span><small>Recover the pending lookup. Ask the partner for T61-B before attempting another booking.</small></li>
    <li><strong>17:50</strong><span>Desk decision</span><small>If the airline still cannot answer, show the room deadline and original itinerary to an authorised operator. Record the decision.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

## A cancellation is a second commitment
{: #pilot-test}

Suppose the partner confirms that the flight failed. The operator cancels H8 before the deadline. Now lose the cancellation response as well. I would keep the case open until the partner shows the room cancelled or the desk records an unresolved cost.

A database-backed worklist may be enough when staff own every step. I would choose a workflow engine when timers, handovers and recovery across multiple suppliers are the hard part. No engine can create a cancellation right that the hotel never offered.
