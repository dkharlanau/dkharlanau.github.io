---
layout: default
title: "Podcast Reading List | Engineering and Architecture"
description: "Published engineering and architecture scripts ready to read aloud, with estimated duration and a private browser-based recording checklist."
permalink: /learn/podcasts/
locale: en
content_model: landing_page
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-26
last_modified_at: 2026-12-26
review_method: "Editorial inventory of published articles with explicitly prepared spoken narratives; reading times are estimates, not recorded durations."
hide_global_cta: true
---
<link rel="stylesheet" href="/assets/css/podcast-reading-list.css">
<div class="learn-hub" id="podcast-reading-list">
  <nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/learn/">Learn</a></li><li aria-current="page">Podcast Reading List</li></ol></nav>
  <header class="learn-intro">
    <h1>Podcast Reading List</h1>
    <p>Choose a script, read it aloud, and mark it recorded when you finish.</p>
  </header>
  {% assign total = 0 %}
  {% for group in site.data.podcast_reading_list.groups %}
    {% assign total = total | plus: group.items.size %}
  {% endfor %}
  <p><strong>{{ total }} recording-ready texts.</strong> Time estimates use 120–150 words per minute. Stop before the practice section; audio recordings are not included.</p>
  <div id="podcast-queue-controls" hidden>
    <p id="podcast-queue-summary" aria-live="polite"></p>
    <label><input type="checkbox" id="podcast-queue-filter"> Show only texts not marked recorded</label>
    <p class="learn-note">Progress is saved only in this browser, not published or synced.</p>
  </div>
  <nav class="course-topics" aria-label="Recording categories">
    {% for group in site.data.podcast_reading_list.groups %}
    <a href="#{{ group.id | escape }}">{{ group.title | escape }} · {{ group.items.size }}</a>
    {% endfor %}
  </nav>
  {% for group in site.data.podcast_reading_list.groups %}
    <section class="learn-section" aria-labelledby="{{ group.id | escape }}">
      <h2 id="{{ group.id | escape }}">{{ group.title | escape }}</h2>
      <ol class="learn-routes" role="list">
        {% for item in group.items %}
          <li data-podcast-key="{{ item.url | escape }}">
            <a href="{{ item.url | escape }}"><strong>{% if item.number %}{{ item.number }}. {% endif %}{{ item.title | escape }}</strong><span>{{ item.teaches | escape }}</span><span>{{ item.educational_level | escape }} · {{ item.words }} spoken words · About {{ item.minutes_low }}–{{ item.minutes_high }} min · Stop before: {{ item.stop_before | escape }}</span></a>
            <div data-podcast-progress hidden>
              <label for="podcast-{{ group.id | escape }}-{{ forloop.index }}">My progress</label>
              <select id="podcast-{{ group.id | escape }}-{{ forloop.index }}" aria-label="My progress: {{ item.title | escape }}" data-podcast-status>
                <option value="ready">To record</option>
                <option value="read">Read aloud</option>
                <option value="recorded">Recorded</option>
              </select>
            </div>
          </li>
        {% endfor %}
      </ol>
    </section>
  {% endfor %}
  <p class="learn-note"><a href="/labs/ai-ready/video-lessons/">AI Engineering course</a> · <a href="/labs/solution-architecture-bytes/">Solution Architecture Bytes</a> · <a href="/labs/from-electronics-to-product/">From Electronics to Product</a></p>
</div>
<script src="/assets/js/podcast-reading-list.js" defer></script>
