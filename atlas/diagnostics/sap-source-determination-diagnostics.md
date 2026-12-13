---
layout: default
title: "SAP Source Determination Diagnostics"
description: "A conservative diagnostic frame for source determination failures in SAP procurement."
permalink: /atlas/diagnostics/sap-source-determination-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Procurement and logistics
concept_type: diagnostic guide
sap_area: "MM purchasing"
business_process: Procure to pay
status: reviewed
verified: true
level: 2
last_reviewed: 2026-12-12
review_method: agent_source_review
author: Dzmitryi Kharlanau

tags:
  - procure-to-pay
  - sap-mm
  - diagnostics
  - purchasing
related:
  - /atlas/diagnostics/sap-rfq-quota-arrangement-diagnostics/
  - /atlas/diagnostics/sap-schedule-agreement-diagnostics/
  - /atlas/diagnostics/sap-purchase-order-creation-diagnostics/
  - /atlas/diagnostics/sap-purchasing-info-record-diagnostics/
  - /atlas/sap/sap-mm-procurement-overview/
  - /atlas/maps/procure-to-pay-map/
robots: index,follow
sitemap: true
last_modified_at: 2026-12-12
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Source Determination Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP source determination diagnostics</h1>
    <p class="note-subtitle">A first-pass structure for finding why the system cannot determine a valid supplier for a purchase requisition or order.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <h2>The problem: a source is missing or unexpected</h2>
    <p>A supplier may be eligible in one procurement path but not selected in another. Start with the material, plant, purchasing organization, required date, document and item, exact message, and whether the decision was made in a planning run or during manual processing. A supplier record alone does not establish a valid source for the particular requirement.</p>
    <p>This guide covers first-pass diagnostics for SAP purchasing and MRP. Source priorities, master data, available applications and custom enhancements depend on the process and deployment. A failed automatic PO run can have causes other than source selection, so inspect the run log before changing purchasing data.</p>
    <h2>Compare the decision path</h2>
    <ol>
      <li><strong>Identify the decision.</strong> Capture the requisition item or planning result, the time and input snapshot, the source actually proposed, and the expected supplier or agreement. Distinguish no proposal from a later PO conversion error.</li>
      <li><strong>Inspect eligible sources.</strong> Compare the relevant material, plant, dates and purchasing context with the applicable quota arrangement, source list, contract or purchasing info record. A source can be present but outside the applicable validity or blocked in the relevant process.</li>
      <li><strong>Establish which rules applied.</strong> SAP documents different source-selection flows for planning and manual requisitions. Check actual configuration, quota usage and any enhancement before concluding that one source record must override another. See <a href="https://learning.sap.com/courses/sourcing-in-sap-s4hana/outlining-source-determination">SAP Learning: source determination</a>.</li>
      <li><strong>Separate selection from conversion.</strong> If a source is assigned but an automatic PO was not created, inspect the run and item messages, release state and applicable prerequisites. SAP's <a href="https://help.sap.com/docs/SUPPORT_CONTENT/spmm/3362167730.html">ME59N troubleshooting guide</a> describes examples; no single prerequisite is universal across deployments.</li>
      <li><strong>Correct with the owner.</strong> Ask purchasing and master-data owners to approve any change after assessing other requirements that use the same source. Retest the original path in an appropriate environment and compare the resulting source and document.</li>
    </ol>
    <h2>Illustrative example: a source changes with the date</h2>
    <p>For a fictional material and plant, an agreed source is proposed for a requisition due on 30 June but not for an otherwise comparable requirement due on 1 July. Compare the source records and their validity on those dates, the relevant quota and the exact source-selection process. An expired entry is one possible explanation; without those observations the cause is unknown. Do not extend a contract or alter a source list merely to force the expected result.</p>
    <h2>Display tools and limitations</h2>
    <p>In classic SAP GUI deployments with the relevant authorization, <code>ME03</code> displays a source list, <code>ME13</code> an info record, <code>MEQ3</code> a quota arrangement, and <code>ME53N</code> a purchase requisition. The available apps and authorizations vary by edition. SAP lists these as display functions in its <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8a57feade137489098f59374c06f1e0e/a806b753128eb44ce10000000a174cb4.html">purchasing display role</a>. Do not use a create or change transaction merely to inspect a record.</p>
    <p>Where technical table access is supported and authorized, SAP's <a href="https://help.sap.com/docs/SUPPORT_CONTENT/mrp/3138697807.html">MRP source-determination troubleshooting example</a> describes reading source-list entries from <code>EORD</code>. Table presence is supporting evidence, not proof of eligibility in every application. Avoid generalizing one MRP implementation to every purchasing path.</p>
    <h2>Related decisions</h2>
    <p>Use <a href="/atlas/diagnostics/sap-rfq-quota-arrangement-diagnostics/">RFQ and quota diagnostics</a> when the quotation or quota rating is disputed, or <a href="/atlas/diagnostics/sap-schedule-agreement-diagnostics/">scheduling-agreement diagnostics</a> when the schedule sent to a supplier differs. For a PO conversion failure, continue with <a href="/atlas/diagnostics/sap-purchase-order-creation-diagnostics/">purchase-order creation diagnostics</a>.</p>
    <p>Sources checked 12 December 2026. The example is synthetic and has not been tested in a customer system.</p>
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
      <li><a href="/atlas/diagnostics/sap-purchase-order-creation-diagnostics/">SAP Purchase Order Creation Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-purchasing-info-record-diagnostics/">SAP Purchasing Info Record Diagnostics</a></li>
      <li><a href="/atlas/sap/sap-mm-procurement-overview/">SAP Mm Procurement Overview</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
