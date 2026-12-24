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
last_modified_at: '2026-12-24'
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

When there is no supported system interface, automate the preparation of a business transaction before you automate its submission. The most valuable boundary in a desktop automation is the point where information on a screen becomes a new commitment in another system.
{: .journal-lead}

Picture a dispatch desk at the end of the working day. SAP has a delivery for two cartons, the carrier portal has a booking form, and the clerk must copy the address, service and weight from one application into the other. There is no carrier API available under the current contract. If the clerk makes the same entry fifty times a day, a desktop robot may save useful time. But what if the portal accepts a shipment and then the browser stops responding? A second click could create a second consignment.

The [Lewisham portal automation case]({{ page.source_links[0].url }}) is a useful reference for the general idea of reducing repeated work in an existing portal. We can study the same kind of interface limitation in logistics. Our proposed dispatch desk is a different case. Before building anything, I would confirm that the carrier permits supervised automation under its contract and that the operator's account can legitimately access the required service. If that permission is missing, keep the manual process.

## What actually runs on the PC?
{: #desktop}

There is a difference between using an application interface and using its screen. An API usually gives us an explicitly defined request and response. A desktop robot interacts with a window, browser controls, fields and buttons that were originally designed for people. It may use an identifier for a text box or a dropdown, known as a selector. If the portal is redesigned, that selector can stop working. More importantly, the field may still exist while its business meaning has changed.

The first component I would define is a prepared dispatch record. It is an approved export from SAP S/4HANA or a controlled service reading the released delivery details. For the example it contains delivery D81, the relevant carrier account and service, two parcels, the destination and their weights with explicit units. For a real implementation, the logistics owner decides which delivery state permits a new carrier booking and which changes require a new review.

The second component is the desktop automation. In SAP Build Process Automation, an automation project defines the steps and an attended launcher makes the permitted automation available to an operator. [SAP's attended automation documentation]({{ page.source_links[1].url }}) describes that launcher and its use with the Desktop Agent. The [Windows Desktop Agent 3 installation guide]({{ page.source_links[2].url }}) explains the local component and its requirements. I would install and register it using the customer's approved environment, verify the supported browser and extension, and test the actual user session. A locked workstation or expired portal session is a state to handle, not a reason to bypass authentication.

The clerk remains signed in with their own permitted account. The robot reads D81, opens the agreed carrier form, checks that the displayed account and service are correct, and copies fields into that form. It reads the resulting summary back to the clerk, including the weight and the unit, before the clerk decides whether to submit. The local agent executes the screen interactions; the cloud automation service distributes and manages the flow. That does not make the entire solution offline. The portal and the SAP Build environment have their own network requirements.

I would not introduce an LLM to fill exact addresses or convert weights if the values are already available in structured SAP data. A deterministic mapping is easier to validate. An AI assistant could help classify unfamiliar portal messages, but the message alone should not decide whether a booking succeeded. If its interpretation cannot be supported by a trusted reference, the assistant can ask the operator to investigate.

## Treat preparation, submission and confirmation as separate states
{: #architecture}

I would bring a blank shipping label to the workshop. Ask what it proves. An empty sheet does not prove that no booking exists. It may mean that the booking has not been submitted, the carrier has not returned its label, or the printer failed after the carrier accepted the booking.

{% include labs/solution-architecture.html %}

Our proposed architecture separates the order of events. SAP owns the delivery and the source shipping data. The carrier owns the booking reference that identifies its accepted consignment. The operator owns the explicit submission of the prepared transaction. The automation owns the work record and the evidence it collects, not the carrier's decision. The local journal records which delivery revision was prepared, the current carrier account, the parcel sequence, the submission attempt and the result known at that point. Sensitive data must remain within the approved working location and retention policy.

Before the clerk submits, the work record enters a state that requires reconciliation if the process stops. That way, if Windows restarts between the submit action and recording the response, the next operator does not see a fresh task with no evidence of the prior intention. We cannot prove from a local journal alone that the exact moment of submission occurred. We can, however, preserve the uncertainty and avoid an unsafe automatic repeat.

If the carrier supports searching by the shipper's reference, use a stable reference that represents the intended booking and the applicable delivery and parcel scope. After a lost reply, search using the same carrier account and reference. Verify that the returned booking belongs to the correct shipment. When a unique match is found, save the carrier's booking reference and provide a reprint from that booking. A new label from an existing consignment is not the same as a new consignment.

There is an important exception. A reference entered on a form does not necessarily give the carrier system an idempotency guarantee. The portal may allow duplicates or expose a delayed search result. If the lookup is empty, we cannot assume that nothing has been created. A new booking must wait for a definitive business resolution or authorised manual investigation under the carrier's procedures. If neither a reliable lookup nor a supported recovery process exists, limit the automation to preparing the form and make the operator responsible for subsequent tracking.

## Follow delivery D81 through the desk
{: #booking}

Let us imagine the operator reviews the two-carton shipment and submits the correct form. The next screen is blank. The robot cannot detect the booking number and therefore records the transaction as unknown. The operator checks the carrier portal without sending another booking. A search by the correct account and shipper reference returns booking B7. The shipment details match D81 and the intended parcels, so B7 is recorded and the label can be printed once.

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

Now change one detail. Another clerk at a second workstation loads the same SAP export before the first clerk finishes. Each robot can have a valid local journal; both workers may still believe they are responsible for D81. A single local file does not coordinate multiple workstations. For that reason I would start with one assigned desk and one explicit queue.

Scaling beyond that requires an authoritative shared claim on the delivery and booking scope. One worker must acquire ownership before preparing a submission, and a second worker cannot claim it while the previous attempt remains unresolved. An expired workstation lease may permit a different worker to investigate, but it should never automatically turn an uncertain external booking into permission to submit again. If the organisation already has a shipping worklist that provides this responsibility, reuse it instead of creating another database.

This is where the architecture choice becomes clearer. If a carrier offers an API with supported authentication, unique references and status lookup, that is generally more stable than interacting with a visual form. If it offers bulk upload with a reliable result file, that may also be a better option. An attended desktop robot is useful when these alternatives are unavailable, the repetitive task is well understood, and human confirmation is feasible. The downside is the cost of keeping the robot aligned with a user interface that can change without notice.

## A successful click can be an expensive failure
{: #change}

To test the pilot, change the portal's displayed unit from kilograms to pounds in a controlled test setting and move the service dropdown. A selector might still locate the weight input. The robot could enter the same number with the wrong unit. This is a business error, even if every screen action returned successfully. Compare the actual displayed summary against the prepared source record, check units and account explicitly, and stop on an unexpected control or value.

Microsoft describes [image fallback for UI elements in Power Automate for desktop]({{ page.source_links[3].url }}), which can help locate a control when predefined selectors no longer identify it. It does not establish what the control means or validate the transaction. I would compare SAP Build and Power Automate on the same controlled portal changes if the customer already has both options available. Test the supported versions, licensing, security approval and maintenance effort. Do not choose a desktop platform merely because one impressive demonstration worked.

The first acceptance tests should include a successful supervised booking, a rejected form, a missing confirmation, an expired session, an incorrect unit, a second workstation claim, a lookup with two matching consignments and a failed print after a valid booking. Use a test portal or prepared state transitions, not actual billable shipments, unless a separate authorised production pilot defines what will be submitted. Measure end-to-end time until the correct consignment is known, not how quickly the robot types into the form. Also count corrections, duplicate attempts, unresolved cases and maintenance effort after a version change.

The mental model I would use is prepare, authorise, reconcile. Preparation creates a checked request. Authorisation belongs to the clerk and the established business permissions. Reconciliation tells us what the carrier actually did. Keeping those responsibilities separate is how a desktop robot can improve a process without turning a missing label into a duplicate shipment.

## After listening: recover the dispatch booking

A shipping clerk approves delivery D81, but the carrier portal becomes blank after submission. State which records prove what was approved, what might already have happened, and whether the resulting label belongs to the intended shipment. Then explain why a second workstation cannot automatically take over an unresolved booking.

The prepared state checks exercise these decisions using example data, not a real SAP system, carrier portal or billable consignment.

## Update log

- **24 December 2026:** Expanded the spoken lesson with booking identity, approval boundaries, ambiguous submission recovery, multi-workstation coordination and acceptance tests.
