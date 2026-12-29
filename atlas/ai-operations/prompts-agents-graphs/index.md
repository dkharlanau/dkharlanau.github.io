---
layout: default
title: "Enterprise AI Architecture: Workflows, Agents, and Graphs"
description: "Choose a starting point for enterprise AI architecture: prompts, bounded agents, retrieval, graph representations, and operational verification."
permalink: /atlas/ai-operations/prompts-agents-graphs/
atlas_section: ai-operations
domain: Enterprise AI architecture
subdomain: Agentic systems and domain intelligence
concept_type: knowledge cluster
status: reviewed
verified: true
review_method: agent_source_review
level: 2
search_intent: "How to choose enterprise AI workflows, agents, retrieval and graph models"
last_reviewed: 2026-12-12
last_modified_at: 2026-12-12
author: Dzmitryi Kharlanau
robots: index,follow
sitemap: true
tags:
  - enterprise-ai
  - agents
  - workflow-graphs
  - knowledge-graphs
  - operational-intelligence
  - decision-intelligence
  - system-one-models
  - sap
related:
  - /atlas/ai-operations/ai-agent-for-sap-support/
  - /atlas/ai-operations/authorization-aware-ai-for-sap/
  - /atlas/ai-operations/ai-ready-process-documentation/
  - /atlas/ai-operations/prompts-agents-graphs/system-one-models-jev/
  - /atlas/ai-operations/prompts-agents-graphs/context-graph-runtime/
  - /atlas/automation/operational-memory-for-sap-ams/
content_model: "landing_page"
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/ai-operations/">AI Operations</a></li>
    <li aria-current="page">Prompts → Agents → Graphs</li>
  </ol>
</nav>

<section class="section atlas-hero">
  <p class="eyebrow">Enterprise AI architecture · Reading guide</p>
  <h1>Enterprise AI architecture: workflows, agents, and graphs</h1>
  <p class="lead">Choose the evidence and control a task needs. A prompt, a workflow, a model-directed tool loop and a graph answer different questions; one system may use several of them.</p>
</section>

<section class="section">
  <div class="section-shell section-shell--flat">
    <h2>Start with the decision</h2>
    <p>A fixed validation may need ordinary code. A policy question may need retrieval of the version applicable to its date. An investigation may benefit from choosing the next authorized read based on evidence. A write needs its own authority, failure handling and outcome check. Add complexity when it addresses a measured gap; these are choices, not stages every project must follow.</p>
    <p>For example, a Business Partner mismatch can reflect an undelivered update, a later write or a stale read. A model's plausible explanation does not choose among them without source and target evidence. The fictional case below shows how to separate those possibilities.</p>
  </div>
</section>

<section class="section">
  <header class="section-heading"><h2>Choose a guide</h2></header>
  <div class="atlas-card-grid atlas-card-grid--ai-business">
    <a class="atlas-card" href="/atlas/ai-operations/prompts-agents-graphs/architecture-selection-guide/">
      <h3>Choose an architecture</h3><p>Compare rules, a model call, workflows, retrieval, agents and relationship models against a specific task.</p><span class="link-arrow">Open the decision guide</span>
    </a>
    <a class="atlas-card" href="/labs/ai-ready/engineering/prompt-context/">
      <h3>Design prompts and context</h3><p>Separate instructions from evidence and permissions; evaluate what happens when context is missing or hostile.</p><span class="link-arrow">Review the prompt boundary</span>
    </a>
    <a class="atlas-card" href="/labs/ai-ready/agent-architecture/">
      <h3>Bound an agent workflow</h3><p>Set tool permissions, stop conditions, state and verification for an investigation or proposed action.</p><span class="link-arrow">Explore agent architecture</span>
    </a>
    <a class="atlas-card" href="/atlas/ai-operations/prompts-agents-graphs/system-one-models-jev/">
      <h3>Evaluate typed decisions</h3><p>Understand Jev's documented output types and test decision quality before using scores in a workflow.</p><span class="link-arrow">Review the bounded decision</span>
    </a>
    <a class="atlas-card" href="/atlas/ai-operations/prompts-agents-graphs/three-graphs/">
      <h3>Distinguish graph purposes</h3><p>Compare execution paths, domain relationships and provenance; a graph diagram does not enforce its own controls.</p><span class="link-arrow">Compare graph types</span>
    </a>
    <a class="atlas-card" href="/atlas/ai-operations/prompts-agents-graphs/context-graph-runtime/">
      <h3>Select request-specific evidence</h3><p>Consider live, synchronized and derived sources under freshness and access constraints.</p><span class="link-arrow">Design context selection</span>
    </a>
    <a class="atlas-card" href="/atlas/ai-operations/prompts-agents-graphs/sap-business-partner-change-case/">
      <h3>Investigate a fictional SAP mismatch</h3><p>Trace source and target evidence and distinguish a replication failure from a later overwrite.</p><span class="link-arrow">Work through the case</span>
    </a>
    <a class="atlas-card" href="/labs/ai-ready/evals-reliability/">
      <h3>Evaluate the complete path</h3><p>Test retrieval, decisions, permissions, uncertainty and operational outcomes against a baseline.</p><span class="link-arrow">Plan the evaluation</span>
    </a>
  </div>
</section>

<section class="section">
  <div class="note-body">
    <h2>Terminology and scope</h2>
    <p>In <a href="https://www.anthropic.com/research/building-effective-agents">Anthropic's terminology</a>, a workflow follows predefined code paths while an agent lets a model direct parts of its process and tools. Other teams use these words differently. A knowledge graph can represent domain relationships; an execution graph can represent control paths. Neither representation by itself establishes truth, permissions or successful recovery.</p>
    <p>Some authors use <em>context graph</em> for request-time evidence selection, while others emphasize decision history. The linked context guide identifies those perspectives rather than treating either as a universal standard. Product-specific capabilities and the fictional SAP case must be checked against the target landscape. Sources and limitations are recorded in the linked guides; this hub is a navigation and decision aid, not a claim that every layer is required.</p>
  </div>
</section>

{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}