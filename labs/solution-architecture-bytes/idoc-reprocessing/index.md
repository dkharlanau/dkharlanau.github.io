---
layout: default
title: "SAP IDoc status 51 after a resend. Is it safe to reprocess?"
description: "Should you use BD87 after a replacement IDoc posts? Trace three deliveries and test how a duplicate check can lose a valid correction."
permalink: /labs/solution-architecture-bytes/idoc-reprocessing/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-12
last_reviewed: 2026-12-12
review_method: "Agent review of SAP IDoc Channel monitoring guidance and a local three-delivery Interface as Code experiment. No SAP execution or customer records."
search_intent: "Should I reprocess a status 51 IDoc in BD87 if a replacement already posted?"
career_impact: mapped
career_skills: [integration-recovery, integration-patterns, integration-ownership]
tags: [idoc, sap-integration, bd87, idempotency, solution-architecture]
hide_global_cta: true
structured_data:
  type: TechArticle
teaches: "Distinguish a failed delivery, a repeated approval and a newer correction before choosing a recovery action."
related:
  - /atlas/diagnostics/sap-idoc-status-diagnostics/
  - /atlas/diagnostics/sap-qrfc-trfc-diagnostics/
  - /labs/solution-architecture-bytes/selective-bp-replication/
  - /labs/industrial-ai/event-replay/
source_links:
  - title: "SAP Solution Manager — IDoc Channel monitoring and status history"
    url: https://support.sap.com/en/alm/solution-manager/expert-portal/monitoring-of-integration-scenarios/idoc-channel.html
  - title: "Synthetic customer interface contract"
    url: https://github.com/dkharlanau/interface-as-code/blob/2531b5d370460e76dc1587caf2759e541336dbb0/examples/sap-mdg-to-s4-customer/interface.yaml
  - title: "Three labelled deliveries"
    url: https://github.com/dkharlanau/interface-as-code/blob/2531b5d370460e76dc1587caf2759e541336dbb0/examples/sap-mdg-to-s4-customer/fixtures/replay.json
  - title: "Offline key check and counterexamples"
    url: https://github.com/dkharlanau/interface-as-code/blob/2531b5d370460e76dc1587caf2759e541336dbb0/tests/test_key_check.py
# ai-discovery-managed:start
primary_topic: "sap-integration"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--idoc-reprocessing.json"
semantic_links:
  - type: "related_topic"
    title: "SAP IDoc status codes 02, 03, 30, 51, 53, 56, 64, 68 and 75"
    url: "/atlas/diagnostics/sap-idoc-status-diagnostics/"
  - type: "related_topic"
    title: "SAP qRFC and tRFC Troubleshooting: SMQ1, SMQ2 and SM58"
    url: "/atlas/diagnostics/sap-qrfc-trfc-diagnostics/"
  - type: "related_topic"
    title: "Selective BP replication: send only the customer block change"
    url: "/labs/solution-architecture-bytes/selective-bp-replication/"
  - type: "related_topic"
    title: "When a machine sends the same event twice"
    url: "/labs/industrial-ai/event-replay/"
# ai-discovery-managed:end
---
# SAP IDoc status 51 after a resend. Is it safe to reprocess?

**Leave the failed IDoc on hold while you trace the replacement.** If the same approved change has already posted and a newer correction is in force, replaying the original can undo good work. I would ask the application owner which address should survive before asking support to clear the error.

## The house number went back to 14

Imagine a customer moving to number 14. Someone notices a transposition and approves number 41 instead. Here is a synthetic incident for a system where a later write can overwrite an earlier address. The interface is supposed to apply each approved change once, in order.

1. **09:00 · M1 fails.** Approval A17 specifies number 14. The inbound IDoc reaches status 51. The application document failed to post.
2. **09:12 · M2 succeeds.** A replacement carrying A17 reaches status 53. The receiver’s change record shows number 14.
3. **09:20 · M3 corrects the address.** Approval A18 specifies number 41. The IDoc reaches status 53 and the later change record shows 41.

At 09:30 the error list still shows M1. The address is correct. Suppose an operator now reprocesses M1 and the receiving application accepts the older value. All three messages could end in a successful state. The next shipment goes to the wrong house.

What I find useful about this example is that the error list was accurate at 09:30. Someone was about to use it as a work order.

## What I would check before BD87

1. **Read the current status history.** A saved alert may predate another processing attempt. Check the inbound system, partner, message type, time and application error for M1. The [IDoc status guide](/atlas/diagnostics/sap-idoc-status-diagnostics/) covers the monitor checks.
2. **Prove what the replacement carried.** Ask the integration owner to connect M1 and M2 to the same approved source revision. A matching customer number or a short time interval is weak evidence. A resend built from current data might even carry a different address.
3. **Follow the application reference.** Ask the data owner to confirm the customer, address use, validity dates and current value. Check the change sequence and any required downstream effects. A posted document can still represent an older business decision.

With that evidence I would retain M1’s history, link the replacement and the correction in the incident, and ask the owner to document the disposition under the local procedure. If M2 belonged to another customer, the case reopens. First establish whether A17 still has an outstanding effect. If it does, agree a recovery that preserves A18 before selecting an eligible message for reprocessing.

[Try the same decision with two systems that disagree](/learn/packs/bp-mdg-replication/#case-4). Keep the timestamps and current value fixed. What would you do if the receiving team owned the field? What if the source owned it? Write down the evidence that would change your decision before opening the worked answer.

## Which identifier would you keep?

I tried a small test with the [customer interface contract](https://github.com/dkharlanau/interface-as-code/blob/2531b5d370460e76dc1587caf2759e541336dbb0/examples/sap-mdg-to-s4-customer/interface.yaml) in Interface as Code. The contract names the customer as its idempotency key. That looks quite reasonable to me for locating the record to update. Now give the same field a second job. Ask a receiver to discard every key it has already processed.

I labelled the [three deliveries](https://github.com/dkharlanau/interface-as-code/blob/2531b5d370460e76dc1587caf2759e541336dbb0/examples/sap-mdg-to-s4-customer/fixtures/replay.json) by the business decision they represent. The check compares the groupings independently of posting status. It has no connection to SAP.

- **Customer ID** produces one key. Rows 1 and 3 collide. Once M2 succeeds, treating the customer as permanently processed could suppress M3.
- **Delivery ID** produces three keys. Rows 1 and 2 split the same approval. The receiver could accept a late M1 after M2.
- **Change ID** produces two keys and groups the expected rows together. In this example the issuer preserves the change ID across deliveries and gives a correction a fresh one.

[Run the offline check](https://github.com/dkharlanau/interface-as-code/blob/2531b5d370460e76dc1587caf2759e541336dbb0/docs/sap-idoc-interface-documentation.md#can-the-duplicate-check-lose-the-next-correction) from the referenced revision. The [tests](https://github.com/dkharlanau/interface-as-code/blob/2531b5d370460e76dc1587caf2759e541336dbb0/tests/test_key_check.py) include a deliberately misleading result. Change only the second delivery’s key to A18. You still have two approvals and two distinct keys. Which two mistakes have cancelled out in the totals?

<details class="study-review">
  <summary>Compare the pairs</summary>
  <p>M1 and M2 now carry different keys for the same operation. M2 and M3 share a key across two operations. I would put those two pairs in the acceptance test. A comparison of the totals passes both versions.</p>
</details>

## A perfect duplicate check still lets the wrong address through

Remove M2 from the story. Let A18 arrive first and A17 arrive late. Both keys are new to the receiver. Deduplication accepts both.

For a current-address replica I would consider a version check scoped to the customer and address use. It needs an authoritative ordering rule and a way to compare and update the version together. A timestamp from the receiving server tells me when the data arrived. It cannot establish which address the owner approved last.

If every transition triggers work, discarding A17 can lose an obligation. I would pay the cost of keeping the sequence, investigating gaps and reconciling the effects. The design question is the same in [selective business partner replication](/labs/solution-architecture-bytes/selective-bp-replication/). Does the consumer need today's value or every change that led to it?

Try the same argument with a [machine event after a shift change](/labs/industrial-ai/event-replay/). A second reading could be a retry or a second part. On the [interface contract card](/skill-hub/sap-architecture-course/integration/), give identification, ordering and recovery their own acceptance tests.

### The cost of waiting for a missing change

I would ask the shipping team how long it can wait for a gap to close. One option is to hold later changes for that address until the owner can account for the gap. The downside is a delay even when the newest address is perfectly usable. The other option is to publish the latest verified snapshot immediately and investigate missing effects separately. That carries a risk if the missing change was a shipping restriction. I would keep the hold for that case and name the person who can release it.

## Evidence and limitations

SAP’s [IDoc Channel monitoring guidance](https://support.sap.com/en/alm/solution-manager/expert-portal/monitoring-of-integration-scenarios/idoc-channel.html) describes inbound application errors, status 53 and the difference between the original alert and a later display. It also gives an example of a background job successfully reprocessing errors before an operator opens the detail.

The addresses, approval IDs and overwrite behavior here are assumptions for the exercise. The local program checks the keys only. Confirm the actual message fields, update rules, authorizations, retention window and recovery tools in the relevant SAP release. An A17 label on paper gives no assurance that such a revision reaches the consumer.
