---
layout: default
title: "SAP Integration Pattern Decision Matrix"
description: "Choose between an API call, an event and a scheduled transfer in SAP. Test the choice against the promise an order clerk can make to a customer."
tags: [concept, sap-integration, architecture, reliability, data-architecture]
permalink: /atlas/concepts/integration-pattern-decision-matrix/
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
search_intent: "How do I choose an SAP integration pattern for a business requirement?"
related:
  - /atlas/concepts/point-to-point-vs-middleware-vs-event-bus/
  - /atlas/concepts/synchronous-vs-asynchronous-integration/
  - /atlas/concepts/event-driven-architecture/
  - /atlas/concepts/data-federation/
  - /atlas/concepts/retry-and-error-handling/
  - /atlas/concepts/integration-ownership-model/
study_example:
  comparison: true
  anchor: file-poll-deadline
  name: Can a scheduled file still meet the 16:00 promise?
  description: A clerk promises an order decision by 16:00. In this example the file is ready before collection. Validation
    and confirmation take ten minutes after the first successful SFTP poll. Subtract the poll time from 16:00 to find the
    available window. A poll after 15:50 leaves too little time.
  citation: https://help.sap.com/docs/cloud-integration/sap-cloud-integration/configure-sftp-sender-adapter
  reference: SAP Cloud Integration SFTP sender adapter
  prompt: When does the file get picked up?
  mode: measure
  maximum: 15
  unit: min available
  benchmark: 10
  benchmark_label: Need
  cases:
  - label: '15:45'
    value: 15
    finding: The decision reaches the clerk with five minutes to spare.
    summary: Could a small delay fit?
    detail: Ten minutes of work finish at 15:55. A delay of up to five minutes still fits if the remaining steps take exactly
      as long as planned.
  - label: '15:50'
    value: 10
    finding: The decision arrives exactly at 16:00.
    summary: What should the team measure?
    detail: There is no time left for a retry. Check how often files are incomplete at collection and how long the slowest
      confirmation actually takes.
  - label: '15:55'
    value: 5
    finding: The earliest planned confirmation is 16:05.
    summary: Which part of the design needs to change?
    detail: An earlier collection could work if the file is ready. Otherwise assess a faster decision path or agree a later
      deadline with the customer.
  related_example: /atlas/concepts/sap-integration-architecture/#connector-impact
  related_label: Check which other flows depend on the same connection
---

# SAP integration pattern decision matrix

An order clerk can promise a decision now, or give the customer a receipt and promise an answer by 16:00. Those two sentences lead to different integration designs. Write down the exact words the clerk may use when the order system is slow.

One process can use a synchronous API for a decision, an event for notification and replication for analytics. Decide which task each exchange serves before choosing an interface such as OData, SOAP or IDoc.

Worked example · [Test the 16:00 deadline](#file-poll-deadline)

## Compare candidates against the requirement

| Candidate | Consider it when | Evidence and recovery questions |
|---|---|---|
| **Request and response** | The caller needs a result before proceeding, and a supported operation exists. | What does the response prove? What happens after a timeout if a write may have committed? |
| **Asynchronous business document** | The parties can exchange a business document and handle its result later. | Which acknowledgement and application status confirm receipt and business processing? Who corrects and reprocesses failures? |
| **Business event** | A business occurrence should notify one or more consumers that can react independently. | What does the event mean and contain? How are missed, duplicate or delayed messages handled? |
| **Scheduled file exchange** | A time-windowed transfer meets the business deadline and both parties can operate the file contract. | How are completeness, duplicate files, late arrivals and partial processing detected and reconciled? |
| **Data replication** | A consumer needs a maintained data copy for analytics or another supported use. | Are initial load, changes, deletions, lag and restart behavior supported for this source and target? |
| **Federated access** | A consumer can query a supported remote source within its availability and workload limits. | Which queries are pushed down, who pays the source workload and what happens during source maintenance? |

No row implies a universal latency, availability or delivery guarantee. Compare the actual service configuration, data volume, business deadline and measured workload. SAP's [integration styles guidance](https://help.sap.com/docs/SAP_INTEGRATION_SUITE/51ab953548be4459bfe8539ecaeee98d/integration-styles-and-integration-use-case-patterns) distinguishes process, data, analytics and other integration needs rather than reducing every choice to one interface technology.

## Apply the matrix to one decision

In this hypothetical case, an order-entry application needs to know whether an order can be accepted before the user continues. A supported request-response operation is a candidate; test its authorization, response time, error semantics and uncertain-write recovery. A later order-changed event can inform fulfillment or analytics, but it does not by itself answer the earlier blocking question.

**Change the promise at the counter.** Suppose the customer will accept a receipt that says “Request 417 received. We will confirm by 16:00.” The clerk can now finish once the request is durably recorded and traceable. The order team must still publish or expose the final decision, find requests pending at 16:00 and contact the customer. A receipt marked “Order accepted” would require different evidence.

[Choose the response the clerk can give](/decisions/#api-or-event). Test it by withholding the order system’s reply. If the clerk can only start again, the design still needs a [way to resolve an uncertain write](/atlas/concepts/idempotency/).

A reporting team may also need order history in a data platform. A supported replication path or federated query may fit depending on freshness, source load, historical requirements and availability. The [data federation guide](/atlas/concepts/data-federation/) and [change-data-capture guide](/atlas/concepts/cdc-change-data-capture/) explain those separate decisions. The team should verify the source and target capabilities rather than assume that every connector propagates every change or deletion.

## Check the boundaries, not just the message type

- **A technical response is not always the business outcome.** Agree what receipt, validation and final persistence mean for this interface. For IDoc/ALE, SAP documents asynchronous dispatch and status records in the [ALE overview](https://help.sap.com/docs/SUPPORT_CONTENT/home/3361892619.html); confirm the relevant sender and receiver statuses for the scenario.
- **A retry can repeat a business effect.** If the receiver committed before the response was lost, another create request may duplicate work. Define request identity, reconciliation and a retry owner before automation. See [idempotency](/atlas/concepts/idempotency/) and [retry policies](/atlas/concepts/retry-and-error-handling/).
- **An event is a notification contract.** SAP describes S/4HANA business events as notifications and documents their payload schemas in its [business-event guide](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/8cbf952e55364254be2da77aa1342aa5.html). Check the actual event and release; do not assume its payload contains a full business object.
- **A file schedule is part of the contract.** SAP Cloud Integration's [SFTP sender adapter](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/configure-sftp-sender-adapter) can poll on a schedule. The teams still need agreement on file readiness, completeness and recovery.

{% include study-comparison.html %}

## Record the decision

For each interface, write down the business outcome, candidate pattern, source and target, timing and consistency requirement, contract owner, supported product capabilities, monitoring evidence and recovery owner. For a scheduled transfer, record the latest safe collection time and who handles an incomplete file at that point. Keep the rejected option and the requirement it could not meet alongside the decision. Revisit the decision when consumer count, data volume, source support or the business deadline changes.

The [topology comparison](/atlas/concepts/point-to-point-vs-middleware-vs-event-bus/) explains when direct connections, middleware and brokers can be combined. The [integration ownership working draft](/atlas/concepts/integration-ownership-model/) explores how to assign the operational decisions.

For an end-to-end design record, see the [SAP integration architecture guide](/atlas/concepts/sap-integration-architecture/).

## Scope, sources and review limits

An AI agent reviewed this matrix against the linked SAP documentation on 12 December 2026. The order scenario is hypothetical; no interface, performance benchmark, SAP tenant or business process was tested. Actual product capabilities, timing and reliability depend on the deployment and contract. Batch triage supplied no search-query data.
