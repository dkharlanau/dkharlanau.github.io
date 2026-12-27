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
last_modified_at: 2026-12-27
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
- title: AWS · Transactional outbox pattern
  url: https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html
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

When two integrations run during a migration, both may prepare a transaction, but only one should be authorised to submit it. This is the single-writer principle. It matters most when we cannot stop the business while we replace its systems.
{: .journal-lead}

Imagine a retailer that is moving its order interface to a new integration platform. The order service remains where it is, as does the fulfilment service. Between them, an older integration receives orders, transforms the data and sends a request to the warehouse system. The new route is supposed to do the same work. Both routes return a successful response for an order called O81. The warehouse, however, sees two shipments. What has the team actually proved? It has shown that both routes can send a valid request. It has not shown that they can operate together without creating an extra shipment.

[Cornwall Council's published Boomi licence renewal]({{ page.source_links[0].url }}) illustrates that organisations continue to invest in integration middleware. It is not evidence about our retailer's migration. Whichever platform we choose, we have to preserve the business operations already accepted by the order service.

## Give the order one identity across the switch
{: #problem}

Before discussing a cutover date, I would invite someone who understands the order process into the design review. Ask them what it means to create a second shipment. Is the customer entitled to two deliveries? Does the second shipment reserve more inventory? Does it trigger another transport booking or an invoice? Once we know the consequence, we can decide what the software has to protect.

There are two kinds of identity in this case. The order number tells us which business record we are looking at. The operation identity tells us what we intend to do to that record. An instruction to create a shipment and a later instruction to cancel it cannot share the same operation identity. At the same time, sending the create instruction again because a response was lost should not create a new identity.

For O81, suppose the source accepts revision three and gives the first shipment operation its own reference. Both routes must receive that same reference. If the customer has two deliveries, each needs its own operation identity. Using the order number alone would incorrectly suppress the second legitimate shipment. Conversely, changing the operation key on each delivery attempt would turn a retry into a new request. Keep the operation reference stable; use a separate attempt identifier for tracing.

Now consider the mappings themselves. The old interface converts a quantity of two boxes into twenty items. The candidate maps the number two into the target field without the conversion. Both messages conform to the target schema. Neither is rejected for a missing field. There is still a serious difference in meaning.

This is why I would introduce a shadow run. We give the old and candidate mappings the same accepted source revision and compare their outputs without allowing the candidate to create a shipment. Start with redacted or purpose-made replay records. The comparison should include quantities, units of measure, currency, delivery address, cancellation rules and any other values that change the business result. Keep the source revision and the mapping version with each comparison so the findings can be reproduced.

[Contract testing with Pact]({{ page.source_links[1].url }}) helps us establish that a provider responds in the way its consumer expects for the declared interactions. It does not settle whether a quantity represents boxes or items. A business owner needs to confirm that rule in a separate set of examples. Equally important, the old mapping may contain an existing defect. A difference is something to investigate, not automatic proof that the candidate is wrong.

## The paths join before the write
{: #architecture}

The order service owns the accepted order and its revision. The two integration routes own their transformations; the fulfilment service owns the shipment. Between the transformations and the fulfilment operation, I would put a common submission boundary. Call it the submission bridge. It may be a separate small service or functionality inside an existing integration platform.

The bridge answers a deliberately narrow question: which mapping is currently allowed to submit an accepted operation for this group of orders? It records the operation reference, the selected mapping version, the routing revision and what is known about the target outcome. The comparison worker can write a comparison record; it cannot call the shipment creation interface. This separation is enforced by application permissions and service credentials, not by a warning in a document.

{% include labs/solution-architecture.html %}

A platform such as [Boomi Integration]({{ page.source_links[2].url }}) can provide the connectivity and mapping facilities. That does not mean we need to build another execution platform around it. I would first investigate whether the existing platform already supports the durable routing state, isolation of the candidate and recovery records that we need. If it does, a small controlled integration may be sufficient. If it does not, the additional bridge has a clear responsibility and a reason to exist.

Suppose the old worker reads a routing flag, then pauses because its connection is slow. During that pause someone switches the flag to the new route. The old worker eventually wakes up and sends the request it prepared earlier. Meanwhile the new worker sees permission to send. The flag was correct both times it was read, but the two workers can still produce two shipments.

To close this gap, give each routing decision an increasing revision number. The worker must present the revision when it claims an operation at the submission boundary. Check the revision and record the claim in a consistent transaction. Once a worker has an active claim, a change of revision alone cannot revoke a request that has already left the system. We must drain or resolve those active claims before switching. A stale worker that has not acquired a claim cannot begin another submission.

There is one more place we can lose an order, before it even reaches the bridge. If the source accepts O81 and then crashes before publishing its event, the order exists but neither route knows about it. One option is a [transactional outbox]({{ page.source_links[3].url }}): save the accepted change and its outbound event in the same local database transaction. A relay sends the committed event to the integration queue. A relay can send the same event twice, so it still needs the stable operation identity. An outbox prevents a particular gap between saving a change and recording the event to send; it does not guarantee that the remote warehouse performs an action exactly once.

It is important not to confuse a routing boundary with such a guarantee. If a network request can reach the fulfilment service and our bridge can crash before recording the result, we still have uncertainty. A target that supports a stable idempotency key can recognise the same operation on another delivery. [The AWS Builders' Library explains this approach to safe retries](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/). A target lookup by reference can also help reconcile a recorded or uncertain submission. If the target cannot reliably recognise a repeated operation or confirm its outcome, we cannot promise automated exactly-once effects. We need a controlled exception path.

## Switch back with O81 still in flight
{: #walkthrough}

Let us walk through the change. We have compared both mappings and resolved the unit conversion. The trial uses one distribution channel, because the team can identify its orders and agree who will handle exceptions. We stop accepting new submissions for that channel briefly and inspect the claims already in progress.

O81 belongs to the old route. The old worker sends its shipment request. The warehouse commits the shipment, but the response never gets back to the bridge. From the bridge's perspective, O81 is uncertain, not failed. That distinction is the most important part of the recovery procedure.

What would happen if we simply changed the route and replayed the order? The new mapper may produce a perfectly valid request. Unless the warehouse recognises the original operation, it may create a second shipment. We have not corrected the incident; we have converted uncertainty into a new business action.

Instead, keep ownership of the uncertain operation recorded. An authorised recovery worker looks it up using the stable reference. If the target confirms a matching shipment, record the outcome and do not submit another create request. If the target is temporarily unavailable, retain the uncertain state. Do not interpret an unavailable lookup as proof that the shipment does not exist. Resume new intake only when the remaining claims are accounted for and the agreed routing boundary can be enforced.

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

Consider another change. Five minutes later, a defect in the candidate's mapping makes the new route unsuitable. We decide to return new orders to the incumbent. That is a new routing revision, never a return to the old revision number. The old code may be active again, but the authority to submit has changed. And a shipment already created through the candidate does not disappear when we roll the route back. If it needs to be cancelled, the business must authorise a distinct cancellation operation and the fulfilment service must confirm its result.

## The acceptance test is a business count
{: #pilot-test}

When I hear that a migration test has passed because all integration messages have green status, I want to see one more thing: the result in the receiving system. In this case, count the unique shipment operations that produced their intended effects. Then account for every accepted order that is still waiting, rejected or uncertain. A queue can be empty because messages were processed, but also because messages disappeared.

I would test four situations before opening the trial. First, replay the same operation twice and confirm only one intended shipment at the target. Second, interrupt a worker after the target commits but before the result has been saved. Third, leave a prepared worker on the old revision and verify that it cannot claim new work after the switch. Finally, try a rollback while a cancellation is waiting. Verify that the cancellation keeps its own identity and follows the order it refers to. These are proposed acceptance tests in a controlled environment, not results from a live migration.

For the workshop, trace O81 from the source revision to the mapping output, the authority record, the attempts and the confirmed fulfilment record. Make one operational decision explicit: if the queue is growing and we cannot reconcile an active claim, who can stop the switch? Agree the acceptable pause duration and recovery owner before rehearsing the cutover. A green dashboard alone cannot supply that answer.

Sometimes the best solution is a scheduled pause rather than a complex live cutover. The choice depends on the cost of delaying orders and the ability to reconcile operations that are already in flight. And if one existing integration platform can maintain the boundary safely, another custom service adds work without solving a new problem. I would judge those options by the observable business outcome and the team's ability to recover.

For a migration like this, keep three words in mind: identity, authority, outcome. What is the operation? Who may send it now? What did the receiving system actually do? Answer those questions before changing the route. You may find that the most useful architectural component is not the new connector, but the boundary that allows the organisation to replace it safely.

**After listening: design the operation record.** Try the same accepted order with two shipment operations, revision three, and three delivery attempts. The first attempt times out, the second repeats the first operation, and the third requests the second shipment. Draw the four records you would retain: accepted revision, outbound operation identity, claim with routing revision, and target outcome. Which fields remain stable across the retry? Which must change?

**My check on the drawing**

| Attempt | Operation on order revision 3 | What the operator must establish |
|---|---|---|
| 1 on the old route | Shipment A | The request left. Its outcome is unknown. Keep the operation open. |
| 2 after the switch | Shipment A | Keep the original operation key and payload. Allow the new writer to retry only after retiring the old writer and confirming that the receiver can safely recognise the repeat. |
| 3 on the new route | Shipment B | Assign a different operation key. Reusing A’s key could suppress a genuine second shipment. |

The attempt IDs change each time. Record the routing revision used for each claim separately from the accepted order revision. A routing switch cannot recall a request already in flight. If the new route uses a different caller identity, [check the scope of the receiver’s key](/atlas/concepts/idempotency/) before attempt two. In the [timeout exercise](/decisions/#timeout), try explaining what evidence would let you release that hold.

A local SQLite outbox demonstration saved the order and event together, deliberately rolled back a partial write, and replayed two distinct operation identities. Eight checks passed. The replay target was a prepared idempotent set, not a warehouse. The remaining integration test is to establish how the actual fulfilment system recognises duplicate operations and whether its lookup is authoritative after an uncertain request.

## Update log

- 2026-12-27 · Worked through two shipment identities across three attempts and a change of writer.
- **24 December 2026:** Expanded the spoken case study with operation identity, single-writer authority, transactional outbox, cutover recovery and an additional local practice.
