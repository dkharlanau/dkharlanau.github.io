---
layout: solution-study
breadcrumb_label: Transport network
study_sections:
  - id: establish-who-plans-the-journey
    label: Planning rights
  - id: architecture
    label: Systems and ownership
  - id: compare-ownership-models
    label: SAP TM or provider
  - id: design-for-delayed-and-conflicting-updates
    label: Booking flow
    exercise: true
  - id: prove-a-limited-lane
    label: Lane test
  - id: study-title
    label: Practice questions
title: Transport network integration with SAP S/4HANA
description: Design transport planning across two plants and one logistics provider. Scope booking changes, milestone
  recovery and freight charge review in SAP TM.
permalink: /labs/solution-architecture-bytes/transport-network/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-25'
last_reviewed: '2026-12-16'
review_method: Agent editorial review of linked product scope and illustrative decisions. No customer deployment,
  delivery metrics or tenant tests are claimed.
search_intent: Transport network integration with SAP S/4HANA architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - logistics-tm
  - integration-patterns
  - lead-decision
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Transportation Management (TM)
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/6486beeb38114fdc94261ef2829d5b03.html
  - title: Transportation Management – LSP Freight Booking Integration (SAP_COM_0813)
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/61e246f4b34c4e1790d8b7651c0b40a8/1f1b6d96c5eb455b9f3161ff1e17f90a.html
  - title: Freight Order Management
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/ff8bbbea9bd0421b9f833793d8d52b3d.html?locale=en-US&state=PRODUCTION&version=2025.002
  - title: Freight Settlement
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/7eb8bdf270d84b16ab8a755d09b11e81.html
related:
  - /labs/solution-architecture-bytes/transport-demand-integration/
  - /labs/solution-architecture-bytes/supplier-collaboration/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--transport-network.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Transport demand integration: SAP S/4HANA and external TMS"
    url: "/labs/solution-architecture-bytes/transport-demand-integration/"
  - type: "related_topic"
    title: "Supplier collaboration across a procurement network"
    url: "/labs/solution-architecture-bytes/supplier-collaboration/"
# ai-discovery-managed:end
---
# Transport network integration with SAP S/4HANA

{% include labs/solution-byline.html %}

The principle for connecting a transport network is to separate the authority to plan a shipment from the evidence that the shipment has actually been carried out. A warehouse needs a confirmed instruction it can act on. A transport planner needs to know which commitments are still valid. Finance needs to understand why a particular cost is due. Those three needs are related, but a booking confirmation, a physical movement and a supplier invoice are not the same business event.
{: .journal-lead}

Imagine a company shipping industrial equipment from two manufacturing plants. Plant A has eight pallets of parts ready, and Plant B expects to finish another four. The company has arranged space for twelve pallets through a logistics service provider. At nine in the morning, the planner learns that Plant B will miss the agreed cutoff. The eight pallets from Plant A could still travel. The other four may need a later departure. The logistics provider offers a new arrangement and quotes an additional charge.

At this point, the problem is much bigger than finding a new departure time. Can we split the shipment? Will the provider keep capacity for the first eight pallets? Does the customer permit partial delivery? Who accepts the extra cost, and what will both warehouses see on their loading instructions? If a new instruction cannot reach Plant B before its next shift, the most sophisticated planning system in the network will not help much. The planner must make a decision, and the rest of the network needs to know what that decision means.

## Establish who plans the journey
{: #establish-who-plans-the-journey}

Start with the commercial and operational roles. Sales owns the promise to the customer. Each plant confirms the quantity and readiness of its own goods. The transportation planner decides which demand can be combined and which service to request, within the business rules. A logistics service provider, or LSP, can organise transport using several carriers. A carrier is the party that actually performs a particular part of the movement. The provider may coordinate an ocean carrier and a road carrier, for instance, rather than driving every vehicle itself. Finance or an authorised freight auditor reviews the charges according to the agreed commercial terms.

This is an example where different organisations have legitimate authority over different parts of the same process. The plant can report that its goods are not ready. It should not silently change a confirmed capacity reservation in the provider's system. The provider can offer a revised plan. It does not necessarily have the authority to approve a new customer delivery promise or any extra charge. A freight invoice cannot establish that the additional service was approved. Design these boundaries before designing the interfaces.

In SAP Transportation Management, usually called TM, we have a useful distinction between demand for transport and the plan for execution. SAP documents the creation of freight units from relevant orders, depending on the integration scope and configuration. A freight unit represents a planning requirement, including information about the goods and their movement. Freight orders and freight bookings represent transportation planning or execution arrangements. Several requirements may be assigned to a transport document. The exact document structure, mode and supported process depend on the deployment and scenario.

For example, our two plant deliveries represent demand for twelve pallets. The planner may decide to consolidate that demand into one booking, or split it across two services after the delay. The SAP objects used to model that arrangement depend on whether planning starts from orders or deliveries and the selected TM scope. Do not model every logistics concept as a delivery number. The delivery identifies a business execution requirement in the ERP process; the freight booking identifies a transport arrangement. A booking might serve several deliveries, and part of one delivery's transport requirements might be reassigned when the real plan changes.

The [transport research entry](/labs/solution-architecture-bytes/market-demand/#md-006) gives a different consolidation choice to examine. Our pallet quantities, booking numbers, times and charges are illustrative design assumptions. They are not claims about that buyer's network.

## Who can change the loading window?
{: #architecture}

Our architecture needs a clear home for the accepted plan. Let us call the original booking B71 and its original commitment revision one. Plant A's delivery is A12 and Plant B's is B19. Imagine that the original loading instructions are valid for eight pallets from A and four from B. When Plant B is late, the planner opens a change request. The old plan remains the last accepted plan, but the affected instruction must be blocked when it is known to be infeasible. A proposed change is not a new accepted instruction.

{% include labs/solution-architecture.html %}

The provider proposes a new commitment, which we will call revision two. The eight pallets from A still travel as planned, while the four from B move to a new agreed loading window. Suppose the change introduces an additional one hundred and fifty euros. The planner must verify that the changed operation is acceptable and obtain any required commercial approval. Only a confirmed, authorised revision becomes the basis for the new instructions. The two plants may receive different instructions, but both must be able to identify the same accepted revision of the overall plan.

The revision numbering here is an application design example. It is not a claim that every SAP TM service exposes a universal revision field with this exact meaning. In a real integration, examine the available document references, message identifiers, change semantics and provider's contract. Use supported identifiers and store the relationship between business versions and transport document references. If a provider cannot amend a booking through an interface, we may need a controlled cancellation and replacement, or an agreed manual exception. Cancellation must be confirmed; it is not safe to simply create a replacement while the first commitment might still be active.

Each plant should receive the accepted loading instruction for its own delivery, with the necessary version, validity, time zone, quantity, location and status. The instruction should also indicate when a known problem means the current plan is not actionable. If a plant receives an earlier message after it has read the new plan, we must not replace the current instruction with the older one. If the revision is unknown or the content conflicts with the plan already recorded, there should be a visible exception rather than a new assumption.

## Compare ownership models
{: #compare-ownership-models}

For a shipper-led design, I would examine [Transportation Management in SAP S/4HANA Cloud Public Edition]({{ page.source_links[0].url }}) and determine whether the manufacturer's own planners should consolidate the demand. In the documented [LSP Freight Booking Integration scenario, SAP_COM_0813]({{ page.source_links[1].url }}), the shipper creates a booking from an internal consolidation. The provider determines the routing and the executing carriers. SAP documents SOAP services for requesting and confirming the booking, cancellation, waybill communication, charge updates, event reports and supplier invoices. The acknowledgement of a booking request and its acceptance are explicitly different outcomes. Verify the actual release, entitlement, communication arrangements, modes, supported change sequence and provider contract. Do not infer from the presence of a booking confirmation service that every amendment in our example is automatically supported.

This model is suitable when the manufacturer needs to decide which deliveries should travel together and when the provider is responsible for deciding the detailed routing. It also means the shipper needs capable planners, up-to-date readiness information and suitable transport master data. There is little value in calculating a perfect consolidation plan if the provider cannot confirm capacity or if the warehouses do not have reliable readiness times.

An alternative is provider-led planning. The manufacturer sends transport demand, quantities, dates and restrictions, and receives the agreed transport arrangements. If a provider can consolidate movements across several customers, it may have better information about available capacity and routes. The manufacturer's responsibility shifts towards defining the demand correctly, accepting the plan, monitoring the delivery promise and reconciling the provider's results. Another transport management system may perform the planning. Public Edition supports selected decentralised planning integration scenarios; confirm the particular scenario rather than assuming arbitrary document interchange.

A third possibility is to start with a simpler process. A small number of regular lanes might need a standard schedule, a clear cut-off and booking confirmation, rather than a complex optimisation engine. We can still use a well-defined integration and record the booking evidence. More advanced consolidation may become justified when transportation volume, variability or cost warrants the effort. SAP's [freight order management documentation for S/4HANA 2025 FPS02]({{ page.source_links[2].url }}) provides another product context; it helps identify relevant freight documents but does not define the Public Edition provider contract.

I would not ask the shipper's and provider's systems to independently optimise and book the same capacity for the same demand. Two planning recommendations can be useful for comparison. Two active planning authorities are much harder to manage. Assign the final planning responsibility, the permitted amendment operations and the cost approval responsibility. That is the architecture decision. The tools should reinforce it.

## Design for delayed and conflicting updates
{: #design-for-delayed-and-conflicting-updates}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Trace the charge on booking B71</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Plant deliveries</strong><span>A12 and B19</span><small>Each plant supplies a delivery reference and a readiness time.</small></li>
    <li><strong>Shipper planning</strong><span>Booking B71</span><small>The planner consolidates the deliveries and records the provider’s acceptance.</small></li>
    <li><strong>Provider reply</strong><span>Amendment 2</span><small>Plant B slips. The provider quotes the change and returns the revised window.</small></li>
    <li><strong>Freight audit</strong><span>One surcharge</span><small>The approver ties the charge to the accepted amendment and the affected delivery.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

A sensible integration separates the transport commitment, the physical observations and the commercial evidence. For each commitment we preserve the booking and delivery references, plan version and authorised acceptance. For each physical observation we preserve its source, event identity, relevant stop or leg, actual occurrence time and receipt time. For each charge we preserve the charge identity, reason, relevant accepted agreement or amendment, liable party and amount with its currency. Do not collapse all three into a single latest status text.

Suppose Plant B's new pickup occurs at eight in the morning on the following day. The provider sends the pickup information, but an interface problem delays the message. The destination receipt reaches our system first. An hour later the delayed pickup observation arrives. It is still valuable evidence. A simplistic application that sets the booking status to whatever event arrived last would now show the goods as picked up, even though the destination has already recorded delivery. I would retain both observations, establish which leg and accepted plan they refer to, and derive a consistent view of execution. Contradictory facts or unknown references should go to a review queue. A sequence of milestones can legitimately vary by movement, so avoid inventing a universal status order for all modes and routes.

A retry is another source of confusion. If the provider repeats the accepted revision because a response was lost, we do not want to create new loading instructions or another charge obligation. Persist the business operation identity and its approved payload or equivalent version evidence. An identical repeat can be acknowledged without repeating the business effect. The same identity with a different meaning is a conflict. This is an important distinction between transport-level delivery and application-level idempotency. The latter means that a repeat of an already processed operation does not cause another business effect.

In a practical implementation, I would use the supported service contracts and a managed integration layer such as SAP Integration Suite if it fits the existing landscape. Keep durable processing records, correlation identifiers and a failed-message worklist. Verify permission boundaries: a provider must not obtain unrelated bookings simply by changing a reference in a request. The receiver needs to validate which provider, booking, revision and movement the message concerns before applying it. For replay, distinguish an interrupted technical transfer from an uncertain business operation. If the provider may already have accepted a new capacity reservation, reconcile the actual booking before sending it again.

Now look at the freight invoice. Imagine that the original agreed freight cost is one thousand euros, plus the approved one hundred and fifty euro amendment for Plant B. The invoice contains the original charge and two one-hundred-and-fifty-euro lines with different invoice line numbers, both referring to the same accepted amendment. The total is one thousand three hundred. A comparison of invoice line identifiers alone would find no exact duplicate. But the contract permits only one supplemental charge for this particular amendment. The second claim needs investigation. Conversely, two distinct legitimate charges of equal amount are not duplicates simply because the numbers match.

For this pilot, define charge evidence at the provider, booking, accepted revision, affected delivery and agreed charge identity level. In production, the exact grain depends on the freight agreement, stage, charging party, tax, currency, rate basis and permitted split or cumulative claims. SAP's [freight settlement documentation](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/7eb8bdf270d84b16ab8a755d09b11e81.html) explains how settlement prepares invoice verification in the referenced deployment. Reconcile the agreed freight cost, amendments and actual provider or carrier invoice against the supported process; do not equate receiving an invoice message with financial approval.

## Prove a limited lane
{: #prove-a-limited-lane}

I would start with one lane, these two plants and one authorised provider, using a representative set of transport documents and cost agreements. First prove the normal accepted booking and both warehouse instructions. Then introduce Plant B's delay. Confirm that the infeasible instruction is blocked, a proposed plan does not become final without acceptance, both warehouses receive the right accepted quantities and windows, and a repeated or delayed confirmation cannot overwrite or duplicate the result.

Next reverse the arrival order of two real observations in the test. Verify that the history survives without falsely regressing the displayed movement. Try an observation belonging to an unknown revision, and one sent by a different provider. Finally, send a bill with the original charge plus duplicate or unapproved amendments. Ask a freight auditor to identify the disputed line from the recorded evidence. The test must trace identity and authority, not only compare totals.

Measure the elapsed time between a known missed cutoff and actionable instructions at both plants. Confirm whether the customer promise is still achievable and how the night planner resolves an uncertain sender or missing acceptance. If the integration does not support a safe amendment or recovery path, narrow the [demand exchange](/labs/solution-architecture-bytes/transport-demand-integration/) and retain a controlled phone escalation followed by an authorised recorded decision. Do not accidentally make two parallel booking channels the new normal.

The memory cue is plan, observe, settle. One accepted transport plan tells people what they may do. Physical observations tell us what actually took place. Commercial evidence tells us what we should consider for payment. Connect them by stable references, but never confuse them. If you can explain who owns each of these responsibilities when a shipment changes unexpectedly, you are much closer to a workable transport architecture than if you simply name a transportation management product.


## After listening: check the accepted plan and charge evidence

Create a small booking fixture for two plant deliveries, twelve pallets in total. The original accepted plan is revision one. For the illustration, revision two becomes actionable only after provider acceptance and the relevant shipper approval; clearing the known infeasibility for Plant B is a separate deliberate operation. One full claim per approved charge identity is the pilot rule, not a universal freight settlement rule.

Run this example with Python 3 in a local file named `booking_evidence.py`. The values are prepared examples. The model verifies a single leg per delivery, sequential acceptance and charge identity; it does not call SAP, a carrier or a real booking platform. It neither creates a booking nor approves a payment.

```python
from dataclasses import dataclass, replace
from decimal import Decimal

@dataclass(frozen=True)
class Plan:
    provider: str
    booking: str
    revision: int
    windows: tuple
    accepted: bool
    approved: bool

old = Plan("LSP-1", "B71", 1, (("A12", 8, "Mon 14:00"), ("B19", 4, "Mon 15:00")), True, True)
new = replace(old, revision=2, windows=(("A12", 8, "Mon 14:00"), ("B19", 4, "Tue 08:00")))

def adopt(current, incoming):
    if (incoming.provider, incoming.booking) != (current.provider, current.booking):
        return "wrong scope", current
    if incoming.revision < current.revision:
        return "stale", current
    if not incoming.accepted or not incoming.approved:
        return "pending", current
    if incoming.revision == current.revision:
        return ("repeat" if incoming == current else "conflict"), current
    # For this pilot, only the next version is eligible.
    if incoming.revision != current.revision + 1:
        return "missing revision", current
    return "adopted", incoming

def instructions(plan, known_infeasible):
    return {delivery: (None if delivery in known_infeasible else (plan.revision, quantity, window))
            for delivery, quantity, window in plan.windows}

@dataclass(frozen=True)
class Observation:
    provider: str
    booking: str
    revision: int
    delivery: str
    event_id: str
    stage: str
    occurred: int
    received: int

# Single known leg per delivery in this small exercise, not a universal state machine.
def observations(plan, events):
    history = {}
    for e in events:
        if ((e.provider, e.booking, e.revision) != (plan.provider, plan.booking, plan.revision)
            or e.delivery not in {x[0] for x in plan.windows}
            or e.stage not in {"pickup", "delivery"}):
            return "review", {}
        key = (e.provider, e.event_id)
        semantic = (e.booking, e.revision, e.delivery, e.stage, e.occurred)
        if key in history and history[key] != semantic:
            return "conflict", {}
        history[key] = semantic
    result = {}
    for delivery in {e[2] for e in history.values()}:
        stages = {e[3]: e[4] for e in history.values() if e[2] == delivery}
        if len([e for e in history.values() if e[2] == delivery]) != len(stages):
            return "review", {}
        if "pickup" in stages and "delivery" in stages and stages["pickup"] > stages["delivery"]:
            return "review", {}
        result[delivery] = "delivered" if "delivery" in stages else "picked up"
    return "observed", result

# One full claim per agreement line is the pilot's declared commercial rule.
agreements = {
    ("LSP-1", "B71", 1, "all", "BASE"): (Decimal("1000"), "EUR"),
    ("LSP-1", "B71", 2, "B19", "AMENDMENT-2"): (Decimal("150"), "EUR"),
}
def audit(claims):
    seen = set()
    decisions = []
    for invoice_line, key, amount, currency in claims:
        if key not in agreements or agreements[key] != (amount, currency):
            decisions.append((invoice_line, "review unsupported charge"))
        elif key in seen:
            decisions.append((invoice_line, "review duplicate obligation"))
        else:
            seen.add(key)
            decisions.append((invoice_line, "eligible for approval"))
    return decisions

assert adopt(old, replace(new, approved=False)) == ("pending", old)
assert adopt(old, replace(new, accepted=False)) == ("pending", old)
assert instructions(old, {"B19"})["B19"] is None
assert instructions(old, {"B19"})["A12"] == (1, 8, "Mon 14:00")
assert adopt(old, new) == ("adopted", new)
assert instructions(new, set())["B19"] == (2, 4, "Tue 08:00")
assert adopt(new, old) == ("stale", new)
assert adopt(new, new) == ("repeat", new)
assert adopt(new, replace(new, windows=old.windows)) == ("conflict", new)
assert adopt(old, replace(new, provider="LSP-2")) == ("wrong scope", old)
assert adopt(old, replace(new, booking="B72")) == ("wrong scope", old)
assert adopt(old, replace(new, revision=3)) == ("missing revision", old)

pickup = Observation("LSP-1", "B71", 2, "B19", "E1", "pickup", 8, 15)
delivery = replace(pickup, event_id="E2", stage="delivery", occurred=12, received=13)
assert observations(new, [delivery, pickup]) == ("observed", {"B19": "delivered"})
assert observations(new, [pickup, delivery]) == observations(new, [delivery, pickup])
assert observations(new, [pickup, delivery, replace(pickup, received=16)]) == observations(new, [pickup, delivery])
assert observations(new, [pickup, replace(pickup, occurred=9)]) == ("conflict", {})
assert observations(new, [replace(pickup, revision=3)]) == ("review", {})
assert observations(new, [replace(pickup, provider="LSP-2")]) == ("review", {})
assert observations(new, [replace(pickup, occurred=14), delivery]) == ("review", {})
assert observations(new, [replace(pickup, delivery="C33")]) == ("review", {})
assert observations(new, [pickup, replace(pickup, event_id="E3", occurred=9)]) == ("review", {})

base = ("I1", ("LSP-1", "B71", 1, "all", "BASE"), Decimal("1000"), "EUR")
amendment = ("I2", ("LSP-1", "B71", 2, "B19", "AMENDMENT-2"), Decimal("150"), "EUR")
duplicate = ("I3", *amendment[1:])
assert audit([base, amendment]) == [("I1", "eligible for approval"), ("I2", "eligible for approval")]
assert audit([base, amendment, duplicate])[-1] == ("I3", "review duplicate obligation")
assert audit([("I4", amendment[1], Decimal("150"), "USD")]) == [("I4", "review unsupported charge")]
assert audit([("I4", amendment[1], Decimal("151"), "EUR")]) == [("I4", "review unsupported charge")]
assert audit([("I4", ("LSP-1", "B71", 1, "B19", "AMENDMENT-2"), Decimal("150"), "EUR")]) == [("I4", "review unsupported charge")]
assert audit([("I4", ("LSP-2", "B71", 2, "B19", "AMENDMENT-2"), Decimal("150"), "EUR")]) == [("I4", "review unsupported charge")]
print("27 illustrative booking, observation and charge checks passed")
```

Expected result: 27 illustrative booking, observation and charge checks passed. The confirmed second revision releases a new loading instruction for B19 only after its known obstruction is resolved; stale, conflicting, unapproved and wrong-provider versions do not replace the accepted plan. Delayed pickup evidence must not regress the delivered view. Two different invoice lines for the same agreed amendment are not two eligible obligations. The local check also rejects wrong currency, amount, provider and plan scope. Six deliberately faulty variants failed the checks.

For implementation acceptance, repeat the test with the actual chosen contract and a controlled test tenant. Include simultaneous amendments, uncertain acknowledgements, authorisation changes, missing observations, partial claims and cancellation/rebooking. The local exercise does not verify durable storage, atomic updates, message delivery, actual access control, freight rates or a production system.

## Update log

- 25 December 2026: Expanded the spoken transport network study on planning authority, accepted booking revisions, delayed execution evidence and charge-level reconciliation; added 27 locally executed illustrative checks.
