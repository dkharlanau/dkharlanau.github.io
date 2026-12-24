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
last_modified_at: '2026-12-24'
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

When a business question depends on several systems, define the decision before you connect a language model to the data. The model should explain a result that the organisation can reproduce, rather than invent a sensible-looking answer from fragments that have different meanings.
{: .journal-lead}

Imagine a retail company plans to launch a new jacket in twelve stores on Friday. The regional buyer asks which stores are ready. The product has been listed in SAP, the distribution centre has jackets in stock and a store portal contains display checks. Each of these facts is useful, but none on its own proves that a particular store can launch on Friday.

[SAP's account of LC Waikiki]({{ page.source_links[0].url }}) describes a custom Joule experience bringing sales and purchasing information together. I would use that type of cross-system question to explore how an enterprise copilot can be useful. Our example is a proposed design for launch readiness, not a description of that company's implementation.

## Define readiness where the business owners can see it
{: #contract}

First I would gather three people: a buyer responsible for the product, the team managing allocation, and a representative of store operations. Ask them to define what they mean by a ready store. Our working rule is that the product must be listed for the store, at least six jackets must be allocated to that store under the agreed launch plan, and there must be a current display sign-off in the store portal.

This is a deliberately limited requirement. In another company, allocation alone might not be enough, because the products must physically arrive before launch. That could require a confirmed receipt or another warehouse event. The rule has to express the actual operating requirement, and its name should not promise more than its evidence can prove. For our pilot, allocation is the agreed logistics criterion, not proof that every jacket is already on a shelf.

The rule has three possible answers. Ready means we have all the required evidence and it satisfies the rule. Not ready means an authoritative current source shows a condition that fails. Unknown means we cannot establish the decision with the evidence we have. When a trusted record shows a shortage, that is a known problem; when the portal does not return a sign-off, we may have a communication problem, a late update or a missing business action. Treating both as zero is an easy way to send a task to the wrong team.

Suppose store 04 has four jackets allocated and a current sign-off. The buyer needs two more allocated. Store 09 has eight jackets allocated, but the display confirmation has not arrived by the agreed cutoff. Operations needs to find out what happened. The other ten meet the defined criteria. Our result is ten ready, one short and one unknown. That distinction is the main deliverable. A conversational interface is only one way of presenting it.

## Build the rule once and make it available through a bounded service
{: #skill}

I would use SAP Business Technology Platform, or BTP, to host a small service built with the SAP Cloud Application Programming Model, known as CAP. CAP is a framework for defining business services, models and application logic. In this case it owns the implementation of our readiness rule, but it does not take over the data ownership belonging to the operational systems.

{% include labs/solution-architecture.html %}

The application reads from approved SAP interfaces and from the store portal. In our example, SAP S/4HANA owns the listing and allocation evidence, while the portal owns the display confirmation. The launch service needs a reliable way to relate these records. That may require mapping SAP site identifiers to the portal's store identifiers, and including the product and launch identity so that a confirmation for a previous launch cannot satisfy the new one.

The [CAP service integration guide]({{ page.source_links[3].url }}) explains the framework's support for consuming remote services. I would first investigate the released APIs and authorised read patterns available in the SAP system and agree the portal's API contract. A source might return stock in a distribution centre but not a confirmed allocation to a particular store. In that case I would record the missing evidence and discuss a suitable interface with the allocation owner. I would not substitute a different quantity merely because it was easier to retrieve.

The service's job is to accept a specific launch identity and a permitted area, establish the complete list of stores within that scope, retrieve the necessary facts, evaluate the rule and return the result with its evidence. It also needs a version of the rule and a time for the decision. If the buyer reviews the launch the next day, we should be able to tell the difference between an updated evidence record and a change in the definition of readiness.

Access control belongs in this service and the connected applications. A buyer who can see the North region must not be able to obtain a list of stores in the South simply by asking the model. The caller's authenticated identity and approved scope determine the eligible stores. The region mentioned in a prompt is only a selection within that authorised scope. CAP provides declarative service and instance restrictions; its [authorization guide](https://cap.cloud.sap/docs/guides/security/authorization) describes the role- and attribute-based mechanisms. I would design and test the right scope for the chosen identity and integration configuration before exposing the service to Joule.

### Follow the buyer's question through the layers

The regional buyer asks which stores in the North can launch the jacket on Friday. Joule resolves the intended launch, including its date, and invokes a bounded read operation on our service. Here is a possible interface, which I would define for the custom application rather than present as a standard SAP endpoint.

<pre class="study-request"><code>GET /launches/J7/readiness?region=North</code></pre>

The service takes launch J7 and the requested North region. It independently verifies the caller's scope, then reads the appropriate records. The business application should return one result for each authorised store expected in the selected launch. For each result, include the status, reason, source reference and evidence time. The response may also contain aggregate counts calculated from the same rows, so nobody needs to reconstruct those totals from a language model's interpretation.

Let's look at three stores. The first has twelve jackets and a current display confirmation. Store 04 has four jackets and a current display confirmation. Store 09 has eight jackets, but confirmation is missing. All three have a released listing. These facts give us three different decisions, which we can examine in the table after listening.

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

I would want Joule to give this answer: “Ten of twelve stores are ready under the current definition. Store 04 is short by two jackets, so Buying should investigate the allocation. Store 09 has enough stock allocated, but Store Operations still needs to confirm the display.” The buyer can then open an authorised link to the source record for each exception. It should not release the launch, change an allocation or sign off a display. Those are separate business operations, and this particular skill has no reason to perform them.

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

[Joule Studio's classic edition project documentation]({{ page.source_links[1].url }}) and its [API action documentation]({{ page.source_links[2].url }}) describe ways to create a skill and encapsulate a service operation. The exact tooling can vary by edition, availability and tenant configuration. I would first prove the CAP service contract with an approved test caller, then register one read-only action, verify its authentication and destination setup, and test the same cases through the conversational interface. The standard report is another consumer of the same service.

There is a particular risk with technical accounts. If a destination authenticates as an integration identity rather than the individual buyer, that identity's permitted access may be broader. The service then needs a trusted, independently verified mapping to the user's store permissions, not a user name supplied by the prompt. If the required identity and scope cannot be established, defer the integration. Security is not something a polite instruction to an LLM can provide.

## A short answer can hide missing data
{: #evidence}

Now imagine a failure in the connection to the portal halfway through the retrieval. The service reads ten store confirmations and never receives the last two. A dangerous response would be a neat list of ten stores saying that every one is ready. The buyer cannot tell whether the region has ten stores or whether the service lost evidence for two.

I would compare the evidence against the expected authorised store list, which is established independently of the portal responses. Missing rows become explicit unknown results unless another authoritative rule condition establishes that the store is not ready. Include the source failure and the team responsible for investigation. Likewise, if the feed returns an old sign-off for this store and a different launch, it does not satisfy our rule. Freshness is a business contract defined with the store portal owner; it is not simply the timestamp of the most recent API request.

The read service can retry transient failures within a bounded time limit, but after that it should return an incomplete evidence status. It should not make the buyer wait indefinitely or silently use an expired result. I would record a request correlation identifier and operation timings, so we can distinguish a slow portal from slow language model processing. For the pilot, use approved test data; avoid recording commercially sensitive store-level details in unrestricted logs.

For evaluation, test the same twelve-store scope through a Fiori report and Joule. Change store 04's allocation from four to six, withdraw a store's listing, delay a portal confirmation and request an unauthorised region. Ask participants to identify the correct owner and next action. Measure missed exceptions, scope violations, incorrect totals, evidence freshness and the time required to investigate. If the saved report produces better decisions with less complexity, keep the report. The CAP service remains useful in either case. The downside of the conversational option is an additional identity boundary, more response tests and the possibility of an incomplete explanation. A report is usually easier to inspect when buyers need to compare every store simultaneously; Joule is attractive when an employee needs a specific exception and a direct path to its evidence.

My mental model is scope, evidence, decision, explanation. Scope establishes which objects belong in the answer. Evidence shows what their owners know. A deterministic rule establishes the decision. The conversational layer explains it. By organising the architecture in that order, we limit what the model can get wrong and make the same business judgment available to more than one interface.

**After listening: Reconcile the expected store list.** Use the twelve-store example and remove two portal responses or request an unauthorised region. Compare the number of expected stores, known shortages and unknown outcomes. Twelve local rule assertions passed; no SAP, CAP or Joule service was deployed or queried.

## Update log

- **24 December 2026:** Expanded the narrated read-only architecture for launch evidence, CAP rule ownership, access scope, incomplete data and a comparison with a saved report.
