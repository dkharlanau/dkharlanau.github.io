---
layout: solution-study
breadcrumb_label: Leave requests with Joule
study_sections:
  - id: intent
    label: Three intents
  - id: architecture
    label: Systems and ownership
  - id: request
    label: Request flow
    exercise: true
  - id: evaluation
    label: Test design
  - id: study-title
    label: Practice questions
title: "Using Joule for leave requests in SAP SuccessFactors"
description: "Test SAP SuccessFactors Time Off with Joule. Distinguish policy questions, balances and leave requests. Keep approvals in the existing workflow."
permalink: /labs/solution-architecture-bytes/joule-time-off/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "Using Joule for leave requests in SAP SuccessFactors architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - ai-evaluation
  - integration-ownership
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-07-20"
  organisation: "LC Waikiki"
  kind: "SAP customer report"
  finding: "SAP reports that LC Waikiki uses a Joule-based agent for employee requests including leave and payroll queries."
  question: "When an employee asks about Friday, can the system tell an enquiry from a request?"
source_links:
  - title: "SAP · Q2 2026 AI highlights and LC Waikiki employee self-service"
    url: https://news.sap.com/2026/07/sap-business-ai-release-highlights-q2-2026/
  - title: "SAP Learning · Joule in SAP SuccessFactors Time Management"
    url: https://learning.sap.com/courses/sap-successfactors-time-and-workforce-management-academy/using-joule-in-sap-successfactors-time-management_f34c4f6f-7ef1-4334-a357-d7153b6d0847
  - title: "SAP Help · Using Time Management as an employee"
    url: https://help.sap.com/docs/successfactors-employee-central/using-time-management-in-sap-successfactors/using-time-management-as-employee?locale=en-US
related:
  - /labs/solution-architecture-bytes/joule-retail-launch/
  - /labs/solution-architecture-bytes/workforce-access/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--joule-time-off.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "A Joule skill for a retail launch across SAP and a store portal"
    url: "/labs/solution-architecture-bytes/joule-retail-launch/"
  - type: "related_topic"
    title: "When a job changes, who removes the old SAP access?"
    url: "/labs/solution-architecture-bytes/workforce-access/"
# ai-discovery-managed:end
---
# Using Joule for leave requests in SAP SuccessFactors

{% include labs/solution-byline.html %}

“Can I take Friday off?” Try answering that as a colleague. You might check the rota, explain the leave policy or ask whether I want you to submit a request. Only one of those choices changes a record.
{: .journal-lead}

[SAP describes a Joule agent at LC Waikiki]({{ page.source_links[0].url }}) that helps with leave and payroll questions. I would check standard capabilities before building a custom agent. I would measure one additional outcome in our own pilot. After the conversation, can the employee tell me whether anything was submitted? The example below uses a fictional service centre.

## Friday is a poor test until you pick the employee
{: #intent}

Give two employees the same leave balance. One works Monday to Friday. The other has Friday off under a rotating schedule. A generic policy explanation may be accurate and still fail to answer either person’s question.

[SAP Learning]({{ page.source_links[1].url }}) describes checking balances, requesting time off and asking policy questions through Joule. I would first verify those capabilities for the enabled release, locale, absence type and role. The requirement is a reliable handoff to the existing [Employee Central time process]({{ page.source_links[2].url }}). There is no new S/4HANA posting in this design.

## Where does the request become real?
{: #architecture}

I would ask HR to show me the same Friday in two calendars. If one employee has a scheduled day off, copying the other employee’s answer into a demonstration hides the most interesting part of this integration.

{% include labs/solution-architecture.html %}

Suppose I ask about Friday and then explicitly request it. I expect zero new records after the question and one pending request after submission. If the standard task passes that test, I would leave CAP and a custom Joule skill out of this pilot.

## I would put the request reference on the test sheet
{: #request}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">One employee asks about Friday and then chooses to apply</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Employee</strong><span>Ask about Friday</span><small>Establish the exact date and leave type. A policy enquiry leaves the request list unchanged.</small></li>
    <li><strong>Joule</strong><span>Personal balance</span><small>Check the signed-in employee’s available information and clarify the intended working day.</small></li>
    <li><strong>Time Off</strong><span>Submit once</span><small>On explicit instruction, use the enabled flow or the normal form. Verify the recorded request.</small></li>
    <li><strong>Manager</strong><span>Pending or approved</span><small>Follow the configured approval process. Show the recorded state when the employee asks again.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

The proposed acceptance test uses the same employee in the conversation and in the normal application. Inspect the request list with the employee’s own permissions. If the conversational interface cannot distinguish an enquiry from an instruction reliably, my fallback is a link to the pre-existing form.

One subtle test is to change the shift between asking for the balance and submitting. Make the employee review the actual date and absence quantity the system proposes. The schedule owner must settle a disputed working day.

## The first metric I would show HR
{: #evaluation}

Count the cases in which an employee thinks leave is approved while the request is still pending. Even one such failure in a small pilot deserves investigation. An integration that hands a plausible sentence to the scheduling desk can turn that misunderstanding into a coverage risk.

I would run the same tasks through the ordinary form. Give each participant one cancellation and one ambiguous date. The choice between form and conversation should depend on who reaches the correct state and who can explain it afterwards.
