---
layout: solution-study
breadcrumb_label: Supplier risk evidence review
study_sections:
- id: problem
  label: The evidence rule
- id: architecture
  label: Systems and ownership
- id: walkthrough
  label: Review V08
  exercise: true
- id: pilot-test
  label: Failure tests
- id: study-title
  label: Practice questions
title: Reviewing supplier risk evidence with an AI agent
description: Design a supplier risk review that ties each recommendation to the right service, control and
  source page. Compare it with an assessor’s checklist.
permalink: /labs/solution-architecture-bytes/supplier-risk-evidence/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of public sources and the proposed design. The scenario and pilot size are illustrative.
  The failure examples and acceptance criteria are proposed for a future pilot.
search_intent: Reviewing supplier risk evidence with an AI agent architecture, alternatives, failure tests
  and pilot size
career_impact: mapped
career_skills:
- ai-retrieval
- ai-evaluation
tags:
- enterprise-architecture
- solution-design
- ai
- business-ai
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: '2026-05-12'
  organisation: Deutsche Bank
  kind: First-party account
  finding: Deutsche Bank described using agents to assess supplier documents and propose outcomes with citations
    for human review.
  question: Can an assessor distinguish a recovery schedule from evidence of a completed test?
source_links:
- title: Deutsche Bank · Third-party risk management
  url: https://www.db.com/news/detail/20260513-putting-agentic-ai-to-work-in-third-party-risk-management?language_id=1
- title: Microsoft · Document Intelligence Read model
  url: https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/prebuilt/read?view=doc-intel-4.0.0
related:
- /labs/solution-architecture-bytes/it-change-review/
- /labs/solution-architecture-bytes/order-process-mining/
# ai-discovery-managed:start
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--supplier-risk-evidence.json"
entity_mentions:
  - "business-ai"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Reviewing IT change drafts with ServiceNow and LangGraph"
    url: "/labs/solution-architecture-bytes/it-change-review/"
  - type: "related_topic"
    title: "Finding stalled orders with process mining and SQL"
    url: "/labs/solution-architecture-bytes/order-process-mining/"
# ai-discovery-managed:end
---
# Reviewing supplier risk evidence with an AI agent

{% include labs/solution-byline.html %}

The supplier has uploaded a current continuity plan. A footnote points to a successful recovery exercise for its old hosting region. Would I let a green check reach the renewal meeting?
{: .journal-lead}

[Deutsche Bank’s account]({{ page.source_links[0].url }}) describes a real system that proposes outcomes with citations for human assessors. My example starts with one control for a hosted invoicing service in Frankfurt. The question is whether the supplier demonstrated recovery of that service, in that region, within the agreed review period.

## Ask what the document actually proves
{: #problem}

I would capture the supplier, service, region and control revision before opening the files. The acceptance rule requires the exercise date and measured recovery time. A planned exercise can satisfy a scheduling question. Evidence of a completed exercise must include an observed result. If a table says “4 h”, find the header before deciding whether it is a target or an observation.

Give the assessor three possible findings: supported, contradicted and insufficient evidence. A deterministic check can compare an extracted date with a review window. A model can locate a result buried in a report and explain which text supports it. The risk owner decides what an exception means for the supplier.

## From uploaded document to signed assessment
{: #architecture}

Keep the case and its permissions in the risk workbench. The extraction interface receives an immutable document version, and the saved proposal carries the exact control revision, page and document version used. [Document Intelligence Read]({{ page.source_links[1].url }}) can return extracted text and its location. I would check scanned page numbers and table headings before relying on extracted text alone.

{% include labs/solution-architecture.html %}

Check document permission both when retrieving evidence and when opening the citation. If a report is replaced during review, show the old version as superseded and require a fresh evaluation. The simpler option is the same page viewer and checklist with manual search. That isolates the value of the agent from the value of a better review screen.

## The exercise that covered the other region
{: #walkthrough}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">One current plan and three different claims</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Plan</strong><span>Frankfurt is in scope</span><small>Record the service and intended recovery target.</small></li>
    <li><strong>Exercise</strong><span>Dublin passed</span><small>Show the table and its heading. Keep the result attached to Dublin.</small></li>
    <li><strong>Annex</strong><span>Frankfurt exercise scheduled</span><small>Show the planned date as a future obligation.</small></li>
    <li><strong>Assessor</strong><span>Evidence gap</span><small>Request an observed Frankfurt result. Record the decision in the workbench.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

## Score the misses that matter
{: #pilot-test}

Use two assessors to label a redacted set before comparing the manual and assisted workflows. Include a date shown only in an image, incompatible versions of the same report and a citation the assessor cannot open. Measure incorrect passes, citation validity and total review time including correction. Report results by document type.

Replace the approved report after drafting and then restart the extraction job. The signed decision must stay tied to the original evidence, and an unfinished review must show the version conflict. Test a valid case with one unreadable page. The proposal should identify the missing page and leave the unsupported claim open.
