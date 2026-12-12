---
layout: default
title: "Selective BP replication: send only the customer block change"
description: "Compare DRF, event-driven delta detection and polling for selective SAP BP replication, with recovery semantics, effort and verification."
permalink: /labs/solution-architecture-bytes/selective-bp-replication/
case_id: SAB-003
case_revision: 1
solution_scope:
  product: SAP S/4HANA Cloud Public Edition and partner BP replication
  release: Public Edition 2608 filtering reference; exact field and event contracts require inspection.
  boundary: The design distinguishes current state from complete transition history; neither is proven in a tenant.
solution_evidence:
  sources: Indexed public question and SAP product documentation reviewed.
  local_check: Conceptual comparison and recovery design; no executable experiment.
  target_system: No SAP integration, payload inspection or load test performed.
case_next_check: Does the released contract expose the required block value and the history the receiver actually needs?
case_history:
- revision: 1
  date: '2026-12-12'
  change_type: baseline
  summary: Recorded the selective BP state-versus-history decision.
  reason: Make future field-contract or event evidence visible without silently changing the delivery guarantee.
  source_commit: a716bb5e5cebf7967a4293ea4fbc58ae6a7bf183
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-12
last_reviewed: 2026-12-11
review_method: "Agent review of indexed public question and SAP documentation; integration design and effort are illustrative, no target-system execution."
search_intent: "SAP S/4HANA Public Edition replicate only changed Business Partner field order block DRF Event Mesh"
career_impact: mapped
career_skills: [integration-patterns, integration-recovery, logistics-mdg]
tags: [sap-s4hana, business-partner, drf, event-mesh, integration-suite, change-data-capture]
hide_global_cta: true
structured_data:
  type: TechArticle
primary_topic: "sap-integration"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--selective-bp-replication.json"
semantic_links:
  - type: parent_context
    title: "Solution Architecture Bytes"
    url: "/labs/solution-architecture-bytes/"
  - type: related_topic
    title: "Business Request Radar"
    url: "/labs/solution-architecture-bytes/business-requests/"
  - type: related_topic
    title: "Enterprise solution patterns"
    url: "/labs/solution-architecture-bytes/patterns/"
  - type: integrates_with
    title: "SAP enterprise integration patterns"
    url: "/labs/enterprise-context/integrations/"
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
    title: "EAM and ERP receiving: one delivery, two accountable records"
    url: "/labs/solution-architecture-bytes/maintenance-parts-receipt/"
  - type: "same_domain"
    title: "Migration reconciliation: prove the load before cutover"
    url: "/labs/solution-architecture-bytes/migration-reconciliation/"
  - type: "parent_context"
    title: "Solution Architecture Bytes — SAP S/4HANA design studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Business Partner in SAP S/4HANA"
    url: "/labs/enterprise-context/business-partner/"
source_links:
  - title: "Trigger an integration flow only for a selected BP field change"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/sap-s-4hana-public-cloud-trigger-integration-flow-only-when-a-specific/qaq-p/14525676"
  - title: "Define Filter Criteria"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/a630d57fc5004c6383e7a81efee7a8bb/e7903a4370f04a138d1eb7a7d5142acf.html"
  - title: "Integration for Business Partner"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/377bfe5702c80f70e10000000a44147b.html"
  - title: "Data Replication Using SOAP"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/ba5eb8a54eef4822b3de4e2958f32554.html"
  - title: "Configure Event Topics in SAP S/4HANA Cloud"
    url: "https://help.sap.com/docs/btp/sap-business-technology-platform/configure-event-topics-in-sap-s-4hana-cloud"
  - title: "Define Data Store Operations"
    url: "https://help.sap.com/docs/cloud-integration/sap-cloud-integration/define-data-store-operations"
  - title: "Define Idempotent Process Call"
    url: "https://help.sap.com/docs/cloud-integration/sap-cloud-integration/define-idempotent-process-call"
# ai-discovery-managed:end
---
# Selective Business Partner replication: when only one field matters

Imagine that an external order-entry system needs to know whether a customer is blocked for sales orders. It does not need a new message each time a phone number or address changes. Would changing a DRF filter solve the problem? Not necessarily.

The interesting distinction is between selecting a business object, detecting a field transition, and sending a small message. These are three different operations. I would clarify which one is causing the cost before choosing a technology.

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

## Implementation recipe and estimate

Assume one source, one partner, one field, existing integration platform, permitted test tenant and latest-state contract. Ranges are illustrative person-days.

| Work | Person-days |
|---|---:|
| Contract, release and sample-payload validation | 2–4 |
| Baseline and source/partner key mapping | 2–4 |
| DRF reuse or event/read adapter | 3–6 |
| Durable comparison, delivery and retry logic | 4–8 |
| Authorization, monitoring and reconciliation | 3–6 |
| Failure tests, deployment and handover | 4–7 |
| Total | 18–35 |

A supported native filter alone may require much less work; a new field-history capability, missing APIs, additional receivers or platform onboarding can increase it substantially. Calendar time and service subscriptions are separate.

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

{% include solution-case-record.html %}
