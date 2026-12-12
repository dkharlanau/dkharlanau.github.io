---
layout: default
title: "Would you release this SAP order portal?"
description: "Write an SAP architecture decision record for an order portal. Defend a limited release and identify the evidence that would change its scope."
permalink: /skill-hub/sap-architecture-course/architecture-room/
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
search_intent: "What evidence should an SAP solution architect require before releasing a sales order portal?"
teaches: "Write a scoped release decision with counterexamples, residual risk and a reversal condition."
related:
  - /skill-hub/sap-architecture-course/operations-security-resilience/
  - /skill-hub/sap-architecture-course/
  - /labs/solution-architecture-bytes/credit-capacity/
  - /labs/solution-architecture-bytes/solution-navigator/
source_links:
  - title: "Credit capacity experiment and ten independent examples"
    url: https://github.com/dkharlanau/dkharlanau.github.io/blob/main/labs/solution-architecture-bytes/experiments/credit_capacity.py
  - title: "Google SRE Workbook on incident response"
    url: https://sre.google/workbook/incident-response/
  - title: "SAP Architecture Center"
    url: https://architecture.learning.sap.com/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/skill-hub--sap-architecture-course--architecture-room.json"
semantic_links:
  - type: "related_topic"
    title: "How do you recover an order without releasing it?"
    url: "/skill-hub/sap-architecture-course/operations-security-resilience/"
  - type: "related_topic"
    title: "SAP Architect Field Course"
    url: "/skill-hub/sap-architecture-course/"
  - type: "related_topic"
    title: "SAP credit management: who owns the available credit?"
    url: "/labs/solution-architecture-bytes/credit-capacity/"
  - type: "related_topic"
    title: "SAP solution design navigator — choose an implementation approach"
    url: "/labs/solution-architecture-bytes/solution-navigator/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/skill-hub/">Skill Hub</a></li><li><a href="/skill-hub/sap-architecture-course/">SAP Architect Field Course</a></li><li aria-current="page">Architecture room</li></ol></nav>

<article class="course-bite">
  <header>
    <p class="eyebrow">06 / Architecture review</p>
    <h1>Would you release this SAP order portal?</h1>
    <p class="lead">I would approve a narrower promise first. Let the customer submit a request and get a reference. Keep immediate credit confirmation out of scope until concurrent orders and uncertain outcomes have been tested in the target landscape.</p>
  </header>

  <section>
    <h2>Put three pieces of evidence on the table</h2>
    <p>In this fictional review, the portal team demonstrates that a submitted request survives a restart. The integration team can trace an order after a lost reply. The only concurrency evidence is a sequential Python model. Sales wants the button to say “Confirm order”.</p>
    <p>Ask Sales to read the confirmation email aloud. Ask Finance to name the check that accounts for the second EUR 20,000. Ask support to find both attempts without creating a third. Each person should point to a record someone else can inspect.</p>
    <p>The model explains why a hard limit needs coordination. It cannot prove SAP behavior under load. I would record that gap beside the decision, where the next reviewer can see it.</p>
  </section>

  <section>
    <h2>The decision I would circulate</h2>
    <p><strong>Scope.</strong> Pilot request capture for one agreed account group. Show “Request received, credit review pending” on screen and in the email. Keep fulfillment behind the existing approved control. Operations must reconcile all pilot references. Test recovery after a restart with two unacknowledged submissions.</p>
    <p><strong>Stop condition.</strong> If a receipt cannot be matched to durable work, suspend new intake. Keep status lookup available and reconcile the outstanding set. Turning off a button cannot undo a promise already sent.</p>
    <p><strong>Reopen.</strong> Finance and integration must show two competing orders, a lost response, a lower limit and a denied release. Bring both customer messages, the check logs, document references and final exposure. The hard limit is one acceptance criterion. Delivery commitments need separate evidence.</p>
    <div class="course-bite__artifact">
      <h3>Architecture room decision sheet</h3>
      <p>Write one page. Include a rejected alternative, its advantage, the evidence still missing and the person authorized to widen the pilot. Put the stop condition where the support lead will see it.</p>
      <details>
        <summary>Open the blank template</summary>
        <pre><code>Decision question: [one neutral sentence]
Context and constraint: [why now; what cannot change]
Options considered: [at least two]
Evidence reviewed: [cards, metrics, policies, diagrams]
Decision: [chosen option]
Trade-offs accepted: [what gets harder / later / more expensive]
Owners: [business, technical, operational]
Open risks + next proof: [what must be tested]
Review date: [when assumptions will be challenged again]</code></pre>
      </details>
    </div>
  </section>

  <section>
    <h2>Change one condition</h2>
    <p>The customer contract treats receipt of the request as acceptance. Can the pilot proceed with different wording on the button?</p>
    <aside class="course-bite__checkpoint">
      <details>
        <summary>Compare your decision with mine</summary>
    <p>I would stop. The contract has moved the binding moment ahead of the proposed control. Verify the interpretation with the commercial owner. Change the agreed process or prove the required controls before acceptance.</p>
    <p>My grading rule is simple. If this new fact leaves the release decision untouched, the original scope probably never described what the customer was buying.</p>
      </details>
    </aside>
    <p>Take your decision sheet to the <a href="/labs/solution-architecture-bytes/solution-navigator/">solution design navigator</a> and repeat the review for a warehouse without connectivity.</p>
    <p class="course-bite__links"><a href="/skill-hub/sap-architecture-course/operations-security-resilience/">← How do you recover an order without releasing it?</a><br><a href="/skill-hub/sap-architecture-course/">SAP Architect Field Course →</a></p>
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
