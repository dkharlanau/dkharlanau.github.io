---
layout: solution-study
breadcrumb_label: Payroll to Finance
study_sections:
  - id: two-ledgers
    label: Control totals
  - id: architecture
    label: Systems and ownership
  - id: posting-run
    label: Posting flow
    exercise: true
  - id: period-closed
    label: Period close
  - id: study-title
    label: Practice questions
title: "Connecting SAP payroll to Finance through a late transfer"
description: "Scope an SAP payroll and S/4HANA Finance integration. Test a retroactive cost centre change, reconcile the posting run and protect employee detail."
permalink: /labs/solution-architecture-bytes/payroll-to-finance/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "Connecting SAP payroll to Finance through a late transfer architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - delivery-testing
  - integration-recovery
  - integration-ownership
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-02-20"
  organisation: "Tai Tarian"
  kind: "Contract award"
  finding: "The housing provider awarded a contract covering HR, payroll, finance, implementation and reporting."
  question: "If total payroll stays flat, how would Finance catch an expense charged to the wrong team?"
source_links:
  - title: "Tai Tarian · Integrated HR, Payroll and Finance contract award"
    url: https://www.find-tender.service.gov.uk/Notice/015735-2026
  - title: "SAP S/4HANA · Technical sequence of posting payroll to Accounting"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/749809c7d9fa45109f25cadf78827f31/b118dd5321e8424de10000000a174cb4.html
  - title: "SAP ERP HCM EHP7 · Example of posting retroactive accounting data"
    url: https://help.sap.com/docs/ERP_HCM/8fb375a863b64f54beb41d4b699c3c2d/c618dd5321e8424de10000000a174cb4.html
related:
  - /labs/solution-architecture-bytes/workforce-access/
  - /labs/solution-architecture-bytes/migration-reconciliation/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--payroll-to-finance.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "When a job changes, who removes the old SAP access?"
    url: "/labs/solution-architecture-bytes/workforce-access/"
  - type: "related_topic"
    title: "Migration reconciliation: prove the load before cutover"
    url: "/labs/solution-architecture-bytes/migration-reconciliation/"
# ai-discovery-managed:end
---
# Connecting SAP payroll to Finance through a late transfer

{% include labs/solution-byline.html %}

The payroll control total matches the ledger to the cent. One manager has still been charged €800 for somebody who left the team last month. Which check would have caught it?
{: .journal-lead}

[Tai Tarian’s award notice]({{ page.source_links[0].url }}) brings HR, payroll and finance into a single programme. I would use a backdated transfer as the acceptance exercise for a company running SAP payroll. The numbers below isolate one expense allocation. They are invented for the exercise and say nothing about the buyer’s pay rules.

## Ask for a second reconciliation
{: #two-ledgers}

Assume an expense of €4,000 was posted entirely to Purchasing. HR then corrects the effective date. The approved allocation is €3,200 to Purchasing and €800 to Finance. The employee’s payment is unchanged.

At company level, the difference is zero. At cost centre level, the absolute differences add to €1,600. I like that number as a warning that two allocations are wrong. The amount moving between teams is €800. Adding the two differences would double the correction.

I would keep employee-level comparisons in Payroll. Even a summary risks identifying a person in a one-person cost centre. The report owner should test permissions with that example. The controller should be able to reconcile the posting run by company code, expense account, period, currency and cost centre using authorised summaries.

## Where can a zero balance hide an error?
{: #architecture}

I would hide the company total during the first review. As soon as someone sees zero net change, the temptation is to declare the correction complete.

{% include labs/solution-architecture.html %}

I would give the controller a comparison showing Purchasing at €3,200 and Finance at €800. Then I would swap the two destination codes in a test extract. The overall €4,000 still balances. The cost-centre test must fail.

## Follow the correction into the ledger
{: #posting-run}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">One expense allocation, shown before and after correction</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Payroll</strong><span>Run R8 · €4,000</span><small>The original result and posting reference point to Purchasing. Retain both.</small></li>
    <li><strong>HR correction</strong><span>Earlier move</span><small>HR supplies the effective date. Payroll recalculates the approved split in a test run.</small></li>
    <li><strong>Accounting</strong><span>−€800 and +€800</span><small>Match the posting documents to the corrected run. Purchasing falls to €3,200 and Finance receives €800.</small></li>
    <li><strong>Controller</strong><span>Net change €0</span><small>Reconcile the company total and both cost centres. Payroll separately confirms the payment stayed the same.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

SAP’s [posting sequence]({{ page.source_links[1].url }}) separates evaluating payroll results, creating posting documents and posting to Accounting. An older [ERP HCM example]({{ page.source_links[2].url }}) illustrates reversal and replacement in a retroactive run. That example is useful for reasoning about the result. I would verify the actual document grouping, accounts and open posting period in the target release.

My diagram shows the **net expense effect**. There may be several underlying entries. A flat payroll total and a successful interface message cannot establish that the cost centres are right.

## Close the period before the rehearsal
{: #period-closed}

Give the controller a late correction after closing last month. Ask which permitted posting date to use and how to retain the period the expense belongs to. Capture both dates in the reconciliation. Leave the case open if the target rejects the posting.

Then interrupt the return message after Finance has accepted the documents. My first recovery choice is to match the run to the existing journal references. A fresh submission could duplicate the expense. Only retry after the posting owner has established what failed.

I would ask a second reviewer to demonstrate both the €800 transfer and the unchanged employee payment without exposing a payslip to the reporting team.
