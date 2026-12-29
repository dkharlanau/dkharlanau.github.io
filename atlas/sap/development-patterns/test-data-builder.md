---
layout: default
title: "Test Data Builder for ABAP Unit | Design Guide"
description: "Use synthetic defaults and explicit overrides to make ABAP Unit test cases easier to understand."
permalink: /atlas/sap/development-patterns/test-data-builder/
author: "Dzmitryi Kharlanau"
status: reviewed
verified: true
review_method: agent_source_review
level: 2
robots: index,follow
sitemap: true
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
search_intent: "How to use test data builders for ABAP Unit tests"
hide_global_cta: true
tags: [sap, abap, rap, cap, design-patterns, software-architecture]
related:
  - /atlas/sap/development-patterns/
  - /labs/enterprise-context/development/
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/atlas/">Atlas</a></li><li><a href="/atlas/sap/development-patterns/">Development Patterns</a></li><li aria-current="page">Test Data Builder</li></ol>
</nav>

# Test Data Builder

*Testing / construction* — **Make tests show the business difference, not 40 fields of fixture setup.**

[← Return to the pattern library](/atlas/sap/development-patterns/)

## The situation

Each ABAP Unit test initializes a large synthetic BP record by hand. A changed structure makes unrelated tests fail, and it becomes unclear which field causes the expected rejection.

## Classes and responsibilities

- ZCL_BP_TEST_DATA_BUILDER — creates valid synthetic defaults.
- WITH_ORG / MARK_DELETED — intentional test-specific variations.
- BUILD — produces a fresh independent candidate.
- ABAP Unit test class — asserts business behavior.

## Apply it in four steps

1. Start with one explicitly synthetic valid object.
2. Override only the fields relevant to the test.
3. Build fresh values so tests cannot share hidden state.
4. Use explicit overrides or named scenarios for invalid cases; add a separate builder only when it makes the scenario clearer.

## Illustrative implementation

```text
builder = new partner_builder_with_valid_defaults()
candidate = builder.mark_deleted().build()
result = eligibility_rule.check(candidate)
assert result is ineligible

Never copy real customer data into public fixtures.
```

The notation is pseudocode, not compilable ABAP. The default candidate and deletion flag are hypothetical; the test must establish that all other eligibility conditions are valid so the observed failure has a clear cause.

## Make failures interpretable

For a test of a deleted partner, set an explicit eligible organization and active status in the fixture, then change the deletion flag. A second test starts from a fresh valid candidate and varies the organization alone. This prevents a default from silently becoming the reason both tests fail. Document any required default, and avoid shared mutable nested objects when a builder makes copies.

A builder prepares input; it does not prove that a RAP validation was triggered or that database authorization works. Exercise the relevant behavior or service separately when those contracts matter. Use deterministic synthetic values and clean up any data persisted by integration tests.

## Short technical specification

- **Pattern** · Test Data Builder
- **Default** · valid synthetic object
- **Overrides** · named and minimal
- **Output** · independent value
- **Sensitive input** · prohibited.

**Where it fits:** Use with ABAP Unit and pure policy classes. For RAP, unit-test delegated domain logic separately from behavior pool integration; fixtures alone do not verify the behavior implementation.

**Where it fails:** Avoid an elaborate builder when simple VALUE #( ) initialization is already clear.

## Acceptance tests

- [ ] Two builds do not share mutable data.
- [ ] Default fixture satisfies its documented invariants.
- [ ] One override changes exactly one business condition.
- [ ] Test data contains no real customer or project identifiers.

## Distinguish it from similar patterns

A Builder creates test values. A Fake implements a test dependency. A Stub returns controlled responses.

## Scope, sources and limitations

- [Object Mother — Martin Fowler (related testing pattern)](https://martinfowler.com/bliki/ObjectMother.html)
- [SAP Clean ABAP — testing guidance](https://github.com/SAP/styleguides/blob/main/clean-abap/CleanABAP.md)

This independent educational example uses synthetic scenarios and does not claim official SAP endorsement. The example has not been compiled or tested in an SAP runtime.

[Specification eligibility example](/atlas/sap/development-patterns/specification/) · [Thin RAP validation handler](/atlas/sap/development-patterns/thin-rap-handler/) · [Back to the pattern library](/atlas/sap/development-patterns/)
