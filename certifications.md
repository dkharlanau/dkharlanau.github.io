---
layout: default
title: "Certifications | Dzmitryi Kharlanau"
description: "SAP and AI qualifications held by Dzmitryi Kharlanau. Browse the learning record by subject or issuer and open the original credential."
permalink: /certifications/
sitemap: true
last_modified_at: 2026-12-17
professional_record: true
content_model: profile
hide_global_cta: true
hide_site_share: true
featured:
  - name: SAP Certified - Solution Architect - SAP BTP
    label: SAP BTP Solution Architect
    logo: sap
  - name: Certified Partner Specialist Gemini Enterprise Agent Development
    label: Gemini Enterprise Agent Development
    logo: googlecloud
---

{% assign records = site.data.certifications.items %}
{% assign categories = records | group_by: 'category' %}
<div class="pro-record">
  <nav class="breadcrumbs pro-crumb" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/cv/">CV</a></li><li aria-current="page">Credentials</li></ol></nav>
  <header class="pro-heading">
    <h1 id="certification-title">Credentials</h1>
    <p class="pro-intro">My certifications and coursework in SAP architecture, enterprise AI and data. Each issuer defines the scope of its qualifications. Open a credential to check the source and issue date.</p>
  </header>
  <div class="pro-featured" aria-label="Featured credentials">
    {% for choice in page.featured %}
    {% assign item = records | where: 'name', choice.name | first %}
    {% if item.url %}
    <a href="{{ item.url | escape }}"><img src="{{ '/assets/img/logos/' | append: choice.logo | append: '.svg' | relative_url }}" width="40" height="40" alt=""/><span><small>{{ item.authority }} · {{ item.issued | append: '-01' | date: '%b %Y' }}</small><strong>{{ choice.label | escape }}</strong></span><span aria-hidden="true">↗</span></a>
    {% endif %}
    {% endfor %}
  </div>
  <section class="pro-register" id="certification-register" aria-labelledby="register-title">
    <h2 id="register-title">Credential directory</h2>
    <form class="pro-filters" role="search" hidden>
      <label>Search credentials<input type="search" placeholder="Name or issuer" /></label>
      <label>Subject<select><option value="">All subjects</option>{% for group in categories %}<option value="{{ group.name | escape }}">{{ group.name | escape }}</option>{% endfor %}</select></label>
    </form>
    <p class="pro-status" role="status">{{ records | size }} records</p>
    <ul class="pro-credentials">
      {% for item in records %}
      <li data-category="{{ item.category | escape }}">
        <div><strong>{% if item.url %}<a href="{{ item.url | escape }}">{{ item.name | escape }} <span aria-hidden="true">↗</span></a>{% else %}{{ item.name | escape }}{% endif %}</strong>
        <small>{{ item.authority | escape }} · {{ item.category | escape }}{% unless item.url %} · No public verification link{% endunless %}</small></div>
        {% if item.issued or item.expires %}
        <div class="pro-issued">
          {% if item.issued %}<time datetime="{{ item.issued }}">{% if item.issued.size == 7 %}{{ item.issued | append: '-01' | date: '%b %Y' }}{% else %}{{ item.issued }}{% endif %}</time>{% endif %}
          {% if item.expires %}
          {% assign today = site.time | date: '%Y-%m-%d' %}
          {% assign current_month = site.time | date: '%Y-%m' %}
          <small>{% if item.expires < current_month %}Expired{% elsif item.expires_on and item.expires_on < today %}Expired{% else %}Expires{% endif %} {{ item.expires_on | default: item.expires }}</small>
          {% endif %}
        </div>
        {% endif %}
      </li>
      {% endfor %}
    </ul>
    <button type="button" class="pro-more" hidden>Show more credentials</button>
  </section>
  <p class="pro-sources"><span>Public profiles:</span><a href="{{ site.data.identity.profiles.credly | escape }}">Credly</a><a href="{{ site.data.identity.profiles.accredible | escape }}">Accredible</a><a href="{{ site.data.identity.profiles.google_partner_skills | escape }}">Google Cloud Skills</a></p>
  <nav class="pro-sources" aria-label="Profile links"><a href="/cv/">Experience &amp; CV</a><a href="/ai/certifications/">Credential dataset</a><a href="{{ site.data.identity.profiles.linkedin }}">Get in touch</a></nav>
</div>
<script defer src="{{ '/assets/credential-directory.js' | relative_url }}"></script>
