---
layout: default
title: "Point-to-Point, Middleware and Event Bus: SAP Integration Choices"
description: "Compare direct connections, mediation and event brokers by timing, transformation, ownership and recovery in SAP integration designs."
tags: [concept, sap-integration, architecture, reliability, event-driven]
permalink: /atlas/concepts/point-to-point-vs-middleware-vs-event-bus/
parent: Concepts
robots: index,follow
sitemap: true
atlas_section: concepts
level: 2
status: reviewed
verified: true
review_method: agent_source_review
last_reviewed: 2026-12-13
last_modified_at: 2026-12-21
content_updated_at: 2026-12-21
search_intent: "When should an SAP integration use a direct connection, middleware or an event broker?"
related:
  - /atlas/concepts/synchronous-vs-asynchronous-integration/
  - /atlas/concepts/event-driven-architecture/
  - /atlas/concepts/integration-ownership-model/
  - /atlas/concepts/retry-and-error-handling/
  - /atlas/sap/sap-integration-suite/
  - /atlas/maps/event-driven-architecture-map/
---

<header class="note-header">
  <h1>Point-to-point, middleware and event bus: SAP integration choices</h1>
  <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
</header>

A direct connection, an integration flow and an event broker solve different parts of an integration problem. They are not mutually exclusive: a consumer can receive an event from a broker, pass it through middleware for mapping, and call a target API. Decide first what the business process needs, then choose which components have a useful job.

## Compare the responsibilities

| Approach | Where it can fit | Work that remains |
|---|---|---|
| **Direct connection** | A consumer calls a supported source or target interface without a separate mediation layer. | The parties still need a contract, authentication, change coordination, monitoring and recovery. |
| **Middleware or mediation** | A separate flow performs mapping, routing, protocol adaptation or orchestration. | Someone must own its logic, capacity, deployment and end-to-end incident handoffs. |
| **Event broker** | A producer publishes occurrences for interested consumers to process independently. | Agree the event meaning and delivery behavior; consumers still need safe duplicate handling and recovery. |

A direct interface is not automatically fragile, and a middleware platform is not automatically a single point of failure or a guarantee of governance. Likewise, publishing to a broker decouples some runtime interactions but does not eliminate semantic, security or operational dependencies. Availability and scale depend on the actual topology, service limits and operations.

## Decide the interaction before the product

1. **Does the caller need an answer now?** A synchronous request can fit a decision required before the caller continues. If work can finish later, an asynchronous contract may be appropriate; define how the final result is observed. See [synchronous and asynchronous integration](/atlas/concepts/synchronous-vs-asynchronous-integration/).
2. **What is being communicated?** A command requests an action; an event reports that something happened. A consumer that needs to change an order may need a supported transactional interface even if it learned about the order through an event.
3. **Is mediation useful?** Add a flow when it owns a real transformation, routing, partner or orchestration requirement. SAP describes adapters, mapping and routing as parts of a [Cloud Integration flow](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/elements-of-integration-flow). Those capabilities do not prove that every interface needs a flow.
4. **How is failure recovered?** Define timeouts, duplicate effects, ordering, retention and replay against the selected components. A successful broker publication does not prove the consumer's business action succeeded. See [retry policies](/atlas/concepts/retry-and-error-handling/) and [idempotency](/atlas/concepts/idempotency/).
5. **Who operates the path?** Name the producer, consumer, integration and platform decision owners, including on-call coverage and evidence for the final outcome. The [ownership working draft](/atlas/concepts/integration-ownership-model/) offers questions for that discussion and remains under review.

## A worked choice: order validation and later updates

In this hypothetical landscape, a sales application needs an immediate response before accepting an order. A direct supported API or a mediated synchronous call may satisfy that requirement; choose based on the required transformation, security, operational ownership and measured latency. An event reporting a later change cannot by itself supply the blocking decision.

After the order is accepted, fulfillment and analytics may need to react on different schedules. An event can notify them without making the original caller wait for both. One consumer may need a mapping flow, while another reads the event directly. Agree what the notification means, how a missed or duplicate message is handled, and how each consumer verifies its own result. If a consumer must retrieve current source state, that later read may return a newer version than the one that caused the event.

More consumers increase the coordination problem, but the number of logical contracts, physical connections and failure points depends on the actual design. A simple connection-count formula does not establish total cost or reliability.

## Compare the lifecycle cost, not just the connection count

Start by checking that each candidate can meet the same business deadline, access rules and recovery requirements. A synchronous query, a mediated flow and an event are different interactions: price alone cannot make them interchangeable. For a suitable non-blocking update, compare the cost of delivering the business outcome across the whole path, including consumers and support.

Suppose a fictional organisation needs three consuming applications to receive updates within an agreed window. For this illustration only, assume that a direct-interface design, a mediated design and a broker-based design can each meet the requirement. The figures are invented; they are not prices, benchmarks or client measurements. All amounts are in thousands of euros.

| Cost assumption | Direct interfaces | Mediation | Broker-based |
|---|---:|---:|---:|
| Initial design, implementation and onboarding | 45 | 70 | 95 |
| Annual platform and connectivity allocation | 3 | 15 | 23 |
| Annual monitoring, support and recovery | 20 | 13 | 10 |
| Annual contract changes and consumer coordination | 12 | 8 | 5 |
| **Three-year total** | **150** | **178** | **209** |

The calculation is initial cost plus three years of the annual rows. Under these assumptions, the direct approach is cheapest, even though its annual support and coordination work is higher. If direct-interface coordination costs rise by an additional €20,000 each year, its three-year total becomes €210,000; the broker illustration remains €209,000 only if its costs and the requirement remain unchanged. A new consumer may change both designs, so this sensitivity is a question to test, not a forecast.

Before funding a choice:

- **Check the shared costs.** Distinguish incremental platform charges from allocated costs that the organisation will pay anyway. Include integration development, consumer changes, observability, support and recovery on comparable terms.
- **Price the scenario.** Estimate volumes, peak demand, retention, data transfer and the number and timing of consumer changes. Use actual contracts and service limits; the figures above are not vendor quotes.
- **Test the constraints.** Validate delivery timing, availability, security, data handling, duplicate effects and recovery ownership before comparing eligible options. The table excludes outage consequences and does not prove equivalent reliability.
- **Revisit the choice.** Record assumptions, uncertainty and the date for review. The three-year illustration excludes financing, tax and price changes; include them if they matter to the decision.

[AWS guidance on component cost](https://docs.aws.amazon.com/wellarchitected/latest/framework/cost05.html) includes licensing, operational effort and data transfer in total cost of ownership. [Microsoft's discussion of interservice communication](https://learn.microsoft.com/azure/architecture/microservices/design/interservice-communication) notes that asynchronous messaging has benefits and also infrastructure costs. These vendor sources support the questions, not the illustrative amounts or a product recommendation.

## SAP components in context

[SAP Event Mesh](https://help.sap.com/docs/SAP_EM/bf82e6b26456494cbdd197057c09979f/df532e8735eb4322b00bfc7e42f84e8d.html) supports asynchronous event communication. [SAP Cloud Integration](https://help.sap.com/docs/integration-suite/sap-integration-suite/ci) supports message-based integration flows across cloud and on-premise landscapes. For supported SAP BTP-to-on-premise scenarios, [Cloud Connector](https://help.sap.com/docs/connectivity/sap-btp-connectivity-cf/cloud-connector-faq) provides a controlled connectivity path; it is not itself an event broker or a substitute for the application contract.

Check the exact service, adapter, release, network path and entitlement before selecting a design. A broker is not automatically an event store or an audit trail, and a retained message is not proof of a compliant audit record.

## Related guides

- [Integration pattern decision matrix](/atlas/concepts/integration-pattern-decision-matrix/) — compare business needs and recovery evidence.
- [Integration cutover study](/labs/solution-architecture-bytes/integration-cutover/) — rehearse a transition with one authorised writer and a rollback.

- [Event-driven architecture](/atlas/concepts/event-driven-architecture/) — explore contracts and consistency trade-offs.
- [Event architecture map](/atlas/maps/event-driven-architecture-map/) — locate publication and consumer boundaries.
- [Integration monitoring map](/atlas/maps/integration-monitoring-reliability-map/) — connect technical evidence to business outcome.
- [SAP Integration Suite](/atlas/sap/sap-integration-suite/) — capabilities and operational scope.

## Sources and review limits

An AI agent reviewed the original architecture comparison against the linked SAP documentation on 12 December 2026. The cost illustration and linked AWS and Microsoft guidance were added and checked by an AI agent on 21 December 2026. The order example is hypothetical; no interface, broker, latency or production topology was tested. Batch triage did not include search-query data. Product capabilities and delivery guarantees depend on the selected release, service and configuration.

{% include atlas/author-block.html %}
