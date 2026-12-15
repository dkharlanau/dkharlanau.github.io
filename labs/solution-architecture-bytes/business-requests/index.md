---
layout: default
title: "Business Request Radar — enterprise architecture problems and options"
description: "Explore real public enterprise requirements, practical implementation alternatives, trade-offs and first tests for SAP and non-SAP solutions."
permalink: /labs/solution-architecture-bytes/business-requests/
author: "Dzmitryi Kharlanau"
content_model: reference
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-15
last_reviewed: 2026-12-11
review_method: "Agent review of dated public search-indexed SAP Community question excerpts, SAP primary documentation and original RFP pages; no implementation verification."
search_intent: "Real enterprise architecture business requirements and SAP implementation solution options"
career_impact: mapped
career_skills: [lead-decision, integration-patterns, integration-cleancore]
tags: [enterprise-architecture, business-requirements, sap-s4hana, solution-design]
hide_global_cta: true
structured_data:
  type: TechArticle
# ai-discovery-managed:start
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--business-requests.json"
semantic_links:
  - type: "same_domain"
    title: "Enterprise architecture market demand — public RFPs and real projects"
    url: "/labs/solution-architecture-bytes/market-demand/"
  - type: "same_domain"
    title: "SAP solution design navigator — choose an implementation approach"
    url: "/labs/solution-architecture-bytes/solution-navigator/"
  - type: "parent_context"
    title: "SAP and AI learning labs"
    url: "/labs/"
  - type: "parent_context"
    title: "Solution Architecture Bytes — SAP S/4HANA design studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "same_domain"
    title: "Document management for 65,000 users: architecture and sizing"
    url: "/labs/solution-architecture-bytes/enterprise-document-management/"
  - type: "same_domain"
    title: "From a goods movement to an FI posting"
    url: "/labs/enterprise-context/finance-logistics/"
# ai-discovery-managed:end
---
# Business Request Radar — enterprise architecture problems and options
{: #business-request-radar}

I find practical architecture questions in places where people are trying to make a process work, not just where vendors describe their products. A request may be small enough for a standard setting, or it may uncover a problem of data ownership, transactional consistency or security. Both are worth studying.

The entries below distinguish the reported need from my proposed options. SAP Community questions are public accounts of a problem, not independently verified implementations. For this research cycle I could retrieve the indexed question text and some indexed replies; direct page opening was unavailable. Official product documentation and public KBA pages support the relevant standard-first checks. The public procurement document was inspected directly. None of these entries implies that I worked on the source project.

## Research cycle — 11 December 2026

<h3 id="br-002">BR-002 · Tell a partner only when the customer block changes</h3>

**Source:** [SAP Community, 18 November 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/sap-s-4hana-public-cloud-trigger-integration-flow-only-when-a-specific/qaq-p/14525676). A Public Edition customer reports excessive BP-change messages when a receiver only needs the general sales order block.

**Options:** (1) verify whether the available replication or event contract can select the relevant change at source; this reduces unnecessary source traffic but depends on released capabilities. (2) use an existing DRF flow or BP event and a stateful delta comparison in middleware; compatible with broad notifications but still receives them. (3) poll a supported delta feed if latency permits; easier to control but may miss intermediate transitions.

**Decision:** determine whether the partner needs every block/unblock transition or just the latest state. Check the exact field mapping, baseline and event contract. Prove what happens when an unrelated change occurs, an unblock arrives, or the receiver is unavailable.

[Detailed design and recovery strategy](/labs/solution-architecture-bytes/selective-bp-replication/). Task 42; patterns P05, P07, P14, P15, P17.

<h3 id="br-003">BR-003 · The original invoice submitter disappears at the system boundary</h3>

**Source:** [SAP Community, 27 November 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/ariba-invoicing-real-submitter-lost-in-s-4hana-comm-user-4-eyes-approval/qaq-p/14530818). A reported Ariba Invoicing integration creates non-PO invoices in S/4HANA with a communication user. The business needs the cost-center owner to approve unless that person submitted the invoice, in which case the line manager should approve.

**Options:** (1) enforce the control in the originating workflow if its supported capabilities permit; avoid a second policy engine. (2) preserve trusted business-originator identity in a supported integration contract and use standard ERP workflow with released agent determination; requires verified field propagation and reliable workforce mapping. (3) approved cross-system workflow with an ERP execution gate; flexible but introduces another control boundary.

**Decision:** do not mistake the integration account for the business requester. Missing identity must lead to a controlled exception, not silent self-approval. Test the API-originated invoice and authorization paths, not only manual creation.

[Detailed approval design](/labs/solution-architecture-bytes/approval-routing-and-identity/). Task 43; patterns P10, P13, P18.

<h3 id="br-004">BR-004 · Route invoice approval by project without a thousand workflows</h3>

**Source:** [SAP Community, 7 October 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/supplier-invoices-approval-wf-matrix/qaq-p/14498379). The reported scope is about 100 projects and 1,000 WBS elements, with a two-level blocked-invoice approval matrix.

**Options:** (1) check standard accounting-object recipients and maintain project responsibilities; less code, but the desired escalation or multi-account assignment may not fit. (2) released workflow-agent extension and governed responsibility rules; scalable policy maintenance, but additional tests and fallback logic. (3) separate workflow platform only if cross-system needs justify it.

**Decision:** a thousand master-data assignments do not require a thousand workflow definitions. Ask who owns the responsibility matrix and what happens if an invoice has multiple WBS elements. SAP documents accounting-object recipients including WBS and custom agent determination for invoice workflow; the report still needs a test in the applicable scenario and release.

[Detailed approval design](/labs/solution-architecture-bytes/approval-routing-and-identity/). Task 44; patterns P01, P13, P18.

<h3 id="br-005">BR-005 · Keep deliveries separate, or combine them when justified</h3>

**Sources:** [SAP Community, 31 August 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/question-about-delivery-creation-behavior-in-quot-schedule-delivery/qaq-p/14476768) and [8 April 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/clarification-on-sto-and-obd-creation/qaq-p/14369230). One reported requirement is separate deliveries for multiple sales orders processed together. Another seeks one delivery from STO items with different dates.

**Options:** (1) use the standard order-combination control and valid split criteria for the sales-order case; confirm propagation from master data to documents. (2) where operationally suitable, change the scheduling/grouping policy before delivery creation. (3) if physical consolidation is the real goal, use a warehouse or transportation planning layer instead of forcing ERP document headers to be identical.

**Decision:** document grouping is not the same as a shared truck or shipment. SAP KBA 3476442 explains that F2228 attempts combination when allowed. KBA 3701562 is a public preview of delivery split guidance, not the full rule set. The April support reply reports a Public Edition STO split on differing dates; verify that in the target system and do not generalize the sales-order controls to STOs. Test common and different dates, shipping points and other relevant split fields; never alter meaningful dates simply to suppress a split.

Task 45; patterns P01, P03, P17.

<h3 id="br-006">BR-006 · Future demand consumes availability needed by nearer orders</h3>

**Source:** [SAP Community, 25 April 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/requirements-class-configuration-ovzh-equivalent-in-cbc/qaq-p/14383203). In a reported Public Edition 2602 scenario, phased deliveries for large sales orders affect confirmations for other orders. The author considers keeping availability checking but switching off requirements transfer.

**Options:** (1) check schedule lines, requirement dates, checking scope and supply timing; preserve valid planning demand. (2) assess aATP product allocation, supply protection and backorder processing against the actual business priority and enabled scope; these are different controls, not interchangeable switches. (3) consider a framework agreement or controlled release/call-off process if the business actually needs non-binding future demand until release.

**Decision:** clarify whether the business promises a future quantity or only forecasts it. Suppressing requirements transfer can change MRP and fulfillment behavior and does not establish the required allocation policy. SAP documents BOP as a way to reassess confirmations when supply or demand changes. Test two competing orders, dated replenishment and the impact on planning, not just one available quantity.

Task 46; patterns P01, P14, P17.

<h3 id="br-007">BR-007 · Print one receipt label per item, not per unit</h3>

**Source:** [SAP Community, 21 July 2026](https://community.sap.com/t5/supply-chain-management-q-a/sap-s-4hana-public-cloud-ewm-how-to-print-only-one-gr-label-regardless-of/qaa-p/14448226). The reported need is an automatic single label for each inbound delivery item, independent of receipt quantity.

**Options:** (1) identify the output owner, IM versus EWM, then inspect standard determination, label-count and copy settings. (2) if the relevant scope has a released output extension, calculate the required count from the business item rather than quantity. (3) use a managed label service only for genuine external device or format requirements, with durable print request identity.

**Decision:** a delivery item, material document item and physical handling unit are different labeling objects. SAP KBA 3610695 describes an IM label-count/manual-entry approach and copy settings; it is not proof of automatic one-per-item EWM behavior. Test large quantities, partial receipt, two items, printer failure and an intentional reprint.

Task 47; patterns P01, P03, P07, P19.

<h3 id="br-008">BR-008 · Print approved purchase orders in bulk</h3>

**Source:** [SAP Community, 27 July 2025](https://community.sap.com/t5/enterprise-resource-planning-q-a/requirement-for-mass-po-printing-after-release-in-s-4hana-public-cloud/qaq-p/14163806). The business needs bulk output after PO approval rather than individual printing.

**Options:** (1) standard scheduled output processing and eligible PDF print bundling; likely first fit, with configuration and queue constraints. (2) controlled print service if special hardware or distribution rules justify it; adds integration and duplicate-print risks. (3) a custom operator worklist for exceptional manual selection if standard selection cannot meet the process.

**Decision:** check approval status, channel, dispatch time, output eligibility, print queue and job capacity first. SAP KBA 3040874 documents background scheduling for PO output to avoid foreground rendering timeouts. Test approved and unapproved POs, changes after approval, large PDFs and failed-job recovery. Do not introduce RPA to click through each PO without evaluating the native job.

Task 48; patterns P01, P08, P15, P17.

<h3 id="br-009">BR-009 · Protect locally managed sales-area partner functions</h3>

**Source:** [SAP Community, 26 June 2026](https://community.sap.com/t5/crm-and-cx-q-a/partner-function-replication-issue-in-c4c-v2-sales-area-dependent-account/qaq-p/14428140). The reported S/4HANA-to-Sales Cloud V2 scenario excludes the partner-function node from middleware mapping because CRM should own it, yet local team members are reported as overwritten.

**Options:** (1) verify the standard integration contract and target merge/replace behavior; use supported segment or ownership settings if available. (2) design a semantic adapter that preserves target-owned fields with explicit version/conflict controls; only if supported read/write APIs exist. (3) centralize ownership or separate the local relationship from replicated data if the target contract cannot protect independent writers.

**Decision:** omitting a field in a payload does not prove the target will preserve it. An empty collection may also mean something different from an absent collection. Test create, update, removal and replay with one target-owned relationship; inspect exact inbound payload and target before/after state. Do not perform unguarded read-modify-write where concurrent CRM changes can be lost.

Task 49; patterns P09, P10, P14, P17.

<h3 id="br-010">BR-010 · Keep all ERP-related data inside an allowed region</h3>

**Source:** [DRJTBC ERP RFP, 16 October 2026, p. 165, SEC-001 and SEC-002](https://www.drjtbc.org/wp-content/uploads/DRJTBC_C-798A_ERP_RFP.pdf#page=166). The buyer requires SaaS and continental-US data residency across all relevant components, including backups and subcontracted services.

**Options:** (1) integrated SaaS suite with verified regional commitments; fewer boundaries, but only if every mandatory function fits. (2) SaaS ERP plus separately contracted regional ECM/workflow/analytics services; better functional fit but more obligations to prove. (3) reject non-compliant hosting even if technically attractive; the RFP explicitly excludes on-premise and vendor-hosted IaaS ERP.

**Decision:** eliminate any candidate that cannot establish residency and deployment-model compliance before comparing features or costs. Map actual data flows and processors for production, testing, backup, disaster recovery, logging, support and OCR/AI. Require contractual evidence and a regional failover test; encryption is not proof of residency.

Task 50; patterns P04, P17, P18.

### Two additional evidence-backed variants, not duplicate tasks

The same RFP, p. 160, makes repeatable post-go-live historical imports (DM-03) and references to externally stored documents (DOC-02) explicit requirements. These strengthen existing tasks 18 and 37. The first calls for a governed import route with validation and reconciliation; the second requires evidence that a document reference, not its binary, is stored in ERP. Test authorization, broken references, versions, retention and restoration. Treat the document store and business record as separate owners. The source specifies the required outcome, not a chosen SAP or non-SAP product.


## Additional process-design requirements — 11 December 2026

The following reported needs come from indexed SAP Community discussions. They are not verified customer designs. The linked product references establish candidate standard capabilities where available; exact combinations, process scope and posting behavior need a target-system test.

<h3 id="br-011">BR-011 · Preserve heat-number traceability across subcontracting and stock transfer</h3>

**Source:** [SAP Community, 14 July 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/batch-characteristic-to-be-transferred-from-outbound-delivery-to-batch-in/qaa-p/14440031). A reported requirement transfers a raw-material batch characteristic into a new finished-product batch during subcontracting or stock transfer.

**Options:** Check standard batch derivation and batch where-used evidence; retain the original batch identity when the process permits; if a new batch and supported derivation event cannot cover the flow, investigate a released extension or controlled classification step. Derivation follows actual batch usage, not merely a matching delivery reference.

**Decision and first proof:** If multiple component heats are consumed, what value can legitimately be assigned to the finished batch? Test multiple source batches, missing characteristic, partial receipt, reversal and the specific STO path. [SAP batch derivation](https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/8efeb753128eb44ce10000000a174cb4.html?locale=en-US).

Task 51; patterns P01, P03, P14, P17.

<h3 id="br-012">BR-012 · Exclude opened production consumables from replenishment planning</h3>

**Source:** [SAP Community, 10 September 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/excluding-a-storage-location-from-reorder-point-planning-vb-while/qaa-p/14485512). Opened batch-managed materials remain usable for production but should not suppress replenishment of the main warehouse; blocked stock creates manual transfers.

**Options:** Assess a separate storage-location MRP area and material-specific planning policy; examine Kanban or a separately controlled replenishment flow; use stock-status changes only if they represent real quality or usability status. A separate MRP area does not automatically exclude all demand or supply.

**Decision and first proof:** With 5 unopened units and 20 opened units, should reorder-point planning see 5 or 25? Test plant and area stock/requirements, direct batch-managed issue, expiry, stock transfer and procurement proposals. [SAP MRP area planning](https://help.sap.com/docs/sap_s4hana_cloud/2bba750d1e124e1ea2a039bb1cd9b6c5/697ac053f89eb64ce10000000a174cb4.html?locale=en-US).

Task 52; patterns P01, P14, P17.

<h3 id="br-013">BR-013 · Procure specifically for a customer but invoice at consumption</h3>

**Source:** [SAP Community, 25 February 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/consignment-process-and-sales-of-non-stock-item-with-order-specific/qaq-p/14336065). The reported Public Edition process combines customer-specific external procurement (BDN) with customer consignment and delayed billing.

**Options:** Investigate stock procurement followed by standard customer consignment; use separate linked procurement and consignment documents when standard scope permits; consider changing the commercial model if actual title transfer or inventory ownership does not match consignment. Do not assume a BDN sales item can become consignment by changing one category.

**Decision and first proof:** Identify whose stock it is and when revenue, cost and tax arise. Test supplier receipt, fill-up, partial consumption, billing, pickup, return and reconciliation with FI. [SAP scope-item examples](https://help.sap.com/docs/s4hana-cloud-best-practices/warehouse-outbound-processing-3bs-se/succeeding-processes?locale=en-US&state=PRODUCTION&version=2608).

Task 53; patterns P01, P10, P14, P17.

<h3 id="br-014">BR-014 · Transfer stock between companies without an intercompany billing document</h3>

**Source:** [SAP Community, March 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/sto-process-intercompany-after-outbound-delivery-directly-goods-receipt-and/qaa-p/14348175/highlight/true). A reported request wants outbound delivery, transport charges, receipt and invoice verification but no billing document in intercompany STO.

**Options:** First distinguish a transfer inside one legal entity from a sale between entities. Assess standard intercompany transfer with billing; a different approved legal/accounting process if applicable; or separate freight documentation if the real issue is printing transport costs. Do not suppress a required financial step using a custom workaround.

**Decision and first proof:** Finance and tax owners must approve title transfer, valuation, tax and intercompany clearing. Test two company codes, goods movement, invoice matching, freight and reversal. The forum reply reports that skipping billing is not supported in the normal advanced intercompany flow; verify in target scope.

Task 54; patterns P01, P14, P17.

<h3 id="br-015">BR-015 · Retrieve attachments from many ERP business objects</h3>

**Source:** [SAP Community, 9 March 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/need-cds-view-for-attachments-in-s4hana-cloud-public/qaa-p/14344981). A reported request needs attachments linked to purchasing, sales, BP and accounting objects.

**Options:** Investigate released DMS CDS views for metadata; object-specific calls using the supported Attachment Service API; an approved content/index service for cross-object search with authorization. Check each business object and framework; a generic API name does not guarantee universal coverage.

**Decision and first proof:** Build an object/key/operation/authorization matrix. Test a PO header versus item, an unsupported object, a revoked user, deletion and external URL. [SAP Attachment Service operations](https://help.sap.com/docs/SAP_S4HANA_CLOUD/7489fa08cede494cbdf08fa3651598af/5f3ffd5a02cc46349e5257e2baac5898.html).

Task 55; patterns P01, P04, P10, P18, P19.

<h3 id="br-016">BR-016 · Create a supplier down-payment request with an actual PO reference</h3>

**Source:** [SAP Community, May 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/clarification-on-po-reference-handling-in/qaa-p/14393292/highlight/true). A reported integration posts a down payment but cannot retain the purchase-order link in the chosen Journal Entry API.

**Options:** Check native PO-related down-payment functionality; evaluate the Supplier Invoice OData V2 route suggested by a SAP Community product expert and confirm its actual supported request semantics; if no released write contract meets the requirement, use a controlled standard processing worklist. Do not substitute a free-text PO number for an actual reference.

**Decision and first proof:** Verify the request versus posted payment, PO item linkage, payment/clearing, approval, reversal and invoice history. [SAP supplier invoice applications](https://help.sap.com/docs/SAP_S4HANA_CLOUD/0e602d466b99490187fcbb30d1dc897c/61dbea8a65014f779f97e5da07284ad0.html).

Task 56; patterns P01, P10, P13, P17.

<h3 id="br-017">BR-017 · Preserve a shared customer-group credit limit during ECC migration</h3>

**Source:** [SAP Community, 30 September 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/credit-management-superordinate-credit-account-not-checked-unless-assigned/qaq-p/14494505). The requester reports that several ECC customers share one credit account. After migrating to S/4HANA, the superordinate/subordinate BP relationship exists, but the parent limit is reportedly checked only when the parent is the payer.

**Options:** Establish the intended liability and account determination, then validate standard BP credit hierarchies and segment aggregation. Preserve the payer if it represents the actual commercial party. Consider a supported extension only if the standard model cannot represent the approved policy. Do not assume a relationship alone establishes the check behavior.

**Decision and first proof:** Test two child customers with distinct payers against the same parent limit. Capture the credit account, credit segment, risk class, check log and exposure before and after both orders. Test a local limit as well as the common limit. The public question does not establish a root cause. [Credit Limit and account hierarchies](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/a3237928c70b49b9ac35e41a3a4743b2.html) documents the standard design.

[Trace the credit account and test two concurrent orders](/labs/solution-architecture-bytes/credit-capacity/). Task 63; patterns P01, P09, P14, P17.

## Research cycle — 13 December 2026

The SAP questions below were inspected through indexed discussion text; opening the original pages was unavailable. The Keycloak item is a public engineering feature request, not evidence of a paid customer project. IDs 64–71 and BR-018–025 are reserved for earlier unpublished work; they are not counted as entries in the current catalog.

<h3 id="br-026">BR-026 · Enforce a stricter exchange-rate deviation policy</h3>

**Source:** [SAP Community, 31 August 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/clarification-on-exchange-rate-deviation-tolerance-configuration/qaa-p/14476006/highlight/true). A Public Edition 2608 question asks for a lower tolerance and coverage across posting channels. The mandatory-block interpretation is a design hypothesis, not a confirmed business policy.

**Options:** Verify native company-code settings and severity; investigate released posting validation; use a shared policy/approval service only when multiple ERP systems require it. Unknown: approved rate basis, exceptions, channel coverage and exposed validation inputs.

**Decision and first proof:** A warning is not a posting prohibition. Test 4.99%, 5% and 5.01% in each authorized posting route and check persisted documents, not just messages. [SAP 2608 validation documentation](https://help.sap.com/docs/SAP_S4HANA_CLOUD/0fa84c9d9c634132b7c4abb9ffdd8f06/fed79813a60447669f096d9fb0713e16.html) supports local error checks but does not prove this exact rule is feasible.

[Detailed architecture study — review candidate](/labs/solution-architecture-bytes/exchange-rate-posting-control/). Task 72; patterns P01, P03, P14, P17, P18.

<h3 id="br-027">BR-027 · Avoid a second quality inspection when stock enters EWM</h3>

**Source:** [SAP Community, discussion dated 22 May 2026](https://community.sap.com/t5/supply-chain-management-q-a/how-to-stop-automatic-creation-of-inspection-lot-in-embedded-ewm-for-sloc/qaa-p/14401530/highlight/true). A follow-up clarifies that existing ERP-to-ERP storage location inspections must remain while an ERP-to-EWM transfer should not create an extra lot.

**Options:** Investigate inspection-rule scope, inspection origin/type, stock status and the exact movement path before changing global material settings. If a supported rule cannot distinguish the flows, assess a released extension or change the transfer process. Unknown: release, movement types, reason for existing inspections and quality release obligations.

**Decision and first proof:** Run the same material through external procurement, ERP-to-ERP and ERP-to-EWM movements. Trace inspection lots, stock status and reversal. Do not globally switch off an inspection type to solve a local routing issue. [SAP's EWM/QM integration overview for S/4HANA 2022](https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/sap-extended-warehouse-management-in-sap-s-4hana-2022-what-s-new/bc-p/13558237/highlight/true) describes scenario-specific capabilities, not a solution to this exact request.

Task 73; patterns P01, P03, P14, P17.

<h3 id="br-028">BR-028 · Bulk payment intake and reversal without reversing the wrong item</h3>

**Source:** [SAP Community, 1 August 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/functionality-to-upload-vendor-payments-customer-payments-and-reversal-of/qaa-p/14457465). The request asks for high-volume supplier/customer payment uploads and bulk reversal of accounting or clearing documents. No volume or specific payment method is given.

**Options:** Check standard bank statement/payment processing and supported import or mass-action tools first. If they do not cover the actual posting and clearing operations, consider a staged intake using released APIs and per-operation recovery. Unknown: whether files represent bank evidence, proposed payments or accounting entries; reversal scope, bank transmission and authorization requirements.

**Decision and first proof:** Separate a payment instruction, an accounting posting and clearing. Reversing one may not undo the others. Test duplicate input, partial acceptance, a lost response, closed period, previously reversed document and any external bank side effect. Reconcile by document and original operation reference. No API coverage is asserted here.

Task 74; patterns P01, P07, P12, P15, P17, P18.

<h3 id="br-029">BR-029 · Delegate user administration without sharing tenant-wide groups</h3>

**Source:** [Keycloak issue #43507, 15 October 2025](https://github.com/keycloak/keycloak/issues/43507). This public engineering request proposes groups scoped to organizations rather than an entire realm to support delegated administration. The issue is marked closed with milestone 26.6.0; this is not evidence of a particular customer's deployment.

**Options:** Evaluate organization-scoped groups and fine-grained permissions in the target IAM release; use separate realms when tenant isolation requires an independent administration boundary; or use a dedicated entitlement service when application-specific object permissions cannot be expressed through identity groups. Unknown: membership overlap, regulatory isolation, group counts and required revocation latency.

**Decision and first proof:** Group membership is not sufficient proof of authority over a business object. Test two organizations with identically named groups, a multi-organization user, a delegated admin changing membership outside their scope and a revoked entitlement with a previously issued token. Check server-side resource authorization. Validate the [Keycloak release documentation](https://github.com/keycloak/keycloak/blob/main/docs/documentation/release_notes/topics/26_7_0.adoc) against the deployed version rather than assuming the main branch is the installed feature set.

Task 75; patterns P04, P14, P17, P18.


## Research cycle — 14 December 2026

<h3 id="br-030">BR-030 · Allocate only batches that meet a customer's freshness promise</h3>

**Source:** [SAP Community, 29 March 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/batch-determination-enhancement-with-shelf-life-freshness-control-75/qaq-p/14360897), indexed question and follow-ups. Selected domestic channels require 75% remaining shelf life at order entry, configurable by policy; other channels retain FIFO. A BP channel field is proposed but its availability is reported as problematic. Unknown: contractual reference date, binding allocation, final warehouse check and released key availability.

**Options and first proof:** SAP standard percentage characteristic LOBM_RLZ_PROZ and search strategies, delivery-time selection, or released extension/external allocation where a gap is established. Compare batches that qualify today but expire too soon for the promised delivery; test competing orders and manual substitution. [SAP Help: search strategies](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/16feb753128eb44ce10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=2608.500). [Detailed architecture study](/labs/solution-architecture-bytes/batch-freshness-policy/). Task 76; patterns P01, P09, P14, P17.

<h3 id="br-031">BR-031 · Reuse a new delivery address without creating duplicate ship-to identities</h3>

**Source:** [SAP Community, 6 March 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/auto-create-ship-to-party-while-creating-the-sales-order/qaq-p/14342999), indexed question. The requester wants sales order entry to detect an existing address or create and assign a new ship-to to the sold-to. Unknown: edition, customer identity rules, recurring versus one-off addresses, tax, credit, partner determination and approval requirements.

**Options and first proof:** Prefer document-specific address for one-off needs where supported; assess [standard multiple-address handling in Public Edition](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/9494ae375ef74a2a962388b96a086393.html) for several locations of the same legal entity; use governed BP/MDG intake for a genuinely separate partner identity. The documented multiple-address feature has prerequisites and downstream impact: [KBA 3464731](https://userapps.support.sap.com/sap/support/knowledge/en/3464731) reports activation-related billing splits. Test two concurrent orders with slightly different spellings, different legal entities sharing an address, expired addresses and delivery/billing propagation. Do not make address-string equality the identity rule. Task 77; patterns P01, P09, P13, P14.

<h3 id="br-032">BR-032 · Prove custody of physical records through scanning, storage and disposal</h3>

**Source:** [Public procurement notice 390_27, 24 September 2026, lots 2–4](https://www.sell2wales.gov.wales/search/show/search_view.aspx?ID=SEP660858&catID=), directly inspected. A procurement framework covers physical collection and storage, digitization, electronic storage, retrieval and secure destruction, including a higher-security service variant. It does not prescribe the software architecture. Unknown: document volumes, retention schedules, chain-of-custody SLAs, legal holds, evidence format and supplier interfaces; detailed tender pack not accessed.

**Options and first proof:** Existing ECM/records management plus a provider custody register; integrated records platform with physical inventory; or a federated adapter where providers retain custody data. Assign physical container/record and digital representation separate IDs; reconcile manifest, scan quality, retrieval and destruction authorization. Legal hold and dual approval are proposed safeguards, not quoted tender conditions. Test a missing box, duplicated scan, hold arriving before disposal and destruction certificate mismatch. ERP/DMS references alone do not prove physical custody. This extends the [65,000-user ECM study](/labs/solution-architecture-bytes/enterprise-document-management/) without assuming the same buyer or scale. Task 78; patterns P10, P14, P17, P18, P19.

Evidence status: public procurement notice directly read; SAP requests available through search-indexed text, not direct page access. Product references describe candidate standard behavior; no production or tenant verification. All designs are proposals, not reported implementation outcomes.


## Research cycle — 15 December 2026

<h3 id="br-033">BR-033 · Track reusable packaging by dispatch and process its return safely</h3>

**Source:** [SAP Community, 28 August 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/automatic-returnable-packaging-material-and-its-return-process-tracking-in/qaq-p/14474667), indexed question; direct page unavailable. A Public Edition user reports a need to see issued and outstanding packaging quantities per customer and dispatch reference, and initiate a receipt for the return from that context. A custom screen is requested, but is not a proven necessity. Unknown: custody versus ownership, deposits, interchangeable packaging, return allocation rule, losses, volumes and exact released write interfaces.

**Options and first proof:** Start with standard Returnables Processing (BDW), assess existing stock and document flow, and compare SAP Returnable Packaging Management (RPM) for account and partner reconciliation with a narrow allocation extension or non-SAP pool platform. [SAP Help: standard process scope](https://help.sap.com/docs/SAP_S4HANA_CLOUD/1e9ba004e0504506a135afda960e9495/5d867592753c465aadb81115de672f91.html?locale=en-US&state=PRODUCTION&version=2602.500) and [RPM process overview](https://help.sap.com/docs/SAP%20RETURN%20PACK%20MGMT%20OD/a1d606cd0d5740aaba0b9c17052ee478/21bab4bf602042e5b51b7d4d3e862d03.html) establish candidates, not full dispatch-level fit. Test partial return, one physical receipt covering two dispatches, and replay after a lost response. [Detailed architecture study](/labs/solution-architecture-bytes/returnable-packaging-reconciliation/). Task 79; patterns P01, P07, P09, P14, P17.

<h3 id="br-034">BR-034 · Let independent customer extensions activate at different approval speeds</h3>

**Source:** [SAP Community, 10 October 2018](https://community.sap.com/t5/technology-blog-posts-by-sap/sap-mdg-speed-up-your-customer-maintenance-with-parallel-change-requests-in/ba-p/13370380/page/2), indexed SAP-authored project account, not a new customer request from 2026. It reports that national approval timelines differed, and one multi-organization change request delayed activation until all approvals finished. The account describes scoped parallel change requests as the chosen approach and notes overlapping tax entities. Unknown: target edition, current entity scope, dependency rules, replication granularity and actual throughput.

**Options and first proof:** Compare one change request with parallel workflow branches against separate standard parallel change requests for existing customers. [SAP MDG how-to catalog](https://pages.community.sap.com/topics/master-data-governance/how-to) lists parallel-request and snapshot-difference guidance. An external workflow cannot remove a shared activation constraint by itself. Test two sales areas with disjoint entities, then overlapping tax classification and rejection. Confirm one activation does not overwrite the other's changes and dependent receiving systems can use partial extensions. Separate this from duplicate BP creation (task 19). Task 80; patterns P01, P09, P13, P14, P17.

<h3 id="br-035">BR-035 · Search documents by combinations of classification tags</h3>

**Source:** [Nextcloud server issue 4851](https://github.com/nextcloud/server/issues/4851), opened 13 May 2017; directly inspected, with organizational use cases reported in comments in September and October 2025. Users request intersection, union and exclusion of document tags to support classification across folder structures. Unknown: corpus size, access model, query latency, metadata governance, version and indexing requirements. This is an open-source requirement signal, not a procurement award.

**Options and first proof:** Verify native metadata search in the deployed version, then compare a permission-aware index or dedicated ECM if compound filtering is a hard gap. Evaluate exclusion relative to the user's authorized document universe, not the entire repository; permission changes must invalidate or recheck results, snippets and facets. Test conflicting tags, missing metadata, shared documents and revocation during index lag. For the broader platform decision see the [65,000-user ECM study](/labs/solution-architecture-bytes/enterprise-document-management/). Task 81; patterns P01, P06, P10, P18.

<h3 id="br-036">BR-036 · Preserve per-file work semantics during migration to asset-triggered scheduling</h3>

**Source:** [Apache Airflow issue 55956](https://github.com/apache/airflow/issues/55956), opened 22 September 2025, directly inspected. Migration from queue-driven workflows motivated limiting events consumed in a run. A 31 July 2026 comment describes a backfill producer and a downstream pipeline accepting one file per run. A 9 November 2026 comment reports a fix in 3.4.0; this is a reported release claim, not independently verified. Unknown: deployed version, ordering, retry granularity, event retention, concurrency and per-file SLA.

**Options and first proof:** Verify scheduler support in the target release, consider a mapped task per file if a grouped run is acceptable, or use a durable queue and bounded workers where isolation and replay require it. Do not equate one event, one run and one successful effect. Generate a burst of distinct files and duplicates, interrupt workers after a downstream write, then reconcile each file ID and version. A sleep in the producer is not a delivery guarantee. Task 82; patterns P05, P07, P08, P15, P17.

Evidence checked 15 December 2026: two indexed SAP discussions (direct access unavailable), SAP primary documentation, and two directly inspected public issue threads. These are reported requirements; no customer implementation or product capacity was independently tested. The architecture choices and proposed tests are original design work.


## Product references for the first checks

- [SAP: Business Partner integration](https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/377bfe5702c80f70e10000000a44147b.html)
- [SAP: Define Filter Criteria](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a630d57fc5004c6383e7a81efee7a8bb/e7903a4370f04a138d1eb7a7d5142acf.html)
- [SAP: Configure Flexible Workflow for Supplier Invoices](https://help.sap.com/docs/PRODUCT_ID/0e602d466b99490187fcbb30d1dc897c/ff92035b3da94a14a3d2d0faffad564c.html)
- [SAP KBA 3476442: scheduled delivery creation](https://userapps.support.sap.com/sap/support/knowledge/en/3476442)
- [SAP KBA 3701562: delivery split FAQ preview](https://userapps.support.sap.com/sap/support/knowledge/en/3701562)
- [SAP: Backorder Processing](https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/2a7db74efff042beae7185a6ddf8f9d7.html)
- [SAP KBA 3610695: GR label count](https://userapps.support.sap.com/sap/support/knowledge/en/3610695)
- [SAP KBA 3040874: PO output scheduling](https://userapps.support.sap.com/sap/support/knowledge/en/3040874)
- [SAP: Print and mass printing](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a630d57fc5004c6383e7a81efee7a8bb/ba75827e83f64903bba4a30172dfe10e.html)

Source review: 11 December 2026. These are candidate solution routes; product-specific availability, licensing, security and performance still need target-system proof.

## Earlier study

[BR-001: Enterprise document management for 65,000 users](/labs/solution-architecture-bytes/enterprise-document-management/) — a request supplied as a screenshot; the original post was not independently retrieved.

## Continue

[All architecture tasks](/labs/solution-architecture-bytes/tasks/) · [Pattern catalog](/labs/solution-architecture-bytes/patterns/) · [Solution Architecture Bytes](/labs/solution-architecture-bytes/)
