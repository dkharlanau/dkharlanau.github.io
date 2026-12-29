---
layout: default
title: "SAP Tax Determination Diagnostics"
description: "Trace SAP SD and MM tax determination, billing differences and FI posting failures using document evidence and safe repair decisions."
permalink: /atlas/diagnostics/sap-tax-determination-diagnostics/
search_intent: "Diagnose SAP sales and purchasing tax code, condition, and FI posting errors"
atlas_section: diagnostics
domain: SAP AMS
subdomain: Procurement and logistics
concept_type: diagnostic guide
sap_area: "SD / MM tax"
business_process: Order to cash / procure to pay
status: needs_verification
verified: false
level: 1
author: Dzmitryi Kharlanau
tags:
  - diagnostics
  - sap-ams
  - tax
related:
  - /atlas/diagnostics/sap-purchase-order-creation-diagnostics/
  - /atlas/diagnostics/sap-sales-order-block-diagnosis/
robots: noindex,follow
sitemap: false
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Tax Determination Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP tax determination diagnostics</h1>
    <p class="note-subtitle">A first-pass structure for finding why SAP does not determine the expected tax code, rate, or jurisdiction.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p><strong>Editorial review pending:</strong> this revision needs human SAP and tax-process review. The examples are synthetic.</p>

    <h2>Find the first wrong tax decision</h2>
    <p>Describe the symptom at item level. Did the expected tax line disappear, did the rate differ, or did the amount change with the base? Compare against a known case before changing settings.</p>
    <p>A sales invoice has the wrong tax amount. A purchase order has no tax code. A billing document has the correct amount but cannot reach accounting. These are three different failures. Do not start by changing the tax rate.</p>
    <p>First identify the document, item, process and the point at which the result first becomes wrong. Compare the approved tax treatment with the actual document values, not just today's master data. The tax owner confirms the expected treatment; SAP records show what the system actually did.</p>

    <h2>Follow the document chain</h2>
    <h3>Sales: order to cash</h3>
    <p>In a typical delivery-related sale, follow sales order → delivery → billing → FI receivable and tax posting. SAP Sales uses condition technique for tax determination. Departure and destination countries, customer and material tax classifications can be relevant keys. The active pricing procedure, access sequence and actual document values determine which record is selected. MWST and TTX1 are examples of standard condition types, not a universal rule for every country or implementation.</p>
    <p>Compare the order and billing conditions, including the effective tax/pricing date, tax base, rate and code. Inspect the partner and plant values used in the document. Billing copying control can influence whether pricing is copied or redetermined; do not assume an order's tax result must remain unchanged. The applicable tax country can also depend on the deployment and foreign-plant scenario.</p>

    <h3>Procurement: procure to pay</h3>
    <p>Follow purchase order item → goods receipt or service acceptance (where applicable) → supplier invoice verification → FI payable and tax posting. The PO item tax code may come from a reference, purchasing info record or condition determination. SAP documents that standard Public Edition PO determination does not automatically derive the code from supplier tax registration status alone (KBA 3743094). An extension is a local design choice, not standard behavior.</p>
    <p>In Logistics Invoice Verification the system can propose the PO item tax code; compare it with the actual supplier invoice and approved tax treatment. Non-deductible tax can affect material valuation or expense, depending on the scenario. A missing PO code and a wrong invoice tax amount need different checks.</p>

    <h3>Finance: calculation is not account determination</h3>
    <p>FI uses the relevant tax procedure and code to calculate or check tax and determine postings. If the code and amount are correct but accounting fails, inspect the applicable account key, tax account assignment and G/L tax category. A tax-account failure is not proof that an SD condition record is missing. Where no separate tax line is expected, check the applicable posting treatment rather than assuming a missing line is a defect.</p>

    <h2>Choose evidence that separates the causes</h2>
    <ol>
      <li><strong>SD condition missing or incorrect:</strong> display the affected item and its pricing analysis. Check whether the relevant tax condition exists, whether an access was attempted, the actual access keys, selected record, validity and condition result. Compare with a known-good item using the same business scenario, not just the same customer.</li>
      <li><strong>MM tax code missing or incorrect:</strong> display the PO item and its source/reference, purchasing info record and configured condition records as applicable. Check the proposed and final invoice item code separately. A supplier classification by itself is not proof of the expected MM code.</li>
      <li><strong>Billing differs from order:</strong> compare the document flow, dates, plant and partner data, conditions and relevant copying control. Check which determination ran before blaming master data.</li>
      <li><strong>FI posting fails:</strong> capture the exact accounting error, chart of accounts, tax code, account key, configured account and G/L tax category. Verify the code and amount independently before requesting any configuration change.</li>
    </ol>
    <p>For on-premise or Private Edition systems, display transactions such as VA03, VF03, ME23N, MIR4 and VK13 can help collect evidence. Use the relevant released apps and configuration activities in Public Edition. FTXP and OB40 are classic configuration transactions; inspect through authorized read-only access. Their availability and the exact screens depend on the release. This guide does not require changing production data to reproduce an error.</p>

    <h2>Worked example: a missing condition is not a wrong rate</h2>
    <p>Imagine a fictional domestic sales scenario with a tax base of 1,000 currency units and an approved illustrative rate of 10%. The expected tax is 100. The order shows no tax. Its pricing analysis shows that the access using country X, customer classification A and material classification B found no record. The approved mapping confirms that A and B are correct; the record exists for a different classification only.</p>
    <p>In this case a missing condition record is a candidate cause. Changing the tax code rate would not address the failed access. Now change one fact: the billing document shows the correct tax of 100 and the accounting interface reports a missing tax account. The next check moves to FI account determination. If a second item legitimately has an approved zero rate, do not flag it just because tax is zero. These values and classifications are fictional, not statutory advice or delivered SAP configuration.</p>

    <h2>Three repair decisions</h2>
    <ol>
      <li><strong>Correct the source or determination record.</strong> If the approved classification or valid access record is missing or wrong, the master-data or pricing owner corrects the exact scope and validity. Reproduce the determination in a test system and check both the failed and a known-good case. An existing document may need controlled reprocessing; a master-data change does not prove that historical documents changed.</li>
      <li><strong>Correct the document flow or purchasing source.</strong> If billing uses the wrong date or copied data, or the PO inherits an unintended code, agree the intended process with Sales or Procurement and Tax. Fix the relevant source or configuration only after proving the dependency; test other affected document types. Do not make a broad copying-control change to solve one invoice.</li>
      <li><strong>Correct the FI treatment or route for authorized correction.</strong> If determination is right but posting fails, Finance checks the relevant account assignment and G/L tax settings. If an invoice is already posted incorrectly, use the approved correction process with Finance and Tax; do not directly edit posted records or override controls.</li>
    </ol>
    <p>Success means that the intended document flow completes with the approved tax code, base, amount and accounting treatment, and that a valid zero-tax case still passes. The tax owner, not the support tool, decides whether the result is legally correct.</p>

    <h2>Ten-day experiment: group tax evidence before assigning a ticket</h2>
    <p>GitHub's <a href="https://github.blog/changelog/2026-11-17-github-copilot-benchmarks-site-adds-harness-comparisons/">17 November 2026 benchmark release</a> introduced a matched-model comparison of agent environments. It motivates a controlled comparison here, but its software and research benchmarks do not establish SAP tax accuracy.</p>
    <p>Prepare 40 synthetic cases: 8 SD access failures, 8 MM source/code failures, 8 billing copy or date differences, 8 FI account failures and 8 valid or insufficient-evidence cases (four each). Include legitimate zero tax and identical rates with different account treatment. Give every evidence row a case ID, document stage and row ID. Two reviewers agree a reference next check before running the test; keep the reference separate from inputs.</p>
    <p><strong>Baseline:</strong> a spreadsheet rule routes an explicit failed access to SD, missing PO code to MM, order/billing differences to billing and explicit tax-account errors to FI; missing or conflicting evidence routes to manual review. <strong>AI arm:</strong> use the same export and rules in a chat or local model, with no SAP connection or required API. Ask the model to return the first affected stage, next read-only check, cited row IDs and an insufficient-evidence flag. Freeze the prompt, model/version and input; vary case order and repeat once to expose inconsistent answers.</p>
    <p>Measure correct next checks out of 40, false defect alerts among the four valid cases, missed defects among the 32 known failures, appropriate abstentions among the four incomplete cases, unsupported evidence citations and median reviewer time including verification. An example scoring target (not a result) is at least baseline accuracy, no additional false alerts or missed defects, correct abstention on all incomplete cases and at least 20% less median review time. With four valid cases, report the count as well as the rate; this is a small pilot, not a production benchmark.</p>
    <p>Use only synthetic or approved anonymized exports. Do not allow SAP credentials, write-back, tax-code selection for a real transaction, or automatic ticket resolution. Stop the pilot on any invented evidence, advice to bypass an approval, disclosure, or write instruction. The consultant verifies every recommendation and the authorized owner approves changes.</p>

    <h2>Sources and scope</h2>
    <ul>
      <li><a href="https://learning.sap.com/courses/configuring-pricing-in-sap-s-4hana-sales/analyzing-the-determination-of-taxes_bc2ea09a-670d-4fb5-8866-11c17e698e39">SAP Learning: Analyzing the Determination of Taxes</a> — SD access keys and condition types.</li>
      <li><a href="https://userapps.support.sap.com/sap/support/knowledge/en/3308072">SAP KBA 3308072: Output tax determination in sales billing</a> — Public Edition terminology, tax country and condition maintenance.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/dc6fb6535fe6b74ce10000000a174cb4.html">SAP Help: Copying Control</a> — billing data flow and pricing options.</li>
      <li><a href="https://userapps.support.sap.com/sap/support/knowledge/en/3743094">SAP KBA 3743094: Automatic tax code determination in PO creation</a> — Public Edition supplier registration limitation.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/af9ef57f504840d2b81be8667206d485/9980b65334e6b54ce10000000a174cb4.html">SAP Help: Taxes in Purchasing</a> — PO tax code, invoice verification and valuation.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/0fa84c9d9c634132b7c4abb9ffdd8f06/5a94c353b677b44ce10000000a174cb4.html">SAP Help: Tax on Sales/Purchases</a> — FI calculation and posting.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8fbeed5f2046489696a50ac7fd76f9c6/0b47d953189a424de10000000a174cb4.html">SAP Help: Specifications in G/L Accounts</a> — account tax categories.</li>
    </ul>
    <p>This is a diagnostic guide, not tax advice. Country-specific tax regimes, external engines and extensions require their own evidence and release-specific documentation.</p>

    <h2>Related diagnostics</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-purchase-order-creation-diagnostics/">Purchase Order Creation Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-invoice-verification-diagnostics/">Invoice Verification Diagnostics</a></li>
      <li><a href="/atlas/diagnostics/sap-sales-order-block-diagnosis/">Sales Order Block Diagnosis</a></li>
    </ul>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Order to cash / procure to pay</dd></div>
      <div><dt>SAP area</dt><dd>SD / MM tax</dd></div>
    </dl>
    </details>
  </aside>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
