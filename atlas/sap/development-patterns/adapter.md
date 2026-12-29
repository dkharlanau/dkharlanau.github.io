---
layout: default
title: "Adapter Pattern in ABAP | Design Guide"
description: "Design an ABAP adapter for incompatible customer-data interfaces, with transaction, authorization and testing considerations."
permalink: /atlas/sap/development-patterns/adapter/
author: "Dzmitryi Kharlanau"
status: reviewed
verified: true
review_method: agent_source_review
robots: index,follow
sitemap: true
last_modified_at: 2026-12-29
last_reviewed: 2026-12-13
level: 2
search_intent: "How to use the adapter pattern with ABAP provider interfaces"
hide_global_cta: true
tags: [sap, abap, rap, cap, design-patterns, software-architecture]
related:
  - /atlas/sap/development-patterns/
  - /labs/enterprise-context/development/
study_example:
  comparison: true
  anchor: adapter-failure
  name: Did the customer adapter find no record or get no answer?
  description: A customer lookup adapter can receive a valid empty result or lose the connection before the provider answers.
    Mapping both to customer missing would let a timeout trigger a duplicate registration. In this example the caller needs
    a separate outcome for an unavailable lookup.
  citation: https://refactoring.guru/design-patterns/adapter
  reference: Adapter — Refactoring.Guru
  prompt: Where did the lookup stop?
  mode: trace
  stages: Call|Reply|Mapping
  cases:
  - label: Empty reply
    at: 2
    finding: The adapter can map a confirmed absence.
    summary: What makes an empty result meaningful?
    detail: Use a provider response that explicitly means no match under the agreed contract. Test both implementations with
      the same customer key and search scope.
  - label: Timeout
    at: 0
    finding: The call started but absence remains unproven.
    summary: How would I catch the mapping bug?
    detail: Make the test double time out. Assert that the caller sees a lookup failure and never invokes registration. Run
      that test against both the legacy and API adapters.
  related_example: /atlas/sap/development-patterns/decorator/#decorator-trace
  related_label: Follow a successful call through a failing wrapper
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/atlas/">Atlas</a></li><li><a href="/atlas/sap/development-patterns/">Development Patterns</a></li><li aria-current="page">Adapter</li></ol>
</nav>

# Adapter

*GoF / structural* — **Provide one business-facing interface over incompatible provider contracts.**

[← Return to the pattern library](/atlas/sap/development-patterns/)

## The situation

A service needs to read customer details. A legacy implementation exposes a function module and a newer one exposes a released API. Callers should not depend on those incompatible signatures.

{% include study-comparison.html %}

## Classes and responsibilities

- ZIF_BP_GATEWAY — the consumer-owned read contract.
- ZCL_LEGACY_BP_ADAPTER — translates an approved legacy interface.
- ZCL_RELEASED_BP_ADAPTER — uses a supported released contract.
- ZCL_BP_APPLICATION_SERVICE — depends only on ZIF_BP_GATEWAY.

## Apply it in four steps

1. Specify the consumer's business-facing operation first.
2. Translate source types, result codes and exceptions inside the adapter.
3. Preserve authorization and transaction semantics; no hidden commits.
4. Inject the adapter. Test application decisions with a fake, then test each actual provider contract and authorization separately.

## Illustrative implementation

```abap
INTERFACE zif_bp_gateway PUBLIC.
  METHODS read
    IMPORTING iv_key TYPE zbp_key
    RETURNING VALUE(rs_bp) TYPE zbp_s_partner
    RAISING zcx_bp_access.
ENDINTERFACE.

"Both ZCL_LEGACY_BP_ADAPTER and ZCL_RELEASED_BP_ADAPTER
"implement ZIF_BP_GATEWAY without changing its contract.
```

`Z*` objects and data types are illustrative placeholders; this is a pattern sketch, not a copy-paste production implementation. Confirm syntax, available released APIs and runtime contracts in your target system.

## Walk through one request

Suppose the caller requests partner `P42`. The legacy provider returns a provider-specific not-found code; the adapter translates that into the gateway’s documented not-found outcome. A released provider might signal the same condition differently, but the caller sees the same contract. A denied read must remain distinguishable from a missing partner, without exposing sensitive provider details. These are illustrative decisions, not claims about a particular SAP API.

If a provider uses internal commits or returns data with different meaning, an adapter cannot erase that difference safely. Document it, change the contract or choose another integration boundary. A local fake verifies caller behavior but cannot verify the real provider’s authorizations, availability or transaction behavior.

## Short technical specification

- **Pattern** · Adapter
- **Port** · `ZIF_BP_GATEWAY`
- **Provider** · legacy FM OR released API
- **Input/Output** · stable DTO
- **Failures** · mapped explicitly
- **Transaction** · explicitly agreed for each provider and caller.

**Where it fits:** ABAP Cloud: a wrapper does not magically make an unreleased SAP object permitted. Verify released APIs and the deployment model. For a RAP business object, evaluate the supported consumption interface and its behavior and transaction rules rather than assuming direct table access is equivalent.

**Where it fails:** Avoid Adapter if you can simply call an already stable, approved interface directly.

## Acceptance tests

- [ ] Both adapters follow the same consumer contract.
- [ ] Missing object and missing authorization remain different errors.
- [ ] Provider-specific data types never leak to business classes.
- [ ] No implicit COMMIT occurs.

## Distinguish it from similar patterns

Adapter changes an interface. Decorator preserves the interface and adds behavior. Anti-Corruption Layer also translates meaning.

## Related decisions

Use the [anti-corruption layer](/atlas/sap/development-patterns/anti-corruption-layer/) when external concepts need translation as well as interface adaptation. For a service-oriented CAP example, see the [CAP service facade](/atlas/sap/development-patterns/cap-service-facade/).

## Sources and constraints

- [Adapter — Refactoring.Guru](https://refactoring.guru/design-patterns/adapter)
- [ABAP Cloud Development Model — SAP Help (released interface boundary)](https://help.sap.com/docs/ABAP_PLATFORM_NEW/b5670aaaa2364a29935f40b16499972d/ef0301f6b908409c8e0802270a96a316.html)

This independent educational example uses synthetic scenarios and does not claim official SAP endorsement. The interface is conceptual and has not been compiled or tested in an SAP runtime; validate the target release and provider contract.

[Back to the pattern library](/atlas/sap/development-patterns/)
