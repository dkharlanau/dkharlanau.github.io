---
layout: solution-study
breadcrumb_label: Dealer support assistant
study_sections:
  - id: two-sources
    label: Two lookups
  - id: architecture
    label: Systems and ownership
  - id: evidence
    label: Answer flow
    exercise: true
  - id: test-set
    label: Evaluation
  - id: study-title
    label: Practice questions
title: "An AI assistant for dealer questions about SAP orders"
description: "Scope a dealer assistant with SAP CAP, S/4HANA and Azure AI Search. Separate policy versions from order facts and test access before drafting replies."
permalink: /labs/solution-architecture-bytes/service-assistant/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "An AI assistant for dealer questions about SAP orders architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - ai-retrieval
  - ai-evaluation
  - ai-security
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-07-30"
  organisation: "UK Department for Business and Trade"
  kind: "Transparency record"
  finding: "The department describes answers grounded in public guidance, with links and manual review of a sample from a private beta."
  question: "What changes when the answer also depends on a private SAP order and an older policy?"
source_links:
  - title: "UK Department for Business and Trade · AI chatbot transparency record"
    url: https://www.gov.uk/algorithmic-transparency-records/dbt-ai-chatbot
  - title: "Microsoft · Security filters in Azure AI Search"
    url: https://learn.microsoft.com/azure/search/search-security-trimming-for-azure-search
  - title: "SAP S/4HANA Cloud Public Edition · Sales Order A2X, OData V4"
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/03c04db2a7434731b7fe21dca77440da/10ec8998a151440795e797cb098321bb.html?locale=en-US&version=2608.500
related:
  - /labs/solution-architecture-bytes/service-handover/
  - /labs/solution-architecture-bytes/returns-and-repair/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--service-assistant.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Keeping a customer case intact across chat, email and SAP"
    url: "/labs/solution-architecture-bytes/service-handover/"
  - type: "related_topic"
    title: "Customer returns and in-house repair in SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/returns-and-repair/"
# ai-discovery-managed:end
---
# An AI assistant for dealer questions about SAP orders

{% include labs/solution-byline.html %}

“Can I return the twelve motors on order 810?” I can find a beautifully written paragraph about returns and still give the dealer the wrong answer.
{: .journal-lead}

The [UK Department for Business and Trade]({{ page.source_links[0].url }}) describes a chatbot that summarises public guidance and points readers back to it. A dealer desk has a harder question. It needs a rule, an order and the right to see both. I would build the evidence screen first and price generated replies separately.

## A rule has a version. An order has an owner.
{: #two-sources}

Assume the contract says the return window depends on the terms accepted at checkout. A dealer ordered on 28 May under a 30-day policy. The window runs from the order date. A new 14-day rule took effect on 1 June. On 16 June, search ranks the new article first. Both articles are genuine.

My first requirement for the order interface is that the adviser can read only the customer’s permitted lines. I would implement that check in a service using CAP on SAP BTP. It derives the permitted accounts from the signed-in adviser and the verified customer context. It checks the order through an approved [S/4HANA Cloud Public Edition sales API]({{ page.source_links[2].url }}). A separate contract register maps the order to the accepted terms. I would verify that link in discovery before committing to an answer.

For guidance, [Azure AI Search can filter by group identifiers]({{ page.source_links[1].url }}). The service supplies those identifiers and checks the current entitlement again before displaying a passage. A text match on an identifier tells me nothing about the caller’s identity.

## Who chooses the applicable policy?
{: #architecture}

Try asking the same question twice, once with the accepted May revision and once with the current June text. If search ranking alone decides which one wins, a perfectly quoted paragraph can still produce bad advice.

{% include labs/solution-architecture.html %}

Remove May from the index while keeping June searchable. On day 19 I still want the adviser to see the elapsed time. I would suppress the eligibility suggestion until the original 30-day clause can be verified.

## Day 19 of a 30-day window
{: #evidence}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">The assistant can explain the deadline before anyone accepts a return</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Adviser</strong><span>Verify the dealer</span><small>Resolve the account from the session and the case. An order number alone grants no access.</small></li>
    <li><strong>CAP on BTP</strong><span>Read line 20</span><small>Check the account and product against S/4HANA. Look up the accepted contract revision.</small></li>
    <li><strong>Policy register</strong><span>May terms</span><small>Confirm the approved revision. Retrieve the permitted passage and calculate elapsed days.</small></li>
    <li><strong>Service desk</strong><span>Review the answer</span><small>Show 19 days elapsed, the 30-day rule and the remaining questions. Route missing evidence to a person.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

My proposed response would say that the request falls within the time window of the May terms. The adviser still has to verify product condition and any exclusions. A link to the accepted terms and a dated order reference make that distinction visible.

I would keep the account check, date calculation and policy selection in code. In the optional trial, the model sees only a small packet of approved facts. It can phrase a reply. It has no route to create a return or issue a credit.

## The most revealing question is identical
{: #test-set}

Run the same question under another dealer account. The second answer should disclose nothing about the first dealer’s order, including whether it exists. Repeat after withdrawing access during the session. Check the source links and any cached answer as well as the chat bubble.

An important failure mode is a convincing answer backed by the wrong edition. To test that risk, remove the accepted revision. I would show a handover to the contract owner, with the missing field named. If advisers can already resolve most questions from those two evidence panels, I would keep the panels and drop the generation cost.
