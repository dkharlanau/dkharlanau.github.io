---
layout: solution-study
breadcrumb_label: Employee access transfers
study_sections:
  - id: dates
    label: Effective dates
  - id: architecture
    label: Systems and ownership
  - id: change-window
    label: Access flow
    exercise: true
  - id: undo
    label: Corrections
  - id: study-title
    label: Practice questions
title: "When a job changes, who removes the old SAP access?"
description: "Trace an employee transfer across SAP SuccessFactors, Microsoft Entra ID and SAP Access Control. Design the approvals, removal evidence and recovery path."
permalink: /labs/solution-architecture-bytes/workforce-access/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "Employee transfer and SAP role removal with SuccessFactors, Microsoft Entra ID and SAP Access Control"
career_impact: mapped
career_skills:
  - integration-ownership
  - delivery-testing
  - lead-stakeholders
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-10-21"
  organisation: "UMass Amherst"
  kind: "Hiring brief"
  finding: "The university seeks expertise across account provisioning, removal, access requests and periodic reviews."
  question: "Can a buyer still approve yesterday’s requisition after changing departments?"
source_links:
  - title: "UMass Amherst · Lead Identity and Access Management Engineer"
    url: https://careers.umass.edu/jobs/lead-identity-access-management-engineer-amherst-massachusetts-united-states
  - title: "Microsoft · Entra ID and SuccessFactors integration reference"
    url: https://learn.microsoft.com/entra/identity/app-provisioning/sap-successfactors-integration-reference
  - title: "SAP Access Control · Creating access requests and simulating risk"
    url: https://help.sap.com/docs/SAP_GRC_ACCESS_CONTROL_FOR_SAP_HANA/089bf50e6c264e93830372ea870f0681/4e83783b3bc5086ce10000000a421bc1.html
  - title: "UNC Greensboro · Identity lifecycle and governance programme"
    url: https://its.uncg.edu/tech-initiatives/identity-and-access-management/
related:
  - /labs/solution-architecture-bytes/payroll-to-finance/
  - /labs/solution-architecture-bytes/approval-routing-and-identity/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--workforce-access.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Connecting SAP payroll to Finance through a late transfer"
    url: "/labs/solution-architecture-bytes/payroll-to-finance/"
  - type: "related_topic"
    title: "SAP invoice approval: routing, identity and four-eyes control"
    url: "/labs/solution-architecture-bytes/approval-routing-and-identity/"
# ai-discovery-managed:end
---
# When a job changes, who removes the old SAP access?

{% include labs/solution-byline.html %}

A buyer moves to Accounts Payable on Monday. By lunchtime she can process invoices. Can she still approve a purchase request from Friday?
{: .journal-lead}

The [UMass Amherst role]({{ page.source_links[0].url }}) covers both granting and removing access. [UNC Greensboro]({{ page.source_links[3].url }}) describes the work of defining lifecycle rules around its chosen SailPoint platform. I would start the workshop there. A department change sounds simple until two managers disagree about the last task somebody should finish.

## Give the transfer three dates
{: #dates}

In my example HR enters the change on Thursday. The transfer takes effect on Monday. The invoice role is approved on Tuesday. My first requirement is that the workflow records all three dates. If Friday’s approval must be completed, the old manager can assign a deputy.

The proposed company uses SAP SuccessFactors Employee Central, Microsoft Entra ID and SAP Access Control. [Microsoft’s integration reference]({{ page.source_links[1].url }}) describes how employee data reaches the directory. I would inspect the selected employment and the mapped attributes for a person with two assignments. One updated department field is poor evidence for who should approve a particular invoice.

## Who verifies the old privilege has gone?
{: #architecture}

I would ask the old manager to demonstrate a blocked approval after the move. A successful directory update tells me who the employee is. I still need to see what the SAP account can do.

{% include labs/solution-architecture.html %}

On Monday the directory shows the new department, but the old test account still approves a purchase. I would leave the conflicting grant pending, assign the removal failure and verify the deputy can see the outstanding work. A new identity platform would solve very little here.

## A Monday with fewer permissions
{: #change-window}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">One employee, two accountable managers and a deliberate gap in authority</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Employee Central</strong><span>Thu · transfer entered</span><small>Record the future assignment. Do not start new spending authority early.</small></li>
    <li><strong>Old manager</strong><span>Fri · open work</span><small>Move the outstanding approval to a deputy and verify the worklist.</small></li>
    <li><strong>Access team</strong><span>Mon · remove</span><small>Apply the change and verify the old privilege in the SAP target. Hold conflicting grants if removal fails.</small></li>
    <li><strong>New manager</strong><span>Tue · approve</span><small>Review the proposed role and conflict check. Verify the resulting permissions in the target.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

I would use the existing [SAP Access Control request and risk simulation]({{ page.source_links[2].url }}) for role changes. The company owns the rule that treats these two duties as conflicting. The checks on when to proceed and who handles an incomplete removal belong in the implementation plan.

A directory change can succeed while a target role removal fails. The service desk needs the employee reference, target account, requested action, effective time and evidence of what the target shows now. A green workflow history cannot settle that last question. The downside is a possible delay to the new job. I would arrange cover for that delay before switching on automated removal.

## HR cancels the transfer on Tuesday
{: #undo}

I would treat the cancellation as a new decision. First compare approved and effective access. Remove the invoice authority if it took effect, then have the old manager confirm which purchasing responsibilities are still needed. Leave reassigned work with the person who accepted it until a supervisor decides otherwise.

For someone genuinely holding two jobs, run the same analysis by assignment and organisation. If the duties really have to overlap, the control owner must document the exception, its expiry and the independent review. That is a different pilot.
