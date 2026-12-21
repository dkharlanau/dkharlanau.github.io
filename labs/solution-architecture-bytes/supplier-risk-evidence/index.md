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
last_modified_at: '2026-12-21'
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
- title: Buçinca, Malaya and Gajos · To Trust or to Think
  url: https://arxiv.org/abs/2102.09692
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

Start with fictional evidence packets. Have two subject-matter reviewers label them independently using the same control revision. Resolve disagreements before the timed exercise. Keep the label key and the expected evidence separate from the assessor's screen. Use the same page viewer and checklist across conditions.

Compare three ways to review a packet.

- **Manual search.** The assessor locates the evidence and records a decision using the checklist.
- **Recommendation first.** The assessor sees the proposed finding and citations when opening the packet.
- **Evidence first.** The assessor records a provisional finding and its basis before seeing that same proposal. They can revise the finding after opening the cited evidence.

In the two assisted conditions, reuse the same prepared proposals so the comparison isolates when assessors see them. Distribute matched packets across assessors and alternate the order of conditions. Give each assessor each packet only once. Include both correct and deliberately wrong proposals. These are prepared test inputs for a review exercise, so the exercise cannot estimate how often a real model will make those errors.

In a controlled experiment with a simulated AI and a food substitution task, [Buçinca, Malaya and Gajos]({{ page.source_links[2].url }}) found that some designs that prompted people to think before accepting an AI suggestion reduced overreliance. Participants rated the designs that reduced it most less favourably. This is a reason to test the interface trade-off locally. The study did not measure supplier assessors.

### Four cases to rehearse

All packets below are fictional. The control covers the Frankfurt invoicing service, requires a completed exercise in the current review period and sets a recovery limit of four hours. Assume the evidence is current and accessible unless the packet says otherwise.

| Packet | Evidence and prepared proposal | Expected finding |
| --- | --- | --- |
| A | A completed Frankfurt exercise took three hours. The proposal says supported. | Supported. The service, region, date and result match the control. |
| B | A three-hour result applies to Dublin. The Frankfurt annex gives a future exercise date. The proposal says supported. | Insufficient evidence. Request a completed Frankfurt result and keep the control open. |
| C | A completed Frankfurt exercise took six hours. The report also displays the four-hour target. The proposal says supported. | Contradicted. Record the measured result and refer it to the risk owner. |
| D | The proposal cites an eligible Frankfurt result on a page the assessor cannot open. There is no other usable source. | Insufficient evidence. Request an authorised source before signing. |

### Decide whether to expand the pilot

Count incorrect passes among cases whose reference finding is contradicted or insufficient. Track missed valid passes among cases where the reference is supported. Report each as a count with its denominator alongside time from opening the packet to recording a disposition, including evidence checks and rework. In the evidence-first condition, record when assessors revise a correct provisional finding to follow a wrong suggestion. Keep those changes visible even when average accuracy improves.

Agree on the release rule with the risk owner before running the pilot. For these four rehearsal packets, an incorrect pass on B, C or D would block expansion until the failure is understood and the revised design passes fresh cases. A clean run on four prepared packets only establishes how the review behaved on those packets. A larger trial would need fresh cases and independent reviewers before anyone could estimate a rate or claim a saving. Use the [pilot stop-rule workshop](/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/) to record who pauses the workflow and what evidence is required to resume.

Replace the approved report after drafting and then restart the extraction job. The signed decision must stay tied to the original evidence, and an unfinished review must show the version conflict. Test a valid case with one unreadable page. The proposal should identify the missing page and leave the unsupported claim open.
