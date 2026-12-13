---
layout: default
title: "Event Contracts for SAP Integrations: Payloads, Versions and Consumers"
description: "Define an event contract for SAP integrations: event meaning, payload, delivery assumptions, version changes and consumer recovery."
tags: [concept, sap-integration, event-driven, contracts]
permalink: /atlas/concepts/event-contracts/
parent: Concepts
robots: index,follow
sitemap: true
status: reviewed
verified: true
review_method: agent_source_review
last_reviewed: 2026-12-10
last_modified_at: 2026-12-10
content_updated_at: 2026-12-10
search_intent: "What should an event contract define for an SAP integration?"
atlas_section: concepts
domain: Integration
subdomain: Event-driven integration
concept_type: design guide
sap_area: Business events
business_process: Cross-system integration
level: 2
expert_context:
  enabled: false
related:
  - /atlas/sap/sap-integration-suite/
  - /atlas/concepts/synchronous-vs-asynchronous-integration/
  - /atlas/concepts/idempotency/
source_links:
  - title: "SAP Business Events on SAP Business Accelerator Hub"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/8cbf952e55364254be2da77aa1342aa5.html
  - title: "CloudEvents specification 1.0.2"
    url: https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md
  - title: "AsyncAPI specification 3.0"
    url: https://github.com/asyncapi/spec/blob/v3.0.0/spec/asyncapi.md
  - title: "Confluent Schema Registry: Schema Evolution"
    url: https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html
---

# Event contracts for SAP integrations: payloads, versions and consumers

An event contract is the agreement that lets a consumer interpret a notification and decide what it can safely do next. A schema is part of the agreement, but a valid payload alone does not explain the business occurrence, delivery behavior or recovery process.

For example, a notification that a delivery changed does not necessarily contain the complete delivery, guarantee that notifications arrive in order, or prove that a warehouse has processed the change. The producer and consumers need to agree on those boundaries before implementation.

## What to record in the contract

1. **Business meaning.** Name the occurrence and the conditions under which it is emitted. Is it a fact that a delivery was created, a signal that some data changed, or a request for another system to perform work? Define the source of truth.
2. **Identity and scope.** Define the event identity, source, business-object reference and tenant or organizational scope. State whether an identity remains stable on redelivery and how a consumer distinguishes a retry from a distinct occurrence.
3. **Payload and access.** Describe required and optional fields, types, units and sensitive-data restrictions. State whether the event includes the data needed for action or whether the consumer must call a separately authorized API.
4. **Delivery and recovery.** Document the actual transport and subscription, duplicate and ordering assumptions, retention, consumer acknowledgement and recovery responsibilities. A message accepted by a broker is not evidence that a target business operation succeeded.
5. **Change and ownership.** Name the owner, versioning policy, compatibility expectations, notification channel and retirement process. Record how consumers learn about a breaking change and who approves exceptions.

These are design questions, not features automatically supplied by an event broker. A single producer and consumer still benefit from a written agreement; the level of formality should fit the risk.

## CloudEvents, AsyncAPI and the broker have different roles

[CloudEvents 1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md) defines a common way to describe event data and context. [AsyncAPI](https://github.com/asyncapi/spec/blob/v3.0.0/spec/asyncapi.md) can describe message-driven application operations and channels in a machine-readable document. Neither specification provides a broker or enforces business correctness by itself.

SAP's [S/4HANA on-premise business-event documentation](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/8cbf952e55364254be2da77aa1342aa5.html) describes CloudEvents 1.0 in the documented scenario and says catalog events have payload schemas. Check the actual event catalog, SAP product, edition and release before assuming a particular event, field or format exists. Other integration events can use different contracts.

## Example: a changed delivery

Suppose a producer sends a hypothetical `delivery.changed` notification to a tracking consumer. The contract says which source and delivery reference identify the object, which fields are present, whether the message is a change notification or a full snapshot, and which authorized API supplies further details. The tracking team records how it detects a duplicate and how it reconciles state after an outage.

If a new optional field appears, the payload may remain readable for a tolerant consumer, but that does not prove the consumer's business logic is correct. Test the actual writer and reader versions, validation rules and behavior. Conversely, a changed meaning or a new required field can break a consumer even if a format checker accepts part of the payload.

## Plan changes and recovery together

Before publishing a new version, inventory active consumers, check compatibility against the supported history, run contract tests and agree a migration window. [Confluent's Schema Registry documentation](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html) distinguishes backward, forward and full compatibility; the result depends on the schema format and configured policy. A registry is useful for structural checks, but it cannot establish that a field still has the same business meaning.

For a failed consumer, identify the event, source and version; check the consumer error and whether a side effect already occurred; then use the documented replay or recovery path. Keep payloads and logs within the data-access rules for the landscape. For request identity and duplicate effects, see [idempotency in SAP integrations](/atlas/concepts/idempotency/).

## Related guides

- [Event catalogs](/atlas/concepts/event-catalog/) — find contract owners, lifecycle information and discovery limits.

- [SAP Integration Suite](/atlas/sap/sap-integration-suite/) — understand the available integration capabilities.
- [Synchronous and asynchronous integration](/atlas/concepts/synchronous-vs-asynchronous-integration/) — distinguish a response from an eventual outcome.
- [Integration error handling diagnostics](/atlas/diagnostics/sap-integration-error-handling-diagnostics/) — collect evidence before a retry.

## Sources and review limitations

- [SAP Business Events on SAP Business Accelerator Hub](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/8cbf952e55364254be2da77aa1342aa5.html)
- [CloudEvents specification 1.0.2](https://github.com/cloudevents/spec/blob/v1.0.2/cloudevents/spec.md)
- [AsyncAPI specification 3.0](https://github.com/asyncapi/spec/blob/v3.0.0/spec/asyncapi.md)
- [Confluent: Schema Evolution](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html)

An AI agent reviewed the guide against the linked sources on 10 December 2026. The delivery example is hypothetical; no SAP event channel, consumer or schema registry was tested. Verify release-specific contracts and delivery behavior in the actual landscape.

{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
