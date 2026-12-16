---
layout: solution-study
breadcrumb_label: Joule for store launches
study_sections:
  - id: contract
    label: Decision rule
  - id: skill
    label: SAP and custom code
    exercise: true
  - id: evidence
    label: Failure rehearsal
  - id: study-title
    label: Practice questions
title: "A Joule skill for a retail launch across SAP and a store portal"
description: "Explore a read-only Joule Studio skill with CAP on BTP, SAP S/4HANA and a store portal. Check stock, listing status and late evidence before a retail launch."
permalink: /labs/solution-architecture-bytes/joule-retail-launch/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "A Joule skill for a retail launch across SAP and a store portal architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - ai-agents-mcp
  - integration-ownership
  - ai-evaluation
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-05-13"
  organisation: "LC Waikiki"
  kind: "SAP customer report"
  finding: "SAP describes a Joule Studio project that combines sales and procurement information and links employees to the relevant transaction."
  question: "Can a regional buyer explain why two stores are missing from a Friday launch?"
source_links:
  - title: "SAP · LC Waikiki and a custom Joule Studio experience"
    url: https://news.sap.com/2026/05/future-enterprise-autonomous/
  - title: "SAP Help · Skill and agent projects in Joule Studio, classic edition"
    url: https://help.sap.com/docs/joule-studio-classic/joule-studio-classic-edition/create-joule-studio-classic-edition-project?locale=en-US
  - title: "SAP Help · Encapsulating an API in an action project"
    url: https://help.sap.com/docs/joule-studio-classic/joule-studio-classic-edition/create-action-project
  - title: SAP CAP · Service integration
    url: https://cap.cloud.sap/docs/guides/integration/
related:
  - /labs/solution-architecture-bytes/joule-time-off/
  - /labs/solution-architecture-bytes/stock-analytics/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--joule-retail-launch.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Using Joule for leave requests in SAP SuccessFactors"
    url: "/labs/solution-architecture-bytes/joule-time-off/"
  - type: "related_topic"
    title: "Can a Power BI stock report keep up with SAP transfers?"
    url: "/labs/solution-architecture-bytes/stock-analytics/"
# ai-discovery-managed:end
---
# A Joule skill for a retail launch across SAP and a store portal

{% include labs/solution-byline.html %}

“Which stores can put the jacket on the shelf on Friday?” I would try to answer that question without Joule first. If two planners disagree with the same three reports open, a polished answer will only make the disagreement harder to see.
{: .journal-lead}

[SAP’s account of LC Waikiki]({{ page.source_links[0].url }}) describes bringing sales and purchasing information together in Joule. I borrowed the cross-system question. The jacket, the stores and the rule for a launch are my own example.

## Twelve stores, ten ready and two quite different problems
{: #contract}

For this pilot, a store needs a released product listing, a confirmed allocation of at least six jackets and a current display sign-off. Store 04 has four jackets. Store 09 has eight, but its sign-off feed missed the cutoff. Buying can act on the first issue. The second belongs to store operations.

My requirement for the interface is a row per permitted store, with a decision, reason, evidence time and link to the source. I would let a CAP service on SAP BTP evaluate the rule against approved S/4HANA reads and the store portal. It should return **ten ready, one short and one unknown**. An inbound purchase order is interesting context, but the jacket may still be at the distribution centre.

## What I would connect to Joule
{: #skill}

Joule handles the conversation. Our skill passes the question to a service we build on BTP. That service applies the launch rule and reads two systems. S/4HANA owns the listing and allocation in this example. The store portal owns the display check.

{% include labs/solution-architecture.html %}

I would ask the SAP team to show a released read for the actual allocation at store level. If it can only show stock at the distribution centre, I would leave readiness unresolved. A purchase order for six jackets tells me very little about Friday’s shelf.

### Follow a single request

The buyer asks Joule, “Which stores in the North can launch J7 on Friday?” The skill resolves the date and calls one read operation. This is the interface I would design for our service.

<pre class="study-request"><code>GET /launches/J7/readiness?region=North</code></pre>

That path belongs to our application. The region narrows the search. The caller’s verified identity limits which stores the service can return. The launch record supplies the date. An unclear date or region sends a question back to the buyer.

I would implement the rule in the SAP Cloud Application Programming Model (CAP) and run the service on SAP Business Technology Platform (BTP). The [CAP integration guide]({{ page.source_links[3].url }}) is the starting point for the remote reads. I would check the released SAP interfaces and the portal’s sign-off timestamps with the two system owners.

<div class="table-scroll study-table study-table--compact" tabindex="0" role="region" aria-label="Three of twelve stores with a released listing for J7">
  <table class="study-table__table">
    <caption>Three of the twelve stores · all three listings released</caption>
    <thead><tr><th scope="col">Store</th><th scope="col">Jackets allocated</th><th scope="col">Display sign-off</th><th scope="col">CAP result</th></tr></thead>
    <tbody>
      <tr><th scope="row">01</th><td>12</td><td>Current</td><td>Ready</td></tr>
      <tr><th scope="row">04</th><td>4</td><td>Current</td><td>Short by 2</td></tr>
      <tr><th scope="row">09</th><td>8</td><td>Missing</td><td>Unknown</td></tr>
    </tbody>
  </table>
</div>

CAP returns the counts and store-level reasons to the skill. This is the answer I would want Joule to give.

> Ten of twelve stores are ready. Buying needs two more jackets for store 04. Store 09 has enough stock allocated, but Store Operations still needs to confirm the display.

The buyer can open the evidence behind each exception. The skill cannot change an allocation, sign off a display or release the launch.

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Launch J7 · trace a read-only question to its two owners</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Regional buyer</strong><span>Friday · North</span><small>Resolve the launch ID and the twelve stores the buyer may see.</small></li>
    <li><strong>Joule Studio</strong><span>One bounded action</span><small>Pass the launch ID to the service. Never accept a store list as proof of permission.</small></li>
    <li><strong>CAP on BTP</strong><span>Join three checks</span><small>Read listings and allocations from SAP and display sign-off from the portal. Mark missing or stale evidence explicitly.</small></li>
    <li><strong>Buyer and store teams</strong><span>10 ready · 2 open</span><small>Open the shortage at 04 and the missing sign-off at 09. Leave all source records unchanged.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

I would configure one [Joule skill]({{ page.source_links[1].url }}) and expose the read through an [API action]({{ page.source_links[2].url }}). Those instructions cover Joule Studio, classic edition. Verify the available edition, destination, identity propagation and subscription in the customer tenant.

If I can only connect with a technical account, I need a proven mapping to the caller’s permitted region before a pilot.

## Would I trust a shorter list?
{: #evidence}

I would interrupt the portal after store ten. A partial answer that quietly drops two rows looks exactly like a smaller region. Compare returned rows with the authorised store list before producing the summary. On a partial integration failure, show which evidence is missing and its owner.

The simpler option is a saved Fiori report using the same read service. Give buyers both versions and a list of late stores. Count correct escalations and missed exceptions. If the report wins, keep it. The biggest risk is spending the project budget on conversation while nobody owns the definition of ready.
