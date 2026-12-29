---
layout: default
title: "Dead Letter Queue Handling in SAP Messaging"
description: "Compare SAP Event Mesh dead-message queues with Cloud Integration JMS dead-letter handling, including retry limits and safe recovery."
tags:
  - concept
  - sap-sd
  - ai-operations
  - integration
  - data-architecture
permalink: /atlas/concepts/dead-letter-queue/
parent: Concepts
robots: index,follow
sitemap: true
atlas_section: concepts
level: 2
status: reviewed
verified: true
review_method: agent_source_review
last_reviewed: 2026-12-13
last_modified_at: 2026-12-29
content_updated_at: 2026-12-29
search_intent: "How do SAP Event Mesh dead message queues differ from Cloud Integration JMS dead-letter handling?"
related:
  - /atlas/maps/integration-monitoring-reliability-map/
  - /atlas/concepts/idempotency/
  - /atlas/concepts/retry-and-error-handling/
  - /atlas/concepts/event-driven-architecture/
  - /atlas/concepts/sap-event-driven-architecture/
  - /atlas/sap/sap-integration-suite/
  - /atlas/sap/business-events/
study_example:
  comparison: true
  anchor: replay-decision
  name: Should a failed message go back on the queue?
  description: Imagine an order message with a unit code the receiver cannot map. Sending it again repeats the rejection.
    A dead-letter queue keeps the message available for investigation while other orders move. Before replay, check the mapping
    and whether the receiver already created an order.
  citation: https://help.sap.com/docs/integration-suite/sap-integration-suite/create-queue
  reference: Create a Queue in SAP Event Mesh
  prompt: What did the receiver record?
  mode: trace
  stages: Queue|Mapping|Order
  cases:
  - label: Unknown unit
    at: 1
    finding: The mapping still rejects this unit.
    summary: Why wait before replaying?
    detail: Capture the original code and the rejected line. Test the corrected translation against that line. Releasing the
      entire queue could mix unrelated failures into the same repair.
  - label: Order found
    at: 2
    finding: An order already exists for the business key.
    summary: What needs repair now?
    detail: Compare its items and quantities with the request. If they match, reconcile the acknowledgement instead of issuing
      another create. A matching key alone cannot establish that the order is complete.
  related_example: /atlas/concepts/idempotency/#request-intent
  related_label: Check whether a repeated request is safe
---

# Dead Letter Queue

> **Scope**: Dead-letter and dead-message queue patterns for SAP messaging integrations.

A dead-letter queue is a holding area for messages that the normal consumer path cannot process safely. The exact name and trigger vary by broker. The SAP Event Mesh queue documentation cited below uses the term **dead message queue**; other platforms commonly use **dead-letter queue (DLQ)**. Availability and behavior depend on the selected service and configuration.

The important idea is not the label. Isolating a message can stop repeated attempts from consuming capacity, but it does not automatically preserve business ordering or guarantee that other traffic continues. Those effects depend on the queue and consumer design.

## Retry and dead-letter handling solve different problems

A retry is appropriate when failure may be temporary: a receiver is unavailable, a network call times out, or a dependent service is overloaded. A dead-message queue is for the point where the broker or integration design decides that normal redelivery should stop.

That boundary must be explicit. If every error is retried forever, one bad message can waste capacity or repeatedly block ordered processing. If messages are moved aside too quickly, temporary outages become manual incidents.

There is no useful universal rule such as “retry three times.” The right policy depends on business urgency, expected outage duration, message ordering, idempotency, and the broker's own delivery semantics.

{% include study-comparison.html %}

## SAP Event Mesh

In the documented Event Mesh queue configuration, a queue can be configured with a **Max Redelivery Count** and a **Dead Message Queue**. Unacknowledged messages that reach the configured redelivery limit or queue time-to-live can be moved to the configured dead message queue. SAP documents that a redelivery count of zero has a special meaning: attempts continue until the message reaches the queue's time-to-live. Without a configured dead message queue, expired or exhausted messages can be purged. Verify the settings and available capacity in the actual service before relying on recovery.

This is a broker-level mechanism. It does not repair the message and it does not tell us why processing failed. Operations still need the original message, delivery information, correlation identifiers where available, and the consumer-side error that caused the rejection or missing acknowledgement.

A practical support sequence is therefore:

1. identify whether the failure is transient or deterministic;
2. inspect the consumer error and message content without changing production data;
3. fix the consumer, configuration, authorization, or payload problem;
4. confirm that replay is safe, especially if the consumer may already have produced a side effect;
5. redeliver or recreate the message using the mechanism supported by the broker and application.

The idempotency check in step four is critical. A message can look “failed” from the broker's point of view even when a downstream system completed part of the work before the acknowledgement was lost.

## Cloud Integration JMS is a different case

SAP Cloud Integration also has a setting named **Dead-Letter Queue** in the JMS sender adapter, but it should not be treated as a general-purpose business-error DLQ. SAP documents that, for a non-exclusive JMS sender, this option marks a message as blocked after an out-of-memory failure and two further failed retries. It is a worker-node protection mechanism, not a general business-error queue. SAP explicitly notes that this mechanism does not handle normal integration errors in the same way.

For ordinary temporary processing failures, the JMS retry pattern keeps the message in queue storage and retries it according to the configured interval, exponential backoff, and maximum retry interval. This is why we need to distinguish the Event Mesh dead-message-queue pattern from Cloud Integration's special JMS dead-letter setting even though the names sound similar.

## What good operations look like

A DLQ is useful only if somebody owns it. We want monitoring for message count and age, enough retained context to diagnose the failure, and a documented decision for replay versus discard. The queue should not become a second backlog that everyone assumes another team is watching.

For a production integration, ownership normally sits with the team responsible for the consuming process, while the messaging platform team maintains broker configuration and observability. The producer still owns payload correctness and contract changes. These boundaries are more useful than a generic “integration team owns everything” model.

A growing DLQ is a symptom, not a KPI to optimize in isolation. We check what changed before the growth started: a deployment, schema change, authorization change, receiver outage, or new payload pattern. The goal is to remove the cause, then recover messages safely.

## Related Atlas pages

- [Retry and Error Handling](/atlas/concepts/retry-and-error-handling/)
- [Idempotency](/atlas/concepts/idempotency/)
- [SAP Integration Error Handling Diagnostics](/atlas/diagnostics/sap-integration-error-handling-diagnostics/)
- [Event-Driven Architecture Map](/atlas/maps/event-driven-architecture-map/)
- [Event-Driven Architecture](/atlas/concepts/event-driven-architecture/)
- [Integration Monitoring and Reliability Map](/atlas/maps/integration-monitoring-reliability-map/)

## Source references

- SAP Help Portal — [Create a Queue in SAP Event Mesh](https://help.sap.com/docs/integration-suite/sap-integration-suite/create-queue)
- SAP Help Portal — [Queues and Queue Subscriptions](https://help.sap.com/docs/integration-suite/sap-integration-suite/queues-and-queue-subscriptions)
- SAP Help Portal — [Apply the Retry Pattern with JMS Queue](https://help.sap.com/docs/integration-suite/sap-integration-suite/apply-retry-pattern-with-jms-queue)
- SAP Help Portal — [Configure the JMS Sender Adapter](https://help.sap.com/docs/integration-suite/sap-integration-suite/configure-jms-sender-adapter)

## Verification limitations

Dead-letter behavior depends on the broker, adapter, retry configuration, acknowledgement model, and product edition. This page deliberately avoids assuming that SAP Event Mesh, Advanced Event Mesh, Cloud Integration JMS, and third-party brokers implement one identical DLQ mechanism.
