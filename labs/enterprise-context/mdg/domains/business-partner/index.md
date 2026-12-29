---
layout: default
title: "Governing customers and suppliers in SAP MDG"
description: "Trace SAP MDG customer and supplier problems to shared Business Partner identity, role data or a missing organizational extension."
permalink: /labs/enterprise-context/mdg/domains/business-partner/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-03
last_reviewed: 2026-09-03
publication_wave: "sap-mdg-review-2026-09"
review_method: "SAP S/4HANA 2025 FPS01 Business Partner and MDG primary sources + page-level domain review"
search_intent: "SAP MDG Business Partner customer supplier CVI roles company code sales area purchasing organization governance"
structured_data:
  type: TechArticle
primary_topic: "sap-mdg"
hide_global_cta: true
career_impact: mapped
career_skills:
  - logistics-mdg
  - logistics-master-data
  - sales-o2c
tags: [sap, mdg, business-partner, customer, supplier, cvi]
source_links:
  - title: "SAP MDG Business Partner Data Models — S/4HANA 2025 FPS01"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/5fe9935ef5974d379de0d90cd94b3102.html"
  - title: "Business Partner Master Data Structure"
    url: "https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/776fbd534f22b44ce10000000a174cb4.html"
# ai-discovery-managed:start
primary_topic: "sap-mdg"
ai_sidecar: "/ai/pages/labs--enterprise-context--mdg--domains--business-partner.json"
semantic_links:
  - type: "parent_context"
    title: "SAP MDG Domain Engineering — Enterprise Context Lab"
    url: "/labs/enterprise-context/mdg/domains/"
  - type: "parent_context"
    title: "SAP Master Data Governance — Enterprise Context Lab"
    url: "/labs/enterprise-context/mdg/"
  - type: "same_domain"
    title: "Business Partner in SAP S/4HANA"
    url: "/labs/enterprise-context/business-partner/"
  - type: "same_domain"
    title: "Data governance in SAP"
    url: "/labs/enterprise-context/data-governance/"
  - type: "same_domain"
    title: "SAP MDG Lead Assessment Drills — Enterprise Context Lab"
    url: "/labs/enterprise-context/mdg/assessment/"
  - type: "same_domain"
    title: "Consolidation and the golden record in SAP MDG"
    url: "/labs/enterprise-context/mdg/consolidation/"
# ai-discovery-managed:end
---
# Governing customers and suppliers in SAP MDG

A customer and a supplier can represent the same real-world party. That is why I separate **identity** from **business role** and then from **organizational behavior**.

```text
Real-world party
      ↓
Business Partner core
      ↓
Roles
 ┌────┴────┐
Customer  Supplier
  ↓          ↓
Sales Area  Purchasing Org
Company Code Company Code
```

SAP's current MDG documentation exposes separate Business Partner, Customer and Supplier data models in the Manage Business Partners scope. SAP S/4HANA also separates general BP data from company-code, sales and purchasing-organization contexts. The exact entity set and available governance capabilities remain release- and scope-dependent. [SAP Help: BP data models](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/5fe9935ef5974d379de0d90cd94b3102.html) and [BP master data structure](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/776fbd534f22b44ce10000000a174cb4.html).

## Design rules

**Core BP data** answers “who is this party?” Names, addresses, identifiers, tax numbers, bank details and relationships can belong here depending on governance scope.

**Customer data** answers “how can we sell to this party?” The required company-code and sales-area slices must be explicit.

**Supplier data** answers “how can we buy from and pay this party?” Purchasing-organization and finance slices have different business owners.

CVI/synchronization is important technically, but it does not decide who owns a business meaning. Ownership must be defined before implementation.

Suppose the FI team approves new payment terms and Sales still sees the previous value. Check the company code and sales area separately, then compare the activated record with the target customer.

## Hard cases

### The same company is customer and supplier
Do not create two enterprise identities by default. Govern one party identity and explicit roles, then control role-specific attributes. The concrete design still needs to respect legal, organizational, migration and local-system constraints.

### Address change requested by Sales
Ask whether Sales owns that address or only consumes it. Shared identity changes can affect procurement, finance, tax, credit, logistics and integrations.

### Supplier exists but PO creation is incomplete
Trace BP core → supplier role → purchasing organization → company code → target replication → procurement document. A green BP approval is not enough.

### Customer exists but delivery fails
Trace BP core → customer role → sales area → shipping/billing-relevant customer data → replicated target → sales/delivery determination.

## Lead answer

I would describe BP governance as:

```text
Party identity → Role → Organizational slice → Owner → Rule → Approval → Activation → Distribution → O2C/P2P proof
```

That explains both data model and operating model, which is more useful than reciting transactions.

## Go deeper

- [Technical entity map](/labs/enterprise-context/mdg/domains/business-partner/entity-map/) — connect BP core, supplier company-code/purchasing-org and customer sales-area entities to ownership.
- [Change Request Type Matrix](/labs/enterprise-context/mdg/governance-engine/change-request-matrix/) — separate new identity, role extension, bank change, blocking and mass maintenance.
- [Matching & Survivorship](/labs/enterprise-context/mdg/consolidation/survivorship/) — decide identity match and winning values without confusing score with authority.
- [MDG Lead Assessment Drills](/labs/enterprise-context/mdg/assessment/) — practice duplicate-supplier and automotive rollout cases.
