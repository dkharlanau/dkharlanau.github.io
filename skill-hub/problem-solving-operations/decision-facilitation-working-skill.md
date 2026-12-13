---
author: "Dzmitryi Kharlanau"
layout: default
title: "Decision Facilitation — Working Skill"
description: "A cross-domain method for turning an ambiguous enterprise discussion into a clear decision with options, evidence, trade-offs, assumptions, owners, and follow-up actions."
permalink: /skill-hub/problem-solving-operations/decision-facilitation-working-skill/
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
review_method: agent_source_review
status: reviewed
verified: true
robots: index,follow
sitemap: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/skill-hub/">Skill Hub</a></li><li><a href="/skill-hub/problem-solving-operations/">Problem Solving &amp; Operations</a></li><li aria-current="page">Decision Facilitation</li></ol></nav>

<article class="section note-detail atlas-page">
<p class="eyebrow">Working skill / Lead decision work</p>
<h1>Make the decision visible before debating the solution.</h1>
<p class="lead">Use this skill when several stakeholders are discussing options but the actual decision, criteria, evidence, and ownership are unclear. The goal is not to win the meeting. The goal is to leave with a decision or a precise reason why a decision cannot yet be made.</p>

<h2>Use when</h2>
<ul>
<li>A design meeting keeps returning to the same topic without closure.</li>
<li>Teams argue about products or implementation details before agreeing on the problem.</li>
<li>Several options exist and trade-offs are real.</li>
<li>A decision is blocked by missing evidence, unclear authority, or hidden constraints.</li>
</ul>

<h2>Required inputs</h2>
<ul>
<li>Decision topic and business outcome.</li>
<li>Known options or at least the current proposed direction.</li>
<li>Stakeholders and accountable decision owner.</li>
<li>Constraints, risks, dependencies, and available evidence.</li>
<li>Deadline or event that makes the decision necessary.</li>
</ul>

<h2>Workflow</h2>
<ol>
<li><strong>Name the decision.</strong> Write one sentence that can be answered with a choice or explicit deferment.</li>
<li><strong>Name the decision owner.</strong> Participation is not the same as authority.</li>
<li><strong>Define the outcome.</strong> State what business or technical result the decision must protect.</li>
<li><strong>Separate constraints from preferences.</strong> Legal, security, contract, budget, timing, architecture, and operational constraints need different treatment from preferences.</li>
<li><strong>Build real options.</strong> Compare materially different approaches where relevant. Vendor alternatives can also differ in support, cost, security, portability or contract terms even when their system shape is similar.</li>
<li><strong>Define criteria before scoring.</strong> Use business value, risk, delivery effort, reversibility, operational complexity, data impact, integration impact, security, and strategic fit as relevant.</li>
<li><strong>Attach evidence.</strong> For every important claim record evidence, assumption, or unknown.</li>
<li><strong>Expose trade-offs.</strong> State what improves and what becomes worse for each option.</li>
<li><strong>Identify decision blockers.</strong> If evidence is missing, name the smallest fact or experiment that would change the decision.</li>
<li><strong>Make or defer explicitly.</strong> Record chosen option, rationale, conditions, rejected options, and next review trigger.</li>
<li><strong>Assign actions.</strong> Convert conditions and open questions into owned follow-ups.</li>
</ol>

<h2>Decision rules</h2>
<ul>
<li>If the decision cannot be stated concisely, check whether the discussion combines several choices or hides a dependency.</li>
<li>If no accountable decision owner exists, escalate governance before pretending consensus equals a decision.</li>
<li>Do not score options before criteria are agreed.</li>
<li>For vendor options, identify the differences that matter rather than treating the vendor name as the trade-off.</li>
<li>If an unknown could change the preferred option, decide whether it can be tested within the deadline; otherwise record the uncertainty and an authorised risk decision.</li>
<li>A deferred decision must include the missing evidence, owner, and trigger for reopening it.</li>
</ul>

<h2>Example: choosing an integration path</h2>
<p>A fictional team must decide whether to extend an existing nightly file or introduce an event-driven feed for order status. Operations says the customer portal needs fresher status; the source owner is concerned about load and support. The decision owner first asks for an agreed freshness target, a representative source-load test, and the cost of a delayed status. Until those inputs are available, the preferred event approach is a hypothesis, not a decision.</p>
<p>If the deadline arrives before testing is complete, the owner can defer with a named evidence owner and review date, or choose an authorised temporary option with explicit conditions and risk acceptance. Record who made that choice and what would trigger revisiting it. The facilitator documents the discussion; they do not grant themselves approval authority.</p>

<h2>Record the result</h2>
<p>Capture the decision and date, accountable owner, context, viable alternatives, evidence and uncertainties, consequences, and follow-up owners. Record dissent or constraints that influenced the outcome. When a later decision replaces it, link the records so the reason for the change remains visible.</p>

<h2>Output</h2>
<p>Produce a <strong>Decision Facilitation Record</strong> with decision statement, owner, outcome, constraints, options, criteria, evidence, trade-offs, blockers, decision, rationale, conditions, rejected options, and follow-up actions.</p>

<h2>Quality gates</h2>
<ul>
<li>The decision is stated in one clear sentence.</li>
<li>An accountable owner is named.</li>
<li>Constraints and preferences are separated.</li>
<li>Options are materially different.</li>
<li>Evidence, assumptions, and unknowns are visible.</li>
<li>Trade-offs are explicit.</li>
<li>Decision or deferment has rationale and next actions.</li>
</ul>

<h2>Related skills</h2>
<ul><li><a href="/skill-hub/decision-validation/trade-off-analysis-working-skill/">Trade-Off Analysis</a></li><li><a href="/skill-hub/architecture/architecture-decision-record-working-skill/">Architecture Decision Record</a></li><li><a href="/triz/">TRIZ for Digital Systems</a></li><li><a href="/skill-hub/problem-solving-operations/release-readiness-working-skill/">Release Readiness</a></li></ul>
<h2>Further reading</h2>
<p>For technical decisions, Google Cloud's <a href="https://docs.cloud.google.com/architecture/architecture-decision-records">architecture decision record overview</a> describes capturing context, alternatives, and decision history. This page is a general facilitation method; the organisation's governance determines who can decide.</p>
</article>
