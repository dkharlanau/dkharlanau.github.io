---
layout: default
title: "Migration reconciliation: prove the load before cutover"
description: "Design migration reconciliation from real ERP requirements, compare control approaches, and run a synthetic evidence gate before business acceptance."
permalink: /labs/solution-architecture-bytes/migration-reconciliation/
case_id: SAB-006
case_revision: 1
solution_scope:
  product: ERP migration reconciliation with SAP S/4HANA Cloud Public Edition references
  release: Public Edition 2608 documentation; local comparison engine pinned separately in the article.
  boundary: The experiment covers a synthetic customer-and-sales-area extract, not SAP loading or business acceptance.
solution_evidence:
  sources: Two public ERP RFPs, indexed SAP documentation and the inspected comparison runtime.
  local_check: Three synthetic comparison scenarios and 20 wrapper tests recorded in the article.
  target_system: No SAP extraction, loading, process execution or business sign-off tested.
case_next_check: Can approved extracts prove key coverage, mapping and cutoff before a process owner accepts the loaded object?
case_history:
- revision: 1
  date: '2026-12-12'
  change_type: baseline
  summary: Recorded the migration evidence and acceptance-boundary study.
  reason: Keep later loading or business-acceptance evidence separate from the local comparison proof.
  source_commit: a716bb5e5cebf7967a4293ea4fbc58ae6a7bf183
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-12
last_reviewed: 2026-12-11
review_method: "Agent source and independent editorial review of public RFPs, indexed SAP documentation and three locally executed synthetic RAC scenarios; 20 wrapper tests passed, no SAP tenant or business acceptance tested."
search_intent: "How to prove SAP migration completeness and business correctness before cutover"
career_impact: mapped
career_skills: [logistics-mdg, integration-recovery, lead-decision]
tags: [sap-s4hana, migration, reconciliation, data-quality, cutover]
hide_global_cta: true
structured_data:
  type: TechArticle
primary_topic: "sap-integration"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--migration-reconciliation.json"
semantic_links:
  - type: parent_context
    title: "Solution Architecture Bytes"
    url: "/labs/solution-architecture-bytes/"
  - type: related_topic
    title: "Enterprise solution patterns"
    url: "/labs/solution-architecture-bytes/patterns/"
  - type: prerequisite
    title: "SAP Data Migration and Controlled Bulk Loading"
    url: "/labs/enterprise-context/integrations/data-migration/"
  - type: related_topic
    title: "Solution design navigator"
    url: "/labs/solution-architecture-bytes/solution-navigator/"
# ai-discovery-managed:start
primary_topic: "sap-integration"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--migration-reconciliation.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "same_domain"
    title: "EAM and ERP receiving: one delivery, two accountable records"
    url: "/labs/solution-architecture-bytes/maintenance-parts-receipt/"
  - type: "integrates_with"
    title: "SAP Data Migration and Controlled Bulk Loading"
    url: "/labs/enterprise-context/integrations/data-migration/"
  - type: "integrates_with"
    title: "Replicating SAP master data with DRF"
    url: "/labs/enterprise-context/integrations/drf/"
  - type: "same_domain"
    title: "Selective BP replication: send only the customer block change"
    url: "/labs/solution-architecture-bytes/selective-bp-replication/"
  - type: "parent_context"
    title: "Solution Architecture Bytes — SAP S/4HANA design studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "same_domain"
    title: "Experience platforms in an SAP landscape"
    url: "/labs/enterprise-context/experience-platforms/"
source_links:
  - title: "Reconciliation as Code"
    url: "https://github.com/dkharlanau/reconciliation-as-code/tree/94d1d095a3072edb758214a32467a85d03bafcbd"
  - title: "Reconciliation Wrapper Tests"
    url: "https://github.com/dkharlanau/dkharlanau.github.io/blob/1b7f9ef80217057943e3fe8afac044b45e8eb076/tests/test_solution_reconciliation.py"
  - title: "DRJTBC C-798A ERP Request for Proposals"
    url: "https://www.drjtbc.org/wp-content/uploads/DRJTBC_C-798A_ERP_RFP.pdf"
  - title: "TCAT RFP 2026-08 Addendum No. 2"
    url: "https://tcatbus.com/wp-content/uploads/TCAT_RFP_2026-08_Addendum_No_2.pdf"
  - title: "Migrate Your Data: Migration Cockpit"
    url: "https://help.sap.com/docs/PRODUCT_ID/d5699934e7004d048c4801b552f3b013/121b34742a904d10bca907bbf2fd5617.html"
  - title: "SAP S/4HANA Cloud Data Migration Process"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/b3fd91a776ea496fa79368613228fa8b.html"
  - title: "Migration and Modernization Assistants for SAP Customer Transformations"
    url: "https://news.sap.com/2026/10/migration-and-modernization-assistants-sap-customer-cloud-erp-transformations/"
# ai-discovery-managed:end
---
# The load is green. Can the business use the data?

The migration job has finished. Both files contain the same number of rows. Someone asks whether we can close the defect and move on. I would first ask a less comfortable question: are these the right records, in the right organizational scope, with the right business meaning?

A missing customer and an unexpected customer can cancel each other out in a row count. A correct general record can still have the wrong sales-area data. A comparison can be perfectly repeatable while using yesterday's source and today's target. The design must make those differences visible before anyone treats the result as acceptance.

This study turns that problem into a reusable solution: define the comparison contract, choose the control approach, produce exceptions, and establish who may accept the result. It includes a small experiment using my existing **Reconciliation as Code** project. All test records are synthetic. The experiment is independent of SAP and does not establish readiness for a real cutover.

## A requirement buyers actually put in writing

**DRJTBC, 16 October 2026.** Its ERP RFP requires a repeatable process for historical imports, reconciliation and recovery instructions. All history must ultimately reside in the new system. The vendor supplies the tools and control evidence; the customer owns business decisions and final acceptance. This is a buyer requirement, not evidence that SAP was selected or a migration succeeded. [E1](#e1)

**TCAT, 16 November 2026.** Its addendum requires migration evidence and written acceptance. It permits an approved archive for suitable closed-period records, with secure access, relationships and exportability. However, Data Migration Question 12 separately requires historical financial statements in the new ERP. An archive-only proposal cannot silently override that requirement. [E2](#e2)

These are two different design constraints. We need to clarify whether “in the new system” means operational documents, historical reporting structures, or another accepted representation. We must not assume that recreating every old transaction chain is either necessary or supported.

## Separate the four acceptance boundaries

{% capture acceptance_boundaries %}
| Boundary | Evidence we need | Accountable owner |
|---|---|---|
| The loader completed | Accepted and rejected objects, error details, restart outcome | Migration delivery lead |
| The agreed data survived | Keys, mappings, scope, values, relationships and control totals | Data owner with migration team |
| The business can operate | Representative order, receipt, invoice, reporting or other agreed process tests | Process owner |
| The release is accepted | Approved criteria, explained exceptions, required signatures and recovery decision | Named business release authority |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Four migration acceptance boundaries">
{{ acceptance_boundaries | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

Passing one boundary does not automatically pass the next. For example, correct customer values do not prove that the customer can be used in the intended sales process. Configuration, roles, related records and integration state can still prevent it.

**Scope of this case:** one synthetic customer-and-sales-area extract, one mapped status field, a declared comparison cutoff, and a repeatable report. Financial balances, document history, approval, application permissions and business execution belong to the larger acceptance plan. They are deliberately outside the local experiment.

## Choose the control approach before buying another platform

Keep the **loading route** and the **reconciliation route** separate. First assess the supported migration object and its existing reports. SAP's Public Edition documentation lists F3473, migration objects, mapping tasks, simulation and migration monitoring; these are useful starting points, not proof that a particular object's full acceptance contract is covered. The exact release, object, role and extract contract still need inspection. [E3](#e3)

{% capture control_options %}
| Approach | Where it can fit | Advantages | Cost or reason to change |
|---|---|---|---|
| A. Existing migration reports plus controlled review | A bounded conversion with simple mappings and few repeated cycles | Uses the current toolset; business reviewers can inspect the result directly | Manual joins and copied formulas are hard to reproduce; prove key coverage and review ownership |
| B. Versioned comparison job plus exception worklist | Repeated rehearsals, several organizations, explicit mappings, recurring parity checks | Repeatable rules, exact inputs and traceable differences; can run before every release | Someone must maintain contracts, access, retention, deployment and recovery |
| C. Governed data-quality platform and remediation workflow | Many objects, many owners, ongoing cleansing and approval responsibilities | Can combine profiling, stewardship and operating workflows when the product supports them | Licensing and integration effort; verify actual scope instead of assuming a platform name covers it |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Migration reconciliation implementation alternatives">
{{ control_options | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

For the **illustrative repeated-load scenario**, I would begin with B using an existing runner, while retaining the supported SAP loading path. A is still a reasonable candidate if existing controls satisfy the same mandatory evidence with acceptable effort. C becomes useful when exception ownership and long-term governance are the actual bottleneck. None of these generic routes is a tested product replacement claim.

AI can help explain an exception or propose its business priority after deterministic checks identify it. SAP reports AkzoNobel using its Data Management Assistant in an early-adopter program to prioritize quality issues. That supports investigating the need; it does not prove accuracy, entitlement or safe unattended correction in another landscape. [E4](#e4) In this design, AI cannot invent a mapping, waive a mandatory control or authorize a data change.

## Write the comparison contract

The contract is a small agreement between the source owner, target owner and reviewer. These are proposed design requirements for our exercise, not a universal SAP specification.

{% capture comparison_contract %}
| ID | Required decision | A concrete failure to expose |
|---|---|---|
| C1 · Scope | Which objects, organizations, lifecycle states and exclusions belong to the run? | A missing sales area disappears because somebody changed the export filter |
| C2 · Identity | Which composite key or approved identity mapping identifies the same business record? | Two different customers are matched after removing leading zeros |
| C3 · Meaning | Which values are compared, transformed or deliberately different? | An absent field is silently treated as an explicit clear |
| C4 · Time | Which cutoff and change policy make both extracts comparable? | A legitimate later change appears to be a migration defect |
| C5 · Coverage | Which missing, unexpected and duplicate records block progress? | Equal totals conceal a missing record and an extra one |
| C6 · Decision | Which controls are mandatory, who handles exceptions, and what remains untested? | A good match percentage hides a critical failure |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Scoped migration comparison contract">
{{ comparison_contract | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

Map these requirements forward to a control and observable output. Then work backwards from every control in the runner: what business requirement does it prove? A row-count control supports inventory consistency; it does not replace key coverage. A field comparison checks the declared field on matched records; it says nothing about excluded attributes or missing records unless separate controls cover them.

For customer or supplier migrations, agree whether the record is active, staged or in a change request. Preserve organizational keys. Keep an explicit identity crosswalk when identifiers change; do not guess identity from a name. For splits or merges, define the aggregation and cardinality rules before comparing. The local fixture below keeps identifiers unchanged and does not test those more complex cases.

Record the extraction window, selection definition, object count, rule version and input fingerprints. If a freeze is impossible, define a consistent watermark or an explicitly bounded delta reconciliation. A declared matching timestamp is not proof that an extraction was transactionally consistent.

## Build an exception process that leads to an action

The comparison should classify a difference before suggesting a correction:

1. **Source problem:** the accepted source data is incomplete or wrong. The business data owner decides the intended value.
2. **Transformation problem:** a mapping or rule changed the meaning. The migration team fixes the rule and reruns the affected scope.
3. **Load problem:** a valid prepared record was rejected or partially applied. Inspect the supported loader's result and recovery contract.
4. **Timing or scope difference:** establish whether both sides describe the same population at the agreed cutoff.
5. **Accepted difference:** record the reason, exact scope, approving owner and validity. Keep the raw difference visible.

An unexpected target record does not imply permission to delete it. A proposed insert or update is not authorization to execute it. Before any corrective write, verify the current target state and use the supported business interface with appropriate approval and restart behavior. Direct table updates are not an implementation shortcut.

For operational use, protect extract and evidence access, separate comparison from correction privileges, and set retention. Route unresolved items to named owners. Keep the last successful comparison and the current failed run available, so a missing export cannot be presented as a clean zero-record comparison.

## Run the equal-count trap

The experiment reuses the existing [Reconciliation as Code runtime](https://github.com/dkharlanau/reconciliation-as-code/tree/94d1d095a3072edb758214a32467a85d03bafcbd). I did not add another matching engine to the site. A small [Python wrapper](/labs/solution-architecture-bytes/experiments/reconciliation_gate.py) generates synthetic input, invokes that pinned runtime and checks the declared comparison context against its evidence.

The fixture has four source rows and four target rows. The composite key is `CUSTOMER + SALES_AREA`, compared with `LEGACY_CUSTOMER + SALES_AREA` on the target. `ORDER_BLOCK` is the only compared business attribute. These names describe an educational CSV contract, not a released SAP payload or a claim about general versus sales-area block fields.

**Requirements:** Git, Python 3.10 or later, and the runtime's PyYAML dependency. From a checkout of this website, use a new sibling directory for the engine and a new output directory:

```bash
git clone https://github.com/dkharlanau/reconciliation-as-code.git ../reconciliation-as-code
git -C ../reconciliation-as-code checkout 94d1d095a3072edb758214a32467a85d03bafcbd
python3 -m venv .venv-reconciliation
. .venv-reconciliation/bin/activate
python3 -m pip install "PyYAML>=6.0"
python3 labs/solution-architecture-bytes/experiments/reconciliation_gate.py \
  --engine-dir ../reconciliation-as-code \
  --output-dir /tmp/reconciliation-exercise-01
```

The wrapper requires a clean engine checkout at the pinned revision and refuses to overwrite an existing output directory. The runtime performs the actual matching. Each run produces the input CSV files, specification, runtime evidence, readable report, manifest and gate decision.

{% capture observed_runs %}
| Local run | Actual engine result | Context gate | What it teaches |
|---|---|---|---|
| Dirty target | Row count passes; 2 keys match, 2 are missing, 2 are unexpected, and 1 matched field differs; exit 1 | Blocked | Equal counts do not establish correct migration |
| Corrected target | 4 keys match; no missing, unexpected or field differences; all 5 controls pass; exit 0 | Scoped checks satisfied | The named comparisons pass for these exact inputs |
| Corrected values, different declared cutoff | The same 5 data controls pass; exit 0 | Blocked | Passing value checks cannot justify comparing incompatible run contexts |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Observed synthetic reconciliation experiment results">
{{ observed_runs | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

These three runs were executed locally on 11 December 2026. **The wrapper exits successfully when all three expected outcomes are observed.** That exit does not mean every input was accepted; inspect each run's `gate.json`. The [20 focused wrapper tests](https://github.com/dkharlanau/dkharlanau.github.io/blob/1b7f9ef80217057943e3fe8afac044b45e8eb076/tests/test_solution_reconciliation.py) also passed, including changed fingerprints, weakened or missing controls, absent fields, incompatible context and overwrite protection. These are wrapper tests, separate from the three runtime observations.

The gate checks declared scope, cutoff, mapping version, completeness, row inventory, mandatory control outcomes and input fingerprints. Missing and explicit blank values remain separate while constructing the fixture. It consumes evidence produced by this trusted local run; it is not a validator for arbitrary externally supplied JSON or a policy approval service.

### What the experiment does not prove

The completeness flag and cutoff are declarations. A hash binds evidence to bytes; it does not prove that the extract is authoritative, that the business approved a rule, or that the source snapshot was complete. The experiment has no SAP connection, concurrent updates, financial totals, load testing, identity crosswalk, split/merge logic or business sign-off. Those remain separate verification tasks.

**Capability status:** the demonstrated flat key and field checks are `supported` within this local fixture; their evidence is `observed`. SAP extraction, object-specific loading, process execution, production capacity and real approval remain `unknown` in this study. Do not expand the first statement to cover the second group.

## Turn the study into a small implementation project

The first project should answer whether we can produce trustworthy evidence for one object family across repeated runs. Start with an approved extract and the existing loading mechanism. Expand only after the controls and operating owner are clear.

{% capture pilot_plan %}
| Work package | Deliverable and acceptance proof | Illustrative effort |
|---|---|---|
| Scope and business contract | Object, organization, lifecycle, identity, mandatory criteria and named owners approved | 2–3 person-days |
| Extract and mapping proof | Reproducible selection, stable keys, documented cutoff and mappings; inspect excluded rows | 2–4 person-days |
| Comparison and exceptions | Versioned controls; missing, unexpected, duplicate and wrong-value cases reach the right owner | 3–5 person-days |
| Recovery and access | Interrupted run is visible; rerun is traceable; comparison cannot perform unauthorized correction | 2–4 person-days |
| Business acceptance rehearsal | Corrected data works in representative processes; evidence and unresolved gaps reviewed | 2–4 person-days |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Illustrative reconciliation pilot work packages">
{{ pilot_plan | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

The total is **11–20 person-days under those assumptions**, not measured delivery effort. It excludes a full migration, new platform procurement, inaccessible source systems, history conversion and major cleansing. Estimate those separately after discovery. Calendar time also depends on access and business review availability.

Measure the time to produce and explain a repeatable evidence package, the age of unresolved exceptions, and the number of unexplained critical differences. A high percentage of matching rows is useful context, but cannot waive an agreed mandatory criterion.

## Defend the decision when one condition changes

**Simulation — answer before opening the discussion:** a sponsor permits a read-only history archive, while Finance requires historical statements inside the new ERP. Would you propose an archive, a full transactional reload, or a combined reporting and archive design? What evidence would change your recommendation?

<details>
<summary>Compare your reasoning with a conditional recommendation</summary>
<p>I would separate operational history, supporting documents and historical financial reporting. I would test a combined design if it can meet all three needs. Archive access alone does not satisfy the reporting requirement, and recreating every old operational document may introduce unnecessary complexity. Before choosing, I need an accepted representation of historical statements, traceable drill-down to retained details, access controls and a reconciliation test.</p>
<p>If the sponsor changes the requirement so every historical record must reside in the new solution, I would reopen the architecture decision and verify a supported representation. I would not silently keep the archive design or assume that a migration object can rebuild every old transaction.</p>
</details>

For a second exercise, keep the data identical but change one extraction cutoff. Explain why the local gate blocks even though every field matches. Then name the source-side evidence needed to resolve the discrepancy. This is the reusable skill: distinguish a successful comparison from justified business acceptance.

## Evidence and further work

The scope inventory is **v1, reviewed 11 December 2026**. It combines three discovery routes: buyer acceptance requirements, SAP migration documentation, and the inspected runtime plus local observations. C1–C6 are design requirements; the local run covers only their stated extract-and-control subset. No full product equivalence or complete migration coverage is claimed.

<p id="e1"><strong>E1 — buyer requirement:</strong> <a href="https://www.drjtbc.org/wp-content/uploads/DRJTBC_C-798A_ERP_RFP.pdf#page=175">DRJTBC ERP RFP, Section 20.3, printed pages 174–176</a>, issued 16 October 2026. Original PDF text and relevant page inspected. It establishes requested scope and responsibilities, not an implementation outcome.</p>

<p id="e2"><strong>E2 — buyer requirement:</strong> <a href="https://tcatbus.com/wp-content/uploads/TCAT_RFP_2026-08_Addendum_No_2.pdf#page=53">TCAT RFP 2026-08, Addendum No. 2</a>, issued 16 November 2026. Original PDF inspected: implementation acceptance and Data Migration Questions 1–3, 9–12. The history options and the separate financial-statement requirement must be read together.</p>

<p id="e3"><strong>E3 — product documentation:</strong> <a href="https://help.sap.com/docs/PRODUCT_ID/d5699934e7004d048c4801b552f3b013/121b34742a904d10bca907bbf2fd5617.html">SAP Public Edition 2608: Migrate Your Data — Migration Cockpit</a> and <a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/b3fd91a776ea496fa79368613228fa8b.html">the migration process</a>. Indexed documentation text was available; direct page opening returned an empty shell. Only the stated general capabilities are used here. Object-specific support and tenant behavior remain untested.</p>

<p id="e4"><strong>E4 — vendor report:</strong> <a href="https://news.sap.com/2026/10/migration-and-modernization-assistants-sap-customer-cloud-erp-transformations/">SAP, Migration and Modernization Assistants</a>, 28 October 2026. Opened article; early-adopter customer example, not an independent performance evaluation.</p>

<p id="e5"><strong>E5 — executable evidence:</strong> <a href="https://github.com/dkharlanau/reconciliation-as-code/tree/94d1d095a3072edb758214a32467a85d03bafcbd">Reconciliation as Code at the pinned revision</a>, the local wrapper and its tests. Existing <a href="/reusable-data-procedures/cases/sales-order-material-reconciliation/">Reusable Data Procedures reconciliation case</a> informed the separation of rules, input, exceptions and replay evidence. The wrapper is not a second RDP runtime or a production acceptance authority.</p>

[SAP migration tools and loading boundaries](/labs/enterprise-context/integrations/data-migration/) · [Patterns P12, P14 and P17](/labs/solution-architecture-bytes/patterns/) · [Prepare a decision brief](/labs/solution-architecture-bytes/solution-navigator/) · [Task 18 and related problems](/labs/solution-architecture-bytes/tasks/)

{% include solution-case-record.html %}
