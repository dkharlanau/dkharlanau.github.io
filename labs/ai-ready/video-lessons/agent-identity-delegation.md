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
last_modified_at: 2026-12-17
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

**Principle: authorize the exact action, not just the software that can perform it.** A service credential tells the receiving system who is calling. It does not tell you whether the person who started the task asked for that action, or whether the action still matches what was approved. By the end of this lesson, you should be able to draw that distinction on an architecture diagram and turn it into a check that runs before a write.

## A useful suggestion can still be the wrong action

Maya sees an old address on tomorrow's delivery. The customer record already shows a new street, so she asks the support assistant to explain the difference. Here's the first design question: what should the assistant be allowed to do on that request? It should read enough to investigate. It should not send an address update just because a write tool is available.

There may not even be a missing update. An open delivery might keep its own copy of an address while the customer record changes. Sending the new value could fix the delivery, change a record that was deliberately left alone, or do nothing at all. You can give Maya a useful answer without settling that question on her behalf. Show her what each record says, explain why the two can differ, and say what would support a correction.

Now imagine the integration service uses the same credential for both lookups and writes. Its logs can show that the credential was valid, but they cannot explain why Maya's question became a write. The problem started earlier, when we made it possible for the assistant to turn a suggestion into an instruction for the integration. To fix that, we need to separate who asks, who calls, and who allows the action.

## Read, propose, then authorize

Start with the route a request takes. Maya signs in to the support application. The application takes her identity from the authenticated session rather than from a name typed into the chat. The agent is the software that manages the conversation and calls available tools. Its large language model, or LLM, reads Maya's question and helps identify what she wants to know. The model can ask for a delivery number or propose a lookup; it cannot decide that Maya has access to that delivery.

The delivery tool receives a record number from the agent and the requester identity from the application. It checks that Maya can read that record, then calls the source with a separate service credential limited to the read operation. The same tool must refuse a record outside Maya's scope even if the service account itself could see it. A shorter credential lifetime helps limit exposure if the credential leaks, but a short lifetime does not turn a broad permission into a narrow one. We have to make the two checks separately.

Next, give the agent a place to put a proposal. Say the records point to an update that is worth reviewing. The model can explain the discrepancy and draft a change request. The application stores the target delivery, the exact version of the address, the destination system, and the operation to perform. A supervisor sees those details before approving. If a team only needs advice, stop here. An existing operations screen can handle the change, and there's no reason to give an AI tool permission to write.

Suppose volume later justifies a dispatch step. The dispatcher is a background service that takes approved requests and carries them out. It loads the proposed update and the approval from the application, checks that the approver still has authority under the applicable policy, and compares the intended operation, version and destination with what will be sent. It only calls the integration if those details match. If the destination supports version checks, pass the expected version with the write so the receiver can reject a record that changed after the dispatcher's last check.

## What the record should let you explain

Put yourself in the dispatcher's place. A supervisor approved address version two. Just before dispatch, another colleague corrected the postcode and created version three. A request to send the latest address sounds helpful, but it isn't what the supervisor reviewed. I would refuse the changed request and show the owner the difference. A valid token and a helpful suggestion don't change the decision. If the intended version can no longer be sent safely, it needs a new decision.

The resulting record needs to say who requested the work, which software acted, the scope that was checked, why the rule allowed or refused the call, and what the destination actually recorded if it was called. A refusal before dispatch is not a failed delivery. It means the external action never started. Keep that distinction clear and save identifiers or references where possible, rather than putting a full address or credential in a general log.

Here's how I'd test the design before adding a model. Run the same request with an allowed reader, then a reader from another warehouse, without changing the service credential. Only the first should see the record. Next, give the dispatcher a real matching approval in the test stand, and then change only the version. Count how often the test adapter receives a call. That last number tells you more than an assistant saying, “I did not update it.”

**Remember: name the caller, bind the approval, check the result.** If you can only name the first, you know who was able to make the call. You still don't know who authorized what happened.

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Rewrote the spoken lesson around one delivery investigation and added a local check for the exact approved action.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with an address investigation, a version-bound approval and the evidence to verify what happened.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken explanation of the approval check at dispatch. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Added an invoice example that separates read access from approval to send a specific version.</span></li>
</ul>
