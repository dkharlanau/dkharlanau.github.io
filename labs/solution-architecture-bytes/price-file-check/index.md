---
layout: solution-study
breadcrumb_label: Offline price file checker
study_sections:
  - id: try-it
    label: Try it locally
  - id: architecture
    label: Systems and ownership
  - id: handoff
    label: File to SAP
    exercise: true
  - id: version
    label: Rules and recovery
  - id: study-title
    label: Practice questions
title: "Check a sales price file on a PC before it reaches SAP"
description: "Try a local CSV checker for overlapping price dates. See where a desktop tool should hand control to SAP S/4HANA and the pricing team."
permalink: /labs/solution-architecture-bytes/price-file-check/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "Check a sales price file on a PC before it reaches SAP architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - sales-pricing
  - delivery-testing
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-08-25"
  organisation: "Department for Education"
  kind: "Desktop release guide"
  finding: "The department publishes an offline tool for checking learner data against versioned rules before submission."
  question: "Could a pricing team run the same kind of check before importing a new price list?"
source_links:
  - title: "Department for Education · Offline FIS release guide"
    url: https://www.gov.uk/government/publications/check-how-accurate-your-ilr-data-is-with-fis/fis-release-guide-2025-to-2026
  - title: "SAP Help · Manage Prices – Sales, F4111"
    url: https://help.sap.com/docs/r/a376cd9ea00d476b96f18dea1247e6a5/latest/en-US/b2a4b6024aa54e30af5a523ff62f43bc.html
  - title: "MDN · Using files from web applications"
    url: https://developer.mozilla.org/en-US/docs/Web/API/File_API/Using_files_from_web_applications
related:
  - /labs/solution-architecture-bytes/desktop-dispatch/
  - /labs/solution-architecture-bytes/b2b-order-portal/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--price-file-check.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "An attended Windows robot for a carrier portal without an API"
    url: "/labs/solution-architecture-bytes/desktop-dispatch/"
  - type: "related_topic"
    title: "B2B order portal connected to SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/b2b-order-portal/"
# ai-discovery-managed:end
---
# Check a sales price file on a PC before it reaches SAP

{% include labs/solution-byline.html %}

One price ends on 30 June. The next starts on 30 June. I would put those two lines in front of Sales before asking anyone to build a new pricing interface.
{: .journal-lead}

The [UK Department for Education’s FIS]({{ page.source_links[0].url }}) is a useful design reference from outside SAP. Providers can check a file locally before submission. I borrowed that separation for a distributor whose pricing analysts work with spreadsheets on managed PCs.

## Find the one day both prices claim
{: #try-it}

[Open the offline checker](/assets/downloads/price-file-check.html) or <a href="/assets/downloads/price-file-check.html" download="price-file-check.html">save the single HTML file</a> and open it in a desktop browser. No installation or SAP account is required. Try the example, change the second start date to 1 July and check it again.

The exercise uses a simplified UTF-8 CSV for one sales organisation, condition type and unit. Dates include both endpoints. The key is customer, product and currency. Two active rows for that key violate this distributor’s requirement, even if their prices agree. The sample has a second customer with the same product so you can see where the comparison must stop.

## How much can a browser prove?
{: #architecture}

Try the checker with the network disconnected. The useful boundary is easy to demonstrate. An analyst can catch a conflict inside a file while having no idea what price is already active in SAP.

{% include labs/solution-architecture.html %}

Give C01 a second row starting on 1 July and the local overlap disappears. Now imagine a third record in SAP valid through 15 July. I would show both outcomes in the demo before anyone uses a green result as permission to import.

## Where the desktop check ends
{: #handoff}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Two rows for one customer can cover the same day</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Sales analyst</strong><span>C01 · P17 · EUR</span><small>The current row covers 1–30 June. A second row starts on 30 June.</small></li>
    <li><strong>Local check</strong><span>One shared day</span><small>Group by the full pilot key and report both source records. Keep the original file unchanged.</small></li>
    <li><strong>Price owner</strong><span>1 July or 30 June?</span><small>Check the signed agreement. Amend the start or end date in the source, then rerun the check.</small></li>
    <li><strong>SAP specialist</strong><span>Verify in SAP</span><small>Check the released template and existing records. Simulate an order before and after the change.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

The browser [File API]({{ page.source_links[2].url }}) lets the user choose the input. The example checks only the selected rows. It has no visibility of existing SAP conditions, scales or approval history. A green result can coexist with a conflicting live record.

[SAP documents spreadsheet work in Manage Prices – Sales]({{ page.source_links[1].url }}). The CSV here is a teaching format. Use the supported template for the target release and normal SAP permissions. I would require the pricing specialist to compare a test order on each side of the boundary before releasing a price change.

## What I would put on every PC
{: #version}

Distribute the same reviewed tool version and keep the rule ID on each exception report. Use synthetic data for the demonstration. In a company rollout the owner should approve the file location, retention and disposal of any exported reports. A browser tab cannot govern the laptop’s backups.

The biggest risk is an old rule producing a plausible result. Rehearse recovery with a previous version and an input that passes only the old rule. If the business needs a guarantee that every user checks today’s live prices, my choice would change to a managed service with a current SAP read.
