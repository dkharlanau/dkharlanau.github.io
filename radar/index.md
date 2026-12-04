---
layout: default
content_model: landing_page
reader_directory: true
title: "Professional Radar — Dzmitryi Kharlanau"
description: "Monitored professional signals, observations, and review candidates. Durable knowledge belongs in the Atlas after review."
permalink: /radar/
robots: noindex,follow
sitemap: false
---

<div class="library-directory">
  <nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/" data-open-same-tab="true">Home</a></li><li aria-current="page">Radar</li></ol></nav>
  <header class="library-directory__intro">
    <h1 id="radar-title">Topics I’m following</h1>
    <p>A record of topics and sources I’m watching in SAP and enterprise AI. For longer investigations, see the <a href="/research/" data-open-same-tab="true">research notes</a>.</p>
  </header>
  {% assign items = site.radar | sort: 'date' | reverse %}
  <section class="library-directory__section" aria-labelledby="radar-register-title">
    <h2 id="radar-register-title">Recent entries</h2>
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
