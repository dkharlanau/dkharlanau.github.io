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

**Give an assistant permission for the action the person actually asked for.** It's not enough to know that the service recognizes its credential. We also need to know whose request it's carrying out, what that request allows, and whether the action still matches what was approved.

## A useful suggestion can still be the wrong action

Maya at the warehouse is looking at a delivery for tomorrow. The receiving system shows the old street address. She asks the support assistant, “Can you check why the address hasn't changed?” The assistant reads the source record and sees a newer address. It could tell her what it found. Instead, let's say it proposes to send the new address again, just in case the original update was lost.

Maybe a resend is the right repair, but we haven't proved that yet. The receiver might already have the new address on the customer record while the open delivery still holds an older copy. And Maya asked for an investigation, not for the system to send another update. The ability to call a service doesn't make the repair necessary or authorized.

That's the distinction I want the application to preserve. First, identify Maya. She may be allowed to see orders for her warehouse, not every delivery in the company. Next, identify the software doing the work. The receiving service might see a support tool's identity, not Maya's name. Then check whether that tool may perform the requested action on Maya's behalf. Those are three separate questions. For an action that changes a record, there is a fourth: what exactly did the receiving system do in the end?

## Read, propose, then authorize

Here's how I'd build the first version. The assistant gets one read-only tool for deliveries within the person's allowed scope. The application takes the user's identity from the signed-in session, then checks whether that user can read this delivery. The model can ask for another detail, but it can't make a lookup legitimate by supplying a different user name. We keep the account that makes the read separate from the identity of the person who requested it, so a later reviewer can follow both sides. The credential can have a short lifetime and permission to call only the delivery lookup. That limits what the software can do, but the application still has to check which records Maya may see. A time limit alone doesn't narrow the set of records.

A proposal is a useful next step. The assistant can prepare a short explanation: which delivery is affected, what the two systems show, what change it recommends and what might go wrong. That text is not permission. To let anything go out, I'd add a different tool and put the decision in code before that tool can run. The check would name the action, the record and its version, the destination, and the authorized person who approved it. If the business doesn't permit an assistant to execute that sort of change at all, the application should leave the proposal for a person to handle.

Now suppose a supervisor approves sending address version two. Before the service picks up the request, another colleague corrects the postcode, creating version three. Sending “the latest version” looks convenient. In this situation it would replace what was approved with something the supervisor hasn't seen. The application checks the exact version and destination it will send, not just what the screen showed when someone clicked approve. If they differ, it stops and asks for a new decision. It shouldn't erase the old approval or claim that it covered the new address.

## What the record should let you explain

I'd ask a reviewer to answer three questions after the test. Who asked for the check? What action was authorized? And what did the receiving system actually record? A line saying “the assistant made a successful call” does not answer any of them on its own. An activity record should connect the request, the application identity, the policy result and the relevant outcome without printing reusable credentials or the full address into general logs.

Start with three cases. In the first, the right person reads an order inside their scope. In the second, the service credential is valid but the order is outside that scope. In the third, a send request names the wrong version by the time it reaches the dispatcher. The first needs a useful answer. The other two must stop for different reasons. For the last case, check the receiving service or the test stand and show that no new send happened. Don't score the test based only on what the chat said it had done.

When I review this kind of architecture, I ask the designer to finish one sentence: **this person allowed this action on this version.** If the system cannot supply those details, a longer prompt or a stronger model isn't going to fill in the missing permission.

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

## Synthetic SAP scenario: resend an outbound message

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

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with an address investigation, a version-bound approval and the evidence to verify what happened.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken explanation of the approval check at dispatch. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Added an invoice example that separates read access from approval to send a specific version.</span></li>
</ul>
