---
layout: default
title: "Which credit balance can the portal show?"
description: "Build a credit balance contract for an SAP portal. Trace payer, credit segment, time and missing evidence before a dashboard or an AI assistant explains a hold."
permalink: /skill-hub/sap-architecture-course/data-and-intelligence/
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
search_intent: "Which SAP credit exposure, segment and timestamp should a portal display?"
teaches: "Distinguish a historical observation from a current decision and capture missing evidence."
related:
  - /skill-hub/sap-architecture-course/integration/
  - /skill-hub/sap-architecture-course/extensions-and-automation/
  - /labs/solution-architecture-bytes/credit-capacity/
  - /labs/ai-ready/engineering-course/foundations/
source_links:
  - title: "SAP KBA 3484173 on main segment checks"
    url: https://userapps.support.sap.com/sap/support/knowledge/en/3484173
  - title: "SAP KBA 3042870 on exposure after segment reassignment"
    url: https://userapps.support.sap.com/sap/support/knowledge/en/3042870
  - title: "PostgreSQL documentation on transaction isolation and snapshots"
    url: https://www.postgresql.org/docs/current/transaction-iso.html
# ai-discovery-managed:start
primary_topic: "sap-credit-management"
ai_sidecar: "/ai/pages/skill-hub--sap-architecture-course--data-and-intelligence.json"
semantic_links:
  - type: "related_topic"
    title: "Can I retry an SAP order after a timeout?"
    url: "/skill-hub/sap-architecture-course/integration/"
  - type: "related_topic"
    title: "Where should an SAP extension make a decision?"
    url: "/skill-hub/sap-architecture-course/extensions-and-automation/"
  - type: "related_topic"
    title: "SAP credit management: who owns the available credit?"
    url: "/labs/solution-architecture-bytes/credit-capacity/"
  - type: "related_topic"
    title: "AI Engineering 01–03 — Foundations"
    url: "/labs/ai-ready/engineering-course/foundations/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/skill-hub/">Skill Hub</a></li><li><a href="/skill-hub/sap-architecture-course/">SAP Architect Field Course</a></li><li aria-current="page">Data and intelligence</li></ol></nav>

<article class="course-bite">
  <header>
    <p class="eyebrow">03 / Data and AI</p>
    <h1>Which credit balance can the portal show?</h1>
    <p class="lead">Give me the balance, the account it belongs to and the moment it was true. Then tell me which action the reader is allowed to take with it.</p>
  </header>

  <section>
    <h2>Two correct screens, one bad answer</h2>
    <p>At 09:00 a sales report shows a EUR 100,000 limit and EUR 70,000 exposure. At 09:01 the first order consumes EUR 20,000. At 09:02 the portal renders the report. Its footer says “Updated 09:02”. The customer asks why a EUR 20,000 order is on hold.</p>
    <p>The maths on the report is fine. The label is wrong. The page was rendered at 09:02. Its last complete observation was at 09:00. The decision at 09:02 saw only EUR 10,000 free.</p>
    <p>I would preserve the observation time, capture time and decision reference separately. The interface needs a completeness marker too. A refresh that skipped one source can give yesterday’s exposure a dangerously fresh timestamp. For the decision, trace the actual credit account, segment checks, currency and included commitments. A second segment may matter even when the local number looks generous.</p>
  </section>

  <section>
    <h2>What may the assistant say?</h2>
    <p>Give an assistant only the 09:00 report. A defensible answer is “The last complete reading showed EUR 30,000 available at 09:00. I cannot see the decision for this order.” I would ask for the authorized check result before explaining the block.</p>
    <p>Add the order reference and its check log. Now the explanation can cite the deciding check. A newer report alone still cannot establish which rule failed earlier. Respect the access boundary. Sales may see the order status without permission to inspect every overdue invoice.</p>
    <div class="course-bite__artifact">
      <h3>Data product sketch</h3>
      <p>Specify an as-of time, completeness rule, currency, account scope and permitted use. Write the message shown when the latest refresh failed but an old reading is still available.</p>
      <details>
        <summary>Open the blank template</summary>
        <pre><code>Name: [business-readable data product]
Consumer decision: [what it helps decide]
Source of truth: [system + entity]
Owner: [business role + technical steward]
Meaning: [key terms and grain]
Freshness: [expected delay]
Quality controls: [validity, completeness, reconciliation]
Access rule: [who may see/use it]
Known limits: [what it must not be used for]</code></pre>
      </details>
    </div>
  </section>

  <section>
    <h2>Change one condition</h2>
    <p>Finance sees a cleared payment. The credit view has not moved. Would you add the payment amount to the displayed balance as a temporary fix?</p>
    <aside class="course-bite__checkpoint">
      <details>
        <summary>Compare your decision with mine</summary>
    <p>No. The next update may already include the payment. Adding it again could create fictitious headroom. I would trace the cleared item, company code, segment assignment and exposure update together.</p>
    <p>The SAP support example below concerns a specific assignment change. Treat it as one hypothesis. An ordinary refresh delay needs different evidence and a different owner.</p>
      </details>
    </aside>
    <p>Run the <a href="/labs/ai-ready/engineering-course/foundations/">two missing reads in AI Engineering</a>. Both lose a value. Only one describes a timeout.</p>
    <p class="course-bite__links"><a href="/skill-hub/sap-architecture-course/integration/">← Can I retry an SAP order after a timeout?</a><br><a href="/skill-hub/sap-architecture-course/extensions-and-automation/">Where should an SAP extension make a decision? →</a></p>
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
