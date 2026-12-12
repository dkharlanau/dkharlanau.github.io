---
layout: default
title: "Where should an SAP extension make a decision?"
description: "Decide what belongs in SAP and what belongs in a portal extension. Test a proposed credit rule against a second sales channel and a missed notification."
permalink: /skill-hub/sap-architecture-course/extensions-and-automation/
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
search_intent: "Should an SAP credit rule run in the core or in a side-by-side extension?"
teaches: "Use a bypass test to place business rules and design recovery for missed notifications."
related:
  - /skill-hub/sap-architecture-course/data-and-intelligence/
  - /skill-hub/sap-architecture-course/operations-security-resilience/
  - /labs/solution-architecture-bytes/credit-capacity/
  - /labs/solution-architecture-bytes/selective-bp-replication/
source_links:
  - title: "SAP Architecture Center"
    url: https://architecture.learning.sap.com/
  - title: "SAP KBA 3484173 on main segment checks"
    url: https://userapps.support.sap.com/sap/support/knowledge/en/3484173
  - title: "Credit capacity experiment and ten independent examples"
    url: https://github.com/dkharlanau/dkharlanau.github.io/blob/main/labs/solution-architecture-bytes/experiments/credit_capacity.py
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/skill-hub--sap-architecture-course--extensions-and-automation.json"
semantic_links:
  - type: "related_topic"
    title: "Which credit balance can the portal show?"
    url: "/skill-hub/sap-architecture-course/data-and-intelligence/"
  - type: "related_topic"
    title: "How do you recover an order without releasing it?"
    url: "/skill-hub/sap-architecture-course/operations-security-resilience/"
  - type: "related_topic"
    title: "SAP credit management: who owns the available credit?"
    url: "/labs/solution-architecture-bytes/credit-capacity/"
  - type: "related_topic"
    title: "Selective BP replication: send only the customer block change"
    url: "/labs/solution-architecture-bytes/selective-bp-replication/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/skill-hub/">Skill Hub</a></li><li><a href="/skill-hub/sap-architecture-course/">SAP Architect Field Course</a></li><li aria-current="page">Extensions and automation</li></ol></nav>

<article class="course-bite">
  <header>
    <p class="eyebrow">04 / Extensions and automation</p>
    <h1>Where should an SAP extension make a decision?</h1>
    <p class="lead">Run the proposed rule through a channel that never calls your extension. If the rule still has to hold there, you have just found a constraint on where it can live.</p>
  </header>

  <section>
    <h2>One small request from Sales</h2>
    <p>“When credit is low, warn the customer, stop the order and tell the account manager.” I would underline three verbs. They describe three quite different failures.</p>
    <p><strong>Warn.</strong> A portal can display an authorized, dated estimate. An old estimate may disappoint a customer. The binding decision still has to run when the order arrives.</p>
    <p><strong>Stop.</strong> Start with the configured SAP checks and the channels that reach them. If a salesperson can bypass the portal, a portal-only block cannot enforce the shared rule. Prove the required behavior across both entry points before proposing another credit engine.</p>
    <p><strong>Tell.</strong> A missed notification can be recovered later if a durable worklist identifies the pending cases. That makes it a good candidate for separate automation. The downside is a second queue to operate and reconcile.</p>
  </section>

  <section>
    <h2>Turn the extension off</h2>
    <p>Disable the notification worker in a test landscape. Submit A and B. I expect the original credit decisions to survive. When the worker returns it should discover the pending task, check the current decision and avoid sending a stale request for approval.</p>
    <p>Now disable the decision service instead. The same fallback would be dangerous. I would acknowledge receipt only where the request can be durably retained and later reconciled. Otherwise tell the customer submission failed or is uncertain, as the evidence permits.</p>
    <div class="course-bite__artifact">
      <h3>Extension placement note</h3>
      <p>Name the supported integration point you would need to verify for your edition. Record what happens when it is unavailable, which team owns upgrades and what would let you remove the extension.</p>
      <details>
        <summary>Open the blank template</summary>
        <pre><code>Requested outcome: [business change]
Current process owner: [role]
Canonical object/state: [what must remain true]
Candidate homes: [standard | in-app | side-by-side | process change]
Why this placement: [lifecycle + ownership reasoning]
Integration needs: [events/APIs/data]
Security boundary: [identity + permissions]
Operational owner: [who supports it]
Exit or reversal path: [how it is retired or replaced]</code></pre>
      </details>
    </div>
  </section>

  <section>
    <h2>Change one condition</h2>
    <p>Legal now requires a recorded acknowledgement before a specific class of orders may be released. Can the notification still be asynchronous?</p>
    <aside class="course-bite__checkpoint">
      <details>
        <summary>Compare your decision with mine</summary>
    <p>The message can travel asynchronously. Release must wait for the required acknowledgement. Attach it to the correct order revision and record who was allowed to give it. An amended order may need fresh evidence.</p>
    <p>I would test a direct order, an outdated acknowledgement and a missing one. If the direct route can still release, the extension is enforcing a screen convention.</p>
      </details>
    </aside>
    <p>Compare <a href="/labs/solution-architecture-bytes/selective-bp-replication/">sending the latest partner value with preserving every transition</a>. Which one would an auditor need here?</p>
    <p class="course-bite__links"><a href="/skill-hub/sap-architecture-course/data-and-intelligence/">← Which credit balance can the portal show?</a><br><a href="/skill-hub/sap-architecture-course/operations-security-resilience/">How do you recover an order without releasing it? →</a></p>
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
