---
layout: default
reader_directory: true
content_model: landing_page
title: "Research notes on data, integration and applied AI"
description: "Follow Dzmitryi Kharlanau’s investigations into AI permissions, operational knowledge, event-driven systems and data governance. Each note links to sources."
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
    <p>I tend to follow a question until it turns into something I can test. Can an agent explain why it called a tool? Can a support team find what it learned from the same failure last year? These notes collect the evidence and the questions I’m still working through.</p>
  </header>
  <nav class="course-topics" aria-label="Research sections">
    {% for group in page.groups %}<a id="{{ group.id }}-tab" href="#{{ group.id }}">{{ group.nav | default: group.label }}</a>{% endfor %}
  </nav>
  <div id="research-inventory">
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
