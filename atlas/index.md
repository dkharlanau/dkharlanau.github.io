---
author: "Dzmitryi Kharlanau"
layout: default
reader_directory: true
content_model: landing_page
title: "SAP Knowledge Atlas for Operations, Data and AI"
description: "Curated Knowledge Atlas for business, SAP, operations, data, automation, and AI-assisted support concepts."
permalink: /atlas/
last_modified_at: 2026-12-03
status: reviewed
verified: true
tags:
  - sap-ams
  - diagnostics
  - ai-operations
  - data-quality
  - automation
related:
  - /atlas/concepts/order-to-cash/
  - /atlas/ai-operations/ai-agent-for-sap-support/
  - /atlas/data-quality/sap-master-data-quality/
---

<div class="library-directory">
  <nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/" data-open-same-tab="true">Home</a></li><li><a href="/knowledge/" data-open-same-tab="true">Library</a></li><li aria-current="page">Knowledge Atlas</li></ol></nav>
  <header class="library-directory__intro">
    <h1>SAP Knowledge Atlas</h1>
    <p>Look up how a sales order moves through S/4HANA, why a master data change failed or what to check before retrying an interface. <a href="#atlas-task-paths">Find a diagnostic by symptom</a>.</p>
  </header>
  <section class="library-directory__section" id="atlas-sections" aria-labelledby="atlas-sections-title">
    <h2 id="atlas-sections-title">Browse by subject</h2>
    <ul class="research-route-list research-route-list--directory" role="list">
      <li><a href="/atlas/concepts/" data-open-same-tab="true"><strong>Concepts</strong><small>Business and SAP concepts explained from the operational problem outward.</small></a></li>
      <li><a href="/atlas/maps/" data-open-same-tab="true"><strong>Maps</strong><small>Process, document-flow, data dependency, and cross-domain navigation maps.</small></a></li>
      <li><a href="/atlas/sap/" data-open-same-tab="true"><strong>SAP Notes</strong><small>Configuration and support notes for S/4HANA.</small></a></li>
      <li><a href="/atlas/diagnostics/" data-open-same-tab="true"><strong>Diagnostics</strong><small>Support-oriented diagnostic patterns for repeat incidents and process blockers.</small></a></li>
      <li><a href="/scenarios/" data-open-same-tab="true"><strong>Scenarios</strong><small>Business pain mapped to SAP process context, cost drivers, and diagnostic workflows.</small></a></li>
      <li><a href="/atlas/ai-operations/" data-open-same-tab="true"><strong>AI Operations</strong><small>AI-assisted support, operational memory, governance, and human review patterns.</small></a></li>
      <li><a href="/atlas/ai-tools/" data-open-same-tab="true"><strong>AI Tools</strong><small>Repository context packaging, coding agents, MCP, AI code review, testing, and security.</small></a></li>
      <li><a href="/atlas/data-quality/" data-open-same-tab="true"><strong>Data Quality</strong><small>Master data, quality signals, governance failure modes, and operational data problems.</small></a></li>
      <li><a href="/atlas/automation/" data-open-same-tab="true"><strong>Automation</strong><small>Support automation, operational memory, agentic workflows, and developer automation patterns.</small></a></li>
      <li><a href="/atlas/research-notes/" data-open-same-tab="true"><strong>Research Notes</strong><small>Working notes on questions still under investigation.</small></a></li>
      <li><a href="/atlas/links/" data-open-same-tab="true"><strong>Links</strong><small>Find the author’s profile, related practice exercises and source datasets.</small></a></li>
    </ul>
  </section>
  {% include knowledge-task-paths.html scope="atlas" %}
  <section class="library-directory__section" id="atlas-selected" aria-labelledby="atlas-selected-title">
    <h2 id="atlas-selected-title">Selected reading</h2>
    <ul class="research-route-list research-route-list--directory" role="list">
{% assign pilot_urls = site.data.knowledge_paths.atlas_pilots %}
    {% assign pilot_pages = site.pages | where_exp: 'candidate', 'pilot_urls contains candidate.permalink' %}
    {% for pilot_url in pilot_urls %}
    {% assign pilot_page = pilot_pages | where: 'permalink', pilot_url | first %}
    <li><a href="{{ pilot_url }}" data-open-same-tab="true"><strong>{{ pilot_page.short_title | default: pilot_page.title | escape }}</strong><small>{{ pilot_page.description | escape }}</small></a></li>
    {% endfor %}
    </ul>
  </section>
<section class="library-directory__section"><h2>SAP reference notes</h2>
<ul class="library-link-list" role="list">
    <li><a data-open-same-tab="true" href="/atlas/concepts/order-to-cash/">Order to Cash concept</a></li>
    <li><a data-open-same-tab="true" href="/atlas/ai-operations/ai-agent-for-sap-support/">AI agent for SAP support</a></li>
    <li><a data-open-same-tab="true" href="/atlas/sap/development-patterns/factory-method/">Factory Method in SAP development</a></li>
    <li><a data-open-same-tab="true" href="/atlas/data-quality/sap-master-data-quality/">SAP master data quality</a></li>
    <li><a data-open-same-tab="true" href="/atlas/concepts/sap-ams-cost-reduction-framework/">SAP AMS Cost Reduction Framework</a></li>
  </ul>
</section>
</div>

{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
