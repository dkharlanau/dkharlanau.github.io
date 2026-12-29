---
layout: default
title: "Thin RAP Handler: ABAP Validation Design Pattern"
description: "Keep RAP validation handlers focused on framework duties while testing reusable business rules separately."
permalink: /atlas/sap/development-patterns/thin-rap-handler/
author: "Dzmitryi Kharlanau"
status: reviewed
verified: true
review_method: agent_source_review
robots: index,follow
sitemap: true
search_intent: "How to structure and test a thin RAP validation handler"
last_modified_at: 2026-12-29
last_reviewed: 2026-12-13
level: 2
hide_global_cta: true
tags: [sap, abap, rap, design-patterns, software-architecture]
related:
  - /atlas/sap/development-patterns/
  - /labs/enterprise-context/development/
study_example:
  comparison: true
  anchor: rap-failed-key
  name: Which RAP instance failed validation?
  description: A thin RAP handler validates two instances, A and B. Only B violates the policy. The rule can correctly reject
    B while the handler attaches the error to A. Test the policy decision and then check that FAILED and REPORTED both refer
    to B in this validation example.
  citation: https://help.sap.com/docs/abap-cloud/abap-rap/validations
  reference: RAP Validations — SAP Help
  prompt: Which test passed?
  mode: trace
  stages: Rule|Key|Message
  cases:
  - label: Policy only
    at: 0
    finding: The rule detects the violation in B.
    summary: What is still untested?
    detail: The rule received values without the framework response mapping. It cannot prove which instance key the handler
      will use when processing two rows together.
  - label: Wrong key
    at: 1
    finding: The handler marks A even though B broke the rule.
    summary: How do I expose a row mix-up?
    detail: Reverse the input order. Check the failed key against B in both runs and verify that A remains clear. A test with
      one instance can hide an index error.
  - label: Matched key
    at: 2
    finding: Both the failure and the message identify B.
    summary: What should the user be able to correct?
    detail: Check that the message identifies the offending value on B. A message count of one would also pass if the error
      appeared on the wrong row.
  related_example: /atlas/sap/development-patterns/specification/#partner-eligibility
  related_label: Isolate one condition in the partner eligibility rule
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/atlas/">Atlas</a></li><li><a href="/atlas/sap/development-patterns/">Development Patterns</a></li><li aria-current="page">Thin RAP Handler</li></ol>
</nav>

# Thin RAP Handler

*SAP / framework idiom* — **Keep behavior handlers about framework contracts; delegate pure business rules.**

[← Return to the pattern library](/atlas/sap/development-patterns/)

## The situation

A RAP validation method reads data, calculates policy, performs remote calls, modifies another BO and commits. Most of these activities should not be in the validation, and some are prohibited.

{% include study-comparison.html %}

## Classes and responsibilities

- RAP behavior pool — gets keys and returns FAILED/REPORTED messages.
- ZIF_VALIDATION_POLICY — pure CHECK(candidate) result.
- ZCL_VALIDATION_POLICY — ABAP Unit tested implementation.
- Supported read adapter — retrieves only required BO fields.

## Apply it in four steps

1. Read only the fields required by the validation using supported RAP behavior operations.
2. Call a pure policy class for the business question.
3. Map violations to RAP FAILED/REPORTED with typed messages.
4. Let RAP save sequence own the transaction; use supported auxiliary classes for reusable logic where appropriate.

## Illustrative implementation

```text
RAP validation:
  READ ENTITIES ... IN LOCAL MODE
  LOOP AT instances
    result = validation_policy->check( instance )
    if not valid:
      append key to FAILED
      append message to REPORTED
  ENDLOOP

Do not use EML MODIFY inside a RAP validation.
Do not COMMIT WORK in a RAP behavior handler.
```

`Z*` objects and data types are illustrative placeholders; this is pseudocode, not a copy-paste or tested implementation. Local-mode access has specific authorization and feature-control semantics; do not use the sketch to infer the permissions of an external caller. Confirm the syntax, access path, available released APIs and runtime contract in your target system.

## What to verify in the behavior definition

A validation runs when its configured trigger conditions are met; it is not a method the consumer calls directly. SAP documents that validation execution order is not fixed and that unmanaged scenarios support validations for draft instances, not active instances. For managed draft, SAP recommends assigning validations to `PREPARE` so state messages reach the consumer correctly. Verify these details for the target release and model rather than assuming every save exercises the same rule.

For a hypothetical travel request with an invalid customer, the pure policy returns a violation; the handler associates the failure and message with the relevant instance. Test the policy with both valid and invalid input, then exercise the configured behavior operation and save or draft flow to verify actual triggers and messages. A passing policy unit test alone cannot establish RAP authorization, transaction behavior or draft handling.

## Short technical specification

- **Pattern** · Thin RAP Handler
- **Entry** · behavior pool
- **Delegate** · testable pure policy
- **Failure** · FAILED/REPORTED
- **Transaction owner** · RAP
- **Forbidden operations** · no EML MODIFY in validation, no COMMIT in handler.

**Where it fits:** SAP provides RAP behavior contracts and ABP auxiliary classes for appropriate reuse. The exact available implementation types and support vary by edition/release. CAP hooks have different execution semantics and must not be treated as identical to RAP determinations and validations.

**Where it fails:** Avoid creating one forwarding class for every two-line RAP method. Extract logic where it has a stable rule, tests or reuse value.

## Acceptance tests

- [ ] Rule classes pass ABAP Unit independently of RAP.
- [ ] Failed instances map to the correct identifiers, including draft context where applicable, and actionable messages.
- [ ] Trigger the validation through the intended behavior operation and save or draft flow, in addition to unit-testing the policy.
- [ ] No handler performs a forbidden commit.
- [ ] No validation depends on the execution order of other validations.

## Distinguish it from similar patterns

This is an SAP realization of Separation of Concerns and Dependency Injection, not an additional GoF pattern.

## Sources and constraints

- [RAP Business Object Contract — SAP Help](https://help.sap.com/docs/abap-cloud/abap-rap/rap-business-object-contract)
- [RAP Validations — SAP Help](https://help.sap.com/docs/abap-cloud/abap-rap/validations)
- [Restrictions in RAP Handler and Saver Methods — SAP Help](https://help.sap.com/docs/abap-cloud/abap-keywords/restrictions-in-rap-handler-and-saver-methods)
- [Unit tests for a RAP behavior implementation — SAP Help](https://help.sap.com/docs/abap-cloud/abap-rap/developing-unit-tests-for-behavior-implementation)
- [SAP Clean ABAP — designing small testable units](https://github.com/SAP/styleguides/blob/main/clean-abap/CleanABAP.md)

This independent educational example is synthetic and does not claim official SAP endorsement. The pseudocode has not been compiled or tested in an SAP runtime; check release and edition behavior before implementation.

## Related guides

[Test data builder](/atlas/sap/development-patterns/test-data-builder/) · [Thin entry-point pattern](/atlas/sap/development-patterns/thin-entry-point/) · [RAP overview](/atlas/sap/rap/) · [Choosing validation, determination or action](/atlas/sap/development-patterns/behavior-rule-placement/) · [Back to the pattern library](/atlas/sap/development-patterns/)
