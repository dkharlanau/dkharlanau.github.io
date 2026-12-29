---
layout: default
title: "SAP Integration Architecture Map"
description: "Navigate SAP integration decisions from business outcome through contracts, connectivity, processing and operational recovery."
tags: [landscape-map, sap-btp, sap-s4hana, sap-integration, architecture, reliability]
permalink: /atlas/maps/integration-architecture-map/
nav_order: 10
parent: Maps
robots: index,follow
sitemap: true
atlas_section: maps
level: 2
status: reviewed
verified: true
review_method: agent_source_review
last_reviewed: 2026-12-13
last_modified_at: 2026-12-13
content_updated_at: 2026-12-13
search_intent: "How do SAP integration patterns, contracts, connectivity and operations fit together?"
related:
  - /atlas/concepts/sap-integration-architecture/
  - /atlas/concepts/integration-pattern-decision-matrix/
  - /atlas/concepts/synchronous-vs-asynchronous-integration/
  - /atlas/concepts/point-to-point-vs-middleware-vs-event-bus/
  - /atlas/concepts/api-contracts/
  - /atlas/concepts/event-contracts/
  - /atlas/concepts/integration-ownership-model/
  - /atlas/maps/event-driven-architecture-map/
  - /atlas/maps/integration-monitoring-reliability-map/
  - /atlas/sap/sap-integration-suite/
  - /atlas/sap/business-events/
  - /atlas/sap/soap/
---

# SAP integration architecture map

Use this map to move from a business need to an integration design, then follow the evidence when it fails. A protocol, platform or broker is only one part of the path. The parties still need a shared contract, a supported connection, an owner and a way to verify the business outcome.

**Business action → interaction and contract → connection and processing → receiver → business result**

The path may contain a direct call, a mediation flow, a broker, a file transfer or a combination. [SAP integration architecture](/atlas/concepts/sap-integration-architecture/) explains the decisions to record for one flow.

## Choose the next question

| Question | Why it matters | Where to go |
|---|---|---|
| Does the caller need a decision now, or can work finish later? | Timing determines what an acknowledgement must mean. | [Synchronous versus asynchronous integration](/atlas/concepts/synchronous-vs-asynchronous-integration/) |
| Is the need a business operation, notification or data-access path? | A notification does not automatically perform an operation or provide a full dataset. | [Integration pattern decision matrix](/atlas/concepts/integration-pattern-decision-matrix/) |
| Is mediation, routing or a broker needed? | These are composable responsibilities, not competing labels for every design. | [Direct connections, middleware and event buses](/atlas/concepts/point-to-point-vs-middleware-vs-event-bus/) |
| What can each party rely on? | A field, event or version needs agreed meaning and change rules. | [API contracts](/atlas/concepts/api-contracts/) and [event contracts](/atlas/concepts/event-contracts/) |
| Who owns a change or an incident? | The alert recipient may not own the source, platform or receiver. | [Integration ownership working draft](/atlas/concepts/integration-ownership-model/) |
| Which boundary failed? | A transport status does not prove the final business state. | [Integration monitoring and reliability map](/atlas/maps/integration-monitoring-reliability-map/) |

## Follow an example in both directions

In this hypothetical process, a sales application sends a create-order request to an SAP system. The design specifies the supported operation, required authorization, timeout and how the caller will reconcile an uncertain result. After an order exists, an event can notify fulfillment; a consumer may retrieve additional current data through a separate supported interface.

For an incident, start with the business reference and follow the actual request and event path to the receiving record. For a change, work backwards from known consumers to the contract, producer and responsible team. Neither a green middleware log nor an empty consumer list proves the entire process is complete or unaffected. The [event architecture map](/atlas/maps/event-driven-architecture-map/) traces the event-specific boundaries.

## Place SAP capabilities without assuming a topology

SAP's [integration methodology](https://help.sap.com/docs/integration-suite/sap-integration-suite/sap-integration-solution-advisory-methodology) starts with integration domains and use-case requirements before mapping them to technologies. SAP Cloud Integration can provide processing such as mapping and routing; SAP Event Mesh supports asynchronous event communication; Cloud Connector can provide a controlled path for supported SAP BTP-to-on-premise calls. These capabilities do not establish that every flow requires all three.

Check product edition, release, service plan, available interface and security prerequisites for the actual landscape. For a SOAP-specific contract and fault path, see [SOAP in SAP integrations (working draft)](/atlas/sap/soap/); for an event source, see [SAP business events](/atlas/sap/business-events/). The [Integration Suite guide](/atlas/sap/sap-integration-suite/) provides platform context.

For a related decision, use the [integration pattern matrix](/atlas/concepts/integration-pattern-decision-matrix/) to compare delivery expectations.

## Sources and review limits

- SAP Help — [Integration Solution Advisory Methodology](https://help.sap.com/docs/integration-suite/sap-integration-suite/sap-integration-solution-advisory-methodology).
- SAP Help — [Elements of an Integration Flow](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/elements-of-integration-flow).
- SAP Help — [What Is SAP Event Mesh?](https://help.sap.com/docs/SAP_EM/bf82e6b26456494cbdd197057c09979f/df532e8735eb4322b00bfc7e42f84e8d.html).
- SAP Help — [Cloud Connector FAQ](https://help.sap.com/docs/connectivity/sap-btp-connectivity-cf/cloud-connector-faq).

An AI agent reviewed this map against these sources on 12 December 2026. The order example is hypothetical; no interface, tenant or operational path was tested. Batch triage supplied no search-query data. The linked guides should be used with product- and release-specific documentation.
