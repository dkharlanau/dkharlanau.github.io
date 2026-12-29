---
layout: default
title: "Architecture Design Review — SAP Pattern Vocabulary"
description: "A practical architecture decision record and discussion guide for SAP development and integration reviews."
permalink: /atlas/sap/development-patterns/design-review/
author: "Dzmitryi Kharlanau"
status: reviewed
verified: true
review_method: agent_source_review
robots: index,follow
sitemap: true
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
level: 2
search_intent: "How to run an SAP architecture design review and document decisions"
hide_global_cta: true
tags:
  - sap
  - abap
  - software-architecture
  - design-patterns
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/atlas/">Atlas</a></li><li><a href="/atlas/sap/development-patterns/">Development Patterns</a></li><li aria-current="page">Design Review</li></ol></nav>
<article class="section note-detail atlas-page">
<header class="note-header"><p class="eyebrow">SAP Development Pattern Library · Working agreement</p><h1>Architecture Design Review — SAP Pattern Vocabulary</h1><p class="note-subtitle">A pattern name should speed up reasoning, not replace it.</p><div class="atlas-pill-row">{% include atlas/status-badge.html %}</div></header>
<div class="note-body">
<h2>A useful review comment</h2>
<blockquote><p>"Use <strong>SDP-05 Delta-Aware Merge</strong> at the inbound boundary. For this IDoc contract, unchanged fields may be suppressed, so raw structure assignment risks overwriting valid target data. First normalize keys, interpret MSGFN where present under this message type’s rules, and write only explicitly allowed fields. Reject unrecognized message operations. Test changed, unchanged-carrier, delete and replay scenarios."</p></blockquote>
<h2>A weak comment</h2>
<blockquote><p>"Please apply a design pattern and make the code clean."</p></blockquote>
<p>The first comment names a shared model, its reason, a concrete implementation boundary and observable tests. The second gives the developer no decision information.</p>
<h2>Copy this architecture decision record</h2>
<pre><code>Decision ID: ADR-000
Status: [proposed / accepted / superseded]
Context: [business problem, trigger, existing process]
Systems / edition: [S/4 Public, Private, on-prem, BTP]
Transaction owner: [where state is committed]
Pattern: [SDP-ID + canonical name]
Decision: [what moves where, and why]
Alternatives and trade-offs: [including a credible alternative and why it was not chosen]
Consequences: [costs, risks and operational obligations]
Interfaces and data contract: [inputs, outputs, mapping]
Failure and replay model: [errors, retries, duplication]
Security and release checks: [roles, released APIs, ATC]
Acceptance tests: [happy path, negative, concurrency, rollback]
Evidence: [vendor docs, design/test links]
Owner and review date: [...]
Supersedes / superseded by: [decision links, if applicable]
</code></pre>
<p>Record a proposal before the review, name the decision owner, and record the outcome and unresolved risks afterward. When circumstances change, link a new decision to the old one so the reasoning remains visible. An accepted ADR records a choice; it does not prove that an implementation passed its tests.</p>
<h2>Five questions that reveal a real architecture</h2>
<ol>
<li><strong>Ownership:</strong> Who owns the business object, data and commit?</li>
<li><strong>Boundary:</strong> What can change independently, and what is the stable contract?</li>
<li><strong>Variation:</strong> Is the next requirement a new algorithm, a new configuration row or a new interface?</li>
<li><strong>Failure:</strong> What happens after a timeout, duplicate delivery, partial save or stale read?</li>
<li><strong>Proof:</strong> What test or operational signal would demonstrate the design is wrong?</li>
</ol>
<h2>Use names precisely</h2>
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Pattern terminology">
<table class="study-table__table"><thead><tr><th scope="col">Term</th><th scope="col">Means</th><th scope="col">Does not mean</th></tr></thead><tbody>
<tr><td>Strategy</td><td>Interchangeable algorithms through a common contract</td><td>Any customizing table</td></tr>
<tr><td>Repository</td><td>Persistence/access abstraction for a consumer</td><td>A universal generic SELECT wrapper</td></tr>
<tr><td>RAP Managed BO</td><td>Framework-managed transactional persistence within RAP</td><td>Any new OData service</td></tr>
<tr><td>CAP Service Facade</td><td>Consumer-specific service projection and behavior</td><td>A copy of the ERP database</td></tr>
<tr><td>Idempotent Consumer</td><td>Safe handling of repeated business intent</td><td>Global exactly-once delivery</td></tr>
<tr><td>Outbox</td><td>Durable event intent tied to local state transaction</td><td>Arbitrary post-commit HTTP call</td></tr>
</tbody></table></div>
<h2>Scope and sources</h2>
<p>This is a working template, not an SAP-mandated review process. <a href="https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html">AWS guidance on architecture decision records</a> describes recording context, decisions and consequences. For ABAP Cloud, check the actual system’s API release state and applicable contract using <a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/b5670aaaa2364a29935f40b16499972d/ef0301f6b908409c8e0802270a96a316.html">SAP’s released API guidance</a>; the template is not a substitute for those checks.</p>
<h2>Try the method</h2>
<p>Review a synthetic inbound customer update with multiple organization keys and optional fields. Choose between Strategy and Decision Table for a country-specific rule; identify the ACL boundary; specify Delta-Aware Merge; then design Idempotent Consumer and replay. If the request becomes a new S/4-owned transactional UI, decide whether Managed RAP is appropriate. If the capability must combine several systems, evaluate CAP and its transaction boundary. Note how changing one requirement can change the pattern selection.</p>
<h2>Related guides</h2>
<p>Start with the <a href="/atlas/sap/development-patterns/delta-aware-merge/">delta-aware merge</a>, <a href="/atlas/sap/development-patterns/idempotent-consumer/">idempotent consumer</a> and <a href="/atlas/sap/development-patterns/transactional-outbox/">transactional outbox</a> guides for concrete failure questions.</p>
<p><a href="/atlas/sap/development-patterns/">← Browse the pattern library</a></p>
</div></article>
{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
