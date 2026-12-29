---
layout: default
title: "Decorator Pattern for an ABAP Gateway | Design Guide"
description: "Add tracing around an ABAP gateway while preserving its contract and defining telemetry failure behavior."
permalink: /atlas/sap/development-patterns/decorator/
author: "Dzmitryi Kharlanau"
status: reviewed
verified: true
review_method: agent_source_review
robots: index,follow
sitemap: true
last_modified_at: 2026-12-29
last_reviewed: 2026-12-13
level: 2
search_intent: "How to use a decorator for ABAP service tracing"
hide_global_cta: true
tags: [sap, abap, rap, cap, design-patterns, software-architecture]
related:
  - /atlas/sap/development-patterns/
  - /labs/enterprise-context/development/
study_example:
  comparison: true
  anchor: decorator-trace
  name: Did the gateway fail or did its tracing decorator fail?
  description: A tracing decorator wraps an outbound gateway. The gateway sends an order and returns a receipt. The trace
    writer then fails. If that failure replaces the receipt, the caller may resend an order that already exists. Here tracing
    is optional and the gateway result must reach the caller.
  citation: https://refactoring.guru/design-patterns/decorator
  reference: Decorator — Refactoring.Guru
  prompt: Which operation failed?
  mode: trace
  stages: Send|Receipt|Trace
  cases:
  - label: Gateway call
    at: 0
    finding: The caller has no confirmed receipt.
    summary: What must the wrapper preserve?
    detail: Propagate the original gateway failure according to its contract. A timeout can leave the remote result unknown,
      so check the order reference before authorising a retry.
  - label: Trace write
    at: 2
    finding: The receipt already exists when logging fails.
    summary: How would I test the decorator?
    detail: Return a known receipt from a fake gateway and make the trace writer fail. Assert one send and the original receipt.
      Report the tracing failure separately.
  related_example: /atlas/concepts/idempotency/#request-intent
  related_label: Check the intent before retrying a create
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/atlas/">Atlas</a></li><li><a href="/atlas/sap/development-patterns/">Development Patterns</a></li><li aria-current="page">Decorator</li></ol>
</nav>

# Decorator

*GoF / structural* — **Add logging, metrics or policy around a service without rewriting it.**

[← Return to the pattern library](/atlas/sap/development-patterns/)

## The situation

A working outbound gateway needs correlation tracing and duration measurement. Adding tracing code to every business method risks changing the result contract.

{% include study-comparison.html %}

## Classes and responsibilities

- ZIF_BP_GATEWAY — the common wrapped and wrapper interface.
- ZCL_BP_API_GATEWAY — the real read/write implementation.
- ZCL_TRACING_BP_GATEWAY — receives a gateway in its constructor and delegates.
- ZIF_TRACE_SINK — accepts redacted technical metadata.

## Apply it in four steps

1. Preserve the exact interface of the wrapped object.
2. Delegate to the original method once and propagate its result/errors.
3. Record only permitted diagnostic metadata and timing.
4. Specify decoration order and what happens if telemetry fails.

## Illustrative implementation

```text
ZCL_BP_APPLICATION_SERVICE
  -> ZCL_TRACING_BP_GATEWAY (ZIF_BP_GATEWAY)
     -> ZCL_BP_API_GATEWAY (ZIF_BP_GATEWAY)

READ(key):
  start timer
  try: result = delegate READ(key)
  catch provider_error: remember provider_error
  attempt permitted trace with duration and outcome
  apply the agreed trace-failure policy
  return result or propagate provider_error
```

`Z*` objects and data types are illustrative placeholders; this is a pattern sketch, not a copy-paste production implementation. Confirm syntax, available released APIs and runtime contracts in your target system.

## Decide what a trace failure means

For optional performance telemetry, a common choice is to record a separate operational signal if possible while preserving the provider’s result or original exception. Test both a successful read and a provider failure when the trace sink also fails; otherwise the tracing exception can hide the original cause. Do not retry the underlying write merely because recording its trace failed.

A legally required audit record can have a different failure policy. If the business requires a failed audit write to prevent an operation, document the changed contract and transaction boundary explicitly; do not promise that a wrapper always leaves outcomes unchanged. Avoid payloads and credentials in diagnostic records and apply the system’s retention and access controls.

## Short technical specification

- **Pattern** · Decorator
- **Interface** · `ZIF_BP_GATEWAY`
- **Wrapped service** · immutable dependency
- **Extra behavior** · redacted tracing
- **Errors** · preserved
- **Transaction** · depends on wrapped service and documented trace policy.

**Where it fits:** ABAP: one wrapper per cross-cutting concern, injected around the gateway. RAP/CAP: keep framework transaction and error semantics intact; do not use a decorator as a secret second writer.

**Where it fails:** Avoid wrapping every class solely for aesthetics; use platform observability when it already solves the need.

## Acceptance tests

- [ ] The underlying call executes exactly once.
- [ ] For optional telemetry, the provider’s original exception is preserved even if the trace sink fails.
- [ ] Trace failures follow a documented policy.
- [ ] Sensitive payload values are not logged.

## Distinguish it from similar patterns

Decorator adds behavior without changing the interface; Adapter changes the interface.

## Sources and constraints

- [Decorator — Refactoring.Guru](https://refactoring.guru/design-patterns/decorator)
- [SAP Clean ABAP — dependencies and testability](https://github.com/SAP/styleguides/blob/main/clean-abap/CleanABAP.md)

This independent educational example uses synthetic scenarios and does not claim official SAP endorsement. The sketch is conceptual and has not been compiled or tested in an SAP runtime.

## Related guides

[Adapter pattern](/atlas/sap/development-patterns/adapter/) · [Transaction boundaries](/atlas/sap/development-patterns/unit-of-work/) · [Back to the pattern library](/atlas/sap/development-patterns/)
