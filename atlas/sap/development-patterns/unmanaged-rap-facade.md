---
layout: default
title: "Unmanaged RAP Facade | SAP Development Patterns"
description: "Evaluate an unmanaged RAP façade around existing ABAP business logic, including transaction, buffer and locking boundaries."
permalink: /atlas/sap/development-patterns/unmanaged-rap-facade/
author: "Dzmitryi Kharlanau"
status: reviewed
verified: true
review_method: agent_source_review
level: 2
robots: index,follow
sitemap: true
last_reviewed: 2026-12-13
last_modified_at: 2026-12-13
content_updated_at: 2026-12-13
search_intent: "When can unmanaged RAP expose existing ABAP business logic safely?"
hide_global_cta: true
tags:
  - sap
  - abap
  - software-architecture
  - design-patterns
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>
  <li><a href="/">Home</a></li><li><a href="/atlas/">Atlas</a></li><li><a href="/atlas/sap/">SAP</a></li>
  <li><a href="/atlas/sap/development-patterns/">Development Patterns</a></li><li aria-current="page">Unmanaged RAP Facade</li>
</ol></nav>
<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">SDP-09 · RAP · Architecture vocabulary</p>
    <h1>Unmanaged RAP Facade</h1>
    <p class="note-subtitle">Modernize the service contract around proven transactional logic without rewriting the engine first.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>
  <div class="note-body">
    <h2>The situation</h2>
    <p>A mature business transaction must be exposed as OData, but it has its own persistence process and cannot be converted to managed RAP without duplicate state or changed semantics.</p>
    <h2>The mental model</h2>
    <pre><code>RAP BO contract → developer-implemented buffer and save logic → compatible legacy API</code></pre>
    <p><strong>Use when:</strong> Legacy business logic exposed as RAP when managed persistence is unsuitable and the target API's transaction behavior permits integration.</p>
    <h2>How to apply it</h2>
    <ol>
<li>Identify the actual legacy transaction owner, lock and save contract before writing behavior handlers.</li>
<li>Implement the unmanaged RAP operations and buffering according to RAP BO contract and save sequence.</li>
<li>Map legacy errors to the applicable RAP response structures and verify the transaction guarantees actually supported by the legacy API.</li>
<li>Write integration tests for failed saves, repeated requests, concurrency and authorization.</li>
</ol>
    <h2>A small SAP example</h2>
    <p>A synthetic posting process has a proven internal engine. A RAP façade offers a modern contract but does not create a second table to 'mirror' the posting.</p>
    <p><strong>Implementation sketch</strong> — conceptual only. This is not a compiled SAP sample, an API availability guarantee, or a production-ready implementation.</p>
    <pre><code>EML / service request
  → unmanaged RAP handler
  → developer-implemented transactional buffer and save logic
  → compatible legacy API under the RAP transaction contract</code></pre>
    <p>In an unmanaged business object, the application developer implements the transactional buffer and required behavior. This differs from a managed business object with an unmanaged save implementation. A legacy API may own business validation or persistence logic, but it must not independently end a transaction in conflict with the RAP contract. Availability of a compatible API and its release status must be established for the target system.</p>
    <h2>Example decision</h2>
    <p>Suppose an existing posting API performs its own commit and cannot be changed. An unmanaged RAP wrapper does not remove that conflict. Investigate a supported transaction-compatible interface or another architecture; do not claim atomicity until the actual implementation passes failure, concurrency and rollback tests. This is a hypothetical decision, not evidence that a particular SAP API is compatible.</p>
    <h2>Say it in a design review</h2>
    <blockquote><p>Consider an unmanaged RAP façade only after proving that the supported API, locks, buffer and save sequence can satisfy the required transaction contract.</p></blockquote>
    <h2>Trade-offs and failure modes</h2>
    <p><strong>Watch for:</strong> Do not call APIs that perform uncontrolled COMMIT WORK inside an incompatible RAP save sequence. Confirm supported integration points and LUW behavior.</p>
    <p><strong>Choose differently when:</strong> For suitable custom-owned persistence, evaluate managed RAP and its supported save options before implementing an unmanaged provider. Compare the required behavior, release support and test effort for the actual application.</p>
    <p>External calls and separately committed systems do not become atomic merely because they are invoked from a RAP handler. Define compensation or reconciliation where needed, and test failure paths at the real transaction boundaries.</p>
    <h2>Acceptance question</h2>
    <p>Who commits? Where are locks acquired? Can a failed legacy call be reflected without partial saves?</p>
    <h2>References and scope</h2>
    <p>These are independent architecture explanations. Vendor sources establish platform capabilities; the design recommendation is a synthesis that still requires release, security and transaction-boundary verification in your own landscape.</p>
    <ul><li><a href="https://help.sap.com/docs/abap-cloud/abap-rap/rap-business-object-contract">RAP Business Object Contract — SAP Help</a></li>
<li><a href="https://help.sap.com/docs/abap-cloud/abap-rap/rap-transactional-model-and-sap-luw">RAP transactional model and SAP LUW — SAP Help</a></li>
<li><a href="https://help.sap.com/docs/abap-cloud/abap-rap/unmanaged-save">Unmanaged save in a managed business object — SAP Help</a></li>
<li><a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/fc4c71aa50014fd1b43721701471913d/f6cb3e3402694f5585068e5e5161a7c1.html">Developing Unmanaged Transactional Apps — SAP Help</a></li></ul>
    <h2>Continue the design</h2>
    <ul><li><a href="/atlas/sap/rap/">SAP RAP overview</a></li>
<li><a href="/atlas/sap/development-patterns/managed-rap-business-object/">SDP-08 · Managed RAP Business Object</a></li>
<li><a href="/atlas/sap/development-patterns/released-api-boundary/">SDP-07 · Released API Boundary (Clean Core)</a></li><li><a href="/atlas/sap/development-patterns/design-review/">Design-review template</a></li></ul>
    <p><a href="/atlas/sap/development-patterns/">← Back to the Pattern Library</a></p>
  </div>
</article>
{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
