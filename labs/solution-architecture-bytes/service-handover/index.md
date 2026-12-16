---
layout: solution-study
breadcrumb_label: Contact centre handover
study_sections:
  - id: what-travels
    label: Handover contract
  - id: architecture
    label: Systems and ownership
  - id: one-request
    label: Conversation flow
    exercise: true
  - id: two-claims
    label: Separate claims
  - id: study-title
    label: Practice questions
title: "Keeping a customer case intact across chat, email and SAP"
description: "Design a contact centre around SAP Service Cloud Version 2 and S/4HANA. Test chat handover, repeated emails, case ownership and order changes."
permalink: /labs/solution-architecture-bytes/service-handover/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "Keeping a customer case intact across chat, email and SAP architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - integration-patterns
  - integration-ownership
  - sales-o2c
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-11-06"
  organisation: "Link Group"
  kind: "Contract notice"
  finding: "The buyer wants customers to reach a human adviser with their conversation history intact across channels."
  question: "If the caller also sent an email, how many cases and replacement orders should exist?"
source_links:
  - title: "Link Group · Replacement of Corporate Telephony and Contact Centre Environment"
    url: https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV568226
  - title: "SAP Service Cloud Version 2 · First channel in inbound emails"
    url: https://help.sap.com/docs/CX_NG_SVC/56436b4e8fa84dc8b4408c7795a012c4/79e7a6edb78b41bcb3da69269da6b0a0.html
  - title: "SAP Service Cloud Version 2 · Sales order replication configuration"
    url: https://help.sap.com/docs/CX_NG_SALES_SVC/8bd4421e7f9542208c9918dbe8046714/9d08aa9983324d43adaa82a0bd389734.html
related:
  - /labs/solution-architecture-bytes/service-assistant/
  - /labs/solution-architecture-bytes/b2b-order-portal/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--service-handover.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "An AI assistant for dealer questions about SAP orders"
    url: "/labs/solution-architecture-bytes/service-assistant/"
  - type: "related_topic"
    title: "B2B order portal connected to SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/b2b-order-portal/"
# ai-discovery-managed:end
---
# Keeping a customer case intact across chat, email and SAP

{% include labs/solution-byline.html %}

“I’ve already told the bot.” That is the sentence I would use to open a contact centre workshop. I want the adviser to show me exactly which part of the conversation survived the transfer.
{: .journal-lead}

[Link Group’s notice]({{ page.source_links[0].url }}) asks for a handover with useful context and for integration with existing applications. I would use that requirement as an acceptance test for a distributor using SAP. Its customers can report a short delivery through a portal, an email or a phone call. A single incident can generate all three.

## What would I put on the adviser’s screen?
{: #what-travels}

Give the adviser the verified account, the order line, the customer’s last request and a link to the permitted conversation. Show the source of each field. “Three boxes missing” is a claim until someone checks the delivery. A bot summary can quietly turn that sentence into “send three boxes”.

In my design the contact centre owns the interaction history. SAP Service Cloud Version 2 owns the case, queue and named adviser. S/4HANA owns fulfilment. I would start by testing [sales order replication]({{ page.source_links[2].url }}) for this landscape, including the status fields the adviser actually needs. A replicated order is a useful reference. The fulfilment team checks the current delivery before authorising a replacement.

## What should survive a dropped call?
{: #architecture}

I would ask the adviser to reconnect without asking the buyer to repeat the whole story. Then I would send a second complaint for the same order. The design needs to make the first task easy and the second one difficult to merge by accident.

{% include labs/solution-architecture.html %}

A caller reporting damage to the same line passes an order-number search. I would keep that claim separate from the shortage of three boxes. A matching interaction can save an adviser time. Only the fulfilment owner should decide the remedy.

## One missing delivery, three conversations
{: #one-request}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Recover case C41 even if the voice transfer fails</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Portal chat</strong><span>Order 810 · line 20</span><small>The signed-in buyer reports three missing boxes. Record the interaction and its verified account.</small></li>
    <li><strong>Case desk</strong><span>C41 assigned</span><small>Store the customer’s words and the reference to the original transcript. Name a queue owner.</small></li>
    <li><strong>Email and phone</strong><span>Two more contacts</span><small>Check the caller’s account and delivery. Let the adviser attach matching evidence to C41.</small></li>
    <li><strong>Fulfilment</strong><span>One decision</span><small>Check the live delivery and any earlier remedy. Record the decision and its SAP reference before closing.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

I would give the handover service a durable record of the channel ID, interaction ID and resulting case reference. If the phone queue times out, the recovery screen should show the adviser the original case and the callback owner. An email sent later has its own identity. The order line helps find candidate cases, but one line can have two real shortages.

SAP documents [how the first email channel determines case creation]({{ page.source_links[1].url }}) when one message addresses several channels. I would test that rule with both mailbox orders. Matching a separate call to an existing complaint remains a design decision.

## The second email may be the important one
{: #two-claims}

Now suppose the customer reports a crushed carton from the same order. I would open a linked damage case with its own evidence and owner. The downside is another item in the adviser’s queue. Combining the claims risks closing the damage investigation as soon as the missing boxes ship.

Ask an adviser to reconnect after a dropped call using only the case history. If they can continue without asking the customer to repeat the story, measure how long that took and whether they found the correct delivery. A shorter call with the wrong order is an expensive improvement.
