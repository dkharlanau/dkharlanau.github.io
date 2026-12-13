---
layout: default
title: "SAP Integration Architecture: A Practical Design Framework"
description: "Design SAP integration around business outcomes, supported interfaces, connectivity, recovery and ownership across cloud and on-premise systems."
tags: [concept, sap-btp, sap-s4hana, sap-integration, architecture, reliability]
permalink: /atlas/concepts/sap-integration-architecture/
parent: Concepts
robots: index,follow
sitemap: true
atlas_section: concepts
level: 2
status: reviewed
verified: true
review_method: agent_source_review
last_reviewed: 2026-12-13
last_modified_at: 2026-12-13
content_updated_at: 2026-12-13
search_intent: "How do I design and operate integration between SAP and other systems?"
related:
  - /atlas/concepts/integration-pattern-decision-matrix/
  - /atlas/concepts/point-to-point-vs-middleware-vs-event-bus/
  - /atlas/concepts/api-contracts/
  - /atlas/concepts/event-contracts/
  - /atlas/concepts/integration-ownership-model/
  - /atlas/maps/integration-monitoring-reliability-map/
  - /atlas/sap/sap-integration-suite/
---

# SAP integration architecture: a practical design framework

SAP integration architecture describes how a business process crosses system boundaries and how those boundaries are secured, operated and changed. It applies to a direct call between two systems as much as to a landscape with middleware and event brokers. The architecture decision is not simply which product to buy: it is what each participant promises and what happens when part of the process fails.

SAP's [Integration Solution Advisory Methodology](https://help.sap.com/docs/sap-btp-guidance-framework/integration-architecture-guide/sap-integration-solution-advisory-methodology) separates integration requirements and use-case patterns from technology selection, and includes governance and organization. The framework below is an independent practical guide for documenting one flow.

## Start with the business boundary

Describe the initiating business action, authoritative source, intended receiver outcome and deadline. Identify whether the caller needs a decision before continuing or whether another system may react later. A sales order accepted in one system, for example, is not automatically an order created in a fulfillment system.

Then check the supported interface for the **actual** SAP product, edition and release. A familiar object name does not prove that an API, event, IDoc or field is released or available in a particular tenant. Check its version, authorization and communication prerequisites in the applicable documentation and catalog.

## Record six decisions for each flow

| Boundary | Decision to record | Evidence or question |
|---|---|---|
| **Business outcome** | Which system owns each state, and when must it be correct? | A process owner, business reference and deadline. |
| **Interaction and contract** | Is this a request, document exchange, event notification or data-access requirement? | Supported interface, schema, meaning, version and compatibility rules. |
| **Connectivity and security** | How do the participants reach and authenticate one another? | Network path, trust configuration, authorization and credential owner. |
| **Mediation** | Is mapping, routing or orchestration needed between the parties? | Defined logic, deployment owner and its operational dependencies. |
| **Reliability** | What happens on timeout, duplication, delay or partial success? | Retry owner, idempotency or reconciliation approach and recovery decision. |
| **Operations and change** | Who monitors, responds, approves changes and verifies the outcome? | Correlation identifiers, support hours, escalation and a tested handoff. |

Use the [integration decision matrix](/atlas/concepts/integration-pattern-decision-matrix/) to compare interaction candidates and the [topology guide](/atlas/concepts/point-to-point-vs-middleware-vs-event-bus/) to decide where direct connections, flows and brokers belong. These decisions can be combined; one interface can use an event broker and a mediation flow.

## Place SAP capabilities in the actual path

[SAP Cloud Integration](https://help.sap.com/docs/integration-suite/sap-integration-suite/ci) supports message-based flows across cloud and on-premise landscapes. SAP documents mapping and routing as possible [integration-flow steps](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/elements-of-integration-flow). [SAP Event Mesh](https://help.sap.com/docs/SAP_EM/bf82e6b26456494cbdd197057c09979f/df532e8735eb4322b00bfc7e42f84e8d.html) supports asynchronous event communication; the chosen service and configuration determine its delivery behavior.

For supported SAP BTP-to-on-premise paths, [Cloud Connector](https://help.sap.com/docs/connectivity/sap-btp-connectivity-cf/cloud-connector-faq) acts as a reverse-invoke connectivity component. An outage affects flows that depend on that connector and its configured path, not necessarily every hybrid integration in the organization. Network connectivity alone does not establish application authorization or business success.

Do not assume one authentication mechanism, SAP service or protocol is the default for every landscape. Check the target's supported security configuration, the identity to be propagated, the trust boundary and the organization's operating requirements.

## Example: an order crossing a system boundary

In this hypothetical flow, an order application asks an SAP system to create an order, then a warehouse system needs to act on the result. The design must specify which response confirms creation, how the request is correlated with the SAP document, and what happens if the response is lost after a commit. If an event later notifies the warehouse, define its meaning, how the warehouse obtains any missing current data, and how it handles duplicate or delayed delivery.

A middleware flow may translate or route the message when that work is needed; it does not remove the need to verify the target order. Before replaying an uncertain create, use the agreed [idempotency](/atlas/concepts/idempotency/) and [retry policy](/atlas/concepts/retry-and-error-handling/) approach. The [monitoring map](/atlas/maps/integration-monitoring-reliability-map/) traces evidence from source to business outcome.

## Make the design reviewable

A short integration record should name the business owner, producer and consumers; interaction and contract version; network and security path; failure and recovery behavior; monitoring and support contacts; and how an incompatible change is approved. Test the path with a normal case, an invalid message, an unavailable dependency and an uncertain outcome where appropriate. Record what the test did and did not prove.

A useful architecture can be simple. A direct supported interface with clear ownership and recovery may be sufficient; a more complex flow is justified when its additional capabilities address an identified requirement. The [ownership working draft](/atlas/concepts/integration-ownership-model/) helps make those responsibilities explicit.

For a navigation view of these decisions, see the [integration architecture map](/atlas/maps/integration-architecture-map/).

## Sources and review limits

An AI agent reviewed this guide against the linked SAP documentation on 12 December 2026. The order scenario is hypothetical; no SAP tenant, security configuration, interface or recovery test was run. Capabilities, interfaces, service plans and authorization requirements vary by product and release. Batch triage supplied no search-query data.
