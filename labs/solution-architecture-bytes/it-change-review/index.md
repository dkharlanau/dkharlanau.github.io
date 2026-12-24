---
layout: solution-study
breadcrumb_label: AI review of IT change requests
study_sections:
- id: problem
  label: Review boundary
- id: architecture
  label: Systems and ownership
- id: walkthrough
  label: Replay C17
  exercise: true
- id: pilot-test
  label: Failure tests
- id: study-title
  label: Practice questions
title: Reviewing IT change drafts with ServiceNow and LangGraph
description: Design an AI review for ServiceNow change drafts. Test stale runbooks, a wrong-environment recovery
  plan and edits made after review.
permalink: /labs/solution-architecture-bytes/it-change-review/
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
search_intent: Reviewing IT change drafts with ServiceNow and LangGraph architecture, alternatives, failure
  tests and pilot size
career_impact: mapped
career_skills:
- ai-agents-mcp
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
  date: '2026-02-10'
  organisation: Iberdrola and AWS
  kind: Joint engineering account
  finding: Iberdrola and AWS describe validating draft IT changes and enriching incidents in ServiceNow with
    agents running on Bedrock AgentCore.
  question: Can an assistant catch an environment mismatch and show a reviewer why it matters?
source_links:
- title: Iberdrola and AWS · Agent-assisted IT operations
  url: https://aws.amazon.com/blogs/machine-learning/iberdrola-enhances-it-operations-using-amazon-bedrock-agentcore/
- title: AWS · Amazon Bedrock AgentCore
  url: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html
- title: OpenTelemetry · Agent instrumentation
  url: https://opentelemetry.io/blog/2026/agent-harness-genai-instrumentation/
related:
- /labs/solution-architecture-bytes/supplier-risk-evidence/
- /labs/solution-architecture-bytes/field-installation-orchestration/
# ai-discovery-managed:start
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--it-change-review.json"
entity_mentions:
  - "business-ai"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Reviewing supplier risk evidence with an AI agent"
    url: "/labs/solution-architecture-bytes/supplier-risk-evidence/"
  - type: "related_topic"
    title: "Orchestrating field installations with Salesforce and Camunda"
    url: "/labs/solution-architecture-bytes/field-installation-orchestration/"
# ai-discovery-managed:end
---
# Reviewing IT change drafts with ServiceNow and LangGraph

{% include labs/solution-byline.html %}

A review is an assessment of a particular version of a change, not a permanent property of the change request. If the draft changes after the assistant has checked it, that check may no longer be valid. This is the principle I would use to design AI-assisted change management.
{: .journal-lead}

Imagine the infrastructure team is preparing change C17. The planned activity is to update a service running in the European production cluster. Every required field is complete. The person reviewing the request reads a rollback procedure that sounds plausible. It describes a cluster in the same region, but the cluster belongs to the test environment. A recovery procedure that restores the wrong environment is not a useful recovery procedure.

An engineer then corrects the plan while an automated review is still running. Which version should the assistant's comment apply to? This is a different problem from simply recognising a technical mistake. The review may correctly describe the draft it read and still be wrong when attached to the current draft. We need to protect the relationship between the finding and the version that produced it.

[Iberdrola and AWS]({{ page.source_links[0].url }}) describe using agents to assist ServiceNow IT operations, including assessment of change drafts. That is a public account of their approach, not evidence that our own change review will work. I would start with a narrowly defined family of planned changes in a company using a service management system. ServiceNow is the example workbench. The change manager remains the decision owner; the review service contributes advice that can be reproduced and challenged.

## Read the environment from the asset record
{: #problem}

First, define what the word environment actually means in the organisation. A server name or a label such as Europe is not sufficient. Several business services may operate in Europe, and each may have test, staging and production installations. A configuration item, often called a CI, is a record of an asset or service that the organisation manages. A configuration management database relates those records to services and environments. The quality of those relationships matters more than the sophistication of the model.

For C17, let the change refer to the canonical production cluster identifier from the asset registry. Keep the declared operation, target configuration item, planned maintenance window, dependencies and rollback evidence together. If the asset registry and the draft disagree about the target, do not let an assistant guess which one is correct. Return a finding that identifies the disagreement and sends the question to the engineer or service owner.

This also helps us separate two kinds of check. Suppose the change says production and the selected recovery target explicitly says test. A deterministic rule can detect that mismatch. If a mandatory approval has no corresponding record, a rule can identify the missing approval without asking a model to interpret it. These checks are predictable and should produce the same result for the same inputs.

Now suppose the rollback plan is written in free text. It describes restoring the previous image, restarting the correct service and confirming that a smoke test passes. A model may help identify ambiguous references, steps missing from an approved procedure or text that appears to refer to a different environment. But it must retrieve the approved runbook for the service and target, not simply the document with the most similar words.

A runbook is an operational procedure maintained under version control. We should know which revision was authorised, whether it applies to the intended release and environment, and whether it has been superseded. An LLM cannot establish those properties simply by reading the contents of the document. The workbench and the knowledge registry must provide that context.

## An agent returns a review comment
{: #architecture}

I would divide the design into a change workflow, a review job and a guarded comment writer. The workbench owns the draft and its approval state. A review job reads an identifiable snapshot of the request, resolves the asset record, retrieves the applicable runbook and runs the deterministic checks. Only when the text needs interpretation does it call a language model. The last component accepts a structured finding and decides whether it is still current enough to attach to the change.

[Amazon Bedrock AgentCore]({{ page.source_links[1].url }}) provides runtime and observability capabilities and can run a LangGraph-based service. LangGraph is one way to describe a workflow with explicit steps and state. It is useful when we need to resume a review after a delayed dependency or route uncertain cases to a human. But I would not start by creating several specialist agents if a short Python workflow with deterministic checks and one optional model call can do the job. The trade-off is between the flexibility of an orchestrated workflow and the extra effort required to operate and test it.

{% include labs/solution-architecture.html %}

What does a useful finding look like? It identifies the change, the exact version of the draft, the resolved environment, the runbook revision, the failed rule or ambiguous passage, and the evidence supporting the recommendation. The workbench should be able to say whether the review is complete, contains a defect or could not be completed. A missing result is not a clean result. If retrieval fails because the knowledge service is down, show the check as unavailable.

The model's output should be advisory. A separate, narrowly authorised service may write a review comment, but neither that service nor the model needs permission to approve the change, schedule a deployment or execute recovery. The manager can consider the finding alongside other required checks. Passing this review does not mean that deployment is safe, and it certainly does not mean that deployment has taken place.

There is a subtle implementation risk here. Suppose our comment writer reads the draft version, finds that it matches the review, and then pauses. The engineer edits the draft before the writer submits its comment. Two separate requests do not constitute an atomic check and update. If the workbench provides a reliable conditional update or a transaction within its own boundary, use it to reject a stale result. Verify the actual API contract before assuming it supports that guarantee. If that contract is unavailable, attach findings as immutable revision-specific records and have the current review view filter by revision. A late comment may still be useful as history, but it must not be displayed as a current clean assessment.

Use a correlation identifier to connect the review job, retrieval, checks and advisory result. [OpenTelemetry's agent harness example]({{ page.source_links[2].url }}) illustrates the value of testing the instrumentation itself. For this workflow, record a trace of check outcomes and the identifiers of the revisions that were used, not unrestricted copies of change descriptions or production recovery instructions. Keep detailed evidence in the workbench under its permissions. A trace should help an operator understand why a run did not complete without becoming a new data leak.

## Change the draft during the check
{: #walkthrough}

Follow C17 through the review. Revision eleven identifies the production cluster, but its recovery instructions identify test. The deterministic check returns an environment mismatch and cites the asset record and the inconsistent recovery reference. If the mismatch is only present in narrative text, the model can point the reviewer to the relevant passage and let the reviewer confirm the interpretation.

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">A useful finding can expire before it arrives</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Draft</strong><span>Production is selected</span><small>Resolve the exact configuration item before looking up operational instructions.</small></li>
    <li><strong>Check</strong><span>Recovery plan names test</span><small>Return the mismatch with its supporting passage. Leave approval with the manager.</small></li>
    <li><strong>Edit</strong><span>Engineer saves revision 12</span><small>Reject late write-back for revision 11. Queue a fresh check only for the new revision.</small></li>
    <li><strong>Review</strong><span>Current draft reopened</span><small>Show only current findings as actionable and retain the earlier decision trail.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

During that review the engineer saves revision twelve. Now the target and recovery instructions agree. Would I accept the old result because the change number is still C17? No. The result belongs to revision eleven. Record its history and run the relevant checks on twelve. A new review might find that the corrected recovery instructions use an older runbook, or that a required approval became invalid after the target changed. We cannot infer that the latest draft is safe merely because one earlier mistake was fixed.

If a queue delivers the same review request twice, use a stable identity for the change revision and the applicable review policy or evidence versions. The two attempts can have separate trace identifiers, while a repeated run for the same inputs does not create multiple current advisories. A genuinely different runbook or control version is a new review condition, even when the change draft itself has not changed. That distinction allows the team to invalidate precisely the findings that need rechecking instead of repeatedly reviewing everything.

## Give the reviewer the hard examples
{: #pilot-test}

I would begin with a controlled set of drafts for one family of planned changes. A change manager and a technical reviewer agree on what is a defect, what is merely ambiguous, and which evidence is required to reach either conclusion. Keep a few difficult examples for the evaluation, rather than designing the prompt from every expected answer.

Test a draft with the wrong environment, one with a superseded runbook, and one whose configuration item is missing. Next, simulate the knowledge service being unavailable. Verify that the service reports an incomplete review, not a pass. Simulate a draft edit after a job starts and confirm that the earlier result never becomes a current finding. Finally, replay the request after a restart and check that it does not create duplicate current results. These are proposed acceptance tests for a controlled pilot.

Compare a rules-only review with a review that also interprets the free text. Use the same drafts and the same reference decisions. Measure missed defects, unnecessary returns for rework, and the time a reviewer needs to verify the result. Record failures by defect type: an excellent summary of a wrong-environment change is not a successful finding. The initial release should stop if the review routinely labels unavailable checks as complete or allows a stale finding to appear current. Test new service families before generalising the design.

It is useful to separate the responsibilities into three words: version, evidence, authority. Which draft did we check? Which record supports the finding? Who is allowed to act? If the answer to the first or second question changes, the review may need to be repeated. The third question stays with the organisation, never with the model.

**After listening: Replay the version boundary.** Prepare C17 revision eleven, a review based on runbook revision four, and a later edit to revision twelve. Decide which result should appear as actionable, what happens when the runbook itself changes, and how an unavailable evidence check differs from a clean result. In the local prepared-record model, eleven assertions passed across revision matching, incomplete checks and deduplication. It did not validate concurrent write-back, ServiceNow permissions or a live LangGraph deployment.

## Update log

- **24 December 2026:** Expanded the narrated review architecture, version-bound findings, conditional write-back, evidence scope and review-only acceptance tests.
