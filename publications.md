---
layout: default
title: "Publications | Dzmitryi Kharlanau"
description: "Courses, SAP articles, engineering tools and practice programs by Dzmitryi Kharlanau, with direct links to each work and its source."
permalink: /publications/
sitemap: true
last_modified_at: 2026-12-17
schema_updated_at: 2026-12-17
---

{% assign publications = site.data.publications.items %}
{% assign grouped = publications | group_by: "category" %}
{% assign catalog = site.data.publications %}
{% assign projects = site.data.enterprise_engineering_toolkit.tools %}

<main class="evidence-canvas publications-page" data-evidence-canvas>
  <section class="evidence-canvas__hero section" aria-labelledby="publication-title">
    <div>
      <p class="evidence-canvas__eyebrow"><a href="/about/" rel="author">Dzmitryi Kharlanau</a></p>
      <h1 id="publication-title">Published work</h1>
      <p>I write about the decisions behind SAP processes and AI systems. Start with a course, work through a case or run an example with sample data.</p>
      <nav class="evidence-canvas__actions" aria-label="Published work">
        <a href="#courses">Courses</a>
        <a href="#programs">Practice programs</a>
        <a href="#software">Tools</a>
        <a href="#publication-register">Articles and datasets</a>
      </nav>
    </div>
    <dl class="evidence-ledger" aria-label="Publication summary">
      <div><dt>Courses</dt><dd>{{ catalog.courses | size }}</dd></div>
      <div><dt>Practice programs and guides</dt><dd>{{ catalog.programs | size }}</dd></div>
      <div><dt>Tools</dt><dd>{{ projects | size }}</dd></div>
      <div><dt>Articles and datasets</dt><dd>{{ publications | size }}</dd></div>
    </dl>
  </section>

  <section class="evidence-canvas__section section" id="courses" aria-labelledby="course-heading">
    <header class="evidence-canvas__heading">
      <p class="evidence-canvas__eyebrow">Independent study</p>
      <h2 id="course-heading">Courses</h2>
    </header>
    <ul>
      {% for work in catalog.courses %}
      {% assign route = work.path | default: site.data.study_courses[work.syllabus].path %}
      <li><a href="{{ route | relative_url }}">{{ work.name | escape }}</a> — {{ work.description | escape }}</li>
      {% endfor %}
    </ul>
  </section>

  <section class="evidence-canvas__section section" id="programs" aria-labelledby="program-heading">
    <header class="evidence-canvas__heading">
      <p class="evidence-canvas__eyebrow">SAP, architecture and AI</p>
      <h2 id="program-heading">Practice programs and guides</h2>
    </header>
    <ul>
      {% for work in catalog.programs %}
      <li><a href="{{ work.path | relative_url }}">{{ work.name | escape }}</a> — {{ work.description | escape }}</li>
      {% endfor %}
    </ul>
    <details>
      <summary>Practice material in development</summary>
      <p>I also publish draft exercises for feedback. These use synthetic cases and are still under review.</p>
      <ul>
        {% for pack in site.data.learning_packs.packs %}{% if pack.status == "draft" %}
        <li><a href="{{ pack.href | relative_url }}">{{ pack.title | escape }}</a> — pilot with {{ pack.case_count }} cases.</li>
        {% endif %}{% endfor %}
        <li><a href="/labs/assessment/">SAP Lead Assessment</a> — draft practice questions.</li>
      </ul>
    </details>
  </section>

  <section class="evidence-canvas__section section" id="software" aria-labelledby="software-heading">
    <header class="evidence-canvas__heading">
      <p class="evidence-canvas__eyebrow">Enterprise Engineering Toolkit</p>
      <h2 id="software-heading">Tools and source code</h2>
    </header>
    <p>Each tool opens at its example in the <a href="/lab/">engineering lab</a>. Use the source links to inspect the code and sample inputs.</p>
    <ul>
      {% for tool in projects %}
      <li><a href="/lab/#{{ tool.id }}">{{ tool.name | escape }}</a> · <a href="{{ tool.source_url | escape }}" aria-label="Source code for {{ tool.name | escape }}">Source code</a></li>
      {% endfor %}
    </ul>
  </section>

  <section class="evidence-canvas__section section" aria-labelledby="selected-site-writing">
    <header class="evidence-canvas__heading"><p class="evidence-canvas__eyebrow">Selected site articles</p><h2 id="selected-site-writing">Practical guides and architecture</h2></header>
    <p>For example, the IDoc guide follows a synthetic handover where an outbound status 03 and an inbound status 53 must be correlated before concluding that an order was posted. A limitation of the exercise is that it does not describe a customer incident or replace checks in the actual SAP landscape. For another public technical example, see <a href="https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-members/how-to-debug-a2a-inbound-service-call-from-sap-tm-in-sap-s4/ba-p/13533349">how to debug an A2A inbound service call from SAP TM</a> on SAP Community.</p>
    <ul>
      <li><a href="/atlas/diagnostics/sap-idoc-status-diagnostics/">SAP IDoc status diagnostics</a> — trace the status to application and business evidence.</li>
      <li><a href="/atlas/diagnostics/sap-business-partner-replication-diagnostics/">SAP business partner replication diagnostics</a> — find the first unproven handoff.</li>
      <li><a href="/atlas/ai-operations/ai-agent-for-sap-support/">AI agent for SAP support</a> — design retrieval, decision and action boundaries.</li>
    </ul>
  </section>

  <section class="evidence-canvas__section section" id="publication-register" aria-labelledby="publication-register-title">
    <header class="evidence-canvas__heading evidence-canvas__heading--split">
      <div><p class="evidence-canvas__eyebrow">Source register</p><h2 id="publication-register-title">Articles and datasets</h2></div>
      <p>{{ catalog.privacy_note }} <a href="/ai/publications/">View the complete list</a>.</p>
    </header>
    <div class="evidence-filter" role="toolbar" aria-label="Filter publication records">
      <button type="button" data-evidence-filter="all" aria-pressed="true">All <span>{{ publications | size }}</span></button>
      {% for group in grouped %}<button type="button" data-evidence-filter="{{ group.name | escape }}" aria-pressed="false">{{ group.name }} <span>{{ group.items | size }}</span></button>{% endfor %}
    </div>
    <p class="evidence-filter__status" aria-live="polite" data-evidence-status>{{ publications | size }} records shown</p>
    <ol class="evidence-register">
      {% for item in publications %}
      <li data-evidence-record data-evidence-category="{{ item.category | escape }}">
        {% if item.published %}<time datetime="{{ item.published }}">{{ item.published }}</time>{% else %}<span>Undated</span>{% endif %}
        <div><p>{{ item.publisher }}</p><h3>{{ item.name }}</h3>{% if item.description %}<small>{{ item.description }}</small>{% endif %}</div>
        <span>{{ item.category }}</span>
        <a href="{{ item.url | escape }}" aria-label="Open {{ item.name | escape }}" target="_blank" rel="noopener noreferrer">Open <span class="material-symbols-outlined" aria-hidden="true">north_east</span></a>
      </li>
      {% endfor %}
    </ol>
  </section>
</main>
{% include seo/publications-list.html %}
