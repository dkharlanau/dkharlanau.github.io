---
layout: default
title: "Unit of Work and SAP Transaction Boundaries | Design Guide"
description: "Understand local transaction ownership in classic ABAP, RAP and CAP, and where atomicity ends."
permalink: /atlas/sap/development-patterns/unit-of-work/
author: "Dzmitryi Kharlanau"
status: reviewed
verified: true
review_method: agent_source_review
robots: index,follow
sitemap: true
last_modified_at: 2026-12-29
last_reviewed: 2026-12-13
level: 2
search_intent: "How to define SAP transaction boundaries and unit of work"
hide_global_cta: true
tags: [sap, abap, rap, cap, design-patterns, software-architecture]
related:
  - /atlas/sap/development-patterns/
  - /labs/enterprise-context/development/
study_example:
  comparison: true
  anchor: rollback-boundary
  name: What survives a unit of work rollback?
  description: An approval and its audit entry should succeed together. In this example the audit write fails. A rollback
    undoes the approval in the same local transaction. An external notification sent before that failure can still tell someone
    the approval succeeded. Draw the boundary around the writes the transaction owner actually controls.
  citation: https://martinfowler.com/eaaCatalog/unitOfWork.html
  reference: Unit of Work — Martin Fowler, Patterns of Enterprise Application Architecture
  prompt: When does the notification leave?
  mode: trace
  stages: Prepare|Send|Commit
  cases:
  - label: After commit
    at: 0
    finding: The audit failure prevents the commit and the send.
    summary: How do I verify the rollback?
    detail: Force the audit write to fail. Read the approval in a fresh transaction and check that the original state remains.
      The notification test double should record zero sends.
  - label: Before commit
    at: 1
    finding: The notification escaped before the rollback.
    summary: Can another rollback recall the message?
    detail: The recipient may already have acted on it. Check the delivery reference and agree on a correction. For the next
      design, record the intent locally and dispatch it after a successful commit.
  related_example: /atlas/concepts/event-driven-architecture/#outbox-crash
  related_label: Store the notification intent with the business change
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/atlas/">Atlas</a></li><li><a href="/atlas/sap/development-patterns/">Development Patterns</a></li><li aria-current="page">Unit of Work</li></ol>
</nav>

# Unit of Work

*PoEAA / transaction management* — **Coordinate one logical change set at its legitimate transaction boundary.**

[← Return to the pattern library](/atlas/sap/development-patterns/)

## The situation

A developer wants one transaction across changes, so they place COMMIT WORK in a RAP validation. This conflicts with RAP's save protocol and may produce failures that are hard to recover from.

## Classes and responsibilities

- Application service — states the intended operations.
- Persistence adapter — stages writes through supported APIs.
- Transaction owner — classic application LUW or framework-managed transaction.
- RAP runtime — owns its behavior/save sequence.

## Apply it in four steps

1. Name the actual owner of the transaction before coding.
2. In a classic custom service, stage and commit at the documented application boundary when permitted.
3. In RAP, use EML and behavior operations without manual COMMIT/ROLLBACK in handlers.
4. For cross-system work use compensation or messaging patterns; one local transaction cannot make remote services atomic.

## Illustrative implementation

```text
Classic custom application:
  collect changes -> validate -> persist through allowed APIs
  -> commit ONCE at the owning application boundary

RAP behavior handler:
  framework keys -> supported EML/behavior operations
  -> RAP save sequence owns commit / rollback

Never put COMMIT WORK or COMMIT ENTITIES inside RAP handlers.
```

`Z*` objects and data types are illustrative placeholders; this is a pattern sketch, not a copy-paste production implementation. Confirm syntax, available released APIs and runtime contracts in your target system.

{% include study-comparison.html %}

## A boundary to test

Suppose an approval update and a local audit record must succeed together. First establish whether both writes actually participate in the same database transaction. Force the second write to fail in an integration test and check the persisted state after rollback. A mock-based unit test can check orchestration but cannot prove the database transaction or a remote system’s behavior.

CAP Node.js documents automatic transaction handling for service requests, but also warns that synchronized nested transactions are not a distributed atomic transaction: one nested commit can succeed while another fails. For an external notification, consider a [transactional outbox](/atlas/sap/development-patterns/transactional-outbox/) and a recovery owner; delivery and downstream effects still need separate handling. Confirm the runtime, service configuration and specific APIs before promising atomicity.

## Short technical specification

- **Pattern** · Unit of Work
- **Scope** · one local transaction
- **Coordinator** · named runtime owner
- **Failure atomicity** · documented
- **RAP** · no manual commit in handler
- **Cross-system** · not atomic.

**Where it fits:** RAP's BO implementation contract forbids COMMIT WORK, ROLLBACK WORK, EML COMMIT ENTITIES and EML ROLLBACK ENTITIES in handler methods. CAP also manages request transactions; use its transaction facilities rather than ad hoc nested commits.

**Where it fails:** Avoid implementing a new transaction coordinator when SAP's framework already owns the unit of work.

## Acceptance tests

- [ ] A local transaction either succeeds or follows the documented rollback behavior.
- [ ] No lower-layer method hides its own commit.
- [ ] RAP handler code contains no prohibited statements.
- [ ] External failure is not misrepresented as a local rollback.

## Distinguish it from similar patterns

Unit of Work coordinates local state. Outbox protects event intent across publication. Saga coordinates business steps across independent transactions.

## Sources and constraints

- [Unit of Work — Martin Fowler, Patterns of Enterprise Application Architecture](https://martinfowler.com/eaaCatalog/unitOfWork.html)
- [RAP Business Object Contract — SAP Help](https://help.sap.com/docs/abap-cloud/abap-rap/rap-business-object-contract)
- [Restrictions in RAP handlers and savers — SAP Help](https://help.sap.com/docs/abap-cloud/abap-keywords/restrictions-in-rap-handler-and-saver-methods)
- [CAP Node.js transaction management — SAP CAP](https://cap.cloud.sap/docs/node.js/cds-tx)

This independent educational example uses synthetic scenarios and does not claim official SAP endorsement. The illustration has not been tested in an SAP runtime.

## Related guides

[Transactional outbox](/atlas/sap/development-patterns/transactional-outbox/) · [Thin RAP validation handler](/atlas/sap/development-patterns/thin-rap-handler/) · [Back to the pattern library](/atlas/sap/development-patterns/)
