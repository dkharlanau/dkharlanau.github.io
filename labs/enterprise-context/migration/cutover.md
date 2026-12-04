---
layout: default
title: "SAP S/4HANA Migration Cutover — Rehearsal, Delta and Reconciliation"
description: "S/4HANA migration cutover playbook for mock loads, freeze and delta, recovery, reconciliation, go/no-go, hypercare, and decommissioning."
permalink: /labs/enterprise-context/migration/cutover/
status: draft
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-03
hide_global_cta: true
tags:
  - sap
  - s4hana
  - migration
  - cutover
  - reconciliation
  - hypercare
career_impact: mapped
career_skills:
  - delivery-release
  - integration-recovery
  - logistics-inventory
lab_contents:
  - {id: rehearsal, label: "Rehearse the cutover"}
  - {id: freeze, label: "Freeze the source"}
  - {id: delta, label: "Capture the final delta"}
  - {id: inventory-freeze, label: "Freeze and reconcile stock"}
  - {id: run-control, label: "Record each load run"}
  - {id: performance, label: "Measure the cutover window"}
  - {id: errors, label: "Classify errors before retrying"}
  - {id: reconciliation, label: "Reconcile the target"}
  - {id: financial-proof, label: "Sign off the opening balance"}
  - {id: go-no-go, label: "Decide whether to release"}
  - {id: recovery, label: "Stop and recover"}
  - {id: hypercare, label: "Track defects after go-live"}
  - {id: history, label: "Retain historical data"}
  - {id: decommission, label: "Close temporary access"}
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/labs/">Labs</a></li><li><a href="/labs/enterprise-context/migration/">S/4HANA Migration</a></li><li aria-current="page">Cutover and Reconciliation</li></ol>
</nav>

<div class="research-canvas migration-guide">
  <header class="research-canvas__hero lab-intro" data-reveal>
    <div class="research-canvas__hero-copy">

      <h1>SAP migration cutover and reconciliation</h1>
      <p>A load can finish on time while reconciliation is still running. A cutover rehearsal exposes that problem while the team still has time to adjust the runbook and protect the release window.</p>
      <a class="research-canvas__button" href="#rehearsal">Build the rehearsal loop <span class="material-symbols-outlined" aria-hidden="true">arrow_downward</span></a>
    </div>
    <details class="research-canvas__signal lab-reference"><summary>Release gates</summary>
      <div class="research-canvas__signal-line"><strong>Load</strong><small>Technical completion</small></div>
      <div class="research-canvas__signal-line"><strong>Tie</strong><small>Business reconciliation</small></div>
      <div class="research-canvas__signal-line"><strong>Release</strong><small>Signed go/no-go</small></div>
      <em>No business release on green technical status alone.</em>
    </details>
  </header>

  {% include lab-contents.html %}

  <section class="research-canvas__boundary" data-reveal>
    <span class="material-symbols-outlined" aria-hidden="true">timer</span>
    <p><strong>Cutover is an execution product.</strong> It has a versioned plan, prerequisites, owners, timings, checkpoints, evidence, stop conditions and recovery decisions.</p>
    <p><strong>Rollback is object-specific.</strong> Do not assume migrated masters, stock or accounting data can simply be deleted. Define the last safe stop point before production starts.</p>
  </section>

  <section class="research-canvas__inventory" id="rehearsal" data-reveal>
    <header><h2>Rehearse the cutover</h2></header>
    <ol class="migration-guide__list migration-guide__list--stages" role="list">
      <li><strong>M0 · Object prototype</strong><p>Small data set: prove target semantics, mappings, legacy key handling, extensions and basic controls.</p></li>
      <li><strong>M1 · Integrated mock</strong><p>Run dependent objects in sequence and test cross-object references and representative end-to-end processes.</p></li>
      <li><strong>M2 · Production-volume mock</strong><p>Measure extraction, transformation, staging, simulation, migration, post-processing and reconciliation with realistic volume.</p></li>
      <li><strong>M3 · Full cutover rehearsal</strong><p>Use the real runbook, owners, freeze/delta model, interface sequence, evidence pack and go/no-go process.</p></li>
    </ol>
    <p><strong>Ready for cutover</strong> when critical defects are closed, mappings are stable, the run fits the window with contingency, reconciliation passes and recovery has been tested.</p>
  </section>

  <section class="research-canvas__inventory" id="freeze" data-reveal>
    <header><h2>Freeze the source</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Full freeze</strong><p>Stop relevant business changes before final extraction. Simplest reconciliation, highest business outage.</p></li>
      <li><a href="#delta">Snapshot plus delta</a><p>Take a base extract earlier and capture controlled changes until final cut-off. Lower outage, more engineering risk.</p></li>
      <li><strong>Selective freeze</strong><p>Freeze only clean organisational/business boundaries when the source can enforce them reliably.</p></li>
      <li><a href="#inventory-freeze">Stock freeze</a><p>Goods movements need stricter control because late postings change physical quantity and accounting value.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="delta" data-reveal>
    <header><h2>Capture the final delta</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Change detection</strong><p>Define timestamp, change pointer, document-change source or extractor watermark and how inserts, updates and deletions are represented.</p></li>
      <li><strong>Delta action</strong><p>For each object decide create, supported update, staging replacement, cancellation/recreation, skip or route to production integration.</p></li>
      <li><strong>Watermark ownership</strong><p>Do not advance the extraction watermark until the batch is accepted.</p></li>
      <li><strong>Duplicate control</strong><p>Use source key, run ID and target status so a retry cannot silently become a second creation.</p></li>
      <li><strong>Final delta closes authority</strong><p>After the accepted final delta, stop source creation for that scope or route all new business to S/4.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="inventory-freeze" data-reveal>
    <header><h2>Freeze and reconcile stock</h2></header>
    <ol class="migration-guide__list">
      <li><strong>Reduce movements</strong><p>Finish inbound, outbound, transfer and production postings where possible and drain posting queues.</p></li>
      <li><strong>Take the exact snapshot</strong><p>Record product, plant, storage location, batch, stock status, special stock, valuation type and other target dimensions.</p></li>
      <li><strong>Load and value</strong><p>Post initial stock using the agreed date, stock categories and valuation logic.</p></li>
      <li><a href="#reconciliation">Reconcile physical, IM and G/L</a><p>Quantity, value and accounting differences are separate defect classes.</p></li>
      <li><a href="#go-no-go">Release movements last</a><p>Open business posting only after stock and financial controls pass.</p></li>
    </ol>
  </section>

  <section class="research-canvas__inventory" id="run-control" data-reveal>
    <header><h2>Record each load run</h2></header>
    <ol class="migration-guide__list">
      <li><strong>Run identity</strong><p>Record run ID, migration project/object version, mapping version, source snapshot and staging/file batch.</p></li>
      <li><strong>Entry criteria</strong><p>Predecessors accepted, source extract complete, target ready, authorisations active and required interfaces controlled.</p></li>
      <li><strong>Execution evidence</strong><p>Capture start/end, counts, errors, warnings, corrections and retries plus independent control totals.</p></li>
      <li><strong>Exit criteria</strong><p>Technical processing complete, critical errors resolved, reconciliation passed and successor object cleared.</p></li>
      <li><strong>Stop condition</strong><p>Wrong snapshot, wrong mapping, systemic target error, control breach or runtime beyond the recovery point must stop the line.</p></li>
    </ol>
  </section>

  <section class="research-canvas__inventory" id="performance" data-reveal>
    <header><h2>Measure the cutover window</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Extraction</strong><p>Large source joins and late cleansing can consume the outage before SAP processing starts.</p></li>
      <li><strong>Transformation</strong><p>Profile mapping, deduplication, validation and staging generation with deterministic parallelism.</p></li>
      <li><strong>Simulation and migration</strong><p>Measure every critical migration object with production-like volume and target capacity.</p></li>
      <li><strong>Reconciliation</strong><p>Protect time for business and finance controls; do not give the entire contingency window to loading.</p></li>
      <li><strong>Contingency</strong><p>A plan that works only at the best measured runtime is not ready.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="errors" data-reveal>
    <header><h2>Classify errors before retrying</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Data defect</strong><p>Bad source value, duplicate, invalid reference, format or missing mapping. Fix the governed rule, not only one row.</p></li>
      <li><strong>Configuration defect</strong><p>Missing organisation, account, number range, scope or process setting; fix through approved configuration governance.</p></li>
      <li><strong>Dependency defect</strong><p>Predecessor master or key mapping is missing; fix the parent before retrying the child.</p></li>
      <li><strong>Technical transient</strong><p>Retry only after the target processing state is known and duplicate creation is controlled.</p></li>
      <li><strong>Business exception</strong><p>A technically valid record may still be out of scope; business owner approves exclude, recreate or manual treatment.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="reconciliation" data-reveal>
    <header><h2>Reconcile the target</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Key-set</strong><p>Source selected = target migrated + approved exclusions/recreations + unresolved defects.</p></li>
      <li><strong>Control totals</strong><p>Quantity, value, open amount, balance, acquisition value, depreciation and other object-specific sums.</p></li>
      <li><strong>Distribution</strong><p>Compare by company code, plant, sales organisation, customer, supplier, currency, stock status, aging bucket or asset class.</p></li>
      <li><strong>References</strong><p>Open transactions point to valid target masters and generated target IDs remain traceable to source keys.</p></li>
      <li><strong>Process execution</strong><p>Representative migrated data can continue through O2C, P2P, production, warehouse and clearing processes.</p></li>
      <li><a href="#financial-proof">Financial tie-out</a><p>Trial balance, AR/AP, assets, inventory value and migration clearing accounts explain the approved opening position.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="financial-proof" data-reveal>
    <header><h2>Sign off the opening balance</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Trial balance</strong><p>Source close and target opening reconcile by company code, ledger, currency and agreed dimensions.</p></li>
      <li><strong>AR ↔ G/L</strong><p>Customer open items and aging reconcile to control accounts.</p></li>
      <li><strong>AP ↔ G/L</strong><p>Supplier open items and aging reconcile to control accounts.</p></li>
      <li><strong>Assets ↔ G/L</strong><p>Asset acquisition/depreciation values reconcile to asset accounts.</p></li>
      <li><strong>Inventory ↔ G/L</strong><p>Loaded stock value and material valuation reconcile to inventory accounts.</p></li>
      <li><strong>Migration clearing</strong><p>Every clearing account has an expected final state and zero-balance gates are explicit.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="go-no-go" data-reveal>
    <header><h2>Decide whether to release</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Technical gate</strong><p>Critical jobs complete, target state known, interfaces ready, monitoring active and platform stable.</p></li>
      <li><strong>Data gate</strong><p>Object reconciliation passes thresholds, critical defects are closed and source-to-target lineage is complete.</p></li>
      <li><strong>Finance gate</strong><p>Opening position and subledger/G/L controls are approved.</p></li>
      <li><strong>Process gate</strong><p>Critical end-to-end smoke tests succeed on migrated data.</p></li>
      <li><strong>Decision gate</strong><p>Residual risks, defects, workarounds and owners are visible to the named decision authority.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="recovery" data-reveal>
    <header><h2>Stop and recover</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Abort before release</strong><p>Keep legacy authoritative when a critical gate fails before target business use starts.</p></li>
      <li><strong>Restore or rebuild</strong><p>Where the platform and operating contract support it, a pre-cutover restore/rebuild can provide a clean technical reset.</p></li>
      <li><strong>Object correction</strong><p>After accepted creation, use supported correction/reversal paths; some masters cannot be deleted once referenced.</p></li>
      <li><strong>Avoid uncontrolled dual operation</strong><p>Do not let ECC and S/4 accept the same business scope without a designed coexistence model.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="hypercare" data-reveal>
    <header><h2>Track defects after go-live</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Key lookup</strong><p>Support can trace legacy customer, supplier, product, order or asset to its target identity.</p></li>
      <li><strong>Migration-origin evidence</strong><p>Keep run ID, mapping version and source snapshot so production and migration defects can be separated.</p></li>
      <li><strong>Business outcomes</strong><p>Watch order failures, blocks, PO errors, stock differences, posting errors and integration backlog—not only row counts.</p></li>
      <li><a href="#decommission">Close deliberately</a><p>Set criteria for retiring temporary tools, access, staging and migration support ownership.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="history" data-reveal>
    <header><h2>Retain historical data</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Retention first</strong><p>Define legal, tax, audit and business-access periods. Retention does not automatically require old transactions inside new S/4 operational tables.</p></li>
      <li><strong>Read-only legacy</strong><p>Keep the old ERP under controlled read-only access where this meets audit and support needs.</p></li>
      <li><strong>Archive or data platform</strong><p>Preserve keys, lineage, authorisation and retention controls in the chosen history solution.</p></li>
      <li><strong>Make history searchable</strong><p>Users must be able to find old documents by legacy keys, business partner, product and date.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="decommission" data-reveal>
    <header><h2>Close temporary access</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Remove temporary users</strong><p>Revoke broad migration roles after the approved support window.</p></li>
      <li><strong>Remove temporary connections</strong><p>Close source DB access, RFC destinations, staging credentials, API users and firewall rules no longer required.</p></li>
      <li><strong>Apply staging retention</strong><p>Keep only the evidence required by project, audit and legal policy.</p></li>
      <li><strong>Archive the evidence pack</strong><p>Final mappings, control totals, key maps, load statistics, reconciliations, exceptions and approvals form the migration record.</p></li>
      <li><strong>Transfer surviving flows</strong><p>Anything that continues after go-live moves to a production integration owner.</p></li>
    </ul>
  </section>

  <div class="research-canvas__support" data-reveal>
    {% include atlas/author-block.html %}
    {% include atlas/disclaimer.html %}
  </div>
</div>
