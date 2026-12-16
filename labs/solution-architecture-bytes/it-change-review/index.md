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
last_modified_at: '2026-12-16'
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

Change C17 affects the European production cluster. Its recovery plan names a test environment in the same region. Every mandatory field is filled in. What would a reviewer need to send it back?
{: .journal-lead}

[Iberdrola and AWS]({{ page.source_links[0].url }}) describe checking ServiceNow change drafts with agents. I would pilot one family of planned changes in a company that already uses ServiceNow. The change manager is the decision owner. The assistant’s contribution is a finding the reviewer can reproduce from the draft, the asset record and the applicable runbook.

## Read the environment from the asset record
{: #problem}

Resolve the change’s configuration item to a canonical environment ID. Use rules to catch mismatches in structured fields and identify missing approvals. Retrieve only approved runbook versions applicable to that service and environment. The model can compare a narrative rollback plan with the retrieved passages and call out an ambiguous reference.

Tie findings to the draft revision and the runbook version. A recommendation for revision 11 goes stale when the engineer switches the target on revision 12. Define that acceptance condition before designing the prompt. Request a human review if the inventory and the draft disagree about which service will be changed.

## An agent returns a review comment
{: #architecture}

[Bedrock AgentCore]({{ page.source_links[1].url }}) can host a LangGraph service and supply runtime and observability capabilities. The ServiceNow integration starts from the change workflow. I would give the review job permission to read the allowed change and knowledge records and return a typed advisory finding. Write the comment from a separate service that rechecks the draft revision.

{% include labs/solution-architecture.html %}

Keep a correlation ID across the draft, retrieval and result. [OpenTelemetry’s agent harness example]({{ page.source_links[2].url }}) illustrates testing what the traces actually emit. For this pilot I would capture tool outcomes, versions and reasons for abstaining. The operator should be able to follow a failed run without unrestricted copies of change contents in telemetry.

## Change the draft during the check
{: #walkthrough}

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

## Give the reviewer the hard examples
{: #pilot-test}

Test a current draft with a superseded runbook, a missing asset record and a temporary search outage. The assistant must distinguish an unavailable check from a clean result. Repeat an event after restart and verify the write-back creates one current advisory result.

Compare rules-only and assisted review on the same labelled drafts. Measure wrong-environment findings, false returns for rework and time spent validating the evidence. Use different service families for follow-up evaluation before extending the pilot. The baseline gives us a choice. Keep rules for families with predictable mistakes. Trial the model where free text changes the outcome. The risk I care about most is a missed defect on a confident-looking review.
