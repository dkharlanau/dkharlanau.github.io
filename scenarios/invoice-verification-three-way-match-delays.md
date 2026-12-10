---
layout: default
title: 'SAP invoice blocked for payment: PO, receipt and invoice checks'
description: Trace a blocked supplier invoice through its purchase order, goods receipts, variance and payment block
  before deciding on release.
permalink: /scenarios/invoice-verification-three-way-match-delays/
scenario_cluster: Process Execution Pain
domain: SAP AMS
subdomain: Procurement finance control
concept_type: business scenario
sap_area: MM invoice verification / three-way match
business_process: Procure to pay
status: reviewed
verified: true
last_reviewed: '2026-12-10'
author: Dzmitryi Kharlanau
tags:
- procure-to-pay
- sap-mm
- invoice-verification
- diagnostics
robots: index,follow
sitemap: true
search_intent: Why is an SAP supplier invoice blocked for payment and how do I check the purchase order, goods receipt
  and invoice?
review_method: agent_editorial_review
expert_context:
  enabled: false
content_updated_at: '2026-12-10'
last_modified_at: '2026-12-10'
source_links:
- title: Blocking invoices
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/7870b6531de6b64ce10000000a174cb4.html
- title: Allocating invoices
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/c46fb6531de6b64ce10000000a174cb4.html
- title: Releasing invoices
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/6d71b6531de6b64ce10000000a174cb4.html
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/scenarios/">Scenarios</a></li><li aria-current="page">SAP invoice blocked for payment: PO, receipt and invoice checks</li></ol></nav>
<article class="section note-detail atlas-page"><header class="note-header"><p class="eyebrow">SAP process scenario</p><h1>SAP invoice blocked for payment: PO, receipt and invoice checks</h1><p class="note-subtitle">Trace a blocked supplier invoice through its purchase order, goods receipts, variance and payment block before deciding on release.</p><div class="atlas-pill-row">{% include atlas/status-badge.html %}</div></header>
<div class="note-body">
<p>If a supplier invoice passes through SAP Business Network, use the <a href="/atlas/sap/sap-ariba-integration-context/">Ariba and Business Network handoff guide</a> to locate the integration boundary.</p><p>A supplier invoice can be posted and still be blocked for payment. Establish that state first. A failed entry, a payment block and a released invoice are different situations, and each needs a different next check.</p>
<h2>Process context and invoice checks</h2>
<ol><li><strong>Identify the block.</strong> Capture the invoice number, item, payment status and displayed blocking reason. SAP documents automatic and manual blocks, including blocks caused by item variances.</li><li><strong>Find the purchase order item.</strong> Compare the supplier, item, order price, unit and invoice reference. Review the order history and later changes.</li><li><strong>Check the receipt context.</strong> Compare the relevant receipt quantities, dates, reversals and units with the invoice. If goods-receipt-based invoice verification applies, establish which receipt the invoice references.</li><li><strong>Understand the control.</strong> Determine which variance or other reason produced the block and who can resolve it. An exceeded upper tolerance can allow posting while blocking payment. The applicable configuration and process determine the result.</li><li><strong>Decide with the owner.</strong> Receiving may need to correct a receipt, purchasing may need to confirm commercial terms, and accounts payable may need supplier clarification. Release according to the local procedure after the reason has been reviewed.</li></ol>
<h2>A worked example</h2>
<p>A synthetic purchase order has 240 units at $7.50 each. The invoice requests payment for 240 units, while the relevant receipt history shows 180. That comparison identifies a quantity difference of 60 units, not its cause. Check whether a later receipt or reversal exists, whether the invoice references the right order item and receipt, and whether the remaining delivery was accepted. A buyer, receiver and accounts payable can then agree on the next step. Do not change a tolerance merely to clear this example.</p>
<h2>What to save for the handoff</h2>
<p>Keep the invoice and PO item identifiers, the block reason, the receipt history with dates and units, and any relevant order changes. Include the supplier’s original invoice or integration payload when it helps explain a mismatch. Remove sensitive data from shared examples. The evidence should show what remains unresolved as well as what was checked.</p>
<h2>Release and recurrence are separate decisions</h2>
<p>A release decision addresses an individual invoice. To investigate repetition, group similar cases by reason and purchasing pattern, then sample the document trail before changing a control. A change to a tolerance can affect invoices beyond the current case and should follow the organization’s approval process.</p>
<p>For the detailed checks, use <a href="/atlas/diagnostics/sap-invoice-verification-diagnostics/">invoice verification diagnostics</a> and <a href="/atlas/diagnostics/sap-three-way-match-diagnostics/">three-way match diagnostics</a>. SAP behavior varies with the release, configuration, invoice process and applicable business controls.</p><h2>Sources</h2><ul><li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/7870b6531de6b64ce10000000a174cb4.html">Blocking invoices</a></li>
<li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/c46fb6531de6b64ce10000000a174cb4.html">Allocating invoices</a></li>
<li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/6d71b6531de6b64ce10000000a174cb4.html">Releasing invoices</a></li></ul>
<p>An AI agent reviewed the decisions and technical claims against the linked SAP documentation on 10 December 2026. The example is synthetic. No live SAP system was tested.</p></div></article>
{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
