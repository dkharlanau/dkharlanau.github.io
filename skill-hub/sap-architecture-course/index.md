---
layout: default
title: "SAP Architect Field Course"
description: "Work through six SAP architecture decisions on one shared credit limit. Write an interface contract, recovery plan and release decision with worked examples."
permalink: /skill-hub/sap-architecture-course/
author: Dzmitryi Kharlanau
last_modified_at: 2026-12-12
last_reviewed: 2026-12-12
status: reviewed
verified: true
review_method: agent_source_review
inline_provenance: true
robots: index,follow
sitemap: true
sap_architecture_course: true
study_course: architect
hide_global_cta: true
structured_data:
  type: TechArticle
search_intent: "How can I practise SAP solution architecture with a worked end-to-end case?"
teaches: "Design and defend a cross-channel SAP order process under operational and credit constraints."
related:
  - /skill-hub/sap-architecture-course/system-mindset/
  - /skill-hub/sap-architecture-course/integration/
  - /labs/solution-architecture-bytes/credit-capacity/
  - /skill-hub/sap-architecture-course/architecture-room/
source_links:
  - title: "SAP Architecture Center"
    url: https://architecture.learning.sap.com/
  - title: "Credit capacity experiment and ten independent examples"
    url: https://github.com/dkharlanau/dkharlanau.github.io/blob/main/labs/solution-architecture-bytes/experiments/credit_capacity.py
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/skill-hub--sap-architecture-course.json"
semantic_links:
  - type: "related_topic"
    title: "Who can promise the last EUR 30,000?"
    url: "/skill-hub/sap-architecture-course/system-mindset/"
  - type: "related_topic"
    title: "Can I retry an SAP order after a timeout?"
    url: "/skill-hub/sap-architecture-course/integration/"
  - type: "related_topic"
    title: "SAP credit management: who owns the available credit?"
    url: "/labs/solution-architecture-bytes/credit-capacity/"
  - type: "related_topic"
    title: "Would you release this SAP order portal?"
    url: "/skill-hub/sap-architecture-course/architecture-room/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li aria-current="page">SAP Architect Field Course</li>
  </ol>
</nav>

<section class="section architect-course-hero">
  <div>
    <p class="eyebrow">Solution architecture / 6 lessons</p>
    <h1 class="architect-course-hero__title">SAP Architect Field Course</h1>
    <p class="lead architect-course-hero__lead">Two channels check the same customer’s credit. Both orders pass. Together they exceed the limit. Where would you change the design?</p>
    <div class="atlas-hero__actions">
      <a class="button button--primary" href="/skill-hub/sap-architecture-course/system-mindset/">Start lesson 1</a>
      <a class="button" href="/assets/downloads/sap-architect-workbook.txt" download>Download workbook (TXT)</a>
    </div>
  </div>
  <aside class="architect-course-hero__signal">
    <p class="eyebrow">The case</p>
    <h2>EUR 30,000 left.<br>Who gets it?</h2>
    <ol>
      <li>Customer limit of EUR 100,000</li>
      <li>Existing exposure of EUR 70,000</li>
      <li>Sales enters an order for EUR 20,000.</li>
      <li>The portal takes another EUR 20,000.</li>
    </ol>
  </aside>
</section>

<section class="section" id="route">
  <header class="section-heading">
    <p class="eyebrow">The route</p>
    <h2>From the customer’s email to a release decision</h2>
    <p>I would start with the email. If it says “received”, we have time to check credit. If the business has already made a binding promise, a later check may only tell us how much trouble we are in.</p>
  </header>
  <div class="course-route">
    <article class="course-route__item"><span class="course-route__number">01</span><div><h3><a href="/skill-hub/sap-architecture-course/system-mindset/">Who can promise the last EUR 30,000?</a></h3><p>Draw the two actions that compete for the same credit. Try splitting capacity between disconnected channels.</p></div><span class="course-route__tag">Boundary</span></article>
    <article class="course-route__item"><span class="course-route__number">02</span><div><h3><a href="/skill-hub/sap-architecture-course/integration/">Can I retry an SAP order after a timeout?</a></h3><p>Write the contract for a lost reply. Change the amount on a retry and predict what must happen.</p></div><span class="course-route__tag">Integration</span></article>
    <article class="course-route__item"><span class="course-route__number">03</span><div><h3><a href="/skill-hub/sap-architecture-course/data-and-intelligence/">Which credit balance can the portal show?</a></h3><p>Explain why two screens disagree. Decide what an assistant may say with only yesterday’s evidence.</p></div><span class="course-route__tag">Data and AI</span></article>
    <article class="course-route__item"><span class="course-route__number">04</span><div><h3><a href="/skill-hub/sap-architecture-course/extensions-and-automation/">Where should an SAP extension make a decision?</a></h3><p>Separate a warning, a block and a notification. Switch off the extension and follow the order.</p></div><span class="course-route__tag">Extensions</span></article>
    <article class="course-route__item"><span class="course-route__number">05</span><div><h3><a href="/skill-hub/sap-architecture-course/operations-security-resilience/">How do you recover an order without releasing it?</a></h3><p>Reconcile twelve attempts to eight orders. Define who can recover a reply and who may release credit.</p></div><span class="course-route__tag">Operations</span></article>
    <article class="course-route__item"><span class="course-route__number">06</span><div><h3><a href="/skill-hub/sap-architecture-course/architecture-room/">Would you release this SAP order portal?</a></h3><p>Defend a limited pilot. Then change one clause in the customer contract and reconsider the decision.</p></div><span class="course-route__tag">Review</span></article>
  </div>
</section>

<section class="section">
  <div class="course-brief">
    <div>
      <h2>How to check your work</h2>
      <p>Use the six blank cards in the workbook. For each requirement, name the owner and write a decision before opening the worked answer. Change one condition and mark which line of your design needs to change. If the answer depends on a configuration setting, name the log or test that would settle it.</p>
      <p>For the final review, give a colleague just your decision sheet. Can they say what the customer was promised, what support should do after a timeout and when to stop the pilot? If they need the rest of your slides, edit the sheet.</p>
      <p>The <a href="/labs/solution-architecture-bytes/credit-capacity/">credit management study</a> includes the SAP checks and an optional Python experiment. For a second case, try <a href="/labs/solution-architecture-bytes/offline-goods-receipt/">two scanners and one pallet</a>.</p>
    </div>
    <dl class="course-brief__facts">
      <div><dt>Audience</dt><dd>SAP consultants and practising architects</dd></div>
      <div><dt>Starting point</dt><dd>Basic order-to-cash knowledge</dd></div>
      <div><dt>Required tools</dt><dd>A text editor or paper</dd></div>
      <div><dt>Final output</dt><dd>A one-page architecture decision</dd></div>
    </dl>
  </div>
</section>

<figure class="course-visual">
  <img src="/assets/img/skill-hub/sap-architect-field-course-system-map.png" alt="An illustrated system map showing a business action moving through data, process, integration, operations, and business outcomes." width="1672" height="941" />
  <figcaption>Trace the customer’s action through the system. Mark the first point where the next order must see its effect.</figcaption>
</figure>

  <section>
    <h2>Sources and limits</h2>
    <p class="course-source">The decisions here belong to a fictional company. Check the configuration, logs and authorizations in your own SAP release before applying them.</p>
    <ul>
      {% for source in page.source_links %}
      <li><a href="{{ source.url | escape }}">{{ source.title | escape }}</a></li>
      {% endfor %}
    </ul>
    <p><a href="{{ page.ai_sidecar }}">Machine-readable course and sources</a></p>
  </section>
  {% include atlas/author-block.html %}
