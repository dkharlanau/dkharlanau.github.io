---
layout: default
title: "SAP Consignment Procurement Diagnostics"
description: "Trace consignment issues in SAP MM through special stock, withdrawals and settlement to identify the first inconsistent document."
permalink: /atlas/diagnostics/sap-consignment-procurement-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Procurement and logistics
concept_type: diagnostic guide
sap_area: "MM special procurement"
business_process: Procure to pay
status: reviewed
verified: true
review_method: agent_source_review
level: 2
last_reviewed: 2026-12-12
last_modified_at: 2026-12-12
author: Dzmitryi Kharlanau

tags:
  - procure-to-pay
  - sap-mm
  - diagnostics
  - special-procurement
related:
  - /atlas/diagnostics/sap-purchase-order-creation-diagnostics/
  - /atlas/diagnostics/sap-material-document-diagnostics/
  - /atlas/diagnostics/sap-subcontracting-procurement-diagnostics/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Consignment Procurement Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP consignment procurement diagnostics</h1>
    <p class="note-subtitle">A first-pass structure for finding why consignment stock is not visible, cannot be consumed, or creates wrong liability postings.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <h2>Start with the problem and event</h2>
    <p>In supplier consignment, material is held as supplier-owned stock until it is withdrawn. A receipt into consignment stock is normally not valuated for the customer; a withdrawal for consumption or transfer to company-owned stock creates the relevant liability. Settlement subsequently clears the consignment liability and posts to the supplier account. A missing invoice immediately after a consignment receipt is therefore not, by itself, evidence of a failure. See <a href="https://learning.sap.com/courses/exploring-foundations-of-logistics-invoice-verification-in-sap-s-4hana-cloud-private-edition/executing-supplier-consignment-and-invoicing-plan-settlements">SAP Learning on supplier consignment settlement</a> and <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/6d6fb6531de6b64ce10000000a174cb4.html">SAP’s posting example</a>.</p>

    <h2>Follow the stock and the documents</h2>
    <ol>
      <li><strong>Identify the expected stock.</strong> Record material, plant, storage location, supplier, stock type, quantity and posting date. Compare the stock overview with the receipt document and later movements; a total for the material alone can hide a supplier or location mismatch.</li>
      <li><strong>Inspect the purchase order and receipt.</strong> Check the consignment item category and the receipt's special stock indicator, supplier and quantity. In standard processing, the consignment special stock indicator is K; do not assume that a material-master special procurement key has the same meaning. If the receipt went to company-owned stock, first trace subsequent documents and agree a correction with the process owner.</li>
      <li><strong>Trace the withdrawal.</strong> If stock is visible but a movement fails, compare its supplier, location, quantity and stock status with the attempted posting. Check the exact error and authorizations before proposing a change. A transfer to own stock also counts as a withdrawal; it need not be direct consumption.</li>
      <li><strong>Reconcile liability and settlement separately.</strong> Open the withdrawal's accounting document, then inspect the unsettled withdrawal list and any settlement documents. Compare supplier, dates and selection criteria, and investigate the actual processing message. In SAP's standard example, settlement clears the consignment liability and posts to the supplier account; the receipt does not create that withdrawal liability.</li>
      <li><strong>Check pricing when amounts differ.</strong> Compare the withdrawal date and quantity with the applicable consignment purchasing info record, price unit and conditions. For transfers to own stock, valuation differences can depend on price control; reconcile the actual accounting entries rather than assuming the full amount is an expense. <a href="https://help.sap.com/docs/SAP_ERP/b704a8db767040a08100adc846218964/a65eb6531de6b64ce10000000a174cb4.html">SAP explains the standard transfer posting</a>.</li>
    </ol>

    <h2>Example: a receipt is not a settlement</h2>
    <p>Suppose a supplier delivers 100 units to consignment stock and 20 are later withdrawn. With no other movements, 80 remain in consignment. If the agreed price applicable at withdrawal is $5 per unit and the price unit is one, the illustrative withdrawal value is $100 before tax. The finance team should trace that withdrawal and its liability into settlement; expecting a $500 supplier liability from the receipt alone would confuse receipt with withdrawal. This is a constructed example, not an actual customer case.</p>

    <h2>Useful evidence and tools</h2>
    <p>Depending on the SAP edition and authorizations, use a stock overview such as MMBE, material-document display or movement list, ME13 for the purchasing info record, and MRKO or the corresponding settlement app. Record document numbers, dates, supplier, quantity, valuation, the settlement selection and the complete error. Transaction availability and table access differ by release; use supported displays and reports in the system concerned.</p>
    <p>Do not reverse a receipt or rerun settlement solely because an expected document is missing. Establish the document chain, financial impact and whether a previous run already posted; agree any correction with procurement and finance. <a href="https://learning.sap.com/courses/implementing-sap-s-4hana-cloud-public-edition-sourcing-and-procurement/carrying-out-supplier-consignment-solution-process_c554392e-3ea6-4018-8a44-fe22c83239b6">SAP’s public-cloud process walkthrough</a> describes stock movements and unsettled withdrawals.</p>

    <h2>Scope</h2>
    <p>This guide concerns supplier consignment, where a supplier owns stock at the customer's site. <a href="/atlas/diagnostics/sap-subcontracting-procurement-diagnostics/">Subcontracting</a> is a different process involving components provided for an external manufacturing service. Local configuration, contracts and SAP edition affect the exact posting and settlement steps.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Procure to pay</dd></div>
      <div><dt>SAP area</dt><dd>MM special procurement</dd></div>
    </dl>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-purchase-order-creation-diagnostics/">SAP Purchase Order Creation Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-material-document-diagnostics/">SAP Material Document Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-subcontracting-procurement-diagnostics/">SAP Subcontracting Procurement Diagnostics</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
