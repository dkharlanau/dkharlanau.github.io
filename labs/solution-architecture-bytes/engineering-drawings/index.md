---
layout: solution-study
breadcrumb_label: Engineering drawing control
study_sections:
  - id: two-identities
    label: Version ownership
  - id: architecture
    label: Systems and ownership
  - id: issue-log
    label: Document flow
    exercise: true
  - id: coverage
    label: Quality measures
  - id: study-title
    label: Practice questions
title: "Which drawing belongs on an SAP maintenance order?"
description: "Design a controlled engineering repository around SAP S/4HANA Document Management. Trace equipment links, drawing revisions and work already in progress."
permalink: /labs/solution-architecture-bytes/engineering-drawings/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "Engineering document control with SAP S/4HANA maintenance orders and drawing revision history"
career_impact: mapped
career_skills:
  - logistics-master-data
  - integration-ownership
  - delivery-release
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-03-02"
  organisation: "Cadent"
  kind: "Tender notice"
  finding: "The buyer asks for metadata on asset drawings, workflow automation and more reliable reporting on document quality."
  question: "A new drawing was released at noon. Which revision did the morning crew receive?"
source_links:
  - title: "Cadent · Statutory Technical Asset Repository tender"
    url: https://www.find-tender.service.gov.uk/Notice/018626-2026
  - title: "SAP S/4HANA Document Management · Status and history"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/212a1f53cd069354e10000000a4450e5.html
  - title: "SAP S/4HANA Document Management · Object links and new versions"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/1317b7d3a93c4763a041b49532666fd7/5b34dd52fd04bf66e10000000a441470.html
related:
  - /labs/solution-architecture-bytes/condition-monitoring/
  - /labs/solution-architecture-bytes/enterprise-document-management/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--engineering-drawings.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "From a sensor alert to an SAP maintenance decision"
    url: "/labs/solution-architecture-bytes/condition-monitoring/"
  - type: "related_topic"
    title: "Document management for 65,000 users: architecture and sizing"
    url: "/labs/solution-architecture-bytes/enterprise-document-management/"
# ai-discovery-managed:end
---
# Which drawing belongs on an SAP maintenance order?

{% include labs/solution-byline.html %}

I would ask the document controller to find yesterday’s drawing first. The current one is usually easy. Yesterday’s copy tells me whether the company can reconstruct a job.
{: .journal-lead}

[Cadent’s repository tender]({{ page.source_links[0].url }}) identifies tagging, workflow and reporting gaps. For a manufacturer with an existing engineering vault and S/4HANA maintenance, I would follow a drawing through one revision change. I am assuming the vault already controls engineering approval.

## What does “latest” mean on a work order?
{: #two-identities}

In this plant, drawing D14 covers two variants of a packing machine. Revision C is approved for the original equipment. Revision D applies after a retrofit. One line has been converted. The other has a maintenance order open against the old assembly.

I would let Engineering own the released file and applicability in the vault. The SAP document info record holds the approved reference, revision and link to the technical object. A controlled issue record ties the work order to the actual revision given to the crew. I would first check whether the current work package already retains this evidence.

The [SAP status history]({{ page.source_links[1].url }}) can show the maturity of a document. [Object link behaviour]({{ page.source_links[2].url }}) when a new version is created depends on configuration. Neither tells me which physical variant was installed at 08:00.

## Which revision left the document system?
{: #architecture}

If I open the work order at noon, I need to answer two questions. Which drawing is applicable now? Which drawing did the technician actually receive at eight?

{% include labs/solution-architecture.html %}

I would issue C to two orders and retrofit only one machine. Release D, then reconstruct both original issues. The team should explain why the same document change produces two different follow-up decisions.

## What changed between 08:00 and noon?
{: #issue-log}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Order M62 and the moment a revision becomes relevant</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Engineering vault</strong><span>Revision C</span><small>Release the approved drawing for the original assembly and identify the applicable equipment.</small></li>
    <li><strong>Maintenance</strong><span>08:00 · M62</span><small>Issue C for equipment E17. Retain the order, recipient and revision reference.</small></li>
    <li><strong>Engineering change</strong><span>12:00 · D released</span><small>D covers retrofitted units. Find open packages and compare the installed variant with the change.</small></li>
    <li><strong>Work coordinator</strong><span>Review M62</span><small>Record whether to reissue or retain C under the approved procedure. Keep the original issue history.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

I would carry the vault ID, revision, equipment identity, applicability and approval time across the interface. Keep a reference to the exact original and proof of issue. A file digest can help establish that a retrieved copy is unchanged. It cannot prove the drawing was suitable for the equipment.

The awkward requirement is access during a vault outage. One option is a controlled local copy with a defined expiry. That buys availability at the risk of missing a withdrawal. Where the crew must verify release status online, a lookup failure puts the issue on hold.

If the local work procedure requires a stop on revision change, the issue log should identify affected crews and record acknowledgement. The accountable engineering team decides whether work can proceed.

## A perfect tagging score can hide the wrong drawing
{: #coverage}

Try one search by equipment number and a second by functional location. Replace the equipment while keeping the location. An inherited link to C may now be wrong even though the metadata is complete.

I would sample released orders and measure whether an independent reviewer can retrieve the issued drawing and its applicability evidence. Count wrong variants separately from missing links. They call for different corrections, and only one will show up in a report of empty fields.
