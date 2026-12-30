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
review_method: "Agent page-level editorial review: Review authentication versus delegated business intent, scoped read and write boundary and audit contract; SAP mechanisms remain landscape-dependent. Expanded identity, authentication, authorization, audience and delegation explanation against RFC 8693, RFC 9068, RFC 9700 and OWASP guidance; local approval fixture rechecked. Original talk and transcript were not independently rechecked in this pass; no live SAP, token exchange or vendor experiment claimed."
search_intent: "AI agent identity delegation and SAP authorization architecture"
last_modified_at: 2026-12-30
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

The principle of secure agent design is simple: a model can propose an action, but only a trusted application can establish whether that action is authorized. The ability to call a tool and the authority to use it are two different things. I would not give an AI assistant permission to change a business record merely because it knows how to call the service that changes it.

Before we design an agent, we need to separate three terms that often appear together: identity, authentication and authorization. Identity tells us which person or software component we are dealing with. Authentication is how we establish that a caller is who it claims to be, or controls a credential associated with that identity. Authorization answers a different question: is this caller allowed to perform this operation on this particular resource?

Think of an office building with electronic access cards. The card reader can recognize a valid employee card. That does not mean the employee may enter every room, nor does it mean a visit to a particular room was requested by a manager. A valid credential and permission for a particular purpose are separate decisions. In software, we need to make those decisions explicitly rather than infer one from the other.

Where does the agent fit? The employee uses an application. Within that application, a language model interprets the question and may select a tool. The agent harness receives that proposal. A tool handler is the piece of code that would actually perform the requested operation or call another service. The receiving system owns the resource. For example, an enterprise application owns the delivery record, not the language model that describes the delivery.

Each of these parts has a different job. The model can suggest which record to inspect. The application can identify the employee through an authenticated session. The agent runtime can have its own workload identity, which identifies the running software. An authorization component checks whether the requester and acting service may use this particular operation. The tool handler then calls the receiving system with an appropriate credential. The receiving system must enforce its own access rules too.

An access token is one way to present authorization information to a service. It is not an account password, and it is not a sentence that the model can write. An authorization server issues a token according to its rules. A resource server, the service protecting the data, verifies the token before relying on what it represents. It may need to verify the issuer, the intended audience, the validity period and the granted scope. The details depend on the token format and security architecture. Reading an unverified token is not enough.

The audience describes the service for which the token is intended. The scope describes granted access in terms understood by that service. A token meant for a customer lookup service should not automatically be accepted by a delivery update service. Even a scope that allows reading deliveries does not necessarily tell us which individual deliveries an employee may read. Business access rules still matter.

This is why I distinguish the authority to use a service from the authority to perform a business action. Once we understand that distinction, we can design a useful assistant without giving it more rights than it needs.

## A useful suggestion can still be the wrong action

Consider a delivery that is due to leave tomorrow. The shipping address stored in the delivery differs from the current address in the customer master record. An employee responsible for the shipment opens an assistant and asks why the two addresses differ.

There may be an entirely reasonable explanation. A delivery may retain the address selected when the document was created, depending on the business process and system configuration. A customer may intentionally choose a different address for a particular shipment. The latest master data is not automatically the address that should be used for an existing document.

We therefore have a diagnostic task. The assistant needs to discover which addresses the two objects contain and what evidence explains the difference. The employee did not ask the assistant to correct the delivery. A proposal to read the two records is consistent with the request. A proposal to update the delivery is a new decision with a different business effect.

Now consider a shared integration service. Its technical account has permission to read delivery data from several locations. It might also have an update permission because other processes depend on that service. If we connect the assistant directly to this account and accept every tool proposal, we have transferred all those capabilities to a component that was supposed to answer a question.

This is not just an unusual language model failure. It is a familiar security problem. A component with more privileges than its caller can be persuaded to use them on the caller's behalf, even when that caller is not entitled to the result. The security literature calls this a confused deputy problem. The assistant has made the weakness easier to reach, but the authorization failure belongs to the application.

The log may later tell us that the integration account performed the update. We still cannot explain whose decision that was. The service credential establishes the technical actor at the boundary. It does not demonstrate that an employee requested a write or that the business approved it. That is the gap we need to close.

## Read, propose, then authorize

Let's design the assistant beginning with a read operation. The employee signs in through the company's normal identity service. The application receives a verified session and associates the question with that identity. We do not ask the model to tell us which employee is using the system. It may see a name in a document, a prompt or a search result; none of these establishes an authenticated identity.

The model proposes a call to a delivery lookup tool with a delivery identifier. The harness checks the shape of the proposed input, but a well-formed identifier is not proof of access. A separate policy check uses the requester from the authenticated session, the actual executing service and the target delivery. It also checks relevant resource attributes, such as the warehouse to which that delivery belongs. These attributes must come from a trusted source. We should not accept a warehouse assignment provided by the model as evidence of access.

Compare two requests. An employee working at the north warehouse asks for a delivery at that warehouse. The same request from an employee limited to the south warehouse should be refused if the business rule does not grant access across regions. Both requests have the same format and use the same lookup tool. They differ in authority. Testing this difference is more important than testing whether the model understands a cleverly worded security instruction.

How should the application establish access at the next service? There are two useful arrangements. The first is delegated authorization. A service receives a restricted grant to act for another party. Where the identity provider and the receiving service support it, OAuth token exchange may allow the application to obtain a token with the appropriate identity context, audience and scope. Delegation means the acting service can retain a distinguishable identity while acting on behalf of the requester. It is different from a design in which the receiver sees only the represented identity. Do not assume that every identity provider supports the same form of exchange or that an exchanged token is automatically narrower.

The second arrangement is common when an existing integration does not support the required end-user identity directly. A trusted gateway checks the requester, the action and the target. It uses a restricted service credential for the downstream call, keeping the credential out of the model context. The receiving system may know only the service account. The gateway must retain the evidence of the actual requester and decision, and there must not be another path that bypasses its policy. We should prefer an appropriately restricted technical account even when the gateway performs the richer business check.

In both arrangements, authorization belongs to ordinary software. A policy can be represented by a role, such as delivery viewer, combined with rules about the record itself. Modern authorization services can centralize those rules for several applications. For a small assistant, a simple, well-tested server-side policy may be enough. The important thing is to identify every enforcement point and refuse access when the necessary information is missing. Reflecting the rule in the system prompt is useful guidance; it is not enforcement.

For the first release, I'd connect only tools that answer diagnostic questions. A read-only tool still needs object-level authorization, but it avoids a whole class of accidental writes. If the employee discovers a genuine problem, the assistant can prepare a correction proposal. It could open the existing operations interface or create a draft for the responsible team. We do not need another automated write path before we have a business reason to build one.

If the business decides to automate approved corrections, we need to define the approval. A useful approval is not a green flag beside a chat message. It is a recorded decision about a specified operation, record, destination and content version. The application needs a way to authenticate the approver and establish that the approver is authorized for the action. The proposal and authorization are kept in durable records outside the conversation history. A worker can then recover the same information after the application restarts.

A separate dispatch component should examine that proposal when it is ready to call the write service. It checks the approval, the current requirements of the policy, the exact action being submitted and the applicable technical credential. Each check has a different purpose. Removing any one of them creates a different failure. A broad credential does not override a rejected business decision. An approved business decision does not create a technical permission that the service never granted.

## What the record should let you explain

Suppose the supervisor reviews a proposal to update the delivery using version two of the address. While the proposal is waiting, someone corrects the postcode and creates version three. Fetching the current customer record on dispatch would now give the worker different data from the data approved by the supervisor.

This is a good example of why a workflow needs more than permission to update a delivery. We need permission to perform the reviewed action. The dispatch component should stop when the proposed content no longer matches the approved content. The owner can examine the difference and make a new decision. An expected target version in the receiving API, where supported, can provide a separate check against concurrent changes to the delivery itself. It does not replace the comparison with the approved data. These are two different versions.

There is also a time dimension. If the approval has expired or policy requires a fresh check of the approver's role, the worker needs to apply those rules before dispatch. The mere existence of an approval record does not prove that it remains valid. Equally, the fact that an access token has not expired does not prove that an old business decision is still permitted. The two lifetimes serve different purposes.

When the checks pass, the worker can call the receiving service. We record that the request was dispatched and the response we actually observed. As we learned in the previous lesson, losing the response does not tell us whether the update happened. A durable operation reference and subsequent confirmation help us distinguish an accepted request from a completed business change. Authorization and reliable execution work together, but one cannot serve as evidence of the other.

What should an audit event tell the next engineer? I want to know who requested the task, which software acted, what resource and operation were involved, which policy decision applied, whether a specific approval was required and what happened at the boundary. If the dispatcher refused the request, the record should say it stopped before making the call. If the adapter did call the service and the response was lost, that is a different observation. We do not need reusable access tokens or entire street addresses in a general trace log. Reference protected records where detailed evidence is required, and assign appropriate access and retention rules to those records.

The practical question is whether the components behave correctly when the language model proposes something wrong. The local exercise after the narrative uses a recorded approval and an in-memory list of adapter calls. An exact match reaches the adapter once in that fixture. A changed record, operation, version or destination does not. Removing the approval also stops the call. It checks a small authorization boundary, not a complete identity provider or production security system. In a real design we would also challenge the authenticated identity, the token audience, the record access rule, the actual runtime permission and the enforcement point itself.

That gives us something concrete to inspect during a design review. Follow a request from the employee through the model, the policy check and the adapter to the business system. At each boundary, ask which identity and which authority are being relied on. Trace the final action back to the original decision without treating the model's explanation as the evidence. We should be able to follow that chain even after the conversation has disappeared.

The employee investigating the old shipping address wanted an explanation. A reliable assistant can provide one without ever changing a record. If we later decide to let it change records, we need to be equally clear about the source and limits of that authority. The model proposes; the application authorizes; the business system executes. Keep those responsibilities separate, and the record can tell us whose decision was actually carried out.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A colleague approves emailing invoice version two. Before dispatch, the invoice changes to version three. Explain why a valid service credential isn't enough and what the dispatcher should record.

<details>
<summary>What to listen for in your answer</summary>
<p>The credential identifies the caller; the approval limits the action to a specific version and recipient. Block the mismatched send, keep the original approval record, and ask for approval of version three. Check that the mail service recorded no send.</p>
</details>

**Source:** [Kamil Potrec (Keycard), “Who Is Making This Request? Agent Auth 101” — AI Engineer, 28 October 2026](https://www.youtube.com/watch?v=58ulJViGFgU) (18 min). [Searchable transcript](https://ainotes.us/summary/who-is-making-this-request-agent-auth-101-kamil-potrec-keycard).

**Technical references:** [OAuth 2.0 Token Exchange, RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html) (delegation and impersonation); [JWT Profile for OAuth 2.0 Access Tokens, RFC 9068](https://www.rfc-editor.org/rfc/rfc9068.html) (resource-server validation for this token profile); [OAuth 2.0 Security Best Current Practice, RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html) (restricted privileges and audience); [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) (per-request and object-level enforcement). These references explain the security mechanisms, not a verified integration with a particular SAP landscape.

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
  <li><time datetime="2026-12-30">2026-12-30</time><span>Rebuilt the spoken explanation around authentication, authorization, workload identity, delegation and specific business approval before the delivery case. Added primary security references and rechecked the existing local practice.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Rewrote the spoken lesson around one delivery investigation and added a local check for the exact approved action.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with an address investigation, a version-bound approval and the evidence to verify what happened.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken explanation of the approval check at dispatch. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Added an invoice example that separates read access from approval to send a specific version.</span></li>
</ul>
