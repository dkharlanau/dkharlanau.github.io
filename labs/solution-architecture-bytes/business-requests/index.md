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
last_modified_at: 2026-12-12
last_reviewed: 2026-12-12
review_method: "Agent review of dated public search-indexed SAP Community question excerpts, SAP primary documentation and original RFP pages; no implementation verification."
search_intent: "Real enterprise architecture business requirements and SAP implementation solution options"
career_impact: mapped
career_skills: [lead-decision, integration-patterns, integration-cleancore]
tags: [enterprise-architecture, business-requirements, sap-s4hana, solution-design]
hide_global_cta: true
structured_data:
  type: TechArticle
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--business-requests.json"
semantic_links:
  - type: parent_context
    title: "Solution Architecture Bytes"
    url: "/labs/solution-architecture-bytes/"
  - type: related_topic
    title: "Enterprise architecture tasks"
    url: "/labs/solution-architecture-bytes/tasks/"
  - type: related_topic
    title: "Enterprise solution patterns"
    url: "/labs/solution-architecture-bytes/patterns/"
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
source_links:
  - title: "Trigger an integration flow only for a selected BP field change"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/sap-s-4hana-public-cloud-trigger-integration-flow-only-when-a-specific/qaq-p/14525676"
  - title: "Ariba Invoicing: original submitter and four-eyes approval"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/ariba-invoicing-real-submitter-lost-in-s-4hana-comm-user-4-eyes-approval/qaq-p/14530818"
  - title: "Supplier invoice approval workflow matrix"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/supplier-invoices-approval-wf-matrix/qaq-p/14498379"
  - title: "Delivery creation behavior in Schedule Delivery"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/question-about-delivery-creation-behavior-in-quot-schedule-delivery/qaq-p/14476768"
  - title: "STO and outbound delivery creation"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/clarification-on-sto-and-obd-creation/qaq-p/14369230"
  - title: "Requirements class configuration equivalent in CBC"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/requirements-class-configuration-ovzh-equivalent-in-cbc/qaq-p/14383203"
  - title: "Print one goods receipt label regardless of quantity"
    url: "https://community.sap.com/t5/supply-chain-management-q-a/sap-s-4hana-public-cloud-ewm-how-to-print-only-one-gr-label-regardless-of/qaa-p/14448226"
  - title: "Mass purchase-order printing after release"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/requirement-for-mass-po-printing-after-release-in-s-4hana-public-cloud/qaq-p/14163806"
  - title: "Sales-area partner function replication into Sales Cloud V2"
    url: "https://community.sap.com/t5/crm-and-cx-q-a/partner-function-replication-issue-in-c4c-v2-sales-area-dependent-account/qaq-p/14428140"
  - title: "DRJTBC C-798A ERP Request for Proposals"
    url: "https://www.drjtbc.org/wp-content/uploads/DRJTBC_C-798A_ERP_RFP.pdf"
  - title: "Transfer a batch characteristic from outbound delivery to a new batch"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/batch-characteristic-to-be-transferred-from-outbound-delivery-to-batch-in/qaa-p/14440031"
  - title: "Batch Derivation"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/8efeb753128eb44ce10000000a174cb4.html?locale=en-US"
  - title: "Exclude a storage location from reorder-point planning"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/excluding-a-storage-location-from-reorder-point-planning-vb-while/qaa-p/14485512"
  - title: "MRP Area Planning"
    url: "https://help.sap.com/docs/sap_s4hana_cloud/2bba750d1e124e1ea2a039bb1cd9b6c5/697ac053f89eb64ce10000000a174cb4.html?locale=en-US"
  - title: "Consignment and customer-specific non-stock procurement"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/consignment-process-and-sales-of-non-stock-item-with-order-specific/qaq-p/14336065"
  - title: "Warehouse Outbound Processing: Succeeding Processes"
    url: "https://help.sap.com/docs/s4hana-cloud-best-practices/warehouse-outbound-processing-3bs-se/succeeding-processes?locale=en-US&state=PRODUCTION&version=2608"
  - title: "Intercompany STO without a billing document"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/sto-process-intercompany-after-outbound-delivery-directly-goods-receipt-and/qaa-p/14348175/highlight/true"
  - title: "CDS view for attachments in S/4HANA Cloud Public Edition"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/need-cds-view-for-attachments-in-s4hana-cloud-public/qaa-p/14344981"
  - title: "Attachment Service Operations"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/7489fa08cede494cbdf08fa3651598af/5f3ffd5a02cc46349e5257e2baac5898.html"
  - title: "Purchase-order reference handling in down-payment integration"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/clarification-on-po-reference-handling-in/qaa-p/14393292/highlight/true"
  - title: "Supplier Invoice Applications"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/0e602d466b99490187fcbb30d1dc897c/61dbea8a65014f779f97e5da07284ad0.html"
  - title: "Superordinate credit account reportedly checked only for the payer"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/credit-management-superordinate-credit-account-not-checked-unless-assigned/qaq-p/14494505"
  - title: "Credit Limit"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/a3237928c70b49b9ac35e41a3a4743b2.html"
  - title: "TCAT RFP 2026-08 Addendum No. 2"
    url: "https://tcatbus.com/wp-content/uploads/TCAT_RFP_2026-08_Addendum_No_2.pdf"
  - title: "Create Customer Return Sales Orders in Mass"
    url: "https://community.sap.com/t5/supply-chain-management-q-a/need-to-create-customer-return-sales-order-in-mass/qaa-p/14481459"
  - title: "Batch Determination with Shelf-Life Freshness Control"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/batch-determination-enhancement-with-shelf-life-freshness-control-75/qaq-p/14360897"
  - title: "Shelf-Life Criteria for Batch Determination"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/16feb753128eb44ce10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=2608.500"
  - title: "Batch Determination in Deliveries"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/55feb753128eb44ce10000000a174cb4.html"
  - title: "Serial Number and Equipment Number Permanent Uniqueness Requirement"
    url: "https://community.sap.com/t5/enterprise-resource-planning-q-a/serial-number-equipment-number-permanent-uniqueness-requirement/qaq-p/14462928"
  - title: "SAP KBA 3498664: Serial Number Uniqueness"
    url: "https://userapps.support.sap.com/sap/support/knowledge/en/3498664"
  - title: "Serial Number Check Extension"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/09e8e0f9c1ef44eda2b0919602719040.html?locale=de-DE"
  - title: "Integration for Business Partner"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/f86dc2eb1f8b48c880a7607213104b27/377bfe5702c80f70e10000000a44147b.html"
  - title: "Define Filter Criteria"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/a630d57fc5004c6383e7a81efee7a8bb/e7903a4370f04a138d1eb7a7d5142acf.html"
  - title: "How to Configure the Flexible Workflow for Supplier Invoices"
    url: "https://help.sap.com/docs/PRODUCT_ID/0e602d466b99490187fcbb30d1dc897c/ff92035b3da94a14a3d2d0faffad564c.html"
  - title: "SAP KBA 3476442: Scheduled delivery creation"
    url: "https://userapps.support.sap.com/sap/support/knowledge/en/3476442"
  - title: "SAP KBA 3701562: Delivery split FAQ"
    url: "https://userapps.support.sap.com/sap/support/knowledge/en/3701562"
  - title: "Backorder Processing"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/2a7db74efff042beae7185a6ddf8f9d7.html"
  - title: "SAP KBA 3610695: Goods receipt label count"
    url: "https://userapps.support.sap.com/sap/support/knowledge/en/3610695"
  - title: "SAP KBA 3040874: Purchase-order output scheduling"
    url: "https://userapps.support.sap.com/sap/support/knowledge/en/3040874"
  - title: "Print and Mass Printing"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/a630d57fc5004c6383e7a81efee7a8bb/ba75827e83f64903bba4a30172dfe10e.html"
# ai-discovery-managed:end
---
# Business Request Radar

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

[Working credit architecture study](/labs/solution-architecture-bytes/credit-capacity/). Task 63; patterns P01, P09, P14, P17.

## Additional decisions — 12 December 2026

These four entries add different process decisions. The TCAT requirement comes from an already recorded buyer; it does not increase the number of independent market signals. The three Community questions were read through indexed text. Proposed designs and failure tests remain separate from observed SAP behavior.

<h3 id="br-018">BR-018 · Turn an EAM physical receipt into one ERP financial receipt</h3>

**Source:** [TCAT Addendum No. 2, 16 November 2026, IT & Systems Questions 9–12](https://tcatbus.com/wp-content/uploads/TCAT_RFP_2026-08_Addendum_No_2.pdf#page=23). The buyer requires maintenance demand and physical receiving to originate in Concourse Tech EAM, while ERP manages purchasing, financial receiving and accounting. Shared transaction identity, unit conversions, partial receipts, corrections and reversals must reconcile. The addendum corrects conflicting wording in the original RFP; it does not identify SAP as the selected ERP.

**Options:** Evaluate vendor-supported integration contracts first; add a durable adapter where mapping, recovery or traceability gaps remain; reconsider transaction ownership only through an agreed process change. Avoid two independent receipt entry points for the same physical delivery. Technical interface documentation was still incomplete when the addendum was issued.

**Decision and first proof:** Separate received quantity from its financial effect. Test a case of 12 pieces, a duplicate transmission and a later return of 2 pieces. Reconcile the resulting operational quantity, inventory subledger and GL, including the accounting period. The buyer's acceptance requirement includes automated month-end reconciliation; a successful message is insufficient.

[Maintenance-parts receipt study](/labs/solution-architecture-bytes/maintenance-parts-receipt/). Task 64; patterns P07, P10, P14, P15, P17. Additional coverage of existing market signal MD-009.

<h3 id="br-019">BR-019 · Import lean customer returns without changing their business type</h3>

**Source:** [SAP Community, 7 September 2026](https://community.sap.com/t5/supply-chain-management-q-a/need-to-create-customer-return-sales-order-in-mass/qaa-p/14481459). The request needs Excel header/item upload, validation, individual results and created document numbers, specifically for CBRE lean customer returns.

**Options:** In the reviewed 2608 documentation, standard returns import supports CBAR only. Assess a controlled intake over eligible OData V2 or A2A after checking complete payload and operations. Reassess standard import if the business independently accepts CBAR; do not change the process merely to fit the upload. The 2608.500 API comparison distinguishes CBRE support from V4's CBAR scope, and A2A has narrower reference and item-data coverage.

**Decision and first proof:** Does every required return fit the selected contract, including reference, serial numbers and business authorization? Correct one rejected request after other returns succeeded, then replay a request whose creation response was lost. Prove request-to-document identity and hold uncertain outcomes for reconciliation. A renamed file must not create another set of returns.

[Working import design and source matrix](/labs/solution-architecture-bytes/lean-returns-import/). Task 65; patterns P01, P07, P10, P12, P17, P18. The study is documentation-based; no tenant behavior is claimed.

<h3 id="br-020">BR-020 · Enforce customer freshness commitments when selecting a batch</h3>

**Source:** [SAP Community, 30 March 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/batch-determination-enhancement-with-shelf-life-freshness-control-75/qaq-p/14360897). Selected domestic customer channels require a configurable freshness threshold, initially 75%; other channels retain the requested FIFO policy. Exports and branch transfers are excluded from that reported scope.

**Options:** Start with standard batch search selection: [SAP documents `LOBM_RLZ_PROZ`](https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/16feb753128eb44ce10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=2608.500) for percentage of total shelf life. Check the supported channel-to-strategy mapping separately. [Delivery batch determination](https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/55feb753128eb44ce10000000a174cb4.html) is another candidate when shelf life and batch splits drive selection. A proposed custom BP field is not proof that every determination path can use it.

**Decision and first proof:** Define the reference date and total-life basis before calculating a percentage. A synthetic 100-day batch with 76 days remaining at order entry but 70 at arrival meets one policy and fails the other. Test delay, split quantities, missing expiry and exceptions. FIFO and earliest-expiry sorting are different choices. This decision concerns batch eligibility, not the speed of an availability response.

Task 66; patterns P01, P03, P14, P17. Exact field mapping and enforcement need a target-release test.

<h3 id="br-021">BR-021 · Retire a serial identity without blocking legitimate returns</h3>

**Source:** [SAP Community, 13 August 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/serial-number-equipment-number-permanent-uniqueness-requirement/qaq-p/14462928). A reported Public Edition requirement wants used serial/equipment identifiers to remain unavailable for future allocation across materials and plants. The discussion distinguishes client-wide uniqueness from permanent retirement and raises return-process and archival concerns.

**Options:** First establish consistent identity scope using the applicable standard model. [SAP KBA 3498664](https://userapps.support.sap.com/sap/support/knowledge/en/3498664) explains material-plus-serial uniqueness and serialization level 1; it does not guarantee permanent retirement. If policy requires a lifetime prohibition, investigate an explicit retirement record and a supported validation boundary. [SAP documents a serial-number check extension](https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/09e8e0f9c1ef44eda2b0919602719040.html?locale=de-DE), but excludes physical inventory and the named serial-master creation/management apps. It is therefore not an established control over every allocation path; the proposed lifecycle rule still needs proof.

**Decision and first proof:** Distinguish allocating an old number to a new physical object from returning the same object. Test a retired object, a legitimate return, reversal and archived history. A rule based only on “used before and not currently in stock” may reject valid re-entry or lose its evidence after archival. Define who may retire or correct an identity and how that evidence survives retention changes.

Task 67; patterns P01, P03, P13, P14, P17. The forum's claimed experiment was not reproduced here.

## Further decisions — 12 December 2026

<h3 id="br-022">BR-022 · Approve delivery feasibility without exposing commercial amounts</h3>

**Reported need:** [SAP Community, 30 October 2026](https://community.sap.com/t5/financial-management-q-a/authorization-restriction-hide-amount-fields-for-sales-order-approvers/qaq-p/14513472). A Public Edition user asks whether an approver can see quantities and delivery dates without seeing monetary fields. In a [follow-up](https://community.sap.com/t5/financial-management-q-a/authorization-restriction-hide-amount-fields-for-sales-order-approvers/qaa-p/14515372/highlight/true), the requester reports that restricting condition types did not remove header and item net value. An [April 2026 question](https://community.sap.com/t5/enterprise-resource-planning-q-a/sap-s-4hana-public-cloud-enables-user-based-authorization-control-for-sales/qaq-p/14377772) describes a related product-level restriction problem. I count it as corroboration of the decision boundary, not a second task.

**Evidence boundary:** Publicly indexed question and response excerpts, not a customer system inspection. SAP's [2602 price-element documentation](https://help.sap.com/docs/PRODUCT_ID/a376cd9ea00d476b96f18dea1247e6a5/bf9f70beb3bb4258be53846b6363c52b.html) establishes the scope of the feature within supported price-element sections. The public preview of [KBA 3744032](https://userapps.support.sap.com/sap/support/knowledge/en/3744032) establishes the relevant symptom, not its full resolution. The limitation on net value is reported in the discussion; confirm the full KBA and actual tenant before selecting a design.

#### The decision is about information, not just approval

I would not start by hiding a field. A person can be authorized to judge whether 30 pieces can ship on Friday without being entitled to know their selling price. That is a different responsibility from approving a discount or a credit exception. If the actual process requires a financial decision, withholding its financial evidence could make the approval meaningless.

There are three separate questions: which order may the person access, which facts may leave the commercial system, and which transition may the person authorize? A UI field restriction answers only part of that problem. A mixed-product sales order, a PDF, an export or a total returned by an API can reveal information even when one condition is hidden.

Before designing anything, establish whether the policy covers every amount or just margins and discounts; whether the decision is operational or financial; whether the approver can access other apps, exports, analytical views, inbox links or notifications; who owns delegation and substitute approvals; whether changed quantities or dates require reapproval; and which release and released approval interfaces are available. Ask whether a sanitized task may replace the standard approval UI or whether the original order must remain directly accessible. The source does not settle these questions.

#### Compare the real alternatives

| Approach | Where it fits | What could disqualify it |
|---|---|---|
| Standard SD roles and price-element access | Only specified condition types or subtotals are confidential; existing workflow can remain | Any forbidden amount still visible through an authorized surface |
| Separate operational confirmation from commercial approval | Logistics confirms dates and quantities; commercial staff retain responsibility for value | Business insists that the operational reviewer must independently approve a financial decision |
| SAP BTP workflow or a narrow CAP task application | A separate task boundary is required and supported ERP contracts can execute the approved transition | No released, authorized way to read the required fields or perform the transition; extra runtime and support |
| Existing non-SAP workflow platform with a minimal ERP adapter | Enterprise already operates a governed task engine and can prove the same authorization and transaction contracts | Broad ERP credentials exposed to reviewers, duplicate process state, or no reliable reconciliation |

For the first route, [SAP's setup guide](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/9c40ae09d5cc46d8b9d16d67edaeb5b2.html) and [KBA 3405405](https://userapps.support.sap.com/sap/support/knowledge/en/3405405) describe enabling relevant document types, defining sensitivity levels in activity 105412, assigning levels to pricing procedure steps in 101118 and maintaining read/write restrictions through KAPPL_PRCG_SOT_PRCG_ACC. Check every assigned role: the [Public Edition authorization model](https://help.sap.com/docs/SAP_S4HANA_CLOUD/53e36b5493804bcdb3f6f14de8b487dd/b9fd81647cdf45f5ad462a50222c2caa.html) explains why permissions from multiple roles matter. Test all relevant apps; do not assume a restriction on pricing steps is a restriction on every order amount.

My decision rule: keep the standard process if it meets the entire disclosure policy. If not, separate the business decisions before extending SAP. If strict secrecy and the existing workflow are both mandatory, prove a supported reduced-data task and transition contract; otherwise stop and negotiate the requirement or request a product improvement. Do not grant broad access and depend on client-side masking.

#### The minimum integration contract

A proposed design, not a published SAP API: ERP owns the sales order and its authoritative approval status. A task service owns only its operational work item. Its server constructs an allowlisted projection containing an opaque task ID, item reference, quantity, unit, requested date and decision version. Even identifiers and descriptions need classification. No price, cost, discount, currency amount, unrestricted deep link or raw document payload is delivered to that reviewer.

The decision command contains the task ID, expected version, decision, reason code and unique request ID. The server derives the reviewer identity from verified enterprise identity, checks the current assignment, prevents self-approval where required and revalidates the exact approved version against ERP. A technical identity has only the required supported service privileges; it does not turn the caller into an authorized approver. Keep decision evidence and mapping under restricted audit access, without amounts in ordinary application logs.

Persist the decision intent before calling the approved ERP contract. Distinguish pending, committed, rejected and unknown outcomes. After a timeout, query authoritative status or reconcile before retrying an ambiguous transition. A changed date or quantity invalidates the approval under the proposed strict policy. A task completion is not proof of ERP approval. If no supported execution contract exists, the operational confirmation may remain a separate input for an authorized ERP decision; it must not be described as a native ERP release.

#### Size the proof, not the user population

Illustrative assumptions only: 10,000 orders per working day, two approval actions per order, eight active hours and a tenfold burst yield roughly seven action requests per second at peak (20,000 / 28,800 × 10). Inbox reads, reminders, ERP queries and retries are additional loads. If the ERP contract averages 0.5 seconds and each action requires two sequential remote calls, approximately seven actions may be in flight at that peak before headroom. Measure the real traffic distribution and sustainable ERP rate, then cap workers and monitor queue age. These numbers are not SAP limits or customer measurements.

I would budget two to five person-days for a standard authorization fit test with an SD and IAM specialist, and another five to ten person-days for a thin isolated-task prototype with synthetic orders, an integration engineer and a security reviewer, assuming test access and interfaces already exist. Neither is a delivery estimate. Production effort depends on supported transition semantics, licensing, identity, security review, lifecycle and operations.

| First proof | Expected evidence |
|---|---|
| Restricted and commercial reviewers open the same synthetic order | Required facts visible to each; prohibited amounts absent from responses, exports, links, notification and permitted analytics |
| Review a mixed-product order; inspect totals and derived fields | No unauthorized disclosure through aggregates or adjacent item data |
| Reassign task, revoke reviewer access, try an old task URL | Server rejects unauthorized action and access; define and measure revocation lag |
| Change the delivery date after assignment | Stale decision rejected or routed for reapproval |
| Replay an action after a lost ERP response | One attributable business decision; unknown outcome held for reconciliation |

The useful proof is not a green workflow screen. It is evidence that an authorized reviewer can perform the intended operational decision while a forbidden information path remains closed. If a pricing analyst legitimately needs the net amount, change that role and process rather than weakening the security boundary for everybody.

Task 68; [P01](/labs/solution-architecture-bytes/patterns/#p01), [P04](/labs/solution-architecture-bytes/patterns/#p04), [P10](/labs/solution-architecture-bytes/patterns/#p10), [P13](/labs/solution-architecture-bytes/patterns/#p13), [P18](/labs/solution-architecture-bytes/patterns/#p18), with P07/P09/P17 for recovery and version checks. Related: [approval routing and identity](/labs/solution-architecture-bytes/approval-routing-and-identity/). Career practice: defend a standard-first decision, explain the authorization boundary and design an acceptance test. Working architectural proposal; no deployment or authorization experiment performed.

<h3 id="br-023">BR-023 · Assign externally supplied serials to the correct outbound delivery</h3>

**Source:** [SAP Community, August 2025; an answer is dated 20 August](https://community.sap.com/t5/technology-q-a/automatic-batch-serial-no-determination-in-vl01n/qaq-p/14184751). The question describes automatic batch selection and serial assignment from a third-party list held in a custom table. The exact edition, serialization profile, source event, allocation timing and competing delivery behavior are unknown. Publicly indexed excerpt; extension and API suggestions in the thread are not verified product contracts.

**Options and first proof:** Separate batch eligibility from serial allocation. Check standard delivery determination and serial assignment options for the target edition; compare a supported on-stack validation with a released delivery API and durable external allocation adapter. Do not select an exit solely because a screen opens. Test two deliveries competing for one serial, repeated external messages, changed quantities, and cancellation after assignment but before goods issue. ERP must confirm the actual delivery assignment; the external list is not inventory truth. This is allocation, not the lifetime retirement policy in BR-021.

Task 69; patterns P01, P07, P09, P10, P14, P17.

<h3 id="br-024">BR-024 · Evaluate AI processing of incoming quality certificates without confusing receipt and release</h3>

**Source:** [SAP Community, 7 January 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/license-requirement-for-ai-assisted-quality-certificate-processing/qaq-p/14302542). A team wants to test incoming quality certificate processing in a Public Edition demonstration/test tenant and asks about entitlements. Actual document volume, acceptance criteria, languages, retention and production quality policy are not stated. This is evidence of a planned test, not an implemented solution or a confirmed price.

**Options and first proof:** Compare standard manual certificate processing with SAP Document AI integration and an approved external document extraction service with validated matching. [SAP's integration documentation](https://help.sap.com/docs/PRODUCT_ID/d1e58be39d884a0dbf75a7526a9acbf4/c663da41ff1d4c949b299ea0e70a4aee.html) describes certificate matching, receipt updates and manual review for uncertain matches, and notes activation and entitlement prerequisites. Confirm licensing with SAP rather than extrapolating the old discussion. Compare extraction accuracy and the rate of wrong receipt matches against a manual baseline; include duplicate certificates, ambiguous references and corrected documents. Receiving a certificate and approving material quality are different decisions. Do not let extraction confidence authorize stock release.

Task 70; patterns P01, P12, P13, P17, P20.

<h3 id="br-025">BR-025 · Produce a redacted document that can safely leave the source repository</h3>

**Source:** [UK Find a Tender, contract details notice 2025/S 000-058104, published 19 September 2025](https://www.find-tender.service.gov.uk/Notice/058104-2025/PDF#page=1). A public-sector procurement describes reducing manual document redaction work. This is an awarded-contract notice, not a current tender opportunity. Only the indexed first-page excerpt was accessible; the full PDF could not be retrieved. No AI requirement, accuracy target, volume or integration specification is established by that excerpt.

**Options and first proof:** Compare native ECM redaction, an approved specialist document processing product, and a controlled rules/OCR/AI-assisted pipeline with human release review. Preserve the restricted original; produce a separate version with irreversible removal from text layers, annotations, metadata and embedded content as applicable. The release contract should identify the exact approved version and destination. Test with synthetic documents containing hidden text, scanned pages and false positives; inspect output with independent extraction tools before publishing. A black rectangle is not a proof of redaction. Assess confidentiality, review cost, residual error and deployment boundaries before vendor selection.

Task 71; patterns P04, P12, P13, P18, P20. Proposed design only; buyer-specific requirements beyond the notice are unknown.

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

The first source set was reviewed on 11 December 2026; BR-018–025 were checked on 12 December 2026, with source-access limitations stated per entry. These are candidate solution routes; product-specific availability, licensing, security and performance still need target-system proof.

## Earlier study

[BR-001: Enterprise document management for 65,000 users](/labs/solution-architecture-bytes/enterprise-document-management/) — a request supplied as a screenshot; the original post was not independently retrieved.

## Continue

[All architecture tasks](/labs/solution-architecture-bytes/tasks/) · [Pattern catalog](/labs/solution-architecture-bytes/patterns/) · [Solution Architecture Bytes](/labs/solution-architecture-bytes/)
