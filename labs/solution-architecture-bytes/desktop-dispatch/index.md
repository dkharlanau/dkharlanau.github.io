---
layout: solution-study
breadcrumb_label: Dispatch desk automation
study_sections:
  - id: desktop
    label: Execution boundary
  - id: architecture
    label: Systems and ownership
  - id: booking
    label: Booking flow
    exercise: true
  - id: change
    label: Maintenance cost
  - id: study-title
    label: Practice questions
title: "An attended Windows robot for a carrier portal without an API"
description: "Use SAP Build Process Automation and Desktop Agent on Windows to prepare carrier bookings from SAP deliveries and handle missing confirmations."
permalink: /labs/solution-architecture-bytes/desktop-dispatch/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "An attended Windows robot for a carrier portal without an API architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - integration-recovery
  - delivery-ams
  - logistics-tm
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-11-04"
  organisation: "Lewisham Council"
  kind: "Public service case study"
  finding: "Lewisham described automating a repeated verification task through an existing portal."
  question: "What should a desktop assistant do when a carrier portal goes blank after submission?"
source_links:
  - title: "Local Government Association · Lewisham portal automation"
    url: https://www.local.gov.uk/manual-automated-lewishams-data-driven-approach-housing-cost-verification-4-november-2026
  - title: "SAP Build Process Automation · Attended automations"
    url: https://help.sap.com/docs/build-process-automation/sap-build-process-automation/attended-automations
  - title: "SAP Help · Install Desktop Agent 3 for Windows"
    url: https://help.sap.com/docs/build-process-automation/sap-build-process-automation/install-desktop-agent-3-8c42e11b33824acc8273713f276589ea?locale=en-US&state=PRODUCTION&version=Cloud
  - title: "Microsoft Learn · Fallback strategies for desktop UI elements"
    url: https://learn.microsoft.com/en-us/power-automate/desktop-flows/ui-elements-fallback-mechanism
related:
  - /labs/solution-architecture-bytes/price-file-check/
  - /labs/solution-architecture-bytes/transport-network/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--desktop-dispatch.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Check a sales price file on a PC before it reaches SAP"
    url: "/labs/solution-architecture-bytes/price-file-check/"
  - type: "related_topic"
    title: "Transport network integration with SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/transport-network/"
# ai-discovery-managed:end
---
# An attended Windows robot for a carrier portal without an API

{% include labs/solution-byline.html %}

The dispatch clerk has two browser tabs and a stack of labels. The carrier portal accepts bookings, but this contract has no API. I would start by finding the last duplicate consignment.
{: .journal-lead}

[Lewisham’s account of portal automation]({{ page.source_links[0].url }}) describes housing cost verification. My example takes the interface constraint into a shipping office. Assume the carrier permits supervised automation and each operator already has an account. Without that permission I would keep manual entry.

## What actually runs on the PC?
{: #desktop}

The clerk selects one released S/4HANA delivery from an approved export. The proposed desktop automation checks the carrier account, service, postcode, weight unit and number of packages. It copies values into the agreed fields and stops at review. The clerk owns the final submission.

SAP describes [attended automations]({{ page.source_links[1].url }}) launched by a person and an [agent installed for Windows]({{ page.source_links[2].url }}). The managed PC runs the UI actions in the user session. SAP Build supplies the automation project and the portal still needs a connection. I would test the browser extension, session lock and centrally deployed agent version on the actual workstation. Local execution does not make the process offline.

## Who has the right to book the truck?
{: #architecture}

I would bring a blank label to the workshop. It forces the team to answer a concrete question. If the browser stops after the clerk presses Submit, what evidence lets us print a replacement safely?

{% include labs/solution-architecture.html %}

I would store D81 as awaiting confirmation before handing control to the clerk. If the portal later shows B7 against D81, attach B7 and offer a reprint. Without a reliable lookup, keep the automation limited to preparing the form.

## The label is missing. Is the booking missing too?
{: #booking}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Delivery D81 · two cartons and one booking reference</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Dispatch queue</strong><span>D81 · two cartons</span><small>Select one released export and verify the assigned workstation and carrier.</small></li>
    <li><strong>Desktop Agent</strong><span>Fill and pause</span><small>Populate the carrier form. Read the summary back against D81 and show the differences.</small></li>
    <li><strong>Clerk</strong><span>Submit once</span><small>The clerk confirms. The screen goes blank before a label appears. Mark the result unknown.</small></li>
    <li><strong>Carrier portal</strong><span>Find booking B7</span><small>Recover B7 by shipper reference. Reprint its label and record the evidence with D81.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

My requirement for the portal is a lookup by the shipper’s reference. The desktop journal records the delivery, parcel sequence, booking attempt and returned reference in the approved work area. A reprint reads an existing booking. A new consignment needs a fresh decision.

A journal on one PC cannot prevent two desks from submitting the same export. Keep this pilot to one assigned queue. Before adding a second workstation I would introduce a shared claim on the delivery and a recovery procedure for abandoned work.

## A successful click can be an expensive failure
{: #change}

On the test portal, switch the default from kilograms to pounds and move the service dropdown. A bot may fill every field successfully while buying the wrong service. Read back the displayed unit, account and summary. On any mismatch stop before submission.

If the customer already uses Power Automate for desktop, compare its [UI fallback options]({{ page.source_links[3].url }}) on that same change. A second selector can find a moved field. It cannot prove the business meaning is unchanged. That risk is why I would budget for a named owner after every portal release.
