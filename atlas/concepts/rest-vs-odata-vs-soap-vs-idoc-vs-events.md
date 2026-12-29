---
layout: default
title: REST, OData, SOAP, IDoc and events in SAP integrations
description: Compare SAP integration options by contract, outcome, monitoring and recovery. Learn how APIs, IDocs
  and events can work together.
tags:
- concept
- sap-wm
- sap-s4hana
- sap-integration
- ai-operations
- integration
- data-architecture
permalink: /atlas/concepts/rest-vs-odata-vs-soap-vs-idoc-vs-events/
parent: Concepts
robots: index,follow
sitemap: true
verified: true
search_intent: How do REST, OData, SOAP, IDoc and events differ, and how do I choose an SAP integration interface?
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
last_modified_at: '2026-12-29'
content_updated_at: '2026-12-29'
source_links:
- title: OASIS OData documentation
  url: https://www.odata.org/documentation/
- title: W3C SOAP 1.2 messaging framework
  url: https://www.w3.org/TR/soap12/
- title: SAP IDoc records and message types
  url: https://help.sap.com/docs/SUPPORT_CONTENT/abap/3353524012.html
- title: SAP outbound IDoc status records
  url: https://help.sap.com/docs/SUPPORT_CONTENT/abapconn/3354079753.html
- title: RFC 9110 HTTP semantics
  url: https://datatracker.ietf.org/doc/html/rfc9110
- title: Fielding REST architecture
  url: https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm
study_example:
  comparison: true
  anchor: notification-read-time
  name: Why can an OData read disagree with the order event?
  description: An order changes to twelve units at 09:00. The event carries only its order key. The buyer reduces the order
    to eight units at 09:05 and six at 09:10. In this example an OData read returns the current saved quantity. The later
    the consumer reads, the less it can infer about the original change.
  citation: https://www.odata.org/documentation/
  reference: OASIS OData documentation
  prompt: When does the consumer read the order?
  mode: measure
  maximum: 12
  unit: units returned
  cases:
  - label: "09:02"
    value: 12
    finding: The read still matches the first change.
    summary: Does this test prove the event carries the quantity?
    detail: Inspect the payload. The example supplies only the order key. A quick follow-up read happened to recover the quantity
      that triggered the event.
  - label: "09:07"
    value: 8
    finding: The read includes the first reduction.
    summary: Was the notification incorrect?
    detail: The order did change at 09:00. The service answered a later question about the current state. Compare the event
      time with the change history before raising a mapping defect.
  - label: "09:12"
    value: 6
    finding: The read includes both reductions.
    summary: When would the consumer need a different contract?
    detail: A current order view may correctly show six units. A historical audit needs the original snapshot or a reference
      that can retrieve that exact version. Verify what the service supports.
  related_example: /atlas/concepts/event-contracts/#snapshot-conflict
  related_label: Trace the difference between event identity and item revision
---

# REST, OData, SOAP, IDoc and events in SAP integrations

A portal receives an order event and calls an OData service to display the order. A partner receives an IDoc for the same sale. Which exchange can tell you what the buyer ordered at a particular moment?

Start with the question each interface answers. REST describes an architectural style, OData specifies conventions for data services and SOAP defines a messaging framework. An IDoc carries a structured SAP business message. An event describes an occurrence. Several of these can appear in a single transaction.

Worked example · [Compare an event with a later read](#notification-read-time)

## Compare the contract first

- **REST-style HTTP API.** The parties agree on resource identifiers, methods, representations and error behavior defined by the API. Ask which operation is exposed and what a successful response proves.
- **OData.** A standardized data-service protocol defines metadata and conventions for query and update operations. Check which OData version and capabilities the particular SAP service supports.
- **SOAP service.** The parties exchange SOAP messages using the service's defined operations and related contracts. Check the operation, binding, security requirements and fault details.
- **SAP IDoc.** The parties agree on a message type, basic type and segment structure, plus the configured partner and processing path. Check which types are supported and what evidence shows receiver processing.
- **Event-based exchange.** The contract identifies the event, producer, delivery path and consumer behavior. Ask what happened, which consumers need it and how they recover a missed or repeated event.

These categories can overlap. An OData service commonly uses HTTP. An IDoc can travel through middleware. An event can notify a consumer that then calls an API. A SOAP message can use different underlying protocol bindings. Calling all of them competing protocols hides those relationships.

## A synthetic order example

A sales portal needs an immediate view of the current order. A supported query API may fit if the service contract and availability meet the user experience. For an established ERP-to-ERP order exchange, an existing IDoc interface may be a better fit if both systems support its message type and operations can monitor the handoff. If several applications need to learn that an order changed, an event can signal the change. Give each consumer a way to verify or recover its own processing. For a consumer that reads the order after receiving a notification, specify whether it needs the current state or the state when the event occurred.

Change one condition. If the portal must also create the order and show an authoritative result before the customer continues, the design needs a clear request and response contract. A timeout leaves uncertainty about whether the order was created. Agree an external reference and duplicate handling before offering a repeat action. If the portal can accept the request and report the result later, an asynchronous workflow may be suitable.

{% include study-comparison.html %}

## Where diagnosis begins

- For an HTTP or OData call, retain the operation, request reference, response and relevant application error. A successful transport response should be interpreted using that service's contract.
- For a SOAP service, inspect the applicable message and service fault information, then trace the receiver-side operation.
- For an IDoc, use the direction, control record and status history. An outbound status 03 proves handoff to the port, not the creation of the receiver's business document.
- For events, trace the producer record, destination or subscription where available, consumer processing and the expected business state. Broker or consumer guarantees depend on the chosen product and configuration.

## Decide using the actual landscape

First inspect the supported and released interface for the SAP product, edition and version in use. Then compare the business response time, security, message contract, volume, ordering, duplicate handling and recovery ownership. A familiar technology is not automatically the right choice, and the presence of an interface does not establish that it is released for a particular use.

For help deciding whether the caller needs an immediate response, use the [synchronous and asynchronous integration guide](/atlas/concepts/synchronous-vs-asynchronous-integration/). For a failed message, follow the [SAP integration diagnostics hub](/atlas/diagnostics/sap-integration-diagnostics-hub/) and [retry decision guide](/atlas/diagnostics/sap-integration-error-handling-diagnostics/).


## Sources

- [OASIS OData documentation](https://www.odata.org/documentation/)
- [W3C SOAP 1.2 messaging framework](https://www.w3.org/TR/soap12/)
- [SAP IDoc records and message types](https://help.sap.com/docs/SUPPORT_CONTENT/abap/3353524012.html)
- [SAP outbound IDoc status records](https://help.sap.com/docs/SUPPORT_CONTENT/abapconn/3354079753.html)
- [RFC 9110 HTTP semantics](https://datatracker.ietf.org/doc/html/rfc9110)
- [Fielding REST architecture](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm)

An AI agent reviewed the claims against the linked sources on 10 December 2026. The examples are synthetic and no live SAP system was tested. Supported interfaces and recovery behavior vary by product, release and configuration.

{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
