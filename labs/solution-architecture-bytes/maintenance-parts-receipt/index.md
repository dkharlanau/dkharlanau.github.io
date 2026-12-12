---
layout: default
title: "EAM and ERP receiving: one delivery, two accountable records"
description: "Design maintenance-parts receiving across an EAM and ERP: compare integration options, preserve receipt identity, recover uncertain postings and reconcile quantity with value."
permalink: /labs/solution-architecture-bytes/maintenance-parts-receipt/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-12
last_reviewed: 2026-12-12
review_method: "Agent source and editorial review of the original TCAT addendum, SAP Learning material-valuation guidance and a pinned SAP documentation source. Independent design and a worked synthetic trace; no SAP or EAM tenant, connector or recovery experiment tested."
search_intent: "How to integrate EAM physical goods receipt with ERP financial receiving without duplicates"
career_impact: mapped
career_skills: [logistics-inventory, integration-recovery, lead-decision]
tags: [sap-s4hana, procurement, inventory-management, integration, reconciliation]
hide_global_cta: true
structured_data:
  type: TechArticle
primary_topic: "sap-integration"
case_id: SAB-008
case_revision: 1
solution_scope:
  product: "EAM and ERP receiving; SAP S/4HANA is an implementation candidate"
  release: "TCAT Addendum No. 2 of 16 November 2026; SAP documentation inspected on 12 December 2026. Target edition and release unknown."
  boundary: "The buyer has not been identified as selecting SAP. The design does not establish a supported connector or API contract for its landscape."
solution_evidence:
  sources: "Original buyer PDF, opened SAP Learning guidance and pinned official SAP documentation."
  local_check: "Worked synthetic transaction trace only; no integration code executed."
  target_system: "No EAM or SAP environment inspected."
case_next_check: "Can the selected receiver identify an existing receipt after a lost response and apply an authorized correction without creating a second business receipt?"
case_history:
  - revision: 1
    date: '2026-12-12'
    change_type: initial
    summary: "Added a design study for physical and financial receiving across two owners."
    reason: "The buyer's revised requirements expose receipt identity, correction and reconciliation decisions that a generic interface diagram misses."
semantic_links:
  - type: parent_context
    title: "Solution Architecture Bytes"
    url: "/labs/solution-architecture-bytes/"
  - type: prerequisite
    title: "Offline goods receipt and uncertain outcomes"
    url: "/labs/solution-architecture-bytes/offline-goods-receipt/"
  - type: related_topic
    title: "Migration reconciliation and acceptance evidence"
    url: "/labs/solution-architecture-bytes/migration-reconciliation/"
  - type: related_topic
    title: "Solution design navigator"
    url: "/labs/solution-architecture-bytes/solution-navigator/"
# ai-discovery-managed:start
primary_topic: "sap-integration"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--maintenance-parts-receipt.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-procurement"
  - "sap-inventory-management"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — SAP S/4HANA design studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "prerequisite"
    title: "SAP material valuation in procurement and FI"
    url: "/labs/enterprise-context/procurement/material-valuation/"
  - type: "related_topic"
    title: "Offline warehouse goods receipt with SAP S/4HANA: MDK, CAP or RAP?"
    url: "/labs/solution-architecture-bytes/offline-goods-receipt/"
  - type: "related_topic"
    title: "Migration reconciliation: prove the load before cutover"
    url: "/labs/solution-architecture-bytes/migration-reconciliation/"
  - type: "related_topic"
    title: "SAP solution design navigator — choose an implementation approach"
    url: "/labs/solution-architecture-bytes/solution-navigator/"
  - type: "integrates_with"
    title: "Replicating SAP master data with DRF"
    url: "/labs/enterprise-context/integrations/drf/"
source_links:
  - title: "TCAT RFP 2026-08 Addendum No. 2"
    url: "https://tcatbus.com/wp-content/uploads/TCAT_RFP_2026-08_Addendum_No_2.pdf"
  - title: "Analyzing Material Valuation"
    url: "https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-procurement/analyzing-material-valuation"
  - title: "Define Idempotent Process Call"
    url: "https://github.com/SAP-docs/btp-integration-suite/blob/1fbd3852497c031e8687478434b9491384e55361/docs/ci/Development/define-idempotent-process-call-84c85d7.md"
# ai-discovery-managed:end
---
# One delivery, two accountable records

The maintenance team has accepted a delivery. The parts are available in its asset-management system, but finance cannot match the supplier's invoice. Someone suggests entering the receipt again in the ERP. Before allowing that, I want to know whether the first financial posting failed or only its response was lost.

This is a hypothetical incident built around a real requirement. [TCAT's ERP procurement addendum](#e1), issued on 16 November 2026, assigns physical maintenance-parts receiving to the EAM and financial receiving to the ERP. It requires a shared transaction reference, duplicate-safe recovery and reconciliation. Its answer to IT & Systems Question 12 also revises conflicting receiving requirements in the original RFP. The ERP vendor is not established as SAP.

The decision I would make first is where a receipt becomes authoritative, then how the other system proves its corresponding result. Choosing an integration platform comes after that agreement.

## Give the operation an identity before giving it an API

In my proposed contract, a physical receipt has a stable source identity, including its source-system scope. A retry carries that same identity and the same immutable business content. A correction is a new authorized operation that refers to the original receipt. Reusing the original ID with a changed quantity would make it impossible to distinguish a retry from an amendment.

I would record three linked identities:

- **Physical receipt:** which delivery and accepted receipt line the EAM recorded.
- **Integration operation:** which original, correction or reversal is being delivered, with its mapping version and predecessor where needed.
- **ERP outcome:** the actual business-document references returned or subsequently established by the receiver.

A PO number alone is too broad: one PO item can have several partial receipts. A file name is too fragile: an operator can rename and resend it. A hash of quantity and item is also insufficient: two legitimate deliveries can contain the same part and quantity.

The interface contract must decide the unit of work. If one source receipt contains several lines, can the target commit them together, or can only some lines succeed? The evidence must then describe that actual boundary. A single green header must not hide unresolved line outcomes.

### What “financial receiving” means in an SAP candidate

SAP's [material-valuation lesson](#e2) explains that a goods movement creates a material document and, when relevant to valuation, accounting documents. It also describes correction through cancellation and a new posting, and the different identifiers of material and accounting documents.

My design consequence is to represent one accepted receiving operation as a linked set of business documents. I would investigate the supported procurement and inventory process before proposing a direct journal-entry interface. A journal entry alone may leave the receiving and invoice-matching requirements unresolved.

Physical ownership can remain in the EAM while the ERP keeps the quantities required by its own inventory and valuation model. The two representations need an agreed relationship. They must not become two independent decisions to accept the same delivery.

For an SAP implementation, the discovery record needs the target edition and release, stock versus consumption procurement, valuation policy, plant and storage-location mapping, PO-reference requirements, serial or batch scope, posting-period rules and supported creation, read and cancellation operations. Those details are unknown for this buyer. No movement type, interface or configuration path is prescribed here as an established fit.

## Compare three ways to implement the agreement

These are candidate architectures. None has been validated against the buyer's actual endpoints.

{% capture receipt_options %}
| Candidate | Why I would consider it | Evidence that would decide the choice |
|---|---|---|
| Vendor-supported EAM–ERP connector | Existing transaction mapping and a defined support relationship may reduce custom work. | Demonstrate the exact receiving, correction and recovery contract in the selected versions. Identify who fixes a cross-system defect. A connector name is insufficient evidence. |
| Existing enterprise integration platform | Reuse established routing, mapping, monitoring and operational ownership. SAP Integration Suite or another approved platform can be investigated. | Prove durable intake, stable operation identity, receiver outcome lookup and handling of partial success. Confirm what survives retries and deployment changes. |
| A small custom transaction service over supported interfaces | Useful when the missing capability is a durable receipt lifecycle or a business-specific exception process. | Prove authorization, persistence, recovery and reconciliation. The team must own the service and its lifecycle; it must not recreate ERP valuation rules. |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Candidate architectures for EAM and ERP receiving">
{{ receipt_options | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

I would first test a supported connector against the difficult scenarios, then prefer the existing integration platform if its contracts meet the requirement. A custom service earns its place when a specific missing lifecycle cannot be covered acceptably. It adds a database, access model, support responsibility and deployment process, so its purpose must be concrete.

For this buyer, vendor ownership is a constraint: TCAT says it will not independently develop or maintain vendor-specific interfaces. A custom candidate therefore needs an explicit vendor delivery and support agreement; it cannot assume an internal customer team will inherit that work.

A file-based exchange may still be viable when the agreed delay permits it. It needs the same business identities, acknowledgements and recovery controls. Conversely, a real-time API does not establish business completion simply by returning a transport acknowledgement.

Changing the operating model so that staff receive directly in ERP is another possible workshop proposal. It changes the stated physical-ownership requirement and therefore needs an explicit business decision before it becomes an eligible option.

### Duplicate detection has a lifecycle too

SAP's [Idempotent Process Call documentation](#e3) describes an important limit: a timeout or missing receiver acknowledgement can leave the outcome uncertain. Its stored IDs have a default retention period, and duplicate history belongs to a particular flow-step instance; replacing that instance starts a new history.

I would therefore ask about recovery after a deployment or an old-event replay as well as ordinary retry. Retention, instance replacement and the receiver's own evidence are part of the architecture decision. A successful duplicate test performed immediately after the first call is a small part of that proof.

## Walk through a correction that arrives after a lost response

Consider this **synthetic design exercise**, not an executed test. A delivery is entered as two boxes. The approved conversion for this item and effective date is ten pieces per box. The EAM records 20 pieces under receipt `R-17`. An authorized recount later establishes that only 17 pieces actually arrived: the original quantity was an entry error. This example concerns correcting that error; a quality hold or a subsequent physical return would require its own business operation.

The example deliberately separates physical truth, integration knowledge and ERP evidence:

{% capture receipt_trace %}
| Situation | What is known | Permitted next action in the proposed design |
|---|---|---|
| `R-17` accepted in EAM; ERP call has not started | Physical quantity is 20 pieces; no ERP outcome has been claimed. | Validate reference data, authority and the target posting contract, then submit the operation once. |
| ERP commits; the reply is lost | Integration status is **unknown**. The target may already contain the result. | Use a proven receiver lookup or idempotency contract. Hold another write if the result cannot be established. |
| The operator resends `R-17` | Same source identity and immutable content. | Return the established outcome or continue reconciliation. A new transport message must not become a new receiving decision. |
| Correction `C-18` arrives while `R-17` is unresolved | The desired accepted total is now 17; the original ERP outcome is still unknown. | Resolve the predecessor. Do not assume that posting minus three against an unknown base will produce the right result. |
| Original outcome is established | The authorized correction can refer to known business documents. | Apply the supported correction/reversal process, record its result and reconcile the net quantity and value. |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Synthetic receipt, lost response and correction trace">
{{ receipt_trace | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

The correction's business meaning must be explicit. “Set the accepted total to 17” and “apply a reduction of three” are different contracts. A repeated delta can reduce stock twice. Replacing a total without a version check can overwrite a later correction. I would choose and document one operation model, including its ordering and conflict rule.

The conversion has a version too. If the same part is later purchased in boxes of twelve, replaying an old receipt with today's conversion changes its meaning. Preserve the accepted quantity, unit, relevant conversion and effective context needed to explain the original result. Validate what the target interface permits instead of assuming it accepts an arbitrary conversion payload.

## Make reconciliation explain the difference

TCAT makes automated month-end reconciliation a formal acceptance requirement: EAM activity must reconcile to the ERP inventory subledger and then to the general ledger, with TCAT approving the results. That requirement gives the integration a business completion test beyond message delivery.

A useful reconciliation result distinguishes a missing business posting from an expected timing difference. I would compare accepted source operations with target document evidence at a declared cutoff, with explicit categories for pending, confirmed, rejected, corrected and unresolved outcomes.

Quantity and value need separate comparisons. Equal quantities do not establish equal valuation. A value difference may come from an agreed valuation rule, a price difference, a timing difference or an incorrect account mapping. Finance must define those categories and permitted treatments; the integration team should not erase the difference by forcing totals to match.

The release evidence I would request includes a trace from receipt to the linked ERP documents, the mapping and interface versions, acknowledgements, recovery actions, authorized corrections and the reconciliation result. The proposed log captures actor or service identity, event and processing times, prior and new state, outcome references and the reason for an operator action. Logging a payload successfully is not the acceptance criterion.

For support, assign a business outcome owner across the boundary. The EAM team owns the accepted physical event; the ERP team owns the target transaction contract; integration operations own delivery and recovery; the inventory and finance process owners decide the treatment of unresolved discrepancies. A shared incident should not stop at “our endpoint returned success.”

### The smallest useful proof

I would use one part, one permitted organizational scope, one PO with two lines and a small approved set of synthetic receipts. The first proof should answer the following questions before a broad rollout estimate:

1. Can a valid partial receipt be traced to its actual target result, including a partial failure if the interface permits it?
2. Can a reply be lost after commit without producing another business receipt on recovery?
3. Does an early correction wait for the original outcome and remain safe when replayed?
4. Does the same receipt ID with different content produce an explicit conflict?
5. Do a changed unit conversion, a closed posting period and revoked access produce the intended exception and owner?
6. Can the reconciliation distinguish pending work, an actual missing transaction and a legitimate valuation difference?
7. Does recovery still work after the relevant duplicate-history retention boundary or integration-step replacement?

These are planned acceptance tests. Passing them in a local simulator would establish only the simulator's behavior. The target interfaces, authorization and deployment lifecycle must be tested in permitted environments.

For implementation planning, separate discovery and interface proof, reference-data mapping, transaction processing, exception handling, reconciliation and operational handover. I would not offer a fixed duration before checking the connector contract, available test environments and the volume of unresolved historical receipts. Availability and ownership of those dependencies can dominate the effort.

## A source revision can change the architecture

The TCAT addendum explicitly takes precedence where the named original receiving requirements conflict with it. I would attach the applicable requirement revision to the design decision and record which assumptions were reconsidered. Retaining an older PDF without identifying that change can preserve a well-documented but obsolete recommendation.

This is also why this library records a case revision separately from a product release and a review date. A changed source can trigger a new design review; a newer publication date alone does not tell us which decision changed.

<details>
<summary>Workshop exercise: the EAM vendor offers a nightly file with final totals only</summary>
<p>The business accepts a next-morning financial update. The proposed file includes part and quantity totals, but no receipt identities or correction history. Decide whether this closes the original requirement. Write the missing contract and the first test you would ask the vendors to perform.</p>
<details>
<summary>Compare with a suggested direction</summary>
<p>The allowed delay makes batch exchange a candidate. Final totals still do not explain which receipts, corrections or reversals produced the balance. I would ask for traceable operations or another agreed contract that preserves the required transaction lineage and recovery behavior. If the business accepts a balance-only model, record that as an explicit scope change, with its consequences for matching and audit evidence.</p>
</details>
</details>

## Sources and evidence limits

<p id="e1"><strong>E1 — buyer requirement:</strong> <a href="https://tcatbus.com/wp-content/uploads/TCAT_RFP_2026-08_Addendum_No_2.pdf#page=23">TCAT ERP RFP, Addendum No. 2</a>, 16 November 2026, IT &amp; Systems Questions 9–12, PDF pages 21–30. Original PDF inspected on 12 December 2026. It documents a required process and unresolved vendor-interface work, not an implemented SAP solution. This extends the existing TCAT market signal; it is not another independent buyer.</p>

<p id="e2"><strong>E2 — SAP process reference:</strong> <a href="https://learning.sap.com/courses/business-processes-in-sap-s-4hana-sourcing-procurement/analyzing-material-valuation">Analyzing Material Valuation</a>. Full lesson inspected on 12 December 2026. Used for material/accounting-document relationships and correction semantics. It does not validate a particular EAM connector or the target API.</p>

<p id="e3"><strong>E3 — integration limitation:</strong> <a href="https://github.com/SAP-docs/btp-integration-suite/blob/1fbd3852497c031e8687478434b9491384e55361/docs/ci/Development/define-idempotent-process-call-84c85d7.md">SAP's Idempotent Process Call documentation at the inspected revision</a>. Full official source inspected on 12 December 2026. It explains acknowledgement ambiguity, the default 90-day ID retention and flow-step-instance scope. Actual configuration and target behavior remain untested.</p>

[Practise recovery after a lost goods-receipt response](/labs/solution-architecture-bytes/offline-goods-receipt/) · [Design the reconciliation evidence](/labs/solution-architecture-bytes/migration-reconciliation/) · [Prepare a conditional recommendation](/labs/solution-architecture-bytes/solution-navigator/) · [Browse the library](/labs/solution-architecture-bytes/)

{% include solution-case-record.html %}
