---
layout: course-lesson
title: "Your AI Agent Used a Token. Who Actually Did the Work?"
description: "Agent identity and delegated access explained through a synthetic SAP integration incident: requester, runtime identity, authorization and audit."
permalink: /labs/ai-ready/video-lessons/agent-identity-delegation/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review authentication versus delegated business intent, scoped read and write boundary and audit contract; SAP mechanisms remain landscape-dependent. Original talk and transcript were not independently rechecked in this pass; no live SAP or vendor experiment claimed."
search_intent: "AI agent identity delegation and SAP authorization architecture"
last_modified_at: 2026-12-24
hide_global_cta: true
tags: [ai, authorization, oauth, identity, integration, sap, video-learning]
career_impact: mapped
career_skills: [ai-security, integration-ownership, ai-agents-mcp]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--agent-identity-delegation.json"
entity_mentions:
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
  - type: "same_domain"
    title: "AI Engineering Skills to Practise and Retest"
    url: "/labs/ai-ready/video-lessons/ai-engineering-skills-refresh/"
  - type: "same_domain"
    title: "Give Your On-Call an AI Teammate, Not a Production Password"
    url: "/labs/ai-ready/video-lessons/ai-oncall-sap-ams/"
# ai-discovery-managed:end
---
# Your AI Agent Used a Token. Who Actually Did the Work?

A delivery shows the customer's old address. The current customer master record has a new one. The employee looking at that delivery asks an AI assistant to explain why the two addresses are different.

The assistant can read both records. It also has a tool for updating deliveries. Should it go ahead and correct the address?

This little decision is where I'd like to begin today's episode. It brings together three things that look almost identical on an architecture diagram: the person who needs help, the application processing their request, and the service that can actually make a change. Give them all the same identity and you make it very difficult to explain what your agent did.

This is where identity, delegation and approval matter, even when the language model gives excellent answers.

## A useful suggestion can still be the wrong action

Let's give our employee a name. Maya is looking at a delivery due to leave tomorrow. She notices that the street in the delivery doesn't match the one in the customer record.

There may be a perfectly reasonable explanation. Depending on the business process, a delivery may retain a shipping address that was valid when somebody created it. Perhaps the customer intentionally gave a different address for that particular shipment.

Maya's first question is why the records differ. She has not asked to change them.

Suppose our assistant sees the most recent customer record and updates the delivery anyway. The request reaches the integration service successfully. The service accepts it because the application presented a valid access token.

An access token is a credential the receiving service can validate to establish a caller's authority as represented by that credential. Depending on the system, it may represent a particular user, a service, or a delegated set of permissions. A token does not automatically tell us that Maya wanted to change this delivery.

Think about what happens the next morning. A colleague asks who changed the destination of the shipment. The technical log says that the integration account sent the update. That's true, but it doesn't answer the colleague's question.

Who requested the change? What exactly did they ask for? And who was permitted to approve it? Those questions matter for every system which can affect business records.

## Read, propose, then authorize

Let's design the same assistant again, beginning with the first screen.

Maya signs in. The application knows her identity through the authenticated session, not because she typed her name into the chat. She asks for an explanation of the address discrepancy. The language model interprets the question and can propose a read operation.

The application now has two pieces of information: the identity of the requester and the proposed operation. Before the operation runs, it needs to check whether that requester can see this particular delivery.

Suppose an employee from another region can use the same application but is not allowed to view Maya's warehouse records. We may have a shared integration service whose own technical account can access several warehouses. In that case the technical account's broad access tells us very little about what this individual employee can see.

This is where delegation becomes useful. One service acts on behalf of another party, under a restricted grant of authority. In a system that supports delegated credentials, the identity and relevant scope can travel in a form the receiving service can verify. In another design, a trusted gateway checks the requester and the target, then uses a narrowly scoped service credential to reach the destination.

I'd choose between those designs based on what the systems actually support. In both cases we have to enforce the record-level access rule somewhere trustworthy. The model cannot create somebody's identity by writing a name into a tool request. It must get that context from the application.

There is a temptation here to provide the model with a long list of instructions about what it may and may not do. Those instructions are useful. They guide its proposals. But if the application accepts an unauthorized tool request anyway, the real boundary is missing. A prompt can ask for good behavior; the service must enforce permissions.

For this first release, I might give the assistant only a read capability. It can inspect the two address records and explain the possible reasons for their difference. If we establish that a change is really needed, the assistant can prepare a proposal for the person responsible for the delivery. We may already have an operations screen for corrections and approvals, in which case we can use that screen instead of developing another write interface.

Suppose the business later decides to automate approved corrections. Before requesting approval, the application saves the proposed operation, the delivery it would affect, the intended destination, and the actual address version to be applied. The supervisor reviews that proposal. Notice that we are now reviewing something far more precise than a sentence saying, "Please authorize the address update."

## What the record should let you explain

Here's a case for you to think about. The supervisor approves version two of the address. While the proposal is waiting, another employee fixes the postcode in the customer record. We now have version three.

It would be easy to fetch the latest customer data just before dispatch and submit it. Normally, fetching fresh information is a good thing. But the detail that matters here is that the approved proposal referred to version two. Nobody reviewed version three yet.

If the operation changes, I would hold it and explain the difference to the owner. Where the receiving API supports an expected target version, I would use that as well. The destination can then reject a write if someone has already modified the record.

Another point is that an approval may expire or the approver's role may change while the job is waiting. Whether we need to recheck the approver at dispatch depends on the policy, but we must make that decision deliberately. The existence of an approval record does not tell us that it remains valid forever.

Let's imagine that the job finally reaches the approved state. A worker can take the proposal, compare it with the action it is about to submit, and call the integration service with an appropriate credential. The worker really executes the request. The approver permits the specific action. Maya originally requested the investigation. They have separate responsibilities, even if one person performs more than one of them in a particular process.

What should we record so that a colleague can understand the history? I'd want to know the original requester, the service that acted, the target, the operation, the approval it depended on and the result observed at the boundary. If the gate stops the request, the record should show that we refused it before dispatch. That's different from making the call and receiving an error.

We don't need to copy confidential street addresses or access tokens into a general log. Use protected references and keep access to detailed evidence appropriate for the investigation.

In the practice that accompanies this episode, try looking at the system from the point of view of the receiving adapter. We can send it a proposal with the right delivery and approval. Then we can change one detail. Use a caller who shouldn't see the delivery, remove the approval, or change the address version after approval. In the refused cases, the write adapter should not be invoked.

That last check is more useful than looking at the assistant's words. An assistant might say it blocked an action after the application already sent the update. We want the policy to prevent the actual call, not merely make the response sound correct. And we should also check the allowed case, so we know we didn't simply build a system that refuses everything.

The first thing I would take to a design review after this lesson is a very small drawing. Put the requester on the left, the executing service on the right and the approval between them. Show which component knows and verifies each of those details. If the only label on the diagram is a service account, we still have some design work to do.

Think back to Maya and the old shipping address. Her assistant can be extremely helpful without updating a single address. Once we add the power to make a change, we owe her a clear explanation of whose decision the change represents.

Before the application ever makes a change, its design should already let us answer the question Maya's colleague will ask tomorrow: whose decision was this?

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A colleague approves emailing invoice version two. Before dispatch, the invoice changes to version three. Explain why a valid service credential isn't enough and what the dispatcher should record.

<details>
<summary>What to listen for in your answer</summary>
<p>The credential identifies the caller; the approval limits the action to a specific version and recipient. Block the mismatched send, keep the original approval record, and ask for approval of version three. Check that the mail service recorded no send.</p>
</details>

**Source:** [Kamil Potrec (Keycard), “Who Is Making This Request? Agent Auth 101” — AI Engineer, 28 October 2026](https://www.youtube.com/watch?v=58ulJViGFgU) (18 min). [Searchable transcript](https://ainotes.us/summary/who-is-making-this-request-agent-auth-101-kamil-potrec-keycard).

## Four identities are not one

<figure>
<img src="/assets/img/articles/ai-agent-delegated-identity.svg" alt="An identified human requests work from a separately identified AI agent; a policy gate checks the purpose and delegation before an authorized SAP adapter reads data; an evidence record captures who asked, who acted, policy decision, tool and result." width="1200" height="450" loading="lazy" decoding="async">
<figcaption>A model's decision is not an authorization decision. Put the permission check outside its prompt and retain the delegation chain.</figcaption>
</figure>

| Question | Who should answer it? | Why it matters |
| --- | --- | --- |
| Who requested the task? | Human identity / authenticated client | Establish the business requester. |
| Which agent performed it? | Runtime or workload identity | Distinguish software actors from people. |
| May this agent act for this user on this task? | Delegation policy / approval service | Prevent accidental privilege aggregation. |
| What reached SAP? | Authorized integration adapter and SAP audit evidence | Connect authorization to the real transaction. |

A technical SAP account, a human user, and an AI execution are **not interchangeable**. A single shared service user may be needed in some integration landscapes, but it makes the external audit trail, principal mapping, and operation scope more important—not less.

## The credential trap

Common shortcuts described in the talk include personal access tokens, static keys inside agent configurations, and middleware accounts with far broader access than any individual request needs.

The risks compound: a single agent can accumulate access across tools; static credentials may remain valid long after a task; and logs may show the API principal without the actual initiating actor.

The architecture alternative is to give the agent its own runtime identity and issue **short-lived, scoped access** only for an approved request. OAuth and workload identity federation can support this pattern where the systems and identity provider permit it. They do not automatically configure SAP authorization, ABAP roles, or a specific S/4HANA API.

<h2 id="synthetic-sap-scenario-resend-an-outbound-message">SAP example: resend an outbound message</h2>

Request: *“Check why customer data is missing in the target system.”*

The agent finds a failed replication message and proposes a resend. Three outcomes must be separated:

- **Read:** inspect the source and target evidence under an explicitly allowed scope.
- **Propose:** present the specific object/message, reason and expected effect.
- **Execute:** a separate operation verifies requester authority, agent identity, approved message ID, relevant system permission, and retry safety before calling an authorized interface.

A human approval may be mandatory even if the agent is technically able to call the adapter. Then check the target result. A message accepted for transport doesn’t tell you whether the receiving system has applied the reviewed version.

### An audit record worth keeping

~~~json
{
  "request_id": "SYN-REPL-018",
  "requester": "training-user",
  "agent_id": "mdg-diagnostics-readonly",
  "purpose": "diagnose_replication",
  "operation": "read_message_status",
  "scope": "synthetic-record-018",
  "policy_result": "allow",
  "approval_id": null,
  "outcome": "observation_recorded"
}
~~~

This is a conceptual audit schema. In a real system, avoid storing reusable access tokens or unrestricted payloads in audit events. Link to source-specific evidence with retention and access rules.

### Would you still honour the approval?

Suppose the owner approved a resend for customer C7 at 10:04. At 10:05 a corrected address reached the source. At 10:06 the adapter reads the latest customer record. All three entries name C7. Which address did the owner authorize?

I would stop here. An approval tied only to C7 cannot answer that question. Bind the decision to the operation, destination and reviewed version. If the version has changed, return the difference to the owner. In a test I want the trace to show the rejected version check and **zero outbound calls**.

## The architect's options

| Pattern | Best fit | Limitation |
| --- | --- | --- |
| User-delegated authorization | Individual business actions with user context | Complex across legacy systems; delegation must be explicit. |
| Agent workload identity + policy | Background service, monitoring, scheduled tasks | Does not imply permission to act for every user. |
| Shared technical integration account behind a policy gateway | Existing SAP interface with limited authentication options | Needs strong per-request audit, narrow scope and external controls. |
| Broad service-account token passed into the LLM | **Not a recommended design** | Poor attribution and excessive blast radius. |

## 30-minute practical workshop

Design access for a **read-only SAP BP diagnostics assistant**. Write the allowed subjects, systems, objects, operations and retention. Then answer: what changes when business asks the agent to trigger `resend`?

Your answer should name the additional approval, technical write authorization, idempotency check, audit linkage and post-action verification. Do not solve the requirement by editing the system prompt.

**One-sentence architecture recommendation:** *Identify the agent separately, authorize each sensitive action against its delegated purpose, and keep production credentials behind an auditable adapter.*

**Related:** [Security and Governance](/labs/ai-ready/security-governance/) · [ERP Agent Gateway](/labs/business-ai/erp-agent-gateway/) · [Agent with Approval](/labs/ai-ready/labs/agent-approval/).

*Evidence boundary: the speaker describes the identity problem and possible authorization approaches. Specific SAP integration mechanisms depend on release, landscape and implementation. This page uses agent-reviewed synthetic examples; the original talk was not independently rechecked in this review.*

### Build a local authorization check

Save the following as `approved_action.py` and run `python3 approved_action.py`. The list of adapter calls stands in for the receiving service. The tests keep it empty for a missing approval, a changed operation, delivery, version or destination, or an approver who no longer has permission. An exact match records one call. A separate check uses the same delivery under two different read scopes.

```python
"""Local design exercise: only fixture records and an in-memory adapter."""
from dataclasses import dataclass, replace
import unittest


@dataclass(frozen=True)
class Change:
    delivery: str
    version: int
    destination: str
    operation: str = "send_address"


@dataclass(frozen=True)
class Approval:
    change: Change
    approver: str


def may_read(requester_sites, delivery_site):
    return delivery_site in requester_sites


def dispatch(change, approval, current_approvers, adapter_calls):
    if approval is None:
        return "no approval"
    if approval.approver not in current_approvers:
        return "approval no longer valid"
    if change != approval.change:
        return "different action"
    adapter_calls.append(change)
    return "dispatched"


class AuthorityChecks(unittest.TestCase):
    def setUp(self):
        self.change = Change("D-42", 2, "receiving")
        self.approval = Approval(self.change, "workshop-supervisor")
        self.approvers = {"workshop-supervisor"}
        self.calls = []

    def test_read_same_delivery_under_two_scopes(self):
        self.assertTrue(may_read({"north"}, "north"))
        self.assertFalse(may_read({"south"}, "north"))

    def test_proposal_alone_does_not_dispatch(self):
        self.assertEqual(dispatch(self.change, None, self.approvers, self.calls), "no approval")
        self.assertEqual(self.calls, [])

    def test_exact_match_reaches_adapter(self):
        self.assertEqual(dispatch(self.change, self.approval, self.approvers, self.calls), "dispatched")
        self.assertEqual(self.calls, [self.change])

    def test_changed_delivery_version_destination_or_operation_stops(self):
        for field, value in (("delivery", "D-43"), ("version", 3),
                             ("destination", "other-system"), ("operation", "cancel")):
            with self.subTest(field=field):
                self.assertEqual(dispatch(replace(self.change, **{field: value}), self.approval,
                                          self.approvers, self.calls), "different action")
        self.assertEqual(self.calls, [])

    def test_revoked_approver_stops(self):
        self.assertEqual(dispatch(self.change, self.approval, set(), self.calls),
                         "approval no longer valid")
        self.assertEqual(self.calls, [])


if __name__ == "__main__":
    unittest.main()
```

On a match, the exercise records a call, not a completed update in another system. A real implementation also needs authenticated session and approver data, reliable storage, audit records, request deduplication and a receiver that can enforce version checks if required. The example does not implement those pieces or contact a model.

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Rewrote the spoken lesson around one delivery investigation and added a local check for the exact approved action.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with an address investigation, a version-bound approval and the evidence to verify what happened.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken explanation of the approval check at dispatch. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Added an invoice example that separates read access from approval to send a specific version.</span></li>
</ul>
