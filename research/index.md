---
layout: default
reader_directory: true
content_model: landing_page
title: "Research notes on data, integration and applied AI"
description: "Read Dzmitryi Kharlanau’s research on documentation, AI permissions, event-driven systems and data governance, with sources and runnable experiments."
permalink: /research/
status: draft
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-03
hide_global_cta: true
groups:
  - {id: research-briefs, type: research_brief, label: Research briefs, nav: Briefs}
  - {id: research-comparisons, type: comparison, label: Comparisons}
  - {id: research-watchlists, type: watchlist, label: Watchlists}
---

<div class="library-directory">
  <nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/" data-open-same-tab="true">Home</a></li><li aria-current="page">Research</li></ol></nav>
  <header class="library-directory__intro">
    <h1>Research notes</h1>
    <p>I tend to follow a question until it turns into something I can test. Can an agent explain why it called a tool? Can a support team find what it learned from the same failure last year? Can we test whether documentation helps? These notes collect the evidence and the questions I’m still working through.</p>
  </header>
  <nav class="course-topics" aria-label="Research sections">
    <a href="#original-studies">Original studies</a>
    {% for group in page.groups %}<a id="{{ group.id }}-tab" href="#{{ group.id }}">{{ group.nav | default: group.label }}</a>{% endfor %}
  </nav>
  <div id="research-inventory">
    <section class="library-directory__section" id="original-studies" aria-labelledby="original-studies-title">
      <h2 id="original-studies-title">Original engineering studies</h2>
      <p>Working investigations with explicit methods, runnable examples and measured limits. Experimental findings remain separate from independently reviewed guidance.</p>
      <ul class="research-route-list research-route-list--directory" role="list">
        <li><a href="/research/documentation-as-a-system/" data-open-same-tab="true"><strong>Documentation as a System</strong><small>Structured Markdown, compact task views and change detection: a cross-domain synthetic benchmark with published inputs, results and trade-offs.</small></a></li>
        <li><a href="/lab/documentation-workbench/" data-open-same-tab="true"><strong>Documentation Workbench</strong><small>Explore a rule, its scope and evidence. Change a condition, inspect the result and export a Markdown reference.</small></a></li>
        <li><a href="/research/executable-knowledge-architecture/" data-open-same-tab="true"><strong>Documentation that can be checked</strong><small>A companion experiment: shared lexical retrieval, five context views, 42 evidence tasks and explicit budget limits.</small></a></li>
        <li><a href="/lab/documentation-contracts/" data-open-same-tab="true"><strong>Documentation Contract Lab</strong><small>Edit and import fact records, inspect their evidence, and export complete context views under a byte budget.</small></a></li>
      </ul>
    </section>
    <section class="library-directory__section" aria-labelledby="recommendations-title">
      <h2 id="recommendations-title">Architecture decisions</h2>
      <ul class="research-route-list research-route-list--directory" role="list"><li><a href="/research/recommendations/" data-open-same-tab="true"><strong>Independent recommendations</strong><small>Compare options, trade-offs and open questions in enterprise architecture.</small></a></li></ul>
    </section>
    {% for group in page.groups %}
    {% assign entries = site.pages | where: 'type', group.type | sort: 'title' %}
    <section class="library-directory__section" id="{{ group.id }}" aria-labelledby="{{ group.id }}-title">
      <h2 id="{{ group.id }}-title">{{ group.label }}</h2>
      <ul class="research-route-list research-route-list--directory" role="list">
        {% for entry in entries %}{% if entry.url contains '/research/' %}
        <li><a href="{{ entry.url | relative_url }}" data-open-same-tab="true"><strong>{{ entry.title | remove: ' Watchlist' | escape }}</strong><small>{{ entry.description | escape }}</small></a></li>
        {% endif %}{% endfor %}
      </ul>
    </section>
    {% endfor %}
  </div>
  <p class="library-directory__end">Research by <a href="/cv/" data-open-same-tab="true">Dzmitryi Kharlanau</a>. Each note links to its sources. <a href="/research/collaborate/">Share a finding or suggest a joint experiment</a>. Reviewed explanations are in the <a href="/atlas/" data-open-same-tab="true">Knowledge Atlas</a>.</p>
</div>
