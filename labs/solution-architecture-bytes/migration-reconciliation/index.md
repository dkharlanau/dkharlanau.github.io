---
layout: default
title: "Migration reconciliation: prove the load before cutover"
description: "Design migration reconciliation from real ERP requirements, compare control approaches, and run a synthetic evidence gate before business acceptance."
permalink: /labs/solution-architecture-bytes/migration-reconciliation/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-27
last_reviewed: 2026-12-11
review_method: "Agent source and independent editorial review of public RFPs, indexed SAP documentation and three locally executed synthetic RAC scenarios; 20 wrapper tests passed, no SAP tenant or business acceptance tested."
search_intent: "How to prove SAP migration completeness and business correctness before cutover"
career_impact: mapped
career_skills: [logistics-mdg, integration-recovery, lead-decision]
tags: [sap-s4hana, migration, reconciliation, data-quality, cutover]
hide_global_cta: true
structured_data:
  type: TechArticle
# ai-discovery-managed:start
primary_topic: "sap-integration"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--migration-reconciliation.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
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
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "same_domain"
    title: "Experience platforms in an SAP landscape"
    url: "/labs/enterprise-context/experience-platforms/"
  - type: "same_domain"
    title: "SAP Build Work Zone for enterprise applications"
    url: "/labs/enterprise-context/experience-platforms/sap-build-work-zone/"
# ai-discovery-managed:end
---
# Migration reconciliation: prove the load before cutover
{: #the-load-is-green-can-the-business-use-the-data}

Design the expected target data before you look at what the migration has produced. That is the principle I would use to prepare for an enterprise cutover. A migration can be technically successful and still leave a business with the wrong customers, prices or permissions. Reconciliation is how we make those differences visible. It is the process of comparing what should have happened with what actually happened, using an agreement that does not come from the result we are trying to check.

Picture the last rehearsal before moving an order management process from an older ERP system to SAP S/4HANA. The loader has finished, the migration dashboard looks healthy, and both customer extracts contain the same number of rows. The team is under pressure to approve the load and concentrate on other problems. Someone in Sales opens a customer record and discovers that an order block is missing for one sales area. At the same time, another customer's sales area is absent from the new system. Those are not just two rows in a spreadsheet. One could allow an order that should not be accepted, and the other could prevent legitimate business.

I want to separate the four questions that a release manager needs to answer. Did the loader run? Does the target contain the agreed population with the correct values? Can people execute their business processes with those records? And who accepts the remaining risk when the new system is opened? The questions are connected, but they require different evidence. It is very easy to answer the first and present it as the answer to all four.

## How a matching count can mislead the team

Start with a modest exercise. A customer identified as zero zero zero one exists in two organizational areas. One area has an order block and the other does not. Two further customers have one area each. That gives us four records in the source. Our target also has four. But the second area of the first customer has been replaced by an unexpected area, one of the other customer numbers has changed unexpectedly, and a block on a matched record is absent. Two keys match, two are missing and two are unexpected. A row count by itself cannot distinguish this load from a correct one.

A key gives a record its identity. In our simple extract, we use the customer number together with the sales area. The sales area in an SAP setting identifies an organizational combination of sales organization, distribution channel and division. If we compare only the customer number, different organizational assignments may be collapsed into one. If we compare by a product name or remove leading zeros from identifiers without a business rule, we can accidentally treat separate records as the same object. We need to establish what identifies the record in this particular comparison, and how the source identity relates to the target identity.

Once the keys are established, compare membership. Which keys are present on both sides? Which were expected but are missing? Which appear on the target even though the agreement did not include them? Also check uniqueness before turning the records into a lookup table. If a key occurs twice, a Python dictionary or an unchecked database join can hide the duplication or produce several matches. Depending on the data, either result can give us a misleading comparison.

Only then do we compare the declared field values on matching records. The word declared is important. A blank value in an approved source field may intentionally represent the absence of a block. A missing column may instead mean the extraction is incomplete. An unavailable target value is different again. Treating all three as the same empty string can accept a record we actually could not verify.

## Build the expected population using the migration agreement

Let's change the case slightly. A company has decided to split an old organizational area ten into two successor areas, ten A and ten B. Area twenty will remain unchanged. Customer zero zero zero one is blocked in area ten and open in area twenty. The approved business rule says that the existing block must be carried to both new areas.

Now the correct result is three target records, not two. If we insist on equal raw row counts, we will reject a correct transformation. If we match by customer alone, we might accept a target with a block in just one of the two successors. So where should we get the expected three rows?

I would build them from the authoritative source snapshot and the approved mapping. For this example, the mapping is a small versioned list: area ten maps to ten A and ten B, while twenty stays twenty. The expected record for ten A carries the original block, as does ten B. The record for twenty remains open. We produce that set independently of the target and keep the mapping reference with it. The comparison now has a clear meaning. If ten B exists but its block is blank, that is a specific transformation or load discrepancy. If ten B is missing, that is a coverage issue.

There is a complication when several source areas map to one target area. Suppose one predecessor is blocked and the other is open. Which outcome should survive the merge? A generic script cannot decide. Maybe the migration design requires a block if any predecessor is blocked. Maybe there is a different rule agreed with Sales, or the records represent different customer roles that must remain separate. I would stop the comparison at the ambiguous mapping and ask the owner to establish a rule. The small exercise in this study deliberately does not infer merge behaviour. It rejects overlapping destination identities and requires a separate approved cardinality and value policy.

What if the migration team used the correct mapping to produce its loading file, and then reused precisely the same transformation code to calculate the expected output? That may be useful for checking whether the loader faithfully applied the prepared file, but a shared error could affect both the load and the comparison. For important rules, I would also have business-approved examples with expected outputs produced separately from the transformation. A reviewer could easily spot that both successors need the block in this three-row case. A set of these small cases gives us a way to check the transformation itself before running it over the entire population.

## Make the two extracts comparable in time

Assume that both extracts now contain the correct identifiers and the same values. Can we approve? There is still a question. The source was taken on Friday evening. The target was taken on Monday morning. Between those moments, the data owner might have changed a delivery address or removed a block. A real difference could be a valid later change rather than a failed migration. A match could also be accidental if the load and the later change have overwritten one another.

A comparison cutoff is the point in the business history we intend to compare. In a simple migration rehearsal, we can extract a frozen source population and compare it with a target that has not received unrelated subsequent updates. If both systems must stay active, we need to establish the source change boundary and the corresponding target processing boundary. For example, the source might provide a stable snapshot and an ordered change log. The comparison can then include changes through a declared position, rather than comparing two extracts merely because their filenames carry the same date.

This is not a requirement to use one particular database technology. Different business applications offer different mechanisms for extracting data consistently. Some provide version positions, some provide defined snapshot exports, and others require an operational freeze or a documented delta process. Confirm what the actual supported interface guarantees. Two timestamps written into a manifest are not proof that either system produced a consistent snapshot. If the team cannot establish a shared comparison context, I would call the result inconclusive instead of treating it as an approved migration.

The same point applies to scope. If an export omits inactive customers or excludes an entire organization, a perfectly green comparison of the remaining rows does not tell us whether the intended population was loaded. Record the source selection and expected counts, the agreed exclusions, the mapping revision, the extraction evidence and the exact input files. A file fingerprint, such as a SHA-256 digest, lets us establish whether a report belongs to a particular file. It does not prove that the file came from the authoritative system or contains every record the business agreed to migrate.

## Where I would put the reconciliation service

The architecture contains two paths. The loading path extracts approved data, transforms it and uses a supported target interface or migration tool to create the records. The comparison path reads the relevant source and target evidence, builds the expected population under the approved rules, compares it with the observed target and produces an exception worklist. I would keep that comparison path read-only. It does not need permission to change customer master data simply because it can identify a difference.

SAP's Migration Cockpit provides migration objects and supports simulation, mapping tasks and monitoring in the applicable migration scenarios. The precise supported approach depends on the edition, release and object. Use the built-in controls where they provide the required evidence. There is no architectural benefit in building a parallel comparison service just to reproduce a sufficient existing report. But when the programme has repeated rehearsals, complex transformations or several independent systems, a versioned comparison contract and reproducible exception report may be worth the extra work.

For a first implementation, I would choose a small versioned configuration, Python or SQL, and an existing reconciliation runner if it already supports the required checks. Start with the approved identity, population and fields for one object family. Keep the evidence package and the rule version together. For a larger programme, consider a governed data-quality platform when the real difficulty is coordinating owners, remediation and long-running stewardship. The existing loading route can remain in place. The decision to buy another platform should follow from a missing capability, not the assumption that a bigger platform produces more trustworthy evidence.

A large language model can help a consultant explain the worklist, group similar discrepancies or suggest questions to ask the data owner. If an exception is not clearly understood, the model can help draft an investigation, using information the analyst is authorized to see. It should not choose the mapping, decide that a missing block is harmless, or update the target on the basis of its explanation. These are deterministic controls and business decisions.

## Move from a difference to a responsible decision

A useful report does more than list incorrect values. It gives each exception a clear route. A source data problem belongs with the data owner. A mapping discrepancy needs investigation by the transformation owner and the business specialist. A rejected load needs the migration team's recovery procedure. A time or scope discrepancy requires evidence from the extraction owners. An agreed exception needs a named authority, exact scope and reason; the original finding remains visible. A target record that was not expected is not automatically a record we are allowed to delete.

Suppose the team corrects the mapping and runs the load again. I would save a new evidence package rather than overwrite the previous one. The reviewer can see what changed between the two attempts. Then we repeat the independent comparisons and check the representative business processes. For example, use authorised test procedures to establish whether Sales can create an order for an open customer area and whether the intended restrictions apply to a blocked one. Good master data is necessary for that outcome, but it is not sufficient. Configuration, partner assignments, permissions and the surrounding process can still cause failures.

An architect also has to clarify the acceptance criteria. A missing mandatory organization or a changed restriction can be sufficient to stop a release. A documented difference in an informational field might be acceptable if the owner agrees and the process is unaffected. That is a decision about the business effect, not a reason to hide a discrepancy from the comparison. I would avoid using a single percentage as the release gate. Ninety-nine point nine percent can conceal the one customer that matters most to a process.

The local exercise in this study retains three actual observations from a pinned reconciliation engine: equal counts with mismatching keys and fields, a corrected target, and matching values with an incompatible declared cutoff. The new exercise focuses on an explicitly approved split and independently constructed expected records. Both are deliberately small. They help us test the comparison design without access to an ERP tenant, without loading data, and without implying a real business approval.

When I review a migration plan, I keep four words in mind: population, meaning, time and ownership. Population tells us which records should exist. Meaning tells us what each field and transformation represents. Time tells us which version of the business we are comparing. Ownership tells us who can resolve differences and accept the outcome. If those four questions are answered, a successful loader becomes useful evidence within a much larger acceptance decision. If they are not, a green dashboard is a good reason to investigate, not a reason to open the new system.

## After listening: comparison contracts and implementation

[Would you accept four open orders on each side?](/decisions/#migration) Take the case one step further. An approved conversion table maps C to E and D to F. A and B match. All four keys now have an explanation, and the total open quantity agrees. Here is what the order owner sees for the same product and unit.

- **Order C becomes E.** Six units were open at the source. The target shows four. Two are missing.
- **Order D becomes F.** Four units were open at the source. The target shows six. Two are unexpected.

The two units missing from E have a counterpart on F. A total of ten hides both exceptions. Keep them separate. Ask the owner to check each original order at the agreed cutoff and rerun the comparison after correction. If the owner authorises a redistribution, retain that decision and rebuild the expectation independently of the load.

The experiment below uses my **Reconciliation as Code** project and synthetic records. It tests a comparison method independently of SAP. A real cutover still needs its own acceptance evidence.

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

### Would you accept three target rows for two source rows?

Take one customer with two sales areas. During a reorganization, area 10 becomes 10A and 10B. Area 20 stays as it is. The customer has an order block in 10 and no block in 20. The approved rule carries the block to both successors.

The target contains three rows. 10A is blocked, 10B is open, 20 is open. A row-count comparison objects to the approved split. A comparison by customer alone can find a block and pass. Neither tells Sales which order could slip through.

<details>
<summary>Build the expected population before opening the target</summary>
<p>Expand the two source rows through the effective, approved mapping. The expected set has three keys. Check uniqueness on each side, then compare coverage and block values by customer and successor area. The exception is a missing block on 10B. It belongs with the sales data owner and the transformation owner.</p>
<p>Now remove the approval for the split. Stop before computing a match rate. Without that decision, generating the expected set from the observed target would let the load define its own acceptance test.</p>
</details>

This extension needs a mapping step outside the flat-file example. Write the [reconciliation control](/skill-hub/problem-solving-operations/data-reconciliation-working-skill/) and carry the same distinction into [AI Engineering](/labs/ai-ready/engineering-course/foundations/). In the receiving exercise, what can the assistant claim if a scan cannot be linked to the right tray?

## Turn the study into a small implementation project

The first project should answer whether we can produce trustworthy evidence for one object family across repeated runs. Start with an approved extract and the existing loading mechanism. Expand only after the controls and operating owner are clear.

{% capture pilot_plan %}
| Work package | Deliverable and acceptance proof |
|---|---|
| Scope and business contract | Object, organization, lifecycle, identity, mandatory criteria and named owners approved |
| Extract and mapping proof | Reproducible selection, stable keys, documented cutoff and mappings; inspect excluded rows |
| Comparison and exceptions | Versioned controls; missing, unexpected, duplicate and wrong-value cases reach the right owner |
| Recovery and access | Interrupted run is visible; rerun is traceable; comparison cannot perform unauthorized correction |
| Business acceptance rehearsal | Corrected data works in representative processes; evidence and unresolved gaps reviewed |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Illustrative reconciliation pilot work packages">
{{ pilot_plan | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

I would size this as **M** for one approved extract and one comparison against the existing load. A coordinated cutover across active systems would be **XL**. Keep platform procurement, conversion of history and major cleansing outside this pilot.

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


## After listening: build the approved split independently

**Exercise.** Use the same two source records described above, with a formally declared one-to-two split and a one-to-one mapping for the remaining area. The expected population is built from the source plus the approved mapping before reading the target. Raw row counts differ by design. Each target key must appear exactly once; overlaps stop the exercise because a merge would require its own approved rule.

This Python 3.10+ fixture models an already authorised mapping decision and a declared comparison context. Save it as `population.py` and run `python3 population.py`. The program produces a read-only scoped comparison. An explicit blank block is a valid string; a missing field is not. The files, mappings, source population and observations are prepared inputs. The exercise does not verify approval signatures, extract completeness, target permissions, SAP field semantics, financial history or concurrent changes.

~~~python
"""Prepared customer/area split example; read-only comparison, not SAP code."""
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Row:
    customer: str
    area: str
    block: str | None

@dataclass(frozen=True)
class Context:
    scope: str
    cutoff: str
    mapping: str
    complete: bool

@dataclass(frozen=True)
class Rule:
    scope: str
    version: str
    approved: bool
    areas: dict[str, tuple[str, ...]]

CTX = Context("customer-area", "close-01", "split-v1", True)
RULE = Rule(CTX.scope, CTX.mapping, True, {"10": ("10A", "10B"), "20": ("20",)})
SOURCE = [Row("0001", "10", "01"), Row("0001", "20", "")]
TARGET = [Row("0001", "10A", "01"), Row("0001", "10B", "01"), Row("0001", "20", "")]

def index(rows):
    result = {}
    for r in rows:
        if not r.customer or not r.area or not isinstance(r.block, str):
            raise ValueError("invalid or missing field")
        key = (r.customer, r.area)
        if key in result:
            raise ValueError("duplicate record")
        result[key] = r.block
    return result

def expected_population(source, rule, context):
    if rule.approved is not True or rule.scope != context.scope or rule.version != context.mapping:
        raise ValueError("mapping not approved for this context")
    source_index = index(source)
    if not source_index:
        raise ValueError("no source records in this exercise")
    expected = {}
    for (customer, area), block in source_index.items():
        successors = rule.areas.get(area)
        if not successors or any(not x for x in successors):
            raise ValueError("unmapped source area")
        for successor in successors:
            key = (customer, successor)
            if key in expected:
                raise ValueError("overlap; explicit merge rule required")
            expected[key] = block
    return expected

def compare(source, target, rule, source_context, target_context):
    if (source_context != target_context or source_context.complete is not True
            or not all((source_context.scope, source_context.cutoff, source_context.mapping))):
        return {"status": "inconclusive context"}
    try:
        expected = expected_population(source, rule, source_context)
        observed = index(target)
    except ValueError as error:
        return {"status": "inconclusive data", "reason": str(error)}
    missing = sorted(expected.keys() - observed.keys())
    extra = sorted(observed.keys() - expected.keys())
    wrong = sorted(key for key in expected.keys() & observed.keys()
                   if expected[key] != observed[key])
    return {"status": "differences" if missing or extra or wrong else "scoped checks satisfied",
            "expected_count": len(expected), "missing": missing, "extra": extra, "wrong": wrong}

def checks():
    count = 0
    def check(actual, expected):
        nonlocal count
        assert actual == expected, (actual, expected)
        count += 1
    def run(source=SOURCE, target=TARGET, rule=RULE, sc=CTX, tc=CTX):
        return compare(source, target, rule, sc, tc)
    def status(**kwargs):
        return run(**kwargs)["status"]
    check(run(), {"status": "scoped checks satisfied", "expected_count": 3,
                  "missing": [], "extra": [], "wrong": []})
    check(expected_population(SOURCE, RULE, CTX),
          {("0001","10A"): "01", ("0001","10B"): "01", ("0001","20"): ""})
    wrong = [TARGET[0], replace(TARGET[1], block=""), TARGET[2]]
    check(run(target=wrong)["wrong"], [("0001","10B")])
    check(status(target=wrong), "differences")
    check(run(target=TARGET[:1]+TARGET[2:])["missing"], [("0001","10B")])
    check(status(target=TARGET[:1]+TARGET[2:]), "differences")
    swapped = [TARGET[0], replace(TARGET[1], area="30"), TARGET[2]]
    check(run(target=swapped)["missing"], [("0001","10B")])
    check(run(target=swapped)["extra"], [("0001","30")])
    check(status(target=swapped), "differences")
    check(status(target=TARGET+[TARGET[0]]), "inconclusive data")
    check(status(source=SOURCE+[SOURCE[0]]), "inconclusive data")
    check(status(target=[TARGET[0],replace(TARGET[1],block=None),TARGET[2]]), "inconclusive data")
    check(status(source=[replace(SOURCE[0],block=None),SOURCE[1]]), "inconclusive data")
    check(status(rule=replace(RULE,approved=False)), "inconclusive data")
    check(status(rule=replace(RULE,scope="supplier")), "inconclusive data")
    check(status(rule=replace(RULE,version="old")), "inconclusive data")
    check(status(rule=replace(RULE,areas={"10":("10A","10B")})), "inconclusive data")
    check(status(rule=replace(RULE,areas={"10":("10A","10B"),"20":("10B",)})), "inconclusive data")
    check(status(rule=replace(RULE,areas={"10":("10A","10A"),"20":("20",)})), "inconclusive data")
    check(status(tc=replace(CTX,cutoff="close-02")), "inconclusive context")
    check(status(tc=replace(CTX,scope="different")), "inconclusive context")
    check(status(tc=replace(CTX,mapping="new")), "inconclusive context")
    no_proof = replace(CTX,complete=False)
    check(status(sc=no_proof,tc=no_proof), "inconclusive context")
    no_cutoff = replace(CTX,cutoff="")
    check(status(sc=no_cutoff,tc=no_cutoff), "inconclusive context")
    check(status(source=[],target=[]), "inconclusive data")
    check(status(target=list(reversed(TARGET))), "scoped checks satisfied")
    check(status(target=[replace(TARGET[0],customer="1"),*TARGET[1:]]), "differences")
    check(status(target=TARGET+[Row("0002","20","")]), "differences")
    check(status(target=[replace(TARGET[0],customer=""),*TARGET[1:]]), "inconclusive data")
    print(f"{count} checks passed")

if __name__ == "__main__":
    checks()
~~~

Expected: `29 checks passed`. For customer 0001 in area 10, the independently generated expected set contains 10A and 10B with block 01; area 20 remains open. If 10B is open, it is a wrong-value discrepancy. If 10B is replaced by area 30, the result contains both a missing and an unexpected key despite an equal expected/observed count. A missing mapping, unapproved version, duplicate source or target key, ambiguous merge, or incompatible comparison context prevents a reliable result. Twelve deliberately faulty implementations were rejected locally. No migration or corrective action is performed.

**Evidence note.** See SAP's [Migration Process](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/29193bf0ebdd4583930b2176cb993268/c67e14ff693e423aae2b96d9f3b0fc91.html) and [Migration Cockpit](https://help.sap.com/docs/PRODUCT_ID/d5699934e7004d048c4801b552f3b013/121b34742a904d10bca907bbf2fd5617.html) documentation for migration objects, mapping and simulation, and the stated release-specific boundaries. The original pinned runtime experiment was rerun on 25 December 2026: dirty target blocked, corrected target scoped checks satisfied, incompatible cutoff blocked even with all five data controls passing. This confirms the example only, not a product or migration acceptance claim.

## Update log

- 2026-12-27 · Added a four-order sign-off exercise where approved key changes and equal totals conceal two quantity errors.
- 25 December 2026: expanded the spoken architecture reasoning for independent expected populations, identity, approved splits, comparison cutoffs, exception routing and business acceptance. Re-executed the three original pinned runtime scenarios, and added a separate 29-check split comparison fixture with 12 detected faulty variants. Original references, review date and practical material retained.
