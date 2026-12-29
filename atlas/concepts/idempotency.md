---
layout: default
title: "Idempotency in SAP Integrations: Safe Retries and Duplicate Effects"
description: "An SAP order times out. Decide when to look up the receiver, reuse the request key or stop a retry after duplicate protection expires."
tags: [concept, sap-integration, reliability, idempotency]
permalink: /atlas/concepts/idempotency/
parent: Concepts
robots: index,follow
sitemap: true
status: reviewed
verified: true
review_method: agent_source_review
last_reviewed: 2026-12-10
last_modified_at: 2026-12-29
content_updated_at: 2026-12-29
search_intent: "How can SAP integrations retry safely without duplicate business effects?"
atlas_section: concepts
domain: Integration
subdomain: Integration reliability
concept_type: design guide
sap_area: Integration Suite
business_process: Cross-system integration
level: 2
expert_context:
  enabled: false
related:
  - /atlas/diagnostics/sap-integration-error-handling-diagnostics/
  - /atlas/concepts/synchronous-vs-asynchronous-integration/
  - /atlas/sap/integration-monitoring/
source_links:
  - title: "SAP Cloud Integration: Define Idempotent Process Call"
    url: https://help.sap.com/docs/cloud-integration/sap-cloud-integration/define-idempotent-process-call
  - title: "SAP Cloud Integration: Receiver Isn't Idempotent"
    url: https://help.sap.com/docs/cloud-integration/sap-cloud-integration/receiver-isn-t-idempotent
  - title: "AWS: Making retries safe with idempotent APIs"
    url: https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/
  - title: "OData 4.02 Protocol: Conditional Requests"
    url: https://docs.oasis-open.org/odata/odata/v4.02/odata-v4.02-part1-protocol.html
  - title: "RFC 9110: Idempotent Methods"
    url: https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2
study_example:
  comparison: true
  anchor: request-intent
  name: When does req-042 stop being a retry?
  description: For this idempotency example, req-042 creates an order for ten units. The response is lost. Within the agreed
    retention window the receiver checks both the request key and the original intent. A second request for ten identical
    units can reuse the result. Changing the quantity to twelve requires a separate decision.
  citation: https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/
  reference: 'AWS: Making retries safe with idempotent APIs'
  prompt: What did the second request ask for?
  mode: trace
  stages: Key|Intent|Result
  cases:
  - label: Ten again
    at: 2
    finding: The same intent matches the saved result.
    summary: Which evidence should the caller get?
    detail: Return the original order reference under this contract. Check the receiver for one order with ten units even
      if the transport log shows two calls.
  - label: Twelve instead
    at: 1
    finding: The quantity conflicts with the saved intent.
    summary: Why refuse a familiar key?
    detail: Returning the first result would silently discard two units. Creating a fresh order could duplicate the original
      ten. Resolve whether the buyer wants an amendment or a new purchase.
  related_example: /atlas/concepts/retry-and-error-handling/#nested-retry-budget
  related_label: Count the calls a single retry policy can generate
---

# Idempotency in SAP integrations: safe retries and duplicate effects

An idempotent operation can be repeated without adding another intended effect after the first successful application. That matters when an integration does not know whether a receiver completed a request: a timeout may mean the response was lost after an order was created. Sending the request again with a new identity can create a second order.

Idempotency is a property of a defined operation and its implementation. A broker delivery guarantee, a message ID, or a retry setting alone does not prove that an entire business process has exactly one effect.

## A timeout after an order request

In this hypothetical example, a purchasing application asks a receiver to create an order using request key `req-042`. The receiver creates the order, but its response is lost. The sender retries with the **same** key and the same intended operation. An endpoint that implements the agreed idempotency contract can recognize the retry and return the existing result rather than create another order.

Before retrying an actual incident, search the receiver by a supported business reference or request key, consider whether the original request may still finish, and follow the owner's recovery procedure. A missing response alone does not establish that no order exists.

### Would you resend req-042 tomorrow?

Assume the receiver protects each key for 24 hours from the first submission and its search screen can lag behind the write. The clock and lookup behaviour are fictional. These are the questions I would take to the receiver team.

- **After 30 seconds the search screen is empty.** Keep the request open. Check the authoritative status or escalate to the receiver. The first write may still commit.
- **At hour two the result is still unknown.** If the receiver guarantees protection for concurrent and completed requests and permits replay, resend the identical request with `req-042`. Record a new attempt against the same operation.
- **At hour 25 the result is still unknown.** Hold the request for reconciliation. Reusing the expired key or issuing a new one could create a second order.

If the receiver confirms an order number at any point, attach it to the original request and stop sending.

[Make the call after a 30-second timeout](/decisions/#timeout). Then [switch the route during a retry](/labs/solution-architecture-bytes/integration-cutover/) and check whether the new sender can still identify the original operation.

{% include study-comparison.html %}

## Design the contract, not just the key

1. **Identity and scope.** Agree which caller creates the key, how it remains stable across retries, and whether the tenant, operation or caller forms part of its scope. Two deliberately separate orders must not accidentally share one key.
2. **Same key, changed request.** Define what happens if the same key arrives with different parameters. For example, the service may reject a mismatch; silently treating different intent as the same request can lose a legitimate action.
3. **Commit boundary.** In a receiver you control, coordinate recording the key with the business update so a crash cannot mark an unperformed action complete or apply an action without recording it. An external side effect may require its own idempotent contract and reconciliation; a local database transaction cannot make a remote system atomic.
4. **Response and retention.** Specify the response to a duplicate, how long the key is recognized, and what happens to a late retry after that window. Retention must cover the relevant recovery period, subject to privacy and storage constraints.
5. **Verification.** Test concurrent duplicates, a lost response after receiver commit, changed parameters with the same key, failure before commit and retries beyond the retention window. Reconcile actual business objects, not only middleware logs.

## What Cloud Integration can and cannot establish

SAP's [Idempotent Process Call documentation](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/define-idempotent-process-call) describes checking a supplied message ID against successful processing in an integration flow. Its scope is the particular step instance: replacing that step resets its history, and SAP documents a default 90-day retention for stored IDs. Confirm current settings and documentation for the actual tenant.

This check can reduce duplicate processing inside the flow, but SAP warns that a receiver may commit before its acknowledgement is lost. In that case middleware cannot infer success from the timeout, and a retry can still cause a duplicate. Where possible, implement duplicate handling together with the business update at the receiver; otherwise define reconciliation and an explicit recovery path.

A transport or monitoring message ID is useful for tracing only if its documented semantics fit the purpose. Verify whether it stays stable across the retries being considered before using it as a deduplication key. Similarly, an IDoc status tells you about that IDoc's processing; it is not proof that a separate duplicate message cannot create another business effect.

## ETags and HTTP methods answer different questions

An OData `ETag` with `If-Match` provides a conditional update based on the current resource version when supported. It helps prevent overwriting an unexpected version; it does not by itself give a create request a duplicate-suppression contract. Likewise, HTTP defines some methods as idempotent by their intended semantics, but application-specific side effects and a particular API's behavior still need verification. Do not assume a `POST` accepts an idempotency key unless its API contract says so.

## Related guides

- [Retry policies](/atlas/concepts/retry-and-error-handling/) — assign retry ownership and bound attempts across SAP integration layers.
- [Dead-letter queues](/atlas/concepts/dead-letter-queue/) — understand recovery boundaries before replay.

- [Integration error handling diagnostics](/atlas/diagnostics/sap-integration-error-handling-diagnostics/) — decide whether a specific failed request is safe to retry.
- [Synchronous and asynchronous integration](/atlas/concepts/synchronous-vs-asynchronous-integration/) — distinguish a response from the eventual business outcome.
- [Cloud Integration monitoring](/atlas/sap/integration-monitoring/) — find and correlate runtime evidence.

## Sources and review limitations

- [SAP: Define Idempotent Process Call](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/define-idempotent-process-call)
- [SAP: Receiver Isn't Idempotent](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/receiver-isn-t-idempotent)
- [AWS: Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)
- [OData 4.02 protocol: conditional requests](https://docs.oasis-open.org/odata/odata/v4.02/odata-v4.02-part1-protocol.html)
- [RFC 9110: idempotent methods](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)

An AI agent reviewed this guide against the linked sources on 10 December 2026. The scenario is hypothetical; no live SAP system or API implementation was tested. Product settings, endpoint contracts and recovery windows must be checked in the actual landscape.

{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
