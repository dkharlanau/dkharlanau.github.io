---
layout: solution-study
breadcrumb_label: Supplier invoice intake
study_sections:
  - id: what-problem-is-hidden-in-the-inbox
    label: Invoice triage
  - id: architecture
    label: Systems and ownership
  - id: one-delivery-and-two-files
    label: Matching flow
    exercise: true
  - id: would-i-pay-for-extraction
    label: AI evaluation
  - id: study-title
    label: Practice questions
title: Supplier invoice intake and matching in SAP S/4HANA
description: Plan an accounts payable intake pilot for PDFs and structured invoices. Compare extraction with manual
  entry and test duplicate and receipt exceptions.
permalink: /labs/solution-architecture-bytes/invoice-intake/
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
search_intent: Supplier invoice intake and matching in SAP S/4HANA architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - logistics-p2p
  - ai-evaluation
  - integration-ownership
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Blocking Invoices
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/7870b6531de6b64ce10000000a174cb4.html
  - title: What Is SAP Document AI?
    url: https://help.sap.com/docs/document-information-extraction/document-information-extraction/using-key-features-of-sap-document-ai-workspace
related:
  - /labs/solution-architecture-bytes/electronic-invoicing/
  - /labs/solution-architecture-bytes/offline-goods-receipt/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--invoice-intake.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Electronic invoicing from SAP S/4HANA through Peppol"
    url: "/labs/solution-architecture-bytes/electronic-invoicing/"
  - type: "related_topic"
    title: "Offline warehouse goods receipt with SAP S/4HANA: MDK, CAP or RAP?"
    url: "/labs/solution-architecture-bytes/offline-goods-receipt/"
# ai-discovery-managed:end
---
# Supplier invoice intake and matching in SAP S/4HANA

{% include labs/solution-byline.html %}

The supplier emails a PDF at 09:00 and sends the same invoice through a network at 09:04. The PDF is perfectly legible. Both copies say 50 cases. The warehouse has received 45.
{: .journal-lead}

I would put those three records on the table before a vendor demonstration. Reading “50” correctly solves the easiest part of the problem. We still have to recognise one obligation and find the five cases.

## What problem is hidden in the inbox?
{: #what-problem-is-hidden-in-the-inbox}

I would sample the inbox by supplier and separate structured invoices, repeatable PDFs and irregular scans. Measure minutes spent keying fields, waiting for receipts and resolving commercial disagreements separately. If the delay sits with Receiving, the next investment might be a better [receipt process](/labs/solution-architecture-bytes/offline-goods-receipt/).

For this design the acceptance requirement is one traceable review item across channels. Keep both source files. A file hash catches an exact repeat, while the supplier identity, invoice number, currency and amount identify possible business duplicates. A reviewer handles ambiguous matches and credit notes.

## Can two arrivals represent one liability?
{: #architecture}

Before testing an extraction model, I would send the same invoice by two routes. Can Accounts Payable explain why it opened one review and kept two originals?

{% include labs/solution-architecture.html %}

Change the PDF to 50 cases and the structured file to 50 individual units. A match on vendor and total is now a reason to inspect the pair. Even perfect text extraction cannot settle the supplier’s intended unit.

## One delivery and two files
{: #one-delivery-and-two-files}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">What should happen to the two copies of invoice 52</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Intake</strong><span>PDF and structured file</span><small>Store each original with a separate arrival time and channel reference.</small></li>
    <li><strong>AP worklist</strong><span>One candidate</span><small>Link the likely duplicate to the same review. Show differing fields side by side.</small></li>
    <li><strong>SAP verification</strong><span>50 billed, 45 received</span><small>Compare the PO, receipt and invoice under the configured tolerance and verification rules.</small></li>
    <li><strong>Receiving</strong><span>Five cases open</span><small>Check the dock and the supplier’s delivery evidence. AP documents the agreed resolution before release.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

SAP documents [invoice blocking for variances]({{ page.source_links[0].url }}) in the cited S/4HANA deployment. I would test the actual tolerance settings with the MM consultant. The interface must preserve a payment block through an import retry. Only staff with the appropriate release permission can clear it.

## Would I pay for extraction?
{: #would-i-pay-for-extraction}

[SAP Document AI]({{ page.source_links[1].url }}) offers multiple extraction methods. I would keep a fixed template and keyed entry as comparison options. Split the 100 historical invoices by layout and reserve unseen examples before tuning anything. Record false matches, corrected fields and total reviewer time per document. Averages can conceal one supplier whose decimal separator causes repeated errors.

The costliest failure here is a duplicate that becomes eligible for payment. Keep the model away from release decisions. I would expand the trial only if the AP owner sees time saved after review and can explain the remaining risk on each exception. With three suppliers, evidence for a fourth layout is still missing.
