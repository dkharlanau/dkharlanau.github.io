---
author: "Dzmitryi Kharlanau"
layout: default
title: "Release Readiness — Working Skill"
description: "A cross-domain method for deciding whether a change is ready to move into production based on scope, evidence, dependencies, rollback, monitoring, ownership, and business acceptance."
permalink: /skill-hub/problem-solving-operations/release-readiness-working-skill/
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
review_method: agent_source_review
status: reviewed
verified: true
robots: index,follow
sitemap: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/skill-hub/">Skill Hub</a></li><li><a href="/skill-hub/problem-solving-operations/">Problem Solving &amp; Operations</a></li><li aria-current="page">Release Readiness</li></ol></nav>

<article class="section note-detail atlas-page">
<p class="eyebrow">Working skill / Delivery control</p>
<h1>Ready means evidence exists for the risky parts.</h1>
<p class="lead">A release is not ready because the ticket says "tested". A readiness decision needs a known change boundary, evidence for critical behavior, clear dependencies and owners, an executable recovery approach, and production signals.</p>
<p>Use this page to frame the go/no-go decision and its trade-offs. For a detailed list of deployment prerequisites, use the <a href="/skill-hub/testing-quality-delivery/deployment-readiness-checklist-working-skill/">Deployment Readiness Checklist</a> and adapt it to the release.</p>

<h2>Use when</h2>
<ul>
<li>A release, deployment, transport, configuration change, data load, model update, or integration change is approaching production.</li>
<li>Several teams own different parts of one release and the final go/no-go decision is unclear.</li>
<li>Testing passed but production dependencies, monitoring, rollback, or business readiness are uncertain.</li>
<li>A high-risk change needs explicit evidence before approval.</li>
</ul>

<h2>Example: a release with an irreversible data change</h2>
<p>A fictional release adds a new order status and migrates existing records. Tests pass, but restoring the old application would not automatically reverse new records created after migration. The release owner asks the data owner for a rehearsed recovery path, reconciliation method, estimated time, and a clear point after which rollback is no longer safe. Until those are evidenced, the record says <em>hold</em>; a green deployment pipeline does not resolve the data risk.</p>
<p>If recovery is feasible and the accountable owner accepts the remaining risk, a conditional go might limit the initial rollout to an agreed group, with a named observer and a stop signal. A quiet dashboard is insufficient if that group has not exercised the changed order path; confirm both usage and the business result before expanding exposure. The actual approval authority and conditions come from the organisation's release process.</p>

<h2>Example decision record</h2>
<p>Record the release version and decision time; the highest-impact failure scenario; the evidence and its environment; unresolved risk and accepting owner; the recovery action and decision deadline; the signal and observation window; and the person authorised to stop or continue. Mark missing evidence as unknown rather than assuming a test covers it.</p>

<h2>Required inputs</h2>
<ul>
<li>Release scope and change list.</li>
<li>Risk and impact assessment.</li>
<li>Test evidence and unresolved defects.</li>
<li>Dependencies, owners, deployment sequence, and production window.</li>
<li>Rollback or recovery approach.</li>
<li>Monitoring, alerting, support, and business communication plan.</li>
</ul>

<h2>Workflow</h2>
<ol>
<li><strong>Freeze the decision scope.</strong> State exactly what is included, excluded, and still changing.</li>
<li><strong>Classify release risk.</strong> Consider business criticality, data mutation, integration reach, security, reversibility, user volume, timing, and novelty.</li>
<li><strong>Review evidence by risk.</strong> Link each important risk to a test, review, control, or accepted exception.</li>
<li><strong>Check unresolved defects.</strong> Separate cosmetic issues, known limitations, accepted risks, and release blockers.</li>
<li><strong>Check dependencies.</strong> Validate versions, configuration, credentials, data, endpoints, jobs, feature flags, infrastructure, and external teams.</li>
<li><strong>Check production execution.</strong> Confirm sequence, owner per step, timing, access, automation, checkpoints, and stop conditions.</li>
<li><strong>Check rollback and recovery.</strong> Define when rollback is possible, when forward recovery is safer, and who can decide.</li>
<li><strong>Check observability.</strong> Identify the signals that prove the release works: errors, latency, throughput, business documents, data quality, user path, or queue health.</li>
<li><strong>Check business readiness.</strong> Confirm communications, support coverage, training or process changes, and accountable business acceptance when needed.</li>
<li><strong>Run go/no-go review.</strong> Record decision, conditions, exceptions, owners, and evidence gaps.</li>
<li><strong>Validate after release.</strong> Use the planned signals and close only after technical and business outcomes are stable.</li>
</ol>

<h2>Decision rules</h2>
<ul>
<li>No rollback does not automatically mean no-go, but the release then needs an explicit recovery strategy and stronger evidence.</li>
<li>A passed test is weak evidence if the test data, environment, or dependency state does not represent production risk.</li>
<li>An unresolved defect is acceptable only when impact, workaround, owner, and acceptance are explicit.</li>
<li>If critical dependencies have no confirmed owner or production state, readiness is not proven.</li>
<li>If monitoring cannot detect the main failure modes, add validation before release or define a manual control.</li>
<li>Do not hide a conditional go behind a green status. Record the condition and who owns it.</li>
</ul>

<h2>Output</h2>
<p>Produce a <strong>Release Readiness Record</strong> with scope, risk, evidence map, defects, dependencies, execution steps, rollback or recovery, monitoring, business readiness, go/no-go decision, conditions, and post-release validation.</p>

<h2>Quality gates</h2>
<ul>
<li>Release scope is frozen enough for a meaningful decision.</li>
<li>Critical risks have linked evidence or explicit acceptance.</li>
<li>Dependencies and owners are named.</li>
<li>Rollback or recovery is executable, not just described.</li>
<li>Production validation signals exist before release.</li>
<li>The go/no-go decision includes conditions and accountable owners.</li>
</ul>

<h2>Related skills</h2>
<ul>
<li><a href="/skill-hub/sap-ams/change-impact-analysis-working-skill/">Change Impact Analysis</a></li>
<li><a href="/skill-hub/testing-quality-delivery/deployment-readiness-checklist-working-skill/">Deployment Readiness Checklist</a></li>
<li><a href="/skill-hub/decision-validation/risk-dependency-mapping-working-skill/">Risk and Dependency Mapping</a></li>
<li><a href="/skill-hub/problem-solving-operations/cutover-hypercare-control-working-skill/">Cutover &amp; Hypercare Control</a></li>
<li><a href="/skill-hub/problem-solving-operations/procedure-design-working-skill/">Procedure / Runbook Design</a></li>
</ul>
<h2>Further reading</h2>
<p>For software deployment examples, see the Google SRE Workbook on <a href="https://sre.google/workbook/canarying-releases/">canarying releases</a> and Microsoft's guidance on <a href="https://learn.microsoft.com/en-us/azure/well-architected/operational-excellence/safe-deployments">safe deployments</a>. These describe staged exposure and health checks; the decision model here is general working guidance and must fit the change and the organisation's controls.</p>
</article>
