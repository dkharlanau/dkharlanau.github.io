---
layout: default
title: "Field notes on data, software and operations"
description: "Dzmitryi Kharlanau writes about software and business operations, from batch design and integration failures to SAP logistics, data migrations and AI."
permalink: /blog/
schema_type: CollectionPage
last_modified_at: 2026-12-03
hide_global_cta: true
---

{% assign posts = site.blog | sort: 'date' | reverse %}
{% assign featured = posts | first %}

<div class="journal-canvas">
  <header class="journal-canvas__hero">
    <h1>Field notes</h1>
    <p>Most of these pieces start with a practical question. What survives a partial failure? Who says a migration is done? How much work does automation actually remove? I write about the decisions behind the answers.</p>
  </header>

  {% if featured %}
  {% assign featured_on = featured.date | default: featured.published %}
  <section class="blog-featured" aria-labelledby="journal-featured-title">
    <div class="blog-featured__meta"><strong>Latest article</strong>{% if featured_on %}<time datetime="{{ featured_on | date_to_xmlschema }}">{{ featured_on | date: '%d %b %Y' }}</time>{% endif %}</div>
    <h2 id="journal-featured-title"><a href="{{ featured.url | relative_url }}">{{ featured.title | escape }}</a></h2>
    <p>{{ featured.summary | default: featured.description | default: featured.excerpt | strip_html | truncate: 220 | escape }}</p>
  </section>
  {% endif %}

  <section class="journal-canvas__archive" aria-labelledby="journal-archive-title">
    <header><h2 id="journal-archive-title">All articles</h2><a href="/blog/topics/">Browse topics</a></header>
    {% if posts == empty %}
    <p class="journal-canvas__empty">No articles have been published yet.</p>
    {% else %}
    {% assign archive = posts | slice: 1, posts.size %}
    {% assign months = archive | group_by_exp: 'post', "post.date | date: '%B %Y'" %}
    {% for month in months %}
    <h3 class="journal-month">{{ month.name }}</h3>
    <ul class="journal-route-list blog-list" role="list">
      {% for post in month.items %}
      <li><a href="{{ post.url | relative_url }}"><strong>{{ post.title | escape }}</strong>{% if post.category %}<small>{{ post.category | escape }}</small>{% endif %}</a></li>
      {% endfor %}
    </ul>
    {% endfor %}
    {% endif %}
  </section>
</div>
