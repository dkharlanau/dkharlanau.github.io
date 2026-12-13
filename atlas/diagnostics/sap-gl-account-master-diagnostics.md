---
layout: default
title: "SAP GL Account Master Diagnostics"
description: "Trace G/L account posting errors, company-code data, field status, and open-item questions in SAP."
permalink: /atlas/diagnostics/sap-gl-account-master-diagnostics/
atlas_section: diagnostics
domain: SAP AMS
subdomain: Master data governance
concept_type: diagnostic guide
sap_area: "FI-GL"
business_process: Financial accounting
status: reviewed
verified: true
review_method: agent_source_review
level: 2
last_reviewed: 2026-12-12
last_modified_at: 2026-12-12
author: Dzmitryi Kharlanau
tags:
  - diagnostics
  - sap-ams
  - gl-account
related:
  - /atlas/diagnostics/sap-cost-center-profit-center-diagnostics/
  - /atlas/diagnostics/sap-account-assignment-diagnostics/
  - /atlas/diagnostics/sap-company-code-data-diagnostics/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP GL Account Master Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP GL account master diagnostics</h1>
    <p class="note-subtitle">A first-pass structure for finding why a G/L account cannot be posted to, extended, or used in account determination.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>When a G/L account fails in a posting, first establish the account, company code, exact message and business process. Account existence, company-code data, posting controls, field status, and automatic account determination are related checks with different owners. An account balance display by itself does not prove that a new posting will be permitted.</p>
    <p>This guide is a first-pass diagnostic for SAP S/4HANA financial accounting. Apps, authorization, account types and posting rules vary by edition, release and local design. Use read-only evidence first; Finance owns account and configuration changes.</p>

    <h2>Identify the problem and failing boundary</h2>
    <ul>
      <li><strong>Account not defined for a company code:</strong> identify the company code's chart of accounts, then compare the account's chart-level data with the relevant company-code segment. A chart-level record does not itself establish that company-code data is maintained.</li>
      <li><strong>Account blocked or unsuitable:</strong> inspect the actual posting block and other relevant account settings in context. A deletion flag and a posting block are different indicators; neither should be removed merely to clear an error.</li>
      <li><strong>A field is hidden or required unexpectedly:</strong> capture the field, posting key, account field-status group, document path and exact message. In SAP's documented classic posting context, the account and posting-key field statuses interact; optional status is subordinate to required or suppressed status. Investigate the actual conflict rather than treating optional and hidden as equivalent.</li>
      <li><strong>Wrong account selected automatically:</strong> identify the source process, input and determination evidence before attributing the problem to the account master. A correct account determination may select an account that then fails a separate master-data check.</li>
      <li><strong>Expected open items are missing:</strong> compare the account's open-item settings with the report's company code, ledger, date and open/cleared selection. Line-item display and open-item management are distinct concerns, and the behavior of a specific display depends on the release and application.</li>
    </ul>

    <h2>Illustrative example: investigate a posting</h2>
    <p>In this synthetic case, an invoice for company code C1 proposes account A1, but a required cost-center field is unavailable. Record the exact error, account and company code, posting key if applicable, posting date, source process and account field-status group. Confirm whether the issue also occurs in a comparable approved test case.</p>
    <ol>
      <li>Verify that A1 is the intended account for this transaction and that its company-code data exists. If determination chose the wrong account, follow that process with its functional owner.</li>
      <li>Compare field status for the relevant account and posting key in the applicable posting path. Determine whether a field is suppressed, required or optional and whether additional application-specific rules are involved. Do not change a shared posting key or field-status group without assessing other accounts and processes.</li>
      <li>Ask the finance configuration owner to determine the approved correction. Reproduce the scenario in an appropriate test environment and include other affected postings in regression testing.</li>
    </ol>
    <p>If the symptom concerns open items instead, preserve the report selections and inspect the relevant items and clearing state. Do not activate open-item management as a quick repair: SAP documents system checks and different procedures depending on the existing account and management type. Finance must assess balances, posting history, clearing and the release-specific procedure before a controlled change.</p>

    <h2>Where to look</h2>
    <p>Use the G/L master-data and line-item applications supported by the deployment and the access granted to the analyst. In classic GUI environments, <code>FS00</code> can be used for central G/L master-data maintenance; display and change rights may differ. For a valuation or MM/SD account-determination problem, capture the source transaction and hand the specific determination or selection evidence to its owner rather than assuming that the master record is the root cause.</p>

    <h2>Sources and related diagnostics</h2>
    <ul>
      <li><a href="https://learning.sap.com/courses/applying-business-processes-in-accounting-and-financial-close/managing-master-data-in-the-general-ledger_b4ced568-b9e4-49da-926e-f22a909cc09a">SAP Learning: managing G/L master data</a> — chart and company-code levels.</li>
      <li><a href="https://help.sap.com/docs/SAP_ERP/34e83d3c59844048bb8289f00ce23ddd/ef4ad953189a424de10000000a174cb4.html">SAP Help: linking field-status definitions</a> — account and posting-key interaction in classic ERP.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/3cb1182b4a184bdd93f8d62e3f1f0741/12f6c353fad0b44ce10000000a174cb4.html">SAP Help: posting key</a> — account type, debit/credit and entry-screen context.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/651d8af3ea974ad1a4d74449122c620e/34428754dccbe85ee10000000a44176d.html">SAP Help: manage G/L account master data</a> — application and classic FS00 context.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/0fa84c9d9c634132b7c4abb9ffdd8f06/87e8b621685f4f8591078b9dc8840b78.html">SAP Help: G/L account master data FAQ</a> — Public Edition checks and open-item-management change paths.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ONPREMISE/651d8af3ea974ad1a4d74449122c620e/514fd7531a4d424de10000000a174cb4.html">SAP Help: G/L view for line-item display</a> — open, cleared and all-item selections.</li>
    </ul>
    <p>For a disputed cost center or profit center, continue with <a href="/atlas/diagnostics/sap-cost-center-profit-center-diagnostics/">cost-center and profit-center diagnostics</a>. This guide does not replace financial policy, configuration review, valuation or closing controls.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Financial accounting</dd></div>
      <div><dt>SAP area</dt><dd>FI-GL</dd></div>
    </dl>
    </details>
  </aside>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
