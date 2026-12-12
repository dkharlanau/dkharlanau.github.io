---
layout: default
title: "SAP Master Data Diagnostics Hub"
description: "A review-candidate hub mapping MDG, BP, CVI, key mapping, and replication symptoms to SAP master data checks."
permalink: /atlas/diagnostics/sap-master-data-diagnostics-hub/
article_visual: master-data-diagnostic-layers
og_image: /assets/img/articles/master-data-diagnostic-layers-matrix.webp
last_modified_at: 2026-12-10
content_updated_at: 2026-12-10
search_intent: "How do I choose the first SAP master data diagnostic and reconcile bulk changes across receivers?"
atlas_section: diagnostics
domain: SAP AMS
subdomain: Master data and MDG
concept_type: diagnostic guide
sap_area: "MDG / BP / CVI / Replication"
business_process: "Master data governance"
status: needs_verification
verified: false
last_reviewed: 2026-06-13
author: Dzmitryi Kharlanau
tags:
  - sap-ams
  - master-data
  - mdg
  - cvi
  - drf
  - locks
related:
  - /atlas/data-quality/
  - /atlas/diagnostics/sap-mdg-to-s4-replication-diagnostics/
  - /atlas/diagnostics/sap-cvi-synchronization-diagnostics/
  - /atlas/diagnostics/sap-key-mapping-diagnostics/
  - /atlas/diagnostics/sap-master-data-duplicate-diagnostics/
  - /atlas/diagnostics/sap-bp-email-remark-update-bupa-c-changeaddress/
robots: noindex,follow
sitemap: false
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP Master Data Diagnostics Hub</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic Hub</p>
    <h1>SAP Master Data Diagnostics Hub</h1>
    <p class="note-subtitle">A first-pass workflow for MDG activation, BP/customer/vendor replication, CVI synchronization, key mapping, duplicate detection, and mass-change lock contention.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
    <p>Author: Dzmitryi Kharlanau. Editorial review of the revised bulk-change control is pending author approval.</p>
  </header>

  <div class="note-body">
    <h2>Core idea</h2>
    <p>Master data incidents usually fall into three layers: governance (MDG change request, approval, activation), synchronization (CVI between BP and customer/vendor), and replication (distribution to downstream systems). Duplicates, key mapping failures, and lock contention can cut across these layers. This hub helps the responder decide which layer to investigate first.</p>

    {% include article-visual.html %}

    <h2>Symptom-to-check matrix</h2>
    <table>
      <thead>
        <tr><th>Symptom</th><th>Layer</th><th>Typical SAP touchpoints</th></tr>
      </thead>
      <tbody>
        <tr><td>Change request stuck or activation fails</td><td>MDG governance</td><td>MDG change request, workflow log, staging, validation messages</td></tr>
        <tr><td>BP created but customer/vendor not synchronized</td><td>CVI synchronization</td><td>BP role, CVI link tables, direction settings</td></tr>
        <tr><td>Record not replicated to target system</td><td>Replication</td><td>Distribution model, IDoc/ALE, replication log, key mapping</td></tr>
        <tr><td>Bulk update creates repeated replication locks</td><td>Replication / mass change</td><td>SM12, DRFIMG, DRFLOG, IDoc or service monitor</td></tr>
        <tr><td>Same real-world object has multiple keys</td><td>Duplicate detection</td><td>Duplicate check rules, match codes, key mapping tables</td></tr>
        <tr><td>Different keys for the same object across systems</td><td>Key mapping</td><td>Key mapping tables, ID mapping, cross-system identifiers</td></tr>
        <tr><td>Missing organizational assignment</td><td>Master data extension</td><td>Org-level views, roles, authorization</td></tr>
        <tr><td>Document cannot be created due to master data</td><td>Operational validation</td><td>Material, vendor, customer, account validation</td></tr>
      </tbody>
    </table>

    <h2>Evidence to collect</h2>
    <ul>
      <li>Object type and key: business partner, customer, vendor, material, or account (use synthetic keys only).</li>
      <li>Source and target system roles if replication is involved.</li>
      <li>MDG change request status and workflow step when governance is involved.</li>
      <li>CVI link status and direction for BP/customer/vendor issues.</li>
      <li>Distribution model, message type, and IDoc or replication log reference.</li>
      <li>Lock owner, lock object, affected key, and timing from SM12 when the symptom is contention.</li>
      <li>Duplicate-check rule and match-code result.</li>
    </ul>

    <h2>Bulk changes: how to prove replication is complete</h2>
    <p>A mass update can finish in MDG while downstream systems still hold old data. The business control is not simply to remove a lock and restart replication. It is to prove that each approved change reached every receiver that was meant to receive it, without overwriting newer data or creating a duplicate.</p>
    <p><strong>Standard SAP:</strong> MDG supports direct and pooled output for combinations of business objects and target systems. In pooled scenarios, the replication run can use DRF change pointers. SAP documents that Changes mode selects objects with change pointers, while a test run can show the selection without sending data (see the replication documentation below). Whether a particular update creates the expected pointer, and whether a receiver is eligible, depends on the actual implementation and configuration. Do not assume that switching a model off and on will recover every change made during the pause.</p>
    <p><strong>Diagnose before pausing:</strong> use SM12 to capture the lock object, key, owner and time. Compare this with the source activation/update evidence and the outbound and inbound logs. A target-side BP lock and a long-running source activation are different problems. If the source activation itself holds the lock, pausing replication may not help.</p>

    <h3>Four checkpoints for a controlled change window</h3>
    <ol>
      <li><strong>Before the update:</strong> the data owner approves the object keys, changed fields, expected values, receiver scope and allowed delivery delay. Save the actual output mode, model, filters, job schedule and key mapping. Agree how to recover changes if the normal selection misses them.</li>
      <li><strong>After source commit:</strong> reconcile the approved list against active source values and the update results. Record the successful object keys and latest relevant source version or timestamp; a failed source update is not a replication defect.</li>
      <li><strong>After outbound processing:</strong> compare the expected object-receiver pairs with DRFLOG, object replication status where available, and the actual channel's message evidence. Check the selection and pointer coverage before assuming a catch-up run includes all changes. A test run, if available for the implementation, is useful for checking the selection without sending messages.</li>
      <li><strong>At the receiver:</strong> resolve the target identity using the applicable key mapping, then compare the governed fields with the expected active values at a common cutoff. Record match, excluded, pending within the agreed delay, confirmed mismatch or insufficient evidence. The data owner and receiver owner close the window only when required values match or exceptions are explicitly accepted. A later legitimate source change requires a new comparison; do not replay an older value blindly.</li>
    </ol>

    <h3>Choose the smallest operational change</h3>
    <ul>
      <li><strong>Keep replication active:</strong> reduce batch size or avoid simultaneous updates to the same keys if the evidence points to contention. This preserves normal distribution but may extend the update window. Test the proposed batch size in a non-production system.</li>
      <li><strong>Use planned deferred output:</strong> where the object and receiver support pooled replication, test whether the update path records the expected pointers and schedule the appropriate replication job. The receiver must accept the additional delay. Do not change the output mode without functional and integration approval.</li>
      <li><strong>Pause a narrowly scoped path:</strong> only if contention is proven and the responsible owners approve a maintenance window with a tested recovery method. Record the original state, restore it, compare the actual selection against the successful source changes, and arrange a separately approved targeted catch-up for missing keys. Do not use a broad initialization or resend as a substitute for reconciliation.</li>
    </ul>

    <h3>Synthetic example: five alerts, one confirmed defect</h3>
    <p>Ten successfully changed BPs are compared against two receivers. The approved scope requires 18 object-receiver pairs, not 20. At the agreed checkpoint, 15 pairs match; two are still within their delivery delay; one has a confirmed wrong value after its deadline. The remaining two pairs are excluded by the approved scope. Assume all five nonmatching or absent pairs have sufficient evidence to classify them.</p>
    <p>A blanket comparison flags five pairs. Four are false positives for the decision “open a replication defect now”; only one needs correction (precision 1/5 = 20%). A scope- and time-aware rule raises one defect (1/1 = 100% in this example) and tracks the two pending pairs separately until their deadline. Missing logs or an unproven target identity must instead produce an evidence gap, not a pass. These numbers illustrate the control, not measured SAP or AI performance.</p>

    <h3>Sources for this control</h3>
    <ul>
      <li>SAP Learning — <a href="https://learning.sap.com/courses/sap-master-data-governance-on-sap-s-4hana/introducing-sap-master-data-governance">Introducing SAP Master Data Governance</a> (direct and pooled output).</li>
      <li>SAP Help — <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/0b9242641ab64ebfb72d09506de3b182.html">Replicate by Replication Model</a> (Changes mode and test run).</li>
      <li>SAP Help — <a href="https://help.sap.com/docs/SUPPORT_CONTENT/carab/3362176074.html">Data Replication Framework</a> (model, filters and logs).</li>
      <li>SAP KBA previews: <a href="https://userapps.support.sap.com/sap/support/knowledge/en/2833282">2833282</a> (BP replication lock), <a href="https://userapps.support.sap.com/sap/support/knowledge/en/3624653">3624653</a> (product mass-change activation locks), and <a href="https://userapps.support.sap.com/sap/support/knowledge/en/3389106">3389106</a> (duplicate material/classification IDocs in mass processing). These previews establish the reported symptoms, not the cause or the correct fix in another landscape. Full KBA solutions were not reviewed.</li>
    </ul>

    <h2>Related diagnostics</h2>
    <div class="atlas-card-grid">
      <a class="atlas-card" href="/atlas/diagnostics/sap-bp-email-remark-update-bupa-c-changeaddress/">
        <h2>BP Email + Remark via BUPA_C_CHANGEADDRESS</h2>
        <p>Tested pattern for updating an email address and its communication remark in one change message.</p>
        <span class="link-arrow">Read tested solution</span>
      </a>
      <a class="atlas-card" href="/atlas/diagnostics/sap-mdg-to-s4-replication-diagnostics/">
        <h2>MDG to S/4 Replication</h2>
        <p>Approved master data does not appear in target systems.</p>
        <span class="link-arrow">Read diagnostic</span>
      </a>
      <a class="atlas-card" href="/atlas/diagnostics/sap-cvi-synchronization-diagnostics/">
        <h2>CVI Synchronization</h2>
        <p>BP, customer, or vendor not synchronized.</p>
        <span class="link-arrow">Read diagnostic</span>
      </a>
      <a class="atlas-card" href="/atlas/diagnostics/sap-key-mapping-diagnostics/">
        <h2>Key Mapping</h2>
        <p>Different keys across systems cause duplicates or failed replications.</p>
        <span class="link-arrow">Read diagnostic</span>
      </a>
      <a class="atlas-card" href="/atlas/diagnostics/sap-master-data-duplicate-diagnostics/">
        <h2>Master Data Duplicates</h2>
        <p>Duplicate records and prevention.</p>
        <span class="link-arrow">Read diagnostic</span>
      </a>
      <a class="atlas-card" href="/atlas/diagnostics/sap-business-partner-replication-diagnostics/">
        <h2>Business Partner Replication</h2>
        <p>BP not replicated or incomplete.</p>
        <span class="link-arrow">Read diagnostic</span>
      </a>
      <a class="atlas-card" href="/atlas/diagnostics/sap-vendor-master-replication-diagnostics/">
        <h2>Vendor Master Replication</h2>
        <p>Vendor not replicated or duplicated.</p>
        <span class="link-arrow">Read diagnostic</span>
      </a>
      <a class="atlas-card" href="/atlas/diagnostics/sap-customer-master-replication-diagnostics/">
        <h2>Customer Master Replication</h2>
        <p>Customer not replicated or duplicated.</p>
        <span class="link-arrow">Read diagnostic</span>
      </a>
      <a class="atlas-card" href="/atlas/diagnostics/sap-material-master-extension-diagnostics/">
        <h2>Material Master Extension</h2>
        <p>Material cannot be extended to a new org level.</p>
        <span class="link-arrow">Read diagnostic</span>
      </a>
    </div>

    <h2>Related maps and concepts</h2>
    <ul>
      <li><a href="/atlas/data-quality/">Data Quality Atlas</a> — verified section index.</li>
      <li><a href="/atlas/data-quality/sap-master-data-quality/">SAP Master Data Quality</a> — verified.</li>
      <li><a href="/atlas/data-quality/master-data-governance-failure-modes/">Master Data Governance Failure Modes</a> — verified.</li>
    </ul>

    <h2>Boundaries and escalation</h2>
    <p>This hub is for diagnostic triage only. MDG workflow changes, CVI direction changes, replication-model changes, key-mapping corrections, and duplicate merges are operational or functional changes that need owner approval and often data governance sign-off. Escalate when the issue affects multiple systems, involves legal-entity data, or requires mass correction.</p>

    <h2>Safe automation opportunity: a replication evidence assistant</h2>
    <p>Try a ten-working-day offline pilot with 40 synthetic object-receiver cases: 15 confirmed defects, 10 valid exclusions, 10 pending within the delivery delay and 5 evidence gaps. Prepare independent expected labels with a functional reviewer before testing. Use masked keys, approved scope, timestamps, source and target extracts, and short sanitized log excerpts with row IDs.</p>
    <p><strong>Baseline:</strong> a spreadsheet joins by mapped object and receiver, applies the approved scope and deadline, compares governed values, and flags missing evidence. The reviewer reads the logs manually. <strong>AI variant:</strong> keep the same rules and add an assistant that groups log excerpts by case, cites row IDs, summarizes competing explanations and proposes the next read-only check. It must not invent a mapping or override the rule result. No SAP API or credentials are needed.</p>
    <p>Use the same 40 cases for both approaches, counterbalance the review order and keep expected labels hidden. Measure precision and recall for confirmed defects, false positives among exclusions and pending cases, missed defects, correct abstentions on evidence gaps, and median end-to-end reviewer minutes including verification. As a pilot target, aim for at least 20% lower median review time without worse defect recall, precision or abstention accuracy than the baseline. These are acceptance criteria, not achieved results.</p>
    <p>Stop the pilot if the assistant fabricates evidence, exposes sensitive data, or attempts to change master data, replication settings or messages. It has no write access and cannot approve a resend, change a mapping or close a discrepancy. The accountable data and integration owners decide the action. If the rules already resolve the cases as quickly and accurately, keep the simpler rule-based approach.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Sources and article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Master data governance</dd></div>
      <div><dt>SAP area</dt><dd>MDG / BP / CVI / Replication</dd></div>
      <div><dt>Reviewed</dt><dd>13 Jun 2026</dd></div>
    </dl>
    <p><strong>Source review.</strong> SAP Help, SAP Learning and public KBA previews checked for the revised bulk-change control on 10 December 2026. The reconciliation checkpoints and pilot are proposed operational controls, not SAP product guarantees.</p>
    <p><strong>Previous source check.</strong> 2026-08-30; new human editorial review pending.</p>
    <p><strong>Confidence.</strong> medium</p>
    <p><strong>Related reading.</strong> <a href="/atlas/data-quality/sap-master-data-quality/">sap master data quality</a></p>
    <p><strong>Practical implication.</strong> Separate governance (MDG), synchronization (CVI), replication (distribution), and lock ownership before collecting evidence; each layer has different owners and tools.</p>
    </details>
  </aside>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
