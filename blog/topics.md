---
layout: default
reader_directory: true
content_model: landing_page
title: "Field notes by topic"
description: "Find articles on SAP logistics, integration, master data, automation and support. Browse by subject or jump to a technology."
permalink: /blog/topics/
schema_type: CollectionPage
last_modified_at: 2026-12-03
hide_global_cta: true
---

{% assign posts = site.blog | sort: 'title' %}
{% assign categories = posts | map: 'category' | compact | uniq | sort %}
{% capture category_ids %}|{% for category in categories %}{{ category | slugify }}|{% endfor %}{% endcapture %}
<div class="library-directory">
  <nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/blog/">Journal</a></li></ol></nav>
  <header class="library-directory__intro"><h1>Field notes by topic</h1></header>
  <nav class="course-topics" aria-label="Article topics">
    {% for category in categories %}<a href="#{{ category | slugify }}">{{ category | escape }}</a>{% endfor %}
  </nav>
  {% for category in categories %}
  {% assign group = posts | where: 'category', category %}
  <section class="library-directory__section" id="{{ category | slugify }}">
    <h2>{{ category | escape }}</h2>
    <ul class="library-link-list" role="list">{% for post in group %}<li><a href="{{ post.url | relative_url }}">{{ post.title | escape }}</a></li>{% endfor %}</ul>
  </section>
  {% endfor %}
  {% assign tags = posts | map: 'tags' | join: ',' | split: ',' | uniq | sort %}
  <section class="library-directory__section" aria-labelledby="tag-index-title">
    <h2 id="tag-index-title">Technology index</h2>
    {% for tag in tags %}{% assign slug = tag | slugify %}{% assign key = slug | prepend: '|' | append: '|' %}{% unless category_ids contains key %}
    {% assign matches = posts | where_exp: 'post', 'post.tags contains tag' %}
    <details class="journal-tag" id="{{ slug }}"><summary>{{ tag | replace: '-', ' ' | replace: 'sap', 'SAP' | replace: 'ai ', 'AI ' | replace: 'ams', 'AMS' | escape }}</summary>
      <ul class="library-link-list">{% for post in matches %}<li><a href="{{ post.url | relative_url }}">{{ post.title | escape }}</a></li>{% endfor %}</ul>
    </details>
    {% endunless %}{% endfor %}
  </section>
</div>
