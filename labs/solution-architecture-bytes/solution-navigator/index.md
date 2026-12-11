---
layout: default
title: "SAP solution design navigator — choose an implementation approach"
description: "Choose SAP standard, RAP, CAP, integration, workflow or external software by business constraints, ownership, failure risks and practical proof."
permalink: /labs/solution-architecture-bytes/solution-navigator/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-11
last_reviewed: 2026-12-11
review_method: "Agent editorial review of architecture heuristics; conditional design guidance, not product availability guarantees."
search_intent: "How to choose SAP standard RAP CAP BTP integration workflow or external solution architecture"
career_impact: mapped
career_skills: [integration-cleancore, integration-patterns, lead-decision]
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--solution-navigator.json"
semantic_links:
  - type: parent_context
    title: "Solution Architecture Bytes"
    url: "/labs/solution-architecture-bytes/"
  - type: related_topic
    title: "Enterprise architecture tasks"
    url: "/labs/solution-architecture-bytes/tasks/"
  - type: related_topic
    title: "Enterprise solution patterns"
    url: "/labs/solution-architecture-bytes/patterns/"
---

# A solution navigator for enterprise design discussions

A customer rarely asks for a well-defined architecture pattern. More often, someone describes a slow process, an Excel file that has become critical, an interface that is missing, or an approval that keeps going to the wrong person. I want to move from that language to a useful shortlist without pretending to know the customer's landscape.

## Start with the need, not the product

| Requirement | First route | Alternative and trade-off | First proof |
|---|---|---|---|
| Change a screen or field | Standard configuration or supported key-user extension | Developer extension if business logic is missing; additional lifecycle cost | Demonstrate existing roles and released extension points |
| New ERP-owned transaction or worklist | Standard app; evaluate on-stack RAP and Fiori | Side-by-side app if it needs independent data or lifecycle; remote consistency cost | Confirm released business object and write contract |
| Portal for partners | Existing approved product | CAP or non-SAP backend with API facade; more identity and operations | Prove partner isolation and authorized business writes |
| Mobile work without a network | Standard mobile or warehouse app; improve connectivity if feasible | MDK/Mobile Services or native offline stack; synchronization complexity | Disconnect, capture, reconnect, revalidate and recover |
| Data exchange between systems | Existing supported interface and approved iPaaS | SAP Integration Suite, Azure or another approved platform if a gap remains | Show valid mapping, error recovery and ownership |
| Notify many applications | Released events plus approved broker | Polling if latency permits; intermediate states can be lost | Replay, duplicate, missing event and reconciliation |
| Approval or exception handling | Standard workflow, responsibility data | Released agent extension or BPM; risk of duplicated policy and bypass | API and UI negative authorization tests |
| Millions of records | Standard batch and mass maintenance | Staging plus bounded workers; locks, recovery and operating cost | Measure throughput, lock contention and restart |
| External documents | Existing ECM or supported attachments | Independent content service with stable references; retention and access obligations | Test permissions, broken links and restoration |
| Interpret documents or operational evidence | Deterministic rules and extraction baseline | AI assistance with structured output, validation and review | Representative evaluation and no-evidence/unsafe-input tests |

RAP and CAP are development models, not equivalent to a workflow product, broker or document repository. These are candidate routes; verify edition, release, scope, licensing and supported APIs.

## Five gates before recommending a solution

**Process fit.** Is the issue caused by missing functionality, master data, configuration, performance or usability? Demonstrate the nearest standard process with a negative case.

**Ownership.** Identify the authoritative owner for each business object, attribute and state transition. A portal can own a draft while ERP owns the posted order. A cache is not an alternative stock ledger.

**Consistency and latency.** Is the response a current authoritative answer, an accepted request or a projection that may lag? If every transition matters, current-state polling is not a replacement for history.

**Contract and access.** Confirm the released API or extension, actual permissions, identity boundary, network path and field semantics. A technical connection does not establish business authorization.

**Operability.** Define error classification, retry safety, reconciliation, retention, deployment, rollback and operating owner. Do not estimate production delivery before examining the hardest failure.

## A repeatable decision record

| Field | What I would record |
|---|---|
| Outcome | An observable business result and acceptance criteria |
| Hard constraints | Legal, security, residency, latency, platform and process ownership |
| Options | Standard first, one extension and one different route if viable |
| Decision | Why it fits; what would reverse it |
| First proof | Smallest experiment that can disprove the design |
| Effort | Person-day range, assumptions, recurring costs, unknowns and owner |

For example, a salesperson wants to change orders in a new application. If online access to the same ERP process is sufficient, evaluate standard Fiori before custom development. If external users or independent app data are mandatory, side-by-side can be justified. If order changes must be captured offline, separate intent capture from ERP acceptance and add recovery. The business outcome changes the architecture.

## Use real requirements to practise

- [Market demand and current projects](/labs/solution-architecture-bytes/market-demand/) — buyer requirements and published project outcomes.
- [Business Request Radar](/labs/solution-architecture-bytes/business-requests/) — reported technical and business problems with candidate solutions.
- [Task catalog](/labs/solution-architecture-bytes/tasks/) — search by recurring requirement.
- [Pattern catalog](/labs/solution-architecture-bytes/patterns/) — compare trade-offs and implementation responsibilities.
- [SAP development architecture](/labs/enterprise-context/development/) — further RAP/CAP context.
- [SAP enterprise integration patterns](/labs/enterprise-context/integrations/) — integration technology decisions.

## Sources

- [SAP Integration Solution Advisory Methodology](https://help.sap.com/docs/integration-suite/sap-integration-suite/sap-integration-solution-advisory-methodology)
- [SAP CAP documentation](https://cap.cloud.sap/docs/)
- [SAP RAP documentation](https://help.sap.com/docs/abap-cloud/abap-rap/abap-restful-application-programming-model?source=redirect)
- [Azure architecture patterns](https://learn.microsoft.com/azure/architecture/patterns)

These references support the underlying technologies and concepts. The navigator is my conditional decision method; it does not establish a specific product's fit.
