---
layout: default
title: "SAP Integration Monitoring and Reliability Map"
description: "Follow SAP integration evidence from a source change through message processing and the receiver, then choose safe recovery and ownership."
tags: [landscape-map, sap-integration, diagnostics, reliability, operations]
permalink: /atlas/maps/integration-monitoring-reliability-map/
nav_order: 14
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
search_intent: "How do I trace an SAP integration failure and choose a safe recovery path?"
related:
  - /atlas/concepts/idempotency/
  - /atlas/concepts/retry-and-error-handling/
  - /atlas/concepts/dead-letter-queue/
  - /atlas/concepts/integration-ownership-model/
  - /atlas/sap/sap-integration-suite/
  - /atlas/sap/business-events/
  - /atlas/diagnostics/sap-integration-error-handling-diagnostics/
  - /atlas/diagnostics/sap-alerting-diagnostics/
---

# SAP integration monitoring and reliability map

Use this map to locate the first **unproven boundary** in an integration, not to infer the final business result from one green or red status. Start with a business reference and time window, then connect the source record, processing evidence and receiver outcome using identifiers available in the actual landscape.

**Source business change → publication or request → integration processing → broker or transport → receiver processing → persisted business outcome**

Some integrations have a different order or omit a broker. Draw the actual path first, identify who owns each boundary, and record which evidence is available and how long it is retained. The [integration ownership working draft](/atlas/concepts/integration-ownership-model/) explores how to define the handoffs; it remains under review.

## Read signals in context

| What is observed | What it supports | What to investigate next |
|---|---|---|
| The source business record changed | The source transaction reached that state. | Whether the relevant interface or event was generated and made available. |
| The middleware shows a failed or retrying message | Processing encountered a reported issue or retry state. | The failed step, retry history, configured log level and receiver evidence. |
| A queue grows or a dead-message queue contains items | Work is waiting or has been isolated under that service's rules. | Message age, consumer health, cause and whether any side effect already occurred. |
| Transport or flow processing completed | The observed technical path reached its documented success state. | Whether the receiver accepted and persisted the intended business result. |
| The receiver shows the expected object | The business state exists at the checked boundary. | Whether it is complete, correct and linked to the original request. |

A queue count alone does not show which business deadline is threatened; a completed flow does not establish every downstream validation. The [incident diagnostic](/atlas/diagnostics/sap-integration-error-handling-diagnostics/) goes deeper into collecting evidence for one failed flow.

## Treat log status as evidence with limits

SAP Cloud Integration's [message processing log](https://help.sap.com/docs/integration-suite/sap-integration-suite/b32f8cda16034a8390ccaea98f8f68b1.html) can show processing runs and errors. Its [message-status documentation](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/message-status) defines statuses for that runtime; do not apply those definitions to every SAP monitor.

Log configuration also changes what can be seen. SAP documents that at the `Error` log level a final successful retry may not be recorded, so an overall log can remain in a retry or failed state even after successful delivery. Check the applicable [log-level behavior](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/setting-log-levels), retention and receiver record before concluding that another attempt is required. Trace data can contain sensitive content; follow the interface's access and logging rules.

## Choose recovery only after checking the effect

For a hypothetical order timeout, find the source reference and processing run, then ask the receiver owner whether an order was created or is still being processed. If the outcome is uncertain, use the interface's agreed idempotency and reconciliation method before another write. A dead-message queue isolates certain failed messages under its configured rules; it does not make replay safe on its own.

- [Retry policies](/atlas/concepts/retry-and-error-handling/) — choose where retries belong and how to bound them.
- [Idempotency](/atlas/concepts/idempotency/) — understand duplicate-effect protection.
- [Dead-message queues](/atlas/concepts/dead-letter-queue/) — distinguish SAP Event Mesh and Cloud Integration JMS behavior.
- [Alerting diagnostics](/atlas/diagnostics/sap-alerting-diagnostics/) — investigate a missing alert or notification.
- [Event-driven architecture map](/atlas/maps/event-driven-architecture-map/) — trace publication, delivery and consumption.

After recovery, verify the intended business state and record the correlation evidence. Assign any permanent fix to the team that can change the relevant contract, mapping, receiver or platform setting; the team receiving the alert need not own every part.

Before a replay, continue with [idempotency](/atlas/concepts/idempotency/) to decide how the receiver can recognize a repeated request.

## Sources and review limits

An AI agent reviewed this map against the linked SAP documentation on 12 December 2026. The timeout scenario is hypothetical; no tenant, message or business transaction was tested. Product behavior, logging, retention, authorization and recovery options depend on the service and configuration. Batch triage did not include search-query data.
