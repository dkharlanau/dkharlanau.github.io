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
last_modified_at: '2026-12-24'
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

In a long-running transaction, a timeout means that we do not know the outcome. It does not necessarily mean that the action failed. Before reversing a previous step or attempting the same action again, find out what the external system actually did.
{: .journal-lead}

Imagine a travel desk is helping someone recover a disrupted journey. The original flight is still valid, but its connection no longer suits the traveller. The desk has found an alternative flight and a room in Lisbon. The selected hotel offers free cancellation until six in the evening, local time. The traveller has approved the proposed itinerary within an agreed price limit.

The hotel confirms its reservation. The airline receives a booking request for the new flight, and the connection closes before the reply reaches the desk. We do not know whether the reservation was created. A workflow that simply sees an error might cancel the hotel immediately, repeat the flight request, or even release the traveller's original ticket to recover the cost. All three actions change the business situation before we know what happened.

[Temporal's discussion of a disrupted trip]({{ page.source_links[0].url }}) illustrates how flexible exploration of options can be combined with reliable execution of a chosen path. I would examine the difficult boundary between the two. A model may find another route that looks attractive. Carrying out that route involves supplier contracts, an explicit customer decision and potentially irreversible payments or cancellations. A workflow must preserve those responsibilities.

## Start with the operator’s authority
{: #problem}

Before writing a booking workflow, I would obtain the conditions under which it is permitted to act. For this particular example, assume the original ticket remains valid until a separate exchange takes place. The hotel reservation has a specific cancellation deadline and the airline accepts a stable client reference that can be used for lookup. These are constraints of our proposed case, not universal rules for travel providers.

The traveller approves itinerary B within the agreed fare ceiling and offer expiry. Capture the selected itinerary revision, the currency and amounts, the applicable cancellation terms, the identity of the approver and what the operator is allowed to do if something fails. Approval of one option is not approval of every future offer. When the fare rises, the route changes, or the offer expires, the operator must return for a new decision rather than silently modifying the selected itinerary. A retry is an attempt to complete the same authorised operation, not permission to book an alternative.

Now distinguish the actions that the workflow may encounter. A booking request can be prepared but not yet submitted. It can have been sent with an uncertain result. It may have a confirmed reservation or a definitive rejection. A booking that has succeeded may later be cancelled. These are separate states; they must not collapse into “done” and “failed.”

There is also a distinction between a supplier's response and the company's authority. A supplier may be able to cancel a reservation for a fee. That does not mean the travel desk is authorised to accept that fee. The workflow needs the actual cancellation conditions and the operator's authority. Even a free-cancellation deadline should be treated according to the supplier's confirmed time zone, rather than assuming that six in the evening means the desk's local time.

## One workflow and two independent booking records
{: #architecture}

I would use a durable workflow when the process needs to remember its state across supplier delays, restarts and operator decisions. [Temporal's Python trip-booking tutorial]({{ page.source_links[1].url }}) demonstrates workflows, activities and compensation with simulated supplier operations. Our design needs to extend the example with uncertainty about external results and explicit authority for additional commitments.

A workflow represents the recovery process for the traveller's selected itinerary. It stores the version of the selection and coordinates individual actions. Activities perform external steps such as reading an offer, requesting a hotel booking or looking up a flight reservation. The hotel system owns its hotel booking. The airline owns its flight reservation. The control flow decides which activity becomes eligible next; the data flow carries operation references, confirmed amounts and timestamps. Keep full payment credentials and unnecessary personal details out of the workflow history, because that history may live longer than the booking itself. The workflow history can tell us what our application attempted and what result it recorded; it is not an authoritative replacement for either supplier's database.

{% include labs/solution-architecture.html %}

A workflow engine can replay its recorded history and resume from durable state after a worker restarts. The activities that call external systems remain separate operations. If an activity performs an external booking successfully but crashes before the result is recorded, the engine may retry it according to the configured retry policy. We need a stable operation reference, a bounded retry policy and a provider contract that makes repetition safe. [Temporal's explanation of idempotency]({{ page.source_links[2].url }}) describes why repeated activity attempts need explicit treatment of external effects.

For this case I would identify the flight-booking operation by itinerary T61, its approved revision B and the specific intended flight action. Store that business reference with every attempt. If the recovery process is restarted or recreated, the reference for an already-submitted business operation must not accidentally change. An engine-generated attempt identifier helps trace errors, but it is not evidence that two requests have different business purposes. Check how long the partner retains idempotency keys, what its lookup can prove, and whether it exposes the status of a request still being processed. Do not assume that an absent record means the request did not succeed.

The workflow should be able to pause on an uncertain result and schedule a lookup without sending a new booking request. A read-only lookup should use credentials with no cancellation or purchase capability when the supplier supports that separation. Restrict itinerary lookup to the relevant traveller and agency; a valid reference alone must not grant access to another customer. Keep the durable history and diagnostic records within their authorised retention rules, without putting sensitive passenger or payment data into general application logs.

There is an alternative to a durable workflow engine. A small travel team may already have a database-backed worklist with a clear record of pending actions, owners and deadlines. If operators execute every supplier action manually, improving that worklist might be a better first choice. The architecture choice depends on how frequently the process crosses external systems and has to recover after delays or restarts. The engine helps coordinate durable state, but it adds operational work and does not create cancellation rights or make an unsafe supplier API idempotent.

## Fifteen minutes before free cancellation ends
{: #walkthrough}

Let us put ourselves in the desk owner's situation. At half past five, the hotel confirms room H8. The workflow records the booking reference and the free-cancellation deadline at six. At twenty to six, the flight-booking request is sent and the response times out. The original flight is still valid under the agreed terms, so we do not release it. The workflow records the new flight as uncertain.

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

At quarter to six, the worker restarts. It recovers the workflow's pending lookup. The airline still cannot confirm whether it has accepted the request. At ten to six, the operator has to decide what to do with the room while the free-cancellation period is still open. The system presents the known hotel confirmation, the uncertain flight result, the original itinerary and the time remaining. It also shows which actions were authorised by the traveller. The operator may need to seek renewed consent if keeping the room past the cutoff creates a cost that was not previously approved.

Notice the reason for the human task. It is not simply that the software encountered an error. It is that the remaining options have different business consequences and the original authority does not settle the choice. The engine can schedule the deadline and preserve the available evidence. The operator must explicitly decide which consequence is acceptable.

## A cancellation is a second commitment
{: #pilot-test}

Suppose the airline eventually provides a definitive rejection and the operator is authorised to cancel room H8 within the free-cancellation window. That cancellation is a separate operation with its own stable reference. The hotel may confirm the cancellation, reject it, or leave its outcome uncertain if the response is lost. The workflow cannot declare recovery complete until the cancellation status is known or the unresolved cost is explicitly assigned to a responsible desk.

This is what compensation means in a distributed business process. We do not undo the hotel's database transaction as though it never happened. We ask the hotel to perform another business operation, subject to its own rules. Some actions cannot be undone, and a compensation may introduce a cost. The workflow must preserve the completed booking and the later cancellation as related operations, not rewrite the original event.

For a pilot, simulate a lost reply after the airline has actually created a new reservation, a definitive rejection, an expired offer, a change in price and a lost cancellation acknowledgement. Restart the worker during a pending lookup and verify that it does not submit an additional booking blindly. Test from another agency account and confirm that access to the itinerary is denied. Record whether the original reservation remains protected under the agreed terms and whether every financial commitment is accounted for. These are proposed acceptance tests, not measured supplier behavior.

My mental model for this kind of orchestration is authority, outcome and reversibility. What action did the traveller actually authorise? What did the supplier actually do? Can we change that result, and on what terms? Durable execution can remember the answers we have. It cannot supply an answer that only the traveller or the supplier can give us.

**After listening: Rehearse the timeout boundary.** Use a confirmed hotel, an uncertain flight booking and the cancellation deadline. Decide which operation may be retried, what requires fresh approval and when a cancellation becomes an independent commitment. Eleven local assertions exercised these authority, timeout and compensation distinctions. They did not call a supplier or a Temporal worker.

## Update log

- **24 December 2026:** Expanded the narrated design for durable supplier operations, uncertainty, itinerary authority, cancellation deadlines and independent compensation.
