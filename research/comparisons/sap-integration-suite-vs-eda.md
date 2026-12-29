---
layout: default
title: "SAP Integration Suite vs Event-Driven Architecture"
description: "Where SAP Integration Suite, Event Mesh and Kafka fit when applications exchange business events."
type: comparison
status: draft
date: 2026-06-07
updated: 2026-06-07
robots: noindex,follow
sitemap: false
evidence_level: preliminary
topics:
  - sap-integration-suite
  - event-driven-architecture
  - ipaas
  - kafka
source_count: 5
related_atlas:
  - /atlas/sap/sap-integration-suite/
  - /atlas/sap/sap-btp/
  - /atlas/sap/business-events/
related_research:
  - /research/watchlists/enterprise-integration-architecture/
  - /research/briefs/event-driven-integration-for-sap-landscapes/
next_actions:
  - Build decision matrix for specific integration scenarios
  - Define and test the actual delivery and recovery requirements
  - Compare costs using measured workloads and service plans
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/research/">Research</a></li><li aria-current="page">Integration Suite and event-driven architecture</li></ol></nav>
<article class="section note-detail atlas-page">
<header class="note-header"><p class="eyebrow">Research comparison · working draft</p><h1>SAP Integration Suite and event-driven architecture: what is the choice?</h1><p class="note-subtitle">Separate the architecture, broker, integration runtime and event contract before comparing products.</p></header>
<div class="note-body" markdown="1">

## Research question

How should an SAP team choose between Integration Suite capabilities and other technologies for an event-driven integration?

Keep the comparison at the level of one integration flow. A suite describes product scope, while an event-driven design describes how producers and consumers coordinate.

## Short answer

Event-driven architecture (EDA) is a way to organize communication around events; SAP Integration Suite is a collection of integration capabilities. They are not mutually exclusive. SAP describes both Event Mesh and Advanced Event Mesh as options for event-driven architectures, while Cloud Integration can mediate between applications. A design may combine these with another broker, but the choice depends on the workload, supported connections, operations and subscription.

## Compare the roles first

| Design decision | What to decide | Examples |
| --- | --- | --- |
| Architecture | Which business occurrence should other applications react to? | A delivery status change triggers tracking updates. |
| Event broker | How are messages routed, stored and delivered to consumers? | SAP Event Mesh capability, Advanced Event Mesh, Apache Kafka. |
| Mediation | Is mapping, protocol conversion or enrichment needed? | An integration flow can transform a message before a consumer receives it. |
| Event format | How are event context and data represented? | CloudEvents defines a common event data format. |
| API description | How will send and receive operations be documented? | An AsyncAPI document can describe message-driven interfaces. |

The last two are specifications, not broker services. Adopting them alone does not establish delivery guarantees, operational portability or compatibility with every SAP event.

## A practical decision sequence

1. **Confirm the source.** Identify the actual released SAP event or API, the deployment and version, the business object and when the source publishes. Do not assume that an event exists for every field change.
2. **Define consumers and recovery.** Record how each consumer detects duplicates, what ordering matters, how it recovers from an outage, and how the business owner reconciles the result.
3. **Choose the messaging capability.** SAP positions the Event Mesh capability for lower-volume scenarios and Advanced Event Mesh for distributed, higher-volume needs. This is product positioning, not a latency or cost benchmark. Kafka's retained log and consumer groups may be useful where independent consumers need history; retention and replay depend on configuration.
4. **Add mediation only where needed.** Mapping and protocol requirements may justify Cloud Integration. Check the supported adapters and actual connectivity path, rather than assuming every event route needs Cloud Connector.
5. **Measure a representative scenario.** Compare end-to-end delay, failure recovery, security, workload and total cost using the actual service plans and tenant limits. A broker's successful delivery does not prove that the target business transaction succeeded.

## Example: delivery updates

In this hypothetical design, a released delivery event is routed to tracking and analytics consumers. Tracking needs timely current status; analytics needs a history. The team tests separate consumer recovery and reconciliation, and verifies whether the source event contains enough information or whether an authorized follow-up API call is needed. A duplicate event must not produce a duplicate downstream business action. No benchmark or deployed customer system is implied.

## Evidence, limitations and conclusion

- [SAP: Event Mesh bridge and the two event offerings](https://help.sap.com/docs/integration-suite/sap-integration-suite/event-mesh-bridge)
- [SAP: Integration Suite capabilities](https://help.sap.com/docs/integration-suite/sap-integration-suite/integration-flow-extension-d3741720e29842e4bf547dcd66139f7f-774)
- [Apache Kafka: introduction](https://kafka.apache.org/intro)
- [CloudEvents specification](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md)
- [AsyncAPI specification](https://www.asyncapi.com/docs/reference/specification/v3.0.0)

This working draft was corrected against the linked documentation by an AI agent on 10 December 2026. It has not been tested on a live SAP landscape or independently reviewed. Product capabilities and licensing vary; verify them for the actual release, region and plan.

## Related reading

- [SAP Integration Suite guide](/atlas/sap/sap-integration-suite/)
- [Synchronous and asynchronous integration](/atlas/concepts/synchronous-vs-asynchronous-integration/)

</div>{% include atlas/author-block.html %}{% include atlas/disclaimer.html %}</article>
