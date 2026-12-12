---
layout: default
title: "SAP invoice approval: routing, identity and four-eyes control"
description: "Design scalable WBS-based invoice approval and preserve the true initiator across ERP integrations; compare standard workflow and extensions."
permalink: /labs/solution-architecture-bytes/approval-routing-and-identity/
case_id: SAB-004
case_revision: 1
solution_scope:
  product: SAP supplier-invoice workflow, Ariba integration and approval identity
  release: Public Edition workflow documentation; target release and connector contract unknown.
  boundary: Documented agent mechanisms do not prove that the original submitter reaches the required control point.
solution_evidence:
  sources: Indexed public requirements and SAP invoice-workflow documentation reviewed.
  local_check: Proposed identity, routing and four-eyes tests; no execution recorded.
  target_system: No invoice integration, recipient rule or authorization test performed.
case_next_check: Can a trusted human submitter reach the correct workflow context and remain separate from the approver?
case_history:
- revision: 1
  date: '2026-12-12'
  change_type: baseline
  summary: Recorded the approval-routing and human-identity study.
  reason: Keep later connector or workflow findings separate from the proposed cross-system control.
  source_commit: a716bb5e5cebf7967a4293ea4fbc58ae6a7bf183
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-12
last_reviewed: 2026-12-11
review_method: "Agent review of indexed public requirements and SAP invoice-workflow documentation; proposed cross-system controls and estimates remain untested."
search_intent: "SAP S/4HANA supplier invoice approval WBS workflow dynamic approver original initiator four eyes"
career_impact: mapped
career_skills: [lead-decision, integration-development, ai-security]
tags: [sap-s4hana, flexible-workflow, supplier-invoice, identity, segregation-of-duties]
hide_global_cta: true
structured_data:
  type: TechArticle
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--approval-routing-and-identity.json"
semantic_links:
  - type: parent_context
    title: "Solution Architecture Bytes"
    url: "/labs/solution-architecture-bytes/"
  - type: related_topic
    title: "Business Request Radar"
    url: "/labs/solution-architecture-bytes/business-requests/"
  - type: related_topic
    title: "Enterprise solution patterns"
    url: "/labs/solution-architecture-bytes/patterns/"
  - type: integrates_with
    title: "SAP enterprise integration patterns"
    url: "/labs/enterprise-context/integrations/"
# ai-discovery-managed:start
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--approval-routing-and-identity.json"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — SAP S/4HANA design studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "parent_context"
    title: "SAP and AI learning labs"
    url: "/labs/"
  - type: "same_domain"
    title: "From a goods movement to an FI posting"
    url: "/labs/enterprise-context/finance-logistics/"
  - type: "same_domain"
    title: "SAP logistics capabilities across the supply chain"
    url: "/labs/enterprise-context/logistics-capabilities/"
  - type: "same_domain"
    title: "Batch master data in SAP S/4HANA"
    url: "/labs/enterprise-context/master-data/batch-master/"
  - type: "same_domain"
    title: "Business Request Radar — enterprise architecture problems and options"
    url: "/labs/solution-architecture-bytes/business-requests/"
source_links:
  - title: "Ariba Invoicing: original submitter and four-eyes approval"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/ariba-invoicing-real-submitter-lost-in-s-4hana-comm-user-4-eyes-approval/qaq-p/14530818"
  - title: "Supplier invoice approval workflow matrix"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/supplier-invoices-approval-wf-matrix/qaq-p/14498379"
  - title: "How to Configure the Flexible Workflow for Supplier Invoices"
    url: "https://help.sap.com/docs/PRODUCT_ID/0e602d466b99490187fcbb30d1dc897c/ff92035b3da94a14a3d2d0faffad564c.html"
# ai-discovery-managed:end
---
# Who should approve an invoice when the creator is a technical user?

A supplier invoice reaches S/4HANA. Its creator is the communication account. The approval rule says that the cost-center owner must not approve an invoice they submitted. The integration works, but a key piece of business context has disappeared.

In another organization, every project has different people responsible for invoice approval. Creating one workflow per WBS element looks like a solution until there are a thousand of them.

These problems have something in common: they are not primarily about drawing a workflow. They are about deciding who has authority to approve a specific business transaction and preserving the information needed for that decision.

## Two reported requirements

1. [SAP Community, 27 November 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/ariba-invoicing-real-submitter-lost-in-s-4hana-comm-user-4-eyes-approval/qaq-p/14530818): a non-PO invoice from Ariba Invoicing must go to the cost-center owner, or to that person's manager if the owner also submitted it. The author reports that the technical user replaces the original submitter in ERP and that their existing agent logic works for locally created invoices.
2. [SAP Community, 7 October 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/supplier-invoices-approval-wf-matrix/qaq-p/14498379): a Public Edition blocked-invoice scenario requires two levels of project approval for approximately 100 projects and 1,000 WBS elements. The author wants to avoid maintaining individual workflows at that scale.

I inspected the indexed public question text; direct opening was unavailable. The requests are separate, not a single customer project. I have not verified their current configurations, attached matrices or final solutions. The examples below are independent design studies.

## Start with the control objective

Ask what action is being approved: creating a parked invoice, posting it, or releasing a posted invoice blocked for payment. These are not interchangeable. A design that controls payment does not necessarily prevent an accounting posting.

The policy needs a named owner, usually finance or internal control. Define who is the business submitter, what constitutes independent approval, what happens when multiple cost centers or WBS elements are assigned, and which delegation rules are allowed. Document whether the business requires two distinct approvers in addition to the submitter.

Never assume that the person logged as the technical creator is the natural person who initiated a transaction in another application.

## Standard-first SAP checks

SAP documents Flexible Workflow for Supplier Invoices in Public Edition, including separate parked-as-complete and blocked-invoice scenarios. Its configuration guide describes:

- recipients based on responsible persons for accounting objects, including cost centers and WBS elements;
- maintaining responsibility assignments, including project managers for WBS elements and manager/worker relationships for applicable recipient rules;
- a released custom-logic option named Determination of Workflow Agents for Supplier Invoice (MRM_WORKFLOW_AGENTS);
- workflow-step authorization checks, configuration of start and step conditions, and workflow administration.

This is evidence that standard recipient mechanisms and an agent extension exist. It is not evidence that the exact Ariba connector passes an original submitter field, that the BAdI can access a particular custom field in the target release, or that every accounting assignment and fallback rule will behave as required.

Test the correct workflow scenario and available accounting-object recipients before implementing a custom matrix. Inspect the BAdI interface and released views in the actual tenant; do not design against unreleased tables or assumed extension fields.

## Three architecture options

| Option | Advantage | Limitation | When to choose |
|---|---|---|---|
| Standard workflow in system of origin or ERP | Smallest number of policy engines; reuse product audit and lifecycle | Exact identity propagation or escalation may not be supported | When the full control and all posting/payment paths can be demonstrated |
| ERP workflow with supported agent-determination extension | Keeps the approval near the invoice and uses business responsibility data | Requires a trusted originator contract, extension maintenance and negative tests | When standard recipients exist but the decision rule does not fit |
| Cross-system orchestration, such as SAP Build Process Automation or approved BPM platform | Can coordinate multiple systems, external evidence and independent workflow lifecycle | More identity, state synchronization and operational complexity; ERP bypass risk | When the control genuinely spans several systems and ERP execution can be gated |

An external workflow is not a security control unless the business transaction cannot bypass it. An approval in a portal must be connected to the actual authorized ERP posting or release path.

## Design A: separate transport identity from business identity

```text
Origin application
  authenticated business submitter
          |
          | approved invoice integration contract
          | source invoice ID + trusted originator reference
          v
Integration service
  communication identity authenticates the transport
  validate source, scope, reference and mapping
          |
          v
ERP invoice and workflow
  resolve originator -> cost-center owner -> manager if required
  enforce independent approval + business authorization
          |
          v
Posting or release at the correct control point
  record approval evidence and invoice version
```

Two identifiers need separate meaning: the service identity authorized to transmit the invoice and the human identity relevant to the business policy. Forwarding an arbitrary username in a custom field does not establish trust. Use a supported source field or approved extension and trusted mapping from source identity to workforce identity. Restrict who can set or change the identity reference; keep an audit link to the original transaction.

If the standard integration cannot carry the required reference and an approved extension cannot make it available to workflow logic, consider enforcing the control in the origin or a separate approved workflow with an ERP gate. Do not invent an Ariba payload or BAdI input.

For asynchronous processing, a user token may expire. Preserve authenticated business context with appropriate integrity and audit controls; do not store long-lived user credentials to impersonate the submitter.

Illustrative policy for the reported single-cost-center case:

| Input | Proposed outcome |
|---|---|
| Submitter A, cost-center owner B | Route to B, after authorization checks |
| Submitter A, owner A, manager C | Route to C if eligible and independent |
| Missing or untrusted originator | Controlled exception; do not auto-approve |
| Manager missing, inactive, or same person | Controlled exception and approved fallback |
| Multiple cost-center owners | Apply an explicitly agreed aggregation policy; do not pick the first item silently |

## Design B: keep workflow structure stable and responsibilities variable

If a thousand WBS elements share the same two-stage approval process, model the stages once. Responsibility assignments are data that can change, not a reason to copy workflow definitions.

Example policy for discussion, not the unpublished customer matrix:

- Level 1: responsible project reviewer, determined from the accounting assignment and an approved responsibility source.
- Level 2: independent financial approver, determined by company code, amount and policy.
- Exception: missing mapping, inconsistent assignments, prohibited self-approval or no eligible recipient.

A standard WBS recipient role may be sufficient for level 1. A released agent rule can handle additional logic if the standard cannot. Store responsibilities in a supported master-data or governed configuration object, not in a hard-coded list of a thousand IDs. Use an external policy service only if the lifecycle and consumers genuinely require it and the integration contract supports it.

For split account assignments, decide whether all responsible parties, one authorized representative, or a threshold-based subset must approve. Record the effective policy version and invoice version. A material change after approval must trigger the agreed re-evaluation policy; a previously approved amount cannot silently authorize a different transaction.

## Risks and required tests

| Risk | Test |
|---|---|
| Integration user treated as business requester | Submit the same business case manually and through the real interface; compare the approval result and audit trail |
| Spoofed originator field | Send invalid identity reference or unauthorized modification; verify rejection |
| Self-approval via delegation | Submit and delegate to the same person; verify an independent reviewer or exception |
| Missing WBS responsibility | Remove a synthetic assignment; verify visible error/fallback rather than auto-release |
| Multiple WBS elements | Test two distinct project owners under the agreed multi-assignment policy |
| Changes after approval | Change amount or accounting assignment; verify reapproval or controlled rejection according to policy |
| Bypass via direct ERP API or UI | Verify restricted posting/release paths and segregation of duties |
| Worker or workflow restart | Verify no duplicate approval or untracked release; monitor failed work items |

The policy can be exercised locally with a simple decision table, but the actual invoice workflow, field propagation, authorization and accounting effects require a permitted ERP sandbox and the relevant Ariba integration. Do not claim compliance from a successful simulation.

## Illustrative delivery plan

Assume an existing workflow environment, one invoice scenario, one company-code family and available test data. Estimates are person-days, not historical measurements.

| Work package | Standard WBS routing | Custom identity and rule design |
|---|---:|---:|
| Discovery and control-policy agreement | 2–3 | 3–5 |
| Standard fit and identity-contract proof | 2–4 | 4–7 |
| Responsibility and workflow configuration | 3–5 | 3–6 |
| Released extension, mapping and error handling | 0 | 6–12 |
| Security and negative tests | 3–5 | 5–9 |
| Deployment, runbook and handover | 2–3 | 3–5 |
| Total | 12–20 | 24–44 |

Separate any external workflow platform, licensing, tenant onboarding, source connector change and large-scale responsibility-data cleansing from this estimate. Do not assume either option meets the requirement until the proof passes.

## The reusable lesson

When a customer asks for a new workflow, I first separate the process states from the variable routing policy. When a system boundary is involved, I separate the technical sender from the human actor. This helps me avoid two common forms of complexity: copying workflows per master-data object and implementing approval rules against the wrong identity.

The same thinking applies to discount approvals, credit release, procurement requisitions and sensitive master-data changes. A useful skill is to design and defend an approval policy that remains effective when the transaction comes through a different channel.

## Sources

- [SAP Community: Ariba Invoicing and four-eyes approval](https://community.sap.com/t5/enterprise-resource-planning-q-a/ariba-invoicing-real-submitter-lost-in-s-4hana-comm-user-4-eyes-approval/qaq-p/14530818)
- [SAP Community: supplier invoice approval matrix](https://community.sap.com/t5/enterprise-resource-planning-q-a/supplier-invoices-approval-wf-matrix/qaq-p/14498379)
- [SAP Help: How to Configure the Flexible Workflow for Supplier Invoices](https://help.sap.com/docs/PRODUCT_ID/0e602d466b99490187fcbb30d1dc897c/ff92035b3da94a14a3d2d0faffad564c.html)

Reviewed 11 December 2026. The design is conceptual; exact extension, integration and workflow behavior in the target release remains to be verified.

[Business Request Radar](/labs/solution-architecture-bytes/business-requests/) · [Pattern catalog](/labs/solution-architecture-bytes/patterns/) · [Task catalog](/labs/solution-architecture-bytes/tasks/)

{% include solution-case-record.html %}
