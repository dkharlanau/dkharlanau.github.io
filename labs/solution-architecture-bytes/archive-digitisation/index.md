---
layout: solution-study
breadcrumb_label: Local archive digitisation
study_sections:
  - id: station
    label: Desktop station
  - id: architecture
    label: Systems and ownership
  - id: matching
    label: Matching flow
    exercise: true
  - id: control
    label: Quality check
  - id: study-title
    label: Practice questions
title: "From scanned inspection cards to an SAP equipment history"
description: "Build a local OCR review station with Tesseract and SQLite. Match scanned cards to an SAP equipment extract and keep the page behind each accepted field."
permalink: /labs/solution-architecture-bytes/archive-digitisation/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "From scanned inspection cards to an SAP equipment history architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - logistics-master-data
  - ai-evaluation
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-06-16"
  organisation: "UK government"
  kind: "Programme announcement"
  finding: "The government described making Extract available to planning authorities to turn legacy documents into usable data."
  question: "Can a maintenance team trace an equipment number back to the exact place it appeared on a scan?"
source_links:
  - title: "UK government · Extract and digitisation of planning documents"
    url: https://www.gov.uk/government/news/ai-tool-to-slash-planning-decision-times-as-government-accelerates-push-to-build-15-million-homes
  - title: "Tesseract · Scan quality and deskewing"
    url: https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html
  - title: "Tesseract · Tab-separated OCR output"
    url: https://tesseract-ocr.github.io/tessdoc/FAQ
related:
  - /labs/solution-architecture-bytes/local-document-review/
  - /labs/solution-architecture-bytes/engineering-drawings/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--archive-digitisation.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "A desktop review queue for files outside Microsoft 365"
    url: "/labs/solution-architecture-bytes/local-document-review/"
  - type: "related_topic"
    title: "Which drawing belongs on an SAP maintenance order?"
    url: "/labs/solution-architecture-bytes/engineering-drawings/"
# ai-discovery-managed:end
---
# From scanned inspection cards to an SAP equipment history

{% include labs/solution-byline.html %}

The archive has a box labelled “Line 7”. On one inspection card I can read either E170 or E17O. Both numbers exist in SAP. I would put that card in the first demonstration.
{: .journal-lead}

The [UK announcement about Extract]({{ page.source_links[0].url }}) made me think about a different archive. A plant is taking over a maintenance contract and needs to find the last inspection for each machine. The paper records stay on site. My design uses a local review station and a synthetic collection of cards.

## Give the reviewer the original pixels
{: #station}

I would run Tesseract on a managed desktop, with a local SQLite index and an approved, dated equipment extract from S/4HANA. No live SAP session is needed to transcribe a card. The data flow starts with a page reference and an unchanged source scan.

[Tesseract’s guidance on scan quality]({{ page.source_links[1].url }}) explains why a tilted page can disrupt line detection. Keep the rotation parameters with the derivative. Its [tabular output]({{ page.source_links[2].url }}) is useful for locating text on the processed page. My requirement is a visible link back to the correct area of the original. A bounding box from a rotated image needs a coordinate conversion.

## How do we connect a scan to equipment?
{: #architecture}

Put a scan beside a dated equipment list and cover the asset description. Can the reviewer still justify which machine received the inspection? That is the question I would design the workstation around.

{% include labs/solution-architecture.html %}

On page 184 both E170 and E17O pass a lookup. A serial number on the card may settle the question. If it does not, I still want the page searchable by batch and date. Requiring a machine number just to save the scan would encourage guessing.

## Both readings pass the lookup
{: #matching}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Card 184 · keep the reading and the equipment decision separate</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Scan desk</strong><span>Page 184</span><small>Register the original and batch position. Retain a separate corrected image for recognition.</small></li>
    <li><strong>Local OCR</strong><span>E170 or E17O</span><small>Store candidate text, page coordinates and engine version. Show the original crop beside the field.</small></li>
    <li><strong>Asset steward</strong><span>Two matches</span><small>Compare both records with the serial plate reference and the installation history on the inspection date.</small></li>
    <li><strong>Archive index</strong><span>Link or hold</span><small>Record the approved asset, evidence and reviewer. Keep ambiguous pages visible in the queue.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

If the inspection happened before a motor swap, the current location can be misleading. The equipment owner should compare the serial number and installation dates with the card. If that history is missing, keep the transcription searchable and the equipment link unresolved.

My first integration would be a reviewed exception file for the asset steward. Write access to equipment history is a separate choice. The cost of searching an unresolved card is usually easier to explain than the risk of attaching an inspection to the wrong asset.

## What would make me stop the batch?
{: #control}

I would seed a rotated page, two similar asset numbers, a missing scan and the same page scanned twice. Ask a second reviewer to reconstruct an accepted match from the manifest alone. Then unplug the scanner midway through a batch and reconcile every expected page on restart.

The most important failure is a confident wrong link. Sample accepted rows as well as rejected ones. A high character score can hide an error in the one field that decides which machine receives the history. The supervisor owns acceptance. Technicians get permission to view only reviewed records for their area.
