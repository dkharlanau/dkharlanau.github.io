---
layout: default
title: "Retry Policies for SAP Integrations: Limits and Recovery"
description: "Choose when and where an SAP integration should retry, how to bound attempts, and what to do when another attempt is unsafe or exhausted."
tags: [concept, sap-integration, reliability, integration]
permalink: /atlas/concepts/retry-and-error-handling/
parent: Concepts
robots: index,follow
sitemap: true
status: reviewed
verified: true
review_method: agent_source_review
search_intent: "How should I choose a bounded retry policy for an SAP integration across the sender, middleware and receiver?"
atlas_section: concepts
domain: SAP integration
subdomain: Integration reliability
concept_type: design guide
sap_area: Integration Suite
business_process: Cross-system integration
level: 2
expert_context:
  enabled: false
last_reviewed: '2026-12-13'
last_modified_at: 2026-12-29
content_updated_at: 2026-12-29
related:
  - /atlas/concepts/idempotency/
  - /atlas/concepts/synchronous-vs-asynchronous-integration/
  - /atlas/concepts/dead-letter-queue/
  - /atlas/diagnostics/sap-integration-error-handling-diagnostics/
  - /atlas/sap/sap-integration-suite/
  - /atlas/sap/integration-monitoring/
source_links:
  - title: "SAP Integration Suite: Apply the Retry Pattern"
    url: https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/apply-retry-pattern
  - title: "SAP Integration Suite: Configure the JMS Sender Adapter"
    url: https://help.sap.com/docs/integration-suite/sap-integration-suite/configure-jms-sender-adapter?locale=en-US
  - title: "SAP Cloud Integration: Configure the OData V2 Receiver Adapter"
    url: https://help.sap.com/docs/cloud-integration/sap-cloud-integration/configure-odata-v2-receiver-adapter?locale=en-US
  - title: "SAP Integration Suite: Retry Pattern in Sender Applications"
    url: https://help.sap.com/docs/integration-suite/sap-integration-suite/retry-mechanism-and-connectivity-behavior?locale=en-US
  - title: "AWS Builders' Library: Timeouts, retries, and backoff with jitter"
    url: https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/
  - title: "RFC 9110: Idempotent Methods"
    url: https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2
study_example:
  comparison: true
  anchor: nested-retry-budget
  name: How can three retries become sixteen calls?
  description: Suppose a caller and a gateway each allow three retries after the first attempt. If every call times out and
    each layer uses its full budget, the gateway can make 4 × 4 = 16 downstream calls for one request. A single retry owner
    caps the same example at four calls.
  citation: https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/
  reference: 'AWS Builders'' Library: Timeouts, retries, and backoff with jitter'
  prompt: Who retries after a timeout?
  mode: measure
  maximum: 16
  unit: downstream calls
  cases:
  - label: Gateway only
    value: 4
    finding: One incoming request starts one set of four attempts.
    summary: How do I check that limit?
    detail: Group the gateway attempts by the original request ID. Count the initial send as well as the three retries. A
      deadline may stop the sequence sooner.
  - label: Both layers
    value: 16
    finding: Four caller attempts each start a fresh set of four.
    summary: Does that mean sixteen orders?
    detail: It counts attempts. Check which calls reached the receiver and how it handles duplicate requests before estimating
      the business impact.
  related_example: /atlas/concepts/dead-letter-queue/#replay-decision
  related_label: Decide what to do when retries run out
---

# Retry policies for SAP integrations: limits and recovery

Retries change when the same operation is attempted. They do not correct bad data, grant authorization, or reveal whether a timed-out write already committed. Decide three things before configuring them: which failures qualify, which component owns another attempt, and how the flow ends when attempts stop.

## Decide whether another attempt is justified

Do not classify an error from its HTTP status or middleware label alone. Read the API or message contract and identify the failed checkpoint. A validation response is not automatically transient; sending the same invalid request before correcting its payload or process state usually repeats the failure. Repeating an authentication request with unchanged credentials is also unlikely to help; refresh or correct the credential first, then follow the service's documented behavior. A throttling or availability response may permit a later attempt, but its retry instructions and the caller's remaining time still apply.

The harder case is an uncertain outcome. A timeout means the caller did not receive the expected response in time. The receiver may still have completed the change. Before automatically repeating a create, posting, or other consequential write, establish that the operation is repeat-safe through the receiver's contract or reconcile its business outcome. HTTP method semantics are useful evidence, but they do not replace checking the particular API's side effects. See [idempotency for SAP integrations](/atlas/concepts/idempotency/) for request identity and duplicate-effect controls.

## Put the retry in one deliberate place

Start with one failed request and mark every place that can send it again. Check the application, middleware, adapter, queue and receiver. Assign one owner to each failure boundary. If a second layer also retries, document which failure it handles and how it counts attempts.

SAP Integration Suite has several distinct mechanisms; there is no single Cloud Integration retry setting that describes them all:

| Mechanism | What it is suited to | Product-specific boundary to check |
|---|---|---|
| [Sender application calling a synchronous flow](https://help.sap.com/docs/integration-suite/sap-integration-suite/retry-mechanism-and-connectivity-behavior?locale=en-US) | Retrying a failed call from the client when the interface contract permits it | Each retry consumes time and runtime while the synchronous flow is active. Keep all attempts within the caller's end-to-end deadline. SAP's guidance here concerns HTTP calls from sender applications into Cloud Integration. |
| [Cloud Integration JMS queue](https://help.sap.com/docs/integration-suite/sap-integration-suite/configure-jms-sender-adapter?locale=en-US) | Persisting work and processing it asynchronously after the sender has handed it off | The JMS sender channel supports retry intervals, exponential backoff and a maximum interval. The channel itself does not stop after a configured retry count. For non-exclusive queues, a flow can use the `SAPJMSRetries` header to implement explicit handling. Verify the adapter version, queue access type and runtime profile. |
| [OData V2 Receiver adapter](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/configure-odata-v2-receiver-adapter?locale=en-US) | Retrying selected downstream HTTP failures within an integration flow | Its Retry tab supports retries on exceptions and, when `Retry on Error Response` is enabled, selected HTTP status codes. SAP scopes that error-response option to software version 7.18.xx in Neo or 8.x in Cloud Foundry. The documented maximum is three retry attempts and a 60-second interval; if the target returns `Retry-After`, it overrides adapter values. Check the tenant's release and adapter documentation before relying on those controls. |

For JMS, access type also affects recovery: SAP documents exclusive processing as sequential, with a failing message able to block later messages; non-exclusive processing permits parallel consumers but does not guarantee message order. SAP also documents Data Store based retry designs. Choose the mechanism by the required response, persistence, quality of service and recovery ownership; do not infer that one adapter's controls apply to another. The [SAP retry-pattern guide](https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/apply-retry-pattern) compares these design options.

{% include study-comparison.html %}

## Bound attempts by time and load

For a synchronous call, the useful limit is not just a retry count. The initial attempt, each timeout and every wait must fit within the time the caller can wait. A policy that retries after the caller has abandoned the request may keep consuming capacity without improving the user outcome. When the work can outlast that deadline, consider an asynchronous contract with a clear acceptance response, a way to retrieve the eventual result, and an owner for aged or failed work. The [synchronous and asynchronous integration guide](/atlas/concepts/synchronous-vs-asynchronous-integration/) explains what each acknowledgement proves.

For repeated calls to a remote system, exponential backoff can spread attempts over a longer interval; random jitter helps prevent many clients from retrying together after the same outage. Both are ways to manage load, not universal numbers to copy. Set the delay range and attempt limit from the service contract, business deadline, expected outage behavior and downstream capacity. Stop or reduce retries when evidence points to overload, because additional traffic can delay recovery. SAP's JMS adapter, for example, exposes its own interval and maximum-interval controls; do not assume it implements jitter unless the applicable product documentation says so.

## Define the exhausted state before launch

When automatic attempts end, retain enough information to make the next action safe: the original business or message reference, attempt count, latest error, time in the retry path, next owner and any evidence about the receiver's outcome. For asynchronous work, monitor message age and backlog as well as retry counts; a stable queue depth can hide old messages if processing is stalled.

Choose an explicit terminal route: surface a failure to the caller, hold the item for an owner, or move it to a configured dead-message/dead-letter mechanism. A queue does not repair its message, and broker features differ. The [dead-letter queue guide](/atlas/concepts/dead-letter-queue/) describes those distinctions. Before a person or job replays an exhausted item, correct the cause, check whether earlier processing produced a business effect, and preserve any ordering requirement. For an incident on a live interface, follow the [SAP integration error-handling diagnostic](/atlas/diagnostics/sap-integration-error-handling-diagnostics/).

## Example: a create request times out

**Synthetic scenario.** A procurement application sends a request to create an order. The receiver commits the order, but the response is lost. The application retries, and an HTTP receiver adapter also has retries configured. A second create can now be issued before anyone knows whether the first one completed.

The policy should first identify the receiver's idempotency or business-reference contract. Then assign ownership for retries at each boundary, and decide what the sender sees if the result remains uncertain. If no contract makes another create safe, stop automatic replay and reconcile the order at the receiver. Adding a longer delay would not resolve the uncertainty; adding another retry layer could repeat the action again.

## What to observe

Record the original request or message identity separately from the individual attempt, including the retry owner and the reason for each attempt. Track retries relative to original work, total processing time, queue age and terminal outcomes. These measures help distinguish successful recovery from a policy that is generating more load or postponing visible failures.

## Related guides

- [Integration ownership (working draft)](/atlas/concepts/integration-ownership-model/) — explore decisions and recovery handoffs.

- [Idempotency in SAP integrations](/atlas/concepts/idempotency/) — define when repeating a write can avoid duplicate business effects.
- [Synchronous and asynchronous integration](/atlas/concepts/synchronous-vs-asynchronous-integration/) — choose whether the caller waits or retrieves an outcome later.
- [Dead-letter queues](/atlas/concepts/dead-letter-queue/) — understand where supported asynchronous designs hold exhausted messages.
- [SAP integration error-handling diagnostics](/atlas/diagnostics/sap-integration-error-handling-diagnostics/) — investigate and recover one live failed or uncertain operation.

## Sources and review limits

- [SAP: Apply the Retry Pattern](https://help.sap.com/docs/integration-suite/isuite-integrations-and-apis/apply-retry-pattern)
- [SAP: Configure the JMS Sender Adapter](https://help.sap.com/docs/integration-suite/sap-integration-suite/configure-jms-sender-adapter?locale=en-US)
- [SAP: Configure the OData V2 Receiver Adapter](https://help.sap.com/docs/cloud-integration/sap-cloud-integration/configure-odata-v2-receiver-adapter?locale=en-US)
- [SAP: Retry Pattern in Sender Applications](https://help.sap.com/docs/integration-suite/sap-integration-suite/retry-mechanism-and-connectivity-behavior?locale=en-US)
- [AWS Builders' Library: Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- [RFC 9110: Idempotent Methods](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2)

An AI agent reviewed the claims against these linked sources on 12 December 2026. The order example is hypothetical; no live SAP tenant, adapter or business API was tested. Retry controls depend on the product, release, service plan, adapter configuration and interface contract.

{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
