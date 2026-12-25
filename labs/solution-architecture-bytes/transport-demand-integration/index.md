---
layout: default
title: "Transport demand integration: SAP S/4HANA and external TMS"
description: "Design clean-core transport demand consolidation with SAP TM, BTP or an external integration platform; compare batching, events and recovery."
permalink: /labs/solution-architecture-bytes/transport-demand-integration/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-25
last_reviewed: 2026-12-11
review_method: "Agent review of SAP customer story and official TM integration documentation; proposed contract, pilot scope and test plan are illustrative."
search_intent: "SAP S/4HANA external TMS integration transport demand consolidation clean core architecture"
career_impact: mapped
career_skills: [logistics-tm, integration-patterns, integration-recovery]
tags: [sap-s4hana, transportation-management, tms, sap-btp, clean-core]
hide_global_cta: true
structured_data:
  type: TechArticle
# ai-discovery-managed:start
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--transport-demand-integration.json"
entity_mentions:
  - "sap-tm"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "same_domain"
    title: "Offline warehouse goods receipt with SAP S/4HANA: MDK, CAP or RAP?"
    url: "/labs/solution-architecture-bytes/offline-goods-receipt/"
  - type: "same_domain"
    title: "20 enterprise solution architecture patterns for SAP projects"
    url: "/labs/solution-architecture-bytes/patterns/"
  - type: "same_domain"
    title: "SAP and enterprise architecture: practical task catalog"
    url: "/labs/solution-architecture-bytes/tasks/"
  - type: "parent_context"
    title: "SAP and AI learning labs"
    url: "/labs/"
  - type: "same_domain"
    title: "SAP Development Architecture — RAP, CAP, ABAP Cloud and Clean Core"
    url: "/labs/enterprise-context/development/"
# ai-discovery-managed:end
---
# Transport demand integration: SAP S/4HANA and external TMS
{: #from-sales-orders-to-transport-demand-where-should-consolidation-live}

**Transport demand is a derived business object, not a copy of an ERP order.** Build it from traceable contributions, and when an order changes, correct every affected planning group. This is the principle I would start with when designing a connection between SAP S/4HANA and a separate transport management system.

Imagine a factory that supplies two distribution centers. Orders arrive during the day, the warehouse prepares products for shipping, and a transportation planner needs to know how many vehicles to arrange for tomorrow. The ERP system has the orders. The transport management system, or TMS, has the planning capabilities. It is tempting to connect the two systems and send each new order as soon as it appears. But an order describing ten pieces does not tell a planner whether those pieces fit on a single pallet, require two pallets, or should be shipped on different days.

Now imagine the planner has already received the demand for ten pallets on Tuesday. Later, the source changes: six pallets remain for Tuesday and four must move to Wednesday. The integration sends the four pallets for the new day. The Wednesday plan now looks correct. The Tuesday plan still contains ten. Suddenly the TMS shows fourteen pallets of demand even though the factory still needs to ship ten.

This failure is not about the network losing messages. Every sent message could arrive perfectly. The design has failed to represent the removal of four pallets from the old group. When teams discuss an architecture like this, I would ask them to explain how they remove an old contribution as well as how they create a new one.

## Start by understanding what the planner actually needs

Sales orders, deliveries and transportation requirements describe different aspects of a business process. A sales order contains a commercial commitment and its relevant logistics information. A delivery describes the intended or actual delivery process and its items. Depending on the SAP Transportation Management configuration, business documents can generate freight units. A freight unit describes transportation demand that can be considered during planning. A freight order is a planning and execution document that can combine transport requirements and assign resources. The precise document flow and available features depend on the deployed SAP edition and process.

For the planner, the important information is the physical and temporal shape of the demand. Where are the goods? Where must they go? When should they be ready for collection, and when must they arrive? How much do they weigh? How much space do they take? Can they travel together, or are there handling constraints that require separate planning?

The answer is not necessarily found in one ERP table. Product master data may give us the dimensions for a box. A packing rule may say how many boxes can fit on a pallet. A delivery may later provide more accurate handling-unit information than the original estimate. We must decide which evidence is available at the point of planning and what should happen when better information arrives.

Suppose a plant has twenty boxes for a customer. Each packed box has an external volume of one tenth of a cubic meter and a gross weight of ten kilograms. Under a simple additive estimate, twenty boxes contribute two cubic meters and two hundred kilograms. This is not a guarantee that every arrangement fits into two cubic meters of a truck. Pallet dimensions, usable space, stacking restrictions and loading patterns can change the physical result. An integration service must make its quantity and unit assumptions explicit instead of passing an unexplained number to a planner.

If the packaging conversion is missing, would you send zero volume? Zero would mean that the goods occupy no space. Missing information means we cannot calculate the demand under the agreed rule. I would keep those states separate. A planner needs to know whether a group is complete enough to use, and the responsible data owner needs a specific exception to resolve. We should not turn an unknown contribution into a smaller load just to finish the batch.

## Decide which system should own the transformation

There is a useful example in SAP's public account of Schneider Electric India's move from ECC to SAP S/4HANA Cloud. The reported problem was that different plant and distribution-center practices had relied on custom preparation of transport data. Manhattan TMS needed consolidated demand, including packaging and volume information. SAP describes a solution involving Integration Suite and other BTP capabilities, a scheduled process and a planner-facing interface. The report gives a sense of operational scale, but it is not a detailed interface specification. We do not know all their rules, costs or conditions from the published account.

My first architecture option would be to investigate the standard process. SAP Transportation Management supports deriving transportation requirements from business documents and sending them to an external planning system in applicable scenarios. In Public Edition, the documented order-based transportation consolidation integration is associated with communication scenario SAP_COM_0414. Its participants exchange planning-related transportation documents using supported interfaces and agreed process responsibilities. A separate external TMS can then perform its planning role. Before building another service, I would compare the documented object and field contract with what the receiving TMS actually needs.

If the standard interface does not cover a required transformation, or if the source combines several unrelated applications, a side-by-side composition service may be appropriate. In SAP terms, this could be an application running on BTP, with a supported data access route and an integration flow that delivers the result to the TMS. If a company has already standardized on a different integration platform, an equivalent independent service may be a better fit. Moving code out of the ERP core helps only if we understand which business decisions the old code owned and can retain them through a supported contract.

I would distinguish three responsibilities. ERP owns the source business transactions and the relevant master data. A demand projection service owns the reproducible conversion of those source items into planning groups. The transportation system owns the transport plan, subject to the agreed boundary. An integration broker or scheduler transports data and controls when work runs. It does not decide that a truck no longer needs to be booked.

A documented external-planning process may also have an explicit phase during which only the designated planning system should change the relevant freight order. SAP's documentation for its Public Edition consolidation scenario warns that other services updating the freight order during the planning and subcontracting phases can conflict with a later replication from the external system. This is a useful reminder to establish write ownership, not an instruction to transfer the same solution to every SAP release.

## Model the contributions before sending a total

Let's return to our Tuesday and Wednesday example. A transport planner may want one total for a group defined by origin, destination, shipping window, mode and compatible handling constraints. I would not let that group be the only record in the integration database.

Underneath the total, store the identities of the source contributions that belong to it. A contribution may reference an order item or a delivery item, according to a declared rule about which source object is authoritative at that stage. The identity must include the source scope and, when necessary, a split identifier. For example, an item could have two transport portions with different shipping days. If both contribute under the same identity with no split rule, we cannot reliably distinguish a duplicate from two legitimate portions.

Imagine ten pallets represented by two independent source portions. The first portion contributes six pallets to Tuesday. The second contributes four to Tuesday. They have the same origin, destination and mode. At revision three, the Tuesday group has ten pallets. At revision four, the second portion moves to Wednesday. Our projection now says six on Tuesday and four on Wednesday. We can recompute both totals from the latest contributions without relying on a previous aggregate to tell us what changed.

This is particularly important when an item changes more than its date. It might have a new destination, a different mode, or a new handling requirement. If the item's identity is stable, we can compare its previous grouping key with the new one. Remove the contribution from the old group and add it to the new group. Changes to quantity and weight require recalculation as well. If there are no contributions left in a group, represent its removal explicitly under the target's agreed contract. An empty group that disappears from a delta file is not necessarily a cancellation.

For reliability, I would keep the individual contribution, its source version, the conversion rule version, its normalized dimensions, and the grouping revision. A complete replacement snapshot and a partial change event need different semantics. If the source sends a later full view of the planning scope, the absence of a formerly included item may mean it no longer belongs in the view. If the source sends only the latest changed item, absence tells us nothing about other contributions. Mixing these two interpretations could cancel freight that was never part of the change.

## Make a correction complete, not merely successful

Suppose the projection service has built revision four, with six pallets on Tuesday and four on Wednesday. It has to send two updated groups. The external system accepts Wednesday. The Tuesday message times out. We do not know whether it was accepted. How do we decide that the correction has been applied?

I would keep an outbound publication manifest. This is a small record of exactly which group changes belong to the planning revision. The manifest says that both Tuesday and Wednesday need to be updated. A receiver may acknowledge each change separately; the evidence needs to identify the actual target, group, revision and content. We may also need a target read-back to establish the committed representation, depending on what an acknowledgement really means.

If the two target changes cannot be made atomically, a partial state can be visible to the planner. The integration must not label it as a complete new revision. It could expose a pending correction state and let the planner continue using an agreed prior snapshot, or prevent a new planning step until both changes have been confirmed. This requires support from the target or its consumer; an outbox on the sender alone cannot hide a partial update inside another product.

The local exercise after the main narrative compares a manifest derived from the previous and proposed complete projections with independent observations from the target. It verifies both old and new groups, including explicit absence when a group becomes empty, and rejects a stale or incomplete read-back. Consider the example of a complete result with six and four pallets: the total is ten. A target that instead contains ten on Tuesday and none on Wednesday also has ten. The total is not enough to prove that the planning requirements are correct.

The same reasoning applies to a retry. Repeated delivery of the Wednesday request must not increase the quantity to eight. A receiver that uses a stable operation identity and an agreed absolute replacement or equivalent idempotent operation can avoid that duplicate effect. The operation identity, business revision and exact payload need a clear contract. When a response is missing and the target offers no reliable way to recognize the operation, we must reconcile before reissuing. A hash of the volume alone cannot distinguish two unrelated demands that happen to have equal volumes.

## Decide what a change means after a plan has been accepted

Here we must be especially careful. If Tuesday's ten pallets were already assigned to a truck, replacing the planning demand with six pallets does not automatically free space on that vehicle. The truck may already have been booked or dispatched. The demand service can calculate a revised desired plan, but the TMS and its operational owner know the current commitment.

At that point, the change may require an amendment rather than a simple projection update. The planner must establish whether the original demand can be changed, whether a booked capacity must be released, and whether another business promise has to be corrected. I would keep planned and confirmed transportation status separate from the desired demand. The example fixture treats a protected group change as requiring review. It deliberately does not execute a carrier booking, change a freight order or claim a real system can perform a particular atomic update.

This is where I think a scheduled approach often deserves more attention. If a plant prepares tomorrow's demand during a known window, a once-daily complete projection can be easier to understand and verify than dozens of real-time changes. If transport planning needs amendments during the day, events can help update the projection as things change. We may combine the two: collect source changes over time and publish a reconciled revision when the planning cutoff arrives.

A tool such as Advanced Event Mesh can persist messages in queues and support decoupling of producers and consumers according to its configuration. It can help handle a burst of updates or temporary receiver unavailability. It does not establish the business grouping rule or guarantee that related changes are visible together in a TMS. We still need the state, versions, acknowledgement contract and recovery procedure. I would introduce a distinct platform only when we have a clear requirement it satisfies.

## Test the business effect, not the number of messages

For the first implementation, start with a small set of order portions and a fixed packaging conversion. Build an independent reference projection from a complete source snapshot. Then simulate a date move, a quantity change, cancellation and missing packaging information. Compare the exact grouped output, including group membership, gross weight and volume. Try an out-of-order revision, a duplicate and an interrupted publication. Put a group in a protected planning state and attempt a correction that would otherwise be allowed. We should be able to describe which changes remain pending and who can resolve them.

After that, run integration tests in a permitted SAP and TMS sandbox. Inspect the actual supported interface, payload, rate limits, target write behavior and source document flow. The source-to-group mapping should be reproducible. The transportation planner should be able to trace an updated quantity from a source contribution through the calculated group to the observed target record. A green message monitor tells us that a delivery attempt was processed. It does not tell us whether the truck plan matches the latest business demand.

My memory cue for this case is the old group, the new group and the planning commitment. A change is not complete until we have accounted for what it removed, what it added, and what the transportation operation has already promised. That makes the decision about standard integration, a custom projection and the platform much clearer than starting with a list of technologies.

## After listening: transport design and implementation reference

A plant may know what it intends to ship, but the transportation planner needs something different: how much space and weight that freight requires, when it will be ready, where it is going, and which restrictions apply. Sending a list of sales orders to a transport management system does not solve that problem.

I find this a useful architecture case because it combines familiar logistics objects with a distributed integration design. It also illustrates a problem in cloud ERP transformations: an old report may be doing important business work that nobody has formally described.

## Where did the four pallets go?

Suppose revision 3 assigns ten pallets to Tuesday. Revision 4 moves four to Wednesday. A receiver that sees only the new Wednesday demand will plan fourteen pallets. The new group is correct. The old one is still wrong.

I would ask the planner to show six on Tuesday and four on Wednesday, linked to the same source revision. Lose the acknowledgement for Tuesday and replay Wednesday twice. Then deliver revision 3 late. Recovery is complete when both groups agree with the source and the total is still ten. If Tuesday’s load was already tendered, the planner needs a controlled amendment before capacity can be treated as free.

## The reported project

[SAP's customer story, published 16 June 2026](https://www.sap.com/korea/blogs/how-schneider-electric-india-eliminated-manual-shipping-delays), describes how Schneider Electric India replaced ECC-based transport data preparation when moving to S/4HANA Cloud. The reported solution combined Cloud Integration, Advanced Event Mesh, Job Scheduler, Datasphere and a Fiori interface to supply Manhattan TMS with consolidated demand. SAP reports roughly 80 plants and 24,000 shipments per day. Its reduction in unused truck space is an expected benefit, not an independently verified result.

I use that report as a starting point, not as a complete implementation specification. The exact landscape, payloads, scheduling rules and operating costs are not public. The design below is a separate, synthetic proposal.

## What does the customer actually need?

Assume several plants and distribution centers prepare demand for tomorrow's transport plan. Packaging data and logistics dates can change. Planners need a consolidated view and the TMS must receive corrections without creating duplicate transportation demand.

Ask whether the TMS plans from orders, deliveries or freight units; whether shipment dimensions reflect actual packaging or estimates; whether schedules, weights and volumes are maintained at the right level; and when the planning cutoff applies. Establish what happens to cancellations after planning or dispatch. A request for one truck is not necessarily a requirement for one ERP delivery.

## Three implementation routes

| Option | Strength | Limitation | When to use |
|---|---|---|---|
| Standard SAP TM and supported external planning integration | Reuses freight units, logistics references and business semantics | Scope, partner contract and consolidation rules may not fit | First investigate when TM is available and the target can accept the standard contract |
| SAP BTP composition and integration | Independent lifecycle, cross-system enrichment, controllable transformation and visibility | Runtime and data replication cost, additional state and recovery ownership | Distinct planning dataset or a real cross-system gap |
| Existing non-SAP iPaaS with an aggregation service | Reuses enterprise integration and operational skills; flexible adapters | More custom semantics and potentially more platform ownership | An established mandated platform or justified independent data service |

SAP Public Edition 2608 documents an order-based transportation consolidation communication scenario, SAP_COM_0414, for external planning. The documented prerequisite includes relevant product, partner and location replication. This is a candidate fit check, not evidence that Schneider Electric used this specific contract or that Manhattan supports it without mapping. Private Edition and on-premise 2025 FPS02 documentation separately describes the Transportation Order Generic Request services. Validate release, enabled scope, direction and endpoint against the real target.

## Ownership and flow

```text
ERP orders / deliveries ----+
                            +--> released data contracts
Packaging reference data ---+           |
                                        v
                            Demand projection and validation
                            versioned source-item contributions
                                        |
                            cutoff / grouping / correction policy
                                        |
                                        v
                            Durable outbound demand requests
                            approved iPaaS + TMS adapter
                                        |
                                        v
                            TMS plans transport capacity
                            acknowledgement / rejection / status
                                        |
                                        v
                            reconciliation and exception worklist
```

ERP owns the commercial and inventory transaction. The demand service owns its derived, versioned representation; TMS owns the transportation plan if that is the agreed boundary. A scheduler controls the planning window, not the business ownership.

Illustrative grouping dimensions are origin, destination, requested shipping window, transport mode and compatible handling constraints. Ask the business whether temperature control, hazardous goods, delivery commitments or equipment type prohibit consolidation. Normalize weight, volume and unit conversions before summing; keep each contributing source item traceable to the group. Missing packaging data must not quietly become zero volume.

## Batch or event?

Start with a scheduled, cutoff-aligned batch if transport planning runs once daily. It has a clear reconciliation boundary and may be easier to operate. Add event-driven updates if planners need changes between cutoffs or demand freshness is an explicit requirement. A hybrid design can build the projection continuously and publish a validated planning snapshot at cutoff.

A broker can buffer bursts and redeliver messages; it does not solve incorrect packaging conversions or atomicity across ERP and TMS. Where message order matters, define the partition or serialization key and confirm broker settings. Reconcile after a missed event and never assume the last arrival represents the latest business version.

A small system may not require Datasphere, Advanced Event Mesh and a separate custom app. A supported standard interface plus a lightweight adapter may be enough. Add each component only for a specific unmet requirement.

## How to implement the independent demand contract

The following is a proposed adapter contract, not a SAP or Manhattan API:

```json
{
  "demandKey": "PLANT-A:DC-B:2026-12-12:AM",
  "revision": 4,
  "action": "UPSERT",
  "volumeM3": 12.6,
  "grossWeightKg": 4300,
  "sourceItems": [
    {"id": "DEMO-100:10", "version": 7},
    {"id": "DEMO-101:20", "version": 2}
  ]
}
```

The service validates source version and mandatory dimensions; recalculates affected groups on changes; records a durable outbound request; and records the receiver acknowledgement separately. Use a stable request ID per revision, not a value hash alone. A cancellation or group membership change needs an explicit correction contract. If the target cannot support safe versioned updates, stop on ambiguous writes and reconcile against the target before reissuing.

For a group already assigned to a truck, do not blindly update or delete it. Agree a controlled replan or exception process with transportation operations. Ensure that planned, loaded and shipped states cannot be accidentally reset by a late message.

## Workload and acceptance

Use the reported shipment figure as a scale reference only; a shipment is not a demand event. For a synthetic pilot, assume 30,000 source changes in a planning window of 7,200 seconds: about 4.2 changes/second on average. A tenfold burst is about 42/second. The actual API demand depends on read amplification, batching, message sizes, and target rate limits. Measure both systems; the arithmetic is not a throughput claim.

| Test | Required outcome |
|---|---|
| Duplicate source event | No duplicate contribution to weight or volume |
| Out-of-order revision | No regression to older source state |
| Missing conversion factor | Visible validation exception |
| Changed destination or cancellation | Correct old and new group contributions |
| Timeout after TMS acceptance | Reconcile or retry with proven idempotency |
| Late change after truck assignment | Controlled replan, not silent overwrite |
| Interrupted planning batch | Resume safely and prove complete publication |
| Unauthorized plant | No cross-plant access to restricted data |

The first experiment can use a synthetic set of ten order items, including one missing conversion, one duplicate, one cancellation and a destination change. Compare a clean recomputation with incremental results. Then test the real supported API and target upsert/correction behavior in a permitted sandbox. The original study did not include an executed experiment or load test. The local projection fixture below tests the example contract only; no product integration or load test has been performed.

## Pilot size
{: #illustrative-pilot-delivery-effort}

The proposed custom pilot is **L**. One plant family and one transport system share a demand revision, but the projection, units, target adapter and recovery status must agree. I would require a planner to reconstruct one change from the source line to the corrected target demand.

If the pilot includes a binding carrier booking, I would move it to **XL**. The carrier must participate in the cancellation rehearsal. The [transport network study](/labs/solution-architecture-bytes/transport-network/) follows that wider decision. These sizes describe my examples, independently of the reported project.

## Sources and further study

- [Schneider Electric India project report](https://www.sap.com/korea/blogs/how-schneider-electric-india-eliminated-manual-shipping-delays)
- [SAP Public Edition: Order-Based Transportation Consolidation Integration (SAP_COM_0414)](https://help.sap.com/docs/SAP_S4HANA_CLOUD/61e246f4b34c4e1790d8b7651c0b40a8/acd6eeec2bdc4c38880c86ad591ff134.html)
- [SAP Public Edition: Transportation Management](https://help.sap.com/docs/SAP_S4HANA_CLOUD/61e246f4b34c4e1790d8b7651c0b40a8/6486beeb38114fdc94261ef2829d5b03.html)
- [SAP Private Edition/on-premise 2025 FPS02: Transportation Order API](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/02b1184a9de64014aa8cd07a71680d7c.html)
- [SAP Integration Suite: queue-based decoupling with Advanced Event Mesh](https://help.sap.com/docs/integration-suite/sap-integration-suite/decoupling-using-sap-integration-suite-advanced-event-mesh?version=CLOUD)

Source review: 11 December 2026. Confirm target-specific contracts before applying the proposed design.

[Market demand](/labs/solution-architecture-bytes/market-demand/) · [Task catalog](/labs/solution-architecture-bytes/tasks/) · [Patterns](/labs/solution-architecture-bytes/patterns/)

## Exercise: prove that both planning groups changed

This local Python fixture uses two complete planning snapshots in a declared scope, with separate source portion identifiers, normalized integer weight in kilograms and volume in liters. It assumes the source snapshots, target observations, scope, unit conversions and protected group information have been established by trusted components. It compares the affected groups and their exact contributor identities and aggregate dimensions. It does not authenticate the observations, compare each individual target item's measurements, infer source event ordering, execute an incremental update, change a plan or implement a distributed transaction. An explicit absent-group observation must come from an authoritative target read, not a missing response.

Save the following as `projection.py` and run `python3 projection.py`.

~~~python
"""Illustrative complete planning snapshots; no ERP, TMS or write operations."""
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Portion:
    key: str
    group: str
    pallets: int
    weight_kg: int
    volume_l: int

@dataclass(frozen=True)
class Snapshot:
    scope: str
    revision: int
    complete: bool
    portions: tuple[Portion, ...]

@dataclass(frozen=True)
class Group:
    membership: tuple[str, ...]
    pallets: int
    weight_kg: int
    volume_l: int

@dataclass(frozen=True)
class Observation:
    scope: str
    revision: int
    group: str
    value: Group | None  # confirmed absence, not a missing observation

def project(snapshot):
    if not snapshot.complete or not snapshot.scope:
        raise ValueError("incomplete snapshot")
    seen = set()
    groups = {}
    for p in snapshot.portions:
        if (not p.key or not p.group or p.key in seen
                or any(type(x) is not int or x <= 0 for x in
                       (p.pallets, p.weight_kg, p.volume_l))):
            raise ValueError("invalid portion")
        seen.add(p.key)
        groups.setdefault(p.group, []).append(p)
    return {
        k: Group(tuple(sorted(p.key for p in items)),
                 sum(p.pallets for p in items),
                 sum(p.weight_kg for p in items),
                 sum(p.volume_l for p in items))
        for k, items in groups.items()
    }

def manifest(old, new):
    if (old.scope != new.scope or type(old.revision) is not int
            or type(new.revision) is not int or old.revision < 0
            or new.revision <= old.revision):
        raise ValueError("incompatible planning revisions")
    before, after = project(old), project(new)
    return {k: after.get(k) for k in before.keys() | after.keys()
            if before.get(k) != after.get(k)}

def reconcile(old, new, observed, protected=()):
    try:
        wanted = manifest(old, new)
        if set(wanted) & set(protected):
            return "controlled replan"
        if not wanted:
            return "no group change" if not observed else "review observations"
        actual = {}
        for obs in observed:
            if (obs.scope != new.scope or obs.revision != new.revision
                    or obs.group in actual):
                return "review observations"
            actual[obs.group] = obs.value
        return "scoped match" if actual == wanted else "pending correction"
    except ValueError:
        return "review source"

def checks():
    a = Portion("A", "Tue", 6, 600, 4200)
    b = Portion("B", "Tue", 4, 400, 2800)
    old = Snapshot("plant1-dc2-road", 3, True, (a,b))
    new = replace(old,revision=4,portions=(a,replace(b,group="Wed")))
    t = Observation(old.scope,4,"Tue",Group(("A",),6,600,4200))
    w = Observation(old.scope,4,"Wed",Group(("B",),4,400,2800))
    count = 0
    def check(actual, expected):
        nonlocal count
        assert actual == expected, (actual, expected)
        count += 1
    def run(obs=(t,w), before=old, after=new, protected=()):
        return reconcile(before,after,obs,protected)
    check(project(old), {"Tue":Group(("A","B"),10,1000,7000)})
    check(project(new), {"Tue":t.value,"Wed":w.value})
    check(manifest(old,new), {"Tue":t.value,"Wed":w.value})
    check(run(), "scoped match")
    check(run((w,t)), "scoped match")
    check(run((w,)), "pending correction")
    check(run((t,)), "pending correction")
    check(run((replace(t,value=project(old)["Tue"]), w)), "pending correction")
    check(run((replace(t,value=project(old)["Tue"]), replace(w,value=None))),
          "pending correction")
    check(run((t,replace(w,value=replace(w.value,membership=("C",))))),
          "pending correction")
    check(run((t,replace(w,value=replace(w.value,volume_l=0)))),
          "pending correction")
    check(run((t,replace(w,value=replace(w.value,weight_kg=399)))),
          "pending correction")
    check(run((t,replace(w,value=replace(w.value,pallets=8)))),
          "pending correction")
    check(run((t,w,w)), "review observations")
    check(run((t,replace(w,revision=3))), "review observations")
    check(run((t,replace(w,scope="other"))), "review observations")
    check(run((t,w,replace(w,group="Thu",value=None))), "pending correction")
    check(run(protected=("Tue",)), "controlled replan")
    check(run(protected=("Wed",)), "controlled replan")
    check(run(protected=("Fri",)), "scoped match")
    check(run(after=replace(new,revision=2)), "review source")
    check(run(after=replace(new,scope="other")), "review source")
    check(run(after=replace(new,complete=False)), "review source")
    check(run(before=replace(old,complete=False)), "review source")
    check(run(after=replace(new,portions=new.portions+(a,))), "review source")
    check(run(after=replace(new,portions=(a,replace(b,volume_l=None)))), "review source")
    check(run(after=replace(new,portions=(a,replace(b,weight_kg=-1)))), "review source")
    check(run(after=replace(new,portions=(a,replace(b,pallets=True)))), "review source")
    # Full removal requires explicit confirmation of absence, not silence.
    gone = replace(new, portions=())
    removed = replace(t,value=None)
    check(manifest(old,gone), {"Tue":None})
    check(run((removed,),after=gone), "scoped match")
    check(run((),after=gone), "pending correction")
    check(run((t,),after=gone), "pending correction")
    # Identical total with different contributors still changes the group.
    swap = replace(new,portions=(a,replace(b,key="C")))
    check(manifest(old,swap), {"Tue":Group(("A","C"),10,1000,7000)})
    check(run((),after=swap), "pending correction")
    unchanged = replace(old,revision=4)
    check(run((),after=unchanged), "no group change")
    check(run((t,),after=unchanged), "review observations")
    print(f"{count} checks passed")

if __name__ == "__main__":
    checks()
~~~

Expected result: `36 checks passed`. In the example, revision three contains ten pallets on Tuesday; revision four contains six on Tuesday and four on Wednesday. The full correction satisfies the scoped comparison only when both groups are independently observed at the intended revision with the expected member identities and dimensions. An equal total in the wrong groups, a missing or stale target observation, missing conversion, a duplicated source portion, or a missing explicit removal is not accepted. A protected group needs controlled replanning, even if the proposed values match. Thirteen deliberately faulty variants failed the local checks. These are prepared records, not observations from SAP, a transport operator or a deployed integration.

**Additional reading.** See the [SAP Public Edition external planning guidance](https://help.sap.com/docs/SAP_S4HANA_CLOUD/61e246f4b34c4e1790d8b7651c0b40a8/acd6eeec2bdc4c38880c86ad591ff134.html), [SAP TM planning documentation for Private Edition/on-premise 2025 FPS02](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/ceb2c99144e84056a9a707798aa9a0db.html?locale=en-US&state=PRODUCTION&version=2025.002), and the [Advanced Event Mesh decoupling example](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/decoupling-using-sap-integration-suite-advanced-event-mesh?locale=en-US&state=PRODUCTION&version=Cloud). They provide process and integration context; confirm actual interface features and operational constraints before implementing this contract.

## Update log

- 25 December 2026: expanded the spoken explanation of transport demand, source contribution identity, packaging conversions, grouping changes, complete publication, ownership and protected planning commitments. Added a local 36-check projection comparison with 13 rejected faulty variants, and verified primary SAP references. Original architecture and acceptance material retained; no live SAP, TMS, broker or load test.
