---
layout: default
title: "SAP MRP Exception Diagnostics"
description: "Diagnostic guide for SAP MRP exception messages, planning run failures, and material availability issues in production and procurement planning."
permalink: /atlas/diagnostics/sap-mrp-exception-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Planning and MRP
concept_type: diagnostic guide
sap_area: "MM / PP MRP"
business_process: Material requirements planning
status: reviewed
verified: true
last_reviewed: 2026-12-12
last_modified_at: 2026-12-12
author: Dzmitryi Kharlanau
review_method: agent_source_review
level: 2
robots: index,follow
sitemap: true
tags:
  - mrp
  - sap-mm
  - sap-pp
  - planning
  - diagnostics
related:
  - /atlas/diagnostics/sap-purchase-requisition-diagnostics/
  - /atlas/diagnostics/sap-purchase-order-creation-diagnostics/
  - /atlas/diagnostics/sap-reservation-diagnostics/
  - /atlas/diagnostics/sap-stock-transfer-diagnostics/
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP MRP Exception Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP MRP exception diagnostics</h1>
    <p class="note-subtitle">Investigate an exception against the material, planning scope, supply and demand that produced it.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <h2>Read the planning problem in context</h2>
    <p>An MRP exception highlights a planning situation that may need attention. Capture the complete message, the MRP element it belongs to, its dates and quantities, and the planning run or view in which it appeared. It is a prompt to investigate, not proof that the material master is wrong. SAP notes that exception messages are associated with individual planning elements and that only the most important may be retained when several apply. See <a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/af9ef57f504840d2b81be8667206d485/0798b6535fe6b74ce10000000a174cb4.html">SAP Help: Creation of Exception Messages</a>.</p>

    <h2>Why a shortage may not create a new proposal</h2>
    <p>First inspect existing receipts and requirements in date order. In SAP's documented rescheduling check, MRP can suggest bringing a suitable existing firm receipt forward instead of creating a new proposal. The eligible receipts, horizon and tolerances depend on configuration. Exception 10 is one example of a bring-forward proposal in that documented process; check the actual message and release rather than treating a number as a universal diagnosis. See <a href="https://help.sap.com/docs/SUPPORT_CONTENT/mrp/3138697863.html">SAP's rescheduling explanation</a>.</p>
    <p>For example, suppose demand for 40 units is due on June 10 and a firmed receipt of 40 is due June 14. If the applicable rescheduling check includes that receipt, the plan may request an earlier date rather than create another order. The planner must confirm whether the supplier or production team can actually bring it forward. This is an illustrative scenario, not a recorded case.</p>

    <h2>Investigation actions</h2>
    <ol>
      <li><strong>Set the scope.</strong> Record material, plant, MRP area, planning date, message, element number and expected result. Check whether the screen is the current stock/requirements view or a saved planning result. Availability of MRP lists depends on the planning method and settings; <a href="https://learning.sap.com/courses/consumption-based-planning-and-forecasting-in-sap-cloud-erp/planning-selected-materials-interactively">SAP's MRP Live lesson</a> describes use of the current view.</li>
      <li><strong>Reconcile the timeline.</strong> Compare opening stock, relevant requirements and existing receipts by date and quantity. Identify firmed elements, filters and the specific planning scope. If the requirement is absent, trace its originating document and planning relevance before adjusting material settings.</li>
      <li><strong>Examine the planning inputs.</strong> Review the relevant MRP type, lot-sizing procedure, procurement and special procurement settings, lead times and planning time fence. Establish the applicable planning procedure and firming settings before concluding that a time fence prevented a proposal. For manufactured items, investigate BOM validity when component requirements are missing; do not assume a missing routing always prevents a planned order.</li>
      <li><strong>Check the proposal type and selection.</strong> External procurement does not necessarily mean an immediate purchase requisition. In applicable classic planning, creation indicators can request planned orders, requisitions, or requisitions within the opening period. Check the run settings and any applicable planning controls alongside the material data. <a href="https://help.sap.com/docs/SAP_ERP_SPV/66326f67e0e1416d83c0fdfa4060189d/4098b6535fe6b74ce10000000a174cb4.html?locale=en-US&amp;state=PRODUCTION&amp;version=6.18.22">SAP's creation-indicator documentation</a> gives the options.</li>
      <li><strong>Inspect the run evidence.</strong> When multiple materials are affected, compare the selected plant, MRP area, run type, job log and any processing errors. If a new planning run is needed for diagnosis, coordinate it with the planner: a productive run can change proposals. Preserve the original evidence first.</li>
    </ol>

    <h2>From proposal to procurement</h2>
    <p>A planned order and a purchase requisition are different planning documents. For external procurement, a planned order can be converted to a requisition; Purchasing can then create a purchase order from the requisition. Conversion and approval depend on the process and system setup. ME59N concerns automatic purchase-order creation from requisitions, not conversion of a planned order into a requisition. See <a href="https://help.sap.com/docs/SAP_ERP/85d3fce10e264972a0155c8b46ecf93b/76bbb853dcfcb44ce10000000a174cb4.html">SAP's planned-order conversion guidance</a> and <a href="https://help.sap.com/docs/SUPPORT_CONTENT/spmm/3362167730.html">ME59N troubleshooting</a>.</p>
    <p>Useful evidence includes the message text, date and element; a dated stock/requirements snapshot; planning-run parameters and log; relevant material settings; and the expected business outcome. Coordinate changes to planning settings, dates or orders with the responsible planner and purchasing or production team. See also <a href="/atlas/diagnostics/sap-purchase-requisition-diagnostics/">purchase requisition diagnostics</a> and <a href="/atlas/diagnostics/sap-reservation-diagnostics/">reservation diagnostics</a>.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Material requirements planning</dd></div>
      <div><dt>SAP area</dt><dd>MM / PP MRP</dd></div>
    </dl>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-purchase-requisition-diagnostics/">SAP Purchase Requisition Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-purchase-order-creation-diagnostics/">SAP Purchase Order Creation Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-reservation-diagnostics/">SAP Reservation Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-stock-transfer-diagnostics/">SAP Stock Transfer Diagnostics</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
