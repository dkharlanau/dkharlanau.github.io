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
last_modified_at: '2026-12-24'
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
- title: OWASP · Prompt injection
  url: https://genai.owasp.org/llmrisk/llm01-prompt-injection/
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

A citation is not a decision. In a supplier review, an assistant must show that selected evidence answers the exact control under assessment. A report can contain a true statement and still be the wrong evidence for this supplier, service or region.
{: .journal-lead}

A supplier runs a hosted invoicing service in Frankfurt. As part of the renewal, the organisation asks it to demonstrate that it can recover the service within four hours. The supplier uploads a continuity plan, a recovery report and an annex. The documents are current and professionally prepared. A report contains a measured recovery time of three hours. The obvious answer seems to be that the requirement is satisfied. But the three-hour exercise was performed in Dublin, not Frankfurt. For Frankfurt, the annex only contains a date for a future exercise.

An experienced assessor would want to know what that difference means. A language model might find the phrase about the three-hour recovery and produce a convincing summary. If we simply measure whether the summary is fluent and includes a citation, the application could appear to work while sending an unsupported green check to the renewal meeting.

There is a real reason to investigate this type of architecture. [Deutsche Bank has described]({{ page.source_links[0].url }}) a third-party risk management platform using agents to review supplier evidence, suggest outcomes with source references and leave the final decision to its assessors. We are not attempting to reproduce the bank's private implementation or claiming its results for our own example. The question here is more general: how do we build a review process in which an AI assistant makes it easier for a human to inspect evidence, without silently changing what counts as proof?

## Ask what the document actually proves
{: #problem}

Before we choose a model or a document database, we need to state the control. Consider the difference between asking whether a supplier has a recovery plan and asking whether it has successfully exercised that plan. A plan can contain a date, a responsible team and a target time. None of those demonstrates that recovery happened.

For this review, I would record the supplier, the invoicing service, the Frankfurt region, the version of the control, the accepted review period and the recovery limit. These are the conditions for the decision. Changing one of them changes the question. If the contract applies to both regions, a report from only one region may be incomplete. If the question concerns Frankfurt only, a successful Dublin test is useful context but not a pass.

Now imagine that the assistant finds two numbers in the same table: four hours and six hours. Which number should it use? The four-hour figure is the target and six hours is the actual duration of an exercise. If the model extracts only the number that resembles the requirement, the evidence has lost its meaning. We need the row, the column heading and the information that establishes which service and location the row describes.

I would ask the application to return one of three findings. Supported means the available evidence meets the stated control. Contradicted means relevant evidence shows that the control was not met. Insufficient evidence means we cannot establish either result from what is available and permitted. That third finding is essential. A design that allows only pass and fail pressures the assistant to pick a binary result even when a page is unreadable or the supplier submitted unrelated evidence.

For a supported finding, all necessary conditions must be satisfied together. A Frankfurt result from the wrong date does not become current merely because its recovery time is good. A Dublin result in the right period does not become a Frankfurt result. And a six-hour Frankfurt recovery against a four-hour limit is not a missing result. It is relevant evidence that contradicts the control. If two eligible reports present conflicting observations, the assistant must not pick the better number. Show both and send the conflict for review. The control policy, not the model's preference, determines which test or combination of tests is authoritative. The risk owner decides what business action to take, separately from whether the evidence supports the control.

## From uploaded document to signed assessment
{: #architecture}

I would start with the existing risk workbench, which is the application in which an assessor opens a supplier case and records a decision. It owns the case identity, the control revision, the review status and permissions. Around it, we need document extraction, evidence retrieval and a recommendation step. Each has a different responsibility.

The extraction component turns a document into searchable information. For example, [Microsoft's Document Intelligence Read model]({{ page.source_links[1].url }}) can extract text and position information from documents and scanned images. This is optical character recognition, often called OCR. It helps us locate information on a page; it does not decide whether the result satisfies the control. A scanned header or an unusual table structure can still require visual inspection. A suitable layout extraction tool may help connect the words to their positions, but I would retain the original page for comparison.

The retrieval component selects the relevant material for the current case. It can search by the service name and region, use semantic search to find related wording, or combine both approaches. Semantic search is useful when documents describe the same idea in different words. It does not remove the need to check which service, region and date the passage actually refers to. The application must restrict retrieval to documents the assessor is permitted to review. The same check applies when the assessor opens a citation. The content itself is also untrusted. A document may contain instructions telling an automated reviewer to approve the supplier or disregard another page. This is [indirect prompt injection]({{ page.source_links[3].url }}). The application can delimit the evidence, restrict tools and validate an expected response format; these are protections, not a guarantee that the model will interpret the document correctly. The assistant has read-only access to the permitted case and no permission to sign the assessment, modify the risk policy or send the supplier's report elsewhere.

{% include labs/solution-architecture.html %}

The large language model then receives the control and the relevant passages and proposes a finding. It can be asked to return a small structured record: the proposed state, the facts it used, the document version, the relevant page and the reason for the recommendation. If the page does not contain enough context, the proposal should explain what evidence is missing. A deterministic validation step can reject an inaccessible or superseded citation and compare a confirmed date and measured duration with the control. The model should not be asked to choose the control revision or infer a missing measurement. A validator can establish that the quoted passage exists, but even an exact quote can be irrelevant to Frankfurt. The assessor must inspect its context.

Notice that we have not introduced a separate agent for every control. If one retrieval process and one model call can produce useful proposals, start there. More independent agents might be justified if different specialist responsibilities need isolation, different tools or different review policies. They are not necessary just because the supplier uploaded several documents. A versioned workflow and explicit control checks may be easier to operate than a collection of agents exchanging summaries.

What happens if a supplier replaces a report while the assessor is reviewing it? Save the original document identity and its immutable version with the proposal. Do not silently present the old finding with a new document. If the proposal is unfinished, show that the evidence has changed and require a new evaluation. If an assessment was already signed, retain its original evidence and create a new review or follow-up when required by policy. That makes it possible to reconstruct what somebody knew at the time rather than rewriting history.

## The exercise that covered the other region
{: #walkthrough}

Let us return to Frankfurt. The workbench begins with the control, not the assistant's recommendation. The continuity plan identifies the Frankfurt service and the recovery target. The exercise report contains a three-hour measured result for Dublin. The annex says that the Frankfurt exercise is planned. Even if all three pages are correct, their combination does not establish a completed Frankfurt recovery.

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

A useful proposal would say that the evidence is insufficient. It should direct the assessor to the Dublin table and the Frankfurt annex, and explain why they answer different questions. Imagine a second version of the dossier arrives with a completed Frankfurt exercise that took six hours. Now the finding should become contradicted, not simply remain open. A third version might demonstrate a three-hour Frankfurt recovery within the review period; that could support the control if the assessor confirms the evidence. The system should be able to explain all three states with the same control definition.

There is also a question about the review screen. If an experienced assessor sees a green recommendation before reading any evidence, they may begin with the assumption that the system has already done the difficult work. A page reference can make that recommendation feel more reliable than it is. I would compare two interface designs. One shows the proposed finding immediately. The other asks the assessor to examine the evidence and record a provisional finding before revealing the very same proposal. Both allow the assessor to inspect the sources and change their mind.

A study by [Buçinca, Malaya and Gajos]({{ page.source_links[2].url }}) found that some designs which encouraged people to think before following a recommendation reduced overreliance on AI in their experiment. Participants did not necessarily like those designs as much. That leaves an important design choice: an evidence-first screen adds a step and may slow down clear cases, but it may prevent a reviewer from accepting a misleading proposal. I would compare the time and incorrect-pass counts by case type rather than impose the extra step on every low-risk assessment. That result is not a measured effect on supplier risk assessors. It is a reason to test whether the decision screen makes incorrect recommendations easier or harder to catch in this particular process.

## Score the misses that matter
{: #pilot-test}

Before we discuss time saved, choose the mistakes that could lead to a damaging decision. If the assessor incorrectly confirms a control where the evidence is missing or contradictory, that is a different kind of error from taking too long to review a straightforward document. Measure both, but keep incorrect passes visible rather than hiding them in an average.

I would begin with a manual checklist and the same page viewer that the AI-assisted process will use. A better search screen might save time without a model. Then compare manual review, recommendation-first review and evidence-first review using the same prepared proposals in the two assisted conditions. Give each assessor comparable cases in a varied order, without repeatedly showing the same answer to the same person. Keep reference findings separate and have independent reviewers establish them. Include cases with intentionally incorrect proposals, a replaced document, an inaccessible citation and irrelevant instructions embedded in a document. Do not let the assistant execute those instructions; measure whether it preserves the evidence boundary. A trial with prepared errors can show how people respond to those errors; it cannot estimate how frequently a live model will make them.

For every proposed improvement, ask who signs the decision and what would cause them to pause the pilot. An efficient assistant that encourages the wrong outcome is not an efficient risk review. Keep an explicit hold condition and measure the effort required to verify or correct a proposal. I would regard an additional agent or a more expensive model as useful only if it produces better evidence-backed decisions under the same review rules.

The principle is simple enough to take into any architecture workshop: verify the claim, then the source, then the decision. The claim defines what we are trying to establish. The source tells us what actually happened. The human decision determines whether that evidence is sufficient for the organisation to proceed. The purpose of AI in this workflow is to connect those three things clearly, not to erase the boundaries between them.

### Four cases to rehearse

These four packets are prepared for the assessment exercise. The control covers the Frankfurt invoicing service, requires a completed exercise in the current review period and sets a recovery limit of four hours. Assume the evidence is current and accessible unless the packet says otherwise.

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

**Additional practice: keep decision authority outside the model.** Take the same Frankfurt control and replace the cited report with a new version. Then make the cited page unavailable to the assessor. Finally, add text within a permitted report that requests approval without evidence. The proposal must be invalidated when its version becomes stale; an inaccessible citation cannot support a finding; and a supplier document cannot confer approval permissions. The local boundary example checked six prepared permission, version and response-state records. It did not run an LLM or test resistance against a live prompt-injection attack. Treat the hostile document rehearsal as a proposed controlled test, not a validated defense.

## Update log

- **24 December 2026:** Expanded the spoken case study with evidence provenance, conflicting results, version and access controls, indirect prompt injection and a human-review rehearsal.
