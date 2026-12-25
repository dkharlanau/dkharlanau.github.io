---
layout: default
title: "Selective BP replication: send only the customer block change"
description: "Compare DRF, event-driven delta detection and polling for selective SAP BP replication, with recovery semantics, effort and verification."
permalink: /labs/solution-architecture-bytes/selective-bp-replication/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-25
last_reviewed: 2026-12-11
review_method: "Agent review of indexed public question and SAP documentation; integration design and effort are illustrative, no target-system execution."
search_intent: "SAP S/4HANA Public Edition replicate only changed Business Partner field order block DRF Event Mesh"
career_impact: mapped
career_skills: [integration-patterns, integration-recovery, logistics-mdg]
tags: [sap-s4hana, business-partner, drf, event-mesh, integration-suite, change-data-capture]
hide_global_cta: true
structured_data:
  type: TechArticle
# ai-discovery-managed:start
primary_topic: "sap-integration"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--selective-bp-replication.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "integrates_with"
    title: "Replicating SAP master data with DRF"
    url: "/labs/enterprise-context/integrations/drf/"
  - type: "integrates_with"
    title: "SAP Integration Troubleshooting: IDocs and RFC Queues"
    url: "/labs/enterprise-context/integration-operations/"
  - type: "same_domain"
    title: "Migration reconciliation: prove the load before cutover"
    url: "/labs/solution-architecture-bytes/migration-reconciliation/"
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Business Partner in SAP S/4HANA"
    url: "/labs/enterprise-context/business-partner/"
  - type: "related_topic"
    title: "Set up credit checks in SAP S/4HANA"
    url: "/labs/enterprise-context/credit/"
# ai-discovery-managed:end
---
# Selective BP replication: send only the customer block change
{: #selective-business-partner-replication-when-only-one-field-matters}

**Replicate the business fact the receiver needs, and first decide whether it needs the latest state or every change in that state.** That is the principle I would use to design a selective master-data interface. A solution that delivers today's correct value is not necessarily a solution that can explain everything that happened between yesterday and today.

Imagine a company with SAP S/4HANA and a separate order-entry application used by a distribution partner. The company maintains business partner information in SAP. The external application needs to know whether a customer is currently blocked from placing sales orders. It does not need the customer's phone number, postal address or every other field in their master data.

The SAP team notices that when they maintain a customer's contact details, the integration also sends a message. The partner processes that message even though its order-block value has not changed. In a large landscape, this can lead to a lot of avoidable processing. Someone asks whether we could configure the integration so that only changes to the block field are sent.

It sounds like a small technical request. Before choosing a filter or adding a new event, I would clarify three separate things: which business partner records should be selected, how we detect that their particular block value changed, and what information should actually leave the integration. We may reduce one kind of work without reducing the others.

## What does the receiver really need?

At two o'clock a customer has no order block. At one minute past two, the sales team sets a block. At three minutes past two, the team removes it. At five minutes past two, an integration reads the current master data. It sees no block and compares that result with the value the partner had at two o'clock. They match, so it sends nothing.

Is this behavior correct? If we agreed that the partner only needs a directory of the current status, and the data converges within five minutes, then it might be exactly what we want. The final value is correct. Combining several notifications into one current-state read can save work.

But imagine that the partner was required to keep a complete history of customer blocks. It needs to reconstruct when the block was placed and when it was removed. The current value cannot provide that history. The two-minute block existed and then disappeared before the read. It cannot be reconstructed reliably by asking the current-state API another time.

There is a third requirement, and it is even more important. Suppose a partner accepted an order at two minutes past two, while the block was effective in SAP. A complete change history delivered at five minutes past two may help investigate the incident, but it comes too late to prevent the order. If this block must prevent an order from being accepted, we need a control at the actual point of acceptance. That may mean consulting the authoritative system or enforcing an approved conservative fallback when that system cannot be reached. The replication delay, even if small on average, cannot be treated as immediate enforcement.

These three questions lead to different architectures. The first is about having a current copy of a value. The second is about reconstructing a sequence of business changes. The third is about authorization for a particular action. I would not want a supplier to demonstrate the first and then claim that they had satisfied all three.

## What is a filter actually doing?

In SAP, the Business Partner is a master-data object that can have multiple roles, including customer and supplier roles. Customer data can have different organizational scopes. A general sales order block and a block within a particular sales area are not necessarily the same restriction. If we send a value for a customer without its appropriate scope, the partner may apply the block to the wrong part of its business.

The Data Replication Framework, or DRF, supports the distribution of relevant business objects. SAP documents filter criteria to control replication, including filtering of applicable business object instances and selected segments. The available capabilities depend on the object, the replication model and the system release. A filter that selects customers having a particular value is not automatically a trigger that fires when that field changes.

Consider a filter that says “send all customers whose order block is set.” What happens when an existing blocked customer is unblocked? If the record no longer satisfies the filter, we must know what the actual replication contract does when a previously selected record leaves the selection. If the receiver gets no message, it could retain the block indefinitely. We need to represent the removal of the block as deliberately as we represent its creation.

That is why I would inspect sample payloads for both operations. Check the exact released API or replication message in the target SAP edition. Does it contain the general block, or a different organizational field? Does it contain an explicit blank value when the block is removed, or does it omit the property? In a patch-style message, an absent property often has a different meaning from a field explicitly set to empty. We cannot decide that meaning from habit. The source contract must establish it.

A broad BP change notification may tell the receiving application that a business partner was changed. It may not tell us which field changed, the previous value of that field or the complete order of committed changes. We can use the notification to initiate a read when the requirement is latest-state synchronization, provided the released event and source read cover what we need. An ordinary comparison function can then check whether the effective value differs from the last desired state.

If we need every transition, that approach is not sufficient. We need a released mechanism that captures the actual committed change sequence, including reversals. We should verify whether the target SAP edition exposes such a mechanism for this field. We should not assume direct access to classic internal change-document tables or database logs in Public Edition. A messaging platform cannot invent a business transition that the source never supplied.

## Start from a known boundary

Imagine that tomorrow we have to activate this new integration for fifty thousand customers. We plan to read the current block value for every relevant customer and send a first baseline to the partner. After the baseline, events should keep it up to date. This sounds reasonable until we look at the time between reading those customers and activating the event processing.

Suppose we start the baseline at eight in the morning. At eight past eight a customer becomes blocked. Our baseline read for that customer occurred at five past eight, so it still contains the earlier blank value. At quarter past eight, after finishing the baseline, the integration starts consuming new events. If the event source only sends future changes from quarter past eight, we have missed the block. The baseline completed and the event consumer is healthy, but the receiver is wrong.

We need a common boundary for the snapshot and the changes. A snapshot is a collection of records representing the state at a defined point. A change stream supplies later committed changes. In a database architecture with an appropriate change-data-capture mechanism, it may be possible to obtain a consistent snapshot associated with a source log position, and then continue from that position. Debezium's PostgreSQL connector is an example of such a designed relationship between initial snapshot and streaming. That is a useful general pattern; it is not an instruction to access an SAP Cloud database directly.

For our SAP interface, I would ask whether the released source supports a consistent baseline with a compatible change boundary. Can we buffer later notifications while building the baseline? Do those notifications reliably contain the scope and version needed to apply subsequent changes? Are the read and notification semantics consistent? For a latest-state replica, a controlled catch-up read and reconciliation may be sufficient even without a complete transition log. But I would not describe an ordinary paginated API export combined with a future-event subscription as a guaranteed historical stream.

Even if there is a reliable change cursor, we should understand what it represents. A source offset may belong to a particular partition or stream. Numeric values may have legitimate gaps. An integration should verify the continuity guaranteed by the actual source contract, not assume that every missing integer is a missing event. In a small educational model we can define consecutive logical positions and test a missing position. In a real implementation the source's documented continuation semantics matter.

## Keep the state that you can defend

Now focus on the actual delivery to the partner. Suppose the source value changes from blank to blocked. The integration reads the new value and updates its comparison database. Then it calls the partner API, but the request times out.

If we stored blocked as the last value delivered before receiving evidence of the partner result, the next run might read blocked from SAP, compare it with blocked in the integration database, and send nothing. This is a serious mistake. We have confused the value observed at the source with the value applied at the target.

I would store at least two separate facts. One is the desired target value, derived from the source. The other is the last target value that we have evidence was applied. A pending delivery must remain visible whenever there is a difference or an uncertain outcome. An outbox is a durable record of work that needs to be delivered; it is commonly created together with the local state change so that a worker can recover the work after a restart. In a real database, the relationship between those records must be transactional or otherwise recoverable.

There is another subtle issue when a value changes back to its original state. If the first message said blocked and the next says not blocked, both may be legitimate operations. We should not identify a delivery only by hashing the field value. The same value can occur at different points in a customer's lifecycle. A stable delivery identity should represent a specific update in a specific scope. The target needs a way to reject an older revision that arrives after a newer one, where its contract supports version-aware updates.

SAP Cloud Integration documents an idempotent process call that can recognize repeated message identities, with limitations when a downstream call times out or the receiver does not acknowledge it. Idempotency means that repeating the same operation does not cause an additional unintended business effect. Middleware duplicate detection on its own cannot establish what the remote application did. If the downstream API supports a reliable idempotency key or versioned upsert, use the same key for a retry. If it does not, reconcile the actual downstream state before repeating an uncertain operation.

We should also agree which system owns the order block. In this scenario it is SAP. The partner can read the state and use it according to the agreed process, but must not quietly become a competing master-data authority. If the partner needs to request a change, that is a separate controlled workflow. The source block value and any partner-specific restrictions may both matter, but they should have clear meanings.

## Compare the alternatives using real work

If the company already operates DRF and the released message supplies the relevant field correctly, I would begin by evaluating the existing feed and a downstream comparison. We can avoid transmitting the other data to the partner. That may solve the immediate cost problem without introducing a new infrastructure component.

However, filtering downstream still means the broad messages are produced and consumed. If our actual problem is the cost of reading a hundred thousand business partner changes from SAP, the partner receiving five hundred updates instead of a hundred thousand does not tell us that the source workload has decreased. We need separate measurements at the source, integration and receiver. The original study uses a hundred thousand broad changes and five hundred relevant changes per day as an illustration, not a real customer's traffic. Dividing gives a possible two hundred to one ratio for reducing relevant outbound work, subject to the actual contract.

Event Mesh may be useful if a suitable business event is available and the integration needs to receive notifications independently of the source request. A scheduled read may be simpler for a small population where the acceptable delay is measured in minutes. A persistent comparison service implemented with a supported database could be justified if the integration platform does not provide the required scope, atomicity, history or retention guarantees. The choice depends on the failure semantics and measured workload, rather than on which technology has the most features.

For a first test, I would reproduce the gap between the baseline and subsequent changes. Prepare a starting snapshot, a block event immediately afterward, an address-only event and an unblock event. Remove the block event and see whether the continuity check notices. The latest value may still agree with the snapshot, but the history is incomplete. Then lose a target acknowledgement and verify that a new source read does not mark the delivery complete. Those are the cases that reveal whether the system really provides the stated contract.

A language model could help an operator understand why a particular replication request is pending or organize the information from several read-only diagnostics. It should not invent the field history, infer a missing blank value, or decide that an order is permitted. The source of those facts is the business system and its approved controls.

My memory cue is selection, transition and delivery. Which object are we interested in, what change actually happened, and what effect did the receiving system confirm? Then ask whether a consumer needs the latest value, the full history or a current decision at the point of action. Once that distinction is clear, we can choose a simpler solution without giving up the requirement the business actually depends upon.

## After listening: selective replication design and implementation reference

Imagine that an external order-entry system needs to know whether a customer is blocked for sales orders. It does not need a new message each time a phone number or address changes. Would changing a DRF filter solve the problem? Not necessarily.

The interesting distinction is between selecting a business object, detecting a field transition, and sending a small message. These are three different operations. I would clarify which one is causing the cost before choosing a technology.

## Can you prove that a customer was blocked for two minutes?

At 14:00 the partner sees no block. At 14:01 Sales sets one. At 14:03 Sales removes it. A poll at 14:05 reads exactly what the partner saw at 14:00. For a current directory that may be a perfectly good result.

Now add an order accepted at 14:02. An event history could help reconstruct the incident, but even a complete history delivered at 14:05 comes too late to prevent the order. If the block must stop acceptance, I would move that check to the binding decision and test the outage behavior there. This one timestamp changes the integration requirement.

## The reported business need

A [public SAP Community question dated 18 November 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/sap-s-4hana-public-cloud-trigger-integration-flow-only-when-a-specific/qaq-p/14525676) describes S/4HANA Cloud Public Edition, Integration Suite and a partner system interested in the general sales order block. The author identifies KNA1-AUFSD and I_Customer.OrderIsBlockedForCustomer, and reports that broad BP changes trigger unwanted processing with DRF or Event Mesh.

That is the reported requirement, not an independently verified limitation of every release. I reviewed the indexed question text; direct opening was unavailable. I have not inspected the customer's payloads or tenant.

SAP documents DRF filtering in F6519 and SOAP BP replication in Public Edition. It also documents a BP Changed event topic and OData access to BP business objects. None of those references, by itself, establishes a released field-level trigger or a complete old/new block-value history for this scenario. The exact field must be checked in the released service metadata and actual payload, including clear/unblock semantics.

## Define the contract before the architecture

Two requirements sound similar but imply different designs.

| Requirement | Meaning | Consequence |
|---|---|---|
| Latest state | Partner should converge to the current block value within an agreed delay | Coalescing repeated BP events and reading current state may be acceptable |
| Every transition | Partner must see every committed block and unblock in order | Requires a trustworthy source change sequence/history; reading only current state cannot recover a transition that occurred and was reversed before the read |

For a credit or sales control, ask whether an interim block must stop a business action immediately. A downstream replica is not automatically suitable as the only authorization or order-release control. If stale state is unacceptable, validate against the authoritative system at the business decision, or establish an explicitly approved fail-closed policy. Agree which system owns the block and how a receiver should behave when information is missing.

Discovery questions:

- Which customer key identifies the recipient record? Is the block general or sales-area-specific?
- Is a blank value a valid unblock? Is the field absent because it was not loaded?
- Is the objective to reduce calls to SAP, middleware executions, or messages delivered to the partner?
- What is the maximum tolerable delay? Are all transitions needed, including short-lived ones?
- How many changes occur during a mass maintenance run? Does the receiver support versioned upserts or idempotent requests?
- Who owns monitoring, baseline creation, reconciliation and replay?

## Solution alternatives

| Option | Advantages | Disadvantages | Fit |
|---|---|---|---|
| Released source-side field-change contract, if available | Suppresses irrelevant work at the source; potentially preserves transitions | Release and contract dependent; proof of transition semantics needed | First investigate, especially if every transition is mandatory |
| Existing DRF + stateful middleware filter | Reuse existing outbound mechanism; no new event platform necessary | Broad source traffic remains; payload and ordering need validation | Existing DRF already in operation; payload has authoritative field |
| BP event + current-state read + stateful comparison | Lightweight notification, minimal partner payload, coalescing possible | Read amplification, latency, possible loss of intermediate transitions | Latest-state synchronization with a verified event and read API |
| Scheduled delta read or periodic comparison | Predictable load and simple recovery model | Polling delay, cursor gaps, intermediate values may be lost | No usable event, latency acceptable, released query supports scope |
| Dedicated transactional change log | Can preserve explicit ordered transitions | Extra persistence, lifecycle, security, source extension constraints | Only if released source capabilities allow reliable atomic capture; otherwise do not promise it |

For Public Edition, do not assume classic exits, unrestricted table access or direct change-document reads are available. A source-specific event or extension is a candidate to verify, not a claim that it can be built in this release.

## Recommended starting design

Assume the partner needs the latest state within five minutes, and the existing DRF feed supplies the field reliably. Start with DRF and a stateful comparison. If the feed is not suitable and the event/read contract is available, use the same comparison model with Event Mesh and a released BP read API. This is a design proposal, not a product guarantee.

```text
SAP S/4HANA (authoritative customer block)
       |
       | DRF message OR BP change notification
       v
Bounded intake / worker
       | fetch authoritative current state if needed
       v
Durable comparison state + pending delivery
       |
       | only new desired state, not every BP change
       v
Partner API (versioned/idempotent update where supported)
       |
       v
Acknowledgement + reconciliation
```

Use Cloud Integration as the integration layer if already approved. SAP documents temporary Data Store Operations and Idempotent Process Call. Verify retention, storage capacity, atomicity and concurrency behavior before using them as the long-lived state model. A CAP service with a supported transactional database or an approved non-SAP integration service can own the durable comparison and outbox when the flow alone is insufficient. A broker such as Kafka is an alternative transport in a landscape that already operates it; it cannot invent source field history.

## Do not confuse the last value seen with the last value delivered

For each scoped source and receiver key, keep the current desired value, last acknowledged value, a monotonic delivery revision, pending delivery state and relevant evidence. A missing baseline is a separate state, not an empty string.

### Ownership during recovery

The master-data owner decides what the block means and which system may change it. The integration owner operates the comparison state, delivery queue and reconciliation job. The receiving application's owner confirms how an update is applied and how its outcome can be queried. Agree who investigates a rejected update and who may replay it before the first production run. A successful middleware step cannot substitute for the receiver's business acknowledgement.

In one local database transaction, update the desired state and persist the delivery work. Do not commit the observed value as the delivered value before the partner acknowledges it. Use one effective writer per key or appropriate transactional concurrency control; an old in-flight delivery must not overwrite a newer desired value. If no verified source version is available, serialize reads per key and reconcile periodically rather than ordering by notification arrival time.

Use a stable delivery ID for retries of the same revision, not a hash of the block value alone: A to B to A contains two distinct business updates. Where the receiver supports a versioned idempotent upsert, reject stale revisions. Otherwise define a verified reconciliation mechanism and do not blindly replay a request with an ambiguous outcome. SAP's Idempotent Process Call documentation explicitly describes the remaining ambiguity when the downstream response is lost.

Example contract for discussion, **not an SAP API payload**:

```json
{
  "customerId": "DEMO-100",
  "generalOrderBlock": "01",
  "revision": 12,
  "deliveryId": "DEMO-100:12"
}
```

Do not silently treat a missing JSON property as an unblock. Do not send unrelated personal data just because a full BP payload is available. Scope communication credentials to the released read and partner update capabilities, protect secrets, restrict logs and define who can replay changes.

## Verification matrix

| Situation | Required result |
|---|---|
| Initial load, receiver state unknown | Send baseline or verify receiver state; do not infer delivery |
| Address-only change | No additional partner update after baseline is acknowledged |
| Block set, then cleared | Send both updates if every transition is required; latest-state mode may coalesce only under the agreed contract |
| Missing field | Reject or resolve incomplete data; never silently clear |
| Duplicate notification | No duplicate business effect |
| Older source version arrives late | Ignore stale state or re-read authoritative current state |
| Partner rejects request | Keep pending or rejected state visible; do not advance acknowledgement |
| Reply lost after partner applied update | Reconcile or retry with proven idempotency |
| Mass update and worker restart | Bounded source calls, durable work, verified recovery and eventual parity |
| Missed notification | Periodic reconciliation detects the divergence |

Illustrative sizing: 100,000 BP changes per day with 500 actual block changes implies a theoretical 200:1 ratio between broad notifications and relevant transitions. Filtering downstream can reduce partner traffic, but it cannot eliminate all upstream notifications or reads. Measure source/API calls, queue age, partner updates, error rate and divergence under real data; the numbers are assumptions, not measured traffic.

## Size the replication pilot
{: #implementation-recipe-and-estimate}

For one field, one receiver and an existing interface, a supported native filter is **M**. Prove the mapping against real sample payloads, establish the baseline and reconcile a changed block with the receiver.

I would move to **L** if the team needs a durable comparison service. It has to remember the delivered value, recover from a lost reply and explain a discrepancy across systems. Test permissions, replay and reconciliation before adding another receiver.

## Transfer the decision

If the same request is about a customer's payment block, supplier status or material discontinuation, the important question remains: is the receiving system interested in a state or a complete ordered history? Do not choose a broker or a change filter before answering that.

The observable skill is selective replication design: explain source change selection, state comparison, receiver acknowledgement and failure recovery without mixing them.

## Sources

- [SAP Community: original reported BP-field requirement](https://community.sap.com/t5/enterprise-resource-planning-q-a/sap-s-4hana-public-cloud-trigger-integration-flow-only-when-a-specific/qaq-p/14525676)
- [SAP: Define Filter Criteria, Public Edition 2608](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a630d57fc5004c6383e7a81efee7a8bb/e7903a4370f04a138d1eb7a7d5142acf.html)
- [SAP: Integration for Business Partner](https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/377bfe5702c80f70e10000000a44147b.html)
- [SAP: Data Replication Using SOAP](https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/ba5eb8a54eef4822b3de4e2958f32554.html)
- [SAP: Configure Event Topics in S/4HANA Cloud](https://help.sap.com/docs/btp/sap-business-technology-platform/configure-event-topics-in-sap-s-4hana-cloud)
- [SAP: Data Store Operations](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/define-data-store-operations)
- [SAP: Idempotent Process Call and its limitations](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/define-idempotent-process-call)

Reviewed 11 December 2026. The field/API contract, licensing, source versions and target transaction semantics remain open verification items. No SAP integration, load test or customer implementation has been performed.

[Back to Business Request Radar](/labs/solution-architecture-bytes/business-requests/) · [Patterns P05, P07, P14, P15, P17](/labs/solution-architecture-bytes/patterns/) · [Task catalog](/labs/solution-architecture-bytes/tasks/)

## Practice: join the snapshot to the change stream

Use Python 3.10+ without dependencies. Save the example as `continuity.py` and run `python3 continuity.py`. The example is an explicitly defined **local contract**, not an SAP message schema. It assumes a fixed, independently established population of two customers for one receiver and one general-block scope, a consistent source snapshot at position 10, a known complete source interval through position 13, and complete consecutive logical positions in that interval. Positions are illustrative integers, not SAP change-pointer numbers, Kafka offsets or PostgreSQL LSNs. The source supplies a reliable distinction between a block change, an unrelated event and source history coverage. A blank value explicitly clears the block, whereas a missing block value cannot be interpreted.

~~~python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Snapshot:
    scope: str
    position: int
    rows: tuple[tuple[str, str], ...]
    complete: bool

@dataclass(frozen=True)
class Change:
    scope: str
    position: int
    customer: str
    kind: str
    value: str | None = None

@dataclass(frozen=True)
class Target:
    scope: str
    customer: str
    value: str
    revision: int

# Exercise assumes one complete source scope, one explicit logical sequence,
# fixed expected membership and prepared, trusted source records.
def reconstruct(snapshot, events, expected_keys, scope, through, coverage_complete):
    if not snapshot.complete or not coverage_complete or snapshot.scope!=scope:
        return "boundary unresolved",{},()
    if snapshot.position<0 or through<snapshot.position:
        return "boundary unresolved",{},()
    if (len({k for k,_ in snapshot.rows})!=len(snapshot.rows)
            or {k for k,_ in snapshot.rows}!=expected_keys
            or any(v not in ("","01") for _,v in snapshot.rows)):
        return "baseline unresolved",{},()
    values={k:(v,snapshot.position) for k,v in snapshot.rows}
    ordered={}
    for e in events:
        # Scope and stream coverage are authoritative input assumptions.
        if (e.scope!=scope or e.customer not in expected_keys
                or not snapshot.position<e.position<=through):
            return "event outside boundary",{},()
        if e.position in ordered and ordered[e.position]!=e:
            return "event conflict",{},()
        ordered[e.position]=e
    if set(ordered)!=set(range(snapshot.position+1,through+1)):
        return "history gap",{},()
    transitions=[]
    for pos in sorted(ordered):
        e=ordered[pos]
        if e.kind=="other":
            if e.value is not None:
                return "event malformed",{},()
            continue
        if e.kind!="block" or e.value not in ("","01"):
            return "block value unresolved",{},()
        before=values[e.customer][0]
        if before!=e.value:
            values[e.customer]=(e.value,e.position)
            transitions.append((e.position,e.customer,before,e.value))
    return "reconstructed",values,tuple(transitions)

def check_target(desired, observations, scope, complete):
    # Prepared independent receiver observations, not requests sent to it.
    if not complete:
        return "receiver observation incomplete"
    if len({o.customer for o in observations})!=len(observations):
        return "receiver identity conflict"
    if any(o.scope!=scope for o in observations):
        return "receiver scope mismatch"
    actual={o.customer:(o.value,o.revision) for o in observations}
    return "parity at observed boundary" if actual==desired else "receiver divergence"

scope="partner:general-order-block"
keys={"A","B"}
snap=Snapshot(scope,10,(("A",""),("B","01")),True)
block=Change(scope,11,"A","block","01")
address=Change(scope,12,"A","other")
unblock=Change(scope,13,"A","block","")
evs=(block,address,unblock)
expected={"A":("",13),"B":("01",10)}
history=((11,"A","","01"),(13,"A","01",""))
base=dict(snapshot=snap,events=evs,expected_keys=keys,scope=scope,through=13,coverage_complete=True)
cases=[]
def case(out,**changes): cases.append((dict(base,**changes),out))
success=("reconstructed",expected,history)
case(success)
case(success,events=(unblock,block,address))
case(success,events=(block,block,address,unblock))
case(("history gap",{},()),events=(address,unblock))
case(("history gap",{},()),events=(block,unblock))
case(("history gap",{},()),events=(block,address))
case(("history gap",{},()),through=14)
case(("boundary unresolved",{},()),coverage_complete=False)
case(("boundary unresolved",{},()),snapshot=replace(snap,complete=False))
case(("boundary unresolved",{},()),snapshot=replace(snap,scope="other"))
case(("boundary unresolved",{},()),through=9)
case(("baseline unresolved",{},()),snapshot=replace(snap,rows=(("A",""),)))
case(("baseline unresolved",{},()),snapshot=replace(snap,rows=(("A",""),("A",""),("B","01"))))
case(("baseline unresolved",{},()),snapshot=replace(snap,rows=(("A",""),("C","01"))))
case(("baseline unresolved",{},()),snapshot=replace(snap,rows=(("A","99"),("B","01"))))
case(("event conflict",{},()),events=(block,replace(block,value=""),address,unblock))
case(("event outside boundary",{},()),events=(replace(block,scope="sales-area"),address,unblock))
case(("event outside boundary",{},()),events=(replace(block,customer="C"),address,unblock))
case(("event outside boundary",{},()),events=(replace(block,position=10),address,unblock))
case(("event outside boundary",{},()),events=evs+(replace(unblock,position=14),))
case(("event malformed",{},()),events=(block,replace(address,value=""),unblock))
case(("block value unresolved",{},()),events=(block,address,replace(unblock,value=None)))
case(("block value unresolved",{},()),events=(block,address,replace(unblock,value="99")))
case(("block value unresolved",{},()),events=(block,address,replace(unblock,kind="unknown")))
case(("reconstructed",{"A":("01",11),"B":("01",10)},((11,"A","","01"),)),events=(block,address,replace(unblock,value="01")))
case(("reconstructed",{"A":("",10),"B":("01",10)},()),events=(),through=10)
for args,want in cases:
    assert reconstruct(**args)==want, (args,want,reconstruct(**args))
r1=Target(scope,"A","",13)
r2=Target(scope,"B","01",10)
targets=[
    ((r1,r2),True,"parity at observed boundary"),
    ((r1,r2),False,"receiver observation incomplete"),
    ((r1,),True,"receiver divergence"),
    ((r1,r2,replace(r2,customer="C")),True,"receiver divergence"),
    ((r1,r1,r2),True,"receiver identity conflict"),
    ((replace(r1,revision=10),r2),True,"receiver divergence"),
    ((replace(r1,value="01"),r2),True,"receiver divergence"),
    ((replace(r1,scope="other"),r2),True,"receiver scope mismatch"),
    ((replace(r1,revision=14),r2),True,"receiver divergence"),
]
for records,complete,want in targets:
    assert check_target(expected,records,scope,complete)==want
print(f"{len(cases)+len(targets)} checks passed")
~~~

Expected: `35 checks passed`. At position 11 customer A becomes blocked, position 12 is unrelated and position 13 clears the block. The correct final value is the original blank, but two transitions must be retained when history is required. Omitting either block change or the unrelated event breaks the exercise's continuity contract. Reordering the intact batch and replaying an identical record do not change the result; a conflicting duplicate, unknown field value or wrong scope prevents acceptance. Independent target observations must include both expected keys, exact values and latest relevant revisions; a same-value target still at position 10 cannot prove that the target has caught up to position 13. Ten deliberately faulty variants fail these checks.

The model tests reconstruction and final-state parity at an observed boundary. It does not prove that every historical transition was applied at the receiver, implement the outbox, authenticate source records, enforce authorization at order acceptance, or run any SAP service, database, queue or actual receiver. For an every-transition contract, test individual ordered target effects as well as the final state. For real cutover, establish the source's precise snapshot and continuation guarantees, capture changes during initialization, validate population and permissions, reconcile uncertainty, and test the actual receiver's idempotency and version semantics. If a source cannot provide trustworthy history, be explicit about the resulting limits and choose an agreed latest-state or decision-time control rather than claim continuity.

**Additional reading.** SAP's [replication by object selection](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a630d57fc5004c6383e7a81efee7a8bb/4847a6908fda4e3ba6be8c81202e349c.html), [filter criteria](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a630d57fc5004c6383e7a81efee7a8bb/e7903a4370f04a138d1eb7a7d5142acf.html) and [receiver idempotency limitations](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/receiver-isn-t-idempotent) explain the platform context. The [Debezium PostgreSQL connector documentation](https://debezium.io/documentation/reference/3.3/connectors/postgresql.html) illustrates the general snapshot/stream boundary pattern in a connector designed for that database. It is not a claim that the same source capability exists in SAP Public Edition.

## Update log

- 25 December 2026: expanded the spoken lesson on object selection, field transitions, delivery, decision-time authority, and the baseline-to-stream boundary. Added a local 35-check reconstruction and target-parity example with ten faulty variants rejected. Original source review, architecture, verification matrix and links retained. No SAP, DB, middleware, load, real receiver or order action tested.
