---
layout: default
title: "SAP Vendor Master Replication Diagnostics"
description: "A conservative diagnostic frame for vendor master replication issues in SAP, covering BP, supplier, and purchasing organization data flows."
permalink: /atlas/diagnostics/sap-vendor-master-replication-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Master data and MDG
concept_type: diagnostic guide
sap_area: "Vendor master / CVI / replication"
business_process: Master data governance
status: reviewed
verified: true
level: 2
last_reviewed: 2026-06-13
author: Dzmitryi Kharlanau

tags:
  - master-data
  - sap-mdg
  - diagnostics
  - replication
related:
  - /atlas/diagnostics/sap-business-partner-replication-diagnostics/
  - /atlas/diagnostics/sap-cvi-synchronization-diagnostics/
  - /atlas/diagnostics/sap-key-mapping-diagnostics/
  - /atlas/data-quality/sap-master-data-quality/
  - /atlas/diagnostics/sap-bp-relationship-diagnostics/
  - /atlas/data-quality/master-data-governance-failure-modes/
robots: index,follow
sitemap: true
last_modified_at: 2026-12-03
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Vendor Master Replication Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP vendor master replication diagnostics</h1>
    <p class="note-subtitle">A first-pass structure for finding why a vendor was not replicated, arrived with wrong data, or created a duplicate in the target system.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <h2>Core idea</h2>
    <p>Vendor master replication moves supplier data through ALE, CVI, or MDG. The failures that matter most are missing purchasing organization or company code data, duplicate vendors in the target, and bank or tax details that differ between source and target. The diagnostic job is to separate replication model gaps from CVI synchronization gaps from key mapping gaps.</p>
    <p>Suppose purchasing can find a supplier by name but cannot create a PO in a second purchasing organisation. Compare the supplier role, the organisational extension and the target key after replication. <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/25b46c8241fd4852bf7876d87bed8fd0.html">Business Partner approach to customer and supplier integration</a>.</p>

    <h2>Common symptoms</h2>
    <ul>
      <li>Vendor created in source system but missing in target system.</li>
      <li>Vendor exists in target but purchasing organization or company code data is missing.</li>
      <li>Target system creates duplicate vendor instead of updating existing one.</li>
      <li>CVI synchronization creates a business partner but the vendor link is broken.</li>
      <li>Vendor bank details or tax number differ between source and target.</li>
    </ul>

    <h2>Likely causes</h2>
    <ul>
      <li><strong>Replication model filter:</strong> the vendor account group or organizational unit is excluded from replication.</li>
      <li><strong>CVI synchronization failure:</strong> the customer-vendor integration (CVI) did not create or link the BP correctly.</li>
      <li><strong>Key mapping missing:</strong> the source vendor number is not mapped to the target system, causing a new vendor to be created.</li>
      <li><strong>Organizational data filter:</strong> the replication sends general data but filters out purchasing organization or company code data.</li>
      <li><strong>Target number range issue:</strong> the target system number range is exhausted or configured for external numbering while the source uses internal.</li>
    </ul>

    <h2>Where to check in SAP</h2>
    <ul>
      <li>XK01 / XK02 / XK03 — vendor master display in target system.</li>
      <li>WE02 — IDoc status if ALE replication is used.</li>
      <li>FLBP1 / FLBP2 — business partner display if CVI is involved.</li>
      <li>MDG replication log — if MDG is the source.</li>
      <li>Key mapping tables — source-to-target vendor number mapping.</li>
    </ul>

    <h2>Key tables / transactions / objects</h2>
    <ul>
      <li><strong>LFA1</strong> — vendor general data.</li>
      <li><strong>LFB1</strong> — vendor company code data.</li>
      <li><strong>LFM1</strong> — vendor purchasing organization data.</li>
      <li><strong>BUT000 / BUT001</strong> — BP header (if CVI is used).</li>
      <li><strong>CVI_LINK</strong> — CVI link table between BP and vendor.</li>
    </ul>

    <h2>Diagnostic workflow</h2>
    <ol>
      <li>Identify the vendor number, source system, target system, and the expected versus actual result.</li>
      <li>Check the replication log or IDoc status to confirm the vendor was selected and sent.</li>
      <li>Verify the vendor exists in the target system (XK03) and check which views are present.</li>
      <li>If CVI is used, check FLBP1 for the linked BP and verify the CVI_LINK table.</li>
      <li>Check key mapping to confirm the source vendor maps to the correct target vendor.</li>
      <li>Compare organizational data (company code, purchasing org) between source and target.</li>
    </ol>

    <h2>Typical fixes or next actions</h2>
    <ul>
      <li>Update the replication model to include the missing account group or organizational data.</li>
      <li>Create or correct key mapping between source and target vendor numbers.</li>
      <li>Fix CVI synchronization issues by re-running CVI synchronization or correcting the BP link.</li>
      <li>Extend the vendor to the missing company code or purchasing organization in the target system.</li>
      <li>Adjust target number ranges if they conflict with the source numbering.</li>
    </ul>

    <h2>What to capture first</h2>
    <p>Before routing the issue, capture: vendor number, source and target systems, expected versus actual views, replication model, and any IDoc or CVI error. If CVI is involved, include the BP number and the CVI_LINK status. These facts separate a replication problem from a BP-link problem.</p>

    <h2>Escalation signals</h2>
    <ul>
      <li>Vendor data is missing or wrong in downstream procurement, finance, or payment systems.</li>
      <li>Replication failures affect a strategic supplier or multiple purchasing organizations.</li>
      <li>A duplicate vendor was created and needs merging with procurement and finance approval.</li>
      <li>The issue involves payment terms, bank details, tax number, or purchasing organization data with compliance risk.</li>
    </ul>

    <h2>Boundaries and non-goals</h2>
    <p>This page is a diagnostic frame, not a vendor replication configuration guide. It does not cover CVI setup, replication model design, or vendor account group configuration. It does not replace SAP's vendor master documentation.</p>

    <p class="disclaimer">This is not official SAP documentation and not a replacement for system-specific analysis.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Master data governance</dd></div>
      <div><dt>SAP area</dt><dd>Vendor master / CVI / replication</dd></div>
    </dl>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-business-partner-replication-diagnostics/">SAP Business Partner Replication Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-cvi-synchronization-diagnostics/">SAP Cvi Synchronization Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-key-mapping-diagnostics/">SAP Key Mapping Diagnostics</a></li>
      <li><a href="/atlas/data-quality/sap-master-data-quality/">SAP Master Data Quality</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
