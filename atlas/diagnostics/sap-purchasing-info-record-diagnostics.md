---
layout: default
title: "SAP Purchasing Info Record Diagnostics"
description: "Trace missing purchasing sources, unexpected PO prices, and info-record updates in SAP."
permalink: /atlas/diagnostics/sap-purchasing-info-record-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Procurement and logistics
concept_type: diagnostic guide
sap_area: "MM purchasing"
business_process: Procure to pay
status: reviewed
verified: true
review_method: agent_source_review
level: 2
last_reviewed: 2026-12-13
last_modified_at: 2026-12-13
author: Dzmitryi Kharlanau

tags:
  - procure-to-pay
  - sap-mm
  - diagnostics
  - purchasing
related:
  - /atlas/diagnostics/sap-source-determination-diagnostics/
  - /atlas/diagnostics/sap-purchase-order-creation-diagnostics/
  - /atlas/sap/sap-mm-procurement-overview/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Purchasing Info Record Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP purchasing info record diagnostics</h1>
    <p class="note-subtitle">A first-pass structure for finding why a supplier, material, or price relationship is missing or invalid.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>A purchasing info record can hold purchasing data for a supplier and a material or service, including conditions and delivery information. It can be maintained for a purchasing organization, with plant-specific data where relevant. When a purchase order selects the wrong source or price, first identify the actual document context; the info record is one possible input, not a universal explanation.</p>
    <p>This is a first-pass guide to SAP purchasing. Classic SAP GUI transaction examples apply where available and authorized; application and pricing behavior depend on the deployment, release and configuration.</p>

    <h2>Define the purchasing problem before looking for a fix</h2>
    <ul>
      <li><strong>No supplier or agreement is selected:</strong> establish the creation path, material or service, plant, date and purchasing organization. Source determination can consider a quota arrangement, source list, outline agreement or info record depending on the process.</li>
      <li><strong>A supplier is selected but the PO price differs:</strong> inspect the actual source/reference and PO condition details. Compare the expected record or agreement, validity dates, currency, order unit, price unit and relevant organization. A valid source does not by itself prove which price was applied.</li>
      <li><strong>Automatic conversion skips a requisition:</strong> read the conversion log and prerequisites. A missing info record is a hypothesis only if the message or source analysis supports it.</li>
      <li><strong>A price was negotiated but the record is unchanged:</strong> compare the agreement and applicable conditions with the maintained record, and identify the authorized owner and update process.</li>
    </ul>

    <h2>Trace one unexpected price</h2>
    <p>In this synthetic case, a buyer expects supplier S1's price for material M1 in purchasing organization O1 and plant P1, but the saved PO item shows a different amount. Record the PO/item, document creation path, pricing date, currency, quantity and unit, expected amount and evidence for it. Then:</p>
    <ol>
      <li>Inspect the PO item and its source or reference. If the item references a contract, investigate that contract and its conditions before assuming the info record supplied the price.</li>
      <li>Inspect the relevant info record and purchasing-organization/plant data, including category and any deletion indicator. Compare the condition validity with the date actually used in pricing. A condition's validity is not the same as a blanket expiry date for the whole record.</li>
      <li>Compare the condition details on the PO with the expected price, units, scale and currency. Check whether an authorized user changed the document and whether another configured source supplied a value. Do not infer the pricing sequence from one screen alone.</li>
      <li>Check supplier purchasing data and blocks only if the evidence points to supplier eligibility. A supplier block and an info-record deletion indicator are distinct controls; changing either requires the responsible owner's decision.</li>
      <li>After the appropriate owner approves a correction, repeat the original process in an appropriate test environment and compare the new result with the expected conditions.</li>
    </ol>

    <h2>Automatic updates are document-specific</h2>
    <p>SAP documents an Info Update indicator for purchasing documents, but the transferred data depends on the document. In its example, a quotation can transfer conditions and a document reference, while a PO, contract release order or scheduling agreement updates the last-document reference. Contract behavior also depends on whether an info record already exists. Do not assume that saving a PO creates or updates reusable price conditions; inspect the applicable settings and record.</p>
    <p>For classic GUI systems, SAP lists <code>ME13</code> to display an info record and <code>ME14</code> to display its changes. Use the supported application for the deployment and role. Tables and condition records can help an authorized analyst, but a single condition table is not a universal validity index for every configuration.</p>

    <h2>Sources and related diagnostics</h2>
    <ul>
      <li><a href="https://learning.sap.com/courses/sourcing-in-sap-s4hana/working-with-purchasing-info-records">SAP Learning: working with purchasing info records</a> — organizational levels and document-specific updates.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8a57feade137489098f59374c06f1e0e/6e07b753128eb44ce10000000a174cb4.html">SAP Help: maintain purchasing info record</a> — classic transaction purposes.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/ab7fb65334e6b54ce10000000a174cb4.html">SAP Help: creating purchase orders with source determination</a> — possible sources in the documented process.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/af9ef57f504840d2b81be8667206d485/637fb65334e6b54ce10000000a174cb4.html">SAP Help: display purchasing info record by supplier</a> — organizational context and a documented price fallback.</li>
    </ul>
    <p>Use <a href="/atlas/diagnostics/sap-source-determination-diagnostics/">source determination</a> when the supplier or agreement is missing, <a href="/atlas/diagnostics/sap-contract-diagnostics/">purchasing contract diagnostics</a> for a contract reference, and <a href="/atlas/diagnostics/sap-purchase-order-creation-diagnostics/">PO creation diagnostics</a> for the broader save or conversion failure. The longer <a href="/labs/enterprise-context/master-data/purchasing-info-record/">info-record study page</a> remains a working draft.</p>
    <p class="disclaimer">This is not official SAP documentation and does not replace system-specific analysis.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Procure to pay</dd></div>
      <div><dt>SAP area</dt><dd>MM purchasing</dd></div>
    </dl>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-source-determination-diagnostics/">SAP Source Determination Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-purchase-order-creation-diagnostics/">SAP Purchase Order Creation Diagnostics</a></li>
      <li><a href="/atlas/sap/sap-mm-procurement-overview/">SAP Mm Procurement Overview</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
