---
layout: default
title: "Can I retry an SAP order after a timeout?"
description: "Design a safe retry for an SAP order whose reply was lost. Distinguish an HTTP acknowledgement, a committed order and a new credit decision."
permalink: /skill-hub/sap-architecture-course/integration/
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
search_intent: "How do I recover an SAP order after a lost response without creating a duplicate?"
teaches: "Specify an idempotent request identity and a recovery path for an uncertain outcome."
related:
  - /skill-hub/sap-architecture-course/system-mindset/
  - /skill-hub/sap-architecture-course/data-and-intelligence/
  - /labs/solution-architecture-bytes/credit-capacity/
  - /labs/solution-architecture-bytes/offline-goods-receipt/
source_links:
  - title: "RFC 9110, section 15.3.3, 202 Accepted"
    url: https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3
  - title: "RFC 9110, section 9.2.2, idempotent methods"
    url: https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2
  - title: "Credit capacity experiment and ten independent examples"
    url: https://github.com/dkharlanau/dkharlanau.github.io/blob/main/labs/solution-architecture-bytes/experiments/credit_capacity.py
# ai-discovery-managed:start
primary_topic: "sap-integration"
ai_sidecar: "/ai/pages/skill-hub--sap-architecture-course--integration.json"
semantic_links:
  - type: "related_topic"
    title: "Who can promise the last EUR 30,000?"
    url: "/skill-hub/sap-architecture-course/system-mindset/"
  - type: "related_topic"
    title: "Which credit balance can the portal show?"
    url: "/skill-hub/sap-architecture-course/data-and-intelligence/"
  - type: "related_topic"
    title: "SAP credit management: who owns the available credit?"
    url: "/labs/solution-architecture-bytes/credit-capacity/"
  - type: "related_topic"
    title: "Offline warehouse goods receipt with SAP S/4HANA: MDK, CAP or RAP?"
    url: "/labs/solution-architecture-bytes/offline-goods-receipt/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/skill-hub/">Skill Hub</a></li><li><a href="/skill-hub/sap-architecture-course/">SAP Architect Field Course</a></li><li aria-current="page">Integration</li></ol></nav>

<article class="course-bite">
  <header>
    <p class="eyebrow">02 / Integration contract</p>
    <h1>Can I retry an SAP order after a timeout?</h1>
    <p class="lead">A timeout tells me when the caller stopped waiting. Before I repeat a write, I need a way to find the first attempt and a guarantee about what a repeat can do.</p>
  </header>

  <section>
    <h2>The response that never arrived</h2>
    <p>At 10:01 the portal sends order A for EUR 20,000. At 10:02 the customer gives up and clicks again. I would draw two timelines. On the first, the original request never reached the receiver. On the second, SAP saved the order and the reply was lost. The portal log can look identical.</p>
    <p>Assign a durable order reference before the first send. Keep it across browser refreshes. A fresh trace ID for every network attempt is useful, provided support can join all of them to the same order.</p>
    <p>In this example, a 202 response means the request was accepted for processing. Show the reference and where to check progress. A customer cannot infer credit approval from that response.</p>
  </section>

  <section>
    <h2>What does repeating B mean?</h2>
    <p>Request B for EUR 20,000 was held. A payment has since freed capacity. I would be very surprised if restarting middleware now released B. A repeat should return the current decision. An authorized reassessment is a separate operation, even if it uses exactly the same amount.</p>
    <p>Bind the reference to the account, amount, currency and revision. Reject a changed amount under that reference. Agree how long the receiver retains it. A short retention period saves storage at the cost of fewer safe recovery options after a long outage. Once that period expires, even an unchanged retry may be unsafe.</p>
    <div class="course-bite__artifact">
      <h3>Interface contract card</h3>
      <p>Write one example for a lost reply, one for a changed amount and one for a genuinely new order of the same value. Specify what the receiver persists and who resolves an unknown result.</p>
      <details>
        <summary>Open the blank template</summary>
        <pre><code>Business promise: [what change/question?]
Producer + truth owner: [role/system]
Consumer + use: [role/system]
Pattern: request-response | event | batch
Allowed delay: [minutes/hours + reason]
Idempotency key: [how repeats are detected]
Failure route: [retry, queue, manual recovery]
Monitoring owner: [named role]
Reconciliation: [how missing or wrong records are found]</code></pre>
      </details>
    </div>
  </section>

  <section>
    <h2>Change one condition</h2>
    <p>The gateway stores the request ID. SAP saves the order. The gateway crashes before storing the SAP document number. Its local lookup now returns nothing. Is a retry safe?</p>
    <aside class="course-bite__checkpoint">
      <details>
        <summary>Compare your decision with mine</summary>
    <p>I would leave the case open. The gateway record cannot prove the remote commit failed. Search by a trusted reference on the receiving side and inspect pending work. An empty, lagging replica is insufficient.</p>
    <p>If the receiving boundary cannot prevent duplicate effects or provide authoritative evidence, route the case to an operator. A retry counter in the gateway cannot close this gap.</p>
      </details>
    </aside>
    <p>Try the same failure on <a href="/labs/solution-architecture-bytes/offline-goods-receipt/">an offline goods receipt</a>. Which reference identifies the physical movement?</p>
    <p class="course-bite__links"><a href="/skill-hub/sap-architecture-course/system-mindset/">← Who can promise the last EUR 30,000?</a><br><a href="/skill-hub/sap-architecture-course/data-and-intelligence/">Which credit balance can the portal show? →</a></p>
  </section>

  <section>
    <h2>Try to break your duplicate rule</h2>
    <p>Put three rows on the contract card. A customer submits an order, retries it and places a second order for the same amount. Give each delivery a fresh message number. Which two rows should share an operation reference?</p>
    <details class="study-review">
      <summary>Check the grouping before counting orders</summary>
      <p>The first two belong together. Now label the rows A, B, B by mistake. You still get two references and can still be missing the second order. Check the membership of each group. The <a href="/labs/solution-architecture-bytes/idoc-reprocessing/">IDoc reprocessing study</a> includes a runnable version of that test for two address approvals.</p>
    </details>
  </section>

  <section>
    <h2>Sources and limits</h2>
    <p class="course-source">The decisions here belong to a fictional company. Check the configuration, logs and authorizations in your own SAP release before applying them.</p>
    <ul>
      {% for source in page.source_links %}
      <li><a href="{{ source.url | escape }}">{{ source.title | escape }}</a></li>
      {% endfor %}
    </ul>
    <p><a href="{{ page.ai_sidecar }}">Machine-readable lesson and sources</a></p>
  </section>
  {% include atlas/author-block.html %}
</article>
