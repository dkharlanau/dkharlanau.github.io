---
layout: solution-study
breadcrumb_label: Business partner onboarding
study_sections:
  - id: one-supplier-or-two-legal-entities
    label: Identity policy
  - id: architecture
    label: Systems and ownership
  - id: where-the-request-can-stop
    label: Approval flow
    exercise: true
  - id: what-if-approval-succeeds-only-at-the-hub
    label: Distribution risk
  - id: study-title
    label: Practice questions
title: Business partner onboarding with SAP MDG and S/4HANA
description: Decide when to create or extend a business partner across company codes. Design an SAP MDG approval,
  distribution and duplicate-review pilot.
permalink: /labs/solution-architecture-bytes/partner-onboarding/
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
search_intent: Business partner onboarding with SAP MDG and S/4HANA architecture, pilot size and delivery risks
career_impact: mapped
career_skills:
  - logistics-mdg
  - integration-ownership
  - lead-stakeholders
tags:
  - enterprise-architecture
  - sap-s4hana
  - solution-design
hide_global_cta: true
structured_data:
  type: TechArticle
source_links:
  - title: Creating a Business Partner
    url: https://help.sap.com/docs/SAP_MASTER_DATA_GOVERNANCE/1b769cd8013643adac309014c812427e/0883ee50b351bb7ee10000000a445394.html?locale=en-US&state=PRODUCTION&version=MDG70.latest
  - title: Duplicate Check
    url: https://help.sap.com/docs/SAP_MASTER_DATA_GOVERNANCE/1b769cd8013643adac309014c812427e/4d523f354bf74b049cfd5f59aa56aac4.html?locale=en-US&state=PRODUCTION&version=MDG70.latest
  - title: Changing a Business Partner
    url: https://help.sap.com/docs/SAP_MASTER_DATA_GOVERNANCE/1b769cd8013643adac309014c812427e/9bd6ed5024226766e10000000a445394.html
  - title: National Wealth Fund, due diligence RFI
    url: https://www.find-tender.service.gov.uk/Notice/021149-2026/PDF#page=2
related:
  - /labs/solution-architecture-bytes/selective-bp-replication/
  - /labs/solution-architecture-bytes/approval-routing-and-identity/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--partner-onboarding.json"
entity_mentions:
  - "sap-s4hana"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Selective BP replication: send only the customer block change"
    url: "/labs/solution-architecture-bytes/selective-bp-replication/"
  - type: "related_topic"
    title: "SAP invoice approval: routing, identity and four-eyes control"
    url: "/labs/solution-architecture-bytes/approval-routing-and-identity/"
# ai-discovery-managed:end
---
# Business partner onboarding with SAP MDG and S/4HANA

{% include labs/solution-byline.html %}

Purchasing asks for a new supplier. Sales recognises the name as a customer. Finance finds two registration numbers and wants to know which entity will issue the invoice. How many records would you create?
{: .journal-lead}

The [National Wealth Fund’s request for information]({{ page.source_links[3].url }}) includes due diligence for supplier onboarding and customer screening. Those checks need their own policy and evidence. I am taking a narrower question into the workshop. Once the owner has cleared an entity, who can introduce it into another company code?

## One supplier or two legal entities?
{: #one-supplier-or-two-legal-entities}

I would ask the steward for three decided examples. Bring one spelling variant, two subsidiaries that share an address and an existing customer becoming a supplier. Ask which identifier settled each case and who had permission to inspect it. A matching address can start a review. It cannot settle legal identity.

SAP Master Data Governance (MDG) documents [business partner creation]({{ page.source_links[0].url }}), [duplicate checks]({{ page.source_links[1].url }}) and [change request approval and validation]({{ page.source_links[2].url }}). I would test both the create and extend options against the client’s configured data model. Our acceptance requirement is an explainable decision on the legal entity and a separate decision on the requested role.

## What survives the approval in MDG?
{: #architecture}

I would ask the buyer to demonstrate a purchase against the approved organisation. An email confirming a completed governance request tells us very little about the receiving system’s view of that supplier.

{% include labs/solution-architecture.html %}

Reject one purchasing code in the target after the hub approves BP 72. The buyer should see an outstanding extension on the same request. I would fix the mapping and reconcile the original partner before allowing another creation request.

## Where the request can stop
{: #where-the-request-can-stop}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Trace the request for a purchasing role in company B</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Procurement</strong><span>Request R16</span><small>The requester supplies evidence of the entity and the purchasing relationship. Bank changes follow another workflow.</small></li>
    <li><strong>Data steward</strong><span>Existing BP 72</span><small>Check the candidates and document why BP 72 belongs to the same entity.</small></li>
    <li><strong>Company owner</strong><span>Extend BP 72</span><small>Approve the supplier role and the permitted organisational data. Retain the request reference.</small></li>
    <li><strong>Target system</strong><span>Ready to order</span><small>Validate the receiving record and purchasing view before advising the buyer that the supplier is usable.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

The hub can finish a request while the integration to the target is waiting for a code mapping. I would display two timestamps in the buyer’s view, one for activation and another for readiness in that organisation. The distinction saves a second onboarding request the next morning.

## What if approval succeeds only at the hub?
{: #what-if-approval-succeeds-only-at-the-hub}

Disable one mapping, approve R16 and let Procurement try to order. The failure belongs in a distribution queue with the business partner key and target organisation. Correct the mapping and replay the intended change against the existing record. Ask the buyer to prove that the target has the role only where requested.

The risk is broader than duplicates. A broadly authorised support user may see withheld payment details while investigating a purchasing error. I would bring that user to the test and inspect both the screen and the error payload. The [selective replication study](/labs/solution-architecture-bytes/selective-bp-replication/) explores what can safely leave the hub.
