---
topics: ["problem-solving-operations", "evidence-driven-troubleshooting"]
author: "Dzmitryi Kharlanau"
layout: default
title: "Evidence-Driven Troubleshooting — Working Skill"
description: "Reproduce a failure, isolate the first unexpected result and record the evidence that confirms or rules out each suspected cause."
permalink: /skill-hub/problem-solving-operations/evidence-driven-troubleshooting-working-skill/
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
review_method: agent_source_review
status: reviewed
verified: true
robots: index,follow
sitemap: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/skill-hub/">Skill Hub</a></li><li><a href="/skill-hub/problem-solving-operations/">Problem Solving &amp; Operations</a></li><li aria-current="page">Evidence-Driven Troubleshooting</li></ol></nav>

<article class="section note-detail atlas-page">
<p class="eyebrow">Working skill / Troubleshooting</p>
<h1>Evidence-Driven Troubleshooting</h1>
<p class="lead">Use this method when something does not work and the failing component is not yet known. It applies to enterprise applications, SaaS, APIs, background jobs, cloud services, files, and integration flows.</p>
<p>During an active incident, follow the incident process and reduce impact promptly. An authorised mitigation may be appropriate before the cause is known; record the action and preserve useful evidence where feasible.</p>

<h2>Use when</h2>
<ul><li>A user reports an error but the responsible component is unclear.</li><li>The same workflow succeeds for one user, object, environment, or time period and fails for another.</li><li>A recent deployment, configuration change, data load, or dependency change may be related.</li><li>The team is already trying random fixes without a stable evidence set.</li></ul>

<h2>Required inputs</h2>
<ul><li>Observed behavior and expected behavior.</li><li>Exact time, environment, user or service identity, and affected object.</li><li>At least one failing example and, if possible, one known-good comparison.</li><li>Recent change history.</li><li>Access to the evidence source for the suspected layers: browser, logs, monitoring, API trace, data, queue, job, configuration, or platform telemetry.</li></ul>

<h2>Workflow</h2>
<ol>
<li><strong>State the symptom.</strong> Write one sentence that can be tested.</li>
<li><strong>Reproduce or verify.</strong> Use existing evidence or a safe test; do not repeat a production action if it could create harm or duplicate effects.</li>
<li><strong>Capture evidence where feasible.</strong> Record relevant timestamps, identifiers, status and configuration. Minimise sensitive data and exclude credentials; urgent mitigation need not wait for a complete evidence set.</li>
<li><strong>Build the path.</strong> List the layers involved from trigger to business result.</li>
<li><strong>Find the first divergence.</strong> Compare failing and known-good cases and locate the earliest layer where they differ.</li>
<li><strong>Create small hypotheses.</strong> Each hypothesis must have a test that can reject it.</li>
<li><strong>Test a hypothesis.</strong> Where feasible, isolate one variable in a safe environment. Record supporting, contradicting or inconclusive evidence; a difference alone is not proof of cause.</li>
<li><strong>Choose the smallest safe action.</strong> Prefer reversible containment before permanent change.</li>
<li><strong>Validate end to end.</strong> Technical green status is not enough. Confirm the expected business result.</li>
<li><strong>Decide what comes next.</strong> Close, perform RCA, create a change, improve monitoring, or create a reusable procedure.</li>
</ol>

<h2>Example: an order confirmation is missing</h2>
<p>In a fictional incident, the order service reports success but the customer has no confirmation. A known-good order crossed the same integration route; the affected order has a send record but no matching receipt in the available target log. This is the first observed evidence gap, not proof that the target rejected it. Check identifier mapping, retention and the target state with its owner before selecting a cause.</p>
<p>If customers are being affected, the incident owner may choose an approved workaround while investigation continues. Before resending, establish whether the target already completed the action and assess duplicate effects. Validate recovery against the agreed business outcome, not only a green component status.</p>

<h2>Diagnostic layers</h2>
<p>Use the layers that fit the system. Do not force every incident through every layer.</p>
<ol><li>Business input and object state</li><li>User or service identity and authorization</li><li>Client / browser / UI</li><li>Application logic</li><li>API or integration boundary</li><li>Queue, scheduler, or background processing</li><li>Data and persistence</li><li>Configuration and feature controls</li><li>Platform, network, database, or external dependency</li></ol>

<h2>Decision rules</h2>
<ul>
<li>If the symptom cannot be reproduced, collect more evidence before proposing a cause.</li>
<li>If failing and known-good cases differ, test the earliest meaningful difference first.</li>
<li>If a recent change correlates with the first failure, treat it as a hypothesis, not proof.</li>
<li>If a retry can create duplicates or inconsistent state, stop until idempotency or recovery behavior is known.</li>
<li>If the issue crosses a system boundary, preserve correlation IDs and evidence from both sides before escalation.</li>
<li>If the cause remains unclear after reasonable isolation, hand off with rejected hypotheses and missing evidence, not just “needs deeper analysis.”</li>
</ul>

<h2>Output</h2>
<p>Produce an <strong>Evidence-Driven Troubleshooting Record</strong> with symptom, scope, timeline, failing path, evidence, hypotheses, tests, isolated layer, action, risk, validation, and next skill.</p>

<h2>Quality gates</h2>
<ul><li>The symptom and impact are described.</li><li>Available evidence and any urgent mitigation are recorded.</li><li>A known-good comparison was used when available and appropriate.</li><li>Hypotheses and their results, including inconclusive tests, are recorded.</li><li>Unknown boundaries and limitations remain explicit.</li><li>The final validation checks the business result, not only a technical status.</li></ul>

<h2>Related skills</h2>
<ul><li><a href="/skill-hub/problem-solving-operations/data-reconciliation-working-skill/">Data Reconciliation</a></li><li><a href="/skill-hub/problem-solving-operations/process-deviation-analysis-working-skill/">Process Deviation Analysis</a></li><li><a href="/skill-hub/sap-ams/root-cause-analysis-working-skill/">Root Cause Analysis</a></li><li><a href="/skill-hub/problem-solving-operations/procedure-design-working-skill/">Procedure / Runbook Design</a></li><li><a href="/skill-hub/sap-ams/fiori-app-troubleshooting-working-skill/">SAP Fiori adapter example</a></li></ul>
<h2>Further reading</h2>
<p>The Google SRE Workbook's <a href="https://sre.google/workbook/incident-response/">incident response chapter</a> discusses mitigating impact while investigation continues. This is a general method; use the incident and evidence-handling procedures for the system involved.</p>
</article>
