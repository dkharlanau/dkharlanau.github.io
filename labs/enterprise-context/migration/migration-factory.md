---
layout: default
title: "SAP S/4HANA Migration Factory — Governance, Mock Cycles and Ownership"
description: "Lead operating model for an S/4HANA migration factory: environments, squads, mock cycles, defect control, design freeze, evidence and cutover ownership."
permalink: /labs/enterprise-context/migration/migration-factory/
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
  - governance
  - testing
  - cutover
career_impact: mapped
career_skills:
  - delivery-release
  - lead-decision
  - integration-recovery
lab_contents:
  - {id: factory-model, label: "Operating model"}
  - {id: roles, label: "Ownership"}
  - {id: environments, label: "Environment strategy"}
  - {id: cycles, label: "Mock cycles"}
  - {id: defects, label: "Defect burn-down"}
  - {id: metrics, label: "Factory metrics"}
  - {id: freeze, label: "Design freeze"}
  - {id: evidence, label: "Evidence retention"}
  - {id: daily, label: "Cutover control room"}
  - {id: assessment, label: "Lead assessment"}
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/labs/">Labs</a></li><li><a href="/labs/enterprise-context/">SAP Enterprise</a></li><li><a href="/labs/enterprise-context/migration/">S/4HANA Migration</a></li><li aria-current="page">Migration Factory</li></ol>
</nav>

<div class="research-canvas migration-guide">
  <header class="research-canvas__hero lab-intro" data-reveal>
    <div class="research-canvas__hero-copy">

      <h1>Running a migration factory</h1>
      <p>The factory is not a room full of loaders. It is the operating model that turns source ownership, mapping, target configuration, object dependencies, test cycles, defect decisions and reconciliation into one repeatable production run.</p>
      <a class="research-canvas__button" href="#factory-model">Build the operating model <span class="material-symbols-outlined" aria-hidden="true">arrow_downward</span></a>
    </div>
    <details class="research-canvas__signal lab-reference"><summary>Factory loop</summary>
      <div class="research-canvas__signal-line"><strong>Run</strong><small>Production-like cycle</small></div>
      <div class="research-canvas__signal-line"><strong>Learn</strong><small>Defect + timing evidence</small></div>
      <div class="research-canvas__signal-line"><strong>Freeze</strong><small>Stable cutover baseline</small></div>
      <em>Every mock must reduce uncertainty.</em>
    </details>
  </header>

  {% include lab-contents.html %}

  <section class="research-canvas__boundary" data-reveal>
    <span class="material-symbols-outlined" aria-hidden="true">groups</span>
    <p><strong>Migration ownership is cross-functional.</strong> Data teams can prepare and load records, but source owners explain legacy meaning, functional teams own target semantics, Finance signs financial opening, business owners accept operational state, and the migration Lead owns the integrated execution model.</p>
    <p><strong>One cutover needs one control model.</strong> Separate SD, MM, PP and FI trackers are useful locally, but the programme also needs one dependency graph, one object register, one defect classification and one go/no-go evidence pack.</p>
  </section>

  <section class="research-canvas__inventory" id="factory-model" data-reveal>
    <header><h2>Operating model</h2></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/design-register/">Object register</a><p>Every object has scope, target contract, owner, predecessors, mapping version, volume, delta, reconciliation and fallback.</p></li>
      <li><a href="#roles">Named ownership</a><p>Source, target functional, technical load, reconciliation, business acceptance and cutover decision roles are explicit.</p></li>
      <li><a href="/labs/enterprise-context/migration/domain-playbooks/#waves">Dependency board</a><p>Objects are released by predecessor readiness instead of independent module calendars.</p></li>
      <li><a href="#cycles">Mock-cycle cadence</a><p>Each cycle has frozen inputs, versioned logic, entry criteria, measured runtime, reconciliation and a defined learning objective.</p></li>
      <li><a href="#defects">Defect control</a><p>Classify the cause once, fix the governing rule, rerun affected scope and prove that the defect does not return.</p></li>
      <li><a href="#freeze">Design freeze</a><p>Freeze only after release contract, mappings, dependency, volume, delta and acceptance proof have converged.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="roles" data-reveal>
    <header><h2>Ownership</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Source owner</strong><p>Explains source semantics, validates population rules, owns source remediation and signs the closing source control total.</p></li>
      <li><strong>Target functional owner</strong><p>Owns target business meaning, configuration prerequisites, mapping decisions, expected derivations and process validation.</p></li>
      <li><strong>Migration engineering</strong><p>Owns extraction, transformation, staging or API execution, version control, automation, run logs and repeatability.</p></li>
      <li><strong>Finance control owner</strong><p>Owns subledger-to-G/L, inventory valuation, migration clearing and financial opening acceptance where the object has accounting impact.</p></li>
      <li><strong>Business acceptance owner</strong><p>Signs the operational outcome: the migrated object can support the day-one business process.</p></li>
      <li><strong>Migration Lead</strong><p>Owns integrated scope, dependency sequence, run model, unresolved risk, cutover evidence and escalation to the go/no-go authority.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="environments" data-reveal>
    <header><h2>Environment strategy</h2></header>
    <ul class="migration-guide__list">
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/cd29e96c4def4037a9f62820d72fd4ee.html" target="_blank" rel="noopener">Public Edition: project lifecycle matters</a><p>Current 2608 guidance describes creating the migration project in the development system, transporting it to test for test migration, and then transporting the successful project to production.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/29193bf0ebdd4583930b2176cb993268/c67e14ff693e423aae2b96d9f3b0fc91.html" target="_blank" rel="noopener">S/4HANA / Private: test-cycle project discipline</a><p>Current S/4HANA 2025 guidance describes test migration in a production-like test system and typically creating a new migration project for each new test transfer with the corrections learned from the previous run.</p></li>
      <li><strong>Keep test data representative</strong><p>Use realistic key distributions, document size, custom fields, currencies, organisational scope and known exception classes. Tiny clean samples are not volume proof.</p></li>
      <li><strong>Control configuration drift</strong><p>A migration mock against different number ranges, valuation, document types or organisational settings can pass and still teach the wrong lesson.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="cycles" data-reveal>
    <header><h2>Mock cycles</h2></header>
    <ol class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/cutover/#rehearsal">Object prototype</a><p>Question: can the target state be represented with the selected migration object or API, including keys and extensions?</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#rehearsal">Integrated dependency run</a><p>Question: do predecessors, generated target keys and cross-domain references work in the real sequence?</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#performance">Production-volume run</a><p>Question: does extraction → transformation → load → post-processing → reconciliation fit the window with contingency?</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#delta">Delta rehearsal</a><p>Question: can the baseline and final changes close without duplicates, missed changes or unclear source/target authority?</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#go-no-go">Full cutover rehearsal</a><p>Question: can the real people, controls, timings, interfaces, reconciliation and decision gates execute as one runbook?</p></li>
    </ol>
  </section>

  <section class="research-canvas__inventory" id="defects" data-reveal>
    <header><h2>Defect burn-down</h2></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/cutover/#errors">Source data</a><p>Invalid or missing source values, duplicates or inconsistent relationships. Decide whether to remediate source or transform deliberately.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#errors">Mapping or transformation</a><p>A governing rule is wrong or incomplete. Correct the versioned rule and rerun all records affected by it.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#errors">Target configuration</a><p>Missing organisation, account, scope, number range or process setup. Fix through the implementation configuration path.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#errors">Dependency</a><p>Parent object or target key is missing. Do not patch child data to hide a broken load sequence.</p></li>
      <li><a href="/labs/enterprise-context/migration/api-led-migration/#recovery">Execution or interface</a><p>Transient error, throttling, timeout or uncertain API result needs a restart rule that protects against duplicates.</p></li>
      <li><strong>Business exception</strong><p>The source record may be valid but out of agreed target scope. Route it to an explicit business decision instead of calling it a technical defect.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="metrics" data-reveal>
    <header><h2>Factory metrics</h2></header>
    <ul class="migration-guide__list">
      <li><strong>First-pass acceptance</strong><p>Share of selected instances accepted without repair. Use by object and defect class; do not hide recurring mapping defects behind final 100% success.</p></li>
      <li><strong>Reconciliation pass rate</strong><p>How many object controls pass without unexplained differences: key-set, quantity, value, finance and process proof.</p></li>
      <li><strong>Runtime trend</strong><p>Track the same production-like workload across cycles. Runtime improvement is useful only if scope and control quality remain comparable.</p></li>
      <li><strong>Repeat-defect rate</strong><p>A defect that returns after it was marked fixed is evidence that the governing rule or regression control is weak.</p></li>
      <li><strong>Critical unresolved exceptions</strong><p>Count by business impact and owner, not only severity labels. A small number can still block a dependency wave or financial sign-off.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="freeze" data-reveal>
    <header><h2>Design freeze</h2></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/design-register/#gates">Object contracts accepted</a><p>Exact release, scope, dependencies, mappings, volume, delta, reconciliation and fallback are signed or have visible residual risk.</p></li>
      <li><strong>Change control starts</strong><p>After freeze, a mapping, selection rule, object version or configuration change needs impact analysis and targeted regression.</p></li>
      <li><strong>Production baseline identified</strong><p>The cutover run points to known versions of transformations, Migration Cockpit project/content, API adapter, reconciliation queries and runbook.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#recovery">Recovery decisions frozen</a><p>Last safe stop points, fallback paths and authority decisions are agreed before production data starts moving.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="evidence" data-reveal>
    <header><h2>Evidence retention</h2></header>
    <ul class="migration-guide__list">
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/160335a19109485e9d96f5824f71de3d.html" target="_blank" rel="noopener">Public Edition migration messages are retained for 180 days</a><p>Current 2608 guidance states that migration messages are permanently deleted after the retention period. Do not make long-term audit evidence depend only on the live migration project messages.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#decommission">Archive the migration record</a><p>Keep final source controls, mapping versions, target keys, load statistics, reconciliation results, approved exceptions, sign-offs and relevant run evidence under project retention rules.</p></li>
      <li><a href="/labs/enterprise-context/migration/api-led-migration/#execution-ledger">Keep API execution lineage</a><p>For API-led loads, preserve request identity, source key, target key, response class and final reconciled state without retaining credentials or unnecessary sensitive payloads.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="daily" data-reveal>
    <header><h2>Cutover control room</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Object state</strong><p>Not started, running, blocked, technically complete, reconciled, accepted. Keep “complete” separate from “accepted”.</p></li>
      <li><strong>Critical path</strong><p>Which blocked object delays stock, open transactions, financial opening or business release?</p></li>
      <li><strong>Forecast vs recovery point</strong><p>Use measured runtime to forecast completion and compare it with the last safe stop point, not only the planned finish time.</p></li>
      <li><strong>Open decisions</strong><p>Every exception above threshold has an owner, decision deadline and impact on go/no-go.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#go-no-go">Evidence gates</a><p>Technical, data, finance, process and decision gates stay visible until business release.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="assessment" data-reveal>
    <header><h2>Lead assessment</h2></header>
    <ul class="migration-guide__list">
      <li><strong>One object register</strong><p>Every object has a verified target contract, owner, dependency, volume, delta, recovery and acceptance proof.</p></li>
      <li><strong>Mocks answer questions</strong><p>Prototype semantics, then dependencies, volume, delta and full cutover. Each cycle closes a specific uncertainty.</p></li>
      <li><strong>Defects fix rules</strong><p>Classify root cause and change the governing mapping, source, configuration or dependency rule instead of repeatedly repairing rows.</p></li>
      <li><strong>Freeze on evidence</strong><p>Only a production-like, reconciled and recoverable baseline becomes the cutover version.</p></li>
      <li><strong>Release on business proof</strong><p>The factory is successful when the target state is accepted and executable, not when loaders finish.</p></li>
    </ul>
  </section>

  <div class="research-canvas__support" data-reveal>
    {% include atlas/author-block.html %}
    {% include atlas/disclaimer.html %}
  </div>
</div>