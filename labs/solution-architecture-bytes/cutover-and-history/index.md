---
layout: solution-study
breadcrumb_label: Cutover and legacy history
study_sections:
  - id: what-has-to-be-live-on-monday
    label: Data boundary
  - id: architecture
    label: Systems and ownership
  - id: rehearse-a-small-cutover
    label: Migration flow
    exercise: true
  - id: who-can-call-off-the-move
    label: Go-live decision
  - id: study-title
    label: Practice questions
title: SAP S/4HANA cutover and access to legacy orders
description: Plan two trial migrations for open orders and retained history. Scope SAP migration cockpit work
  and define reconciliation, fallback and go-live criteria.
permalink: /labs/solution-architecture-bytes/cutover-and-history/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent editorial review of linked product scope and illustrative decisions. No customer deployment,
  delivery metrics or tenant tests are claimed.
search_intent: SAP S/4HANA cutover and access to legacy orders architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - delivery-release
  - logistics-master-data
  - lead-readiness
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: What Data Can Be Migrated?
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/886e1b9bf25245d093a98e0c635818e5.html
  - title: Migrate Data Using Staging Tables
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/29193bf0ebdd4583930b2176cb993268/87ffdbfebd504116b497c02d51ce5b58.html?locale=en-US
  - title: Creating Correction Files
    url: https://help.sap.com/docs/SAP_S4HANA_CLOUD/d5699934e7004d048c4801b552f3b013/682acc3ca592480785cbcc399b12c3e8.html
  - title: UK procurement notice, migration and data cleansing
    url: https://www.find-tender.service.gov.uk/Notice/005545-2022/PDF#page=5
related:
  - /labs/solution-architecture-bytes/migration-reconciliation/
  - /labs/solution-architecture-bytes/selective-bp-replication/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--cutover-and-history.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Migration reconciliation: prove the load before cutover"
    url: "/labs/solution-architecture-bytes/migration-reconciliation/"
  - type: "related_topic"
    title: "Selective BP replication: send only the customer block change"
    url: "/labs/solution-architecture-bytes/selective-bp-replication/"
# ai-discovery-managed:end
---
# SAP S/4HANA cutover and access to legacy orders

{% include labs/solution-byline.html %}

An order for ten units has shipped six. Sales wants to deliver four on Monday. The customer also wants a copy of last year’s invoice. Which of those requests requires a transaction in the new system?
{: .journal-lead}

Two questions from the [public research register](/labs/solution-architecture-bytes/market-demand/#md-008) shape my answer. Can the team repeat a load? Can someone still [explain a historical amount](/labs/solution-architecture-bytes/market-demand/#md-009)? A separate [procurement notice]({{ page.source_links[3].url }}) explicitly includes migration and cleansing work. The quantities here describe my proposed rehearsal.

## What has to be live on Monday?
{: #what-has-to-be-live-on-monday}

SAP describes the [initial data supported by the migration cockpit]({{ page.source_links[0].url }}), including open transactions. I would verify the exact migration object, release and supported document states before accepting a single order. The partly shipped order is my first challenge to the scope. Keep it in a separately owned resolution list until the team proves a supported way to handle it.

For eligible orders the requirement is continuity of fulfilment. For closed orders it is authorised retrieval with the right retention period. I would give Sales a link from the new business partner to an access-controlled history service. The records owner must be able to revoke permission without closing the user’s sales account.

## Which records get a new SAP identity?
{: #architecture}

If Sales asks about an old order on Monday, I care how quickly they can retrieve it and whether they can still change it. Those are two different migration requirements.

{% include labs/solution-architecture.html %}

If 39 open orders load and one closed order slips through, the total still reads 40. I would compare the two sets of source keys in both directions before reconciling money. The archive needs the same test.

## Rehearse a small cutover
{: #rehearse-a-small-cutover}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Two rehearsals with the same selection rules</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Legacy sales</strong><span>Snapshot T1</span><small>Record source keys and open quantities by unit. Log further changes from the cutoff.</small></li>
    <li><strong>Staging</strong><span>Translate references</span><small>Load approved partners before orders. Preserve the old and new keys and every reject reason.</small></li>
    <li><strong>S/4HANA</strong><span>40 eligible orders</span><small>Check quantity and value by currency and partner. Investigate every missing or extra line.</small></li>
    <li><strong>History service</strong><span>20 closed orders</span><small>Rebuild the link from the new customer number. Test a restricted user and a real retrieval task.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

The [staging table option]({{ page.source_links[1].url }}) here is documented for an on-premise release. For Public Edition I would check the available objects and [correction workflow]({{ page.source_links[2].url }}) independently. The integration risk is a repeat load that creates a second order while correcting the first. Rehearse on a reset target or prove a controlled restart for the affected object.

## Who can call off the move?
{: #who-can-call-off-the-move}

Between rehearsals let a clerk cancel one order and add a new one for the same amount. The total stays unchanged. A key-level [reconciliation](/labs/solution-architecture-bytes/migration-reconciliation/) must catch both. Have the business owner sign the differences and the time taken to resolve them.

I would agree the fallback deadline before the freeze. Until that point, keep the source ready to resume under a named release lead. Once the target accepts new live transactions, returning to the source needs a plan for those changes. Ask the lead to explain that recovery using an actual test order before approving the wave.
