---
layout: default
title: "SAP Incompletion Procedure Diagnostics"
description: "Diagnose incomplete SAP sales documents by tracing the missing field, incompletion procedure, status consequence, and blocked follow-on step."
permalink: /atlas/diagnostics/sap-incompletion-procedure-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Document completeness
concept_type: diagnostic guide
sap_area: "Sales document incompleteness"
business_process: Order to cash
status: reviewed
verified: true
review_method: agent_source_review
level: 2
last_reviewed: 2026-12-12
last_modified_at: 2026-12-12
author: Dzmitryi Kharlanau
sales_preparation: sales

tags:
  - order-to-cash
  - sap-sd
  - diagnostics
  - master-data
related:
  - /atlas/diagnostics/sap-sales-order-block-diagnosis/
  - /atlas/diagnostics/sap-delivery-block-analysis/
  - /atlas/sap/sap-partner-determination-failures/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Incompletion Procedure Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP incompletion procedure diagnostics</h1>
    <p class="note-subtitle">A saved sales document can still be incomplete. Trace the missing data, the configured consequence, and the first follow-on step that cannot continue.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>A saved sales document can still be incomplete for a later business step. Start with the missing field and its document level, then determine which configured incompletion status is relevant to the blocked action. An incompletion log identifies a missing requirement; it does not by itself explain why the value was missing.</p>
    <p>This guide concerns sales-document incompleteness in SAP S/4HANA. The procedure, status consequences, apps and allowed configuration depend on the document, deployment and release. Some missing information can prevent a document from being saved; do not assume every incomplete document can be saved.</p>

    <h2>Separate the incompletion problem from its consequence</h2>
    <p>An incompletion procedure groups fields to be checked. A status group associated with a check determines which subsequent activities may be affected. A document can therefore be complete for one purpose and incomplete for another. Identify the actual procedure and configured status in the affected system rather than inferring behavior from a status-group number.</p>
    <p>Keep adjacent controls separate. A delivery block is an explicit control; partner determination proposes or requires partners; pricing and credit have their own logic. Incompletion can reveal missing data produced by one of those mechanisms, but the missing-field log is not itself proof that the mechanism failed.</p>

    <h2>Trace one blocked delivery</h2>
    <p>In this synthetic example, a saved order item has no delivering plant, and its incompletion status prevents the expected delivery step under the configured rules. The example assumes that the order could be saved and that the relevant plant check affects delivery; neither is a universal setting.</p>
    <ol>
      <li>Capture the sales document and item, expected follow-on action, exact message, and the missing field and document level shown in the incompletion evidence. Record whether an explicit delivery block or another status is also present.</li>
      <li>Ask the sales-process owner which incompletion procedure applies and which status consequence is configured for the field. In the documented SAP model, the check and the consequence are separate configuration decisions.</li>
      <li>Trace where the correct plant should have come from for this scenario: master data, determination, a reference document, manual entry or an approved extension. Compare a genuinely similar working order before concluding that configuration is wrong.</li>
      <li>Correct the confirmed source through the authorized process. Recheck incompletion and test the intended next step in an appropriate environment. A clear incompletion log does not prove that availability, shipping, credit or other delivery prerequisites are satisfied.</li>
    </ol>
    <p>Do not enter an arbitrary plant or partner to clear the log. If the configuration itself needs change, assess affected document variants and agree regression tests and rollback with the SD owner.</p>

    <h2>Public Edition and classic-system boundary</h2>
    <p>SAP's <em>List Incomplete Sales Documents</em> app can list supported document categories and navigate to the incompletion log in S/4HANA Cloud Public Edition, subject to role and availability. Classic GUI configuration and technical table names are not evidence that the same navigation or database access is provided in Public Edition.</p>
    <p>For technical investigations in a classic-to-S/4HANA transition, SAP's S/4HANA 1610 simplification documentation describes moving the former <code>VBUK</code>/<code>VBUP</code> status fields to corresponding document tables. Verify the target release and supported interfaces before reusing legacy queries; a compatibility or extraction surface may present data differently from physical storage.</p>

    <h2>What belongs in the incident record</h2>
    <p>Keep the document and item, missing field and level, actual log/status, expected follow-on action, relevant configuration context, suspected source of the field, correction and retest result. If the log is clear but delivery still fails, investigate the new first error instead of treating incompletion as the continuing cause.</p>

    <h2>Sources and related diagnostics</h2>
    <ul>
      <li><a href="https://learning.sap.com/courses/implementing-sap-s-4hana-cloud-public-edition-sales-configuration/understanding-the-main-concepts-of-incompleteness_a533af33-a6e6-444e-8a6c-ca1eca40ad6e">SAP Learning: main concepts of incompleteness</a> — Public Edition and differing completion statuses.</li>
      <li><a href="https://help.sap.com/docs/SAP_TREASURY_G-INVOICING/7d8821a6dcc94e8496f75a0606fad865/4fb70e1ff21144b7a048a70aa8ade245.html?version=2.0.0">SAP Help: define incompleteness procedures</a> — a documented configuration example for fields and status groups.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/cc55a1dc97754286be702ed5d3c89a6b.html">SAP Help: List Incomplete Sales Documents</a> — Public Edition app scope and log navigation.</li>
      <li><a href="https://help.sap.com/doc/PRODUCTION/pdfa4322f56824ae221e10000000a4450e5/1610%20000/en-US/SIMPL_OP1610.pdf">SAP S/4HANA 1610 simplification list</a> — the historical SD status-data-model change.</li>
    </ul>
    <p>For another stopping control, see the <a href="/atlas/diagnostics/sap-delivery-block-analysis/">delivery block analysis</a>. For broader Sales context, use the <a href="/labs/enterprise-context/sales-order/">sales order decision map</a>.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Order to cash</dd></div>
      <div><dt>SAP area</dt><dd>Sales document incompleteness</dd></div>
    </dl>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-sales-order-block-diagnosis/">SAP Sales Order Block Diagnosis</a> — broader triage when the first stopping control is not yet known.</li>
      <li><a href="/atlas/diagnostics/sap-delivery-block-analysis/">SAP Delivery Block Analysis</a> — when an explicit delivery block is the evidence.</li>
      <li><a href="/atlas/sap/sap-partner-determination-failures/">SAP Partner Determination Failures</a> — when missing partner data is the likely source of incompleteness.</li>
      <li><a href="/labs/enterprise-context/sales-order/">Sales Order Decision Map</a> — place incompleteness beside item category, schedule line, copy control, and output.</li>
      <li><a href="/labs/enterprise-context/sales-processes/mechanisms/#mec-sd-incomp">Sales Mechanism Library (working draft)</a> — compact mechanism card with configuration surfaces, failure traces, tests, and classic transaction landmarks.</li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
