---
layout: default
reader_directory: true
content_model: landing_page
title: "Notes — Dzmitryi Kharlanau | SAP O2C & Integration"
description: "Working notes on SAP order-to-cash consulting, clean-core S/4HANA strategy, event-driven integration, and AI-enabled operations."
permalink: /notes/
hide_global_cta: true
---

<div class="library-directory">
  <nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/" data-open-same-tab="true">Home</a></li><li><a href="/knowledge/" data-open-same-tab="true">Library</a></li><li aria-current="page">Notebook</li></ol></nav>
  <header class="library-directory__intro">
    <h1>SAP notebook</h1>
    <p>Short notes on the decisions that come up in SAP delivery, from a recurring support incident to an extension that belongs outside the core.</p>
  </header>

  <ul class="research-route-list research-route-list--directory" role="list" aria-label="Field notes">
    {% assign notebook = site.notes | sort: 'date' | reverse %}
    {% for note in notebook %}
      <li><a href="{{ note.url | relative_url }}" data-open-same-tab="true"><strong>{{ note.title | escape }}</strong><small>{{ note.excerpt | default: note.description | strip_html | strip | normalize_whitespace | truncate: 170 | escape }}</small></a></li>
    {% endfor %}
  </ul>
  <p class="library-directory__end">For a step-by-step investigation, see the <a href="/atlas/diagnostics/" data-open-same-tab="true">SAP diagnostics</a>.</p>
</div>
