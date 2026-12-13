---
layout: default
title: "Anti-Corruption Layer (ACL) | SAP Development Patterns"
description: "Translate legacy or external meanings once, before they reach core rules. Practical SAP ABAP, RAP, CAP architecture pattern."
permalink: /atlas/sap/development-patterns/anti-corruption-layer/
author: "Dzmitryi Kharlanau"
status: reviewed
verified: true
review_method: agent_source_review
robots: index,follow
sitemap: true
last_modified_at: 2026-12-13
last_reviewed: 2026-12-13
level: 2
search_intent: "How to use an anti-corruption layer to translate external SAP data safely"
hide_global_cta: true
tags:
  - sap
  - abap
  - software-architecture
  - design-patterns
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>
  <li><a href="/">Home</a></li><li><a href="/atlas/">Atlas</a></li><li><a href="/atlas/sap/">SAP</a></li>
  <li><a href="/atlas/sap/development-patterns/">Development Patterns</a></li><li aria-current="page">Anti-Corruption Layer (ACL)</li>
</ol></nav>
<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">SDP-04 · ABAP OO · Architecture vocabulary</p>
    <h1>Anti-Corruption Layer (ACL)</h1>
    <p class="note-subtitle">Translate legacy or external meanings once, before they reach core rules.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>
  <div class="note-body">
    <h2>The situation</h2>
    <p>A source has sales organization A100, the target uses B200, and business partners are identified differently. Raw external identifiers leak into every validation and update method.</p>
    <h2>The mental model</h2>
    <pre><code>External contract → validated mapping adapter → canonical domain model → target adapter</code></pre>
    <p><strong>Use when:</strong> IDoc migration, system-to-system extensions, BTP side-by-side apps, remote SAP APIs and value mapping with different vocabulary.</p>
    <h2>How to apply it</h2>
    <ol>
<li>Define an internal model with names and keys owned by the domain. It can be independent of both sender and target; if the target model is deliberately reused, document that coupling instead.</li>
<li>Translate identifiers, enumerations, units and field semantics at the inbound boundary.</li>
<li>Represent unmapped and ambiguous values as errors or explicit review outcomes, never as silent defaults.</li>
<li>Record the source system, message identifier and mapping version so an authorized operator can investigate or replay the decision. Retain payloads only under the applicable access and retention rules.</li>
</ol>
    <h2>A small SAP example</h2>
    <p>A synthetic customer feed carries a legacy distribution channel code. The inbound ACL maps it to an internal channel meaning and records which mapping version was applied. Suppose the incoming code is Z1 and the approved mapping gives the domain value WHOLESALE: domain rules receive WHOLESALE, while a target adapter may translate it to channel 10 for a particular target. The trace associates these decisions with their mapping versions. An unknown code stops the update for review; it must not become WHOLESALE by default. Whether a replay uses the original mapping or a newer approved mapping is an explicit operational decision.</p>
    <p><strong>Implementation sketch</strong> — conceptual only. This is not a compiled SAP sample, an API availability guarantee, or a production-ready implementation.</p>
    <pre><code>source message → parse → schema checks → value mapping → canonical CustomerChange
                                                   ↓
                                       policy + target API</code></pre>
    <h2>Checks before release</h2>
    <p>For changes across producers and consumers, use the <a href="/skill-hub/problem-solving-operations/integration-contract-change-review-working-skill/">integration contract change review</a> to plan compatibility and rollout.</p>
    <p>Test a known value, an unknown value and an ambiguous mapping for each source and effective date. Check units and identifier scope, not just field names. A mapping change can alter business meaning even when the interface shape stays the same; have the business owner approve it. Use a correlation ID in operational logs and limit sensitive payload access.</p>
    <h2>Say it in a design review</h2>
    <blockquote><p>Put an Anti-Corruption Layer in front of the domain; source-system codes must not control downstream business rules.</p></blockquote>
    <h2>Trade-offs and failure modes</h2>
    <p><strong>Watch for:</strong> An ACL is not a reason to copy an entire legacy schema into a new platform. It is a translation boundary with explicit ownership. It adds maintenance and potentially latency, and it cannot make a distributed update atomic or compensate for an unavailable source.</p>
    <p><strong>Choose differently when:</strong> If both sides share a stable published contract and terminology, a lightweight adapter may be sufficient.</p>
    <h2>Acceptance question</h2>
    <p>Can a sender-side mapping change be implemented without touching the rule engine?</p>
    <h2>References and scope</h2>
    <p>These are independent architecture explanations. Vendor sources establish platform capabilities; the design recommendation is a synthesis that still requires release, security and transaction-boundary verification in your own landscape.</p>
    <ul><li><a href="https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer">Anti-Corruption Layer pattern — Microsoft Architecture Center</a></li>
<li><a href="https://cap.cloud.sap/docs/guides/services/consuming-services">CAP consuming remote services — SAP CAP documentation</a></li>
<li><a href="https://help.sap.com/saphelp_em900/helpdata/en/4a/66efbfcbff260be10000000a42189b/content.htm">Processing Inbound Master Data — SAP Help</a></li>
<li><a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/b5670aaaa2364a29935f40b16499972d/ef0301f6b908409c8e0802270a96a316.html">Working with ABAP for Cloud Development and Released APIs — SAP Help</a></li></ul>
    <h2>Continue the design</h2>
    <ul><li><a href="/atlas/sap/development-patterns/delta-aware-merge/">SDP-05 · Delta-Aware Merge / Patch Semantics</a></li>
<li><a href="/atlas/sap/development-patterns/strategy-policy/">SDP-02 · Strategy / Policy Resolver</a></li><li><a href="/atlas/sap/development-patterns/design-review/">Design-review template</a></li></ul>
    <p><a href="/atlas/sap/development-patterns/">← Back to the Pattern Library</a></p>
  </div>
</article>
{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
