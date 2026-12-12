---
layout: default
title: "Enterprise architecture market demand — public RFPs and real projects"
description: "Research current enterprise needs from public procurement and project reports; compare implementation routes, constraints, risks and first tests."
permalink: /labs/solution-architecture-bytes/market-demand/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-12
last_reviewed: 2026-12-12
review_method: "Agent review of original public procurement pages, RFP and dated vendor or partner project reports; no independent performance verification."
search_intent: "Current enterprise SAP architecture project demand real RFP requirements and implementation examples"
career_impact: mapped
career_skills: [lead-decision, integration-patterns, logistics-production-quality]
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--market-demand.json"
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
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--market-demand.json"
entity_mentions:
  - "sap-integration"
semantic_links:
  - type: "same_domain"
    title: "SAP solution design navigator — choose an implementation approach"
    url: "/labs/solution-architecture-bytes/solution-navigator/"
  - type: "parent_context"
    title: "Solution Architecture Bytes — SAP S/4HANA design studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "same_domain"
    title: "Business Request Radar — enterprise architecture problems and options"
    url: "/labs/solution-architecture-bytes/business-requests/"
  - type: "parent_context"
    title: "SAP and AI learning labs"
    url: "/labs/"
  - type: "same_domain"
    title: "Document management for 65,000 users: architecture and sizing"
    url: "/labs/solution-architecture-bytes/enterprise-document-management/"
  - type: "same_domain"
    title: "From a goods movement to an FI posting"
    url: "/labs/enterprise-context/finance-logistics/"
source_links:
  - title: "SEPTA RFP 26-00268-AHAC Procurement Notice"
    url: "https://wwww.septa.org/procurement/bids/test/"
  - title: "SEPTA ERP Software and Implementation Services RFP"
    url: "https://wwww.septa.org/wp-content/uploads/bid/RFP-26-00268-AHAC-for-ERP-Software-and-Implementation-Services.pdf#page=56"
  - title: "San Mateo County Public Works Projects Out to Bid"
    url: "https://www.smcgov.org/publicworks/projects-out-bid"
  - title: "Solicitation 2026-RFP-00266 Secondary Listing"
    url: "https://governmentbidders.com/government_bids/detail/NBD21286611034804410.htm?ak=51c50"
  - title: "SAP Warehouse Management Report Featuring Mondelez"
    url: "https://news.sap.com/2026/11/sap-leader-idc-marketscapes-warehouse-management-manufacturing-retail/"
  - title: "Migration and Modernization Assistants for SAP Customer Transformations"
    url: "https://news.sap.com/2026/10/migration-and-modernization-assistants-sap-customer-cloud-erp-transformations/"
  - title: "DACHSER Migrates HCM with RISE with SAP"
    url: "https://news.sap.com/2026/10/dachser-migrates-hcm-to-sap-s-4hana-cloud-rise-with-sap/"
  - title: "How Schneider Electric India Eliminated Manual Shipping Delays"
    url: "https://www.sap.com/korea/blogs/how-schneider-electric-india-eliminated-manual-shipping-delays"
  - title: "Schnellecke KSeF E-Invoicing with SAP DRC"
    url: "https://www.pikon.com/en/case-studies/how-pikon-helped-schnellecke-meet-poland-ksef-e-invoicing-with-sap-drc/"
  - title: "All for One KSeF Platform Launch"
    url: "https://www.all-for-one.pl/en/news/all-for-one-ksef-boldly-launched/"
  - title: "DRJTBC C-798A ERP Request for Proposals"
    url: "https://www.drjtbc.org/wp-content/uploads/DRJTBC_C-798A_ERP_RFP.pdf"
  - title: "TCAT RFP 2026-08 Addendum No. 2"
    url: "https://tcatbus.com/wp-content/uploads/TCAT_RFP_2026-08_Addendum_No_2.pdf"
# ai-discovery-managed:end
---
# Market demand: what companies are trying to solve

I want this library to follow actual enterprise work, not just technology announcements. A tender can tell me what a buyer requires. A customer story can show that someone chose an implementation route. A community question can reveal a gap, but not necessarily a funded project.

The nine signals below were reviewed on 11 December 2026. A 12 December review adds a separate receiving requirement from the existing TCAT source; it does not add another buyer. These remain a small selected sample, not a statistically representative market survey. I distinguish the source's claims from my proposed architectures. Project reports by vendors and partners are not independent audits.

## What to cover first

| Signal | Evidence | Architecture need |
|---|---|---|
| MD-001 · SEPTA | November 2026 buyer RFP | Cloud ERP with retained systems and customer-selected iPaaS |
| MD-002 · San Mateo County | November 2026 procurement notice | Equipment identity, condition data and Maximo integration |
| MD-003 · Mondelēz | SAP report, 13 November 2026 | Automated warehouse integration |
| MD-004 · AkzoNobel | SAP report, 28 October 2026 | Business-prioritized migration remediation |
| MD-005 · DACHSER | SAP report, 14 October 2026 | Phased ERP transformation and coexistence |
| MD-006 · Schneider Electric India | SAP report, 16 June 2026 | Transport demand consolidation across plants |
| MD-007 · Schnellecke | Implementation partner report; go-live 1 February 2026 | Country-specific e-invoicing as a reusable template |
| MD-008 · DRJTBC | Buyer RFP, 16 October 2026 | Repeatable migration, historical imports and acceptance evidence |
| MD-009 · TCAT | Buyer addendum, 16 November 2026 | Historical access and reconciliation; EAM physical receipt linked to ERP financial receiving |

<h3 id="md-001">MD-001 · Replace legacy ERP without replacing every connected system</h3>

**Evidence:** [SEPTA RFP 26-00268-AHAC](https://wwww.septa.org/procurement/bids/test/), original [November 2026 RFP, PDF page 56](https://wwww.septa.org/wp-content/uploads/bid/RFP-26-00268-AHAC-for-ERP-Software-and-Implementation-Services.pdf#page=56). The buyer wants a new enterprise suite while requiring integration to retained systems through its separately procured iPaaS.

**Candidate routes:** adopt the mandated iPaaS with released ERP contracts; add a semantic adapter for legacy-specific formats only where needed; migrate and retire individual interfaces by business wave. SAP, Oracle or another ERP candidate must satisfy the buyer's constraints before product preference enters the discussion. A vendor-native integration platform is not automatically acceptable.

**Decision:** create a disposition inventory (retain, replace, retire, migrate), data ownership and contract map, and a joint responsibility model for both providers. Prove one procurement-to-inventory transaction through an integration outage, reconcile the business result, and rehearse cutover/rollback. The RFP is not evidence of a selected ERP vendor. Task 57.

<h3 id="md-002">MD-002 · Build an authoritative asset register from physical inspections</h3>

**Evidence:** [San Mateo County procurement page](https://www.smcgov.org/publicworks/projects-out-bid) describes facility assessment, a unified equipment register, a cloud facility-condition system and two-way integration with IBM Maximo. [Solicitation listing 2026-RFP-00266](https://governmentbidders.com/government_bids/detail/NBD21286611034804410.htm?ak=51c50) dates the notice to 3 November 2026. The official listing establishes the main scope; detailed sizing and barcode requirements from secondary summaries need original-specification confirmation.

**Candidate routes:** extend the existing EAM/CMMS if it supports condition assessment and capital planning; use a dedicated FCIS integrated with Maximo when specialized capabilities are mandatory; use a mobile inspection client and staging service where there is a proven field-work gap. SAP EAM and SAP mobile capabilities are analogues for a different landscape, not a proposal to replace the required Maximo system.

**Decision:** physical tag, equipment identity, location, assessment result and maintenance order are different records. Agree owner per attribute and define how duplicates and relocations are resolved. Test an existing asset, a duplicate tag, an offline assessment, conflicting updates and a rejected synchronization. Task 58.

<h3 id="md-003">MD-003 · Integrate warehouse execution with automated equipment</h3>

**Evidence:** [SAP's 13 November 2026 warehouse report](https://news.sap.com/2026/11/sap-leader-idc-marketscapes-warehouse-management-manufacturing-retail/) cites a Mondelēz distribution center in Australia where EWM is integrated with automated storage and retrieval for more than 56,000 pallet positions. This is a vendor-reported example, not a throughput benchmark.

**Candidate routes:** evaluate EWM's supported automation integration or material-flow capabilities; use a separate warehouse control system where the equipment vendor and operational boundaries require it; retain an existing WMS and integrate business-level confirmations if ERP does not own warehouse execution. Standardize the task and feedback contract instead of wiring ERP directly to machinery.

**Decision:** who owns physical routing, task completion, inventory state and recovery? Prove duplicate completion, equipment interruption, missing feedback, blocked aisle and stock reconciliation. Safety controls and equipment interlocks remain local to the appropriate industrial control system. Task 59.

<h3 id="md-004">MD-004 · Prioritize migration data issues by business impact</h3>

**Evidence:** [SAP, 28 October 2026](https://news.sap.com/2026/10/migration-and-modernization-assistants-sap-customer-cloud-erp-transformations/) describes AkzoNobel using the Data Management Assistant in an early-adopter transformation program to assess and prioritize data-quality issues.

**Candidate routes:** deterministic profiling and domain rules with a remediation worklist; SAP's documented assistant where available and entitled; a custom local or approved enterprise analysis service with AI-supported explanation and prioritization. The assistant must not invent mappings or modify master data without approved execution controls.

**Decision:** rank issues by affected business process, severity, frequency and migration dependency, then validate with domain owners. Compare AI recommendations against a rules-only baseline. Prove row-level evidence, provenance, authorization and before/after reconciliation. Early adoption is not evidence of general availability or measured ROI. Task 60.

<h3 id="md-005">MD-005 · Modernize ERP in waves while keeping logistics operational</h3>

**Evidence:** [SAP's DACHSER story, 14 October 2026](https://news.sap.com/2026/10/dachser-migrates-hcm-to-sap-s-4hana-cloud-rise-with-sap/) reports a June 2026 cloud HCM migration alongside a landscape with proprietary transport and warehouse systems.

**Candidate routes:** phased conversion with coexistence contracts; greenfield rollout by process or organization; a larger single cutover only if dependencies can be proven manageable. Maintaining old and new systems in parallel reduces some cutover risk but adds reconciliation and duplicated operating cost.

**Decision:** model ownership by wave and identify payroll/financial closing or logistics operations that cannot be interrupted. Rehearse a complete business cycle, reconciliation and rollback before switching ownership. This strengthens existing tasks 25 and 39 rather than creating a duplicate. The published migration duration is not a transferable estimate.

<h3 id="md-006">MD-006 · Rebuild transport-demand consolidation outside the ERP core</h3>

**Evidence:** [SAP, 16 June 2026](https://www.sap.com/korea/blogs/how-schneider-electric-india-eliminated-manual-shipping-delays) describes Schneider Electric India's S/4HANA Cloud-to-Manhattan TMS extension serving 80 manufacturing plants. The report describes BTP integration, data consolidation and a Fiori work surface; the reported reduction in unused truck space is an expectation, not a measured saving.

**Candidate routes:** standard ERP/TMS demand interface if sufficient; BTP side-by-side composition and integration; existing non-SAP iPaaS plus an independently operated aggregation service. Compare data freshness, grouping rules, cutoff, correction handling and operating costs, rather than reproducing the former custom report.

**Decision:** agree which system owns demand versus transport execution; verify packaging units, volumes and corrections, then reconcile sent quantities with TMS. [Detailed implementation study](/labs/solution-architecture-bytes/transport-demand-integration/). Task 61.

<h3 id="md-007">MD-007 · Build e-invoicing as a reusable country rollout capability</h3>

**Evidence:** [PIKON's Schnellecke implementation report](https://www.pikon.com/en/case-studies/how-pikon-helped-schnellecke-meet-poland-ksef-e-invoicing-with-sap-drc/) reports go-live with SAP DRC on 1 February 2026 and integration of incoming documents with existing invoice management. [All for One's 1 March 2026 platform report](https://www.all-for-one.pl/en/news/all-for-one-ksef-boldly-launched/) provides evidence of another SAP-connected provider route.

**Candidate routes:** supported SAP DRC country process; certified or otherwise eligible provider integrated with ERP after regulatory due diligence; a custom adapter only where legally and operationally justified. Validate current country rules with qualified tax specialists and the authority; these project stories are not legal advice or proof that every scenario is supported.

**Decision:** separate accounting document, statutory submission, acknowledgement and correction. Prove rejection, delayed response, duplicate send, inbound match and outage procedures. Keep legal requirements and country-specific changes separate from reusable integration controls. Task 62.

<h3 id="md-008">MD-008 · Prove the migration and make historical loads repeatable</h3>

**Evidence:** [DRJTBC ERP RFP, Section 20.3](https://www.drjtbc.org/wp-content/uploads/DRJTBC_C-798A_ERP_RFP.pdf#page=175), issued 16 October 2026. It requires tested historical import procedures, reconciliation evidence and eventual residence of all history in the new system. The buyer retains final acceptance. This is a procurement requirement, not a selected SAP implementation.

**Decision:** establish the accepted historical representation, then compare existing control reports, a versioned reconciliation job and governed remediation. Reuse task 18. The [worked reconciliation case](/labs/solution-architecture-bytes/migration-reconciliation/) includes a local equal-count failure experiment; it does not prove this buyer's acceptance criteria.

<h3 id="md-009">MD-009 · Reconcile the data without losing historical access</h3>

**Evidence:** [TCAT Addendum No. 2](https://tcatbus.com/wp-content/uploads/TCAT_RFP_2026-08_Addendum_No_2.pdf#page=55), issued 16 November 2026. An approved archive may hold suitable historical records. Historical financial statements must nevertheless be available in the new ERP, and migration needs written acceptance. Read both conditions together.

**Decision:** separate operational data, archived detail and reporting. Test access and traceability as well as reconciliation. This strengthens tasks 18 and 30; it does not justify another duplicate task. [Compare the constraints and run the exercise](/labs/solution-architecture-bytes/migration-reconciliation/).

**Additional requirement reviewed on 12 December:** IT & Systems Questions 9–12 assign physical maintenance receiving to EAM and financial receiving to ERP. The same addendum requires shared receipt identity, corrections and automated month-end inventory reconciliation. This is a distinct transaction-ownership decision within the same procurement, recorded as [BR-018](/labs/solution-architecture-bytes/business-requests/#br-018), task 64 and the [maintenance-parts receipt study](/labs/solution-architecture-bytes/maintenance-parts-receipt/). The source does not establish a selected SAP ERP or completed integration.

## Research discipline

For every new market signal record source, publication date, event date if stated, source type, verified requirement or reported result, unknowns, candidate routes, decision and first proof. Do not turn a sales announcement into a buyer requirement. Do not claim an implementation from a tender. Attach new signals to existing tasks when the problem is already covered. Use repeated signals across independent buyers and industries to prioritize further study; do not infer prevalence from the number of pages collected.

[Find an implementation route](/labs/solution-architecture-bytes/solution-navigator/) · [Browse the task catalog](/labs/solution-architecture-bytes/tasks/) · [Return to Business Request Radar](/labs/solution-architecture-bytes/business-requests/)
