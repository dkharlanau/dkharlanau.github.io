---
layout: default
title: "SAP Physical Inventory Diagnostics"
description: "A conservative diagnostic frame for physical inventory count and adjustment issues in SAP."
permalink: /atlas/diagnostics/sap-physical-inventory-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Inventory management
concept_type: diagnostic guide
sap_area: "MM inventory management"
business_process: Inventory / Logistics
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
  - inventory-management
related:
  - /atlas/diagnostics/sap-material-document-diagnostics/
  - /atlas/diagnostics/sap-movement-types-diagnostics/
  - /atlas/diagnostics/sap-goods-receipt-diagnostics/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Physical Inventory Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP physical inventory diagnostics</h1>
    <p class="note-subtitle">A first-pass structure for finding why a physical count does not match system stock or why an inventory difference cannot be posted.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>A physical count difference is a comparison between an observed quantity and the book quantity relevant to the inventory document. Before explaining a discrepancy, confirm the exact material, plant, storage location, stock category, unit and batch or special-stock context where applicable. A current stock display is not automatically the book quantity used for an earlier count.</p>
    <p>This guide addresses physical inventory in SAP S/4HANA Inventory Management. Warehouse-managed counts, valuation, period controls and available apps depend on the deployment and process. It is a diagnostic frame, not an instruction to post adjustments.</p>

    <h2>Separate the observed problem</h2>
    <ul>
      <li><strong>Count differs from book quantity:</strong> compare the count document, count time, relevant book quantity, unit and stock scope. Then examine movements and counting evidence; a difference is not proof of a bad count.</li>
      <li><strong>Difference cannot be posted:</strong> capture the exact message and document/item status. Period, authorization, tolerance and master-data controls are possible branches; the error and process determine which applies.</li>
      <li><strong>Accounting result looks wrong:</strong> identify the material and accounting documents produced by the actual posting and compare the account-determination evidence with the approved process. A quantity difference alone does not identify the account or its owner.</li>
      <li><strong>The count was for the wrong scope:</strong> compare material, location, stock and any batch or special-stock identifiers with the approved inventory plan before changing or replacing a document.</li>
    </ul>

    <h2>Understand book quantity and timing</h2>
    <p>SAP documents a freeze-book-inventory option that keeps the book quantity relevant to an inventory document from changing with later movements. It does not mean that current stock itself is frozen. Whether and when the feature can be used depends on the application and configuration; record the actual document setting and relevant times.</p>
    <p>In this synthetic example, the relevant frozen book quantity is 50 units and the count is 47. Assuming current stock was also 50 and there were no other movements, a later receipt of 5 makes the current stock view show 55, but the documented frozen comparison remains 50 versus 47. The apparent 8-unit difference between the current view and the earlier count is not, by itself, the inventory difference. Confirm the real document's settings and movement history rather than assuming this example applies.</p>

    <h2>Trace the evidence before correction</h2>
    <ol>
      <li>Capture inventory document and item, material, organizational and stock keys, count and entry times, counted quantity and unit, book quantity used, and the exact error or result.</li>
      <li>Inspect the document status and whether book inventory was frozen or adjusted for relevant movements. Compare movement records and timestamps against the actual count procedure, including entries with different posting and entry dates.</li>
      <li>Have the inventory owner investigate unexplained differences. A recount may be appropriate under the count procedure; a movement alone does not prove that a recount is necessary or that the original count is wrong.</li>
      <li>For a failed posting, route the exact message to the relevant inventory, finance or security owner. Do not open periods, select a different posting date, bypass tolerance or post a live adjustment merely to clear the error.</li>
      <li>After an approved correction or posting, reconcile the physical inventory document and any resulting material or accounting documents that are expected for that scenario. A zero difference or a non-valuated case may have different follow-on evidence.</li>
    </ol>

    <h2>Tools and boundaries</h2>
    <p>In the documented classic GUI role, <code>MI03</code> displays a physical inventory document and <code>MI20</code> lists differences. Availability and authorizations vary. Stock and material-document reports can help reconstruct movements, but a present-day stock overview does not establish historical book stock without additional evidence. Use the supported physical-inventory app for the deployment.</p>
    <p>Keep the count record, source snapshot or freeze evidence, relevant movements, approval and final result together. Do not change stock status or accounting settings to force a count to match.</p>

    <h2>Sources and related diagnostics</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8a57feade137489098f59374c06f1e0e/4407b753128eb44ce10000000a174cb4.html">SAP Help: Physical Inventory role</a> — classic transaction purposes.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/91b21005dded4984bcccf4a69ae1300c/4561bd534f22b44ce10000000a174cb4.html">SAP Help: freezing the book inventory balance</a> — S/4HANA on-premise timing example and configuration boundary.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/91b21005dded4984bcccf4a69ae1300c/5161bd534f22b44ce10000000a174cb4.html">SAP Help: posting inventory differences</a> — physical-inventory posting paths and resulting documents.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/24177b5796d40322e10000000a44147b.html">SAP Help: Manage Physical Inventory Documents</a> — cloud app and authorization-dependent display.</li>
    </ul>
    <p>Continue with <a href="/atlas/diagnostics/sap-material-document-diagnostics/">material-document diagnostics</a> for the movement history and <a href="/atlas/diagnostics/sap-movement-types-diagnostics/">movement-type diagnostics</a> when the posting evidence points there.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Inventory / Logistics</dd></div>
      <div><dt>SAP area</dt><dd>MM inventory management</dd></div>
    </dl>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-material-document-diagnostics/">SAP Material Document Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-movement-types-diagnostics/">SAP Movement Types Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-goods-receipt-diagnostics/">SAP Goods Receipt Diagnostics</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
