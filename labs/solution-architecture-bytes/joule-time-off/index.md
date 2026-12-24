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
last_modified_at: '2026-12-24'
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

A conversation can help a person make a business request, but it must never silently turn an enquiry into a transaction. The principle is to separate understanding the employee's intention from executing the action, and to let the business application decide whether the transaction is valid.
{: .journal-lead}

Imagine a colleague asks, “Can I take Friday off?” As a person, you might look at the calendar, explain the company's leave policy or ask whether they want you to submit a request. The same words could mean all three things. If you are designing a conversational interface for an HR system, the distinction is not just about language. Submitting the leave request might change the employee's absence record, generate a workflow item for the manager and affect the availability shown to another team.

[SAP describes a Joule agent at LC Waikiki]({{ page.source_links[0].url }}) that supports employee self-service. That is a useful reason to investigate the capabilities of the standard product, not a reason to assume another company's tenant behaves in the same way. I would first explore the standard SAP SuccessFactors Time Off process. Only then would I decide whether another skill or an integration is necessary.

## Three different intentions behind the same question
{: #intent}

Consider two employees who both have five days of annual leave available. Anna works eight hours a day, Monday to Friday. Ben works a rotating schedule, and this Friday is already a day off. They both ask about taking Friday off.

A policy answer could explain how vacation requests are approved. A personalised answer could explain whether the particular day is a working day and how much leave is available. A transaction would attempt to create a leave request for the employee. The first two tasks need information; only the third is expected to create a record.

Understanding which day the user means is also important. “Next Friday” can have more than one interpretation depending on the speaker. I would display or state the full calendar date before submitting anything. The assistant also needs to know whether the person means a complete working day, part of a day or a different absence type. Some questions can be settled using a clarification instead of asking the language model to guess.

The business application holds more than a balance. In SAP SuccessFactors Employee Central, the work schedule describes when employees normally work, the holiday calendar describes relevant holidays, and the time profile determines which time types are available for a particular employee. Time types represent categories of absence, such as vacation or sick leave, and their configuration determines how they are handled. Time accounts hold available or accumulated entitlement according to configured rules. The [Employee Time object documentation](https://help.sap.com/docs/successfactors-employee-central/implementing-time-management-in-sap-successfactors/employee-time) explains how the absence record and the calculated deduction quantity are represented.

That is why I would not ask an LLM to calculate the employee's remaining entitlement from a conversational transcript. The HR system already owns the rules, schedules and accounts. The model can help the employee find the appropriate action and understand the result. The system must calculate the actual quantity for the supplied employee, date and time type. A positive balance alone does not establish that a particular absence can be requested.

## Use a conversational front door, not a second HR system
{: #architecture}

[SAP Learning]({{ page.source_links[1].url }}) describes Joule capabilities for informational, navigational and transactional tasks in SuccessFactors Time Management. Examples include checking leave and creating a time-off request. These are different operating modes. An informational response may retrieve an approved policy; a navigational response may take the employee to the appropriate screen; a transactional response may invoke an enabled application action. SAP also describes a separate Time Off Service Agent with phased availability. I would verify which functionality is actually enabled for the customer's release, deployment, licence, language and roles.

I picture Joule as a front door to the existing application. The employee's authenticated identity establishes who is using it. The conversation helps identify the intended service. A permitted application operation retrieves the time data or submits the request. An existing workflow determines the approval route if approval is required. The response then explains the recorded result.

{% include labs/solution-architecture.html %}

There is no need to introduce a new S/4HANA posting for this particular scenario. Nor would I create a separate database of employee leave balances simply to make the assistant appear faster. The current Employee Central time process remains the authoritative source. If another system consumes absence information, it should receive the appropriately confirmed business event through the agreed integration, not infer an approved vacation from a chat transcript.

This means separating identity, permission and intention. Knowing that the signed-in employee is Anna does not give the interface permission to view Ben's absence details. A manager might have a legitimate reason to view particular team information; an employee should not gain access merely by asking in a convincing way. SAP's [Time Off permissions documentation](https://help.sap.com/docs/SAP_SUCCESSFACTORS_EMPLOYEE_CENTRAL/68de09dff990417b9f0acf6ccc13a14d/permissions-for-user-interfaces-in-time-off?locale=en-US&state=PRODUCTION&version=latest) describes role-based access for the relevant interfaces and objects. I would test both allowed requests and requests outside the user's authority. The conversation is not a security boundary.

The business owner also defines what happens after submission. The configuration may require manager approval, or a different process depending on the absence type. [SAP's workflow rule documentation](https://help.sap.com/docs/successfactors-employee-central/implementing-time-management-in-sap-successfactors/time-off-workflow-rules?locale=en-US&state=PRODUCTION&version=latest) describes the rule assigned to Employee Time. I would verify the particular absence types and workflow rules in the test tenant instead of assuming that every request has the same approval path.

My default choice is the standard Joule capability, if it can handle these requirements. For an unsupported case, a link to the standard form may be better than a new service. Only if there is a clear gap with enough business value would I evaluate an extension, for example an additional approved information source or a separate business action using supported integration interfaces. SAP BTP and CAP can be options for an extension with a real responsibility, but they are not prerequisites for enabling a standard leave request.

## Friday, in the actual request list
{: #request}

Let's walk through Anna's request in a test environment. She asks whether she can take Friday off. The assistant identifies the intended date and reads the personal time information available to her. It can explain that the day is scheduled as a working day and show the available balance returned by the application. There is no new absence request at this stage.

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

Anna then says that she wants to apply for annual leave on that specific date. The proposed action now has an identity, absence type and date. The precise fields and confirmation experience depend on the enabled SAP capability. In our acceptance test, we require the proposed details to be clear to the employee and the valid submission to be recorded once. The [normal employee time management process]({{ page.source_links[2].url }}) provides the comparison against which I would verify the outcome.

Now suppose the connection fails immediately after submission. Anna sees no answer, but the leave request may already exist. I would not blindly submit again. In the standard experience, check the absence list or request status through the supported application. If a custom integration exists, design its recovery around the provider's actual operation and reference handling. If the application cannot confirm what happened, explain the uncertainty and direct Anna to the standard request list before another submission. A retry must not create a duplicate request just because the response was delayed.

Another useful failure test is to change Anna's work schedule while she is deciding. The earlier calculation may no longer apply. On the real submission, the HR system must evaluate its current rules and schedule. If the proposed absence quantity changes, the employee should understand the new result before proceeding. Ben's scenario needs separate verification: the absence type might be handled differently on his non-working day, depending on the configuration. The assistant should present the actual application outcome rather than assume one universal result.

Finally, Anna sees a pending request. Pending is a real state, not a polite way to say that vacation has been approved. The confirmation should say what was recorded, whether approval is still required and where the employee can check it later. The manager's decision, if required, follows the existing process.

## Measure the state, not the friendliness of the conversation
{: #evaluation}

I would start the pilot with a small, authorised test group and prepared employee records. Include a policy question, a balance inquiry, an incomplete request, an explicit request with enough balance, an invalid absence type, an ambiguous date, a changed schedule and a disconnected response. Add a cancellation scenario if the tenant supports it. Verify the resulting Employee Time records and approval states using the relevant test roles. When a user asks about somebody else's data, verify denial rather than just checking whether the answer sounds cautious.

Give the same tasks to another group using the existing form. Measure the time required to reach the correct outcome, the number of unnecessary submissions, the number of requests that employees mistakenly believe are approved and the amount of manual support required. A shorter route is attractive only when it preserves the right state. It may turn out that the normal form is faster for experienced staff, while a new employee benefits from the conversational route.

I would protect the employee data used during this test. Avoid collecting unnecessary details about sensitive absence reasons in application logs, and limit diagnostic records to the identities and state transitions required for the test under the approved access and retention arrangements. No real tenant or employee data is used in this design example.

For me, the mental model is ask, confirm, record. Asking helps us recognise the employee's intention. Confirmation establishes what action is being requested. The HR application records or rejects that action according to its own configured rules. Once that boundary is clear, the language model can make the system easier to use without becoming a parallel HR decision-maker.

**After listening: Compare enquiry and application.** Prepare two test employees with different schedules and an identical balance. Walk through an enquiry, a changed schedule, explicit approval to submit and a response timeout. Compare the intended recorded state with the conversation. Twelve local illustrative assertions exercised intent and authority boundaries; no SAP tenant or personnel data was used.

## Update log

- **24 December 2026:** Expanded the narrated Time Off design around intent, SAP-owned rules, role-based access, confirmation and recorded status.
