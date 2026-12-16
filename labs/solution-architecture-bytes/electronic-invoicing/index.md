---
layout: solution-study
breadcrumb_label: Electronic invoicing
study_sections:
  - id: what-evidence-does-finance-need
    label: Local requirements
  - id: architecture
    label: Systems and ownership
  - id: trace-a-rejected-invoice
    label: Delivery flow
    exercise: true
  - id: would-i-roll-this-out-to-a-second-country
    label: Country expansion
  - id: study-title
    label: Practice questions
title: Electronic invoicing from SAP S/4HANA through Peppol
description: Design a one-country pilot for SAP Document and Reporting Compliance and Peppol. Trace rejected invoices,
  correction responsibilities and transport evidence.
permalink: /labs/solution-architecture-bytes/electronic-invoicing/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent editorial review of linked product scope and illustrative decisions. No customer deployment,
  delivery metrics or tenant tests are claimed.
search_intent: Electronic invoicing from SAP S/4HANA through Peppol architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - sales-billing
  - integration-observability
  - lead-evidence
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Submitting Electronic Customer Invoices Using SAP Document and Reporting Compliance, Cloud Edition
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/b8c08e0197454541a11f8d46ef1ab96e/c2d4698378514b6b88d8b17c8c17b178.html?locale=en-US
  - title: Peppol BIS Billing
    url: https://docs.peppol.eu/poacc/billing/3.0/2026-Q4/bis/
related:
  - /labs/solution-architecture-bytes/invoice-intake/
  - /labs/solution-architecture-bytes/enterprise-document-management/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--electronic-invoicing.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Supplier invoice intake and matching in SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/invoice-intake/"
  - type: "related_topic"
    title: "Document management for 65,000 users: architecture and sizing"
    url: "/labs/solution-architecture-bytes/enterprise-document-management/"
# ai-discovery-managed:end
---
# Electronic invoicing from SAP S/4HANA through Peppol

{% include labs/solution-byline.html %}

A buyer calls about invoice 184. Our billing clerk can see it in SAP. The provider can show a transmission receipt. The buyer’s payables team still cannot find it. Which of those facts would you rely on at month end?
{: .journal-lead}

I would ask the clerk to bring the actual response file. The word “sent” can describe a document leaving our application, a provider accepting a payload or a recipient taking delivery. A single green status is a poor way to answer three different questions.

## What evidence does Finance need?
{: #what-evidence-does-finance-need}

The first requirement is a signed decision about the entity, transaction type, applicable profile and correction procedure. The local tax owner must validate those choices and the evidence retention rules. This example assumes a client that has already confirmed a Peppol route for two recipients. It makes no determination about a country’s legal requirements.

SAP describes [electronic customer invoice submission using the Peppol Exchange process]({{ page.source_links[0].url }}) in SAP Document and Reporting Compliance (DRC), cloud edition. I would take a representative invoice and a credit note through the agreed [Peppol BIS Billing rules]({{ page.source_links[1].url }}). Pin the version the recipient uses. Record local extensions separately and rerun the fixtures whenever that version changes.

## What did the recipient actually receive?
{: #architecture}

I would put the buyer’s reply at the end of the diagram, even if that box stays empty. Otherwise a successful transmission can quietly become an assumed acceptance in the receivables report.

{% include labs/solution-architecture.html %}

I would ask the analyst to find both the failed A1 and the corrected A2 from invoice 184. If the monitor overwrites the first result, retain a separate attempt history. A second billing document would make a poor substitute for that history.

## Trace a rejected invoice
{: #trace-a-rejected-invoice}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Where invoice 184 can get stuck</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>S/4HANA Billing</strong><span>Invoice 184</span><small>Retain the billing identity, amount and customer. Restrict correction rights to authorised staff.</small></li>
    <li><strong>Electronic document</strong><span>Validation</span><small>Check the intended participant and profile. Save the rejected field and the applicable rule.</small></li>
    <li><strong>Access point</strong><span>Attempt A1</span><small>Link provider evidence to this attempt. After investigation, send a permitted correction as A2.</small></li>
    <li><strong>Receivables</strong><span>Buyer response</span><small>Record the recipient’s outcome if available. Keep missing business responses visible for follow-up.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

My test uses a recipient identifier in the wrong scheme. Before attempting recovery, establish whether the rejection occurred before delivery and whether a correction requires a new business document. A retry against an unknown outcome risks sending two valid invoices. The original and every response belong in the audit record.

## Would I roll this out to a second country?
{: #would-i-roll-this-out-to-a-second-country}

I would reuse the document references, access controls and support workflow. I would reopen the provider choice, validation set, document types, evidence rules and reporting obligations. The [country rollout example in the research register](/labs/solution-architecture-bytes/market-demand/#md-007) gives a useful comparison for that conversation.

Ask a second integration provider to reconstruct A1 and A2 using only its exported evidence. If neither provider can explain the gap without a support ticket, price the manual reconciliation workload before offering a fixed rollout plan.
