---
layout: default
title: "SAP S/4HANA Greenfield Migration — Architecture and Data Load"
description: "Lead-level greenfield S/4HANA migration architecture: scope, sequencing, Migration Cockpit, API-led loading, migration factory, cutover, and reconciliation."
permalink: /labs/enterprise-context/migration/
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
  - greenfield
  - data-migration
  - logistics
career_impact: mapped
career_skills:
  - integration-deployment
  - logistics-master-data
  - delivery-release
lab_contents:
  - {id: migration-map, label: "Migration guides"}
  - {id: architecture-model, label: "What to bring into scope"}
  - {id: source-path, label: "Direct transfer and staging"}
  - {id: deployment-boundary, label: "Deployment boundary"}
  - {id: dependency-model, label: "Dependency model"}
  - {id: lead-rules, label: "Lead rules"}
  - {id: official-source-map, label: "Official source map"}
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/labs/">Labs</a></li><li><a href="/labs/enterprise-context/">SAP Enterprise</a></li><li aria-current="page">S/4HANA Migration</li></ol>
</nav>

<div class="research-canvas migration-guide">
  <header class="research-canvas__hero lab-intro" data-reveal>
    <div class="research-canvas__hero-copy">

      <h1>Migrating to SAP S/4HANA</h1>
      <p>In a greenfield migration, the first problem is deciding what the new system needs on day one. Start with the work that must continue, then trace which records it depends on, what can stay in history and how to prove the opening balances and quantities.</p>
      <a class="research-canvas__button" href="#migration-map">Open the migration map <span class="material-symbols-outlined" aria-hidden="true">arrow_downward</span></a>
    </div>
    <details class="research-canvas__signal lab-reference"><summary>Architect view</summary>
      <div class="research-canvas__signal-line"><strong>Scope</strong><small>What moves and what does not</small></div>
      <div class="research-canvas__signal-line"><strong>Load</strong><small>Objects, tools, dependencies</small></div>
      <div class="research-canvas__signal-line"><strong>Prove</strong><small>Reconcile before release</small></div>
      <em>Baseline: Public Cloud 2608 and S/4HANA 2025 documentation.</em>
    </details>
  </header>

  {% include lab-contents.html %}

  <section class="research-canvas__boundary" data-reveal>
    <span class="material-symbols-outlined" aria-hidden="true">conversion_path</span>
    <p><strong>Greenfield is not “copy ECC into S/4”.</strong> Standard migration is focused on the initial operating state: master data, eligible open business, inventory, open items and balances.</p>
    <p><strong>Closed operational history is a separate decision.</strong> Keep it in a governed legacy system, archive or data platform unless an explicit business, legal and supported target requirement justifies another path.</p>
    <a href="/labs/enterprise-context/deployment-models/">Check deployment-model boundaries</a>
  </section>

  <section class="research-canvas__inventory" id="migration-map" data-reveal>
    <header><h2>Migration guides</h2><p>Object knowledge without sequencing is incomplete. Tool knowledge without reconciliation is unsafe.</p></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/object-catalog/">Migration Object Catalog</a><p>Master data, open business, balances and object families across SD, MM, PP, QM, EWM, PM, PS, FI and CO.</p></li>
      <li><a href="/labs/enterprise-context/migration/tooling/">Tools and Technical Paths</a><p>Migration Cockpit, staging, direct transfer, APIs, IDocs, ETL, LTMOM, Public Cloud modeler and custom engineering.</p></li>
      <li><a href="/labs/enterprise-context/migration/api-led-migration/">API-Led Migration</a><p>When a released API is justified, plus dependency queues, source-to-target keys, retry safety, throughput proof, delta strategy and reconciliation.</p></li>
      <li><a href="/labs/enterprise-context/migration/design-register/">Migration Design Register</a><p>One object-level contract for release, method, dependencies, numbering, volume, delta, reconciliation, ownership, fallback and evidence.</p></li>
      <li><a href="/labs/enterprise-context/migration/migration-factory/">Migration Factory</a><p>Ownership, environments, mock cycles, defect burn-down, convergence metrics, design freeze, evidence retention and cutover control.</p></li>
      <li><a href="/labs/enterprise-context/migration/domain-playbooks/">Domain Playbooks</a><p>Sales, Procurement, Inventory, EWM, Production, Quality, Finance, Controlling, Assets and cross-domain dependencies.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/">Cutover and Reconciliation</a><p>Mocks, freeze, deltas, run control, recovery, financial proof, go/no-go, hypercare and decommissioning.</p></li>
      <li><a href="/labs/enterprise-context/migration/lead-assessment/">Lead Assessment Drills</a><p>Architecture questions on history, partial documents, numbering, API recovery, throughput, stock/value, rollback, cloud restrictions and ownership.</p></li>
      <li><a href="#architecture-model">Architecture Model</a><p>Scope classes, source paths, dependency gates, evidence and deployment choices.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="architecture-model" data-reveal>
    <header><h2>What to bring into scope</h2></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/domain-playbooks/#wave-0">Configuration</a><p>Company codes, plants, sales and purchasing structures, ledgers, valuation, process configuration and scope belong to implementation/configuration governance.</p></li>
      <li><a href="/labs/enterprise-context/migration/object-catalog/#foundation">Foundation master data</a><p>Business Partners, customers, suppliers, products, banks, G/L accounts, cost/profit structures and common references.</p></li>
      <li><a href="/labs/enterprise-context/migration/object-catalog/#domain-master">Domain and planning master data</a><p>Purchasing masters, classification, BOMs, work centres, routings, production versions, quality, warehouse and maintenance structures.</p></li>
      <li><a href="/labs/enterprise-context/migration/object-catalog/#open-business">Eligible open business</a><p>Open contracts and orders only where the released migration object supports the current state. Follow-on document flow is a critical restriction.</p></li>
      <li><a href="/labs/enterprise-context/migration/object-catalog/#balances">Stock, open items and balances</a><p>Inventory quantities/values, AP/AR, G/L balances, assets and other opening positions require business and financial reconciliation.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#history">Closed history</a><p>Retain it through the agreed history architecture instead of rebuilding old operational document chains in S/4.</p></li>
      <li><a href="/labs/enterprise-context/migration/tooling/#integration-after-go-live">Recurring flows</a><p>If the data continues after go-live, treat it as production integration with monitoring, retry, ownership and change governance.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="source-path" data-reveal>
    <header><h2>Direct transfer and staging</h2></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/tooling/#direct-transfer">Supported SAP source</a><p>Direct transfer can reduce custom extraction. It does not remove scope, mapping, prerequisite, simulation or reconciliation work.</p></li>
      <li><a href="/labs/enterprise-context/migration/tooling/#staging">External or mixed legacy sources</a><p>Extract and harmonise outside S/4, populate the SAP staging contract, process mappings, simulate, migrate and reconcile.</p></li>
      <li><a href="/labs/enterprise-context/migration/api-led-migration/#decision">No suitable migration object</a><p>Prove the gap, then compare a released API/interface, modeler enhancement or a controlled custom loader. Never write directly to application tables.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="deployment-boundary" data-reveal>
    <header><h2>Deployment boundary</h2></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/tooling/#public-cloud">S/4HANA Cloud Public Edition</a><p>Use released migration objects and supported migration approaches. Public Cloud 2608 documents staging-table migration and direct transfer from SAP systems; modeler changes are limited to SAP-released content.</p></li>
      <li><a href="/labs/enterprise-context/migration/tooling/#private-cloud">S/4HANA Cloud Private Edition</a><p>Migration Cockpit remains central with broader technical control and LTMOM modelling.</p></li>
      <li><a href="/labs/enterprise-context/migration/tooling/#on-premise">S/4HANA On-Premise</a><p>Similar Migration Cockpit/LTMOM capabilities plus full system control. More freedom increases the need for clean-core governance.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="dependency-model" data-reveal>
    <header><h2>Dependency model</h2></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/domain-playbooks/#wave-0">Configuration ready</a><p>Target organisations, ledgers, valuation, number ranges, scope and process settings are usable.</p></li>
      <li><a href="/labs/enterprise-context/migration/domain-playbooks/#wave-1">Shared foundations</a><p>Business Partners, financial masters and common reference objects.</p></li>
      <li><a href="/labs/enterprise-context/migration/domain-playbooks/#wave-2">Operational masters</a><p>Products, purchasing/sales masters, production, quality, warehouse and maintenance dependencies.</p></li>
      <li><a href="/labs/enterprise-context/migration/domain-playbooks/#wave-3">Eligible open business</a><p>Open transactions that can be represented safely under the current migration-object restrictions.</p></li>
      <li><a href="/labs/enterprise-context/migration/domain-playbooks/#wave-4">Stock and financial opening</a><p>Inventory, AP/AR, G/L, assets and related cross-domain reconciliation.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#delta">Final delta and release</a><p>Final changes, production integrations, reconciliation, go/no-go and controlled business release.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="lead-rules" data-reveal>
    <header><h2>Lead rules</h2></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/cutover/#reconciliation">Technical success is not business acceptance</a><p>Prove quantities, values, references and executable processes.</p></li>
      <li><a href="/labs/enterprise-context/migration/object-catalog/">Object availability is release-specific</a><p>Check the current Available Migration Objects documentation, prerequisites and restrictions before design freeze.</p></li>
      <li><a href="/labs/enterprise-context/migration/tooling/#id-mapping">Legacy keys are governed data</a><p>Keep source-to-target identity even when S/4 generates internal numbers.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#rehearsal">Rehearsals must converge on production</a><p>Same logic, realistic volume, measured runtime, real reconciliation and controlled defect burn-down.</p></li>
      <li><a href="/labs/enterprise-context/migration/tooling/#engineering-kit">Version migration logic like software</a><p>Mappings, transformations, validations, reconciliation queries and runbooks belong under engineering control.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="official-source-map" data-reveal>
    <header><h2>Official source map</h2></header>
    <ul class="migration-guide__list">
      <li><a href="https://help.sap.com/S4_CE_DM" target="_blank" rel="noopener">Public Edition — Data Migration</a><p>Migration process, staging tables and direct transfer.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Public Edition — Available Migration Objects</a><p>Object-specific prerequisites, restrictions and migration approach.</p></li>
      <li><a href="https://help.sap.com/S4_CE_DM_STATUS" target="_blank" rel="noopener">Public Edition — Data Migration Status</a><p>Status and audit support for the staging-table approach.</p></li>
      <li><a href="https://help.sap.com/S4_OP_DM" target="_blank" rel="noopener">S/4HANA / Private Edition — Data Migration</a><p>Migration Cockpit guidance for the broader S/4HANA stack.</p></li>
      <li><a href="https://help.sap.com/S4_OP_MO" target="_blank" rel="noopener">S/4HANA / Private Edition — Available Migration Objects</a><p>Release-specific migration content and object documentation.</p></li>
    </ul>
  </section>

  <div class="research-canvas__support" data-reveal>
    {% include atlas/author-block.html %}
    {% include atlas/disclaimer.html %}
  </div>
</div>