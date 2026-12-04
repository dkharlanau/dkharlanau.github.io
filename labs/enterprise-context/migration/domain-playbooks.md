---
layout: default
title: "SAP S/4HANA Migration Domain Playbooks — SD, MM, PP, EWM, FI and CO"
description: "Practical greenfield migration playbooks for Sales, Procurement, Inventory, Production, Quality, Warehouse, Finance, Controlling and Asset Management."
permalink: /labs/enterprise-context/migration/domain-playbooks/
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
  - sales
  - procurement
  - production
  - finance
career_impact: mapped
career_skills:
  - logistics-p2p
  - logistics-production-quality
  - sales-o2c
lab_contents:
  - {id: waves, label: "Load waves"}
  - {id: sales, label: "Sales / SD"}
  - {id: sales-partial, label: "Sales decision"}
  - {id: sales-reconcile, label: "Sales proof"}
  - {id: procurement, label: "Procurement / MM"}
  - {id: procurement-grir, label: "Procurement + Finance"}
  - {id: procurement-reconcile, label: "Procurement proof"}
  - {id: inventory, label: "Inventory and warehouse"}
  - {id: ewm, label: "EWM boundary"}
  - {id: production, label: "Production / PP"}
  - {id: production-wip, label: "Production + Finance"}
  - {id: quality, label: "Quality / QM"}
  - {id: finance, label: "Finance / FI"}
  - {id: controlling, label: "Controlling / CO"}
  - {id: assets, label: "Asset Accounting"}
  - {id: maintenance-projects, label: "Maintenance and projects"}
  - {id: finance-proof, label: "Cross-domain reconciliation"}
  - {id: ownership, label: "Ownership model"}
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/labs/">Labs</a></li><li><a href="/labs/enterprise-context/migration/">S/4HANA Migration</a></li><li aria-current="page">Domain Playbooks</li></ol>
</nav>

<div class="research-canvas migration-guide">
  <header class="research-canvas__hero lab-intro" data-reveal>
    <div class="research-canvas__hero-copy">

      <h1>Migration playbooks by business domain</h1>
      <p>SD, MM, PP, EWM, QM, FI and CO do not migrate independently. Orders depend on master data. Stock depends on valuation. Production depends on planning masters. Finance must prove the opening position across all of them.</p>
      <a class="research-canvas__button" href="#waves">Start with the waves <span class="material-symbols-outlined" aria-hidden="true">arrow_downward</span></a>
    </div>
    <details class="research-canvas__signal lab-reference"><summary>Migration logic</summary>
      <div class="research-canvas__signal-line"><strong>Master</strong><small>Build dependencies</small></div>
      <div class="research-canvas__signal-line"><strong>Open</strong><small>Carry valid open state</small></div>
      <div class="research-canvas__signal-line"><strong>Prove</strong><small>Reconcile outcomes</small></div>
      <em>Module plans must converge into one business cutover.</em>
    </details>
  </header>

  {% include lab-contents.html %}

  <section class="research-canvas__boundary" data-reveal>
    <span class="material-symbols-outlined" aria-hidden="true">rule</span>
    <p><strong>Problem:</strong> module teams can produce individually correct load plans that fail as one cutover because shared master data, open-document state, stock valuation and financial opening balances depend on each other.</p>
    <p><strong>Open-document rules are object- and approach-specific.</strong> Current staging objects for open sales and purchase orders carry initial open state, not an old executed document flow. S/4HANA 2025 also provides direct-transfer objects with their own source selection. Other document families can behave differently: for example, a direct-transfer sales contract can migrate the remaining quantity of a partially processed contract. Never turn one object's restriction into a universal migration rule.</p>
    <p><strong>Architectural consequence.</strong> When an executed legacy chain is not supported by the selected migration object, retain the executed chain as history and create only the remaining business commitment in the target under an approved cutover rule. Do not rebuild historical receipts, deliveries, invoices or confirmations only to imitate the old document flow.</p>
  </section>

  <section class="research-canvas__inventory" id="waves" data-reveal>
    <header><h2>Load waves</h2><p>Validate the final order against the migration-object prerequisites for the exact target release and migration approach.</p></header>
    <div class="research-route-list">
      <a id="wave-0" href="#wave-0"><span>0</span><strong>Target configuration</strong><small>Organisational structures, currencies, ledgers, valuation, number ranges, document types, plants, sales areas, purchasing organisations, scope and required extensions are usable.</small><i class="material-symbols-outlined" aria-hidden="true">settings</i></a>
      <a id="wave-1" href="#wave-1"><span>1</span><strong>Shared foundations</strong><small>Business Partners, customers, suppliers, banks, G/L accounts, cost centres, profit centres and shared references.</small><i class="material-symbols-outlined" aria-hidden="true">badge</i></a>
      <a id="wave-2" href="#wave-2"><span>2</span><strong>Operational master graph</strong><small>Products and organisational views, sales and purchasing masters, classification, BOMs, work centres, routings, production versions, quality and warehouse masters.</small><i class="material-symbols-outlined" aria-hidden="true">schema</i></a>
      <a id="wave-3" href="#wave-3"><span>3</span><strong>Eligible open business</strong><small>Only transaction state supported by the exact migration object and approach, plus approved target recreation of remaining commitments where legacy execution history cannot move.</small><i class="material-symbols-outlined" aria-hidden="true">pending_actions</i></a>
      <a id="wave-4" href="#wave-4"><span>4</span><strong>Stock and financial opening position</strong><small>Inventory, AP/AR open items, G/L balances, asset values and other cutover balances in the agreed financial sequence.</small><i class="material-symbols-outlined" aria-hidden="true">balance</i></a>
      <a id="wave-5" href="#wave-5"><span>5</span><strong>Delta, integrations and release</strong><small>Final deltas, recurring interfaces, reconciliation, business sign-off, go/no-go and controlled release.</small><i class="material-symbols-outlined" aria-hidden="true">rocket_launch</i></a>
    </div>
  </section>

  <section class="research-canvas__inventory" id="sales" data-reveal>
    <header><h2>Sales / SD</h2></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/object-catalog/#foundation">Customer and Business Partner</a><p>Set grouping, numbering, roles, company-code and sales-area views, partner functions, addresses, tax data and source-to-target keys first.</p></li>
      <li><a href="/labs/enterprise-context/migration/object-catalog/#foundation">Product sales views</a><p>Sales organisation, distribution channel, units, tax and availability-relevant attributes must match the new process design.</p></li>
      <li><a href="/labs/enterprise-context/sales-processes/mechanisms/">Pricing follows the new design</a><p>Migrate only condition records still needed. Do not use migration to copy obsolete condition technique or local exceptions into greenfield S/4.</p></li>
      <li><a href="/labs/enterprise-context/migration/object-catalog/#open-business">Open sales orders</a><p>Use the released object only for the open state it supports. Staging and direct-transfer content can have different selection and scope rules, so freeze the rule against the exact target release.</p></li>
      <li><a href="#sales-partial">Partially executed order</a><p>If the selected object excludes the executed chain, keep that chain in legacy history and recreate only the remaining customer commitment in the target. Do not assume the rule for sales orders also applies to contracts or every direct-transfer object.</p></li>
      <li><a href="#sales-reconcile">Prove the promise</a><p>Reconcile selected/migrated/excluded records, open quantity and value, then run ATP → delivery → goods issue → billing on representative target orders.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="sales-partial" data-reveal>
    <header><h2>Sales decision</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Eligible open order state</strong><p>Use the released migration object and validate its migration approach, document type, selection, field and status restrictions.</p></li>
      <li><strong>Executed flow is out of scope</strong><p>Retain deliveries, billing and other executed documents as history. Create only the remaining target commitment when the business still needs it.</p></li>
      <li><strong>Object-specific exception</strong><p>Some migration objects have their own partial-processing logic. S/4HANA direct-transfer sales-contract content, for example, can migrate the remaining quantity of a partially processed contract. Read the object documentation instead of reusing the sales-order rule.</p></li>
      <li><strong>Complex scenarios</strong><p>Returns, intercompany, third-party and configurable products need an explicit cutover rule and target process test; do not assume the generic order object covers them.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="sales-reconcile" data-reveal>
    <header><h2>Sales proof</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Population</strong><p>Selected source = migrated + approved exclusions + commitments deliberately recreated in target + unresolved defects.</p></li>
      <li><strong>Open quantity</strong><p>Compare remaining business quantity by customer, product and sales organisation with unit conversions controlled.</p></li>
      <li><strong>Commercial value</strong><p>Compare expected net value and key pricing components. Approved redesign differences must be visible.</p></li>
      <li><strong>Executable flow</strong><p>Prove ATP, delivery, warehouse execution, PGI, billing and accounting on migrated or recreated target records.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="procurement" data-reveal>
    <header><h2>Procurement / MM</h2></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/object-catalog/#foundation">Supplier and product</a><p>Supplier purchasing/company-code views and product purchasing/plant/valuation data must be stable before purchasing documents.</p></li>
      <li><a href="/labs/enterprise-context/migration/object-catalog/#domain-master">Source-of-supply masters</a><p>Migrate purchasing info records, source lists and contracts only when they remain valid in the new sourcing design.</p></li>
      <li><a href="/labs/enterprise-context/migration/object-catalog/#open-business">Open purchase orders</a><p>The staging open-PO object is for items that have not yet been delivered and invoiced. Direct transfer has its own selection logic. Confirm the exact approach before deciding whether to close, split, recreate or migrate a source PO.</p></li>
      <li><a href="#procurement-grir">Remaining commitment</a><p>If purchasing activity must continue but the old execution chain cannot move, recreate the required target PO and handle historical GR/IR, receipts and invoices through the agreed finance/history boundary.</p></li>
      <li><a href="#procurement-reconcile">Prove P2P</a><p>Reconcile remaining quantity/value and test receipt, quality where relevant, invoice posting and accounting.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="procurement-grir" data-reveal>
    <header><h2>Procurement + Finance</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Operational remainder</strong><p>Create only the commitment that still needs target execution when the selected migration object cannot carry the old execution state; do not recreate historical goods movements.</p></li>
      <li><strong>Financial opening position</strong><p>Finance defines the treatment of unmatched receipts, invoices, clearing exposure and migrated open items.</p></li>
      <li><strong>One control equation</strong><p>Source remaining commitments + GR/IR/open-item position must explain the target PO population and target financial opening balance.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="procurement-reconcile" data-reveal>
    <header><h2>Procurement proof</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Population</strong><p>Selected source = migrated + approved exclusions + intentionally recreated commitments + unresolved failures.</p></li>
      <li><strong>Quantity and value</strong><p>Compare by supplier, product, plant, purchasing organisation and account assignment.</p></li>
      <li><strong>Executable P2P</strong><p>A target PO must support the real next step: receipt, inspection, invoice and accounting.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="inventory" data-reveal>
    <header><h2>Inventory and warehouse</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Define the stock dimensions</strong><p>Unrestricted, quality, blocked, special stock, batch, serial, valuation type and storage location need explicit rules.</p></li>
      <li><strong>Freeze movements tightly</strong><p>Complete as many inbound, outbound, transfer and production movements as possible before the final snapshot.</p></li>
      <li><strong>Reconcile quantity and value together</strong><p>Inventory quantity, material valuation and G/L inventory accounts form one control set.</p></li>
      <li><a href="#ewm">Separate IM and EWM cutover</a><p>Bins, warehouse product data, HUs and warehouse execution are a different layer from plant/storage-location stock.</p></li>
      <li><strong>Use the stock</strong><p>Test ATP, goods issue, receipt, transfer, picking and production staging on representative stock categories.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="ewm" data-reveal>
    <header><h2>EWM boundary</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Structure ready</strong><p>Warehouse number, storage types, sections, activity areas, bins and process configuration.</p></li>
      <li><strong>Warehouse product ready</strong><p>Products have the attributes needed for putaway, picking, storage and handling.</p></li>
      <li><strong>Physical state aligned</strong><p>Define the selected deployment's method for IM stock, EWM stock, handling units and final physical reconciliation.</p></li>
      <li><strong>Close old execution where possible</strong><p>Complete or cancel old warehouse tasks and waves rather than carrying uncontrolled execution state across systems.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="production" data-reveal>
    <header><h2>Production / PP</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Planning-ready product</strong><p>MRP, procurement type, production scheduling, lot size, storage and valuation data reflect the target design.</p></li>
      <li><a href="/labs/enterprise-context/migration/object-catalog/#production-master">BOM → work centre → routing → production version</a><p>Treat these as one executable master graph and validate dates, units, capacity and costing relationships.</p></li>
      <li><a href="#quality">Quality dependencies</a><p>Inspection setup and plans can affect production release and goods receipt.</p></li>
      <li><a href="/labs/enterprise-context/migration/object-catalog/#release-watchlist">Open production orders</a><p>Use the exact status contract for the target object. Public Edition 2608 PP_PRODNORD accepts source orders in Created or Released status and creates target orders in status Created. Do not generalise that behaviour to another release or approach.</p></li>
      <li><a href="#production-wip">WIP is also Finance</a><p>Operational remaining work and financial WIP/variance/settlement positions need one cutover design.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="production-wip" data-reveal>
    <header><h2>Production + Finance</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Close what can be closed</strong><p>Reducing partially processed orders removes reservation, WIP, variance and settlement complexity.</p></li>
      <li><strong>Carry only supportable remaining work</strong><p>If the selected object cannot migrate the execution state, start a controlled target order for remaining production rather than rebuilding consumed history.</p></li>
      <li><a href="#finance">Finance owns the value rule</a><p>Agree how inventory, WIP, variance and settlement enter the target opening position.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="quality" data-reveal>
    <header><h2>Quality / QM</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Quality masters</strong><p>Sequence methods, characteristics, plans, catalogues and product inspection setup before dependent processes.</p></li>
      <li><strong>Open quality work</strong><p>Close existing inspection work where possible; otherwise verify the exact supported migration path and preserve the business state explicitly.</p></li>
      <li><a href="#inventory">Quality stock</a><p>Quality inspection stock must reconcile with Inventory Management and the physical cutover state.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="finance" data-reveal>
    <header><h2>Finance / FI</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Financial foundations</strong><p>G/L accounts, Business Partners, banks, cost centres, profit centres and required account assignments exist first.</p></li>
      <li><strong>AP and AR open items</strong><p>Carry outstanding items with the dates, currencies, tax and payment attributes needed for clearing and reporting.</p></li>
      <li><strong>G/L opening position</strong><p>Define migration key date, required balances/line items, periods, currencies and current-year reporting requirement.</p></li>
      <li><a href="#assets">Fixed assets</a><p>Sequence asset master and legacy values/postings around the target Asset Accounting transfer date.</p></li>
      <li><a href="#finance-proof">Trial balance is the gate</a><p>Source closing and target opening positions reconcile by company code, ledger, currency and agreed dimensions.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="controlling" data-reveal>
    <header><h2>Controlling / CO</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Cost and profit centres</strong><p>Validate hierarchy, validity, owners and reporting design before logistics and asset assignments use them.</p></li>
      <li><strong>Orders and projects</strong><p>Carry only structures and open commitments required by the target; close obsolete controlling objects.</p></li>
      <li><a href="#production-wip">Production accounting</a><p>WIP, variance and settlement rules align with the production cutover and financial opening position.</p></li>
      <li><a href="#finance-proof">Management reconciliation</a><p>Reconcile required profit-centre, cost-centre, project and segment views, not only company-code totals.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="assets" data-reveal>
    <header><h2>Asset Accounting</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Asset master</strong><p>Asset class, company code, cost/profit assignments, locations and technical references match the target organisation.</p></li>
      <li><strong>Legacy values/postings</strong><p>Coordinate acquisition value, accumulated depreciation, current-year depreciation and transfer date with the selected object.</p></li>
      <li><a href="#finance-proof">Subledger ↔ G/L</a><p>Asset balances and reconciliation accounts agree before Finance accepts cutover.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="maintenance-projects" data-reveal>
    <header><h2>Maintenance and projects</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Functional locations and equipment</strong><p>Build hierarchy, serial relationships, classification and organisational assignments before plans and open work.</p></li>
      <li><a href="/labs/enterprise-context/migration/object-catalog/#release-watchlist">Maintenance plans and open work</a><p>Close completed legacy work and verify support before carrying open order state. Public Edition 2608 maintenance-order migration uses internal numbering, so preserve a legacy cross-reference where old order numbers matter.</p></li>
      <li><strong>Projects and WBS</strong><p>Coordinate project master, status, organisational assignments, open purchasing commitments and financial balances.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="finance-proof" data-reveal>
    <header><h2>Cross-domain reconciliation</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Inventory quantity ↔ value ↔ G/L</strong><p>Physical/logistics quantities, valuation and inventory accounts explain the same opening stock.</p></li>
      <li><strong>Customer open items ↔ AR</strong><p>Open-item totals and aging reconcile to the G/L control position.</p></li>
      <li><strong>Supplier open items ↔ AP</strong><p>Supplier balances and aging reconcile to the financial opening position.</p></li>
      <li><strong>Asset values ↔ G/L</strong><p>Acquisition and depreciation values tie to asset reconciliation accounts.</p></li>
      <li><a href="#procurement-grir">Procurement remainder ↔ GR/IR</a><p>Target commitments and financial clearing exposure are explained together.</p></li>
      <li><a href="#production-wip">Production remainder ↔ WIP</a><p>Remaining operational work and financial WIP/settlement position agree.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="ownership" data-reveal>
    <header><h2>Ownership model</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Business data owner</strong><p>Approves population, cleansing, exceptions, reconciliation and acceptance.</p></li>
      <li><strong>Functional migration lead</strong><p>Owns target meaning, object fit, dependencies, mappings and business validation.</p></li>
      <li><strong>Data engineering lead</strong><p>Owns extraction, transformation, lineage, staging and automated quality controls.</p></li>
      <li><strong>Cutover/control lead</strong><p>Owns sequence, freeze, timing, checkpoints, evidence and recovery coordination.</p></li>
      <li><strong>Security/platform owners</strong><p>Control temporary connections, roles, secrets and post-migration decommissioning.</p></li>
    </ul>
  </section>

  <div class="research-canvas__support" data-reveal>
    {% include atlas/author-block.html %}
    {% include atlas/disclaimer.html %}
  </div>
</div>
