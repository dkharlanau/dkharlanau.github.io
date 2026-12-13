---
layout: default
title: "SAP Customer and Vendor Master Diagnostics"
description: "Diagnose SAP customer and supplier master issues across sales, purchasing, payments and business partner integration."
permalink: /atlas/diagnostics/sap-customer-vendor-master-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Master data support
concept_type: diagnostic guide
sap_area: SD / MM / FI / BP / CVI
business_process: Cross-process operations
status: reviewed
verified: true
review_method: agent_source_review
level: 2
last_reviewed: 2026-12-13
last_modified_at: 2026-12-13
author: Dzmitryi Kharlanau
tags:
  - master-data
  - diagnostics
  - sap-sd
  - sap-mm
  - business-partner
related:
  - /atlas/data-quality/sap-master-data-quality/
  - /atlas/sap/sap-partner-determination-failures/
  - /atlas/diagnostics/sap-supplier-master-diagnostics/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Customer and Vendor Master Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostics Note</p>
    <h1>SAP customer and vendor master diagnostics</h1>
    <p class="note-subtitle">Distinguish organizational data, document rules, payment controls and synchronization issues before changing a record.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <h2>Begin with the transaction, not the master record</h2>
    <p>A sales-order error, an invoice failure and a payment exception can involve the same business partner, but they do not necessarily have the same cause. Record the exact error, document and item, customer or supplier, company code, sales area or purchasing organization, and the time and action that failed. Compare a working example only when the business process and organizational context are comparable.</p>
    <p>In SAP S/4HANA, Business Partner (BP) is the central entry point for customer and supplier data, with Customer/Vendor Integration (CVI) linking the corresponding objects. Supplier purchasing data and company-code accounting data serve different contexts. Having a BP number does not establish that every required organizational segment is complete. SAP describes the supplier roles and data levels in its <a href="https://learning.sap.com/courses/sap-s-4hana-sourcing-procurement-innovations/working-with-business-partners-in-sap-s-4hana_fbf39423-74f9-4851-bf8b-6a79ebd8cb73">Business Partner lesson</a>. ECC and S/4HANA interfaces, transaction availability and integration paths differ.</p>

    <h2>Choose the right investigation</h2>
    <ol>
      <li><strong>Sales order:</strong> inspect the message or incompletion details, the relevant customer and sales area, and the partner functions in the actual document. A missing field may originate in the master record or in the document or configuration. See <a href="/atlas/sap/sap-partner-determination-failures/">partner determination diagnostics</a> when the problem is a missing or unexpected partner.</li>
      <li><strong>Supplier invoice:</strong> record the exact tax or posting message, invoice and purchase-order context, country and company code. Check the document's tax code and relevant determination and validation rules. Withholding tax data and invoice tax-code determination are distinct topics; a generic claim that a missing vendor tax code caused every MIRO error is not sufficient evidence. Involve the tax and invoice-processing owners. The <a href="/atlas/diagnostics/sap-tax-determination-diagnostics/">tax determination draft</a> provides additional checks and remains subject to SAP and tax-process review.</li>
      <li><strong>Payment proposal:</strong> inspect the actual exception and item selection, due date, payment method, blocks and relevant bank determination. A payment block can apply to an account or an item, and a missing bank detail is only one possible cause. SAP describes <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/3eb1567cf97543c08087efb0936964e6/a84bd953189a424de10000000a174cb4.html">supplier payment control data</a>. Never remove a block or change bank details solely to make a run pass; follow the authorized approval and verification process. For the wider run and dunning distinction, see <a href="/atlas/diagnostics/sap-payment-run-dunning-diagnostics/">payment run and dunning diagnostics</a>.</li>
      <li><strong>BP and customer/supplier inconsistency:</strong> establish the affected object and identifier, source system, intended direction of synchronization, relevant roles, organizational data and actual error log. CVI links and mapping are configuration-dependent; do not rerun synchronization or alter number assignments until the owner has assessed the cause and duplicate risk. SAP describes <a href="https://learning.sap.com/courses/functions-innovations-in-sap-s-4hana-sales/working-with-business-partners_a6b68cce-1d88-41a5-b2c4-513775c98be6">the BP and customer/vendor integration relationship</a>.</li>
    </ol>

    <h2>Example: the same supplier, different purchasing organizations</h2>
    <p>A supplier works on an order for purchasing organization P1, but an order for P2 fails. The first comparison is the full message and the supplier's data for P2, together with the document's plant and source context. A P1 success does not establish that P2 is maintained, and it does not prove that an extension is the only missing prerequisite. This is a constructed example.</p>

    <h2>Controls for sensitive changes</h2>
    <p>Confirm where the record is owned and whether it is distributed from a governance or source system before correcting it locally. Bank and payment details require the organization's independent verification and approval controls. SAP also supports confirmation of configured sensitive master-data changes; such a control may itself explain a payment block. See <a href="https://learning.sap.com/courses/basics-of-customizing-for-financial-accounting-gl-ap-ar-in-sap-s-4hana/managing-business-partners">SAP's dual-control description</a>. Record the evidence and responsible owner; use authorized displays and logs rather than changing a record as a diagnostic test.</p>
    <p>For a deeper supplier-specific trace, continue with <a href="/atlas/diagnostics/sap-supplier-master-diagnostics/">supplier master diagnostics</a>. Country-specific tax requirements, credit controls and deployment-specific interfaces require their own review.</p>
    <p class="disclaimer">This is not official SAP documentation and not a replacement for system-specific analysis.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Cross-process operations</dd></div>
      <div><dt>SAP area</dt><dd>SD / MM / FI / BP / CVI</dd></div>
    </dl>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/data-quality/sap-master-data-quality/">SAP Master Data Quality</a></li>
      <li><a href="/atlas/sap/sap-partner-determination-failures/">SAP Partner Determination Failures</a></li>
      <li><a href="/atlas/diagnostics/sap-supplier-master-diagnostics/">SAP Supplier Master Diagnostics</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
