---
layout: default
title: "SAP Dunning Design and Diagnostics — Working Skill"
description: "Design a practical FI-AR reminder policy, trace missing dunning notices, and prove the process works with controlled end-to-end tests."
permalink: /skill-hub/sap-ams/sap-dunning-diagnostics-working-skill/
content_model: technical_guide
author: Dzmitryi Kharlanau
last_modified_at: 2026-12-11
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
tags:
  - sap
  - fi-ar
  - dunning
  - diagnostics
  - solution-design
related:
  - /atlas/sap/sap-dunning/
  - /skill-hub/sap-ams/root-cause-analysis-working-skill/
  - /skill-hub/sap-ams/change-impact-analysis-working-skill/
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/sap-ams/">SAP AMS</a></li>
    <li aria-current="page">Dunning Design and Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Skill Hub · FI-AR / SAP Operations</p>
    <h1>SAP Dunning Design and Diagnostics</h1>
    <p class="note-subtitle">Turn a receivables policy into a controlled SAP process. Diagnose the first missing condition instead of changing a procedure blindly.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>
  <div class="note-body">
    <h2>What you should be able to do</h2>
    <p>Given a customer, an overdue invoice and a dunning requirement, explain the correct business action, identify the FI account that owns the receivable, choose the relevant procedure, and prove whether the missing notice is expected behavior or a defect. The deliverable is a reviewable policy and evidence-based decision, not a screenshot of BP.</p>

    <h2>Use this skill when</h2>
    <ul>
      <li>Designing a reminder policy for a new company code or customer segment.</li>
      <li>Reviewing whether dunning is needed for a prepaid, direct-debit or externally managed payment process.</li>
      <li>Investigating a customer with a maintained procedure but no notice, or a notice that should not have been sent.</li>
      <li>Mapping BP dunning data during an S/4HANA migration or MDG replication project.</li>
      <li>Preparing a cutover, testing a new form, or validating recurring jobs and their recovery controls.</li>
    </ul>
    <p>Do not use this as a substitute for credit-limit design, legal debt collection advice, or FI-CA configuration. Those have different decision boundaries.</p>

    <h2>1. Discover the policy before configuring</h2>
    <p>Ask the AR process owner questions that lead to a decision:</p>
    <ul>
      <li>Which open receivables, company codes and customer segments are in scope? Who actually owns the financial account?</li>
      <li>How many days after the net due date should we wait? How often should we repeat a notice? What should happen at the final level?</li>
      <li>How small is too small? Are minimum amount and percentage thresholds different across levels?</li>
      <li>How do we treat disputed invoices, direct debit failures, credit memos, down payments and strategic customers?</li>
      <li>Who approves a block or escalation? Who owns the recipient, language, form, dispatch and recovery? Is an external platform already contacting the customer?</li>
    </ul>
    <p>Compare standard multi-level dunning, a single-level reminder, an approved exclusion, and a coordinated external/collections process. Prefer the simplest option that meets the policy. A request for a new procedure is not sufficient evidence that a new procedure is needed.</p>

    <h2>2. Build a decision record</h2>
    <div class="decision-table">
      <table>
        <thead><tr><th>Decision field</th><th>Example (synthetic)</th></tr></thead>
        <tbody>
          <tr><td>Requirement and owner</td><td>AR wants consistent reminders for ordinary invoice-term B2B accounts.</td></tr>
          <tr><td>Selected option</td><td>Classic FI-AR procedure ZB01; three levels, 14-day minimum interval.</td></tr>
          <tr><td>Thresholds and exceptions</td><td>7/21/35 days; EUR 25/50/100; approved dispute block; no fees initially.</td></tr>
          <tr><td>Master-data contract</td><td>FI customer + company code + relevant dunning area; mapped policy code; agreed history treatment.</td></tr>
          <tr><td>Operations and output</td><td>Daily selection with controlled proposal review, approved dispatch, safe restart and monitoring.</td></tr>
          <tr><td>Acceptance evidence</td><td>Positive and negative proposals, final notice, recipient and delivery status; subsequent FI clearing verified separately.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Record alternatives, reasons for rejection and a condition that would change the decision. For example, if an external platform becomes the sole communication owner, re-evaluate whether SAP should produce notices at all.</p>

    <h2>3. Diagnose: find the first failed condition</h2>
    <p>For a missing notice, capture one FI customer, company code and area, one accounting document/item, the open amount, due date, block and payment method, procedure and relevant last-dunning data, and the run ID, dates and selection scope. Use authorized, minimized evidence; never publish real customer records.</p>
    <ol>
      <li><strong>Financial state:</strong> confirm the item was posted to the correct customer, was open at the relevant time, and has reached the expected due date. Check credit and clearing context.</li>
      <li><strong>Policy state:</strong> confirm the effective procedure, thresholds, interval, eligible transaction types, block/key and payment collection rules.</li>
      <li><strong>Execution state:</strong> check the actual run scope, dunning date and posting cutoff. Compare the selection log and proposal with the expected behavior.</li>
      <li><strong>Repeat state:</strong> compare item/account dunning history and the Always dun option. Check whether there is any new item or level change and whether the interval elapsed.</li>
      <li><strong>Output state:</strong> if the proposal is correct, check final notice processing and then the recipient, form and channel status. Do not reconfigure eligibility to repair email delivery.</li>
    </ol>
    <p>Compare with a working case under the same procedure. Change one condition at a time in a test system. State what evidence confirms your diagnosis and who must approve any correction.</p>

    <h2>4. Test the process, not the field</h2>
    <p>Use synthetic accounts and test recipients. The following matrix assumes the illustrative ZB01 policy in the <a href="/atlas/sap/sap-dunning/">Dunning process guide</a>. Fix the run dates and avoid interference from other items or jobs.</p>
    <div class="decision-table">
      <table>
        <thead><tr><th>Test</th><th>Expected business result</th><th>Evidence to retain</th></tr></thead>
        <tbody>
          <tr><td>Normal eligible EUR 500 invoice, 7 days overdue</td><td>Level 1 notice after approval and final processing.</td><td>Proposal, notice, history, controlled output.</td></tr>
          <tr><td>Same invoice, only 7 days since last notice</td><td>No repeat under the 14-day interval.</td><td>Last dunning date, run and selection result.</td></tr>
          <tr><td>Same level after interval, Always dun off/on</td><td>No unchanged repeat / repeat eligible if other checks pass.</td><td>Level history, two isolated policy tests.</td></tr>
          <tr><td>EUR 10 overdue, or invoice cleared</td><td>No qualifying notice for this isolated item.</td><td>Threshold or clearing evidence.</td></tr>
          <tr><td>Approved item or account dunning block</td><td>No notice for the blocked scope.</td><td>Block reason, blocked-item/account result.</td></tr>
          <tr><td>Valid proposal, output deliberately fails</td><td>Detect output failure without uncontrolled duplicate business notices.</td><td>Final processing status, output error, controlled recovery record.</td></tr>
          <tr><td>Correct source procedure, wrong target mapping</td><td>Data validation identifies mismatch before production dispatch.</td><td>Source-to-target mapping, BP read-back, controlled proposal comparison.</td></tr>
        </tbody>
      </table>
    </div>

    <h2>5. Practice explaining the decision</h2>
    <p><strong>Simulation:</strong> Finance reports that 2,000 migrated accounts have dunning procedures, but no letters were sent last week. A project manager asks you to remove and reassign the procedures to fix the issue. How do you respond?</p>
    <p>First classify the scope. Check whether the job selected the correct company codes and dates, then sample actual overdue open items and history. Separate accounts with no eligible debt from accounts missing from selection, and compare valid proposals with final output evidence. Do not treat 2,000 populated fields as 2,000 expected notices.</p>
    <p>A concise workshop response: “The procedure is maintained, but it does not trigger dunning by itself. I would first verify the open receivables and run scope, then check eligibility and notice processing. We should only change the master data if the evidence shows the assignment is the failing condition.”</p>
    <p><strong>Transfer exercise:</strong> one customer has a correctly generated level-two PDF, but no email arrives. Explain why changing the dunning interval will not solve the problem. Which owner should investigate, and how would you repair delivery without sending another business notice unnecessarily?</p>

    <h2>Mastery check</h2>
    <p>You can use this skill independently when you can defend the policy choice, identify the first failed stage from evidence, design positive and negative tests, explain the BP/FI/SD boundary, and distinguish a finalized notice from successful delivery and payment. A good incident conclusion names the cause, the responsible owner, the justified action, and the proof of recovery.</p>

    <h2>Limitations and sources</h2>
    <p>This working method covers ordinary FI-AR dunning; specific fields, apps and output handling depend on the target S/4HANA edition and release. The cases are simulations, not tested client results. Use the current SAP documentation and an authorized test tenant before production changes.</p>
    <ul>
      <li><a href="/atlas/sap/sap-dunning/">SAP Dunning — Process, Configuration and Diagnostics</a></li>
      <li><a href="https://learning.sap.com/courses/configuring-additional-settings-in-financial-accounting-in-sap-s-4hana/configuring-the-dunning-program">SAP Learning: Configuring the Dunning Program</a></li>
      <li><a href="https://learning.sap.com/courses/configuring-additional-settings-in-financial-accounting-in-sap-s-4hana/running-the-dunning-program">SAP Learning: Running the Dunning Program</a></li>
      <li><a href="/skill-hub/sap-ams/root-cause-analysis-working-skill/">Root Cause Analysis</a></li>
      <li><a href="/skill-hub/sap-ams/change-impact-analysis-working-skill/">Change Impact Analysis</a></li>
    </ul>
  </div>
  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
