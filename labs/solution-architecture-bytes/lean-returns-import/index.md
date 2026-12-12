---
layout: default
title: "Mass lean customer returns: choosing an SAP import route"
description: "Compare standard import, OData V2, OData V4 and A2A for CBRE customer returns, then design validation and recovery without duplicate orders."
permalink: /labs/solution-architecture-bytes/lean-returns-import/
case_id: SAB-009
case_revision: 1
solution_scope:
  product: "SAP S/4HANA Cloud Public Edition customer return intake"
  release: "Public Edition 2608 and 2608.500 documentation reviewed on 2026-12-12."
  boundary: "Document creation and intake recovery; downstream receipt and refund execution are outside this comparison."
solution_evidence:
  sources: "Reported Community requirement and indexed primary SAP documentation; direct Help pages returned no readable text."
  local_check: "No executable experiment performed; failure tests are proposed."
  target_system: "No tenant, communication arrangement, role, payload or creation response inspected."
case_next_check: "Can the selected CBRE API represent the required reference and item data, then resolve a lost creation response without a duplicate?"
case_history:
  - revision: 1
    date: '2026-12-12'
    change_type: initial
    summary: "Compared CBRE import routes and defined a partial-failure acceptance test."
    reason: "A reported spreadsheet requirement exposed a document-type gap in the standard import route."
author: "Dzmitryi Kharlanau"
content_model: architecture
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-12
last_reviewed: 2026-12-12
review_method: "Agent review of a dated indexed Community question and primary SAP documentation, including the official translated API comparison. Target-system behavior and recovery remain untested."
search_intent: "SAP S/4HANA Cloud Public Edition mass import CBRE lean customer returns and API selection"
career_impact: mapped
career_skills: [sales-o2c, integration-patterns, integration-recovery]
tags: [sap-s4hana, customer-returns, sales, enterprise-integration, solution-architecture]
hide_global_cta: true
structured_data:
  type: TechArticle
semantic_links:
  - type: parent_context
    title: "Solution Architecture Bytes"
    url: "/labs/solution-architecture-bytes/"
  - type: related_topic
    title: "Business Request Radar"
    url: "/labs/solution-architecture-bytes/business-requests/#br-019"
  - type: related_topic
    title: "Enterprise solution patterns"
    url: "/labs/solution-architecture-bytes/patterns/"
---
# The import app exists. Does it create the right return?

A [public request dated 7 September 2026](https://community.sap.com/t5/supply-chain-management-q-a/need-to-create-customer-return-sales-order-in-mass/qaa-p/14481459) asks for an Excel upload that creates several customer returns, validates header and item data, and reports successful document numbers and errors. It names one mandatory detail: the returns order type must be **CBRE**, for lean customer returns.

I would check that detail before choosing an upload technology. SAP's [Public Edition 2608 import documentation](#source-import) lists **CBAR only** for the standard customer returns import. Changing the document type to make a file load would require a separate business decision about the return process.

This is a working design study. I read the indexed question and primary documentation, including official translated versions of the API comparison. Direct page opening did not expose readable SAP Help content. I have not inspected a tenant or executed the proposed tests. The documented type restriction supports rejecting that import route for this requirement; it does not establish the complete fit of an alternative.

## The contract hidden inside “upload an Excel file”

An operator sees rows. SAP must receive coherent business documents. Two rows may belong to one return, while a different customer, sales area or reference may require another. Decide how a stable request identifier groups headers and items before discussing file parsing.

I would settle four questions with the returns process owner:

- Is CBRE mandatory because of an existing process, or was it chosen without comparing the alternatives?
- Are returns created without reference, against a sales order, against an invoice, or against several preceding items?
- Are serial numbers, bills of material, special pricing, custom fields or document-specific partners required?
- Must the operator receive the created return number immediately, or can processing complete later?

These questions change the route. Volume alone cannot decide between synchronous and asynchronous processing. A high-capacity interface is unsuitable if it cannot carry a mandatory business attribute.

## Compare the exact API surface

The [SAP API comparison for 2608.500](#source-api-comparison) documents the following differences. “Yes” describes that feature in the comparison, not a successful test of every data combination.

{% capture return_api_comparison %}
| Capability | OData V2 | OData V4 | A2A |
|---|---|---|---|
| Identifier in comparison | `API_CUSTOMER_RETURN_SRV` | `CUSTOMERRETURN` | `CustomerReturnBulkRequest_In` |
| Returns types | CBAR, CBRE | CBAR only | CBAR, CBRE |
| Create without reference | Yes | Yes | Yes |
| Create with reference | Yes | Yes | Sales order only |
| Items referencing different documents | Yes | Yes | No |
| Header creation without related subentities | No | Yes | No |
| Serial numbers / BOM | Yes / Yes | Yes / Yes | No / No |
| Process existing orders from other sources | Yes | Yes | A2A-created orders only |
| Synchronous / asynchronous | Yes / No | Yes / Yes | No / Yes |
| External number range | Yes | No | Yes |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Customer return API capabilities in the inspected SAP documentation">
{{ return_api_comparison | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

The table is a selection boundary. Check the exact header/item fields, required combinations and allowed changes in the selected release's service contract. A listed feature does not prove that it works with every process variant. For example, header-only creation is irrelevant when our business request requires complete returns with items.

App visibility is another separate question. SAP describes [F4832, Manage Customer Returns – Version 2](#source-manage), as displaying all returns types while its described create/edit/refund scope is CBAR. Seeing a lean return in that app does not establish a way to import or edit it there. Similarly, F6192 is the general sales-document import launcher, not proof of support in every child import app.

There is useful counterevidence to an automatic V2 recommendation: an [SAP product expert recommends V4 for new integrations](#source-v4-direction). I would retain that direction in the decision record and still test the mandatory subtype. In the reviewed comparison, V4 does not satisfy CBRE. If the applicable release changes that boundary, the decision should be reopened.

## Three viable paths under different conditions

**Keep CBRE and use a small intake application over V2.** This is my starting candidate for moderate volumes and immediate per-document feedback, provided the required payload and authorization fit. The custom part owns upload, grouping, progress and recovery. SAP continues to own the returns document and its business processing. The cost is another application to secure and operate, plus explicit handling of partial and uncertain outcomes.

**Keep CBRE and use A2A for asynchronous processing.** The [A2A service](#source-a2a) is documented as bulk enabled. This may fit a background intake, but the business must accept its data and reference limits. Build confirmation correlation and an exception worklist into the design. Bulk support alone proves neither a throughput target nor that the complete upload commits as one transaction.

**Adopt CBAR through a deliberate process decision, then reassess standard import.** This becomes reasonable only when the business accepts the resulting returns process. It may remove custom intake work. It also creates a process change to assess across inspection, valuation, refund and operational roles; those downstream capabilities are outside this study. Manual CBRE creation remains a possible low-volume fallback, but does not satisfy the original mass-upload requirement by itself.

I would reject silent field loss, a hidden CBRE-to-CBAR conversion and a blanket “use the newest API” rule. Each would hide a business decision inside a technical shortcut.

## Build around one logical return

The proposed custom intake has four responsibilities. First, preserve the original file and give each logical return a stable request key that survives reordered rows and renamed files. Second, validate format, grouping, mandatory fields and authorized scope. Third, send only eligible requests and record the resulting SAP identity. Fourth, reconcile any uncertain result before permitting another create.

Prevalidation needs a precise boundary. Local rules can catch inconsistent header values or an invalid quantity format. They cannot guarantee that SAP master data, pricing or process state will remain unchanged before creation. SAP's [V4 simulation service](#source-simulate) is limited to CBAR in the inspected documentation. I have not established a complete CBRE simulation route. Do not label local validation “SAP approved.”

A useful proposed worklist separates these states:

{% capture return_intake_states %}
| State | Meaning | Permitted next action |
|---|---|---|
| Ready | Local checks passed | Submit through the selected contract |
| Rejected | A definite validation or business rejection is recorded | Correct the request and preserve its history |
| Pending | Asynchronous processing has not supplied a final result | Await or investigate the correlated result |
| Confirmed | The created SAP return and request are linked by evidence | Display the result; do not create again |
| Unknown | The request may have committed, but evidence is incomplete | Reconcile or assign an exception owner |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Proposed return intake states and permitted recovery actions">
{{ return_intake_states | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

This is an intake design, not a claim about SAP's native status names. [SAP's protocol guidance](#source-protocol) distinguishes synchronous OData V2 from message-based A2A processing. The practical consequence is that successful transmission must not be displayed as completed business creation.

The same care applies to changes. A corrected file does not automatically mean “update whatever was created before.” Decide whether the business is correcting a rejected request, changing an existing return, or asking for another return. Retain the created document identity, review permitted update fields and current lifecycle status, and prove the selected concurrency control. Do not turn a re-upload into an unrestricted update channel.

Authorization must cover both the upload application and the SAP execution identity. Test creation, result lookup, update and replay separately for the permitted sales areas. A visible Fiori tile or a working communication user does not prove the submitting person's authority. The exact communication arrangement, roles and restrictions remain unverified here.

## A test that can change the design

Use a test tenant, synthetic customers/materials and a designated returns role. Prepare three logical requests, `R-A`, `R-B` and `R-C`. Give `R-B` one invalid material/unit combination. After SAP commits `R-A`, deliberately lose its response. Let `R-C` finish successfully. Correct only `R-B`, then upload a renamed file with the rows in a different order.

The design passes only if it can:

- Resolve `R-A` to its existing document, or hold it visibly as unknown for investigation.
- Preserve `R-C` without creating a second return.
- Create `R-B` once after correction and keep every resulting document CBRE.
- Show each outcome with its request identity, error or SAP document evidence.
- Prevent an unauthorized operator from seeing or changing another sales area's result.

An external number range may be useful, but the documented existence of one does not prove retry semantics. A free-text customer reference is not automatically a unique request key. If the selected API offers no reliable lookup or duplicate-control contract for an uncertain create, automatic retry must stop at the exception worklist. That limitation belongs in the recommendation and operating cost.

Run one more discriminating test before selecting A2A: add a mandatory serial number or invoice reference. If that requirement cannot be represented, reject the route or obtain an explicit process change. Removing the field to produce a technically successful message is a failed business test.

These tests are planned. No SAP performance result, recovery guarantee or implementation estimate is claimed. The main unresolved questions are the target release's complete CBRE payload, prevalidation, creation response, authorization and post-timeout reconciliation. Passing a local bookkeeping simulation would not resolve them.

## Explain the decision in a workshop

> “The requirement is to create lean returns in bulk. In the documentation we reviewed, standard import and OData V4 do not cover the required CBRE type. I would first test V2 for our complete payload and recovery needs. A2A is another option if delayed results and its data limits are acceptable. Before selecting either, we must prove that correcting a partial failure cannot duplicate the returns that already succeeded.”

The transferable skill is to connect the business subtype to an actual operation, payload, user authority and observable result. An app name starts that investigation; it cannot finish it.

## Sources and scope

Sources accessed on **12 December 2026**. This is documentation research, not an observed SAP implementation. The Community request is also recorded as [BR-019](/labs/solution-architecture-bytes/business-requests/#br-019).

- <span id="source-import"></span>[SAP: Import Sales Documents, 2608](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/7efa7f406b974e17a7176f4d561164e6.html?q=Returns+and+CBAR+Process+). Indexed official text; CBAR restriction and launcher scope.
- <span id="source-api-comparison"></span>[SAP: Customer Return API comparison, 2608.500](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/e236d0343feb422daa7a5730e2a25437.html?locale=ru-RU&state=PRODUCTION&version=2608.500). Full indexed official Russian table, checked against the [Dutch version](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/e236d0343feb422daa7a5730e2a25437.html?locale=nl-NL&state=PRODUCTION&version=2608.500); both flag machine-translated sections. Codes and column assignments agree.
- <span id="source-a2a"></span>[SAP: Customer Return A2A](https://help.sap.com/docs/PRODUCT_ID/03c04db2a7434731b7fe21dca77440da/88075b574160445a8aa3670f0edd12ed.html). Indexed service description; asynchronous bulk structure and message identity.
- <span id="source-manage"></span>[SAP: Manage Customer Returns – Version 2, 2608.500](https://help.sap.com/docs/SAP_S4HANA_CLOUD/03c04db2a7434731b7fe21dca77440da/7eec8dcd568b4dfb8ffb1784ffdc6c2f.html?locale=en-US&state=PRODUCTION&version=2608.500). Indexed display versus processing scope.
- <span id="source-v4-direction"></span>[SAP: Why start using the Customer Return OData V4 API, 3 April 2026](https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/why-you-should-start-using-the-quot-customer-return-a2x-quot-odata-v4-api/ba-p/14365066). Indexed product guidance; retained as a reason to revisit the choice.
- <span id="source-simulate"></span>[SAP: Customer Return – Simulate, OData V4](https://help.sap.com/docs/SAP_S4HANA_CLOUD/03c04db2a7434731b7fe21dca77440da/e2bca9e03c5a4a34b0822d4e782f44d7.html?q=sales+workflow). Indexed constraint: CBAR simulation.
- <span id="source-protocol"></span>[SAP: APIs for Sales](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/055923d19aeb49eca0a572db54105fa4.html?q=SD_BIL_DATA_TRANSFER). Indexed distinction between synchronous execution, asynchronous HTTP response and message-based services.

[Architecture tasks](/labs/solution-architecture-bytes/tasks/) · [Recovery and reconciliation patterns](/labs/solution-architecture-bytes/patterns/#p07) · [Solution Architecture Bytes](/labs/solution-architecture-bytes/)

{% include solution-case-record.html %}
