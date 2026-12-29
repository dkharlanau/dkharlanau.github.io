---
layout: default
title: Synchronous vs asynchronous integration
description: Choose synchronous or asynchronous integration using the needed response, delivery guarantees, duplicate
  handling and recovery requirements.
tags:
- concept
- sap-sd
- sap-mm
- sap-master-data
- sap-wm
- sap-s4hana
- sap-integration
permalink: /atlas/concepts/synchronous-vs-asynchronous-integration/
parent: Concepts
robots: index,follow
sitemap: true
verified: true
search_intent: When should I use synchronous or asynchronous integration, and what does a response or queue acknowledgement
  prove?
atlas_section: concepts
domain: SAP integration
subdomain: Integration architecture
concept_type: decision guide
sap_area: Integration
business_process: Cross-system integration
status: reviewed
level: 2
review_method: agent_source_review
expert_context:
  enabled: false
last_reviewed: '2026-12-10'
last_modified_at: 2026-12-29
content_updated_at: 2026-12-29
source_links:
- title: HTTP 202 Accepted
  url: https://datatracker.ietf.org/doc/html/rfc9110#section-15.3.3
- title: OData 4.01 protocol
  url: https://docs.oasis-open.org/odata/odata/v4.01/odata-v4.01-part1-protocol.html
- title: Amazon SQS standard queues
  url: https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html
- title: SAP Cloud Integration retry pattern
  url: https://help.sap.com/docs/cloud-integration/sap-cloud-integration/apply-retry-pattern
study_example:
  comparison: true
  anchor: accepted-import
  name: What does HTTP 202 prove about an import?
  description: A client submits two lines and receives HTTP 202 Accepted. The service has accepted the request for processing.
    In this example the later result shows that line one posted and line two failed. A single successful submission can therefore
    leave a partially completed import.
  citation: https://datatracker.ietf.org/doc/html/rfc9110#section-15.3.3
  reference: HTTP 202 Accepted
  prompt: What can the client see?
  mode: trace
  stages: Submit|Accept|Result
  cases:
  - label: 202 only
    at: 1
    finding: The final line results are still unknown.
    summary: What should the client keep?
    detail: Save the request reference and use the status mechanism agreed with the service. An HTTP response code cannot
      tell you which line will fail later.
  - label: Line results
    at: 2
    finding: One posted line needs protection from a second create.
    summary: Can I submit both lines again?
    detail: First match the posted item to its reference. Correct the rejected line and check whether the contract supports
      a line-level retry or requires reconciliation of the whole import.
  related_example: /blog/why-green-interfaces-still-produce-broken-business-processes/#green-order-gap
  related_label: Trace an accepted order to its warehouse outcome
---

# Synchronous vs asynchronous integration

Choose based on the decision the caller needs and how the systems will handle uncertainty. A synchronous call keeps the request open for a response. An asynchronous design can accept work and report its business result later. Neither choice alone guarantees delivery, ordering, speed or a safe retry.

## Start with the required answer

If a user needs to know whether a reservation was actually made before continuing, the interface must provide a result the user can act on. A synchronous request may be appropriate when the receiver can respond within the agreed time. The design must still handle a timeout after the receiver has committed the reservation. A lost response does not undo the transaction.

If the user can submit an import and return later for the outcome, the service can acknowledge receipt and process the work separately. The application then needs a way to find the final state, show failures and notify or allow the user to check again. Acceptance is not completion. HTTP 202 explicitly indicates that processing has not completed and may ultimately not be performed.

## What changes operationally

- **What does the caller see?** A synchronous caller receives a response, an error or a timeout while waiting. With deferred processing, the caller receives an acceptance or submission response, then needs a later status or result.
- **What if the receiver is slow?** A synchronous caller may wait or time out, leaving the outcome uncertain. Deferred work may accumulate, so age and throughput matter as well as the number of waiting messages.
- **What must be checked before repeating?** For a synchronous call, check whether the receiver already applied the operation and whether it is safe to repeat. For deferred work, check whether a worker is still processing, how duplicates are recognized and whether dependent messages must stay in order.
- **What does success mean?** Interpret a synchronous response using its interface contract. With deferred work, verify the submission and the eventual business outcome separately.

A queue can absorb a temporary difference between arrival and processing rates, but it has limits. Consumers, retention, dead-letter handling and recovery need an owner. Duplicate delivery and out-of-order processing are possible in some queue implementations. For example, Amazon SQS standard queues document at-least-once delivery and possible reordering. Another broker or configuration can have different guarantees. Test the actual route and consumer behavior.

{% include study-comparison.html %}

## A synthetic order example

A sales application sends a request to create an order. The receiver creates it, but the response is delayed until after the caller times out. A blind retry can create a second order if the interface does not recognize the same business operation. Search by the agreed external reference and check the receiver's duplicate handling before taking action.

Now change the requirement. The user may submit an overnight order file and wait for an import report. An asynchronous workflow can record acceptance, process each item and provide item-level outcomes. The design still needs to state what happens if the worker stops midway, which items can be repeated, and how a corrected result is reconciled. A green file-transfer status does not answer those questions.

## Keep batching and events separate

An OData batch groups multiple requests in one HTTP request. Grouping alone does not make processing asynchronous. OData 4.01 permits a client to request asynchronous processing when the service supports and applies that preference. Check the actual SAP service, version and response contract rather than assuming that every batch has a status endpoint.

An event describes something that happened and can be consumed by more than one interested system. Publishing an event does not by itself establish that every consumer received or acted on it. The event contract, retention, delivery semantics, consumer ownership and reconciliation method remain part of the design.

## Before choosing

1. Name the business outcome and the latest time the caller needs it.
2. Define what each acknowledgement proves, how the final result is exposed and how a missing result is detected.
3. Test a lost response, a duplicate request, a delayed receiver and an out-of-order dependent update.
4. Decide who can investigate or recover a failed item and how the business result will be verified.

## Related guides

For an operational timeout, use the [integration retry decision guide](/atlas/diagnostics/sap-integration-error-handling-diagnostics/) and search the receiver before repeating a create operation. For interface selection, compare [REST, OData, SOAP, IDocs and events](/atlas/concepts/rest-vs-odata-vs-soap-vs-idoc-vs-events/). The recommendation depends on the actual service contract, deployment and release.


## Sources

- [HTTP 202 Accepted](https://datatracker.ietf.org/doc/html/rfc9110#section-15.3.3)
- [OData 4.01 protocol](https://docs.oasis-open.org/odata/odata/v4.01/odata-v4.01-part1-protocol.html)
- [Amazon SQS standard queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html)
- [SAP Cloud Integration retry pattern](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/apply-retry-pattern)

An AI agent reviewed the claims against the linked sources on 10 December 2026. The examples are synthetic and no live SAP system was tested. Supported interfaces and recovery behavior vary by product, release and configuration.

{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
