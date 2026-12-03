---
layout: default
title: "Research — Source-Backed Signals for SAP, AI, Data, and Integration"
description: "Engineering studies, reproducible experiments and cited research signals across documentation, enterprise AI, SAP, data and integration. Noindex working area."
permalink: /research/
status: draft
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-03
hide_global_cta: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li aria-current="page">Research</li>
  </ol>
</nav>

<div class="research-canvas hub-canvas hub-canvas--research">
  <header class="research-canvas__hero" data-reveal>
    <div class="research-canvas__hero-copy">
      <p class="research-canvas__eyebrow">Research / working evidence</p>
      <h1>Track the decision<br />before the programme starts.</h1>
      <p>Source-backed signals for SAP operations, AI, data, and integration. The material is for orientation and comparison—not a recommendation or a substitute for landscape-specific validation.</p>
      <a class="research-canvas__button" href="#research-inventory">Open the research inventory <span class="material-symbols-outlined" aria-hidden="true">arrow_downward</span></a>
    </div>
    <figure class="hub-canvas__visual">
      <img src="/assets/img/hubs/research-signal-field.webp" alt="Many weak research signals passing through comparison into a few stronger decision lines." width="1728" height="1024" decoding="async" fetchpriority="high" />
      <figcaption>Signal → comparison → verified guidance</figcaption>
    </figure>
    <div class="research-canvas__signal" aria-label="Research inventory: four watchlists, four comparisons, and four briefs">
      <p>Signal collections</p>
      <div class="research-canvas__signal-line"><span>01</span><strong>4</strong><small>Watchlists</small></div>
      <div class="research-canvas__signal-line"><span>02</span><strong>4</strong><small>Comparisons</small></div>
      <div class="research-canvas__signal-line"><span>03</span><strong>4</strong><small>Briefs</small></div>
      <em>All pages are draft and noindex.</em>
    </div>
  </header>

  <section class="research-canvas__boundary" data-reveal aria-label="Research boundary">
    <span class="material-symbols-outlined" aria-hidden="true">verified_user</span>
    <p><strong>Working evidence layer.</strong> Claims are cited and sources are rated for confidence. Material moves to the Atlas only after verification and review.</p>
    <a href="/atlas/">Open the Knowledge Atlas <span class="material-symbols-outlined" aria-hidden="true">arrow_forward</span></a>
  </section>

  <section class="research-canvas__inventory" id="research-inventory" data-reveal>
    <header>
      <p class="research-canvas__eyebrow">Research inventory</p>
      <h2>Choose the type of decision support.</h2>
      <p>Each route keeps a different question visible: what is changing, which option fits, or what needs a closer look.</p>
    </header>

    <section aria-labelledby="original-studies-title">
      <h3 id="original-studies-title">Original engineering studies</h3>
      <p>Working investigations with explicit methods, runnable examples and measured limits. Experimental findings remain separate from independently reviewed guidance.</p>
      <div class="research-route-list">
        <a href="/research/documentation-as-a-system/"><span>01</span><strong>Documentation as a System</strong><small>Structured Markdown, compact task views and change detection: a cross-domain synthetic benchmark with published inputs, results and trade-offs.</small></a>
        <a href="/lab/documentation-workbench/"><span>02</span><strong>Documentation Workbench</strong><small>Explore a rule, its scope and evidence. Change a condition, inspect the result and export a Markdown reference.</small></a>
        <a href="/research/executable-knowledge-architecture/"><span>03</span><strong>Documentation that can be checked</strong><small>A companion experiment: shared lexical retrieval, five context views, 42 evidence tasks and explicit budget limits.</small></a>
        <a href="/lab/documentation-contracts/"><span>04</span><strong>Documentation Contract Lab</strong><small>Edit and import fact records, inspect their evidence, and export complete context views under a byte budget.</small></a>
      </div>
    </section>

    <div class="research-selector" role="tablist" aria-label="Research types">
      <button type="button" role="tab" id="research-watchlists-tab" aria-controls="research-watchlists" aria-selected="true" data-research-target="research-watchlists"><span>01</span> Watchlists</button>
      <button type="button" role="tab" id="research-comparisons-tab" aria-controls="research-comparisons" aria-selected="false" tabindex="-1" data-research-target="research-comparisons"><span>02</span> Comparisons</button>
      <button type="button" role="tab" id="research-briefs-tab" aria-controls="research-briefs" aria-selected="false" tabindex="-1" data-research-target="research-briefs"><span>03</span> Briefs</button>
    </div>

    <div class="research-panels">
      <section class="research-panel is-active" id="research-watchlists" role="tabpanel" aria-labelledby="research-watchlists-tab">
        <header><p class="research-canvas__eyebrow">Watchlists</p><h3>What needs monitoring</h3><p>Running trackers for fast-moving domains. Updated when primary sources change.</p></header>
        <div class="research-route-list">
          <a href="/research/watchlists/sap-business-ai-joule/"><span>01</span><strong>SAP Business AI and Joule</strong><small>SAP's AI copilot, Joule agents, embedded AI scenarios, and the Business AI stack on BTP.</small><i class="material-symbols-outlined" aria-hidden="true">arrow_forward</i></a>
          <a href="/research/watchlists/agentic-ams/"><span>02</span><strong>Agentic AMS</strong><small>AI agents for IT operations, incident triage, and application management services.</small><i class="material-symbols-outlined" aria-hidden="true">arrow_forward</i></a>
          <a href="/research/watchlists/enterprise-integration-architecture/"><span>03</span><strong>Enterprise Integration Architecture</strong><small>SAP Integration Suite, event mesh, API management, and cloud-to-on-premise connectivity.</small><i class="material-symbols-outlined" aria-hidden="true">arrow_forward</i></a>
          <a href="/research/watchlists/data-mesh-event-driven-architecture/"><span>04</span><strong>Data Mesh and Event-Driven Architecture</strong><small>Data mesh principles, event-driven patterns, CloudEvents, AsyncAPI, and modern data architecture.</small><i class="material-symbols-outlined" aria-hidden="true">arrow_forward</i></a>
        </div>
      </section>

      <section class="research-panel" id="research-comparisons" role="tabpanel" aria-labelledby="research-comparisons-tab" hidden>
        <header><p class="research-canvas__eyebrow">Comparisons</p><h3>Where an option needs a boundary</h3><p>Structured comparisons for architecture and tooling decisions.</p></header>
        <div class="research-route-list">
          <a href="/research/comparisons/sap-integration-suite-vs-eda/"><span>01</span><strong>SAP Integration Suite vs Event-Driven Architecture</strong><small>When to use SAP's managed iPaaS versus native event mesh, Kafka, or custom EDA.</small><i class="material-symbols-outlined" aria-hidden="true">arrow_forward</i></a>
          <a href="/research/comparisons/sap-mdg-vs-custom-mdm-knowledge-graph/"><span>02</span><strong>SAP MDG vs Custom MDM / Knowledge Graph Layer</strong><small>Central governance with MDG versus decentralized knowledge graphs and custom master data layers.</small><i class="material-symbols-outlined" aria-hidden="true">arrow_forward</i></a>
          <a href="/research/comparisons/joule-sap-business-ai-vs-general-enterprise-agents/"><span>03</span><strong>Joule / SAP Business AI vs General Enterprise Agents</strong><small>SAP's embedded AI approach compared to Microsoft Copilot, Salesforce Agentforce, and general agent platforms.</small><i class="material-symbols-outlined" aria-hidden="true">arrow_forward</i></a>
          <a href="/research/comparisons/data-mesh-vs-lakehouse-vs-knowledge-graph/"><span>04</span><strong>Data Mesh vs Lakehouse vs Knowledge Graph</strong><small>Three approaches to enterprise data architecture: decentralization, centralization, and semantic linking.</small><i class="material-symbols-outlined" aria-hidden="true">arrow_forward</i></a>
        </div>
      </section>

      <section class="research-panel" id="research-briefs" role="tabpanel" aria-labelledby="research-briefs-tab" hidden>
        <header><p class="research-canvas__eyebrow">Briefs</p><h3>What needs a closer look</h3><p>Focused research briefs on emerging patterns with cited evidence.</p></header>
        <div class="research-route-list">
          <a href="/research/briefs/ai-agents-for-ams-incident-triage/"><span>01</span><strong>AI Agents for AMS Incident Triage</strong><small>How agentic AI is being applied to SAP AMS incident classification, routing, and first-pass resolution.</small><i class="material-symbols-outlined" aria-hidden="true">arrow_forward</i></a>
          <a href="/research/briefs/mcp-and-enterprise-tool-use/"><span>02</span><strong>MCP and Enterprise Tool Use</strong><small>Model Context Protocol as a standard for connecting AI agents to enterprise tools and data.</small><i class="material-symbols-outlined" aria-hidden="true">arrow_forward</i></a>
          <a href="/research/briefs/knowledge-graphs-for-support-memory/"><span>03</span><strong>Knowledge Graphs for Support Memory</strong><small>Using graph databases and semantic layers to build persistent, queryable operational memory for support teams.</small><i class="material-symbols-outlined" aria-hidden="true">arrow_forward</i></a>
          <a href="/research/briefs/event-driven-integration-for-sap-landscapes/"><span>04</span><strong>Event-Driven Integration for SAP Landscapes</strong><small>Business events, Event Mesh, and CloudEvents as integration patterns for S/4HANA and satellite systems.</small><i class="material-symbols-outlined" aria-hidden="true">arrow_forward</i></a>
        </div>
      </section>
    </div>
  </section>

  <section class="research-canvas__method" data-reveal>
    <div><p class="research-canvas__eyebrow">Method</p><h2>What happens before a finding becomes public guidance.</h2></div>
    <ol>
      <li><span>01</span><strong>Track</strong><p>Record the signal and source quality.</p></li>
      <li><span>02</span><strong>Compare</strong><p>Test its relevance against operating constraints.</p></li>
      <li><span>03</span><strong>Verify</strong><p>Move durable findings into reviewed Atlas material.</p></li>
    </ol>
  </section>

  <div class="research-canvas__support" data-reveal>
    {% include atlas/author-block.html %}
    {% include atlas/disclaimer.html %}
  </div>
</div>
