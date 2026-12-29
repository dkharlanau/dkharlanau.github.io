---
topics: ["problem-solving-operations", "data-discovery-mapping"]
author: "Dzmitryi Kharlanau"
layout: default
title: "Data Discovery & Mapping — Working Skill"
description: "A method for investigating unfamiliar datasets, testing candidate keys and relationships, and validating proposed mappings within an agreed scope."
permalink: /skill-hub/problem-solving-operations/data-discovery-mapping-working-skill/
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
review_method: agent_source_review
status: reviewed
verified: true
robots: index,follow
sitemap: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/skill-hub/">Skill Hub</a></li><li><a href="/skill-hub/problem-solving-operations/">Problem Solving &amp; Operations</a></li><li aria-current="page">Data Discovery &amp; Mapping</li></ol></nav>

<article class="section note-detail atlas-page">
<p class="eyebrow">Working skill / Data operations</p>
<h1>Data Discovery &amp; Mapping</h1>
<p class="lead">Use this skill when files or extracts arrive with weak documentation. Profile permitted data, investigate candidate keys and relationships, propose field mappings, and test them before saving reusable logic. Observed patterns are evidence for the sampled scope, not a substitute for an agreed business definition.</p>

<h2>Use when</h2>
<ul>
<li>Several Excel, CSV, database, or application extracts must be connected.</li>
<li>Column names are inconsistent and business meaning is partly unknown.</li>
<li>A migration, interface, reconciliation, or reporting task needs a mapping.</li>
<li>Manual file work repeats and should become a reusable data procedure.</li>
</ul>

<h2>Required inputs and constraints</h2>
<ul>
<li>Sample datasets or representative extracts.</li>
<li>Known business purpose and expected result.</li>
<li>Any available data dictionary, mapping, report definition, or process context.</li>
<li>Known sensitive fields and handling restrictions.</li>
</ul>

<h2>Workflow</h2>
<ol>
<li><strong>Inventory the datasets.</strong> Record file or table identity, source, time period, row count, columns, encoding, and refresh logic.</li>
<li><strong>Profile the relevant columns.</strong> Where authorised, measure type, nulls, distinct count, common values, min/max, patterns, and duplicates. Expose sample values only when necessary and permitted.</li>
<li><strong>Infer business meaning carefully.</strong> Separate confirmed meaning from hypothesis based on name or values.</li>
<li><strong>Find candidate keys.</strong> Test uniqueness, nulls, stability, composite keys, and business versus technical identifiers.</li>
<li><strong>Find relationships.</strong> Test value overlap and cardinality between candidate fields across datasets.</li>
<li><strong>Identify transformations.</strong> Look for formatting, code translation, unit conversion, concatenation, splitting, date logic, defaults, and filtering.</li>
<li><strong>Propose mappings.</strong> For every mapped field record source, target, transformation, confidence, and evidence.</li>
<li><strong>Validate mappings on representative rows.</strong> Use approved data or suitable synthetic cases, inspect matched and unmatched records, and check value-level consistency. Record what the sample cannot establish.</li>
<li><strong>Classify exceptions.</strong> Missing key, duplicate, unmapped code, format issue, timing issue, source defect, target rule, or unknown.</li>
<li><strong>Confirm semantics.</strong> Ask the accountable domain owner to validate the proposed meaning and transformation; observed overlap alone does not establish business equivalence.</li>
<li><strong>Save reusable logic.</strong> Persist approved keys, mappings, transformations, checks, and tolerances as a reusable procedure when the work repeats.</li>
</ol>

<h2>Example: two customer identifiers</h2>
<p>In fictional extracts, one file contains customer code <code>0012</code> and another contains <code>12</code>. Removing leading zeroes makes these two values match, but that does not show the fields refer to the same kind of customer or that zeroes are insignificant in every source. Record the hypothesis, compare the defined grain and time scope, inspect authorised matched and unmatched examples, and ask the data owner to confirm the rule before applying it.</p>
<p>Profile nulls and duplicate rates over a defined population; a key that is unique in a small sample may fail for the full dataset or another period. For one-to-many relationships, test the expected cardinality and do not collapse rows merely to make totals match. Preserve original values and document transformations and unresolved exceptions.</p>

<h2>Decision rules</h2>
<ul>
<li>Do not treat similar column names as proof of semantic equivalence.</li>
<li>A candidate key is not accepted until uniqueness and null behavior are measured.</li>
<li>If a mapping requires many exceptions, question the relationship before adding more rules.</li>
<li>Do not hide uncertain mapping logic inside code. Record confidence and unresolved meaning.</li>
<li>If sensitive data is present, minimize samples and avoid copying unnecessary values into public artifacts.</li>
</ul>

<h2>Output</h2>
<p>Produce a <strong>Data Discovery &amp; Mapping Record</strong> with dataset inventory, profiles, candidate keys, relationships, mapping table, transformation rules, exception classes, validation statistics, open questions, and reusable procedure candidates.</p>

<h2>Quality gates</h2>
<ul>
<li>Every dataset has a documented grain and time scope.</li>
<li>Candidate keys have measured uniqueness and null rates.</li>
<li>Relationships have evidence and cardinality.</li>
<li>Mappings separate confirmed rules from hypotheses.</li>
<li>Mappings are tested using permitted representative data or appropriate synthetic cases, with sample limits recorded.</li>
<li>Reusable logic includes validation checks, not only transformations.</li>
</ul>

<h2>Related skills</h2>
<ul><li><a href="/skill-hub/problem-solving-operations/data-reconciliation-working-skill/">Data Reconciliation</a></li><li><a href="/reusable-data-procedures/">Reusable Data Procedures</a></li><li><a href="/skill-hub/dama-dmbok/data-quality-root-cause-working-skill/">Data Quality Root Cause</a></li><li><a href="/skill-hub/systems-analysis/interface-requirement-analysis-working-skill/">Interface Requirement Analysis</a></li></ul>
<h2>Further reading</h2>
<p>Microsoft describes <a href="https://learn.microsoft.com/en-us/sql/integration-services/control-flow/data-profiling-task">data profiling and candidate-key statistics</a> for SQL Server Integration Services. The metrics are tools for investigation; the business meaning and acceptance of a mapping need separate confirmation.</p>
</article>
