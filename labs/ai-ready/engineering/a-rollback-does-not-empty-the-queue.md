---
layout: default
title: "A Rollback Does Not Empty the Queue"
description: "Twelve AI replies are queued after rollback and three were sent. Separate drafts, unknown deliveries and customer corrections before restarting the worker."
permalink: /labs/ai-ready/engineering/a-rollback-does-not-empty-the-queue/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-18
last_modified_at: 2026-12-27
review_method: "Editorial review, Temporal and SQLite documentation, six retained and 50 additional local checks. No model or delivery service ran."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "handle queued AI drafts after rolling back a release"
career_impact: mapped
career_skills: [ai-agents-mcp, ai-evaluation]
hide_global_cta: true
tags: [ai, engineering, release, queues]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--a-rollback-does-not-empty-the-queue.json"
semantic_links:
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
  - type: "same_domain"
    title: "AI Engineering 01–03 · What can the assistant prove?"
    url: "/labs/ai-ready/engineering-course/foundations/"
  - type: "same_domain"
    title: "AI Engineering 10–12 · Would you approve the pilot?"
    url: "/labs/ai-ready/engineering-course/production/"
  - type: "same_domain"
    title: "AI Engineering 07–09 · The scanner lost its reply. What now?"
    url: "/labs/ai-ready/engineering-course/reliable-systems/"
# ai-discovery-managed:end
---
# A Rollback Does Not Empty the Queue

**A rollback must control work that is already in progress, not only the version that receives new requests.** The problem is especially important in an AI application because generating an answer and deciding whether it can be used are often separate steps.

Take a customer service desk that helps people when a delivery is late. The adviser opens a case, checks the order and carrier information, and prepares a reply. An AI assistant can reduce the typing by reading the evidence and drafting the message. It does not have permission to invent a date or change the order. An adviser must review the proposed message before it is sent.

On Monday a team releases a new prompt. The system runs several hours before the team discovers that some drafts contain delivery dates that the carrier never confirmed. The release is withdrawn, and new requests use the previous version. An hour later, an adviser sees another reply with an unsupported delivery date. Has the rollback failed?

Possibly, but we should first find out when that draft was created. A worker may have generated it while the faulty release was still active. The text was saved and was waiting for review. The worker that built it may no longer be running, but the result is still in the database. The team has changed the software that produces new work. It has not yet decided what to do with the work that software produced earlier.

This distinction is one of the reasons why I would design the agent runtime, or harness, separately from the prompt. The harness controls the steps around a language model. It has to record what produced an answer, check the conditions under which the answer can be used, and control the transition to any action. The model itself cannot be the authority that decides whether its release has been withdrawn.

## Follow the work, not just the deployed program

In our example, a queue allows the desk to accept more requests than the AI service can process immediately. The queue stores a unit of work, such as the case number and a reference to the information needed to prepare the draft. A worker is a process that reads that unit, performs the task and records a result. The worker can call a model, ask an authorised order service for facts and then assemble the draft.

The adviser does not need to wait at the computer until this happens. A review screen reads completed drafts from a store. The adviser sees the proposed reply, the relevant order facts and an approval control. The approval is recorded in the application. An outbound service later sends the approved message.

There are several points where work can wait. It can wait before the model runs. It can wait after a model returns. It can wait for a human to review it. It can also wait after approval but before the outbound service sends the reply. All of these delays can cross the moment when a release changes.

For a normal upgrade, we might keep an older workflow running until it finishes. The new workflow gets new requests, while the older one preserves the assumptions under which it started. Workflow engines such as Temporal support arrangements in which existing executions can remain tied to an earlier worker version. This helps when a change in workflow code would otherwise make an existing execution incompatible. It does not decide whether a questionable customer reply is acceptable.

A planned upgrade and a withdrawal for a known defect are different decisions. If the newer prompt produces unsupported claims, allowing it to finish everything because it started earlier is not necessarily acceptable. The application may need to prevent results from that version from progressing. It may also need to quarantine earlier results which were completed before the problem was noticed.

## Give a draft a history of its own

What makes the new and old versions different? We might have changed only the prompt, but an AI release can include several other elements. The model version, system instructions, tool contracts, business-rule configuration and validation code can all affect the result. I would record an immutable identifier for the tested combination. A version name displayed by the deployment dashboard is not enough if that name can refer to a different combination tomorrow.

The runtime should attach the actual release identifier to the draft, rather than asking the model to tell us what produced it. It should also keep the case reference and the version of the delivery evidence it used. Where appropriate, a digest can identify the exact message that the adviser reviewed. A digest is a small value calculated from the content. If the content changes, we can calculate it again and detect that mismatch. This is useful for binding an approval to a particular draft, not for proving that the evidence is true.

A new draft does not inherit the approval given to an old one. Even if the customer and order are the same, the dates or the message can now differ. If the former draft was approved before the defect was discovered, that approval does not make the withdrawn release acceptable again. The application needs a way to hold the item, obtain current information, prepare a replacement if appropriate and ask for a new review.

Think about a second kind of change. The prompt itself remains approved, but the carrier has updated the delivery information. The original draft was correct when the adviser saw it. By the time the sending step runs, the evidence is no longer current. We have no reason to withdraw the whole AI release in this case. We need to hold that individual draft and get a current reading. Recording both the release and the evidence version lets the application handle these two problems separately.

## Put the decision where the action begins

The easiest place to add a check is the review screen. When a draft from the withdrawn version appears, the screen can show that it needs new review. That is useful, but it is not enough. The adviser might have opened the draft minutes before the withdrawal. The browser may still show a green approval button. We cannot depend on all open windows refreshing at exactly the same time.

A server-side check is needed when the application accepts the approval and again when it makes the message eligible for sending. The reviewer has approved particular content under particular facts. At the final transition we should be able to establish that the release is allowed, the evidence remains applicable, the approved content matches the queued content, and the action has not already started. The policy itself can be implemented with ordinary code and a version registry maintained by authorised operators. We do not need another agent to judge whether a retired version may be released.

A challenge remains. The service might perform the check and then wait for a write to the database. In that gap the operator could withdraw the version. This is a race: two operations overlap, and the order in which they take effect changes the outcome. A check that was correct a moment earlier does not necessarily make the following write valid.

For our small local exercise, I put the release registry, approvals and outbound intents in one SQLite database. An intent is a durable record of an action the system plans to perform. We use a write transaction to decide whether to create it, and the operator's withdrawal also uses a write transaction in that same database. This creates a clear order between the withdrawal and the creation of a new intent. If the withdrawal takes effect first, the later attempt to queue the affected draft must fail. If the intent was created first, it still has to pass the next check when the outbound service claims it.

This is related to the transactional outbox pattern. With an outbox, the application saves the appropriate business change and a message to be delivered in a local transaction. A separate process handles transport. Our exercise uses this idea for the approval boundary. It does not make a database transaction part of an external email service. The transaction can ensure that the local intent is recorded correctly, but it cannot guarantee that an outside message was or was not delivered.

<figure>
  <img src="/assets/img/learning/ai-engineering/rollback-two-doors.svg" width="480" height="420" loading="lazy" decoding="async" alt="Routing directs new work to version one; versioned drafts wait for approval and local intent; the claim gate checks the allowed release, evidence and approved content. Invalid pending intents are held; previously claimed, unknown or sent intents need reconciliation.">
  <figcaption>Routing and the action boundary are separate controls. A committed local claim does not prove delivery.</figcaption>
</figure>

## What can still happen after the system says stop?

Now consider a sending worker. It reads an approved message, claims it and starts contacting the external provider. One second later, the operator withdraws the AI release. Can we guarantee that the message will not reach the customer?

Not from our local database alone. The worker may already have made an external request. The provider could have accepted it without returning a response yet. A cancellation flag in our database cannot travel backward in time and undo an accepted action. Holding a draft that has never been sent is very different from dealing with a message whose delivery outcome is unknown.

We need a minimum set of states. Work that has not started sending may be held or reviewed again. A claimed intent means that the system authorised a sending worker to start that particular attempt. It is not proof that delivery succeeded. If the worker disappears, the intent remains visible for investigation. A confirmed delivery needs a different response, since the customer may already be acting on it. If the result is unknown, reconciliation is the next step rather than blind repetition.

Reconciliation means matching our local record with evidence at the receiving service. A stable attempt identifier can help correlate records. Some services support idempotency keys, which can allow a repeated request to result in one effect when the documented conditions are satisfied. We must verify those conditions for the specific service. If it provides neither an appropriate duplicate-control contract nor a reliable delivery lookup, the safest response to an uncertain outcome may involve a person. Retrying just because a timeout occurred might send two different promises to the same customer.

Here is the practical value of separating the stages. The operator wants to know whether the faulty release is still producing new work, whether its existing drafts can still reach an adviser, and whether previously authorised messages have been delivered. Those are three different questions. Showing a single indicator labelled "rollback complete" hides the distinction.

## How I would rehearse the withdrawal

We can begin with a local program before involving an LLM, a queue service or a production email system. Create two release versions, save a few prepared drafts and approve their exact contents. Withdraw the problematic version and follow both orders of operation: withdrawal before the creation of an outbound intent, and withdrawal after an intent has been created but before it is claimed.

The result should not depend on remembering to remove every bad draft immediately. The application consults the authoritative version record at every controlled action boundary. A worker coming back after the withdrawal may still save a draft for investigation, as long as that record cannot escape the quarantine. We can decide later what needs regeneration, what needs human review and what should be deleted under the retention policy.

I also want to deliberately change a draft after it has been approved. The sending step must refuse it because the approval was tied to a different message. Then change the applicable carrier information instead of the release version. Again, the draft should not advance, but the reason is different. These tests help us identify which control is missing rather than merely show that something was blocked.

If an outbound intent has already been claimed before the withdrawal, the runbook should tell an operator what information to look for and which team is responsible for the decision. The exercise holds these intents for reconciliation and does not simulate sending. For an actual enterprise system, I would include the case identifier, release identifier, evidence reference and outbound attempt identifier in the operational trace. Do not log the full customer message or private order data unless the access and retention requirements permit it. A trace helps us understand the order of events; the provider's receipt or reconciliation process is still needed to establish delivery.

The simplest implementation might be an application with a database and a worker, not a sophisticated agent platform. Choose a workflow engine when there are real long-running tasks, failures to recover and multiple independently deployed workers. Whichever tools we choose, the business decision is the same.

The mental picture I use is two doors. Routing controls the entrance, where new requests begin. The release gate controls the exit, where a result becomes usable or an action can start. A rollback that closes only the entrance leaves the old work moving toward the exit. We need to account for what is already between them, then verify the effects that may already have passed through.

## After listening: roll back with work still in the queue

[Can you rerun a batch of fifteen replies?](/decisions/#rollback) Twelve still appear in the queue and three have reached customers. Pause the sender before counting. Suppose the delivery log shows that a worker also claimed one of those twelve and lost the response. The queue still lists it. How many drafts can you safely regenerate?

| Distinct replies | What the evidence shows | Next action |
|---|---|---|
| 11 | No send attempt, original inputs available | Quarantine the old drafts. Recheck the inputs and regenerate only through the approved workflow. |
| 1 | A send attempt with an unknown outcome | Hold this reply and reconcile the delivery ID with the provider. |
| 3 | Delivery confirmed | Review the customer impact and decide whether a correction is due. |

**Check the count.** Eleven plus one plus three accounts for all fifteen replies. If the provider confirms delivery of the disputed reply, move it to the delivered group. You now have four customer outcomes to review and still only eleven candidates for regeneration. The [timeout example](/atlas/concepts/idempotency/) explains why a missing acknowledgement makes replay risky.

**When to use it.** Use the release check when work can outlive a deployment. If a request and its review finish together and nothing waits for later, a separate queue guard may add no value.

**Practice.** Download [the Python exercise](/assets/examples/ai-queued-rollout/queued_rollout.py). Run `python3 queued_rollout.py` with Python 3.10 or later. Compare the new request's version with the version recorded on a queued draft. Predict what happens for an older draft, a faulty draft that has not reached the adviser, a draft with no version, and a reply that has already been sent. Then remove the check for withdrawn versions. The faulty queued draft will pass even though routing is back on the old version.

**Constraints.** The example checks one transition without concurrency or external systems. In a real workflow the check and release must be coordinated so an operator cannot withdraw a version in the gap between those steps without the release logic noticing. If sending already started and its outcome is unknown, reconcile the send first; do not blindly prepare and send a second reply. This exercise cannot prove that a real queue is drained or that a message was delivered.

[Temporal's workflow versioning documentation](https://docs.temporal.io/develop/typescript/workflows/versioning) describes how existing workflows can continue on a pinned version while new ones are routed elsewhere. The draft release check in this exercise is a separate application rule, not a feature claimed for Temporal.

### Recheck the work before creating and claiming a local intent

Save the following as `rollback_gate.py` and run `python3 rollback_gate.py` with Python 3.11 or newer. It uses Python's standard SQLite library and a temporary database. The actual release and evidence fields are prepared fixture values. They represent already established facts rather than a live model version or an authenticated external carrier reading.

The program separates a draft, a reviewed digest, an approved local outbound intent and a worker's claim. An operator can withdraw a release through a second connection to the same database. SQLite `BEGIN IMMEDIATE` starts a write transaction before the application's guarded read and write. A test checks that a competing writer cannot withdraw a release while the first write transaction is active. The competing operation then retries after that transaction commits. The two operations are therefore ordered locally. We do not test distributed locking or transport.

~~~python
"""Local approval and outbound-intent exercise. No delivery service is called."""
import sqlite3
import tempfile
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path

SCHEMA = """
CREATE TABLE releases (id TEXT PRIMARY KEY, allowed INTEGER NOT NULL);
CREATE TABLE cases (id TEXT PRIMARY KEY, evidence TEXT NOT NULL);
CREATE TABLE drafts (
    id TEXT PRIMARY KEY, case_id TEXT NOT NULL,
    release_id TEXT NOT NULL, evidence TEXT NOT NULL, body TEXT NOT NULL
);
CREATE TABLE approvals (draft_id TEXT PRIMARY KEY, digest TEXT NOT NULL);
CREATE TABLE intents (
    case_id TEXT PRIMARY KEY, draft_id TEXT NOT NULL, digest TEXT NOT NULL,
    state TEXT NOT NULL
);
"""

def connect(path):
    c = sqlite3.connect(path, isolation_level=None, timeout=0)
    c.row_factory = sqlite3.Row
    return c

@contextmanager
def write(c):
    # Acquire a write transaction before reading state to be changed.
    c.execute("BEGIN IMMEDIATE")
    try:
        yield
        c.execute("COMMIT")
    except BaseException:
        c.execute("ROLLBACK")
        raise

def digest(d):
    # Bind the review to all the sample fields, not just the displayed words.
    import json
    payload = json.dumps([d[k] for k in
                          ("id", "case_id", "release_id", "evidence", "body")],
                         ensure_ascii=False, separators=(",", ":"))
    return sha256(payload.encode()).hexdigest()

def eligible(c, draft_id):
    d = c.execute("SELECT * FROM drafts WHERE id=?", (draft_id,)).fetchone()
    if d is None:
        return None
    r = c.execute("SELECT allowed FROM releases WHERE id=?",
                  (d["release_id"],)).fetchone()
    e = c.execute("SELECT evidence FROM cases WHERE id=?",
                  (d["case_id"],)).fetchone()
    if r is None or r["allowed"] != 1 or e is None or e["evidence"] != d["evidence"]:
        return None
    return d

def approve(c, draft_id, reviewed_digest):
    # A trusted UI gives us the digest the authorised adviser actually reviewed.
    with write(c):
        d = eligible(c, draft_id)
        if d is None or digest(d) != reviewed_digest:
            return "hold"
        c.execute("INSERT OR REPLACE INTO approvals VALUES (?,?)",
                  (draft_id, reviewed_digest))
        return "approved"

def reviewed(c, d):
    a = c.execute("SELECT digest FROM approvals WHERE draft_id=?",
                  (d["id"],)).fetchone()
    return a is not None and a["digest"] == digest(d)

def queue(c, draft_id):
    with write(c):
        d = eligible(c, draft_id)
        if d is None or not reviewed(c, d):
            return "hold"
        prior = c.execute("SELECT state FROM intents WHERE case_id=?",
                          (d["case_id"],)).fetchone()
        if prior is not None:
            return "existing intent: inspect"
        # One local intent per case; replacements require a separate reviewed workflow.
        c.execute("INSERT INTO intents VALUES (?,?,?,?)",
                  (d["case_id"], d["id"], digest(d), "pending"))
        return "queued"

def withdraw(c, release_id):
    with write(c):
        c.execute("UPDATE releases SET allowed=0 WHERE id=?", (release_id,))

def claim(c, case_id):
    with write(c):
        i = c.execute("SELECT * FROM intents WHERE case_id=?", (case_id,)).fetchone()
        if i is None:
            return "no intent"
        if i["state"] in ("claimed", "unknown", "sent"):
            return "reconcile delivery"
        if i["state"] != "pending":
            return "hold"
        d = eligible(c, i["draft_id"])
        if (d is None or d["case_id"] != case_id
                or not reviewed(c, d) or digest(d) != i["digest"]):
            c.execute("UPDATE intents SET state='held' WHERE case_id=?", (case_id,))
            return "hold"
        c.execute("UPDATE intents SET state='claimed' WHERE case_id=?", (case_id,))
        # Only a local decision that the worker may start. No external call.
        return "claimed"

def verify(path):
    c = connect(path)
    c.executescript(SCHEMA)
    operator = connect(path)  # a second, independent database connection
    c.executemany("INSERT INTO releases VALUES (?,?)", [("v1",1),("v2",1)])
    def draft(case, version="v1", evidence="e1", body="Carrier date unavailable"):
        c.execute("INSERT INTO cases VALUES (?,?)", (case, evidence))
        c.execute("INSERT INTO drafts VALUES (?,?,?,?,?)",
                  (case+"-d",case,version,evidence,body))
        return case+"-d"
    def shown(d):
        return digest(c.execute("SELECT * FROM drafts WHERE id=?", (d,)).fetchone())
    def state(case):
        row = c.execute("SELECT state FROM intents WHERE case_id=?", (case,)).fetchone()
        return row["state"] if row else None
    checks = 0
    def eq(actual, expected):
        nonlocal checks
        assert actual == expected, (actual, expected)
        checks += 1

    normal = draft("normal")
    eq(queue(c, normal), "hold")
    eq(approve(c, normal, shown(normal)), "approved")
    eq(queue(c, normal), "queued")
    eq(queue(c, normal), "existing intent: inspect")
    eq(claim(c, "normal"), "claimed")
    eq(claim(c, "normal"), "reconcile delivery")
    eq(state("normal"), "claimed")
    eq(claim(c, "missing"), "no intent")

    # Approval from an open browser must not approve different content.
    changed = draft("changed")
    old_digest = shown(changed)
    c.execute("UPDATE drafts SET body='Unconfirmed Friday' WHERE id=?", (changed,))
    eq(approve(c, changed, old_digest), "hold")
    eq(queue(c, changed), "hold")
    eq(approve(c, changed, shown(changed)), "approved")
    eq(queue(c, changed), "queued")
    c.execute("UPDATE drafts SET body='Unconfirmed Thursday' WHERE id=?", (changed,))
    eq(claim(c, "changed"), "hold")
    eq(state("changed"), "held")

    # A new review of altered content still cannot reuse the old intent.
    revised = draft("revised")
    eq(approve(c, revised, shown(revised)), "approved")
    eq(queue(c, revised), "queued")
    c.execute("UPDATE drafts SET body='New wording' WHERE id=?", (revised,))
    eq(approve(c, revised, shown(revised)), "approved")
    eq(claim(c, "revised"), "hold")

    revoked = draft("revoked")
    eq(approve(c, revoked, shown(revoked)), "approved")
    eq(queue(c, revoked), "queued")
    operator.execute("DELETE FROM approvals WHERE draft_id=?", (revoked,))
    eq(claim(c, "revoked"), "hold")
    eq(state("revoked"), "held")

    stale = draft("stale")
    eq(approve(c, stale, shown(stale)), "approved")
    eq(queue(c, stale), "queued")
    operator.execute("UPDATE cases SET evidence='e2' WHERE id='stale'")
    eq(claim(c, "stale"), "hold")
    eq(state("stale"), "held")

    missing = draft("missing-release", version="unknown")
    eq(approve(c, missing, shown(missing)), "hold")
    eq(queue(c, missing), "hold")

    # The two transaction orderings.
    unqueued = draft("unqueued", version="v2")
    pending = draft("pending", version="v2")
    started = draft("started", version="v2")
    for d in (unqueued,pending,started):
        eq(approve(c, d, shown(d)), "approved")
    eq(queue(c, pending), "queued")
    eq(queue(c, started), "queued")
    eq(claim(c, "started"), "claimed")

    # SQLite prevents a second writer while the first write transaction holds its lock.
    with write(c):
        try:
            withdraw(operator, "v2")
        except sqlite3.OperationalError as e:
            eq(e.sqlite_errorcode, sqlite3.SQLITE_BUSY)
        else:
            raise AssertionError("second writer unexpectedly succeeded")
    withdraw(operator, "v2")
    eq(queue(c, unqueued), "hold")
    eq(state("unqueued"), None)
    eq(claim(c, "pending"), "hold")
    eq(state("pending"), "held")
    eq(claim(c, "started"), "reconcile delivery")
    eq(state("started"), "claimed")
    eq(queue(c, started), "hold")
    eq(approve(c, unqueued, shown(unqueued)), "hold")

    late = draft("late", version="v2")
    eq(approve(c, late, shown(late)), "hold")
    eq(queue(c, late), "hold")
    # The withdrawn release does not block known-good work.
    good = draft("good")
    eq(approve(c, good, shown(good)), "approved")
    eq(queue(c, good), "queued")
    eq(claim(c, "good"), "claimed")

    # Prepared provider-outcome states, NOT actual delivery proof.
    operator.execute("UPDATE intents SET state='unknown' WHERE case_id='started'")
    eq(claim(c, "started"), "reconcile delivery")
    operator.execute("UPDATE intents SET state='sent' WHERE case_id='started'")
    eq(claim(c, "started"), "reconcile delivery")
    c.close()
    operator.close()
    print(f"{checks} local rollback-gate checks passed.")

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        verify(Path(tmp)/"release.sqlite")
~~~

**Expected result:** all 50 local checks pass. An unapproved draft does not create an intent. Changed content or evidence prevents a pending intent from being claimed. A withdrawn version cannot acquire new approval or queue a draft, and a pending intent from it is held before the claim. A previously claimed, unknown or sent intent needs reconciliation, not another outbound request. Known-good work still moves forward.

**Challenge:** remove the allowed-release check from the eligibility function and run again. The test which queues a draft after its release is withdrawn must fail. Remove the comparison with the digest already saved on the outbound intent. In the exercise, a second approval of altered content must not silently replace the earlier intent. Finally, remove the early write lock by changing `BEGIN IMMEDIATE` to `BEGIN`. The deliberate competing-writer test should fail, demonstrating why a read followed by an unprotected write is not the same design.

**Boundaries:** the exercise tests a single database and two connections, with known fixture input. It assumes that the review UI and operator are authorised, that any external evidence version is established correctly, and that the outbound intent is the path an actual sending worker uses. It is not a multi-worker load benchmark, a receipt verification, a claim that an external send can be cancelled, or an exactly-once delivery guarantee. The one-intent-per-case rule deliberately requires a separate reviewed requeue process for replacements, even after a held intent. The exercise does not implement that replacement workflow.

**References and next steps.** [SQLite transactions](https://www.sqlite.org/lang_transaction.html) describe immediate write transactions and the single-writer boundary. [Microsoft's transactional outbox explanation](https://learn.microsoft.com/en-us/power-platform/architecture/reference-architectures/transactional-outbox-pattern) separates durable local change from external delivery and explains why consumers need duplicate controls. The [Temporal worker deployment documentation](https://docs.temporal.io/production-deployment/worker-deployments) describes pinned workflow versions; the application-specific approval and withdrawal gate here remains separate. Read [Before You Ask an AI Agent to Try Again](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/) for recovery after a lost reply, and [Follow One Request Before You Change the Model](/labs/ai-ready/engineering/observability/) for the trace boundary.

**Next:** [Return to Module 4](/labs/ai-ready/video-lessons/#4-engineering-productivity-and-real-adoption).

## Update log

- 2026-12-27 · Added a 15-reply recovery exercise with one uncertain delivery.
- 2026-12-26: Expanded the spoken explanation of withdrawal, approval binding and action recovery; retained the original six cases and added a local SQLite approval and intent gate, 50 checks and a diagram.
