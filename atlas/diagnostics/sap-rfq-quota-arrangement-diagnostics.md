---
layout: default
title: "SAP RFQ and Quota Arrangement Diagnostics"
description: "A conservative diagnostic frame for RFQ, quotation, quota arrangement, and source split issues in SAP."
permalink: /atlas/diagnostics/sap-rfq-quota-arrangement-diagnostics/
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
last_reviewed: 2026-12-12
last_modified_at: 2026-12-12
review_method: agent_source_review
level: 2
author: Dzmitryi Kharlanau
tags:
  - diagnostics
  - sap-ams
  - quota-arrangement
related:
  - /atlas/diagnostics/sap-source-determination-diagnostics/
  - /atlas/diagnostics/sap-purchasing-info-record-diagnostics/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP RFQ and Quota Arrangement Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP RFQ and quota arrangement diagnostics</h1>
    <p class="note-subtitle">Separate supplier quotation handling from source assignment and quota-based planning.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <h2>The problem: two sourcing questions, two document trails</h2>
    <p>A request for quotation (RFQ) asks suppliers for offers; a quota arrangement is a source-determination mechanism for a material and plant. A quotation issue and an unexpected quota assignment may involve the same suppliers, but one does not prove the cause of the other. First identify the failed action, document, material, plant, date, source and expected result.</p>
    <p>SAP describes creating an RFQ directly or with reference to an existing document such as a requisition. Follow the RFQ, supplier quotation and any resulting contract or purchase order in the process actually used. A valid supplier offer is not automatically proof that a purchasing info record was created or updated, or that a later PO must use that price. See <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/797eb65334e6b54ce10000000a174cb4.html?locale=en-us">SAP Help: Issuing RFQs and Obtaining Quotations</a>.</p>

    <h2>When quotation or price handling is unexpected</h2>
    <ol>
      <li>Record the requisition or RFQ item, supplier, purchasing organization, quantity, unit, currency, dates and exact message. Check the creation path and status before assuming a missing master-data field.</li>
      <li>Compare the quotation's validity and conditions with the source and dates on the actual follow-on document. Determine whether the process created a contract, PO or info record, and inspect that document's own pricing evidence.</li>
      <li>For a missing or unexpected supplier, trace the source determination used at the relevant step; do not assume that a quotation automatically overrides or populates a quota arrangement. See <a href="/atlas/diagnostics/sap-source-determination-diagnostics/">source determination diagnostics</a> and <a href="/atlas/diagnostics/sap-purchasing-info-record-diagnostics/">purchasing info record diagnostics</a>.</li>
    </ol>

    <h2>When a quota result looks wrong</h2>
    <p>Identify whether the decision occurred during MRP or outside MRP, and check the material, plant, delivery date, valid arrangement, eligible sources, quotas and relevant history. SAP documents different behavior for source determination outside MRP and splitting within MRP. In the documented non-MRP case, the lowest quota rating is selected; a single requisition is not necessarily divided in the stated percentages. In MRP, splitting depends on the applicable lot-sizing and minimum-split settings. See <a href="https://learning.sap.com/courses/sourcing-in-sap-s4hana/controlling-source-determination-with-quota-arrangements">SAP Learning: quota arrangements</a>.</p>
    <p>For example, a buyer expects every requisition to be divided 60/40 between two suppliers, but one manually created requisition is assigned entirely to one supplier. That observation alone does not prove the quota was ignored. Check whether the documented non-MRP selection applies, the ratings at that time and the eligibility of each source. This scenario is constructed; actual distribution over time depends on the process and history.</p>
    <p>Source-determination priority also depends on the process. SAP describes a valid quota arrangement before a source list in its documented automatic MRP and manual-requisition examples. Do not claim that a source list or info record universally overrides a valid quota; inspect the actual configuration, inputs and any enhancement. See <a href="https://learning.sap.com/courses/sourcing-in-sap-s4hana/outlining-source-determination">SAP's source-determination comparison</a>.</p>

    <h2>Safe handoff</h2>
    <p>Capture the document and item, material, plant, purchasing organization, delivery date, source-selection method, quota and relevant allocation history, expected versus actual result and exact message. Compare like-for-like decisions at the same stage. The buyer and master-data owner should approve any quota, source-list or condition change after assessing other affected materials and documents; avoid changing percentages to force a single result.</p>
    <p>This guide concerns SAP purchasing examples; strategic sourcing, supplier-network integration and release-specific applications may follow different flows.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Procure to pay</dd></div>
      <div><dt>SAP area</dt><dd>MM purchasing</dd></div>
    </dl>
    </details>
  </aside>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
