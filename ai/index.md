---
layout: default
reader_directory: true
content_model: landing_page
title: "AI Routing Hub — Knowledge, Practice and Engineering Tools"
permalink: /ai/
description: "Find SAP knowledge, practice, executable enterprise tools and AI experiments. Human and machine routes preserve review and publication boundaries."
last_modified_at: 2026-12-29
machine_readable:
  - /ai/focus-map.json
  - /ai/rag/decisions.json
  - /ai/verified-pages.json
  - /ai/skill-map.json
hide_global_cta: true
tags:
  - sap-learning
  - enterprise-engineering
  - ai-discovery
  - agent-ready-web-profile
---

<div class="library-directory">
  <nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/" data-open-same-tab="true">Home</a></li><li aria-current="page">AI sources</li></ol></nav>
  <header class="library-directory__intro">
    <h1>Data sources for AI agents</h1>
    <p>Start with the <a href="/ai/site-profile.json">site profile</a> to map the library, tools and datasets. Use the <a href="/entities/">entity directory</a> to connect topics across sections. The <a href="/llms.txt">LLMs manifest</a> explains what agents can use.</p>
  </header>
  <section class="library-directory__section" id="ai-primary-routes" aria-labelledby="ai-primary-routes-title">
    <h2 id="ai-primary-routes-title">Explore the site</h2>
    <ul class="research-route-list research-route-list--directory" role="list">
{% for direction in site.data.site_focus.directions %}
            <li><a href="{{ direction.human_entry }}" data-open-same-tab="true"><strong>{{ direction.label | escape }}</strong><small>{{ direction.job_to_be_done | escape }}</small></a></li>
      {% endfor %}
    </ul>
  </section>
  <section class="library-directory__section" id="ai-source-indexes" aria-labelledby="ai-source-indexes-title">
    <h2 id="ai-source-indexes-title">Source indexes</h2>
    <ul class="research-route-list research-route-list--directory" role="list">
            <li><a href="/ai/site-profile.json" data-open-same-tab="true"><strong>Agent-Ready Web Profile</strong><small>Canonical inventory of web, data, retrieval, Agent Skills, MCP, identity and trust surfaces for the personal lab.</small></a></li>
            <li><a href="/ai/focus-map.json" data-open-same-tab="true"><strong>Two-focus routing map</strong><small>Routes to Knowledge &amp; Practice or AI &amp; Engineering Lab and distinguishes reviewed search entry points from draft and noindex navigation.</small></a></li>
            <li><a href="/ai/markdown-clusters.json" data-open-same-tab="true"><strong>Markdown cluster index</strong><small>Structure and retrieval eligibility across AI, course, AMS, Atlas, Skill Hub, datasets, tools and research pages.</small></a></li>
            <li><a href="/ai/skill-map.json" data-open-same-tab="true"><strong>Choose an agent workflow</strong><small>Trace a missing IDoc, review a migration or test an assistant. Each workflow names its inputs, skills and expected result.</small></a></li>
            <li><a href="/ai/verified-pages.json" data-open-same-tab="true"><strong>Check a source before citing it</strong><small>Find the original page and its review status. Read the linked section to check the scope and exceptions.</small></a></li>
            <li><a href="/ai/rag/decisions.json" data-open-same-tab="true"><strong>Find a passage for a decision</strong><small>Match a question to an article section. Only the excerpt is a quotation. The practice case and its alternatives are fictional.</small></a></li>
            <li><a href="/ai/discovery-map.json" data-open-same-tab="true"><strong>Specialist discovery map</strong><small>Routes a narrower SAP problem after the knowledge-versus-engineering choice is known.</small></a></li>
            <li><a href="/llms.txt" data-open-same-tab="true"><strong>LLMs manifest</strong><small>Knowledge and engineering routes, preferred retrieval sequence, trust links and publication-state guidance.</small></a></li>
    </ul>
  </section>
  <section class="library-directory__section" id="ai-supporting" aria-labelledby="ai-supporting-title">
    <h2 id="ai-supporting-title">Supporting files and references</h2>
    <ul class="research-route-list research-route-list--directory" role="list">
<li><a href="/ai/resume.yml" data-open-same-tab="true"><strong>Resume / YAML</strong><small>Role fit, delivery scope, problem domains and structured skills.</small></a></li>
            <li><a href="/ai/professional-intelligence.json" data-open-same-tab="true"><strong>Professional intelligence contract</strong><small>Readiness dimensions, decision chain, evidence levels, pressure routes and privacy boundaries for SAP Lead preparation.</small></a></li>
            <li><a href="/ai/principles.json" data-open-same-tab="true"><strong>Consulting principles</strong><small>Operating heuristics for SAP AMS improvement, support knowledge, architecture and change design.</small></a></li>
            <li><a href="/datasets/manifest.json" data-open-same-tab="true"><strong>Dataset manifest</strong><small>Published data material for AMS, agentic tooling and governance work.</small></a></li>
            <li><a href="/ai/public-portfolio.json" data-open-same-tab="true"><strong>Public project map</strong><small>Machine-readable project projection with explicit roles, verification boundaries and public entry points.</small></a></li>
            <li><a href="/about/" data-open-same-tab="true"><strong>Profile page</strong><small>Canonical human page for identity, expertise, credentials and reference checks.</small></a></li>
            <li><a href="/publications/" data-open-same-tab="true"><strong>Publication register</strong><small>Public articles, SAP technical notes, architecture writing and reusable knowledge surfaces.</small></a></li>
            <li><a href="/lab/toolkit.json" data-open-same-tab="true"><strong>Enterprise Engineering Toolkit manifest</strong><small>Tool purposes, browser or CLI entry points, quick runs and source repositories from the same data as the executable toolkit.</small></a></li>
            <li><a href="/agent-tools/" data-open-same-tab="true"><strong>Agent tools</strong><small>Public agent-facing tools and contracts where a task needs a more specific machine interface.</small></a></li>
    </ul>
  </section>
  <section class="library-directory__section" id="ai-topics" aria-labelledby="ai-topics-title">
    <h2 id="ai-topics-title">Search by topic</h2>
    <ul class="research-route-list research-route-list--directory" role="list">
{% for intent in site.data.discovery_map.intents %}
            <li><a href="{{ intent.permalink }}" data-open-same-tab="true"><strong>{{ intent.title }}</strong><small>{{ intent.summary }}</small></a></li>
      {% endfor %}
    </ul>
  </section>
<p class="library-directory__end">See the <a href="/trust/" data-open-same-tab="true">Trust Center</a> and <a href="/legal/responsible-ai/" data-open-same-tab="true">responsible AI guidance</a> for source attribution and reuse.</p>
</div>
