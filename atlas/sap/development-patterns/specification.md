---
layout: default
title: "Specification Pattern: An ABAP Eligibility Sketch"
description: "A conceptual ABAP example of a reusable eligibility predicate, its caller responsibilities and test boundaries."
permalink: /atlas/sap/development-patterns/specification/
author: "Dzmitryi Kharlanau"
status: reviewed
verified: true
review_method: agent_source_review
level: 2
robots: index,follow
sitemap: true
search_intent: "How to model a reusable eligibility rule with the specification pattern in ABAP"
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
hide_global_cta: true
tags: [sap, abap, rap, cap, design-patterns, software-architecture]
related:
  - /atlas/sap/development-patterns/
  - /labs/enterprise-context/development/
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/atlas/">Atlas</a></li><li><a href="/atlas/sap/development-patterns/">Development Patterns</a></li><li aria-current="page">Specification</li></ol>
</nav>

# Specification

*DDD / behavioral decision* — **Turn a business eligibility rule into a reusable yes/no question.**

[← Return to the pattern library](/atlas/sap/development-patterns/)

## The situation

In this hypothetical contract, a team considers a partner eligible for a particular handoff only when it is active, not marked for deletion and permitted for the target organization. The team wants to reuse that project-specific rule in more than one workflow. These flags and criteria are illustrative, not a general SAP replication rule.

## Classes and responsibilities

- ZIF_BP_SPECIFICATION — IS_SATISFIED_BY(candidate) returns ABAP_BOOL.
- ZCL_BP_ACTIVE_SPEC / ZCL_BP_ORG_SPEC — implement single predicates.
- ZCL_BP_AND_SPEC — composes two specifications without side effects.
- ZCL_BP_PROCESSOR — decides how to handle a failed predicate.

## Apply it in four steps

1. Normalize the business candidate before evaluation.
2. Evaluate pure, named predicates with no persistence or remote calls.
3. Compose AND/OR rules only when independent rules must genuinely be reused.
4. Keep error-message construction outside the predicate unless you deliberately adopt a richer result object.

## Illustrative implementation

```abap
INTERFACE zif_bp_specification PUBLIC.
  METHODS is_satisfied_by
    IMPORTING is_partner TYPE zbp_s_candidate
    RETURNING VALUE(rv_match) TYPE abap_bool.
ENDINTERFACE.

"Inside ZCL_BP_ACTIVE_SPEC (illustrative)
METHOD zif_bp_specification~is_satisfied_by.
  rv_match = xsdbool(
    is_partner-active = abap_true
    AND is_partner-deleted = abap_false ).
ENDMETHOD.
```

`Z*` objects and data types are illustrative placeholders; this is an uncompiled sketch, not a copy-paste production implementation. The excerpt checks only activity and deletion flags; a separate organization predicate and composition would still be required for the full hypothetical rule. Confirm syntax, available released APIs and runtime contracts in your target system.

A boolean cannot distinguish an ineligible candidate from missing or stale input. The caller must validate the candidate first or use a richer result that records unknown data separately. A predicate is not an authorization check and does not guarantee that the underlying state remains unchanged before execution.

## Short technical specification

- **Pattern** · Specification
- **Entry** · normalized BP candidate
- **Interface** · `ZIF_BP_SPECIFICATION~IS_SATISFIED_BY`
- **Side effects** · none
- **Result** · eligible/ineligible
- **Rejection message** · owned by the caller.

**Where it fits:** ABAP: delegate to a class that can be tested by ABAP Unit. RAP: use the predicate from a validation or feature-control implementation, but report failure through RAP's own structures. In CAP, a separate pure function may be called from an appropriate event handler; map its result according to that service’s validation and error contract.

**Where it fails:** Avoid Specification when the 'rule' is actually an ordered update workflow. Use Command or a domain service for execution.

## Acceptance tests

- [ ] Two identical candidates return identical answers.
- [ ] Changed status and deletion flag are independently covered.
- [ ] AND/OR composition has a truth-table test.
- [ ] No write or network call occurs in the predicate.
- [ ] Missing inputs and changed state are handled explicitly by the caller.

## Distinguish it from similar patterns

Specification answers *may this happen?* Strategy answers *how?* Command performs *do it*.

## Sources and constraints

- [Specifications — Eric Evans and Martin Fowler](https://martinfowler.com/apsupp/spec.pdf)
- [SAP Clean ABAP — writing testable business rules](https://github.com/SAP/styleguides/blob/main/clean-abap/CleanABAP.md)

This independent educational example uses synthetic scenarios and does not claim official SAP endorsement. The code is conceptual and has not been compiled or tested on SAP; verify the release and integration context.

## Related guides

[Test data builder](/atlas/sap/development-patterns/test-data-builder/) · [Thin RAP validation handler](/atlas/sap/development-patterns/thin-rap-handler/) · [Back to the pattern library](/atlas/sap/development-patterns/)
