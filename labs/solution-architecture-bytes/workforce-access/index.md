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
last_modified_at: '2026-12-25'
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

Remove conflicting authority before granting new authority. That is the principle I would use to design an employee transfer across enterprise systems. It is easy to change a department on a screen. It is rather harder to know exactly what a person is allowed to do after that change. A good identity architecture needs to connect the date of the business decision with the permissions that are actually effective in each application.
{: .journal-lead}

Imagine a buyer called Anna. On Friday she works in purchasing. Her manager has authorised her to approve certain purchase requests. On Monday she moves to Accounts Payable, where she will help process supplier invoices. We want her to start her new job without unnecessary delays. But suppose the company has decided that approving purchases and processing the related invoices are conflicting duties. We cannot just add the second role to her existing account and hope that the first one disappears.

It is worth understanding why this matters before discussing the technology. Separation of duties means that certain combinations of business powers should not belong to one person without an approved control. It is not a universal rule that two role names conflict. A company decides which activities overlap in a dangerous way, in which organisation and for which transactions. The architecture must implement that decision without making up new policies.

Anna has an unfinished purchase approval from Friday. A manager might say, let her finish that approval on Monday before we remove the old role. That seems convenient, but the permission to approve a purchase does not belong to the person forever. It belongs to her assigned responsibility. We need a way to move the unfinished work to someone who still has that responsibility. The new manager can arrange cover for invoice work until the new access is ready. Think of those as two separate business decisions. Do not try to solve both by letting the old and new roles overlap.

The [UMass Amherst role]({{ page.source_links[0].url }}) describes responsibility across access provisioning and removal. [UNC Greensboro]({{ page.source_links[3].url }}) describes its identity governance initiative. These motivate the architectural question; our buyer example is illustrative and not a description of either organisation.

## Three dates that cannot be replaced by one
{: #dates}

HR records Anna's transfer on Thursday. Her new assignment is effective from Monday. Her new invoice role is approved on Tuesday. We have three dates, and they do three different jobs.

The first tells us when the organisation learned about the transfer. The second tells us when the business responsibility changes. The third tells us when a particular access request was approved. There is a fourth timestamp which matters just as much when we operate the system: when the target application actually changed its permissions, or when we observed the new state.

This is a common mistake in workflows around employee data. We receive an update and treat it as an instruction to execute immediately. But the HR system often contains changes that are entered in advance. Sending Anna the new invoice role on Thursday would be wrong, even if an integration event arrived successfully. Equally, waiting for the approval of her new role before removing the old one could leave purchasing authority active after the transfer.

In SAP SuccessFactors Employee Central, the employee data contains information about people, employment and job assignments. A person can have more than one employment or assignment, depending on the organisation and its configuration. [Microsoft's Entra provisioning connector]({{ page.source_links[1].url }}) has documented mappings and matching behaviour for SuccessFactors, including special employment scenarios and effective-date queries. I would inspect those mappings and the actual tenant rather than guess that a single department string determines the correct permissions.

For this example we record the person, employment assignment, target account and organisation separately. In our simple case Anna keeps the same person identity and SAP account. Her purchasing assignment ends at the agreed Monday boundary. The new assignment becomes valid then. The exact boundary should be a defined local business time or a precisely specified timestamp, not an ambiguous string called Monday. That is important when jobs run in different countries. We also keep the revision of the transfer, so that if HR corrects it on Friday, a previously queued instruction cannot quietly overwrite the newer decision.

## Where responsibility changes hands
{: #architecture}

Let us picture the architecture as a chain of responsibilities. The HR system owns the employment decision. The directory is where the organisation manages the identity used by its applications. An identity provisioning service can read selected employee information and update directory accounts according to defined mappings. [SAP Access Control]({{ page.source_links[2].url }}) can manage approved access requests, role additions and removals, and risk analysis, for configured target systems. The SAP application itself is where the resulting permissions must be effective.

These components can work together, but they do not all own the same truth. If a directory shows that Anna belongs to Accounts Payable, that is evidence about the directory. It is not evidence that an SAP purchase approval is now impossible. A particular SAP system may still contain a direct role assignment or a composite role which gives the same authority through another path. The target verification must consider the actual relevant authorisation, not only the name of one role.

{% include labs/solution-architecture.html %}

I would build a small coordination record around that chain. It can be part of an existing identity governance solution if that solution supports the required workflow. We do not necessarily need a new application. The record identifies the approved transfer revision, relevant assignments and target accounts. It keeps the desired removal and grant actions, responsible owners, dates and the evidence available after each action.

The worker is the part of the integration that performs a particular operation. For instance, a worker may submit the approved removal request through a supported connector. It records the result of the request, but it does not invent new authority. A verification step reads or checks the target's resulting state through an authorised mechanism. Actual permission behaviour should be tested with appropriate approved test accounts and a controlled business action in a non-production environment. A blocked purchase approval with the intended control reason is much more useful than a screenshot of an updated employee department.

If one target system is unavailable on Monday, it is entirely possible that the directory has changed while SAP access has not. We need a visible unresolved removal. Depending on policy, the responsible security or application owner may apply a pre-approved containment control, such as restricting the affected account or function, while the integration is repaired. We must not falsely report that authority has been removed when we cannot establish its state. New conflicting permissions remain on hold. A general account block has a much wider business effect, so it needs a defined escalation policy, not an automatic reaction to every short communication problem.

## The transfer window
{: #change-window}

Instead of trying to make three systems change at one instant, I would plan a small transfer window with explicit transitions. On Thursday, the planned transfer is registered and checked. On Friday, Anna's old manager looks at unfinished work and assigns the pending purchase request to an authorised deputy. The system that owns the worklist confirms that the deputy has accepted or can access the task, according to its workflow rules. This is a work transfer, not an access grant to Anna.

On Monday, at the effective boundary, purchasing authority must end as required by the company's policy. We request removal from the target and record the time. We then check the actual result. If the operation times out, we cannot tell simply by looking at the timeout whether it happened or not. We should reconcile against the target through the supported access mechanism rather than sending another uncontrolled operation on the assumption that nothing changed.

The new grant can be prepared earlier, including the required approvals and risk assessment, but the transition must respect the effective date and the verified absence of the conflicting privilege. This company only approves the new role on Tuesday. That means Anna may need cover on Monday even if the removal succeeds. Planning for this gap is a business responsibility. The architecture makes it visible rather than hiding it under the label of automated provisioning.

On Tuesday, the new manager confirms that the invoice authority is still needed. The access specialist checks the approved scope and the risk assessment of the resulting permissions. It is important to consider the access Anna already holds, including permissions from other assignments. The target must provide suitable evidence that the conflicting purchasing authority is not effective. Only then can the approved grant proceed under the applicable policy. After the grant, verify what the employee can actually do and what she still cannot do.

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

A large organisation may process thousands of transfers, so we cannot ask the service desk to inspect every simple update manually. The automation should handle well-understood changes when the target identity, approval, effective time and current observations are available. The exception path is where a human makes a meaningful decision, such as resolving a conflicting assignment or deciding what containment is appropriate if a critical removal cannot be verified. That is how we keep the routine inexpensive without treating an uncertain security result as acceptable.

The next choice is between narrow permission removal and broad account restriction. Removing only the purchasing capability leaves Anna's unrelated reporting work available, but relies on reliable identification of every relevant path to the conflicting capability. Blocking the whole account may contain a severe unresolved risk more rapidly, but it also interrupts the new job and unrelated duties, and it does not replace the subsequent reconciliation. I would agree the containment thresholds with the security owner in advance and prefer the narrow, verified control when it is adequate.

The service also needs to be safe when a message arrives more than once. A stable operation key, including the transfer revision, target account and action, allows workers to identify repeated requests. But a key alone is not a guarantee that a remote target processed the request once. If the connector cannot establish the outcome, its state should be reconciled before it reissues a potentially consequential action. For a grant, recheck the current transfer and approvals immediately before sending it. For an overlapping change, serialize conflicting operations or use supported conditional updates where available; a separate later observation remains necessary.

## Corrections and the backward path
{: #undo}

Now imagine HR cancels the transfer on Tuesday. The old buying job is still needed. We should not simply play the original operations backward. Since Monday, the old approval may have been transferred to the deputy. The person may have received approval for a different invoice role, or the role grant may already have occurred. Those steps need to be understood in the current state.

The corrected HR decision becomes a new revision. Any unexecuted instructions from the original revision need to be superseded. We ask which employment assignment is now effective and which responsibilities are currently approved. If the invoice role has already been granted, it must be removed and the target state verified before restoring conflicting purchasing authority. The old manager confirms the renewed need, and the risk check applies to the resulting set of permissions. A successful removal from the first transfer does not automatically authorise the restoration.

This distinction is especially important when a person genuinely holds two assignments. Removing the permissions that follow one assignment should not remove an independent, approved permission for the other. But when two assignments produce a prohibited combination, the conflict cannot be ignored merely because both assignments are real. The appropriate control owner must decide whether a limited exception is allowed, with a defined scope, expiry and independent oversight. Our simple exercise will deliberately exclude such exceptions. In a real project the exception lifecycle is a separate requirement with its own verification.

## What would convince me the design works?

For this transfer, I would write the acceptance criteria as questions about real business powers rather than only workflow states. Before Monday, the new invoice authority is not effective. After the old assignment ends, the old purchase authority is absent or its removal is treated as an unresolved risk with agreed containment. If the removal cannot be verified, the conflicting grant is not sent. If a late old message arrives, it does not reactivate an outdated role. When both roles change as intended, the purchasing work still belongs to an authorised person and Anna can perform the new approved task.

A useful test distinguishes evidence from intention. We need a case where an access request says success, but a target permission is still present. We need an unavailable target, an observation too old for the current decision, an incorrect account, a cancelled transfer, and a second assignment whose unrelated access should remain. We need to test the actual configured risk rules, direct and inherited permissions, account correlation and real target reconciliation. The date and scope of observations matter as much as their values.

For the local exercise, I would model a much smaller release decision: one conflicting privilege is observed in the target, or it is not; the transfer revision is current, or it is not; the date, approval and risk check are satisfied, or they are not. This can be tested with a few records and Python before an integration team implements the full workflow. It cannot validate the real SAP account or the identity governance product.

If someone asks whether AI can help, I would start with a read-only exception summary. A language model could turn an authorised set of workflow records into a readable explanation for a service desk analyst: the expected role was not removed, the target result is unavailable, and the conflicting new role remains on hold. But the decision to grant or restore access must be based on the approved, current policy and target evidence. A generated explanation cannot authorise anything.

The memory cue is effective time, authority, observation and continuity. When is the responsibility meant to change? Who can approve it? What does the target show now? Who will complete the legitimate work while the access is being changed? Those four questions make an employee transfer a manageable architecture problem rather than an optimistic sequence of green integration messages.

## After listening: test the transfer before connecting a target
{: #verify-transfer-window}

Use integer minutes from Monday 09:00 in an agreed local business timezone. Zero is the transfer boundary and Tuesday 09:00 is minute 1440. Model the two conflicting privileges and an unrelated reporting privilege, the approved revision, a five-minute maximum observation age (an illustrative policy, not a product default) and the recorded removal-request time. Inspect the proposed next action; the code never executes it. Save as `transfer.py` and run `python3 transfer.py` (Python 3.10+).

```python
from dataclasses import dataclass, replace

BUY, INVOICE, READ = "purchase approval", "invoice processing", "read reports"
@dataclass(frozen=True)
class Plan:
    revision: int
    person: str
    account: str
    effective: int
    remove: str
    grant: str
    approved_at: int | None
    risk_ok: bool

@dataclass(frozen=True)
class Observation:
    account: str
    minute: int
    privileges: frozenset[str] | None
    revision: int

def next_action(plan, current_revision, now, observed, removal_requested_at):
    # Minutes are relative to Monday 09:00 in an agreed business timezone.
    if plan.revision != current_revision:
        return "superseded", None
    if now < plan.effective:
        return "scheduled", None
    if observed is None or observed.privileges is None:
        return "reconcile target", None
    if observed.account != plan.account or observed.revision != plan.revision:
        return "reconcile target", None
    if not 0 <= now - observed.minute <= 5:
        return "reconcile target", None
    # Never treat an old snapshot as confirmation of a requested removal.
    if removal_requested_at is not None and observed.minute < removal_requested_at:
        return "reconcile target", None
    if plan.remove in observed.privileges:
        if removal_requested_at is not None:
            return "removal unresolved", None
        return "request removal", (plan.revision, plan.account, "remove", plan.remove)
    if plan.approved_at is None or now < plan.approved_at:
        return "waiting for approval", None
    if not plan.risk_ok:
        return "risk review", None
    if plan.grant in observed.privileges:
        return "target matches selected policy", None
    return "request grant", (plan.revision, plan.account, "grant", plan.grant)

p = Plan(1, "Anna", "S4-A", 0, BUY, INVOICE, 1440, True)
old = Observation("S4-A", 0, frozenset({BUY, READ}), 1)
removed = Observation("S4-A", 4, frozenset({READ}), 1)
tue = replace(removed, minute=1440)
granted = replace(tue, minute=1441, privileges=frozenset({READ, INVOICE}))
count = 0
def expect(actual, expected):
    global count
    assert actual == expected, (actual, expected)
    count += 1

def run(plan=p, revision=1, now=1440, obs=tue, requested=1):
    return next_action(plan, revision, now, obs, requested)

expect(run(now=-1, obs=replace(old, minute=-1), requested=None), ("scheduled", None))
expect(run(now=0, obs=old, requested=None), ("request removal", (1,"S4-A","remove",BUY)))
expect(run(now=1, obs=old, requested=1), ("reconcile target", None))
expect(run(now=2, obs=replace(old,minute=2)), ("removal unresolved", None))
expect(run(now=4, obs=removed), ("waiting for approval", None))
expect(run(), ("request grant", (1,"S4-A","grant",INVOICE)))
expect(run(now=1441, obs=granted), ("target matches selected policy", None))
expect(run(obs=replace(tue, privileges=None)), ("reconcile target", None))
expect(run(obs=None), ("reconcile target", None))
expect(run(obs=replace(tue, account="S4-B")), ("reconcile target", None))
expect(run(obs=replace(tue, revision=0)), ("reconcile target", None))
expect(run(obs=replace(tue, minute=1434)), ("reconcile target", None))
expect(run(obs=replace(tue, minute=1441)), ("reconcile target", None))
expect(run(obs=replace(tue, minute=1435)), ("request grant", (1,"S4-A","grant",INVOICE)))
expect(run(obs=replace(tue, minute=1439), requested=1440), ("reconcile target", None))
expect(run(obs=replace(tue, privileges=frozenset({BUY, READ, INVOICE}))), ("removal unresolved", None))
expect(run(plan=replace(p, risk_ok=False)), ("risk review", None))
expect(run(plan=replace(p, approved_at=None)), ("waiting for approval", None))
expect(run(revision=2), ("superseded", None))
# Unrelated permission is not in the action.
expect(run(now=0, obs=old, requested=None)[1][-1], BUY)
# Cancellation is a new revision, not the inverse of a recorded operation.
correction=Plan(2,"Anna","S4-A",1500,INVOICE,BUY,1502,True)
current=Observation("S4-A",1500,frozenset({INVOICE,READ}),2)
cleared=Observation("S4-A",1502,frozenset({READ}),2)
expect(run(plan=correction,revision=2,now=1499,obs=current,requested=None), ("scheduled",None))
expect(run(plan=correction,revision=2,now=1500,obs=current,requested=None), ("request removal",(2,"S4-A","remove",INVOICE)))
expect(run(plan=correction,revision=2,now=1502,obs=replace(current,minute=1502),requested=1501), ("removal unresolved",None))
expect(run(plan=correction,revision=2,now=1502,obs=cleared,requested=1501), ("request grant",(2,"S4-A","grant",BUY)))
expect(run(plan=correction,revision=2,now=1502,obs=replace(cleared,revision=1),requested=1501), ("reconcile target",None))
expect(run(plan=correction,revision=2,now=1502,obs=cleared,requested=1501)[1][-1], BUY)
expect(run(plan=correction,revision=2,now=1502,obs=replace(cleared,privileges=frozenset({READ,BUY})),requested=1501), ("target matches selected policy",None))
print(f"{count} illustrative transfer checks passed")
```

Expected: 27 illustrative transfer checks passed. Monday's removal action targets only purchasing authority. Tuesday's separate approved grant requires a fresh observation after removal, for the matching target and current transfer. A missing, stale, future, wrong-account or wrong-revision observation cannot authorise progression. An unresolved removal, failed risk check or late approval blocks the grant. The correction first removes invoice authority before considering the restored purchasing responsibility. Eight deliberately faulty checker variants were rejected.

This model has no remote access, authentication, role inheritance, concurrency, connector retries, independent approval verification, transaction execution or actual permissions. It assumes trusted inputs and a deliberately simplified conflict rule with no role exceptions. Validate connector configuration, selected employment, current user correspondence, effective-time semantics, actual authorisation paths, parallel changes, reconciliation, continuity, escalation and audit retention in the real landscape. A returned action is a proposal, not a claim that it was successfully applied.

Further reading: [Microsoft Entra and SuccessFactors integration reference](https://learn.microsoft.com/entra/identity/app-provisioning/sap-successfactors-integration-reference), [SAP Access Control: access requests and risk analysis](https://help.sap.com/docs/SAP_ACCESS_CONTROL/5cae1bc9a72348389e91183714220e30/0f3ed59eefb04458bfe3ee3a042687fd.html), and [SAP Access Control: role addition and removal](https://help.sap.com/docs/SAP_ACCESS_CONTROL/5cae1bc9a72348389e91183714220e30/03e37e51655d5905e10000000a44538d.html).

## Update log

- 25 December 2026: Expanded the spoken study on effective time, removal evidence, continuity, conflict policy and cancellation as a separate decision; added 27 locally executed illustrative transfer checks.
