---
layout: default
content_model: landing_page
reader_directory: true
title: "Professional Signals — Dzmitryi Kharlanau"
description: "Dated professional signals on SAP AMS, integration reliability, master data, and practical AI for support operations."
permalink: /news/
robots: noindex,follow
sitemap: false
---

<div class="library-directory">
  <nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/" data-open-same-tab="true">Home</a></li><li aria-current="page">Updates</li></ol></nav>
  <header class="library-directory__intro">
    <h1 id="signals-title">SAP and AI updates</h1>
    <p>Dated notes on changes in SAP operations, integration and AI. For longer investigations, see the <a href="/research/" data-open-same-tab="true">research notes</a>.</p>
  </header>
  {% assign items = site.news | sort: 'date' | reverse %}
  <section class="library-directory__section" aria-labelledby="signals-register-title">
    <h2 id="signals-register-title">Recent entries</h2>
    {% if items == empty %}
    <p>No entries yet. <a href="/blog/" data-open-same-tab="true">Read the journal</a>.</p>
    {% else %}
    <ul class="research-route-list research-route-list--directory" role="list">
      {% for item in items %}
      {% assign published_on = item.date | default: item.published %}
      <li>
        <a href="{{ item.url | relative_url }}" data-open-same-tab="true">
          <strong>{{ item.title | escape }}</strong>
          <small>{{ item.summary | default: item.excerpt | strip_html | escape }}</small>
          <small>{% if published_on %}<time datetime="{{ published_on | date_to_xmlschema }}">{{ published_on | date: "%d %b %Y" }}</time>{% endif %}{% if item.source %} · {{ item.source | escape }}{% endif %}{% if item.confidence %} · Confidence {{ item.confidence | escape }}{% endif %}</small>
        </a>
      </li>
      {% endfor %}
    </ul>
    {% endif %}
  </section>
</div>
