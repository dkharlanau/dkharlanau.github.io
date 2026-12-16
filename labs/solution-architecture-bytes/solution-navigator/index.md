---
layout: default
title: Enterprise solution design navigator
description: Frame enterprise workshops around business outcomes, system ownership, viable options and evidence
  for a solution decision.
permalink: /labs/solution-architecture-bytes/solution-navigator/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent editorial review of the decision method and illustrative enterprise scenarios.
search_intent: Enterprise integration, AI and SAP solution architecture workshop decisions
career_impact: mapped
career_skills:
- integration-cleancore
- integration-patterns
- lead-decision
tags:
- enterprise-architecture
- business-ai
- sap-s4hana
- solution-design
- integration
hide_global_cta: true
structured_data:
  type: TechArticle
# ai-discovery-managed:start
primary_topic: "solution-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--solution-navigator.json"
entity_mentions:
  - "business-ai"
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "same_domain"
    title: "Enterprise architecture market demand — public RFPs and real projects"
    url: "/labs/solution-architecture-bytes/market-demand/"
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "parent_context"
    title: "SAP and AI learning labs"
    url: "/labs/"
  - type: "related_topic"
    title: "Business Request Radar — enterprise architecture problems and options"
    url: "/labs/solution-architecture-bytes/business-requests/"
  - type: "related_topic"
    title: "From a supplier PDF to an ERP transaction"
    url: "/labs/business-ai/document-to-erp-ai/"
  - type: "related_topic"
    title: "Controlling access to ERP tools for AI agents"
    url: "/labs/business-ai/erp-agent-gateway/"
# ai-discovery-managed:end
---
# Enterprise solution design navigator

A workshop request may arrive as “we need a mobile app” or “we need a B2B portal”. Before choosing a platform, I would ask which business action the current landscape cannot support and where the outcome becomes binding.

Use the [solution studies](/labs/solution-architecture-bytes/) to compare complete designs. The navigator helps turn the discussion into a decision that another team can challenge.

## Start with the business journey

For a B2B order portal, map the buyer organisation, price agreement, quote, order acceptance, fulfilment and invoice. The buyer may approve a purchase before the seller accepts it. Establish which system owns each state and who can resolve a disagreement.

For an [offline mobile application](/labs/solution-architecture-bytes/offline-mobile-operations/), map the physical task, local capture, server acceptance and SAP posting. Ask whether work may proceed while disconnected. That answer determines whether a pending submission is sufficient or an online confirmation is mandatory.

## Compare two sides of a decision

I would put two process owners in the room and ask them to work through the same event independently. Compare the answers before showing either diagram.

- **Which version did the reviewer see?** Compare [supplier evidence](/labs/solution-architecture-bytes/supplier-risk-evidence/) with an [IT change draft](/labs/solution-architecture-bytes/it-change-review/). Replace a source during review and decide which result stays actionable.
- **Who can confirm the operation?** Compare an [integration cutover](/labs/solution-architecture-bytes/integration-cutover/) with [payout reconciliation](/labs/solution-architecture-bytes/processor-settlement/). Give each team a missing acknowledgement.
- **Is the work late or is the record late?** Compare a [field installation](/labs/solution-architecture-bytes/field-installation-orchestration/) with a [split order](/labs/solution-architecture-bytes/order-process-mining/). Name the authoritative clock and the person who can act.
- **How fresh is the decision?** Compare a [withdrawn product](/labs/solution-architecture-bytes/catalogue-stream/) with a [cancelled subscription](/labs/solution-architecture-bytes/subscription-access/). Give both teams an older event and ask which record can overrule it.
- **Who accepts the assignment?** Play back the correction in [meeting notes](/labs/solution-architecture-bytes/meeting-actions/), then route a [mixed support ticket](/labs/solution-architecture-bytes/ticket-routing/). Ask when the system should leave the owner blank.
- **How long can we wait?** Give the [travel desk](/labs/solution-architecture-bytes/trip-recovery/) a hotel deadline and the [inspection team](/labs/solution-architecture-bytes/visual-inspection/) a backlog of flagged cartons. Work out when human review stops being a viable fallback.
- **Who can make a promise?** Compare a distributor’s approval in the [B2B portal](/labs/solution-architecture-bytes/b2b-order-portal/) with a changed date in [supplier collaboration](/labs/solution-architecture-bytes/supplier-collaboration/). Mark the point at which each side can rely on the other’s answer.
- **Can the shift finish?** Lose the connection during [warehouse receiving](/labs/solution-architecture-bytes/offline-mobile-operations/) and during [shop floor execution](/labs/solution-architecture-bytes/production-execution/). Which physical actions can safely continue?
- **What counts as delivery?** Trace a sender’s [electronic invoice](/labs/solution-architecture-bytes/electronic-invoicing/) into the recipient’s [AP intake queue](/labs/solution-architecture-bytes/invoice-intake/). Locate the first check that can recognise a second copy.
- **Where did the spare part go?** Follow it from a [field visit](/labs/solution-architecture-bytes/field-service-billing/) to a [repair depot](/labs/solution-architecture-bytes/returns-and-repair/). Identify who can still correct a charge.
- **Which identity survives a move?** Take an approved [business partner](/labs/solution-architecture-bytes/partner-onboarding/) through [cutover and archive retrieval](/labs/solution-architecture-bytes/cutover-and-history/). Prove the new key still finds the old invoice.
- **Who can act at night?** Bring a missed [transport booking](/labs/solution-architecture-bytes/transport-network/) to the [integration support desk](/labs/solution-architecture-bytes/integration-support/). Give the analyst just the references available during an outage.

## Choose the boundary

| Business need | First route to investigate | What could change the choice |
|---|---|---|
| Search freshness | Test queries on the catalogue database | Load or ranking needs may justify a separate index with replay and reconciliation |
| Support routing | Compare keyword rules with a human dispatcher | Try a classifier if labelled examples cover each language and mixed requests |
| Visual inspection | Fix lighting and check a known label position | Try anomaly detection when normal variation defeats the optical rule |
| B2B sales | Existing commerce platform and supported ERP integration | A narrow partner workflow may justify a separate CAP service |
| Offline work | Standard mobile or warehouse capability, then MDK and Mobile Services | A hard real-time commitment rules out offline finalisation |
| Supplier collaboration | Existing network or EDI agreement | Portal-only suppliers may need a separately operated channel |
| Transport planning | Shipper TM or provider-owned planning | Contractual responsibility for routing and charges determines the boundary |

A failure in the response path can leave an order outcome uncertain. Include a recovery owner and a reconciliation test in the decision brief. The [CAP integration guide](https://cap.cloud.sap/docs/guides/integration/) describes service integration options. A CAP application can own custom process state and expose services. It still needs an identity model, supported remote interfaces and an operating team. Verify target edition, release, entitlements, security and integration contracts before treating an option as available.

## How I size a pilot
{: #estimate-method}

I start with one question. If the pilot goes wrong on Friday, who has to be in the room to put things right?

| Size | What has to work | Example |
|---|---|---|
| S | One team can test a standalone tool or existing feature | [Check a local price file](/labs/solution-architecture-bytes/price-file-check/) |
| M | One handoff follows an existing interface or approval path | [Review an invoice before posting](/labs/solution-architecture-bytes/invoice-intake/) |
| L | Several teams must reconcile records or permissions across systems | [Recover an offline receipt](/labs/solution-architecture-bytes/offline-mobile-operations/#estimate) |
| XL | Several organisations or a cutover team must rehearse recovery together | [Reverse a carrier booking](/labs/solution-architecture-bytes/transport-network/) |

I use the smallest size that covers the hardest required handoff. The size applies to the stated pilot. Rollout, subscriptions and optional experiments need their own decisions.

### How the same request changes size

A sales analyst can compare a price file with itself on a laptop. That is **S**. Add a read-only lookup through an existing SAP interface and I would call it **M**. Let the tool update prices while a storefront still has open quotes and it becomes **L**. Require independent dealers to switch price lists together with a coordinated rollback and we have **XL**.

A larger file alone might change none of this. I would test the volume, document who can stop the change and bring one failed transaction to the workshop. If nobody can demonstrate recovery, leave that risk open before agreeing the next step.

## Copy a decision brief

```text
Business outcome and baseline:
Pilot size and reason:
Scope, actors and process boundaries:
Existing systems and authoritative owners:
Mandatory constraints and unknowns:
Options and their operating costs:
Proposed choice and reason:
Condition that would reverse the choice:
Pilot scenario, expected result and owner:
Rollout and support responsibilities:
```

## Challenge the proposed solution

Change one assumption. Suppose the warehouse must confirm stock immediately during a network outage. A device cannot establish a shared current stock balance while disconnected. Reconsider the process permission to move goods, connectivity and the scope of offline capture.

For a portal, change the contract so a quoted price remains binding until the end of the next business day. Identify who owns that promise, how expiry is enforced and what happens when fulfilment changes. A cached price alone cannot establish the agreement.

## Explain the recommendation

A useful workshop summary names the business outcome, the proposed system boundary, the strongest alternative and the evidence needed to proceed. Include the cost of onboarding, operating integrations and resolving exceptions. Estimate benefits against the current workload and validate them in a limited pilot.

The [pattern library](/labs/solution-architecture-bytes/patterns/) and [task catalog](/labs/solution-architecture-bytes/tasks/) support technical investigation. The [Business Request Radar](/labs/solution-architecture-bytes/business-requests/) and [market register](/labs/solution-architecture-bytes/market-demand/) distinguish public requests from proposed designs.
