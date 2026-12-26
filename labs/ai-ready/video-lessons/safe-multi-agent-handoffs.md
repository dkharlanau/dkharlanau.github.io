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
last_modified_at: 2026-12-24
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

An application sends an email. The connection breaks before it gets a response. Now the application tells you that the request has timed out. Would you send the email again?

I want to spend this episode on that question, because the answer affects much more than email. The same problem appears when we create an order through a web service, reserve a product, or ask another agent to make a change in a business system. We need to understand what we know about an operation before we decide to repeat it.

The boundary is between two pieces of software. One can finish its work and the other may never find out.

## The email that might already be on its way

Let's follow the organizer of a workshop. His name is Sam. The workshop starts tomorrow, and one participant contacts him because she can't find her confirmation email.

Sam opens her booking. Next to the confirmation he sees a timeout. It's tempting to ask the assistant to resend the email, especially if Sam has another fifty participants to help.

But look at that word from the point of view of the mail service. Imagine it received the request, stored the message, and submitted it for sending. Then, just as the service was returning its response, the network connection broke.

The booking application has been waiting for an answer. At some point, it stops waiting. From its side, all it can establish is that an answer did not arrive in time.

Now imagine a second possibility. The connection broke before the request reached the service. The booking application has exactly the same timeout, even though this time no message was sent.

That's the tricky part. We have two different events in the outside world, but one observation inside the application. The software that received the timeout cannot distinguish them from that observation alone. Giving the message to a more capable language model won't reveal which event occurred.

There is a useful term for the approach we need here: reconciliation. We bring together what our application recorded and what the receiving service knows about the operation. Only then can we choose the next step.

## Decide who gets to act

To do that, we have to prepare before the first send.

The booking application should create an identifier for the particular operation, store it and use it when submitting the request. Let's say we have booking forty-two, and we need to send a confirmation. Later, we might send the same person a separate message with joining instructions. Both belong to booking forty-two, but they are two distinct operations. They need different references.

On the other hand, if we submit another attempt at the original confirmation, that attempt belongs to the original operation. We keep the same reference and the same intended recipient and message. We can store references to the approved inputs securely rather than copying private email addresses into a general log.

The job of contacting the mail service can be assigned to a worker. A worker is simply a program that takes a recorded job and performs its work, possibly in the background while Sam is looking at another screen.

If the call times out, I would have the worker look up the original operation, provided that the mail service offers a suitable lookup and the worker has access to it.

We might discover that the mail service recorded the send. In that case, we don't need an extra submission just to recover the missing reply. We still can't promise Sam that the participant received or opened her email.

We might discover that the message is still waiting in the provider's queue. Then we can check again later, within a reasonable limit. Or the provider could confirm that the message was rejected before sending. Now we have a different situation: somebody can correct the problem and decide whether another attempt is justified.

And what if we cannot find the operation? A record might not be visible yet, or our lookup might be using the wrong account. Unless the provider's contract gives us a reliable guarantee about that situation, we have to treat it as unknown.

There's another tool engineers often use for this type of problem. It's called an idempotency key. I find it helpful to compare it to a receipt at a collection desk. If you show the same receipt twice, the desk should recognize that you came back for the same thing, instead of giving you a second parcel.

In software, the receiving service needs to recognize that key and handle repeated submissions according to its own contract. Some APIs support this, with rules about the allowed time window and how the inputs must match. Others don't. A key we write in our own database does not magically make a different service safe to call again.

That distinction is important when we integrate an agent with business software. The integration developer needs to find out what the target API actually guarantees. The model cannot invent that guarantee.

## What the next person needs to hear

Let's return to Sam. There's another participant waiting for an answer, and our worker has finished its investigation. It could return a simple yes or no, but that would hide an important possibility: it might have been unable to establish what happened.

I would make the handoff preserve the operation reference and the outcome. For this case, there are four useful states. The send was recorded, it is pending, it was rejected, or the outcome is unknown. In a production service, I would also distinguish accepted for processing from an actual send, and use the more precise states provided by the mail service.

Suppose another worker picks up the same case before the first worker has finished. You could ask both language models to coordinate, but I would solve ownership in the application. A local job lock can prevent two local workers from submitting at the same time. It tells us nothing about whether a call that already left our application had an effect. The provider's evidence and its rules for repeated operations remain important.

Now, where does our language model fit? It can read the participant's message and understand that she is asking where her confirmation is. It can turn the investigation result into a friendly explanation for Sam. If nobody managed to verify the original send, the assistant can say that the confirmation request timed out, and that there hasn't been a second submission. Sam then knows that he has a decision to make.

One subtle point: if the participant has changed her email address, we cannot quietly send a different message under the original key. We would have to make a new decision about a new intended operation. Otherwise, even a receipt from the first send could be misunderstood as proof that the new address received it.

The model can help explain that situation. The application owns the operation reference, validates the intended action and enforces the rules for when another submission is allowed.

## One thing to try

We can reproduce the interesting part of the problem in a small Python exercise. We create a pretend mail service that records a send but does not return the expected reply. The local worker receives a timeout. We can inspect both sides separately, which is exactly what makes this a useful experiment.

Run the worker once with the original lookup and check how many sends the service recorded. Then let it submit again without checking. The difference is visible in the count.

There's one more test that I wouldn't leave out. Deny the worker access to the status lookup. Our test can still inspect the pretend service to confirm what really happened; the worker cannot. We should not allow the worker to use that privileged information. It should report that the outcome is unknown.

Now imagine that this was a sales order created through a business API rather than an email. An accidental second message may annoy a customer. An accidental second order could have financial consequences. You'd want to think about the external system's exact rules for recognizing operations and about who is authorized to resolve an uncertain outcome.

So next time you design a retry, start with this question: did the action fail, or did we fail to receive the answer? Those are not the same thing.

The practice exercise for this episode lets you see the difference directly, without sending anyone an email. Try explaining the two possible histories of the request to a colleague. If the same timeout appears in both, ask them what additional evidence would justify another submission.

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

Suppose Sam changes the address on booking 42 while the first send is still unconfirmed. A colleague suggests trying again with the original request key and the new address. Would you allow it?

Not as a retry. The key identifies one action with one set of inputs. If you change the address, you cannot rely on a guarantee for repeating the same action. The app should keep the first outcome open and have the authorized owner decide whether to start a new send with a new reference. In a real implementation, save the message version and an internal recipient reference with the request so the worker can detect that the inputs have changed. Avoid putting raw addresses or message text in a general-purpose application log. That comparison is a release check for the production design, not behavior implemented by this mock.

### Run the changed-address check
{: #retry-the-same-action }

**A retry repeats the same action. It does not edit it.** If the worker reads the latest booking before every attempt, changing Sam's address halfway through can change where the confirmation goes. The identifier has not changed, but the action has. Keep the agreed recipient and message version with the original request. Let the service that records the action compare those values, rather than asking the language model whether the two requests sound similar.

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

**Further reading.** The four handover habits adapt Girish Konda’s SAFE proposal from his AI Engineer talk, [Your Sub-Agents Are a Distributed System. Treat Them Like One](https://ainotes.us/summary/your-sub-agents-are-a-distributed-system-treat-them-like-one-girish-konda). It is a design heuristic, not a delivery guarantee. These examples are for practice. The original recording was not independently rechecked.

**Related:** [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Standard Agents](/labs/ai-ready/standard-agents/) · [ERP Agent Gateway](/labs/business-ai/erp-agent-gateway/).

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a local Python exercise that rejects changed recipients and message versions under an old request key.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Started with what the learner will build, followed one confirmation through the app and worker, and showed the exact replay results.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the read-aloud lesson to follow a timed-out action through service status, safe retry, ownership, handoff and verification.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an offline Python replay so you can compare checking the original request with a blind retry and count the resulting sends.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Added a workshop confirmation example to show why a missing reply is not a reason to send again.</span></li>
</ul>
