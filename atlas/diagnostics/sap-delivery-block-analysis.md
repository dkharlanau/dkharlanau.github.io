---
layout: default
title: "SAP Delivery Block Analysis"
description: "Locate a delivery block in SAP Sales and check its effect on the order and subsequent delivery before changing the document."
permalink: /atlas/diagnostics/sap-delivery-block-analysis/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Delivery control
concept_type: diagnostic guide
sap_area: "SD delivery"
business_process: Order to cash
status: reviewed
verified: true
review_method: agent_source_review
level: 2
last_reviewed: 2026-12-12
last_modified_at: 2026-12-12
author: Dzmitryi Kharlanau

tags:
  - order-to-cash
  - sap-sd
  - diagnostics
  - delivery
related:
  - /atlas/diagnostics/sap-incompletion-procedure-diagnostics/
  - /atlas/diagnostics/sap-sales-order-block-diagnosis/
  - /atlas/diagnostics/sap-credit-management-diagnostics/
  - /atlas/concepts/order-to-cash/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Delivery Block Analysis</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP delivery block analysis</h1>
    <p class="note-subtitle">A first-pass structure for understanding why a sales order cannot create a delivery.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>A sales order can be due for delivery but still fail a delivery-creation run. A delivery block is one possible explanation. Start with the affected order, item and schedule line, and capture the processing message before changing anything.</p>
    <h2>Locate the delivery-block problem</h2>
    <p>Inspect the delivery block at the order header and on the affected schedule line. In SAP's documented ERP 6.0 EHP8 process, a header block is effective for a delivery type when the block is assigned to that delivery type in configuration. A schedule-line block works independently of that assignment. This distinction is from the documented classic ERP process; check your edition and configuration. SAP describes this distinction in its <a href="https://help.sap.com/docs/SAP_ERP_SPV/072e1e902dfa4546970c7966a47c42da/571bbf53d25ab64ce10000000a174cb4.html?version=6.18.24">ERP 6.0 EHP8 delivery prerequisites</a>.</p>
    <p>If the delivery already exists, inspect its own shipping and processing statuses rather than assuming that the order's delivery block explains the later problem. SAP lists delivery, credit and shipping issues separately in its <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/036d7e70b0814326b582d50f8f256799.html">sales order fulfillment analysis</a>.</p>
    <h2>Diagnostic sequence</h2>
    <ol>
      <li>Record the order, item, schedule line, expected delivery date and exact message or collective-processing log. Check document flow for an existing or partial delivery.</li>
      <li>Record the block reason and where it appears. Determine whether it was assigned manually or by a process, and ask its owner what condition must be met for release.</li>
      <li>Review other prerequisites separately: due dates, confirmed quantity, incompletion and any relevant credit or compliance status. A cleared block does not establish that all other checks have passed.</li>
      <li>For a header block that does not behave as expected, have an authorized configuration specialist inspect its assignment to the intended delivery type. Do not change configuration merely to force an individual order through.</li>
      <li>After the responsible owner approves any release and the authorized user acts, retry the affected scope under local procedures. Confirm the delivery, quantity and remaining open items; record any new message.</li>
    </ol>
    <h2>Example</h2>
    <p>In a synthetic order, the first item has a delivery while a second item remains open. The processing log identifies a hold on the second item's schedule line. The analyst records the reason and asks the team that owns the hold whether the condition has been met. After an approved release, the team checks the retry result and confirms that no duplicate delivery was created. The example illustrates a decision path; it does not predict a particular system response.</p>
    <h2>Handoff and limitations</h2>
    <p>Share the relevant document and item identifiers, block reason and level, processing message, expected next step, owner and decision. Screens, authorization and behavior vary by release and setup. The diagnostic example is synthetic and has not been tested in an SAP system.</p>
    <p>For a cross-functional view of delayed fulfillment and invoicing, see the <a href="/scenarios/delivery-billing-block-order-to-cash-delays/">delivery and billing scenario</a>. For missing required fields, use <a href="/atlas/diagnostics/sap-incompletion-procedure-diagnostics/">incompletion diagnostics</a>.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Order to cash</dd></div>
      <div><dt>SAP area</dt><dd>Sales delivery</dd></div>
    </dl>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-sales-order-block-diagnosis/">SAP Sales Order Block Diagnosis</a></li>
      <li><a href="/atlas/diagnostics/sap-credit-management-diagnostics/">SAP Credit Management Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-delivery-processing-diagnostics/">SAP Delivery Processing Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-returns-processing-diagnostics/">SAP Returns Processing Diagnostics (working draft)</a></li>
      <li><a href="/atlas/concepts/order-to-cash/">Order to Cash</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
