---
layout: default
title: "Learn by doing | AI engineering and technical practice"
description: "Work through 22 AI engineering lessons, test an agent’s answers in Python, and practise tracing real-world SAP logistics and data problems."
permalink: /learn/
locale: en
content_model: landing_page
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-03
hide_global_cta: true
---

<div class="learn-hub">
  <nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">Learn</li></ol></nav>
  <header class="learn-intro">
    <h1>Learn by doing</h1>
    <p>Pick a question, try it on an example, then compare your reasoning with the worked answer. Start with AI engineering, or follow a logistics or data problem through SAP.</p>
  </header>

  <section class="learn-course" aria-labelledby="learning-course-title">
    <div>
      <p class="learn-meta">22 lessons · Python lab</p>
      <h2 id="learning-course-title">AI Engineering course</h2>
      <p>Follow an agent from tool selection and retrieval to evaluation. Then test its answers against five SAP support cases.</p>
    </div>
    <div class="learn-course__actions">
      <a class="btn btn--primary" href="/labs/ai-ready/video-lessons/">View lessons</a>
      <a href="/labs/ai-ready/video-lessons/#practical-lab-run-the-synthetic-evaluator">Try the Python lab</a>
    </div>
  </section>

  <section class="learn-section" aria-labelledby="learning-routes-title">
    <h2 id="learning-routes-title">SAP practice</h2>
    <ul class="learn-routes">
      <li><a href="/labs/enterprise-context/"><strong>SAP logistics</strong><span>Trace sales, procurement and the data behind each document.</span></a></li>
      <li><a href="/labs/interview-readiness/"><strong>Interview practice</strong><span>Turn a project example into a clear account of your decisions.</span></a></li>
      <li><a href="/labs/assessment/"><strong>Case assessments</strong><span>Choose a course of action, then compare your reasoning.</span></a></li>
    </ul>
  </section>

  <section class="learn-section" aria-labelledby="learning-packs-title">
    <h2 id="learning-packs-title">Practice packs</h2>
    {% for pack in site.data.learning_packs.packs %}
    <article class="learn-pack">
      <p class="learn-meta">Free pilot · {{ pack.case_count }} cases · {{ pack.duration_minutes }} minutes</p>
      <h3><a href="{{ pack.href | relative_url }}">{{ pack.title | escape }}</a></h3>
      <p>Follow a Business Partner record from MDG to the target system. Decide where replication failed and when it is safe to retry.</p>
      <a href="{{ pack.href | relative_url }}">Open practice pack</a>
    </article>
    {% endfor %}
    <p class="learn-note">The learning hub and pilot pack are working materials. Cases use synthetic data for practice.</p>
  </section>
</div>
