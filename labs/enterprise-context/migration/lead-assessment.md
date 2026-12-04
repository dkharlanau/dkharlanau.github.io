---
layout: default
title: "SAP S/4HANA Migration Lead Assessment — Architecture Drills"
description: "Lead-level S/4HANA migration drills on scope, tooling, API loading, cloud limits, cutover, reconciliation, numbering, history, and recovery."
permalink: /labs/enterprise-context/migration/lead-assessment/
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
  - assessment
  - architecture
career_impact: mapped
career_skills:
  - integration-deployment
  - delivery-release
  - lead-decision
lab_contents:
  - {id: answer-model, label: "How to structure an answer"}
  - {id: q1, label: "Why not migrate all ECC history?"}
  - {id: q2, label: "Staging tables or direct transfer?"}
  - {id: q3, label: "Can Public Cloud use IDoc?"}
  - {id: q4, label: "Would you use LSMW?"}
  - {id: q5, label: "How do you migrate a partially delivered sales order?"}
  - {id: q6, label: "What about a PO with GR or invoice history?"}
  - {id: q7, label: "How do you prove inventory migration?"}
  - {id: q8, label: "What if S/4 generates new internal numbers?"}
  - {id: q9, label: "A required field is missing from the migration object. What next?"}
  - {id: q10, label: "What custom solution is worth building?"}
  - {id: q11, label: "How do you design the final delta?"}
  - {id: q12, label: "How many mock migrations?"}
  - {id: q13, label: "How do you roll back failed production migration?"}
  - {id: q14, label: "What changes across Public, Private and on-premise?"}
  - {id: q15, label: "What evidence is required for go-live?"}
  - {id: q16, label: "Your first week as migration architect?"}
  - {id: q17, label: "The business wants the same document numbers. What do you do?"}
  - {id: q18, label: "100% successful records. Ready?"}
  - {id: q19, label: "Clean in legacy or transform during migration?"}
  - {id: q20, label: "Biggest migration architecture mistake?"}
  - {id: q21, label: "Why not use an API if it can create the object?"}
  - {id: q22, label: "An API POST times out. Retry?"}
  - {id: q23, label: "The API works but misses the cutover window. Add more threads?"}
  - {id: q24, label: "There is a Material Stock API. Can we load opening stock with it?"}
  - {id: challenge, label: "Questions for the programme"}
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/labs/">Labs</a></li><li><a href="/labs/enterprise-context/migration/">S/4HANA Migration</a></li><li aria-current="page">Lead Assessment</li></ol>
</nav>

<div class="research-canvas migration-guide">
  <header class="research-canvas__hero lab-intro" data-reveal>
    <div class="research-canvas__hero-copy">

      <h1>SAP migration assessment questions</h1>
      <p>A strong Lead answer starts with business state, supported target capability, dependencies, evidence and recovery. Tool names come after scope and control.</p>
      <a class="research-canvas__button" href="#answer-model">Use the answer model <span class="material-symbols-outlined" aria-hidden="true">arrow_downward</span></a>
    </div>
    <details class="research-canvas__signal lab-reference"><summary>Lead answer</summary>
      <div class="research-canvas__signal-line"><strong>State</strong><small>What must exist on day one</small></div>
      <div class="research-canvas__signal-line"><strong>Path</strong><small>How it gets there safely</small></div>
      <div class="research-canvas__signal-line"><strong>Proof</strong><small>How correctness is proved</small></div>
      <em>Then discuss trade-offs and recovery.</em>
    </details>
  </header>

  {% include lab-contents.html %}

  <section class="research-canvas__inventory" id="answer-model" data-reveal>
    <header><h2>How to structure an answer</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Define the business state</strong><p>Configuration, master data, eligible open business, stock/balance, history or recurring integration?</p></li>
      <li><strong>Confirm the target contract</strong><p>Exact release, deployment model, migration object, prerequisite, restriction and supported interface.</p></li>
      <li><strong>Place it in the dependency graph</strong><p>What must exist first and which business or financial controls depend on it?</p></li>
      <li><strong>Choose the path</strong><p>Migration Cockpit staging or direct transfer, or a justified released interface or custom extension.</p></li>
      <li><strong>Define proof and recovery</strong><p>Counts, values, process tests, financial tie-out, runtime, retry, stop condition and owner.</p></li>
    </ul>
  </section>

  <section class="research-canvas__boundary" data-reveal>
    <span class="material-symbols-outlined" aria-hidden="true">psychology_alt</span>
    <p><strong>Assessment rule:</strong> do not choose a tool before you know the object, source, target deployment and whether the flow is one-time or recurring.</p>
    <p><strong>Challenge rule:</strong> when someone says “migrate everything”, ask which day-one operation, audit rule or reporting need requires each data class inside S/4.</p>
  </section>

  <section class="research-canvas__inventory" id="q1" data-reveal><header><h2>Why not migrate all ECC history?</h2></header><ul class="migration-guide__list">
      <li><strong>Operational migration and historical retention solve different problems.</strong><p>Move the master data, eligible open transactions, stock and balances needed to operate S/4. Closed history usually stays in a governed legacy, archive or data platform. Copying it increases mapping and test risk and carries old process design into greenfield.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q2" data-reveal><header><h2>Staging tables or direct transfer?</h2></header><ul class="migration-guide__list">
      <li><strong>Staging is the neutral boundary; direct transfer is the shortcut for a supported SAP source.</strong><p>Use staging for external, mixed or strongly transformed data. Use direct transfer when the SAP source scenario and object are supported. Both still require scope, mappings, prerequisites, simulation and reconciliation.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q3" data-reveal><header><h2>Can Public Cloud use IDoc?</h2></header><ul class="migration-guide__list">
      <li><strong>Only where SAP releases the exact communication scenario or interface.</strong><p>Do not claim IDoc is globally unavailable, and do not assume classic ALE freedom. For initial migration, prefer the released migration object. For recurring integration, use the released interface that fits.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q4" data-reveal><header><h2>Would you use LSMW?</h2></header><ul class="migration-guide__list">
      <li><strong>Not as the S/4 migration architecture.</strong><p>Old LSMW objects can call ECC-era interfaces that no longer represent the correct S/4 business object. Start with Migration Cockpit and the supported target interface; use custom migration content only for a proven gap.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q5" data-reveal><header><h2>How do you migrate a partially delivered sales order?</h2></header><ul class="migration-guide__list">
      <li><strong>First identify the exact migration object and approach.</strong><p>Open-document rules are not universal. If the selected object cannot carry the executed document flow, keep deliveries and billing as history and recreate only the remaining customer commitment under an approved rule. Reconcile remaining quantity and value, then test delivery and billing in S/4.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q6" data-reveal><header><h2>What about a PO with GR or invoice history?</h2></header><ul class="migration-guide__list">
      <li><strong>Separate the remaining commitment from the executed procurement and finance history.</strong><p>Check the exact PO migration object and approach. If the old GR or invoice chain cannot move, retain it as history, recreate only the required target commitment, and reconcile remaining quantity, value, GR/IR and open financial items with Finance.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q7" data-reveal><header><h2>How do you prove inventory migration?</h2></header><ul class="migration-guide__list">
      <li><strong>Reconcile quantity, stock status, valuation and G/L together.</strong><p>Compare product, plant, storage location, batch, special stock, stock type and valuation dimensions. Then test real use: ATP, goods issue or receipt, transfers and production staging.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q8" data-reveal><header><h2>What if S/4 generates new internal numbers?</h2></header><ul class="migration-guide__list">
      <li><strong>Legacy identity becomes part of the migration contract.</strong><p>Keep source system + source key as a governed cross-reference and use the legacy key consistently in dependent migration data where SAP ID mapping supports it.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q9" data-reveal><header><h2>A required field is missing from the migration object. What next?</h2></header><ul class="migration-guide__list">
      <li><strong>Prove the gap before building around it.</strong><p>Check release, object notes, custom-field support and modeler release status. Then compare a supported enhancement, business API or interface, controlled post-load path or redesign. Never write directly to application tables.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q10" data-reveal><header><h2>What custom solution is worth building?</h2></header><ul class="migration-guide__list">
      <li><strong>A migration engineering layer, not a second ERP loader framework.</strong><p>Version mappings, staging metadata, transformations, validation rules, reconciliation queries and runbooks in Git. Let CI reject schema, mandatory-field, duplicate, mapping and referential defects before SAP load.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q11" data-reveal><header><h2>How do you design the final delta?</h2></header><ul class="migration-guide__list">
      <li><strong>Per object, with an explicit watermark and retry rule.</strong><p>Define change detection, create, update and delete meaning, accepted cut-off and duplicate control. Do not advance the watermark until the batch is accepted. Stock and Finance need especially tight freezes.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q12" data-reveal><header><h2>How many mock migrations?</h2></header><ul class="migration-guide__list">
      <li><strong>Enough to prove stable production-like execution; not a fixed number.</strong><p>Expect object prototypes, integrated runs, production-volume rehearsal and full cutover rehearsal. Exit when mappings are stable, critical defects are closed, runtime has contingency, reconciliation passes and recovery is tested.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q13" data-reveal><header><h2>How do you roll back failed production migration?</h2></header><ul class="migration-guide__list">
      <li><strong>Do not promise universal delete-and-reload.</strong><p>Define the recovery point before cutover. Before business release, abort and keep legacy authoritative or restore or rebuild where supported. After target postings start, recovery becomes object-specific correction or reversal.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q14" data-reveal><header><h2>What changes across Public, Private and on-premise?</h2></header><ul class="migration-guide__list">
      <li><strong>The business problem is similar; technical freedom is not.</strong><p>Public Cloud pushes harder toward released migration objects and communication scenarios with limited modeler extensions. Private and on-premise provide broader LTMOM and system control. More freedom helps gaps but also makes unsupported loaders easier to build.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q15" data-reveal><header><h2>What evidence is required for go-live?</h2></header><ul class="migration-guide__list">
      <li><strong>Technical completion, business reconciliation, financial tie-out, executable processes and known residual risk.</strong><p>Use key-set and count controls, quantities and values, subledger and inventory-to-G/L checks, critical process smoke tests, interface readiness, measured runtime, defect list and named decision owner.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q16" data-reveal><header><h2>Your first week as migration architect?</h2></header><ul class="migration-guide__list">
      <li><strong>Establish scope and control before selecting tools.</strong><p>Map source systems and owners; classify configuration, masters, open business, stock and balances, history and integrations; confirm target release and object coverage; build the dependency graph; identify risky volume; define reconciliation; prototype one cross-domain slice.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q17" data-reveal><header><h2>The business wants the same document numbers. What do you do?</h2></header><ul class="migration-guide__list">
      <li><strong>Ask why the number itself matters.</strong><p>Lookup or audit may be solved with a legacy key or cross-reference. If legal or integration requirements need the exact number, confirm external numbering and range coexistence for that target object. Number preservation is a design decision.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q18" data-reveal><header><h2>100% successful records. Ready?</h2></header><ul class="migration-guide__list">
      <li><strong>No. That proves processing, not correctness.</strong><p>You still need source-to-target scope reconciliation, quantities and values, references, financial tie-out and end-to-end process tests. A valid order can still contain wrong customer mapping, price or delivery data.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q19" data-reveal><header><h2>Clean in legacy or transform during migration?</h2></header><ul class="migration-guide__list">
      <li><strong>Fix source defects that affect ongoing legacy operation; transform rules caused by target redesign.</strong><p>Duplicate suppliers or invalid tax data may deserve source correction. Mapping old plants to a new target structure is migration transformation. Keep remediation and conversion logically separate.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q20" data-reveal><header><h2>Biggest migration architecture mistake?</h2></header><ul class="migration-guide__list">
      <li><strong>Treating migration as file loading instead of business-state transition.</strong><p>That hides scope, dependencies, accounting, history, integrations, ownership and recovery until cutover. Every object needs a day-one business need, supported target contract, predecessor graph and acceptance proof.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q21" data-reveal><header><h2>Why not use an API if it can create the object?</h2></header><ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/api-led-migration/#decision">Create capability is only one gate.</a><p>If a released Migration Cockpit object fits the initial state, it normally gives a migration-specific path with mapping, simulation and processing controls. Use an API when there is a proved gap or when the same governed flow must survive go-live. Then prove semantics, recovery, volume and reconciliation.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q22" data-reveal><header><h2>An API POST times out. Retry?</h2></header><ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/api-led-migration/#recovery">Not until the target outcome is known.</a><p>The request may have been accepted even when the client missed the response. Put it in an uncertain state, query by target or business identity where possible, then decide retry, reconcile or manual resolution. Blind retry can create a duplicate.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q23" data-reveal><header><h2>The API works but misses the cutover window. Add more threads?</h2></header><ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/api-led-migration/#performance">Only if measured receiver capacity still improves safely.</a><p>Find safe concurrency with production-like data. If errors, throttling or receiver pressure rise, more threads make recovery worse. Change the architecture: reduce scope, move baseline earlier, use Migration Cockpit where it fits, or change the cutover sequence.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="q24" data-reveal><header><h2>There is a Material Stock API. Can we load opening stock with it?</h2></header><ul class="migration-guide__list">
      <li><a href="/labs/enterprise-context/migration/api-led-migration/#stock">Do not infer write capability from an object name.</a><p>The current Material Stock API is read-only. A Material Document API can post movements, but using posting APIs for opening stock is a different design with movement, valuation and accounting effects. Check the released stock migration object first and reconcile inventory to G/L.</p></li>
    </ul></section>

  <section class="research-canvas__inventory" id="challenge" data-reveal>
    <header><h2>Questions for the programme</h2></header>
    <ul class="migration-guide__list">
      <li><strong>Why must this data be operational in S/4 on day one?</strong><p>If the answer is only “we always migrate it”, reopen scope.</p></li>
      <li><strong>What source closing number proves it?</strong><p>No source control total means final reconciliation becomes subjective.</p></li>
      <li><strong>What happens if this object is 10% late?</strong><p>Expose the real critical path and blocked dependencies.</p></li>
      <li><strong>Where is the last safe stop point?</strong><p>Recovery must be a planned decision before data is posted.</p></li>
      <li><strong>Who signs the business number?</strong><p>The migration team produces evidence; a named business or finance owner accepts it.</p></li>
    </ul>
  </section>

  <div class="research-canvas__support" data-reveal>
    {% include atlas/author-block.html %}
    {% include atlas/disclaimer.html %}
  </div>
</div>