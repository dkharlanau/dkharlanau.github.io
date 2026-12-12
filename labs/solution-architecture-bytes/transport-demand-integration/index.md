---
layout: default
title: "Transport demand integration: SAP S/4HANA and external TMS"
description: "Design clean-core transport demand consolidation with SAP TM, BTP or an external integration platform; compare batching, events and recovery."
permalink: /labs/solution-architecture-bytes/transport-demand-integration/
case_id: SAB-005
case_revision: 1
solution_scope:
  product: SAP S/4HANA transportation demand and an external TMS
  release: Public Edition integration scope; Private Edition/on-premise 2025 FPS02 API reference.
  boundary: A vendor project report informs the problem; the proposed contract is an independent, untested design.
solution_evidence:
  sources: SAP customer story and official TM integration documentation reviewed.
  local_check: Synthetic fixture and reconciliation test proposed, not executed.
  target_system: No SAP/TMS contract, delivery flow or load test performed.
case_next_check: Can the supported contract express corrections and cancellations while keeping demand totals reconcilable?
case_history:
- revision: 1
  date: '2026-12-12'
  change_type: baseline
  summary: Recorded the external transport-demand integration options.
  reason: Preserve the boundary between reported project needs and the proposed integration contract.
  source_commit: a716bb5e5cebf7967a4293ea4fbc58ae6a7bf183
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-12
last_reviewed: 2026-12-11
review_method: "Agent review of SAP customer story and official TM integration documentation; proposed contract, estimate and test plan are illustrative."
search_intent: "SAP S/4HANA external TMS integration transport demand consolidation clean core architecture"
career_impact: mapped
career_skills: [logistics-tm, integration-patterns, integration-recovery]
tags: [sap-s4hana, transportation-management, tms, sap-btp, clean-core]
hide_global_cta: true
structured_data:
  type: TechArticle
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--transport-demand-integration.json"
semantic_links:
  - type: parent_context
    title: "Solution Architecture Bytes"
    url: "/labs/solution-architecture-bytes/"
  - type: related_topic
    title: "Enterprise architecture market demand"
    url: "/labs/solution-architecture-bytes/market-demand/"
  - type: related_topic
    title: "Enterprise solution patterns"
    url: "/labs/solution-architecture-bytes/patterns/"
  - type: integrates_with
    title: "SAP enterprise integration patterns"
    url: "/labs/enterprise-context/integrations/"
# ai-discovery-managed:start
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--transport-demand-integration.json"
entity_mentions:
  - "sap-tm"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — SAP S/4HANA design studies"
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
source_links:
  - title: "How Schneider Electric India Eliminated Manual Shipping Delays"
    url: "https://www.sap.com/korea/blogs/how-schneider-electric-india-eliminated-manual-shipping-delays"
  - title: "Transportation Management – Order-Based Transportation Consolidation Integration (SAP_COM_0414)"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/61e246f4b34c4e1790d8b7651c0b40a8/acd6eeec2bdc4c38880c86ad591ff134.html"
  - title: "Transportation Management in SAP S/4HANA Cloud Public Edition"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/61e246f4b34c4e1790d8b7651c0b40a8/6486beeb38114fdc94261ef2829d5b03.html"
  - title: "Transportation Order API"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/02b1184a9de64014aa8cd07a71680d7c.html"
  - title: "Decoupling Using SAP Integration Suite Advanced Event Mesh"
    url: "https://help.sap.com/docs/integration-suite/sap-integration-suite/decoupling-using-sap-integration-suite-advanced-event-mesh?version=CLOUD"
# ai-discovery-managed:end
---
# From sales orders to transport demand: where should consolidation live?

A plant may know what it intends to ship, but the transportation planner needs something different: how much space and weight that freight requires, when it will be ready, where it is going, and which restrictions apply. Sending a list of sales orders to a transport management system does not solve that problem.

I find this a useful architecture case because it combines familiar logistics objects with a distributed integration design. It also illustrates a problem in cloud ERP transformations: an old report may be doing important business work that nobody has formally described.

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

Use the reported shipment figure as a scale reference only; a shipment is not a demand event. For a synthetic pilot, assume 30,000 source changes in a two-hour planning window: about 4.2 changes/second on average. A tenfold burst is about 42/second. The actual API demand depends on read amplification, batching, message sizes, and target rate limits. Measure both systems; the arithmetic is not a throughput claim.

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

The first experiment can use a synthetic set of ten order items, including one missing conversion, one duplicate, one cancellation and a destination change. Compare a clean recomputation with incremental results. Then test the real supported API and target upsert/correction behavior in a permitted sandbox. No execution or load test has been performed for this study.

## Illustrative pilot delivery effort

Assume one plant family, one transport system, available API access and a known approved integration runtime.

| Work package | Person-days |
|---|---:|
| Fit-to-standard, ownership and integration contract | 4–7 |
| Data quality, unit conversions and mapping | 4–8 |
| Demand projection and grouping logic | 6–12 |
| Target adapter and durable recovery | 5–10 |
| Planner visibility and operational monitoring | 4–8 |
| Security, failure tests, reconciliation and handover | 6–10 |
| Total | 29–55 |

These are planning assumptions for a limited custom pilot, not the effort of the reported multi-plant project. A standard fit may need less; a global rollout, multiple modes, new data platform, licensing, advanced optimization and operational change require separate estimates.

## Sources and further study

- [Schneider Electric India project report](https://www.sap.com/korea/blogs/how-schneider-electric-india-eliminated-manual-shipping-delays)
- [SAP Public Edition: Order-Based Transportation Consolidation Integration (SAP_COM_0414)](https://help.sap.com/docs/SAP_S4HANA_CLOUD/61e246f4b34c4e1790d8b7651c0b40a8/acd6eeec2bdc4c38880c86ad591ff134.html)
- [SAP Public Edition: Transportation Management](https://help.sap.com/docs/SAP_S4HANA_CLOUD/61e246f4b34c4e1790d8b7651c0b40a8/6486beeb38114fdc94261ef2829d5b03.html)
- [SAP Private Edition/on-premise 2025 FPS02: Transportation Order API](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/02b1184a9de64014aa8cd07a71680d7c.html)
- [SAP Integration Suite: queue-based decoupling with Advanced Event Mesh](https://help.sap.com/docs/integration-suite/sap-integration-suite/decoupling-using-sap-integration-suite-advanced-event-mesh?version=CLOUD)

Source review: 11 December 2026. Confirm target-specific contracts before applying the proposed design.

[Market demand](/labs/solution-architecture-bytes/market-demand/) · [Task catalog](/labs/solution-architecture-bytes/tasks/) · [Patterns](/labs/solution-architecture-bytes/patterns/)

{% include solution-case-record.html %}
