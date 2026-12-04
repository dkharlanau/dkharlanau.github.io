---
layout: default
title: "Business AI implementation cases"
description: "Explore public AI projects in sales, procurement, manufacturing and service. Each case links to the original report and identifies who measured the result."
permalink: /labs/business-ai/cases/
status: draft
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-03
last_reviewed: 2026-09-22
hide_global_cta: true
tags:
  - business-ai
  - ai-use-cases
  - procurement
  - supply-chain
  - customer-service
  - sales
  - manufacturing
  - master-data
---

{% assign catalog = site.data.labs.business_ai.catalog %}
{% assign expansion = site.data.labs.business_ai.expansion_2026_08_15 %}
{% assign expansion_b = site.data.labs.business_ai.expansion_2026_08_15_b %}
{% assign all_cases = catalog.cases | concat: expansion.cases | concat: expansion_b.cases %}
{% assign all_sources = catalog.source_registry | concat: expansion.source_registry | concat: expansion_b.source_registry %}

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/">Home</a></li><li><a href="/labs/">Labs</a></li><li><a href="/labs/business-ai/">Business AI</a></li><li aria-current="page">Cases</li></ol>
</nav>

<div class="research-canvas">
  <header class="research-canvas__hero lab-intro" data-reveal>
    <div class="research-canvas__hero-copy">

      <h1>Business AI implementation cases</h1>
      <p>How did a company use AI, and who measured the outcome? Each case traces one business process back to a public report and identifies the evidence behind its results.</p>
      <a class="research-canvas__button" href="#case-list">Find a case by company</a>
    </div>

  </header>

  <section class="research-canvas__inventory" id="case-list" data-reveal>
    <header>
      <h2>Cases by company</h2>
      <p>Each entry names the process. For a comparison across companies, see the <a href="/labs/business-ai/patterns/">implementation patterns</a>.</p>
    </header>
    <div class="research-route-list">
      {% for item in all_cases %}
      <a href="#{{ item.id }}"><strong>{{ item.company }} · {{ item.title }}</strong><small>{{ item.process }} · Pattern: {{ item.pattern }}{% if item.case_kind %} · {{ item.case_kind }}{% endif %}</small></a>
      {% endfor %}
    </div>
  </section>

  {% for item in all_cases %}
  <section class="research-canvas__inventory" id="{{ item.id }}" data-reveal>
    <header>
      <p class="research-canvas__eyebrow">Case / evidence {{ item.evidence_grade }} / {{ item.industry }}{% if item.case_kind %} / {{ item.case_kind }}{% endif %}</p>
      <h2>{{ item.company }} · {{ item.title }}</h2>
      <p><strong>Process:</strong> {{ item.process }}. <strong>Problem:</strong> {{ item.problem }}</p>
    </header>

    <div class="case-evidence-list">
      <a href="/labs/business-ai/patterns/#{{ item.pattern }}"><span>PAT</span><strong>Primary pattern</strong><small>{{ item.pattern }}</small><i class="material-symbols-outlined" aria-hidden="true">account_tree</i></a>
      {% if item.secondary_patterns %}
      <div class="case-evidence-row"><span>PAT+</span><strong>Secondary patterns</strong><small>{{ item.secondary_patterns | join: " · " }}</small><i class="material-symbols-outlined" aria-hidden="true">account_tree</i></div>
      {% endif %}
      <div class="case-evidence-row"><span>SYS</span><strong>Implementation</strong><small>{{ item.implementation }}</small><i class="material-symbols-outlined" aria-hidden="true">architecture</i></div>
      <div class="case-evidence-row"><span>TECH</span><strong>Technology</strong><small>{{ item.technology.vendors | join: ", " }} · {{ item.technology.products | join: ", " }} · Models: {{ item.technology.models | join: ", " }}</small><i class="material-symbols-outlined" aria-hidden="true">memory</i></div>
      <div class="case-evidence-row"><span>INT</span><strong>Integration note</strong><small>{{ item.technology.integration_notes }}</small><i class="material-symbols-outlined" aria-hidden="true">hub</i></div>
      {% for result in item.reported_results %}
      <div class="case-evidence-row case-evidence-row--metric"><span>KPI</span><strong>{{ result.metric }}</strong><small>{{ result.value }} · {{ result.claim_type }}</small><i class="material-symbols-outlined" aria-hidden="true">monitoring</i></div>
      {% endfor %}
      <div class="case-evidence-row case-evidence-row--boundary"><span>!</span><strong>Limits</strong><small>{{ item.limits | join: " · " }}</small><i class="material-symbols-outlined" aria-hidden="true">warning</i></div>
      <aside class="case-evidence-row case-evidence-row--commentary"><span>NOTE</span><strong>Consultant perspective</strong><small>{{ item.consultant_note }}</small><i class="material-symbols-outlined" aria-hidden="true">comment</i></aside>
      {% for source_id in item.source_ids %}
        {% for source in all_sources %}
          {% if source.id == source_id %}
          <a href="{{ source.url }}" target="_blank" rel="noopener"><span>SRC</span><strong>{{ source.publisher }} · {{ source.title }}</strong><small>{{ source.source_type }}{% if source.published_at %} · {{ source.published_at }}{% endif %} · reviewed {{ source.reviewed_at }}</small><i class="material-symbols-outlined" aria-hidden="true">open_in_new</i></a>
          {% endif %}
        {% endfor %}
      {% endfor %}
    </div>
  </section>
  {% endfor %}

  <section class="research-canvas__inventory" id="evidence-grades" data-reveal>
    <header>
      <p class="research-canvas__eyebrow">Evidence model</p>
      <h2>The source tells us how confidently we can read the result.</h2>
      <p>The grade does not score the company or the technology. It describes how much support the public material gives to the reported outcome. That distinction matters when we compare a measured deployment with a polished customer story that gives only a headline claim.</p>
    </header>
    <p>For context, check which process step changed and who measured the result. How much you can infer from a reported saving depends on whether the report gives a baseline, a timeframe and a comparable workload.</p>
    <div class="case-evidence-list case-evidence-list--grades">
      {% for grade_pair in catalog.evidence_grades %}
      {% assign grade_id = grade_pair[0] %}
      {% assign grade = grade_pair[1] %}
      <div class="case-evidence-row"><span>{{ grade_id }}</span><strong>{{ grade.label }}</strong><small>{{ grade.rule }}</small><i class="material-symbols-outlined" aria-hidden="true">verified</i></div>
      {% endfor %}
    </div>
  </section>

  <div class="research-canvas__support" data-reveal>
    {% include atlas/author-block.html %}
    {% include atlas/disclaimer.html %}
  </div>
</div>
