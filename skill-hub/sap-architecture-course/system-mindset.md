---
layout: default
title: "Who can promise the last EUR 30,000?"
description: "Draw the boundary for an SAP credit decision. Work through two concurrent orders, a shared limit and a case where separate channel budgets are safe."
permalink: /skill-hub/sap-architecture-course/system-mindset/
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
search_intent: "How should an SAP architect define the system boundary for shared customer credit?"
teaches: "Find the point where an order becomes binding and test competing claims on capacity."
related:
  - /skill-hub/sap-architecture-course/
  - /skill-hub/sap-architecture-course/integration/
  - /labs/solution-architecture-bytes/credit-capacity/
source_links:
  - title: "Credit capacity experiment and ten independent examples"
    url: https://github.com/dkharlanau/dkharlanau.github.io/blob/main/labs/solution-architecture-bytes/experiments/credit_capacity.py
  - title: "SAP KBA 3484173 on main segment checks"
    url: https://userapps.support.sap.com/sap/support/knowledge/en/3484173
# ai-discovery-managed:start
primary_topic: "sap-credit-management"
ai_sidecar: "/ai/pages/skill-hub--sap-architecture-course--system-mindset.json"
semantic_links:
  - type: "related_topic"
    title: "SAP Architect Field Course"
    url: "/skill-hub/sap-architecture-course/"
  - type: "related_topic"
    title: "Can I retry an SAP order after a timeout?"
    url: "/skill-hub/sap-architecture-course/integration/"
  - type: "related_topic"
    title: "SAP credit management: who owns the available credit?"
    url: "/labs/solution-architecture-bytes/credit-capacity/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/skill-hub/">Skill Hub</a></li><li><a href="/skill-hub/sap-architecture-course/">SAP Architect Field Course</a></li><li aria-current="page">Think in systems</li></ol></nav>

<article class="course-bite">
  <header>
    <p class="eyebrow">01 / System boundary</p>
    <h1>Who can promise the last EUR 30,000?</h1>
    <p class="lead">I would start the architecture review by asking Sales to show me the email the customer receives. One verb in that email can change the whole design.</p>
  </header>

  <section>
    <h2>Received or confirmed?</h2>
    <p>A portal says “Order received”. A salesperson says “You have the credit, I can confirm the order.” On the diagram both channels send a sales order to SAP. On the phone only one of them has made a commitment.</p>
    <p>Take a fictional customer with a EUR 100,000 hard limit. Existing exposure is EUR 70,000. The portal and Sales each receive a EUR 20,000 order. Freeze both screens before either order is saved. Both show EUR 30,000 available.</p>
    <p>Now press both buttons. The customer now has two confirmations. If both promises stand, exposure reaches EUR 110,000. Giving the screens a faster refresh changes the odds. It leaves the counterexample intact.</p>
  </section>

  <section>
    <h2>Draw the boundary around the shared decision</h2>
    <p>Before I draw an interface, I connect the two actions that compete for the same money. I would ask Finance to identify the liable account and the relevant credit segments. A sold-to number alone is a dangerous shortcut. The main segment check in the SAP example below is one reason to follow the actual check log.</p>
    <p>For this exercise I let both channels acknowledge receipt. A single decision step accounts for the first EUR 20,000 before evaluating the second. At EUR 90,000 the next request goes on hold. Credit approval here says nothing about stock or a delivery date.</p>
    <div class="course-bite__artifact">
      <h3>Your first architecture card</h3>
      <p>Write the exact sentence shown to the customer while SAP is unavailable. Underline the first action that could make the company liable. Put the owner of that action beside it.</p>
      <details>
        <summary>Open the blank template</summary>
        <pre><code>Business moment: [what just happened?]
State change: [before] → [after]
Decision owner: [system / role]
Inputs it trusts: [data + source]
Outputs it creates: [event, document, status]
Dependencies: [systems, people, time windows]
Failure behaviour: [what waits, retries, stops, or escalates?]
Evidence to collect: [IDs, timestamps, status, logs]</code></pre>
      </details>
    </div>
  </section>

  <section>
    <h2>Change one condition</h2>
    <p>The portal must confirm credit while disconnected. Finance offers the portal EUR 10,000 and Sales EUR 20,000 of exclusive capacity. Can both channels continue?</p>
    <aside class="course-bite__checkpoint">
      <details>
        <summary>Compare your decision with mine</summary>
    <p>Yes, within those allocations, if each side can durably consume its share once and the shared authority has already set both amounts aside. The downside is stranded capacity. The portal must hold a EUR 20,000 request even when Sales has used nothing.</p>
    <p>Now ask how Finance takes an unused allocation back. A disconnected portal may have spent it already. Until consumption and return are reconciled, I would keep that amount unavailable elsewhere.</p>
      </details>
    </aside>
    <p>Follow the numbers in <a href="/labs/solution-architecture-bytes/credit-capacity/">the credit capacity study</a>. Run the two order sequences before choosing a product.</p>
    <p class="course-bite__links"><a href="/skill-hub/sap-architecture-course/">← SAP Architect Field Course</a><br><a href="/skill-hub/sap-architecture-course/integration/">Can I retry an SAP order after a timeout? →</a></p>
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
