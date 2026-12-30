---
layout: course-lesson
title: "Before You Ask an AI Agent to Try Again"
description: "A spoken lesson on AI workflows, safe handovers and what to check when an action loses its reply."
permalink: /labs/ai-ready/video-lessons/safe-multi-agent-handoffs/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review unknown write outcomes, reconciliation, typed handoff and shared fanout budget; not a consistency guarantee. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "safe multi agent handoffs idempotency and SAP replication recovery"
last_modified_at: 2026-12-30
hide_global_cta: true
tags: [ai, agents, distributed-systems, consistency, idempotency, sap, video-learning]
career_impact: mapped
career_skills: [ai-agents-mcp, integration-recovery, integration-ownership]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--safe-multi-agent-handoffs.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "Before You Add Another AI Agent"
    url: "/labs/ai-ready/video-lessons/agent-harness-rebuild/"
  - type: "same_domain"
    title: "Your AI Agent Used a Token. Who Actually Did the Work?"
    url: "/labs/ai-ready/video-lessons/agent-identity-delegation/"
# ai-discovery-managed:end
---
# Before You Ask an AI Agent to Try Again

The principle of reliable agent execution is to separate an operation from the response that reports its outcome. A failure to receive that response does not prove that the operation failed. Before repeating a request that may have changed something, establish what actually happened or rely on a verified guarantee that repeating it cannot create a second effect.

This matters whenever an AI application can do more than generate text. A tool might create a sales order, send a notification, reserve an item or update a business record. The language model can propose the request. The harness checks that the request is permitted and passes it to the appropriate tool handler. But the receiving business system, not the language model, owns the effect of the operation.

Let's separate the components of this design. A request carries an intention to another system. A worker is a program that performs a recorded job, often in the background. It might take the job from a queue and make an HTTP call to a service. The service receives the call and may perform the requested work. A response carries information back to the caller. These pieces are connected, but they are not a single indivisible action.

A timeout means that the caller stopped waiting within its configured time. The receiving service may still be processing the request. It may have completed it already. Or the request might never have arrived. We have to accommodate all three possibilities in our architecture. Adding a longer timeout can reduce some unnecessary interruptions, but it cannot make a lost response proof that nothing happened.

The risk becomes greater when an agent hands its work to another agent or when the application restarts. The next worker may see the timeout without knowing which request was originally sent, whether the business effect was authorized or how to check its status. For this reason, the application should preserve the operation identity and the best available evidence in durable state. The conversation history is useful context, but it isn't the authoritative record of an external action.

We can now examine a concrete case and follow the request through each component.

## The email that might already be on its way

A booking system needs to send a workshop confirmation to a participant. The email service accepts requests over an API. From the booking application, it looks like a straightforward action: create the message, send a request and receive a status.

There are two histories that we need to distinguish. In the first, the email service receives the request, accepts the message for sending, and records it. The connection breaks as the service returns its reply. The caller sees a timeout even though the provider may already have submitted the message.

In the second history, the connection breaks before the request reaches the email service. The caller sees exactly the same timeout, but there is no message in the provider's system. We cannot determine which history occurred by examining the timeout itself.

Now put an AI agent in front of this flow. Its instructions might say that it should try again when a tool fails. That is a sensible instruction for some read-only requests, under an appropriate time and load budget. For a send operation, it is incomplete. The agent needs to know what failure means in that particular interface. If the application simply submits another send, the first history may produce two messages.

The engineering technique we need is reconciliation. Reconciliation means comparing the operation recorded by our application with authoritative evidence from the system that was supposed to execute it. The application can then decide whether the work has already been accepted, is still pending, was definitely rejected, or remains unknown.

We also have to understand what the status actually proves. A provider might accept an email into its own queue without delivering it. An HTTP response saying Accepted is evidence of acceptance for processing, not necessarily evidence that the requested business outcome is complete. A separate delivery event may provide more precise information. It would be a mistake to transform either of these states into a promise that the participant read the email.

## Decide who gets to act

The important design work happens before the first attempt.

Give the intended send an operation identifier. Booking forty-two may require a confirmation, a reminder and a message with joining details. Those are three different operations, even though they belong to the same booking. Each has its own identity. Attempts to complete the original confirmation must continue to refer to that same operation.

This is also a useful distinction between correlation and deduplication. A correlation reference can help us find records from several services in a trace. An operation identifier connects attempts to the same intended business action. An idempotency key is a value the receiving interface uses, if its contract supports it, to recognize a repeated submission of the same action. We may use the same underlying reference for more than one purpose, but a trace identifier by itself does not make a write safe to repeat.

I would store the operation identity, the permitted action, the version of the intended message and a secure reference to the intended recipient before submitting anything. If the process restarts, the application should recover this record. It should not construct another operation merely because the first worker disappeared. Store the appropriate evidence and access details in controlled systems rather than putting private addresses or complete messages into a general trace log.

The worker can now call the email service. If a recognized outcome comes back, the application records it. If the reply is lost, the worker attempts an authorized status lookup for the original operation. This lookup must use the right account and the correct operation reference. A record belonging to another send is not evidence about this one.

There are four useful outcomes to return to the caller. If the provider confirms the recorded submission, do not send again merely to recover the reply. If processing is pending, wait or check its status again within an agreed limit. If the service reliably establishes rejection before the effect occurred, correct the cause and consider a retry under the allowed policy. If evidence is missing or inconclusive, retain the unknown outcome and route it to the appropriate owner. A temporary absence of a matching record does not always mean the action never occurred.

Sometimes there is another way to recover. An idempotent interface provides a defined behavior when it receives the same operation again. Think of collecting something with a numbered receipt. Presenting the same receipt a second time should not give you another parcel when the desk still recognizes the original collection.

In a software service, this requires more than generating a unique number in the caller. The receiver must enforce the relevant contract, store enough information to recognize a repeat and ensure that recording the operation and creating its effect cannot leave an unsafe gap. The exact mechanism depends on where the effect occurs. In a transactional business database, a uniqueness constraint and a transaction may help. If the effect belongs to an external service, a local database transaction cannot by itself guarantee what that service will do.

Keep the inputs consistent as well. Changing the recipient or the message while retaining the old operation key does not represent the same action. A receiving interface may reject the conflict; another may return a receipt for its earlier result. Neither behavior establishes that a new recipient has been contacted. A change to the intended action needs a separate explicit decision.

## The same receipt can become too old

Even when a provider offers an idempotent interface, we need to understand the limit of its guarantee. How long does the receiving service remember the original request? A key whose record has been removed might be treated as a new operation.

Use a small mail service with a deliberately simple contract. It keeps a request key and its result for sixty minutes from first acceptance. The worker submits the confirmation at ten o'clock. The service accepts it a minute later, but the reply is lost. A matching retry within the retention period can recover the earlier receipt. Now the worker goes offline and restarts at eleven fifteen. The service may have removed its record. The same key can produce a second send.

This is distinct from the number of retries or the delay between attempts. Those settings limit the work the caller performs. The retention period defines the receiving service's ability to recognize the earlier operation. Stripe's API version one is a documented example in which reuse of a removed key is treated as a new request. Other APIs may have different guarantees.

Store the original operation with its agreed inputs and a conservative deadline before first submission. In our prepared example, with a shared trusted clock, we choose eleven as the latest permitted arrival, because the service cannot have accepted the first attempt before ten. A retry that reaches the service at ten fifty-nine is inside the intended window. But a retry sitting in an integration queue at ten fifty-nine might arrive at eleven five. A check in the worker alone cannot protect us from that delay.

If we own the receiving service, it can enforce an original, immutable deadline before creating an effect. The retry must not be able to extend the deadline by presenting a new value. The service must also maintain the operation record consistently with the effect it owns. If the external interface does not support the required guarantees, adding a local timer does not give us equivalent protection.

When eligibility for automatic repetition ends, authorized status lookup and reconciliation may still be possible. Business history may survive longer than the retry record. A reliable receipt can resolve uncertainty without a new submission. If the outcome still cannot be established, keep it unknown. Creating a different key simply to bypass uncertainty would create a new operation. On a restart, recover the original expiry rather than starting another sixty-minute period.

## What the next person needs to hear

A safe handoff preserves enough information for the next responsible component to make the same decision as the first. The work is not complete just because a worker produced a paragraph of text.

For our booking case, the useful handoff contains the operation reference, the known status, its supporting observation and the next permitted step. It distinguishes accepted for processing from completion, and a missing observation from a confirmed rejection. It also preserves who is authorized to resolve the unknown outcome.

Suppose two workers try to recover the same job. A lock or work lease can help prevent duplicate local submissions. However, a worker can lose its lease while an external request is already in flight. Transferring ownership of the local job cannot undo that request. Recovery still depends on the receiving system's evidence and guarantees.

Where is the language model useful? It can examine the user's message and interpret whether they are asking about an existing confirmation or requesting a new communication. It can explain the verified status in plain English. If the application has not established a result, the explanation should say that the confirmation's outcome is unknown and that no additional submission has been made, if that is supported by the application record. It must not convert uncertainty into a claim that a message was delivered or lost.

The harness remains responsible for permissions, execution limits and the next allowed action. A read-only status lookup needs a different permission from sending a message. Separate those tools so that a system designed to investigate an unknown result cannot accidentally create a new operation. The next agent receives the same trusted operation context rather than reconstructing it from a previous model response.

## One thing to try

The practical section uses a local Python replay. A prepared mail service records a send but does not return the expected reply. The worker receives a timeout. We can inspect the two sides independently and test whether recovery creates a duplicate.

One case authorizes a status lookup. The application finds evidence of the original send and makes no new submission. Another denies that lookup. The application should report the outcome as unknown. Our test can inspect the prepared service's internal record to count the sends, but the simulated caller cannot use that privileged information.

The other two exercises show different failure boundaries. One rejects changes to the original recipient or message under the same key. The second distinguishes a request that arrives within the retention guarantee from a late arrival after the receiver deadline. These are local models of specific contracts, not proof that a real mail service implements them.

The same thinking applies when an agent calls a business API to create an order, arrange an allocation or initiate another consequential change. Start by defining the intended effect and the evidence that would confirm it. Identify the service that owns that effect, verify its operation and retry contract, then design what the worker can do when the answer is missing.

Keep the action, its status and the evidence separate. That is the mental model I use for handoffs and retries. An agent may help explain what happened, but the application should never turn a missing reply into permission to repeat an unknown action.

---

## After listening: try it with two mock services

<h3 id="speak-it-through">Speak it through</h3>

Close the article and take about a minute to answer aloud in English. The mail request returned no reply. In one case the provider shows a pending send; in another it confirms the request was rejected before sending. Explain both next steps, then say what changes if status cannot be read.

<details>
<summary>What to listen for in your answer</summary>
<p>Wait on the pending send. For a confirmed rejection, fix the cause and retry only under the agreed policy. When the outcome is unknown, look up the original request or escalate; don't assume that silence is permission to send again.</p>
</details>

**Build the flow.** Save the action reference before calling the mail service. Give the worker separate submit and lookup functions. Route a timeout to lookup, not back to submit. Return the request reference, the known status and the next owner to the app. If the worker cannot read the provider's status, return unknown and keep the original reference. The Python example keeps records in memory so you can see the decisions. A real app needs persistent storage for the reference and authorized status access.

**Problem to reproduce.** The mail service records the send but drops its reply. Run one lookup using the original request ID, then confirm that the service received no second send. If the lookup is unavailable, the caller must leave the outcome open.

**Scope and constraints.** Use this exercise when the assistant can initiate an external action, such as sending a confirmation email. Use mock records only. If access to the mail log is denied, the assistant must leave the outcome unknown; it must not treat missing access as proof the email was never sent.

**Example.** The mock mail service records one send for request 42, then drops the reply. The expected result is one send and a confirmed outcome only after a permitted lookup finds that record. If the lookup is unavailable, the result stays unknown and the send count stays at one.

Download [confirmation-replay.py](/labs/ai-ready/video-lessons/examples/confirmation-replay.py), open a terminal in the same folder and run:

~~~bash
python3 confirmation-replay.py
~~~

Before running it, predict the send count in two cases. First, the service records the send but loses the reply. Reading the record should confirm one send. Second, the same lookup is denied. The system should report an unknown outcome, still with one send. The script can count the send because it owns the practice records; a denied caller cannot see that count.

In the file, follow `replay`, then `MailLog.submit`, then `after_timeout`. Look for the point where the worker stops waiting but a send is already in the list. The trace below reports the final status plus the test's own count, not what a caller with a denied lookup could know.

~~~text
reply lost after send: confirmed; sends=1
same timeout, lookup denied: unknown; sends=1
no record for this request: unknown; sends=0
reply lost, blind retry: confirmed; sends=2
~~~

Compare both with a blind retry after the same lost reply. It records two sends for the same booking. Then check the case with no matching record: another booking exists, but it cannot confirm this one. Five local tests check the outcomes and counts. The script uses only Python and makes no network requests. It does not test your mail provider, concurrent helpers or how long real records take to appear.

[HTTP 202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3) is not confirmation of completed processing. If the flow uses SAP Cloud Integration, [Monitor Message Processing](https://help.sap.com/docs/integration-suite/sap-integration-suite/monitor-message-processing) can help trace the request. Verify the business result in the receiving system or its authoritative status endpoint.

### Check the assumption before releasing a retry

Suppose the organizer changes the address on booking 42 while the first send is still unconfirmed. A colleague suggests trying again with the original request key and the new address. Would you allow it?

Not as a retry. The key identifies one action with one set of inputs. If you change the address, you cannot rely on a guarantee for repeating the same action. The app should keep the first outcome open and have the authorized owner decide whether to start a new send with a new reference. In a real implementation, save the message version and an internal recipient reference with the request so the worker can detect that the inputs have changed. Avoid putting raw addresses or message text in a general-purpose application log. That comparison is a release check for the production design, not behavior implemented by this mock.

### Run the changed-address check
{: #retry-the-same-action }

**A retry repeats the same action. It does not edit it.** If the worker reads the latest booking before every attempt, changing the recipient's address halfway through can change where the confirmation goes. The identifier has not changed, but the action has. Keep the agreed recipient and message version with the original request. Let the service that records the action compare those values, rather than asking the language model whether the two requests sound similar.

Run the example with Python 3. A string such as `recipient-v1` represents an internal reference to an immutable recipient version; it is not an email address. The first action records one simulated send. A matching retry returns the original receipt. A changed recipient or message version is rejected under that same reference without replacing the original record.

~~~python
records = {}
sends = []


def submit(key, recipient_version, message_version):
    action = (recipient_version, message_version)
    if key in records:
        original, receipt = records[key]
        if action != original:
            return "conflict", None
        return "replayed", receipt

    receipt = f"receipt-{len(sends) + 1}"
    sends.append(action)
    records[key] = (action, receipt)
    return "sent", receipt


assert submit("booking-42-send", "recipient-v1", "confirmation-v1") == (
    "sent", "receipt-1"
)
assert submit("booking-42-send", "recipient-v1", "confirmation-v1") == (
    "replayed", "receipt-1"
)
assert submit("booking-42-send", "recipient-v2", "confirmation-v1") == (
    "conflict", None
)
assert submit("booking-42-send", "recipient-v1", "confirmation-v2") == (
    "conflict", None
)
assert submit("booking-42-send", "recipient-v1", "confirmation-v1") == (
    "replayed", "receipt-1"
)
assert sends == [("recipient-v1", "confirmation-v1")]
print("One simulated send, one receipt, two rejected changes.")
~~~

Try removing the comparison of the message version. The changed-message test should fail. Then return the old receipt for every repeat, regardless of its inputs. The changed-recipient test should fail: even if no second email goes out, a receipt for the wrong action is misleading.

This is an in-memory service model, not proof of safe delivery. In a real service, scope the key to the caller and operation and keep the record through restarts. Check the provider's deduplication and lookup contract, including how long it remembers a key. If the provider might have acted but you cannot check, keep the outcome unknown; a different key does not make a new send safe. See the [Amazon Builders' Library on request identity and retries](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/).

### Check whether the retry guarantee still applies
{: #retry-guarantee-window }

This model uses elapsed minutes on a single prepared clock. The first dispatch is minute zero, the business operation has a fixed receiver-enforced deadline of minute 60, and the service first records the key at minute one. It keeps that record for 60 minutes after first acceptance; the record may therefore be absent at minute 61. A timely local dispatch is not evidence of a timely arrival.

Save as `retry_window.py` and run `python3 retry_window.py`. The immutable operation and receiver deadline are supplied by the fixture, not by a model or a caller-provided expiry. In production the receiving service would have to enforce this property at its protected effect boundary using an authoritative clock and trusted operation data. This code intentionally models one operation and serial arrivals; it does not implement an authenticated or distributed receiver.

~~~python
from dataclasses import dataclass


@dataclass(frozen=True)
class Operation:
    key: str
    message: str
    deadline: int


class Receiver:
    def __init__(self, operation, retention=60):
        self.operation = operation
        self.retention = retention
        self.record = None
        self.sends = 0

    def arrive(self, key, message, now):
        if type(now) is not int or now < 0:
            raise ValueError("invalid fixture clock")
        if (key, message) != (self.operation.key,
                              self.operation.message):
            return "different_action"
        # This must be checked at the receiver, before the effect.
        if now >= self.operation.deadline:
            return "expired"
        # The service can discard its record after retention.
        if self.record is not None:
            accepted, receipt = self.record
            if now < accepted:
                raise ValueError("fixture time moved backwards")
            if now < accepted + self.retention:
                return receipt
        self.sends += 1
        self.record = (now, f"receipt-{self.sends}")
        return self.record[1]


op = Operation("booking-42-send", "confirmation-v1", 60)
receiver = Receiver(op)
assert receiver.arrive(op.key, op.message, 1) == "receipt-1"
assert receiver.arrive(op.key, op.message, 59) == "receipt-1"
assert receiver.arrive(op.key, op.message, 60) == "expired"
assert receiver.arrive(op.key, op.message, 61) == "expired"
assert receiver.arrive(op.key, "confirmation-v2", 59) == "different_action"
assert receiver.arrive("new-key", op.message, 59) == "different_action"
assert receiver.sends == 1

# The retry was dispatched in time but arrived too late.
delayed = Receiver(op)
assert delayed.arrive(op.key, op.message, 1) == "receipt-1"
assert delayed.arrive(op.key, op.message, 65) == "expired"
assert delayed.sends == 1

# Without the receiver deadline, acceptance after pruning
# can produce a different receipt for the same action.
unbounded = Receiver(Operation(op.key, op.message, 10_000))
assert unbounded.arrive(op.key, op.message, 1) == "receipt-1"
assert unbounded.arrive(op.key, op.message, 61) == "receipt-2"
assert unbounded.sends == 2
print("13 retry-window checks passed")
~~~

The last case illustrates a deliberately weaker contract. Passing the clock and key checks is not a guarantee that real mail was delivered, that a lookup is authorized or that a remote effect and its record are atomic. The fixture also assumes the retention period covers the original deadline and that the receiver checks it on the same trusted clock; shorter retention or an unknown acceptance/restart state needs a different policy.

The [Amazon Builders' Library discussion of idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) explains late arrivals and retention as design concerns. The [Stripe idempotency documentation](https://docs.stripe.com/api/idempotent_requests) distinguishes API versions and explains reuse of a pruned key in version one. Neither source promises that a particular mail service supports our fixture's deadline. Verify the API, queue expiry, lookup scope and receiver enforcement before using automatic retries. For the separate question of how much time a request has left across several calls, see [One Deadline for the Whole Request](/labs/ai-ready/engineering/one-deadline-for-the-whole-request/).

**Further reading.** The four handover habits adapt Girish Konda’s SAFE proposal from his AI Engineer talk, [Your Sub-Agents Are a Distributed System. Treat Them Like One](https://ainotes.us/summary/your-sub-agents-are-a-distributed-system-treat-them-like-one-girish-konda). It is a design heuristic, not a delivery guarantee. These examples are for practice. The original recording was not independently rechecked.

**Related:** [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Standard Agents](/labs/ai-ready/standard-agents/) · [ERP Agent Gateway](/labs/business-ai/erp-agent-gateway/).

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-30">2026-12-30</time><span>Reworked the spoken lesson around outcome evidence, operation identity, reconciliation and the worker/receiver boundary; retained the retry-window experiment.</span></li>
  <li><time datetime="2026-12-30">2026-12-30</time><span>Explained retention limits and delayed retries; added a local receiver-deadline comparison. No live provider tested.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a local Python exercise that rejects changed recipients and message versions under an old request key.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Started with what the learner will build, followed one confirmation through the app and worker, and showed the exact replay results.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the read-aloud lesson to follow a timed-out action through service status, safe retry, ownership, handoff and verification.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an offline Python replay so you can compare checking the original request with a blind retry and count the resulting sends.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Added a workshop confirmation example to show why a missing reply is not a reason to send again.</span></li>
</ul>
