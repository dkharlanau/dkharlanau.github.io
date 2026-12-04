---
layout: default
title: "SAP S/4HANA API-Led Migration — Design, Restart and Cutover"
description: "API-led S/4HANA migration problem solving: when APIs fit, plus sequencing, restart safety, throughput, delta, reconciliation and cloud boundaries."
permalink: /labs/enterprise-context/migration/api-led-migration/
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
  - api
  - odata
  - integration
  - cutover
career_impact: mapped
career_skills:
  - integration-patterns
  - integration-recovery
  - delivery-release
lab_contents:
  - {id: decision, label: "Decision tree"}
  - {id: architecture, label: "Reference architecture"}
  - {id: contract, label: "API contract review"}
  - {id: examples, label: "Current API examples"}
  - {id: stock, label: "Inventory boundary"}
  - {id: dependency, label: "Dependency graph"}
  - {id: execution-ledger, label: "Run control"}
  - {id: recovery, label: "Retry and idempotency"}
  - {id: performance, label: "Performance proof"}
  - {id: delta, label: "Delta strategy"}
  - {id: reconciliation, label: "Acceptance evidence"}
  - {id: public-cloud, label: "Public Cloud"}
  - {id: survives-go-live, label: "After go-live"}
  - {id: assessment, label: "Lead assessment"}
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/labs/">Labs</a></li><li><a href="/labs/enterprise-context/">SAP Enterprise</a></li><li><a href="/labs/enterprise-context/migration/">S/4HANA Migration</a></li><li aria-current="page">API-Led Migration</li></ol>
</nav>

<div class="research-canvas migration-guide">
  <header class="research-canvas__hero lab-intro" data-reveal>
    <div class="research-canvas__hero-copy">

      <h1>When to use APIs for SAP migration</h1>
      <p>Use an API load when the released business interface fits the required target state, the volume fits the cutover window, and restart can be proved without duplicates. If Migration Cockpit already covers the initial-load object, it usually stays the simpler migration path.</p>
      <a class="research-canvas__button" href="#decision">Decide the path <span class="material-symbols-outlined" aria-hidden="true">arrow_downward</span></a>
    </div>
    <details class="research-canvas__signal lab-reference"><summary>API load gate</summary>
      <div class="research-canvas__signal-line"><strong>Semantics</strong><small>Can the API create the required state?</small></div>
      <div class="research-canvas__signal-line"><strong>Recovery</strong><small>Can the run restart safely?</small></div>
      <div class="research-canvas__signal-line"><strong>Window</strong><small>Can measured throughput fit cutover?</small></div>
      <em>Released interface first. Measured evidence before production.</em>
    </details>
  </header>

  {% include lab-contents.html %}

  <section class="research-canvas__boundary" data-reveal>
    <span class="material-symbols-outlined" aria-hidden="true">rule</span>
    <p><strong>Default:</strong> if SAP provides a migration object that fits the initial state, use Migration Cockpit unless there is a clear reason not to. It already gives migration-specific mapping, simulation, object processing and migration control.</p>
    <p><strong>Use an API deliberately.</strong> An API normally executes the productive business object. Depending on the object and operation, normal checks, derivations, pricing, workflow, accounting or other process behaviour can be triggered. Prove the actual side effects in the target release.</p>
    <p><strong>Never use direct table writes as a performance shortcut.</strong> More technical access in Private Cloud or on-premise does not remove the business-object boundary.</p>
  </section>

  <section class="research-canvas__inventory" id="decision" data-reveal>
    <header><h2>Decision tree</h2></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/tooling/#staging">Migration object fits the initial state</a><p>Prefer Migration Cockpit. External sources can still be cleansed and transformed outside S/4 and loaded through SAP-defined staging tables.</p></li>
      <li><a href="#survives-go-live">The same flow must continue after go-live</a><p>A released API becomes more attractive because migration engineering can evolve into a governed production integration instead of being thrown away.</p></li>
      <li><a href="#contract">No suitable migration object</a><p>Prove the gap, then test whether a released API can represent the complete required business state. “There is a POST method” is not enough.</p></li>
      <li><a href="#examples">Open transaction must be recreated</a><p>Use an API only when creating a normal target document is the intended business result. Do not assume that legacy status, document flow or partial processing can be reconstructed.</p></li>
      <li><a href="#stock">Initial stock or financial opening</a><p>Prefer migration content designed for opening state. Posting APIs can create valid postings, but they also create accounting and operational consequences that must be designed and reconciled.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#history">Closed historical documents</a><p>Do not recreate history through transactional APIs by default. Keep history in the agreed legacy, archive or data platform unless a supported target requirement justifies migration.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="architecture" data-reveal>
    <header><h2>Reference architecture</h2><p>The loader should be restartable without asking the target system to remember your migration run.</p></header>
    <ul class="migration-guide__list">
      <li><strong>Source snapshot</strong><p>Freeze or timestamp the selected source population. Store source keys, extraction timestamp and control totals.</p></li>
      <li><strong>Canonical migration layer</strong><p>Cleanse, map, split, merge and enrich data before it reaches the API adapter. Keep transformations versioned.</p></li>
      <li><a href="#dependency">Dependency queue</a><p>Release a record only when required target keys and prerequisite objects exist.</p></li>
      <li><a href="#execution-ledger">API adapter + execution ledger</a><p>Record request identity, source key, target key, attempt, response class, timestamp and final state.</p></li>
      <li><a href="#reconciliation">Independent reconciliation</a><p>Compare the target business state with source control totals and accepted business rules. API 2xx is transport evidence, not migration acceptance.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="contract" data-reveal>
    <header><h2>API contract review</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Create semantics</strong><p>Which header, item and child entities can be created together? Which fields are derived by S/4? Which fields cannot be set at creation time?</p></li>
      <li><strong>Update semantics</strong><p>Can the fields required for delta loads be changed? Is the update deep or entity-by-entity? Does the API require ETags or another concurrency control?</p></li>
      <li><strong>Numbering and external identity</strong><p>Can the legacy key be supplied, or is the target key generated? Never design dependent loads before this is known.</p></li>
      <li><strong>Side effects</strong><p>Check pricing, ATP, credit, workflow, output, tax, accounting, change documents and other logic relevant to the chosen business operation.</p></li>
      <li><a href="#performance">Batch and throughput rules</a><p>Check batch support, changeset restrictions, payload size, parallelism and practical receiver capacity. Test with realistic business validation enabled.</p></li>
      <li><a href="#recovery">Error and reversal model</a><p>Know what a partial success looks like, what can be retried, and how an accepted but wrong object is corrected or reversed.</p></li>
      <li><a href="#public-cloud">Security and communication setup</a><p>Confirm the released communication scenario, arrangement, authentication method and authorisations for the exact API and deployment model.</p></li>
      <li><strong>Custom fields</strong><p>Confirm whether required custom fields are exposed and writable. Availability differs by API, entity and extension model.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="examples" data-reveal>
    <header><h2>Current API examples</h2><p>Examples below use current SAP S/4HANA Cloud Public Edition 2608 documentation. Re-check the target release before design freeze.</p></header>
    <ul class="migration-guide__list">
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/3c916ef10fc240c9afc594b346ffaf77/85043858ea0f9244e10000000a4450e5.html" target="_blank" rel="noopener">Business Partner — API_BUSINESS_PARTNER</a><p>The OData API supports create, read, update and delete operations for Business Partner, Customer and Supplier data. SAP documents deep POST and batch processing. Treat BP role and organisational dependencies as part of the load contract.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/3c916ef10fc240c9afc594b346ffaf77/3a1c6785160b4a818bf125933891c008.html" target="_blank" rel="noopener">Product — OData V4, Version 2</a><p>SAP documents Product Version 2 as a synchronous CRUD API. The current service supports external number ranges only, so numbering design must be checked before dependent loads.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/3c916ef10fc240c9afc594b346ffaf77/ccf66cce781c4a9a988d2553da64ffa5.html" target="_blank" rel="noopener">Product Master — API_PRODUCT_SRV</a><p>The older A2X API still supports CRUD and batch. Current SAP guidance recommends Product Version 2 for most entities and keeps API_PRODUCT_SRV mainly for the documented text entities. Do not design a new loader from an old API name alone.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/03c04db2a7434731b7fe21dca77440da/17f4a94ed364458ba96b399d43fd1779.html" target="_blank" rel="noopener">Sales Order — API_SALES_ORDER_SRV</a><p>The OData V2 API can create and change sales orders. SAP documents only one sales order per change set of a batch request, so the API contract directly affects throughput design.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/03c04db2a7434731b7fe21dca77440da/c09676370b0146ba976081e3da23a692.html" target="_blank" rel="noopener">Sales Order concurrency</a><p>SAP documents ETag handling for relevant Sales Order operations. A migration delta process must respect current target state instead of overwriting concurrent changes.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/46dcde53d7964b768dcf75f97f4e3db9.html" target="_blank" rel="noopener">Purchase Order — API_PURCHASEORDER_PROCESS_SRV</a><p>The current OData API supports reading, creating and changing purchase-order data. Validate item category, schedule line, account assignment and process-side-effect requirements before using it as an open-PO loader.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="stock" data-reveal>
    <header><h2>Inventory boundary</h2></header>
    <ul class="migration-guide__list">
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/f68f51a4dc2e46779877a10a301d9138.html" target="_blank" rel="noopener">Material Stock API is read-only</a><p>The current Material Stock API retrieves stock; create, update and delete operations are not supported. Do not infer a stock-load capability from the existence of a stock API.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/8bb0d08295044ee3af444b4f2a6e4457.html" target="_blank" rel="noopener">Material Document API posts movements</a><p>API_MATERIAL_DOCUMENT_SRV can create material documents. Using it for opening stock is a posting design, not a neutral copy operation. Movement type, valuation, batch or serial data and accounting reconciliation must be explicit.</p></li>
      <li><a href="/labs/enterprise-context/migration/object-catalog/#balances">Prefer the released stock migration object when it fits</a><p>Migration content is designed for initial state and should be checked before engineering a posting-based alternative.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="dependency" data-reveal>
    <header><h2>Dependency graph</h2></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/domain-playbooks/#wave-1">Identity and shared foundations</a><p>Business Partners, finance masters and shared references establish keys used by later objects.</p></li>
      <li><a href="/labs/enterprise-context/migration/domain-playbooks/#wave-2">Operational master data</a><p>Products and their organisational views, purchasing relationships, production, quality and warehouse masters.</p></li>
      <li><a href="/labs/enterprise-context/migration/domain-playbooks/#wave-3">Open commercial and operational documents</a><p>Release API jobs only after customer, supplier, product, organisation, pricing and account-assignment prerequisites exist.</p></li>
      <li><a href="/labs/enterprise-context/migration/domain-playbooks/#wave-4">Stock and opening positions</a><p>Load and reconcile inventory and financial opening under the agreed cutover sequence. Do not let a fast API stream bypass the financial dependency plan.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="execution-ledger" data-reveal>
    <header><h2>Run control</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Stable request identity</strong><p>Use source system + object + source key + migration wave + mapping version as a stable identity. Do not use only a timestamp or row number.</p></li>
      <li><strong>Source-to-target key map</strong><p>Store the target key returned by S/4 immediately after successful creation. Dependent records must consume this governed cross-reference.</p></li>
      <li><strong>Explicit run states</strong><p>Prepared → ready → sent → accepted → reconciled. Keep rejected, retryable, uncertain and manually resolved as separate states.</p></li>
      <li><a href="#recovery">Keep response evidence</a><p>Store HTTP status, SAP message, returned key, correlation ID and attempt number without storing credentials or unnecessary sensitive payloads.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="recovery" data-reveal>
    <header><h2>Retry and idempotency</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Business or payload error</strong><p>Fix data or mapping first. Blind retry normally repeats the same failure.</p></li>
      <li><strong>Capacity or temporary technical error</strong><p>Use controlled backoff and bounded retry where the API and platform semantics allow it. Reduce concurrency before increasing retry pressure.</p></li>
      <li><strong>Unknown outcome after timeout</strong><p>Treat this as a separate state. Query by target key or another reliable business identifier before retrying a create request.</p></li>
      <li><strong>Do not assume a universal idempotency key</strong><p>Many business APIs do not give migration-level exactly-once semantics. Prevent duplicates with receiver capabilities where available plus your own request ledger and source-key checks.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="performance" data-reveal>
    <header><h2>Performance proof</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Define the population</strong><p>Count business objects, child entities and expected API calls. One source row is rarely one target request.</p></li>
      <li><strong>Measure p50 and p95 runtime</strong><p>Test realistic master data, validation, pricing and accounting. Empty test objects give false confidence.</p></li>
      <li><strong>Find safe concurrency</strong><p>Increase parallelism until throughput stops improving or errors and receiver pressure rise. Use that measured level, not the maximum thread count of the loader.</p></li>
      <li><strong>Include retries and reconciliation</strong><p>The cutover window is not only API execution. Reserve time for rejected records, uncertain outcomes, reconciliation and approved repair.</p></li>
      <li><strong>Keep a fallback path</strong><p>If the API cannot meet the proven window, change the migration design before go-live: reduce scope, move baseline earlier, use a migration object, or change the cutover sequence.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="delta" data-reveal>
    <header><h2>Delta strategy</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Take a controlled baseline</strong><p>Record extraction timestamp and population rules. Baseline counts and sums become reconciliation evidence.</p></li>
      <li><strong>Capture post-baseline changes</strong><p>Use source timestamps, change pointers, CDC or another trusted source mechanism. The exact mechanism belongs to the source architecture, not the S/4 API.</p></li>
      <li><a href="#contract">Classify delta operations</a><p>Create-new, update-existing and delete or cancel are different operations. Confirm that the target API supports the required change semantics.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#delta">Close the delta before release</a><p>Freeze or control source changes, drain the delta queue, reconcile, then release business processing according to the cutover runbook.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="reconciliation" data-reveal>
    <header><h2>Acceptance evidence</h2></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/cutover/#reconciliation">Population control</a><p>Selected, excluded, sent, accepted, rejected and reconciled counts must add up by object and wave.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#reconciliation">Identity control</a><p>Every accepted source key has the expected target key and every dependent reference resolves.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#reconciliation">Business totals</a><p>Use quantities, values, currencies, dates, open quantities, stock types and other domain controls that can detect a valid-looking but wrong target state.</p></li>
      <li><a href="/labs/enterprise-context/migration/cutover/#go-no-go">Process proof</a><p>Run representative sales, procurement, production, warehouse and finance scenarios against migrated data before go/no-go.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="public-cloud" data-reveal>
    <header><h2>Public Cloud</h2></header>
    <ul class="migration-guide__list">
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/03c04db2a7434731b7fe21dca77440da/ddb476591113422c98116a80d108e2cc.html" target="_blank" rel="noopener">Check the communication scenario</a><p>SAP documents that APIs normally belong to predefined communication scenarios. The arrangement enables the actual connection and services for the tenant.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/3c916ef10fc240c9afc594b346ffaf77/f7399c7374d3475a96a56a0856b5f3ee.html" target="_blank" rel="noopener">Business Partner example</a><p>Business Partner integration is documented under SAP_COM_0008 and can use OData, SOAP and replication patterns. Choose the interface pattern from the business requirement, not only from the object name.</p></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_BEST_PRACTICES/7c85a9907ecf4b039f4cf574cc299d93/5d55fc2d126844039fc4084ef3e945c9.html" target="_blank" rel="noopener">Availability depends on scope and released interface</a><p>Use the Public Interfaces view and SAP Business Accelerator Hub to confirm that the exact create or change operation is released for the target business scope.</p></li>
      <li><a href="/labs/enterprise-context/migration/tooling/#cloud-integration">Integration Suite does not bypass the boundary</a><p>Middleware can transform, route and buffer. The receiver still has to be a released S/4 interface for the required operation.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="survives-go-live" data-reveal>
    <header><h2>After go-live</h2></header>
    <ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/cutover/#decommission">One-time migration loader</a><p>Disable technical users, routes, staging data and schedules after the agreed support window. Preserve audit evidence and source-to-target mappings.</p></li>
      <li><a href="/labs/enterprise-context/integration-operations/">Recurring integration</a><p>Move it into production ownership with monitoring, SLA, retry policy, change control, security review and support runbooks.</p></li>
    </ul>
  </section>

  <section class="research-canvas__inventory" id="assessment" data-reveal>
    <header><h2>Lead assessment</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Start from target business state</strong><p>What must exist on day one, and what lifecycle status must it have?</p></li>
      <li><a href="#decision">Check Migration Cockpit first</a><p>If a released migration object fits, explain why a custom or API route is still justified.</p></li>
      <li><a href="#contract">Prove API semantics</a><p>Create and update support, numbering, side effects, custom fields, batch limits and security must fit the requirement.</p></li>
      <li><a href="#recovery">Design failure first</a><p>Show how you prevent duplicates, classify uncertain outcomes and restart from the ledger.</p></li>
      <li><a href="#performance">Measure the window</a><p>Do not promise throughput from theory. Use mock data, safe concurrency and end-to-end runtime evidence.</p></li>
      <li><a href="#reconciliation">Finish with reconciliation</a><p>The migration is complete when the business state is proved and accepted, not when the last API request returns success.</p></li>
    </ul>
  </section>

  <div class="research-canvas__support" data-reveal>
    {% include atlas/author-block.html %}
    {% include atlas/disclaimer.html %}
  </div>
</div>