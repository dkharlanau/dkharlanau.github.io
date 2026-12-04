---
layout: default
title: "SAP S/4HANA Migration Object Catalog — Greenfield Load Scope"
description: "A practical catalog of S/4HANA migration object families for Sales, Procurement, Inventory, Production, Quality, EWM, Finance, Controlling and Asset Management."
permalink: /labs/enterprise-context/migration/object-catalog/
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
  - migration-cockpit
  - master-data
  - logistics
career_impact: mapped
career_skills:
  - logistics-master-data
  - sales-o2c
  - logistics-p2p
lab_contents:
  - {id: release-watchlist, label: "Check object availability by release"}
  - {id: foundation, label: "Foundation"}
  - {id: domain-master, label: "Sales and procurement masters"}
  - {id: production-master, label: "Production and engineering"}
  - {id: quality-warehouse, label: "Quality, warehouse and asset operations"}
  - {id: open-business, label: "Open orders and other business documents"}
  - {id: balances, label: "Balances, stock and finance"}
  - {id: not-migration, label: "Objects that need another route"}
  - {id: object-readiness-card, label: "Object readiness card"}
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/labs/">Labs</a></li><li><a href="/labs/enterprise-context/migration/">S/4HANA Migration</a></li><li aria-current="page">Object Catalog</li></ol>
</nav>

<div class="research-canvas migration-guide">
  <header class="research-canvas__hero lab-intro" data-reveal>
    <div class="research-canvas__hero-copy">

      <h1>SAP S/4HANA migration objects</h1>
      <p>This catalog is an architecture map, not a frozen SAP object list. SAP changes migration content by release, deployment model, scope item and country. Use the catalog to define the migration scope, then confirm every object in the target system documentation.</p>
      <a class="research-canvas__button" href="#foundation">Start with foundations <span class="material-symbols-outlined" aria-hidden="true">arrow_downward</span></a>
    </div>
    <details class="research-canvas__signal lab-reference"><summary>Object decision</summary>
      <div class="research-canvas__signal-line"><strong>Need</strong><small>Day-1 business state</small></div>
      <div class="research-canvas__signal-line"><strong>Object</strong><small>Released migration content</small></div>
      <div class="research-canvas__signal-line"><strong>Proof</strong><small>Business validation</small></div>
      <em>Always check exact target release.</em>
    </details>
  </header>

  {% include lab-contents.html %}

  <section class="research-canvas__boundary" data-reveal>
    <span class="material-symbols-outlined" aria-hidden="true">warning</span>
    <p><strong>Do not promise “all ECC data”.</strong> Migration Cockpit objects are built for specific business objects and specific initial-load purposes. A migration object can create data and can have strict limits on updates, document status, follow-on documents, countries, extensions and prerequisites.</p>
    <p><strong>Object names below are families and common examples.</strong> Use <a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Available Migration Objects for Public Edition</a> or <a href="https://help.sap.com/S4_OP_MO" target="_blank" rel="noopener">Available Migration Objects for S/4HANA / Private Edition</a> before design freeze.</p>
  </section>

  <section class="research-canvas__inventory" id="release-watchlist" data-reveal>
    <header>
      <h2>Check object availability by release</h2>
      <p>These current Public Edition examples show why the migration register must store release-level restrictions instead of only an object name.</p>
    </header>
    <ul class="migration-guide__list">
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/da48c42d19e6484a90795feb509d2fc4.html" target="_blank" rel="noopener">Open sales order: staging, custom fields, released extra fields</a><p>The 2608 object SLS_ORDER_2 uses staging tables, supports custom fields for sales document header/item, and supports selected additional standard fields through the Public Cloud Migration Object Modeler. It still represents open initial state, not historical document flow.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/bcac78c2e4454b0a8f1409a06e447b2f.html" target="_blank" rel="noopener">Production order: Created or Released only</a><p>The 2608 object PP_PRODNORD supports source orders in Created or Released status. After migration, the target production orders have status Created. Product and production version are mandatory prerequisites.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/846562085c054f16ae13d851557cc086.html" target="_blank" rel="noopener">Maintenance order: internal numbering only</a><p>The current PM_MAINTORD2 migration object does not support external number ranges. If legacy order numbers matter for lookup or audit, keep a governed cross-reference instead of assuming number preservation.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/3fb24f963798441da2867718ca6f711f.html" target="_blank" rel="noopener">Purchase contract: item-category limits matter</a><p>The current object does not support external services, creation of configurations, and several item categories including third-party, enhanced limits, consignment and subcontracting. A generic “contract migration” line in a plan is therefore too broad.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/9c62e3f7092744d49021051301263e85.html" target="_blank" rel="noopener">Product extension: new organisational levels, not updates</a><p>PROD_EXT_2 can extend an existing product to new plants, valuation areas, distribution chains or storage locations. It does not update existing organisational levels. Valuation data is also a prerequisite for stock loading when S/4 must calculate stock value.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/c633ded541d44facae2a4938fd3c2e3c.html" target="_blank" rel="noopener">Receivables: open items are a posting design</a><p>OPEN_ITEM_AR is transactional staging content. Currency precision and target posting rules can create differences, so reconcile amounts by currency and do not treat FI migration as a row-count exercise.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/444fa56a65a84453bbf5e306d754a3b3.html" target="_blank" rel="noopener">Enterprise project: hierarchy plus CO prerequisites</a><p>The current object can include WBS and milestones. Cost centre and profit centre are mandatory prerequisites, showing why project migration belongs in the cross-domain dependency graph.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/56bc815302c447fd84ce683df838dafa.html" target="_blank" rel="noopener">Routing: migration can require post-load validation</a><p>The 2608 Routing object supports selected additional standard fields through the modeler. SAP also documents follow-on validation and cost simulation, so “loaded successfully” is not the end of the object run.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="foundation" data-reveal>
    <header>
      <h2>Foundation</h2>
      <p>These objects sit low in the dependency graph. Wrong numbering or missing organisational extensions will surface later as hundreds of “transaction” errors.</p>
    </header>
    <ul class="migration-guide__list">
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/16b8c81e2269493a8b8b44b3407de195.html" target="_blank" rel="noopener">Supplier / Business Partner</a><p>General, company-code and purchasing-organisation views. Decide number ranges, roles, addresses, tax data, bank data and partner cross-references before dependent purchasing documents.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Customer / Business Partner</a><p>General, company-code and sales-area views. In S/4HANA the Business Partner model is central, so customer migration is also a CVI and identity design topic.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/289644d401a844878ce84670517dfa98.html" target="_blank" rel="noopener">Product</a><p>Core product master plus relevant plant, sales, purchasing, valuation, UoM and storage data. If internal numbering is used, keep the legacy number because later objects can reuse the ID mapping.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/9c62e3f7092744d49021051301263e85.html" target="_blank" rel="noopener">Product — new organisational levels</a><p>Use when an existing product must be extended to new plants, valuation areas, distribution chains or storage locations. It is not a general update tool for existing organisational data.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">G/L account and financial masters</a><p>Chart/company-code financial master data required by postings. Confirm which masters are configuration, which are migration objects, and which must already exist.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Cost centre and profit centre</a><p>Controlling dimensions referenced by products, assets, projects, purchase account assignments and financial postings. Hierarchy and validity design matter.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Banks, exchange/reference data and dependent masters</a><p>Check the released object list and target configuration. Some reference data is loaded, some is configured, and some is already delivered by SAP.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="domain-master" data-reveal>
    <header>
      <h2>Sales and procurement masters</h2>
      <p>Pricing and sourcing failures often look like order-load defects but start in missing master relationships.</p>
    </header>
    <ul class="migration-guide__list">
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Pricing condition records</a><p>Where a released migration object exists, migrate the condition records needed for the new pricing design. Do not copy old condition technique blindly if greenfield pricing was redesigned.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Customer-product / sales master relationships</a><p>Customer-material information and other sales master relationships can be relevant to order creation. Confirm exact object availability and scope.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Purchasing info records</a><p>Supplier-product purchasing conditions and data. Sequence after supplier and product and before open purchasing documents that need the relationship.</p></li>
      <li><a href="https://help.sap.com/S4_OP_MO" target="_blank" rel="noopener">Source lists and source-of-supply data</a><p>Used where source determination must continue after go-live. Treat dates, plants, suppliers and product references as dependency-sensitive keys.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/3fb24f963798441da2867718ca6f711f.html" target="_blank" rel="noopener">Purchasing contracts</a><p>Open outline agreements can be part of day-one procurement. Restrictions exist for item categories and service scenarios, so inspect the object documentation.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Sales contracts</a><p>Continuing customer commitments can be loaded when supported. Decide whether old validity, release status and consumed quantities still make business sense in the new solution.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="production-master" data-reveal>
    <header>
      <h2>Production and engineering</h2>
      <p>A production order references a chain of master data. The exact chain depends on the process and target scope.</p>
    </header>
    <ul class="migration-guide__list">
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Bill of Material</a><p>Material components and structure used by production and engineering. Confirm change-number, alternative BOM and variant requirements.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Work centre / resource</a><p>Capacity and costing-relevant production resource. Cost centres and activity types may be prerequisites.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/56bc815302c447fd84ce683df838dafa.html" target="_blank" rel="noopener">Routing / recipe / task-list family</a><p>Operations, sequences, work centres and control data. For QM or maintenance task lists, use the object designed for that business purpose.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Production version</a><p>Links product, BOM and routing for production selection. It is often a gate before production-order migration.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Production supply area and planning masters</a><p>Supply and planning structures can be required by product and production execution. Check the activated manufacturing scope.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Characteristics, classes and classification</a><p>Shared foundation for configurable products, batches, equipment and other classified objects. Load reusable classification structures before assignments that reference them.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="quality-warehouse" data-reveal>
    <header>
      <h2>Quality, warehouse and asset operations</h2>
      <p>Even when the migration lead sits in SD/MM, warehouse, quality and maintenance data can block end-to-end execution on day one.</p>
    </header>
    <ul class="migration-guide__list">
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Inspection methods and characteristics</a><p>Quality master data used by plans and inspection processing. Sequence reusable methods and characteristics before plans that reference them.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/cbb6d3e190d84558b7b3ddb90495801c.html" target="_blank" rel="noopener">Inspection plans and quality master data</a><p>Confirm task-list type, product, plant and catalogue dependencies. Quality setup can also be part of product organisational data.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Warehouse product data</a><p>Warehouse-relevant product attributes can be part of product migration or extensions. Confirm warehouse-specific migration content for the selected EWM deployment and release.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Warehouse structures and stock-related data</a><p>Bins, fixed-bin assignments and warehouse stock require an EWM-specific cutover design. Do not assume Inventory Management stock and EWM stock are the same load.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Equipment and functional locations</a><p>Technical objects can carry classification, serialisation, location and maintenance relationships that need their own sequence.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/b97c17855d78480ead0cebb32c4a346f.html" target="_blank" rel="noopener">Maintenance plans, task lists and open maintenance orders</a><p>Operational maintenance continuity may require both master and open transaction data. Check prerequisites and status restrictions for each object.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/444fa56a65a84453bbf5e306d754a3b3.html" target="_blank" rel="noopener">Projects / WBS / enterprise project data</a><p>Projects often reference company code, plant, profit centre, cost centre and business partners. Separate project master structures from open financial and logistics commitments.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="open-business" data-reveal>
    <header>
      <h2>Open orders and other business documents</h2>
      <p>Open does not automatically mean migratable. Follow-on documents, partial delivery, partial invoice, approval status and document category can change the answer.</p>
    </header>
    <ul class="migration-guide__list">
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/da48c42d19e6484a90795feb509d2fc4.html" target="_blank" rel="noopener">Open sales orders</a><p>Typical object content includes header, item, partners, schedule lines, texts and conditions where supported. Public Cloud documentation explicitly limits the object by scenario; partially executed chains may need to be closed or redesigned.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Open sales contracts and other released sales documents</a><p>Use only where the target release provides a migration object and the remaining commitment can continue without recreating historical follow-on flow.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Open purchase orders</a><p>Only the remaining open business should move. Delivered or invoiced portions and unsupported item categories require a business rule: close, cancel, split, recreate or retain in legacy.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/bcac78c2e4454b0a8f1409a06e447b2f.html" target="_blank" rel="noopener">Open production orders</a><p>For Public Edition 2608, Created and Released source status are supported and migrated orders are created in target status Created. Reconcile reservations, components, quantities and execution state with the production cutover plan.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/846562085c054f16ae13d851557cc086.html" target="_blank" rel="noopener">Open maintenance orders</a><p>Move only work that must continue in S/4 and only with the supported predecessor masters and status model. The current Public Edition object supports internal numbering only.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="balances" data-reveal>
    <header>
      <h2>Balances, stock and finance</h2>
      <p>Quantities and values must tell the same story. A green technical log cannot approve financial cutover.</p>
    </header>
    <ul class="migration-guide__list">
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Material inventory balance</a><p>Initial stock by supported stock categories and special-stock cases. Product valuation data is a prerequisite when the system must calculate stock values.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/c633ded541d44facae2a4938fd3c2e3c.html" target="_blank" rel="noopener">Accounts Receivable open items</a><p>Customer open receivables at cutover. Reconcile count, currency, amount, due-date logic, tax and migration clearing accounts.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/3178ae18e33b49fa9fb440352a2cdcfa.html" target="_blank" rel="noopener">Accounts Payable open items</a><p>Supplier liabilities that remain open after go-live. Close as much noise as possible before extraction and define how partial payments, special G/L and local requirements are handled.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">G/L balances and open/line items</a><p>Load the financial opening position required by the target design. Historical account balances can be a separate supported requirement from historical operational documents.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Fixed asset master data</a><p>Asset identity, assignments and depreciation-related master data. Cost centres, profit centres and other account assignments must be ready.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/3c0dddd9424549fe9c46db30780c128c.html" target="_blank" rel="noopener">Fixed asset postings / legacy values</a><p>Coordinate with asset master migration and the Asset Accounting legacy-transfer date. Public Cloud documentation separates master data and posting/value steps for current objects.</p></li>
      <li><a href="https://help.sap.com/S4_CE_MO" target="_blank" rel="noopener">Bank and cash opening position</a><p>Decide what is a master, what is a balance and what stays as bank-statement history. The target opening balance must reconcile to the financial cutover model.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="not-migration" data-reveal>
    <header>
      <h2>Objects that need another route</h2>
    </header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/cutover/#history">Closed operational history</a><p>Old completed orders, deliveries, invoices and document flow usually belong to legacy retention, archive or analytics rather than operational initial load.</p></li>
      <li><a href="/labs/enterprise-context/migration/tooling/#integration-after-go-live">Recurring replication</a><p>If data must continue arriving after go-live, design an integration with monitoring and recovery. Do not keep a migration loader as a shadow production interface.</p></li>
      <li><a href="/labs/enterprise-context/migration/tooling/#custom">Mass updates of existing target records</a><p>Migration objects are not general-purpose mass-maintenance tools. Use released mass-maintenance apps, APIs or governed application functions when the business needs updates after initial migration.</p></li>
      <li><a href="/labs/enterprise-context/migration/domain-playbooks/#wave-0">Target configuration</a><p>Organisational and process configuration follows implementation and transport/configuration governance. A migration project can depend on it without being responsible for creating it.</p></li>
      <li><a href="/labs/enterprise-context/migration/tooling/#custom">Direct table writes</a><p>A table may look familiar from ECC while the S/4 business object, validations or persistence model has changed. Use supported business interfaces and migration content.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="object-readiness-card" data-reveal>
    <header>
      <h2>Object readiness card</h2>
      <p>This prevents the common problem where “Customer is ready” means something different to extraction, functional, test and business teams.</p>
    </header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/cutover/">Scope and owner</a><p>Business purpose, target release, migration approach, business owner, data owner, technical owner, record volume and cutover criticality.</p></li>
      <li><a href="/labs/enterprise-context/migration/tooling/#id-mapping">Keys and mapping</a><p>Source key, target key, internal/external numbering, value mappings, fixed values, code conversion and cross-reference storage.</p></li>
      <li><a href="/labs/enterprise-context/migration/domain-playbooks/">Dependencies</a><p>Configuration prerequisites, predecessor migration objects, required master relationships, ordering constraints and post-processing.</p></li>
      <li><a href="/labs/enterprise-context/migration/tooling/#custom">Extensions and gaps</a><p>Custom fields, modeler enhancement, unsupported source data, target API capability and the decision for each gap.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#reconciliation">Acceptance evidence</a><p>Record count, control totals, business samples, target reports, rejected-record threshold, financial tie-out and sign-off owner.</p></li>
    </ul>
  </section>

  <div class="research-canvas__support" data-reveal>
    {% include atlas/author-block.html %}
    {% include atlas/disclaimer.html %}
  </div>
</div>
