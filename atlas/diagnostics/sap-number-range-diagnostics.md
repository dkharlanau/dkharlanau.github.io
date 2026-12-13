---
layout: default
title: "SAP Number Range Diagnostics"
description: "A conservative diagnostic frame for number range issues in SAP document and master data creation."
permalink: /atlas/diagnostics/sap-number-range-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Master data and MDG
concept_type: diagnostic guide
sap_area: "Number ranges / document creation"
business_process: Master data governance
status: reviewed
verified: true
review_method: agent_source_review
level: 2
last_reviewed: 2026-12-12
last_modified_at: 2026-12-12
author: Dzmitryi Kharlanau

tags:
  - master-data
  - sap-basis
  - diagnostics
  - number-ranges
related:
  - /atlas/diagnostics/sap-master-data-activation-diagnostics/
  - /atlas/diagnostics/sap-business-partner-replication-diagnostics/
  - /atlas/diagnostics/sap-vendor-master-replication-diagnostics/
  - /atlas/diagnostics/sap-customer-master-replication-diagnostics/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Number Range Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP number range diagnostics</h1>
    <p class="note-subtitle">A first-pass structure for finding why a document or master data object cannot be created due to number range problems.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>When SAP cannot create a document or master record because of numbering, identify the exact application, number-range object and interval before proposing a change. A missing number, a rejected external number and an exhausted interval are different observations; each needs different evidence.</p>
    <p>This diagnostic uses SAP ABAP number-range concepts and examples from classic systems and S/4HANA Financial Accounting. Applications can select intervals differently, use subobjects or fiscal years, buffer numbers, or have their own legal and operational requirements. Available tools and access vary by deployment.</p>

    <h2>Start with the observed problem</h2>
    <ul>
      <li><strong>Creation is rejected:</strong> record the exact message, business object, system and client, creation path, date, and the number supplied if external assignment was used. Establish the number-range object and selected interval from application evidence rather than guessing from a generic list.</li>
      <li><strong>An unexpected number appears:</strong> compare the configured assignment method and application selection with the expected object, grouping, subobject or year. First confirm that the expectation applies to this business object and system.</li>
      <li><strong>There are gaps:</strong> check the applicable numbering and legal controls before calling the gap a defect. SAP documents that main-memory buffering can produce gaps and non-chronological assignment; buffering is one possible explanation, not proof of why a particular number is missing.</li>
      <li><strong>Two systems show the same number:</strong> compare the complete business key, source-system identity and integration mapping. The same numeric value is not by itself a duplicate business record or proof that intervals are incorrectly configured.</li>
    </ul>

    <h2>Trace one failed request</h2>
    <p>In this synthetic example, an FI document for company code C1 and fiscal year Y1 is rejected with an interval-related message, while an apparently similar document worked in C2. Do not assume both company codes use the same interval or number status.</p>
    <ol>
      <li>Capture the exact message, company code, fiscal year, document type and entry path. Ask the application owner which number-range object and interval the failing document actually selected. SAP documents that FI intervals can be company-code- and year-specific.</li>
      <li>With authorized display access, inspect the relevant interval, assignment type and status in the correct system, client and applicable subobject or year. Compare the configured endpoints and warning with the application message. A number-range level must be interpreted in the context of buffering and the object's configuration.</li>
      <li>If an external number was supplied, check it against the applicable external interval and the application's own duplicate checks. SAP's documented <code>NUMBER_CHECK</code> example checks interval membership, not whether the number was already used; do not assume that check alone proves uniqueness.</li>
      <li>If a transport or deployment preceded the incident, compare the actual changes, target configuration and application impact with the platform owner. Object definitions, intervals, group assignments and operational number levels are different evidence; do not assume a transport should copy the source system's current counter.</li>
      <li>Have the application, platform and, where necessary, finance or compliance owners agree a controlled correction. Assess other consumers and existing records before any interval, status, assignment-mode or buffer change. Retest the original creation path in an appropriate environment.</li>
    </ol>

    <h2>Read-only starting points and limitations</h2>
    <p>In classic ABAP systems, SAP documents number-range interval maintenance in <code>SNUM</code> and interval storage in <code>NRIV</code>; <code>SNRO</code> is also used for number-range objects in applicable systems. Use only authorized display functions and the application's own diagnostics. These transactions can also maintain configuration, so their availability is not permission to change it. Do not update number-range tables directly.</p>
    <p>Reaching an endpoint does not have one universal outcome: number-range objects can have different rollover settings and application behavior. Likewise, deleting an interval, resetting a counter, switching internal/external assignment, or disabling buffering can affect other processes and audit requirements. None is a generic support repair.</p>

    <h2>Sources and related diagnostics</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/3cb1182b4a184bdd93f8d62e3f1f0741/a71fd35339874308e10000000a174cb4.html">SAP Help: defining FI number ranges</a> — company-code, year and assignment context in S/4HANA 2025 FPS01.</li>
      <li><a href="https://help.sap.com/saphelp_scm700_ehp02/helpdata/EN/55/273946daac4f9fbde13528aeee10c4/content.htm">SAP Help: number-range intervals</a> — internal/external intervals and the limit of the documented membership check.</li>
      <li><a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/5db4c2a406234b6995553939c79da063/4dfc28a2fb884cba8550cf58eed1d5af.html">SAP Help: main-memory buffering</a> — buffered packages, gaps and ordering.</li>
      <li><a href="https://help.sap.com/docs/zdo/guidelines/transports-of-number-range-intervals">SAP Help: transports of number-range intervals</a> — conflict checks in the zero-downtime update context.</li>
      <li><a href="https://help.sap.com/docs/abap-cloud/abap-development-tools-user-guide/editing-number-range-objects">SAP Help: editing number-range objects</a> — buffering and rollover properties in ABAP development tools.</li>
    </ul>
    <p>For a BP created in one system but missing or duplicated elsewhere, continue with <a href="/atlas/diagnostics/sap-business-partner-replication-diagnostics/">Business Partner replication diagnostics</a>. For an MDG request that fails during activation, use <a href="/atlas/diagnostics/sap-master-data-activation-diagnostics/">MDG activation diagnostics</a> and investigate numbering only when the evidence points there.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Master data governance</dd></div>
      <div><dt>SAP area</dt><dd>Number ranges / document creation</dd></div>
    </dl>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-business-partner-replication-diagnostics/">SAP Business Partner Replication Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-vendor-master-replication-diagnostics/">SAP Vendor Master Replication Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-customer-master-replication-diagnostics/">SAP Customer Master Replication Diagnostics</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
