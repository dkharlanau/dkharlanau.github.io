---
layout: solution-study
breadcrumb_label: Local document review
study_sections:
  - id: sources
    label: Collection scope
  - id: architecture
    label: Systems and ownership
  - id: review
    label: Review flow
    exercise: true
  - id: release
    label: Release controls
  - id: study-title
    label: Practice questions
title: "A desktop review queue for files outside Microsoft 365"
description: "Design a local review workflow for approved text exports from SAP and desktop folders. Compare Purview coverage, Presidio suggestions and human review."
permalink: /labs/solution-architecture-bytes/local-document-review/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "A desktop review queue for files outside Microsoft 365 architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - ai-data-governance
  - ai-evaluation
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-12-15"
  organisation: "Newham Council"
  kind: "Public service case study"
  finding: "Newham describes using Purview for Microsoft 365 searches and identifies a coverage gap for some local and external records."
  question: "How would a reviewer account for a locally stored SAP export without sending the entire folder to a model?"
source_links:
  - title: "Local Government Association · Microsoft Purview at Newham Council"
    url: https://www.local.gov.uk/case-studies/microsoft-purview-improving-information-governance-investigations-and-subject-access
  - title: "Presidio · Detection, masking and limitations"
    url: https://github.com/data-privacy-stack/presidio
related:
  - /labs/solution-architecture-bytes/archive-digitisation/
  - /labs/solution-architecture-bytes/enterprise-document-management/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--local-document-review.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "From scanned inspection cards to an SAP equipment history"
    url: "/labs/solution-architecture-bytes/archive-digitisation/"
  - type: "related_topic"
    title: "Document management for 65,000 users: architecture and sizing"
    url: "/labs/solution-architecture-bytes/enterprise-document-management/"
# ai-discovery-managed:end
---
# A desktop review queue for files outside Microsoft 365

{% include labs/solution-byline.html %}

The search returned 42 documents. The reviewer remembers a spreadsheet saved on a project laptop. The difficult question is whether anybody looked there.
{: .journal-lead}

[Newham’s account of Microsoft Purview]({{ page.source_links[0].url }}) is unusually useful because it names a limitation. Local and external records can fall outside a Microsoft 365 search. I would test that boundary with a fictional service team and a small set of approved SAP case extracts.

## Start with a list of places searched
{: #sources}

For this pilot the records owner supplies two approved sources. One is the case set collected through the existing Microsoft 365 process. The other is a controlled folder containing exported SAP service notes in plain text. The desktop tool can open only files explicitly selected for this case. It has no permission to search the whole computer.

My requirement is a manifest with source, case reference, content digest, processing outcome and reviewer. The first test includes 42 collected items and five selected files. Two of the five are exact copies of collected items. There are 47 occurrences and 45 distinct contents. I would keep both figures.

## How do we preserve the origin of a copy?
{: #architecture}

A reviewer can save a second reading of identical text. The organisation may still need to explain why the text appeared in two places. That calls for two different keys in the local database.

{% include labs/solution-architecture.html %}

If two of the five extracts match existing content, I expect 47 origins and 45 different contents. Try removing one origin from the case. Its twin must still open from its own source. I would run that test before evaluating any automatic redaction.

## The copy and the original answer different questions
{: #review}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Reconcile occurrences before reviewing proposed edits</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Records owner</strong><span>42 collected</span><small>Register the approved case set and document which locations the initial search covered.</small></li>
    <li><strong>Desktop reviewer</strong><span>Five selected</span><small>Add five permitted extracts and retain a separate origin for every item.</small></li>
    <li><strong>Local queue</strong><span>45 distinct texts</span><small>Two exact matches share content. Keep all 47 source references and propose edits only on working copies.</small></li>
    <li><strong>Case owner</strong><span>Release review</span><small>Check the exception list, underlying context and every proposed edit. Return decisions to the existing case process.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

A Python desktop app could use a local SQLite queue and [Presidio]({{ page.source_links[1].url }}) to suggest text spans for review. The project explicitly warns that automatic detection can miss sensitive information. I would start with known internal identifiers and a manually reviewed sample. Keep original files read-only and put proposed edits on a separate working copy.

The digest helps the reviewer avoid repeating work. It cannot decide whether the surrounding context makes the same text relevant in two places. Preserve the source links and get a decision from the case owner for each occurrence.

## Give the reviewer a deliberately unreadable file
{: #release}

A file parser failure must appear beside the successful results. The interface should have a separate state for unreadable, unsupported and awaiting review. Zero suggestions on a file that could not be opened would be a dangerous result.

My first choice is to resolve source coverage in the existing platform. I would add a local application only if the gap persists and the customer can govern local copies, temporary files and disposal. The records team owns release and retention decisions. This is an engineering exercise using synthetic text.
