---
layout: default
title: "Solution Architecture Bytes — SAP S/4HANA design studies"
description: "Explore recurring SAP enterprise tasks, solution patterns, implementation options, trade-offs and practical architecture case studies."
permalink: /labs/solution-architecture-bytes/
author: "Dzmitryi Kharlanau"
content_model: landing_page
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-11
last_reviewed: 2026-12-11
review_method: "Agent editorial review of scope, navigation, and evidence labels; no production experience claimed."
search_intent: "SAP S/4HANA solution architecture case studies and practical implementation examples"
career_impact: none
career_reason: "Navigation and study method; individual architecture cases map to career skills."
tags: [sap-s4hana, solution-architecture, sap-btp, integration, clean-core]
hide_global_cta: true
structured_data:
  type: TechArticle
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes.json"
semantic_links:
  - type: deep_dive
    title: "Enterprise architecture tasks"
    url: "/labs/solution-architecture-bytes/tasks/"
  - type: related_topic
    title: "20 enterprise solution architecture patterns"
    url: "/labs/solution-architecture-bytes/patterns/"
  - type: deep_dive
    title: "Offline warehouse goods receipt"
    url: "/labs/solution-architecture-bytes/offline-goods-receipt/"
  - type: deep_dive
    title: "Enterprise document management for 65,000 users"
    url: "/labs/solution-architecture-bytes/enterprise-document-management/"
  - type: deep_dive
    title: "Market demand and current projects"
    url: "/labs/solution-architecture-bytes/market-demand/"
  - type: deep_dive
    title: "Solution design navigator"
    url: "/labs/solution-architecture-bytes/solution-navigator/"
  - type: deep_dive
    title: "External transport demand integration"
    url: "/labs/solution-architecture-bytes/transport-demand-integration/"
---

# Solution Architecture Bytes

*From a business requirement to a solution we can defend, build and test.*

I want to approach enterprise architecture through specific problems. A warehouse needs to work without Wi-Fi. A supplier sends the same ASN twice. A customer portal needs reliable order status. In each case, the interesting question is not which technology is fashionable, but which design can survive the realities of the process.

My starting point is SAP S/4HANA and logistics. I also want to investigate what can be done outside SAP: mobile frameworks, messaging platforms, open-source software and cloud services. The aim is to develop a practical engineering understanding of the whole solution, including the parts that a functional consultant might normally hand over to another team.

These are independent design studies, not client references. Some use synthetic requirements; others investigate publicly discussed business problems. I separate published product behavior, design assumptions, local experiments and SAP sandbox tests. An estimate is not a quotation and a local mock is not a successful SAP deployment.

## Find a solution by business problem

[**Solution Navigator — choose a viable implementation route**](/labs/solution-architecture-bytes/solution-navigator/) — use business constraints, ownership, released contracts, latency and failure behavior to select standard, on-stack, side-by-side or external approaches.

[**Market Demand — current enterprise projects and RFPs**](/labs/solution-architecture-bytes/market-demand/) — follow real procurement requirements and published implementations; see what is known, what remains open, and how each signal informs the architecture catalog.

[**Task catalog — recurring business requirements**](/labs/solution-architecture-bytes/tasks/) — start with what a customer asks for: mobile work, partner portals, data changes, integration, finance, manufacturing, AI or platform operations. Each task has a standard-first shortlist, linked patterns and a deciding question with a first proof.

[**Pattern catalog — 20 reusable architecture approaches**](/labs/solution-architecture-bytes/patterns/) — understand when a pattern fits, how to implement it, its benefits, its limitations and a concrete enterprise example. A task can combine several patterns; a pattern can solve many different tasks.

The catalog is the main entry point. A worked case goes deeper into implementation and evidence when the decision requires it. Skills develop from solving the tasks rather than from collecting technology names.

## Start with a case

[**01 — Offline warehouse goods receipt with SAP S/4HANA**](/labs/solution-architecture-bytes/offline-goods-receipt/) — compare standard warehouse functionality, online Fiori/RAP, SAP Mobile Services with MDK and CAP, and a non-SAP mobile stack. Follow the scan through to the material document, estimate the work and test duplicate submissions and a lost response.

## Business Request Radar

[**Explore the source-backed business request library**](/labs/solution-architecture-bytes/business-requests/) — 15 sourced decision problems from public SAP Community questions and an ERP procurement document. Compare implementation options, standard fit, risks and the first meaningful test. The source register keeps reported needs separate from proposed solutions.

[**Selective Business Partner replication**](/labs/solution-architecture-bytes/selective-bp-replication/) — field-level change selection, latest-state vs transition history, DRF, Event Mesh, durable delivery and reconciliation.

[**Dynamic invoice approval and the original submitter**](/labs/solution-architecture-bytes/approval-routing-and-identity/) — WBS responsibility rules, trusted human identity across a technical-user integration, four-eyes control and workflow alternatives.

I collect business questions that appear in professional discussions, public procurement requests and published case studies. Instead of copying a post or jumping to a product recommendation, I record what is known, identify missing constraints and investigate competing solutions. Source evidence and design assumptions stay separate. A vendor benchmark is not a guarantee, and a proposed architecture is not an implementation reference.

[**Enterprise document management for 65,000 users**](/labs/solution-architecture-bytes/enterprise-document-management/) — the first request-inspired study. Translate the number of users into concurrency, transaction demand and storage, compare seven platform routes, and design the smallest meaningful proof before committing to a platform. The original question was supplied as a screenshot; the customer details remain unknown.

New requests extend the [task catalog](/labs/solution-architecture-bytes/tasks/) and reuse the [solution pattern library](/labs/solution-architecture-bytes/patterns/). I aim to build practical judgment from unfamiliar problems, not to claim experience I do not have.

[**Transport demand integration: SAP S/4HANA and external TMS**](/labs/solution-architecture-bytes/transport-demand-integration/) — use a current project story to compare standard external planning contracts, BTP and a non-SAP integration platform, with grouping, correction and reconciliation.

## Selected deeper studies — editorial backlog

The following are proposed studies, not completed projects. Each will have a focused question and its own evidence.

| Study | Business problem | Candidate designs to investigate |
|---|---|---|
| 02. Supplier ASN portal | Receive and reconcile advance shipping notices | Standard network/EDI, API or IDoc, CAP portal; duplicate and correction handling |
| 03. External sales-order portal | Give a customer prices and availability without exposing the ERP | Standard commerce capability, CAP facade, released sales and availability APIs |
| 04. Offline proof of delivery | Capture signature, delivery evidence and discrepancies | Standard TM/partner mobile capability, MDK, native mobile app; attachment retention |
| 05. Mobile physical inventory | Count in a disconnected warehouse without overwriting another count | Standard IM/EWM, online Fiori, offline task model; recount and approval |
| 06. Supplier and BP change requests | Govern onboarding and data changes across systems | SAP MDG, workflow, CAP intake, validation and human approval |
| 07. Pricing and quotation workbench | Compare a requested price with authorized conditions | Standard SD pricing, released APIs, RAP or CAP UI; approval and explainability |
| 08. Logistics event hub | Track delivery changes across several consumers | SAP Integration Suite, Event Mesh, Kafka or managed messaging; replay and ordering |
| 09. Exception cockpit | Diagnose failed integration and operational backlogs | Fiori elements/RAP, CAP or external dashboard; read-only AI triage |
| 10. Shop-floor confirmations | Connect a station or sensor to a production process | SAP Digital Manufacturing, edge gateway, MQTT; deduplication and reconciliation |
| 11. Intelligent order intake | Extract order data from a document and validate it | Rules, document extraction, LLM, SAP or external workflow; human release |
| 12. Cross-system access | Enforce different roles for operator, supervisor and integration worker | Identity federation, OAuth/OIDC, scoped roles, business authorization, audit |

## How I study a solution

I start with the transaction and the business consequence. Then I check whether a standard capability already solves it. Only after that do I compare extensions and external applications.

For each substantial case I aim to produce the following:

- A business scenario, assumptions, exclusions, and measurable acceptance criteria.
- A standard-first comparison and an architecture decision record (ADR), with reasons to change the decision.
- Context and sequence diagrams, service and data ownership, API contracts, authorization and operational recovery.
- An implementation work breakdown in person-days, with a range and assumptions; recurring service costs and unknowns remain separate.
- A runnable experiment with synthetic data, test cases, observed output and an explicit limit on what the experiment proves.
- A production checklist: test environments, observability, security, cutover, rollback and ownership after go-live.

A solution can pass a local demonstration and still be a poor production design. I want the evidence to make that distinction visible.

## Evidence levels

| Level | Meaning |
|---|---|
| Design | A documented proposal with assumptions and primary sources |
| Local experiment | A repeatable test outside SAP with published input and output |
| SAP sandbox | A test performed in an identified non-production release and scope |
| Operational evidence | Measured results from a real permitted environment; not inferred from a demo |

The case pages record their actual evidence. No private client data, credentials or proprietary system details are needed.

## Related learning

- [SAP development architecture: RAP, CAP and Clean Core](/labs/enterprise-context/development/)
- [SAP integration and technology](/labs/enterprise-context/integrations/)
- [Decision Design](/ddd/)
- [From Sensor to Enterprise](/labs/industrial-ai/)
- [All learning labs](/labs/)

## Source starting points

- [SAP RAP documentation](https://help.sap.com/docs/abap-cloud/abap-rap/abap-restful-application-programming-model?source=redirect)
- [CAP documentation](https://cap.cloud.sap/docs/)
- [SAP Mobile Services offline OData overview](https://help.sap.com/doc/f53c64b93e5140918d676b927a3cd65b/Cloud/en-US/docs-en/guides/features/offline/overview.html)
