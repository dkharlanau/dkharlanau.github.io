---
layout: default
title: "SAP invoice approval: routing, identity and four-eyes control"
description: "Design scalable WBS-based invoice approval and preserve the true initiator across ERP integrations; compare standard workflow and extensions."
permalink: /labs/solution-architecture-bytes/approval-routing-and-identity/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-25
last_reviewed: 2026-12-11
review_method: "Agent review of indexed public requirements and SAP invoice-workflow documentation; proposed cross-system controls and pilot sizes remain untested."
search_intent: "SAP S/4HANA supplier invoice approval WBS workflow dynamic approver original initiator four eyes"
career_impact: mapped
career_skills: [lead-decision, integration-development, ai-security]
tags: [sap-s4hana, flexible-workflow, supplier-invoice, identity, segregation-of-duties]
hide_global_cta: true
structured_data:
  type: TechArticle
# ai-discovery-managed:start
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--approval-routing-and-identity.json"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "parent_context"
    title: "SAP and AI learning labs"
    url: "/labs/"
  - type: "same_domain"
    title: "From a goods movement to an FI posting"
    url: "/labs/enterprise-context/finance-logistics/"
  - type: "same_domain"
    title: "SAP logistics capabilities across the supply chain"
    url: "/labs/enterprise-context/logistics-capabilities/"
  - type: "same_domain"
    title: "Batch master data in SAP S/4HANA"
    url: "/labs/enterprise-context/master-data/batch-master/"
  - type: "same_domain"
    title: "Business Request Radar — enterprise architecture problems and options"
    url: "/labs/solution-architecture-bytes/business-requests/"
  - type: "same_domain"
    title: "SAP Equipment and Serial Numbers: When Is Equipment Required?"
    url: "/labs/enterprise-context/master-data/equipment/"
# ai-discovery-managed:end
---
# SAP invoice approval: routing, identity and four-eyes control
{: #who-should-approve-an-invoice-when-the-creator-is-a-technical-user}

**An approval is permission for a particular person to make a particular business decision.** It is not a green status attached to a document. When an invoice moves between applications, its submitter, its current content and the authority of the person approving it must remain clear. Otherwise, a technically successful integration can quietly remove the very control the workflow was supposed to provide.

Imagine a maintenance company that receives an invoice for work carried out at one of its sites. The supplier sends a document for ten thousand euros. Anna, a project engineer, submits it through a purchasing portal. The portal creates a supplier invoice in the ERP system through an integration service. In SAP, the creator shown on the invoice is the communication account used by that service.

The next step is approval. The company's policy says that the person responsible for the project must review the expense. If that person submitted the invoice, somebody else with the appropriate authority must review it instead. This is a form of separation of duties, sometimes called the four-eyes principle. We want another person to check a potentially important business action rather than allow one individual to request and approve it alone.

Now ask a very ordinary question. What happens if the project owner is Anna? If the workflow compares the project owner with the communication account in SAP, they look like two different users. It sends the invoice to Anna. The application may show that a valid workflow was completed. Yet Anna has effectively approved her own submission.

No one needed to break into a system. The problem was in the meaning of the information that crossed the interface.

## Three identities in one transaction

There are several people and systems involved in an approval. The integration service has a technical identity. It is allowed to connect to the ERP system and submit a particular type of message. The original submitter has a business identity. In our example, that is Anna. Finally, there is the actual person who makes the approval decision. We must record that person even if they are acting as a substitute for somebody else.

The first identity explains who or what transmitted the message. The second explains who initiated the business request. The third explains who took responsibility for the decision. Authentication tells us that a party really is the identity it claims to be, within the degree of trust provided by the authentication process. Authorization tells us what that party is allowed to do. A communication account can be authenticated and authorized to create an invoice without having permission to approve the invoice as a business employee.

I would therefore start at the boundary between the portal and ERP. When Anna logs in, the portal establishes who she is. When she submits the document, the portal records an authenticated reference to her business identity as part of the submission. The integration must preserve that reference through a trusted, supported contract. A service receiving the request can check its source, scope and integrity and map the reference to an employee identity recognized by the approval system.

Why not simply add a field named submitted by and let the portal fill in Anna's email address? The problem is that a text field by itself is a claim. An untrusted caller could put somebody else's address there. Even a well-intentioned administrator could change it to make a failed workflow continue. The identity information needs to come from an authorized source, and any correction needs a controlled procedure and an audit trail.

We should also be careful with aliases. Anna may have one user name in the portal and a different one in SAP. If she has access to a test or support account as well, comparing account strings may produce the wrong result. For a four-eyes control we care about the natural person, not merely whether two login names differ. This is why a trusted mapping to the same stable person reference matters.

The system does not need to carry Anna's password or save her access token until the invoice is paid. A token can expire while an invoice is waiting for approval. The application needs to keep reliable evidence of the identity established at submission time; the integration service should use its own limited credentials for transport. Those are separate responsibilities.

## Where does approval belong?

Before selecting a workflow product, I would clarify which business action needs permission. An invoice can be entered or parked for further processing. It can then be posted, which creates an accounting effect. An invoice that has already been posted can also be blocked for payment. Releasing that block is different from approving the original accounting posting. A company may require more than one of these controls, but we cannot treat them as interchangeable.

Suppose the finance team is concerned about recognizing an expense that has not been approved. If we allow the invoice to be posted and only place a payment block on it, we may have protected the payment but failed to protect the accounting action they were concerned about. Conversely, if the actual risk is paying an invoice with unresolved differences, a review at creation time might not be enough. Matching and other controls may produce new information afterward.

SAP documents separate flexible workflow scenarios for supplier invoices parked as complete and for blocked invoices. Flexible Workflow is the mechanism through which you configure workflow conditions, steps and recipients, rather than implement every process from scratch. An approver can receive an assigned work item in My Inbox. We should establish which scenario is relevant to the business action, and then check what the standard workflow can do in the specific SAP edition and release.

I would try to keep the approval close to the system that owns the invoice and its relevant state. That makes it easier to explain which document version was approved and to enforce the result before the financial action occurs. Sometimes a portal already owns the necessary approval and has a well-controlled integration into ERP. Sometimes we need a workflow across several systems. Either option may work, but only if we can show that an uncontrolled route through the ERP interface or user interface cannot bypass the required authorization.

A green approval in a portal and an invoice number in SAP do not, by themselves, establish that connection. We need to know exactly which action the approval permits and how the system that executes the action verifies that permission.

## One workflow, many responsibilities

Now consider the same maintenance company after it expands. It has a hundred projects and a thousand individual work packages. In SAP Project System, a work breakdown structure, or WBS, represents the hierarchy of project work. A WBS element can be used as an accounting assignment, so the invoice can be associated with the work that should bear the cost.

Imagine we create a separate workflow for each WBS element. Each workflow has a project reviewer and a financial approver. That will work for a small demonstration. But what happens when a project manager leaves? How many definitions have to change, and how can we prove we have updated the correct ones?

I would prefer to model the stages once. The first step represents a review of the project cost. The second step represents an independent financial decision. The identities of the people who can perform these steps are not hard-coded into the process diagram. Instead, the system resolves them from governed responsibility data and the conditions of the invoice.

For example, a project manager named David may be responsible for work package 12, while another manager is responsible for work package 13. The same process selects the appropriate project reviewer based on the accounting assignment. For finance, the amount and company code may determine which authorization is required. The process structure and the responsibility assignments each have their own lifecycle.

There is an important difference between finding a responsible person and confirming that person has authority. A person may be listed as the WBS owner but lack the required approval role for the company code. Equally, a person may have a broad role in the system but not be the person responsible for this project. The business rules must define how these conditions fit together.

An invoice can also cover more than one project. Perhaps six thousand euros belong to work package 12 and four thousand to work package 13. Should both project reviewers approve, or does the company use another authorized aggregation rule? That is a financial-control question. We should agree on the answer instead of silently taking the first accounting assignment returned by an API. If the business requires approvals from both owners, the workflow must know when both have actually been obtained.

SAP's configuration documentation explains standard accounting-object responsibility mechanisms and a released extension called Determination of Workflow Agents for Supplier Invoice. A business add-in, or BAdI, is a supported extension point where specific logic can be introduced. I would check the standard recipients and responsibility assignments first. If they cannot express the agreed rule, I would examine the extension interface and available data in the target system. The existence of an extension does not prove that an original submitter field from a particular purchasing portal is available to it. We must verify that interface rather than assume it.

## A task is not a permanent grant

Let's return to Anna's ten-thousand-euro invoice. Imagine that it is now assigned to David, who has authority over this project. He goes on leave before opening the work item. Anna has been appointed as his substitute. The substitution may be legitimate for ordinary work, but it cannot automatically make Anna independent of her own submission.

The same issue occurs when a person changes roles while a task is waiting. Perhaps David has been transferred to another department and has lost his authority over this WBS element. If we only checked on Monday, when the task was created, we may permit him to approve it on Wednesday even though he no longer has the relevant responsibility.

I would separate routing from decision enforcement. Routing selects an appropriate recipient and creates a task. When someone actually approves, the application checks that the authenticated person is still an eligible actor under the relevant policy, has authority for this organization and amount, and is not prohibited from acting because of their role in the original submission. A substitute needs an effective delegation for this kind of decision, not just a link to somebody else's inbox.

The task also needs to identify the version of the invoice it represents. Suppose David reviewed an invoice for ten thousand euros on Monday. On Tuesday somebody corrects its amount to twelve thousand euros. If we allow the old task to release the new invoice, his decision has been applied to something he did not review. Our business owner should define material changes. An amount, a currency, a supplier or an accounting assignment may be significant enough to require renewed approval. The safe default in this specific design is to create a new approval scope for material changes and prevent the old task from authorizing it.

Think of the decision as a signed statement about a precise business object, rather than a stamp that can be moved to another object. We need a reference to the invoice, its approved revision, the task and the person who acted, together with evidence of the relevant policy and responsibility rules. A real workflow can preserve these records without exposing sensitive invoice details in every log.

What if the reviewer clicks the approval button, the network drops and the application retries? We cannot assume the first action failed just because no response arrived. An authorized decision needs a stable identity so that a replay can be recognized. If the decision with that identity has already been stored, an identical retry should not create another approval. A different action reusing the same identity should be investigated or rejected. The final posting or release needs its own durable enforcement and recovery mechanism; recording an approval is not proof that a payment block was removed.

## How I would test the design

I would begin with a small local decision table rather than build a custom workflow platform immediately. Create one invoice, one initiator, an assigned project reviewer and an authorized substitute. Model the amount, company code, project and revision as part of the scope. Then test the normal approval and change one fact at a time.

For example, ask the authorized reviewer to approve as a substitute for the project owner. Now revoke that delegation before the action is taken. The second action should not pass merely because the task exists. Use the same person as both submitter and substitute. Change the invoice amount after assignment. Present an old decision for a new revision. Give a user authority over the wrong company code. These cases reveal whether the system is checking the actual decision or only checking that somebody has a valid login.

For a real implementation I would use the permitted ERP sandbox to test both manual and integrated submission. Compare the recorded technical account and the authenticated business submitter. Inspect the work item, routing decision, actual approver and authorization at the moment of approval. Exercise all supported posting or release routes and demonstrate that an old or unauthorized decision is not enough. Finally, interrupt one approval or downstream handover and verify that recovery preserves the business result without duplicate decisions or duplicate accounting effects.

A normal workflow engine, authoritative identity data, an auditable policy and the ERP authorization model are the core of this solution. An AI assistant might summarize supporting documents for a reviewer or explain why a routing rule was selected. It should not be treated as the authority that grants financial permission. The rules need to produce a decision we can verify even if the assistant is unavailable.

My memory cue is person, purpose and version. Who actually submitted the invoice and who is making the decision? What business action are they permitted to perform? Which version of the document have they reviewed? If I can answer those three questions and explain how the execution path enforces the result, I have a far stronger design than a workflow that merely sends an approval request to the right inbox.

## After listening: approval design and implementation reference

A supplier invoice reaches S/4HANA. Its creator is the communication account. The approval rule says that the cost-center owner must not approve an invoice they submitted. The integration works, but a key piece of business context has disappeared.

In another organization, every project has different people responsible for invoice approval. Creating one workflow per WBS element looks like a solution until there are a thousand of them.

These problems have something in common: they are not primarily about drawing a workflow. They are about deciding who has authority to approve a specific business transaction and preserving the information needed for that decision.

## Who should approve an invoice when the creator is a technical user?

I would ask for two audit trails. The first should show who submitted this invoice. The second should show how the approver was selected at the time of the decision. A current list of WBS owners cannot reconstruct either one.

Try a role change between those two events. Anna submits on Monday. On Tuesday she becomes the substitute for the original approver. On Wednesday the workflow resolves the substitute. Even if every assignment is valid, the same person is on both sides. Under a four-eyes policy, I would require a different eligible approver or a controlled exception. Save the original actor, the resolved actor and the version of the routing rule.

## Two reported requirements

1. [SAP Community, 27 November 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/ariba-invoicing-real-submitter-lost-in-s-4hana-comm-user-4-eyes-approval/qaq-p/14530818): a non-PO invoice from Ariba Invoicing must go to the cost-center owner, or to that person's manager if the owner also submitted it. The author reports that the technical user replaces the original submitter in ERP and that their existing agent logic works for locally created invoices.
2. [SAP Community, 7 October 2026](https://community.sap.com/t5/enterprise-resource-planning-q-a/supplier-invoices-approval-wf-matrix/qaq-p/14498379): a Public Edition blocked-invoice scenario requires two levels of project approval for approximately 100 projects and 1,000 WBS elements. The author wants to avoid maintaining individual workflows at that scale.

I inspected the indexed public question text; direct opening was unavailable. The requests are separate, not a single customer project. I have not verified their current configurations, attached matrices or final solutions. The examples below are independent design studies.

## Start with the control objective

Ask what action is being approved: creating a parked invoice, posting it, or releasing a posted invoice blocked for payment. These are not interchangeable. A design that controls payment does not necessarily prevent an accounting posting.

The policy needs a named owner, usually finance or internal control. Define who is the business submitter, what constitutes independent approval, what happens when multiple cost centers or WBS elements are assigned, and which delegation rules are allowed. Document whether the business requires two distinct approvers in addition to the submitter.

Never assume that the person logged as the technical creator is the natural person who initiated a transaction in another application.

## Standard-first SAP checks

SAP documents Flexible Workflow for Supplier Invoices in Public Edition, including separate parked-as-complete and blocked-invoice scenarios. Its configuration guide describes:

- recipients based on responsible persons for accounting objects, including cost centers and WBS elements;
- maintaining responsibility assignments, including project managers for WBS elements and manager/worker relationships for applicable recipient rules;
- a released custom-logic option named Determination of Workflow Agents for Supplier Invoice (MRM_WORKFLOW_AGENTS);
- workflow-step authorization checks, configuration of start and step conditions, and workflow administration.

This is evidence that standard recipient mechanisms and an agent extension exist. It is not evidence that the exact Ariba connector passes an original submitter field, that the BAdI can access a particular custom field in the target release, or that every accounting assignment and fallback rule will behave as required.

Test the correct workflow scenario and available accounting-object recipients before implementing a custom matrix. Inspect the BAdI interface and released views in the actual tenant; do not design against unreleased tables or assumed extension fields.

## Three architecture options

| Option | Advantage | Limitation | When to choose |
|---|---|---|---|
| Standard workflow in system of origin or ERP | Smallest number of policy engines; reuse product audit and lifecycle | Exact identity propagation or escalation may not be supported | When the full control and all posting/payment paths can be demonstrated |
| ERP workflow with supported agent-determination extension | Keeps the approval near the invoice and uses business responsibility data | Requires a trusted originator contract, extension maintenance and negative tests | When standard recipients exist but the decision rule does not fit |
| Cross-system orchestration, such as SAP Build Process Automation or approved BPM platform | Can coordinate multiple systems, external evidence and independent workflow lifecycle | More identity, state synchronization and operational complexity; ERP bypass risk | When the control genuinely spans several systems and ERP execution can be gated |

An external workflow is not a security control unless the business transaction cannot bypass it. An approval in a portal must be connected to the actual authorized ERP posting or release path.

## Design A: separate transport identity from business identity

```text
Origin application
  authenticated business submitter
          |
          | approved invoice integration contract
          | source invoice ID + trusted originator reference
          v
Integration service
  communication identity authenticates the transport
  validate source, scope, reference and mapping
          |
          v
ERP invoice and workflow
  resolve originator -> cost-center owner -> manager if required
  enforce independent approval + business authorization
          |
          v
Posting or release at the correct control point
  record approval evidence and invoice version
```

Two identifiers need separate meaning: the service identity authorized to transmit the invoice and the human identity relevant to the business policy. Forwarding an arbitrary username in a custom field does not establish trust. Use a supported source field or approved extension and trusted mapping from source identity to workforce identity. Restrict who can set or change the identity reference; keep an audit link to the original transaction.

If the standard integration cannot carry the required reference and an approved extension cannot make it available to workflow logic, consider enforcing the control in the origin or a separate approved workflow with an ERP gate. Do not invent an Ariba payload or BAdI input.

For asynchronous processing, a user token may expire. Preserve authenticated business context with appropriate integrity and audit controls; do not store long-lived user credentials to impersonate the submitter.

Illustrative policy for the reported single-cost-center case:

| Input | Proposed outcome |
|---|---|
| Submitter A, cost-center owner B | Route to B, after authorization checks |
| Submitter A, owner A, manager C | Route to C if eligible and independent |
| Missing or untrusted originator | Controlled exception; do not auto-approve |
| Manager missing, inactive, or same person | Controlled exception and approved fallback |
| Multiple cost-center owners | Apply an explicitly agreed aggregation policy; do not pick the first item silently |

## Design B: keep workflow structure stable and responsibilities variable

If a thousand WBS elements share the same two-stage approval process, model the stages once. Responsibility assignments are data that can change, not a reason to copy workflow definitions.

Example policy for discussion, not the unpublished customer matrix:

- Level 1: responsible project reviewer, determined from the accounting assignment and an approved responsibility source.
- Level 2: independent financial approver, determined by company code, amount and policy.
- Exception: missing mapping, inconsistent assignments, prohibited self-approval or no eligible recipient.

A standard WBS recipient role may be sufficient for level 1. A released agent rule can handle additional logic if the standard cannot. Store responsibilities in a supported master-data or governed configuration object, not in a hard-coded list of a thousand IDs. Use an external policy service only if the lifecycle and consumers genuinely require it and the integration contract supports it.

For split account assignments, decide whether all responsible parties, one authorized representative, or a threshold-based subset must approve. Record the effective policy version and invoice version. A material change after approval must trigger the agreed re-evaluation policy; a previously approved amount cannot silently authorize a different transaction.

## Risks and required tests

| Risk | Test |
|---|---|
| Integration user treated as business requester | Submit the same business case manually and through the real interface; compare the approval result and audit trail |
| Spoofed originator field | Send invalid identity reference or unauthorized modification; verify rejection |
| Self-approval via delegation | Submit and delegate to the same person; verify an independent reviewer or exception |
| Missing WBS responsibility | Remove a synthetic assignment; verify visible error/fallback rather than auto-release |
| Multiple WBS elements | Test two distinct project owners under the agreed multi-assignment policy |
| Changes after approval | Change amount or accounting assignment; verify reapproval or controlled rejection according to policy |
| Bypass via direct ERP API or UI | Verify restricted posting/release paths and segregation of duties |
| Worker or workflow restart | Verify no duplicate approval or untracked release; monitor failed work items |

The policy can be exercised locally with a simple decision table, but the actual invoice workflow, field propagation, authorization and accounting effects require a permitted ERP sandbox and the relevant Ariba integration. Do not claim compliance from a successful simulation.

## Pilot size
{: #illustrative-delivery-plan}

I would start with one invoice scenario, a single company-code family and existing test data.

| Route | Size | Evidence I would ask for |
|---|---|---|
| Existing workflow and responsibility rules | M | Show the original submitter, a different approver and a rejected self-approval under substitution. |
| External submission with a released SAP extension | L | Trace the submitter across the interface. Reject a missing identity and replay an interrupted approval without changing the actor. |

If a new workflow platform or a responsibility-data cleanup is necessary, scope that separately before selecting a route.

## The reusable lesson

When a customer asks for a new workflow, I first separate the process states from the variable routing policy. When a system boundary is involved, I separate the technical sender from the human actor. This helps me avoid two common forms of complexity: copying workflows per master-data object and implementing approval rules against the wrong identity.

The same thinking applies to discount approvals, credit release, procurement requisitions and sensitive master-data changes. A useful skill is to design and defend an approval policy that remains effective when the transaction comes through a different channel.

## Sources

- [SAP Community: Ariba Invoicing and four-eyes approval](https://community.sap.com/t5/enterprise-resource-planning-q-a/ariba-invoicing-real-submitter-lost-in-s-4hana-comm-user-4-eyes-approval/qaq-p/14530818)
- [SAP Community: supplier invoice approval matrix](https://community.sap.com/t5/enterprise-resource-planning-q-a/supplier-invoices-approval-wf-matrix/qaq-p/14498379)
- [SAP Help: How to Configure the Flexible Workflow for Supplier Invoices](https://help.sap.com/docs/PRODUCT_ID/0e602d466b99490187fcbb30d1dc897c/ff92035b3da94a14a3d2d0faffad564c.html)

Reviewed 11 December 2026. The design is conceptual; exact extension, integration and workflow behavior in the target release remains to be verified.

[Business Request Radar](/labs/solution-architecture-bytes/business-requests/) · [Pattern catalog](/labs/solution-architecture-bytes/patterns/) · [Task catalog](/labs/solution-architecture-bytes/tasks/)

## Practice: verify the actual decision, not just the assigned recipient

Use Python 3.10 or newer with no external packages. Save the code below as `approval.py` and run `python3 approval.py`. The inputs are prepared, already authenticated person references, exact invoice/task scope, current responsibility and delegation records, and earlier decisions. Monetary amounts are integer euro cents in the example, and times are illustrative integer ticks with an exclusive expiry boundary. The policy requires the current reviewer to have the right company, project, currency, action, stage and amount authority, independent of the original submitter and any earlier required approvers. A substitute also needs current delegation for that task. Prior approvals must themselves have been verified and bound to the same invoice revision; the exercise receives their stable person IDs as trusted inputs.

~~~python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Scope:
    invoice: str
    revision: int
    company: str
    project: str
    supplier: str
    amount_cents: int
    currency: str
    action: str

@dataclass(frozen=True)
class Task:
    key: str
    scope: Scope
    submitter: str
    assigned: str
    policy: str
    stage: str
    prior_people: tuple[str, ...] = ()

@dataclass(frozen=True)
class Grant:
    person: str
    company: str
    project: str
    currency: str
    action: str
    stage: str
    limit_cents: int
    starts: int
    ends: int
    active: bool

@dataclass(frozen=True)
class Delegation:
    owner: str
    substitute: str
    task: str
    starts: int
    ends: int
    active: bool

@dataclass(frozen=True)
class Request:
    decision: str
    task: str
    scope: Scope
    person: str
    action: str

# All person IDs are stable identities from an already authenticated and
# validated mapping; request fields do not establish that mapping themselves.
def evaluate(task, request, current_scope, current_policy, actor, submitter,
             now, grants, delegation=None, recorded=(),):
    if actor is None or submitter is None or task.submitter != submitter:
        return "identity unresolved"
    if request.person != actor:
        return "identity unresolved"
    # Recorded decisions only acknowledge exact retries, never authorize
    # a new execution. No state mutation or ERP call is made here.
    same_key = [r for r in recorded if r.decision == request.decision]
    if same_key:
        return "already recorded" if len(same_key) == 1 and same_key[0] == request else "decision conflict"
    if task.key != request.task or task.scope != request.scope or task.scope != current_scope:
        return "scope changed"
    if task.policy != current_policy:
        return "policy changed"
    if request.action != task.scope.action:
        return "wrong action"
    if actor == submitter or actor in task.prior_people:
        return "not independent"
    if actor != task.assigned:
        if not (delegation and delegation.active and delegation.owner == task.assigned
                and delegation.substitute == actor and delegation.task == task.key
                and delegation.starts <= now < delegation.ends):
            return "not assigned"
    if not any(g.person == actor and g.active and g.starts <= now < g.ends
               and (g.company, g.project, g.currency, g.action, g.stage) ==
               (current_scope.company, current_scope.project, current_scope.currency,
                current_scope.action, task.stage)
               and 0 < current_scope.amount_cents <= g.limit_cents for g in grants):
        return "no current authority"
    if any(r.task == task.key for r in recorded):
        return "task already decided"
    return "eligible to record"

scope = Scope("INV-17", 1, "C1", "W12", "S-7", 1_000_000, "EUR", "release")
task = Task("T1", scope, "A", "D", "v3", "project")
grant = Grant("D", "C1", "W12", "EUR", "release", "project", 1_000_000, 1, 10, True)
request = Request("R1", "T1", scope, "D", "release")
delegation = Delegation("D", "B", "T1", 2, 8, True)
substitute = replace(request, person="B")
sub_grant = replace(grant, person="B")
base = dict(task=task, request=request, current_scope=scope, current_policy="v3",
            actor="D", submitter="A", now=3, grants=(grant,))
cases = []
def case(expected, **changes):
    cases.append((dict(base, **changes), expected))

case("eligible to record")
case("eligible to record", actor="B", request=substitute, grants=(sub_grant,), delegation=delegation)
case("identity unresolved", actor=None)
case("identity unresolved", submitter=None)
case("identity unresolved", submitter="OTHER")
case("identity unresolved", request=replace(request, person="B"))
case("scope changed", request=replace(request, task="T2"))
for field, value in (("revision",2), ("amount_cents",1_200_000), ("supplier","S-8"),
                     ("project","W13"), ("company","C2"), ("currency","USD"),
                     ("action","post"), ("invoice","INV-18")):
    case("scope changed", current_scope=replace(scope, **{field:value}))
case("scope changed", request=replace(request, scope=replace(scope, revision=2)))
case("policy changed", current_policy="v4")
case("wrong action", request=replace(request, action="post"))
case("not independent", task=replace(task, assigned="A"), actor="A",
     request=replace(request, person="A"), grants=(replace(grant, person="A"),))
case("not independent", task=replace(task, prior_people=("D",)))
case("not independent", actor="A", request=replace(request, person="A"),
     grants=(replace(grant, person="A"),), delegation=replace(delegation, substitute="A"))
case("not assigned", actor="B", request=substitute, grants=(sub_grant,))
for d in (replace(delegation, active=False), replace(delegation, ends=3),
          replace(delegation, starts=4), replace(delegation, task="T2"),
          replace(delegation, owner="X")):
    case("not assigned", actor="B", request=substitute, grants=(sub_grant,), delegation=d)
case("no current authority", grants=())
for g in (replace(grant, active=False), replace(grant, ends=3),
          replace(grant, starts=4), replace(grant, limit_cents=999_999),
          replace(grant, company="C2"), replace(grant, project="W13"),
          replace(grant, currency="USD"), replace(grant, action="post"),
          replace(grant, stage="finance")):
    case("no current authority", grants=(g,))
case("no current authority", actor="B", request=substitute, delegation=delegation, grants=(grant,))
case("already recorded", recorded=(request,))
case("already recorded", recorded=(request,), grants=(), current_scope=replace(scope, revision=2))
case("decision conflict", recorded=(replace(request, action="post"),))
case("decision conflict", recorded=(request, request))
case("task already decided", recorded=(replace(request, decision="OLD"),))

def check(fn=evaluate):
    for args, expected in cases:
        actual = fn(**args)
        assert actual == expected, (args, expected, actual)
    return len(cases)

if __name__ == "__main__":
    print(f"{check()} checks passed")
~~~

Expected result: `43 checks passed`. The exact same invoice is eligible while David's grant is valid, and a substitute is eligible only while both the grant and the delegation are valid. Changed invoice scope, outdated policy, wrong organization, self-approval and expired responsibility all block a new decision. Eleven deliberately faulty shortcuts are rejected by the local check set. An identical already-recorded request is acknowledged as historical, even if the invoice has since changed: that status does not grant release or authorize any new effect. Conflicting reuse of a decision ID or a second decision on a closed task is rejected.

This is a pure decision function using prepared inputs, not an identity provider, SAP extension, workflow engine or execution lock. In an actual system, obtain and validate the current invoice, task, authentication, identity mapping, policy, delegation and authorization using supported mechanisms; prevent concurrent changes between validation and the durable decision write, enforce uniqueness and bind any downstream release to the exact approved version. Verify the final accounting or payment outcome independently. None of those real-system controls was executed by this example.

**Additional reading.** SAP documents [Flexible Workflow for Supplier Invoices in Public Edition](https://help.sap.com/docs/SAP_S4HANA_CLOUD/0e602d466b99490187fcbb30d1dc897c/73fe476d42454f5a95b1ee0ae7498d5e.html), [invoice-processing extension points](https://help.sap.com/docs/PRODUCT_ID/0e602d466b99490187fcbb30d1dc897c/5a27c5f57c3f4dffa6881ca587b22571.html) and the [separate release of blocked invoices](https://help.sap.com/docs/SAP_S4HANA_CLOUD/0e602d466b99490187fcbb30d1dc897c/ea000f40b88b4ff6b75e630aa2cf0e39.html). NIST's [SP 800-53 control catalog viewer](https://pages.nist.gov/oscal-tools/demos/csx/baseline-reviewer/) includes AC-5, Separation of Duties. These sources support the design context, not a claim that the proposed controls are already configured or compliant.

## Update log

- 25 December 2026: expanded the spoken explanation of trusted identity, approval scope, dynamic responsibility, substitution, revocation and version-bound recovery. Added a local 43-check decision exercise with 11 rejected incorrect variants; verified SAP documentation. Original source review, technical design, diagrams and acceptance criteria retained. No ERP, real identity provider, workflow or accounting action tested.
