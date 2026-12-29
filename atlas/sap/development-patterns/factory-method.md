---
layout: default
title: "Simple Factory and Factory Method in ABAP | Design Guide"
description: "Choose and construct an ABAP command implementation safely, and distinguish a simple factory from Factory Method."
permalink: /atlas/sap/development-patterns/factory-method/
author: "Dzmitryi Kharlanau"
status: reviewed
verified: true
review_method: agent_source_review
level: 2
robots: index,follow
sitemap: true
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
search_intent: "How to select ABAP implementations using a factory"
hide_global_cta: true
tags: [sap, abap, rap, cap, design-patterns, software-architecture]
related:
  - /atlas/sap/development-patterns/
  - /labs/enterprise-context/development/
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/atlas/">Atlas</a></li><li><a href="/atlas/sap/development-patterns/">Development Patterns</a></li><li aria-current="page">Factory Method</li></ol>
</nav>

# Simple Factory and Factory Method

*Creational design* — **Centralize creation of interchangeable implementations while keeping the caller on a shared contract.**

[← Return to the pattern library](/atlas/sap/development-patterns/)

## The situation

An inbound processor instantiates concrete CreatePartnerCommand and ChangePartnerCommand classes in several code branches. A new operation forces the caller to know even more implementation details.

## Classes and responsibilities

- ZIF_BP_COMMAND — shared executable contract.
- ZCL_BP_COMMAND_FACTORY — named creation operation.
- ZCL_CREATE_BP_COMMAND / ZCL_CHANGE_BP_COMMAND — concrete classes.
- ZCL_BP_INBOUND_PROCESSOR — only knows the interface.

## Apply it in four steps

1. Normalize the requested operation before construction.
2. Resolve from an allowlisted mapping rather than arbitrary class names in customizing.
3. Inject dependencies into the returned implementation.
4. Unknown modes must produce an explicit error; factory construction never writes data.

## Illustrative implementation

```abap
DATA(command) = command_factory->create_for(
  iv_operation = is_intent-operation ).

DATA(result) = command->execute( is_intent ).

"Factory returns REF TO ZIF_BP_COMMAND.
"The factory creates; the command executes.
```

`Z*` objects and data types are illustrative placeholders; this is a pattern sketch, not a copy-paste production implementation. Confirm syntax, available released APIs and runtime contracts in your target system.

## What this factory does

For the hypothetical inbound processor, the factory accepts normalized `CREATE` or `CHANGE` and returns the corresponding implementation of `ZIF_BP_COMMAND`. An unknown value stops processing with an explicit error. The factory does not take a class name from a message or execute business updates while choosing an implementation. The caller must still authorize and execute the operation in the correct transaction.

This parameter-driven selection is commonly called a simple factory. In the classic Factory Method pattern, a creator defines a creation method that subclasses can override to choose the concrete product. Both can return a common interface, but the subclass-based variation is useful only when that extension point solves a real problem. Do not introduce a hierarchy merely to rename a small selection method.

## Short technical specification

- **Pattern** · simple factory
- **Factory** · `CREATE_FOR(operation)`
- **Output** · `REF TO ZIF_BP_COMMAND`
- **Unknown operation** · error
- **Construction side effects** · none.

**Where it fits:** Works well in ABAP OO. RAP implementations must still obey framework transaction constraints. CAP can map service actions to injected implementation classes/functions without making a framework hook itself a factory.

**Where it fails:** Avoid an elaborate factory hierarchy if one stable concrete class exists.

## Acceptance tests

- [ ] Every supported operation resolves deterministically.
- [ ] Unsupported operation is rejected.
- [ ] Injected dependencies are supplied to new instances.
- [ ] Factory creation is free of business updates.

## Distinguish it from similar patterns

A simple factory chooses a product using input such as an operation. Factory Method varies creation through creator subclasses. Abstract Factory groups creation of related products. The [Command draft](/atlas/sap/development-patterns/command/) carries the operation to execute; a factory only constructs or supplies it.

## Sources and constraints

- [Factory Method — Refactoring.Guru](https://refactoring.guru/design-patterns/factory-method)
- [Factory comparison — Refactoring.Guru](https://refactoring.guru/design-patterns/factory-comparison)
- [SAP Clean ABAP — dependency injection and constructors](https://github.com/SAP/styleguides/blob/main/clean-abap/CleanABAP.md)

This independent educational example uses synthetic scenarios and does not claim official SAP endorsement. The code is illustrative and has not been compiled or tested in an SAP runtime.

[Back to the pattern library](/atlas/sap/development-patterns/)
