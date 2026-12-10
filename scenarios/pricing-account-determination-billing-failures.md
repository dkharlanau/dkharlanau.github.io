---
layout: default
title: 'SAP billing error: pricing or account determination?'
description: Separate a missing pricing condition from a billing document that cannot transfer to accounting. Follow
  the evidence before changing configuration.
permalink: /scenarios/pricing-account-determination-billing-failures/
scenario_cluster: Process Execution Pain
domain: SAP AMS
subdomain: Pricing and billing control
concept_type: business scenario
sap_area: SD pricing / FI account determination
business_process: Order to cash
status: reviewed
verified: true
last_reviewed: '2026-12-10'
author: Dzmitryi Kharlanau
tags:
- order-to-cash
- sap-sd
- pricing
- billing
robots: index,follow
sitemap: true
search_intent: How do I diagnose whether an SAP billing problem comes from pricing or revenue account determination?
review_method: agent_editorial_review
expert_context:
  enabled: false
content_updated_at: '2026-12-10'
last_modified_at: '2026-12-10'
source_links:
- title: Condition technique and pricing
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/d69fbe532789b44ce10000000a174cb4.html
- title: Analyzing account determination errors
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/ed84b70c199d4470ae2e5ccb93b2e45b/a570b6535fe6b74ce10000000a174cb4.html
- title: Manage billing documents
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/d2185b549a8c8e4ce10000000a4450e5.html
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/scenarios/">Scenarios</a></li><li aria-current="page">SAP billing error: pricing or account determination?</li></ol></nav>
<article class="section note-detail atlas-page"><header class="note-header"><p class="eyebrow">SAP process scenario</p><h1>SAP billing error: pricing or account determination?</h1><p class="note-subtitle">Separate a missing pricing condition from a billing document that cannot transfer to accounting. Follow the evidence before changing configuration.</p><div class="atlas-pill-row">{% include atlas/status-badge.html %}</div></header>
<div class="note-body"><p>A billing problem can begin before an invoice exists, or after the billing document is created when it is transferred to accounting. Start with the exact document and message. A missing sales price and a missing revenue account may both delay billing, but they call for different evidence and different owners.</p>
<h2>Find the stage that failed</h2>
<ul><li><strong>No billing document.</strong> Read the billing creation log and check whether the reported issue concerns pricing, an incomplete source document, a block, or another rule. Do not assume a G/L account is the cause.</li><li><strong>Billing document exists, accounting entry missing.</strong> Check its transfer status and message. SAP also describes billing documents that are not relevant for accounting, so confirm that an accounting entry is expected for this document type.</li><li><strong>Accounting entry exists, account is unexpected.</strong> Compare the posted account with the approved business expectation and the billing item. A successful posting alone does not prove that the account was appropriate.</li></ul>
<h2>When a pricing condition is missing</h2>
<p>Inspect the pricing result for the affected item and date. Identify the condition type, the determination result, and the inputs used for the document. Where the condition type uses an access sequence, pricing analysis can show which accesses were attempted. Check the relevant condition record, its validity and key values against the actual document. Some condition types are manual or use other sources, so a missing condition record is not a universal explanation.</p>
<h2>When account determination fails</h2>
<p>Start with the billing item and transfer message. Check the payer and product account assignment groups in the billing document, then inspect the account determination analysis and the relevant configuration with the responsible finance and sales owners. SAP documents that missing assignment groups or account determination settings can cause errors. Use the configured key combination and access sequence in the actual system instead of assuming that every implementation uses the same fields.</p>
<h2>Solution approach in a worked example</h2>
<p>A synthetic billing document for one product is created, but no journal entry appears. The transfer message identifies account determination. The payer group is present while the item’s product account assignment group is blank. Compare the billing item with the applicable product master and determine when the value was copied. Confirm the approved correction and release procedure with the process owner, then verify the resulting journal entry. A missing sales price would require a separate pricing investigation.</p>
<h2>SAP touchpoints and evidence for the handoff</h2>
<ol><li>Record the document number, item, time, message and whether an accounting entry exists.</li><li>Save the pricing analysis or account determination analysis for the affected item, with the inputs and access that were actually used.</li><li>Assign the decision to the owner of the commercial condition, master data, account configuration or posting issue.</li><li>After an authorized correction, verify the resulting billing and accounting documents. Check for an existing entry before any repeated action.</li></ol>
<p>For broader process context, see the <a href="/labs/enterprise-context/billing/">billing workspace</a> and the <a href="/labs/enterprise-context/pricing/">pricing workspace</a>. Exact screens, determination rules and release behavior depend on the SAP edition and the configuration.</p><h2>Sources</h2><ul><li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/d69fbe532789b44ce10000000a174cb4.html">Condition technique and pricing</a></li>
<li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/ed84b70c199d4470ae2e5ccb93b2e45b/a570b6535fe6b74ce10000000a174cb4.html">Analyzing account determination errors</a></li>
<li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/d2185b549a8c8e4ce10000000a4450e5.html">Manage billing documents</a></li></ul>
<p>An AI agent reviewed the decisions and technical claims against the linked SAP documentation on 10 December 2026. The example is synthetic. No live SAP system was tested.</p></div></article>
{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
