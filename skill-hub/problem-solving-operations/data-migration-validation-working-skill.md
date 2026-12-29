---
topics: ["problem-solving-operations", "data-migration-validation"]
author: "Dzmitryi Kharlanau"
layout: default
title: "Data Migration Validation — Working Skill"
description: "A practical method for validating migration scope, relationships, transformations, exceptions, and business use before and after cutover."
permalink: /skill-hub/problem-solving-operations/data-migration-validation-working-skill/
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
review_method: agent_source_review
status: reviewed
verified: true
robots: index,follow
sitemap: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/skill-hub/">Skill Hub</a></li><li><a href="/skill-hub/problem-solving-operations/">Problem Solving &amp; Operations</a></li><li aria-current="page">Data Migration Validation</li></ol></nav>

<article class="section note-detail atlas-page">
<p class="eyebrow">Working skill / Data delivery</p>
<h1>Data Migration Validation</h1>
<p class="lead">Migration success is not a green load log. Validate that the right population moved, values were transformed correctly, relationships still work, business processes can use the data, and important exceptions are understood.</p>
<p>Validation supports a decision for the tested scope and point in time; samples do not prove that every migrated record is correct. Apply the organisation's data-protection rules and acceptance criteria to the evidence.</p>

<h2>Use when</h2>
<ul><li>Master, transactional, reference, or historical data moves between systems.</li><li>A mock load, rehearsal, cutover load, or post-go-live reconciliation needs evidence.</li><li>Technical load counts match but business users still report missing or unusable data.</li><li>A migration has mappings, defaults, filters, transformations, or deduplication rules.</li></ul>

<h2>Required inputs and constraints</h2>
<ul><li>Migration scope and business objects.</li><li>Source and target extracts or controlled samples.</li><li>Approved mappings, keys, filters, transformations, and default rules.</li><li>Expected population, time scope, and business grain.</li><li>Critical business scenarios that consume the migrated data.</li></ul>

<h2>Workflow</h2>
<ol>
<li><strong>Define the validation contract.</strong> State what population should move, what may be excluded, and what business result proves success.</li>
<li><strong>Define the comparison point.</strong> Record extraction time, filters, counts, and data version. If writes continue, define how changes, replication delay, and the final cutoff are accounted for rather than assuming the source is frozen.</li>
<li><strong>Validate structure.</strong> Check required target fields, formats, code domains, relationships, and mandatory values.</li>
<li><strong>Validate population.</strong> Compare source eligible, excluded, loaded, rejected, target-only, duplicate, and missing records.</li>
<li><strong>Validate keys and relationships.</strong> Confirm identity mapping, parent-child links, references, and cross-object consistency.</li>
<li><strong>Validate transformations.</strong> Test code mappings, defaults, units, dates, currencies, aggregation, splitting, and derivation rules.</li>
<li><strong>Validate critical values.</strong> Compare business-important fields and control totals at the correct grain.</li>
<li><strong>Classify exceptions.</strong> Expected exclusion, known transformation, source defect, mapping defect, load defect, target rule, duplicate, or unknown.</li>
<li><strong>Run business-use tests.</strong> Prove migrated data can be searched, changed, referenced, processed, reported, or integrated as required.</li>
<li><strong>Sample risk-based cases.</strong> Include high-value, edge, historical, multilingual, unusual-code, and relationship-heavy records where relevant.</li>
<li><strong>Re-run after correction.</strong> Use the same controls so evidence is comparable.</li>
<li><strong>Record acceptance.</strong> State remaining exceptions, owner, business acceptance, and post-go-live controls.</li>
</ol>

<h2>Example: customers moved, but orders cannot use them</h2>
<p>In a fictional rehearsal, 1,000 eligible customer records and 2,000 open orders are loaded. Matching object counts do not show whether each order points to the intended customer. Compare the approved legacy-to-target key mapping and count orders with missing or unexpected customer references; then run representative order-processing scenarios in the target. Record rejected, intentionally excluded, and unresolved records separately rather than treating them as successful loads.</p>
<p>If a customer address changes after the extract, a target comparison before that change arrives may show a temporary difference. Capture the extract and change boundaries, expected delay, and the final reconciliation point; investigate differences that remain after the agreed processing window. Do not remove exceptions merely because they might be timing-related.</p>

<h2>Acceptance record</h2>
<p>For each critical object, record the population and cutoff, mapping version, deterministic controls, sample selection, business scenarios, result, exception owner, and evidence location. State what was not tested and which remaining exceptions the accountable business owner accepts or requires resolved. A passed rehearsal informs the cutover decision; it does not replace validation of the final load.</p>

<h2>Decision rules</h2>
<ul><li>Row count equality is not enough when records can be split, merged, filtered, or deduplicated.</li><li>Validate at business grain before comparing totals.</li><li>If key mapping is unstable, stop value reconciliation until identity is resolved.</li><li>A rejected record is acceptable only when reason, owner, and treatment are known.</li><li>Technical load success does not replace business-use validation.</li><li>For large populations, combine deterministic controls with risk-based sampling rather than manual inspection of random rows.</li></ul>

<h2>Output</h2>
<p>Produce a <strong>Data Migration Validation Record</strong> with scope and comparison point, population reconciliation, key and relationship checks, transformation controls, exception classes, business-use tests, acceptance, and rerun evidence.</p>

<h2>Quality gates</h2>
<ul><li>Source population and extraction point are reproducible.</li><li>Eligible, excluded, loaded, rejected, missing, and duplicate populations are explained.</li><li>Key and relationship integrity is measured.</li><li>Transformation rules are tested with representative, appropriately protected records.</li><li>Critical business scenarios use migrated data successfully.</li><li>Exceptions have treatment and ownership.</li></ul>

<h2>Related skills</h2>
<p>When acceptance crosses teams, use the <a href="/skill-hub/problem-solving-operations/cross-system-ownership-working-skill/">cross-system ownership guide</a> to assign decisions and handoffs.</p>
<ul><li><a href="/skill-hub/problem-solving-operations/data-discovery-mapping-working-skill/">Data Discovery &amp; Mapping</a></li><li><a href="/skill-hub/problem-solving-operations/data-reconciliation-working-skill/">Data Reconciliation</a></li><li><a href="/skill-hub/problem-solving-operations/release-readiness-working-skill/">Release Readiness</a></li></ul>
<h2>Further reading</h2>
<p>For database migration examples, see <a href="https://docs.aws.amazon.com/dms/latest/userguide/CHAP_Validating.html">AWS DMS data validation</a>, including its treatment of ongoing changes, and <a href="https://docs.cloud.google.com/architecture/migrate-across-regions/prepare-data-and-batch-workloads">Google Cloud guidance on data and batch migration testing</a>. These are product and cloud examples; define the validation and acceptance rules for the actual migration.</p>
</article>
