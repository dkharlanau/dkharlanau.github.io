---
layout: course-lesson
title: "The Agent Was Fine. The Platform Failed."
description: "Follow one report through an LLM, agent, worker and save hook. Use Python and SQLite to see what a second worker can recover after a stop."
permalink: /labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-30
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review harness versus runtime/control-plane responsibilities and four recovery cases; vendor experience remains attributed. Original talk and transcript were not independently rechecked in this pass; public AWS outbox and PostgreSQL queue-selection documentation reviewed, local durable admission and delivery-retry practice added; no live SAP, broker or vendor experiment claimed."
search_intent: "reliable enterprise agent platform sandbox state and recovery"
last_modified_at: 2026-12-30
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [delivery-cicd, delivery-observability, ai-security]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--agent-platform-beyond-model-harness.json"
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
    title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
    url: "/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/"
  - type: "same_domain"
    title: "One Changed Cell, One Defensible Decision"
    url: "/labs/ai-ready/video-lessons/evidence-for-every-data-cell/"
  - type: "same_domain"
    title: "Three Graphs Behind a Dependable Agent"
    url: "/labs/ai-ready/video-lessons/graph-engineering-execution-context/"
# ai-discovery-managed:end
---
# The Agent Was Fine. The Platform Failed.

**A reliable agent platform must be able to recover a result without letting an obsolete worker change it.** The principle is to keep the durable job state and permission to complete separate from the program that is doing the work.

Before we look at a failure, let us build a mental picture of the system. A language model, or LLM, interprets a request and may suggest a tool. The agent is the application that manages this reasoning process. Its harness connects the model to the tools, instructions and controls that surround it. A worker is the process that actually runs the assigned task. It can run this agent or a much simpler program. We need these distinctions because changing the model cannot repair a fault in the mechanism that assigns or saves a job.

When work takes time, the application needs a place to keep track of it. A job store holds a durable record, meaning that it survives the end of one worker process. A queue identifies work awaiting processing. The dispatcher is responsible for making it available to a worker. A scheduler can decide when work is eligible to start, based on such things as priority and available resources. These roles can be implemented in one program; they do not necessarily need separate servers.

A hook is code that the application calls at a defined moment. We will use one to save a result after a calculation. A lease is a temporary claim to perform a job. If the lease expires, another worker may be given the work. Fencing means that a receiving service refuses changes from an attempt that is no longer current. It does not mean that the old process has disappeared. A job can have more than one attempt, but only a current, authorized attempt should be allowed to finish it.

The important question is what survives interruption and who can make the next change. Let us put these parts together.

<figure>
  <img src="/assets/img/articles/agent-durable-dispatch-boundary.svg" alt="The application commits the job record and outgoing notice together. A relay sends the job ID to a queue. A dispatcher uses the job store to claim an attempt; the worker runs the agent and tools, and a save hook conditionally writes the result. A repeated message goes through the claim again rather than granting another attempt." width="440" height="680" loading="lazy" decoding="async">
  <figcaption>Keep an accepted job, its dispatch signal and permission to complete distinct. The job store owns the durable status.</figcaption>
</figure>

## The problem: a good answer can disappear

A sales analyst asks an assistant to compare two monthly reports. April shows a hundred and twenty-eight units, May shows a hundred and seventeen. May is down by eleven.

The worker finishes the calculation, but its process stops before the answer reaches the browser. After refreshing the page, the analyst still sees Running. Where would you look first? A better prompt could improve a calculation or an explanation, but it cannot recover a result that was never saved. We need to know which part of the platform last recorded reliable information about this task.

## Where the LLM, agent and worker fit

The analyst selects a product and two report versions. If this is a chat interface, the LLM can help interpret the request, and the agent harness can confirm the references and control the tool calls. The actual subtraction can be ordinary code. A form with explicit selections may not require a model at all.

Before the application says that the request has been accepted, I would store a job ID, the selected report versions and its initial state. A browser click is not the same thing as a durable acceptance. The application can return the job ID so that a refresh finds the same comparison. A later correction to May's report changes the inputs for a different job; it should not silently change the original calculation.

Now consider a platform in which a separate message broker carries job IDs to the workers. It may be useful when many tasks are waiting or several services need to react to an event. The broker is not necessarily the authority on the business state of the job. In our design, the job store remains that authority.

There is a surprisingly easy failure to overlook. The job is saved, and the application stops before it sends the notification to the queue. The analyst already has a valid job ID. Nobody starts the work. An automatic retry of the calculation cannot help, because no worker has been told about this job in the first place.

For a small application, the dispatcher can periodically look for eligible jobs directly in the database and claim one. That avoids the need to maintain a separate queue. If we do choose a separate broker, one useful pattern is a transactional outbox. The application writes a job record and a small outgoing message in the same database transaction. A separate relay reads committed outgoing messages and sends them to the broker. If the application stops before that happens, the notice is still waiting to be delivered.

A relay can also stop after sending but before recording that the broker accepted its message. It may then send the same notice again. We should design the worker to look up and claim the existing job, not create a new job because a notification arrived. The transport of the message and the right to start work are separate decisions.

We can now follow the report through the worker. The platform gives it an attempt to run, and the worker obtains the pinned reports and calculates the difference. If the job is already completed, the application can return the saved result. The same reasoning applies whether that calculation was performed by an LLM-assisted workflow or a Python function.

For a larger shared platform, quotas limit the resources one caller can consume; isolation controls which tools and data a job may access. Observability lets the operator distinguish an accepted job still waiting to be dispatched from one that is running, one with a saved result, and one whose reply was lost. None of these controls needs to be delegated to a language model. This is why I would start with the promise the application must make to the user, not with the choice of an agent framework.

## What the hook saves

Now let's return to our little comparison. The worker has just calculated minus eleven. Before it announces that the job is complete, it calls a function named after compare.

This is our save hook. It keeps the responsibility for recording a result separate from the calculation itself.

For this worker, the after-compare hook receives the job identifier and the result. It opens the database and saves the value, then changes the job's state to completed as part of the same transaction.

Why do these two writes need to be related? Suppose the worker first marks the job completed and then saves the value. If it stops between those steps, the person opening the job sees a completed result that doesn't exist.

If we reverse the writes, we could have a saved value but the job still looks pending. Another process might then repeat the work unnecessarily.

A database transaction is a way to make related changes take effect as a unit. Here it should ensure that another process reads either the previous waiting state or the completed state with its result. The event that tells the browser about completion can be sent after this durable write, but that notification is a separate operation.

Think about the difference between a hook and a recovery guarantee. A hook doesn't automatically run after a process has been killed. If the program stops just before invoking it, the hook hasn't saved anything. Recovery depends on the durable state which the next process can actually read.

Let's try that in the local exercise. Stop the worker immediately before the hook. The saved job remains waiting, with no stored result. A new worker can read the original job references and repeat the calculation.

Move the stop to just after the transaction. The browser might not have received the response, but another worker can inspect the database and see that the result is already saved. It can return minus eleven without computing again.

This is a useful way to design a hook in real code. Define what event triggers it, which arguments it receives, what it needs to save, and what the application does if it fails. We can then test the component separately. A prompt that asks an agent to remember its answer would not provide the same guarantee when the process restarts.

Our first local practice follows a single job path. It shows what another worker can recover after a stop, not how several workers should share responsibility.

## When a second worker takes over

So far our worker either finished its job or stopped. That is a convenient way to learn how the save hook works. But in a real platform the dispatcher cannot always distinguish a stopped worker from a slow one.

Return to our report comparison. The first worker starts at nine. It opens the two agreed reports and begins its calculation. For this example, the platform gives that worker five minutes to finish or confirm that it is still doing useful work.

At five past nine, it has heard nothing from the worker. Perhaps the machine stopped. Perhaps there is a broken network connection. The platform has a waiting analyst and has to make a reasonable recovery decision. It gives the work to a second worker.

Now the first worker comes back at six past nine. It may still be perfectly capable of calling the save hook. The calculation may even be correct. But it no longer owns the job. If we allow both workers to save a result, which one should the analyst see?

This is why a timeout cannot be our only control. It allows the platform to try again. It does not physically stop another process from running.

The lease tells us when recovery may be considered. We also need an attempt number so that we can distinguish the old worker from the new one. When the platform assigns the first worker, it saves attempt one and an expiry. If that claim expires and the platform assigns another worker, it creates attempt two. Reassigning the work changes the current attempt in the job record.

When a worker finishes, the save hook needs more than the job identifier and the result. It also needs the attempt it received when it started. The application checks the job's current status, current attempt and whether the claim has expired. We can store the result and the completed state only while that claim is valid.

Notice the timing here. A worker might read the job and see that attempt one is still active. Before it saves the report, a second worker acquires attempt two. A check at the beginning of the calculation did not prevent the late save. Even a separate check just before writing leaves a gap between those two actions.

The useful control is at the place that accepts the result. The job service makes a conditional database update. It asks the database to store the report and mark the job complete only if this is still the active attempt and the lease is still valid. The condition and the update belong to one database operation. If no row changed, the worker has no successful completion to announce.

This is where fencing takes effect. The new attempt number separates work that is current from work that used to be current. The number itself is not magic. It works because the receiving service checks it before accepting a write. Nor is the number a password. The application must also establish the caller's identity and bind the attempt to the correct job.

The learner's experiment uses two connections to the same local SQLite file. First, one connection claims the report job. A second connection tries to claim it before expiry, and gets no new assignment. At the expiry boundary, the first claim is no longer valid. The second connection can acquire the job and receives attempt two. Now we can deliberately send the old worker's result, using a clearly different number to make an accidental overwrite visible.

That old update should change nothing. The saved job should still belong to attempt two. Only the new worker can commit the result, minus eleven. Another late arrival after completion must also change nothing. In a normal read-only calculation a worker might compute the same number twice; the point of the deliberately wrong number in our rehearsal is to make the ownership rule easy to check.

A database such as SQLite can keep these small state changes together in a transaction. For this local example, the claim operation acquires a write transaction, updates the attempt number and expiry, reads the new number, then commits. The calculation runs outside that transaction. Holding a database write lock while an LLM thinks or another service responds would block work that has nothing to do with this report. For a larger platform, choose a job store and conditional update mechanism appropriate to its concurrency and recovery requirements.

Time is another design choice. Use the clock of the authority managing these claims, and establish what happens at the expiry boundary. Do not let a delayed worker extend its own authority by reporting an earlier time. The practice uses a controlled clock so we can reproduce the boundary. A real implementation needs a consistent time comparison at the claim and completion operations, plus a policy for renewing, cancelling and recovering claims.

There is also an important limit. Our save hook protects the local report record. If a worker can send a purchase order to another application, that separate application does not automatically know which claim is current. A late worker could still send an order before its local save is refused. For that operation we need authority checks and a duplicate-protection or reconciliation contract at the external boundary too. A local database cannot undo an accepted order in another system.

For a single process that runs a quick calculation, all this may be unnecessary. When several workers can recover the same outstanding job, however, we need a clear answer to a practical question: which attempt is still allowed to finish? Lease expiry makes recovery possible. A conditional write makes the old attempt's result unacceptable. Together, and within their actual scope, they give us a more reliable foundation for an agent platform.

## When the same rule is not enough

There is a reason I chose a read-only comparison for this first experiment. Repeating it is relatively simple because the source reports do not change as a result of the computation.

Now imagine the job is creating a purchase order in another system. The receiving system might accept the order and then lose its response before our worker marks the local job complete. The local database might still show a waiting state even though a genuine business action has already happened.

In that case we need to check the original external operation before deciding whether another attempt is allowed. Saving local state is very important, but a database transaction inside our own application does not automatically cover a separate purchasing system.

Another issue can appear on the user interface. Suppose an earlier notification saying Running is delayed on the network. The newer Completed message arrives first. Then the older Running message arrives and replaces the status on the page.

The actual stored result hasn't changed. Our screen is using network arrival order rather than the version of the job state. We can solve this by using a version or sequence in the status messages, or by reloading current durable state when necessary. The client needs a clear rule for rejecting an older update. The practice includes full status snapshots with version ordering to demonstrate that distinction.

In a production platform, these decisions about recovery, concurrency and communication should be part of the architecture. We can test them independently of how well the language model interprets queries.

Take another look at the analyst who refreshed the browser. The correct answer was already known. What she needed was a trustworthy record of the job that the next process could retrieve. That's the difference between an assistant which can perform a task and a platform which can deliver its outcome reliably.

---

**After listening**

## Build it: one worker and one database

~~~text
Request -> job record in SQLite
                    |
                    v
              Python worker
                    |
                    v
    Agent -> LLM suggests a tool
      |       (saved suggestion in this lab)
      v
    Approved Python tool: compare reports
      |
      v
    after_compare hook -> save result + complete in SQLite
                    |
                    v
        Next worker reads before it decides to run again
~~~

Save [report_worker.py](/assets/examples/agent-worker-recovery/report_worker.py) in an empty practice folder. You only need Python 3. The example uses a saved model suggestion and two numbers, not a live LLM, a queue server, or business data. It runs one worker at a time.

~~~sh
python3 report_worker.py before.sqlite --stop before-hook
python3 report_worker.py before.sqlite
python3 report_worker.py after.sqlite --stop after-hook
python3 report_worker.py after.sqlite
~~~

The first command stops before the save. The second must print **Running comparison** and then **May change: -11**. The third command stops after the save but before printing a final answer. The fourth must print **Saved result: -11** without printing **Running comparison** again. The two database files keep the rehearsals separate. Use fresh file names if you want to repeat them.

To see what a new worker actually reads, inspect both databases **right after each stop, before the corresponding restart**. Save this as `inspect_job.py` and run `python3 inspect_job.py before.sqlite` or `python3 inspect_job.py after.sqlite` at that point.

~~~python
import sqlite3
import sys
from contextlib import closing

with closing(sqlite3.connect(sys.argv[1])) as db:
    row = db.execute(
        "SELECT old_version, new_version, status, result FROM jobs WHERE id = ?",
        ("compare-april-may",),
    ).fetchone()
print(row)
~~~

Before the hook, expect `('April-v1', 'May-v1', 'waiting', None)`. After the hook, even though no final answer was printed, expect `('April-v1', 'May-v1', 'complete', -11)`. The stop commands are deliberate process exits. They do not simulate a power failure or validate a database server.

In the code, find `choose_comparison`, `compare_reports` and `after_compare` in that order. Then find the check at the top of the worker that reads a saved result before doing work. For a real service with parallel workers, add a job claim with an expiry and prevent an old worker from changing a job after it loses its claim. This exercise tests the save and recovery boundary, not concurrent claims or external writes. See the [Python SQLite reference](https://docs.python.org/3/library/sqlite3.html#transaction-control).

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to explain the path aloud: request, worker, agent, model, tool and hook. Then say what a new worker should do if the hook already saved the result. Why should an obsolete attempt be refused even if its calculation is correct? What changes if the tool submitted an order instead?

<details>
<summary>What to listen for in your answer</summary>
<p>The worker runs the agent; the LLM suggests a tool; Python compares the reports; the hook saves the result. Reopen the job record first. Reuse a complete result or rerun the read-only tool on the saved versions. The job service must reject an obsolete or expired attempt when saving the result. For an order, verify the original reference with the receiving system or stop for review.</p>
</details>

## Practice: give a recovered job only one current owner

Save this independent example as `claim_result.py` and run `python3 claim_result.py` with Python 3.11 or newer. It uses an actual temporary SQLite database and two connections. The supplied integer times represent the job service's controlled clock; they are not measured wall-clock durations. Each claim receives a monotonically increasing attempt number scoped to a job, not to every job in the system. For this exercise, each caller is assumed to have been authenticated and its job and attempt bound by the service. No LLM, queue, real reports, external write or production authorization is involved.

Predict the state after each call: a second claim before expiry must fail; at the boundary the first attempt can no longer finish and the next claim becomes attempt two. Both before and after the new attempt saves its result, an obsolete completion must change nothing. The conditional update protects the local state. The genuine SQLite write-lock test also demonstrates that the competing connection can receive a busy error while a write transaction is held. An operational database error is not a successful claim. In a real implementation handle contention and uncertain commits explicitly, and evaluate time at the authority's actual operation boundary.

~~~python
"""Two SQLite connections, a controlled service clock and a read-only job."""
from contextlib import closing
from pathlib import Path
import sqlite3
import tempfile

JOB = "compare-april-may"

def claim(db, job, now, lease):
    if type(now) is not int or type(lease) is not int or now < 0 or lease <= 0:
        raise ValueError("invalid service time or lease")
    db.execute("BEGIN IMMEDIATE")
    try:
        changed = db.execute(
            """UPDATE jobs SET attempt = attempt + 1, status = 'running',
                      expires = ?
               WHERE id = ? AND (status = 'waiting'
                        OR (status = 'running' AND expires <= ?))""",
            (now + lease, job, now),
        ).rowcount
        token = None
        if changed == 1:
            token = db.execute(
                "SELECT attempt FROM jobs WHERE id = ?", (job,)
            ).fetchone()[0]
        db.commit()
        return token
    except BaseException:
        db.rollback()
        raise

def finish(db, job, token, result, now):
    if type(now) is not int or now < 0 or type(token) is not int or token <= 0:
        raise ValueError("invalid service time or attempt")
    # The job service supplies now; the worker does not choose the clock.
    with db:
        changed = db.execute(
            """UPDATE jobs SET result = ?, status = 'complete'
               WHERE id = ? AND status = 'running'
                 AND attempt = ? AND expires > ?""",
            (result, job, token, now),
        ).rowcount
    return changed == 1

def read(db, job=JOB):
    return db.execute(
        "SELECT status, attempt, expires, result FROM jobs WHERE id = ?",
        (job,),
    ).fetchone()

def verify():
    count = 0
    def check(actual, expected):
        nonlocal count
        assert actual == expected, (actual, expected)
        count += 1

    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "reports.sqlite"
        with closing(sqlite3.connect(path, timeout=0)) as a, closing(
            sqlite3.connect(path, timeout=0)
        ) as b:
            with a:
                a.execute("""CREATE TABLE jobs (
                    id TEXT PRIMARY KEY, status TEXT NOT NULL,
                    attempt INTEGER NOT NULL, expires INTEGER,
                    result INTEGER)""")
                a.executemany(
                    "INSERT INTO jobs VALUES (?, 'waiting', 0, NULL, NULL)",
                    ((JOB,), ("other-job",), ("expired-job",), ("fresh-job",),
                     ("rolled-back-job",)),
                )

            check(read(b), ("waiting", 0, None, None))
            # Only one connection can hold the database write transaction.
            a.execute("BEGIN IMMEDIATE")
            try:
                claim(b, JOB, 0, 5)
            except sqlite3.OperationalError as exc:
                check(exc.sqlite_errorcode == sqlite3.SQLITE_BUSY, True)
            else:
                raise AssertionError("overlapping writer was accepted")
            finally:
                a.rollback()
            check(read(b), ("waiting", 0, None, None))

            first = claim(a, JOB, 0, 5)
            check(first, 1)
            check(read(b), ("running", 1, 5, None))
            check(claim(b, JOB, 4, 5), None)
            check(finish(a, JOB, first, -11, 5), False)
            check(read(b), ("running", 1, 5, None))
            second = claim(b, JOB, 5, 5)
            check(second, 2)
            check(read(a), ("running", 2, 10, None))
            check(finish(a, JOB, first, 999, 6), False)
            check(read(b), ("running", 2, 10, None))
            check(finish(b, JOB, second, -11, 6), True)
            check(read(a), ("complete", 2, 10, -11))
            check(finish(a, JOB, first, 999, 7), False)
            check(finish(b, JOB, second, 999, 7), False)
            check(read(a), ("complete", 2, 10, -11))
            check(claim(a, JOB, 11, 5), None)
            check(read(b), ("complete", 2, 10, -11))

            # A rollback must not allocate an enduring attempt.
            a.execute("BEGIN IMMEDIATE")
            a.execute("UPDATE jobs SET attempt=42 WHERE id='rolled-back-job'")
            a.rollback()
            check(claim(b, "rolled-back-job", 12, 5), 1)
            check(read(a, "rolled-back-job"), ("running", 1, 17, None))

            # The identity is the job plus its attempt, not a global attempt ID.
            check(finish(a, "other-job", second, 999, 13), False)
            check(read(b, "other-job"), ("waiting", 0, None, None))
            check(claim(a, "other-job", 13, 5), 1)
            check(finish(a, "other-job", 1, -11, 14), True)
            check(read(b, "other-job"), ("complete", 1, 18, -11))
            check(read(b), ("complete", 2, 10, -11))

            check(claim(a, "expired-job", 20, 5), 1)
            check(finish(b, "expired-job", 1, -11, 26), False)
            check(read(a, "expired-job"), ("running", 1, 25, None))
            check(claim(b, "expired-job", 26, 5), 2)
            check(finish(b, "expired-job", 2, -11, 30), True)

            check(claim(a, "fresh-job", 40, 5), 1)
            check(finish(a, "fresh-job", 1, -11, 44), True)
            check(read(b, "fresh-job"), ("complete", 1, 45, -11))
            check(claim(a, "missing-job", 50, 5), None)
            check(finish(b, "missing-job", 1, -11, 50), False)

            for bad in ((-1, 5), (0, 0), (0, True)):
                try:
                    claim(a, JOB, *bad)
                except ValueError:
                    count += 1
                else:
                    raise AssertionError("invalid lease accepted")
            try:
                finish(b, JOB, True, 999, 5)
            except ValueError:
                count += 1
            else:
                raise AssertionError("invalid attempt accepted")

    print(f"{count} claim and completion checks passed")

if __name__ == "__main__":
    verify()
~~~

Expected: `41 claim and completion checks passed`. The first worker receives attempt one. It cannot save at expiry, even before a second worker takes over. A new claim returns attempt two, which can save minus eleven before its own expiry. Two late completions and a second claim after completion are blocked. Ten deliberately wrong variants fail the local checks, including ignoring the attempt, accepting at expiry, overlooking the job identity, or overwriting a completed result.

This is a sequential interleaving and real SQLite transaction exercise with two connections, not a load test, crash/power-loss test, distributed clock, renewal protocol or distributed lock implementation. The comparison result is a prepared value. The original single-worker exercise still demonstrates the actual report calculation and inspection of persisted state separately. In a multi-worker service, keep computation outside the claim transaction, then enforce an authenticated attempt and a consistent expiry comparison at the authoritative write. A busy database requires a bounded retry/recovery policy, not a forged success. A downstream system must separately enforce any required authorization or idempotency at its own action boundary.

References: [SQLite transactions](https://www.sqlite.org/lang_transaction.html) and the [Python SQLite cursor and transaction reference](https://docs.python.org/3.11/library/sqlite3.html#sqlite3.Cursor.rowcount). The exercise demonstrates only the stated local model.

**Recovery problem.** A worker can finish a side effect before it saves a completion status. A replacement worker needs the original request ID and an authoritative way to check that result before it retries.

Two November talks examine this boundary: Joey Wang (Harvey), [The Agents Were Fine. Everything Around Them Broke](https://aietalks.com/talks/the-agents-were-fine-everything-around-them-broke), and Akshat Bubna (Modal), [Don't Vibe Code Your Agent Infrastructure](https://aietalks.com/talks/dont-vibe-code-your-agent-infrastructure). Both are vendor perspectives; the failure questions apply outside their products.

### Recover an accepted job that was never dispatched

Run this small SQLite rehearsal as `admission.py`. The list represents a broker accepting notices. It is deliberately not a real message broker. The transaction and its persistence across separate database connections are real. The existing two-worker exercise covers conditional claims and completion; this one tests the earlier admission boundary.

~~~python
import sqlite3
import tempfile
from contextlib import closing
from pathlib import Path


def accept(db, job, fail=False):
    with db:
        db.execute("INSERT INTO jobs VALUES (?, 'waiting')", (job,))
        if fail:
            raise RuntimeError("interrupted admission")
        db.execute("INSERT INTO outbox VALUES (?, 0)", (job,))


def pending(db):
    return [row[0] for row in db.execute(
        "SELECT job FROM outbox WHERE sent = 0 ORDER BY job"
    )]


def relay(db, notices, stop_after_send=False):
    for job in pending(db):
        notices.append(job)  # broker accepts this notice in the rehearsal
        if stop_after_send:
            return
        with db:
            db.execute("UPDATE outbox SET sent = 1 WHERE job = ?", (job,))


def verify():
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "jobs.sqlite"
        with closing(sqlite3.connect(path)) as app:
            app.execute("CREATE TABLE jobs (id TEXT PRIMARY KEY, status TEXT)")
            app.execute("CREATE TABLE outbox (job TEXT PRIMARY KEY, sent INTEGER)")
            try:
                accept(app, "failed", fail=True)
            except RuntimeError:
                pass
            assert app.execute("SELECT id FROM jobs").fetchall() == []
            assert pending(app) == []
            accept(app, "compare-april-may")
        notices = []
        # The application closed without sending anything.
        with closing(sqlite3.connect(path)) as service:
            assert pending(service) == ["compare-april-may"]
            assert notices == []
            relay(service, notices, stop_after_send=True)
            assert pending(service) == ["compare-april-may"]
            assert notices == ["compare-april-may"]
        with closing(sqlite3.connect(path)) as recovered:
            relay(recovered, notices)
            assert pending(recovered) == []
            assert notices == ["compare-april-may", "compare-april-may"]
            assert recovered.execute("SELECT * FROM jobs").fetchall() == [
                ("compare-april-may", "waiting")
            ]
            relay(recovered, notices)
            assert len(notices) == 2
    print("Ten admission and dispatch checks passed")


verify()
~~~

The rollback leaves neither a job nor an outgoing notice. Closing the application after successful acceptance leaves both. Stopping the relay after a send leaves a notice eligible for another send. The repeated ID must go through the same conditional claim in the previous exercise. This rehearsal does not implement a distributed broker, acknowledgments from real workers, retention, backoff or recovery of external effects. For a real service, monitor the age of pending notices and expired claims and establish a recovery owner.

For an implementation using a single relational database, PostgreSQL documents [row locking and queue-like selection](https://www.postgresql.org/docs/current/sql-select.html) with `FOR UPDATE SKIP LOCKED`. That option can help several consumers avoid waiting for a locked row; it is not a general consistent snapshot or a replacement for the lease and conditional completion rules. For a separate broker, see [AWS's transactional outbox guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html). The fuller approval and external-delivery boundary is developed in [A Rollback Does Not Empty the Queue](/labs/ai-ready/engineering/a-rollback-does-not-empty-the-queue/).

## Separate three layers

| Layer | Owns | Does not automatically own |
| --- | --- | --- |
| **Agent harness** | Model turns, tool choice, context, task state, stop logic | Durable secure machine, credentials, actual SAP state |
| **Execution environment** | Sandboxed compute, files, process isolation, network restrictions | Business authority and user approval |
| **Control plane** | Identity, jobs, scheduling, quotas, telemetry, deployments, audit | Semantic correctness of a business decision |

A persistent workspace **does not require** a continuously running machine. A platform can separate storage from transient compute. That design must still handle locks, stale state, shared files, credential scope and recovery after interruption.

Harvey describes a shared agent platform after many coding PRs: different agent clients, common cloud setup, CI follow-up loops and review controls. When actions became callable at scale, alert storms and task bursts needed deduplication and scheduling. Modal emphasizes that building the isolation, file persistence, scaling, network and observability infrastructure yourself creates a major ongoing engineering obligation.

## A safe enterprise architecture

~~~text
Authorized task request
   -> policy / scope / budget
   -> durable job and evidence record
   -> short-lived isolated workspace
   -> agent harness + approved tools
   -> test / validate / produce artifacts
   -> reviewer decision
   -> clean up workspace; retain governed evidence
~~~

For SAP work, the workspace should receive **purpose-built test data by default**. Production read access requires an approved adapter, minimal scope and auditable identity; production write access is separate and narrowly approved. Avoid putting a privileged SAP credential into a general-purpose sandbox environment.

## Four checks for an agent platform

**Who owns the job after the model process crashes?** The durable job record and orchestrator, not the conversation alone.

**What if an agent runs the same task twice?** Use stable operation IDs and duplicate protection at the action boundary.

**What if ten agents use one repository?** Define branch/worktree isolation, ownership and merge gates. A common filesystem without coordination is not collaboration.

**How do we know it improved delivery?** Measure completed/accepted tasks, CI rework, review time, failures, resource use and cost. Agent output volume is not business value.

### Stop the worker one line earlier

Suppose a worker sends an order, saves the returned order number and then records the job as complete. Kill it after it saves the number. Recovery looks easy. The next worker can look up the order.

Move the interruption back one line. The receiving system accepts the order and the worker loses the reply before it can save the order number. Assign a stable reference before sending and check whether the receiving system can look it up. If it cannot, recovery is unresolved: preserve the record and hand it to the owner rather than sending the order again. In a test, interrupt the worker at both points. The check passes only if the next worker can recover the existing result or stop with a clear reason without creating a duplicate.

### Resume the job under the rules it started with

**Principle:** A saved job must say which workflow can continue it. The latest worker is not always the right worker.

Imagine that the April and May reports are already loaded when the worker stops. The job record says the next step is “compare”. While the job is waiting, the team releases a new workflow. It adds a check that both reports use the same currency before comparing their totals.

Here is the trap. The new worker knows what “compare” means, so it can pick up the job and produce an answer. But a new job only reaches that step after the currency check. The old job reached it without that check. The same step name now carries a different promise. The worker may finish successfully while the result is wrong.

A checkpoint is a saved place in the workflow. When the application saves it, keep the workflow version next to the step and the report references. When a worker opens the job, it should check that version before choosing an action. Neither the language model nor a guess based on the latest deployment should decide what the checkpoint means.

Would you let the old job finish? If the currency check is a new assurance for future reports, you might let a compatible worker finish the old job as agreed. If the check fixes an error that makes old results unsafe to share, keep the job on hold. A version tag tells you which rules the job started under; it does not make those rules good enough. Someone still owns the decision to finish, restart, or explicitly move the job to a safe checkpoint.

Think of a checkpoint as a bookmark. It only points to the right place if you know which edition it belongs to.

#### After listening: test the upgrade and the rollback

Save this example as `resume_version.py` and run `python3 resume_version.py`. It uses only Python. The dispatcher does not run any report tools. It returns a route for a compatible worker or an explicit hold reason. The `allowed_versions` set is separate because a compatible worker can still be forbidden to finish an old job.

~~~python
def route(job, workers, allowed_versions):
    version, step = job.get("workflow"), job.get("next_step")
    if version not in workers:
        return "hold: no compatible worker"
    if version not in allowed_versions:
        return "hold: policy requires review"
    if step not in workers[version]:
        return "hold: unknown checkpoint"
    return f"{version}:{step}"

both = {
    "v1": {"compare"},
    "v2": {"check_currency", "compare"},
}
april_may = {"workflow": "v1", "next_step": "compare"}
new_job = {"workflow": "v2", "next_step": "check_currency"}
assert route(april_may, both, both) == "v1:compare"
assert route(new_job, both, both) == "v2:check_currency"
assert route(april_may, both, {"v2"}) == "hold: policy requires review"
assert route(new_job, {"v1": both["v1"]}, both) == "hold: no compatible worker"
assert route({"next_step": "compare"}, both, both) == "hold: no compatible worker"
assert route({"workflow": "v1", "next_step": "check_currency"}, both, both) == "hold: unknown checkpoint"
print("Six route checks passed")
~~~

First predict what happens to the new job if a rollback leaves only the old worker. Then replace the saved version in the first line inside `route` with the string `"v2"`. The first assertion should fail: matching the name of a step is not enough. As a second contrast, remove the policy check. The third assertion should fail.

This exercise assumes the checkpoint came from the workflow and checks routing only. It does not prove that a currency check ran, execute an upgrade, or call a model. In a real deployment, keep saved checkpoints from both versions in the release test and prove that the expected actions still happen on resume. If you use a durable workflow engine such as Temporal, use its [workflow versioning guidance](https://docs.temporal.io/develop/python/workflows/versioning) and test against saved execution histories; the dictionary here is not a substitute for that replay.

### A late update is not the latest state

**Principle:** Order status updates by the revision assigned by the system that owns the job, not by when the updates reach the screen.

Think of the report from this lesson. The language model drafts it, a worker saves it, and the job service records the result. The screen gets the saved status first and shows the link to the report. A moment later, an older “running” message arrives. If the screen simply displays the last message it received, the link disappears and the report looks unfinished. The worker did not lose the report. The screen went backwards.

The job service can prevent that mistake by assigning a revision when it records a change. For job 17, revision one says “running” and revision two says “saved” with the report reference. The queue carries both snapshots, but it does not decide which reflects the later state. When the screen already has revision two, it leaves the report link alone. A different job has its own revisions, so revision three for job 18 tells us nothing about job 17. This is a rule for application code. Asking the LLM to settle the order only adds another place for the mistake to happen.

An older update and a contradiction are not the same problem. If two messages for the same job and revision disagree, we cannot use the revision to choose between them. Mark the display as needing a refresh from the job service rather than letting either message win. A newly started job gets a new ID in this design. If your platform reuses a job ID for retries and restarts revision numbering, include the attempt ID before you compare numbers.

The simplest design for a small tool may be to read the job service directly. Add a local copy for the screen when many clients need updates or when pushing changes makes the interface clearer. In that design, each message here carries the full status and report reference. If you send only changes, jumping over a missing message can lose a field. In that case you need a recovery rule, such as reading a fresh snapshot when a revision is missing. [Azure Event Grid delivery documentation](https://learn.microsoft.com/en-us/azure/event-grid/delivery-and-retry) is one concrete example of why arrival order cannot be assumed.

#### After listening: replay the status messages

Predict whether the report link survives when “saved” arrives before “running.” Then predict what the reader should see if that same revision arrives with a different report reference. Save the example as `job_status.py` and run `python3 job_status.py`. The input is a set of already accepted status snapshots from one job service. In a deployed system, store the screen's last applied revision per job and perform the comparison and update in one database transaction or conditional write, so two readers cannot race to replace it. Keep a conflict signal and refresh from the owner; do not ask the model to invent a status or use this display copy to authorize a write.

```python
from itertools import permutations

running = ("job-17", 1, "running", None)
saved = ("job-17", 2, "saved", "report-17")
other_job = ("job-18", 3, "running", None)
conflict = ("job-17", 2, "saved", "wrong-report")
refreshed = ("job-17", 3, "saved", "report-17-corrected")


def display(events, job_id="job-17"):
    current = None
    disputed = False
    for event in events:
        if event[0] != job_id:
            continue
        if current is None or event[1] > current[1]:
            current, disputed = event, False
        elif event[1] == current[1] and event[2:] != current[2:]:
            disputed = True
    if current is None:
        return "unknown", None
    if disputed:
        return "refresh required", None
    return current[2:]


assert display([running]) == ("running", None)
assert all(display(order) == ("saved", "report-17")
           for order in permutations([running, saved, other_job]))
assert display([saved, saved]) == ("saved", "report-17")
assert display([saved, conflict, saved]) == ("refresh required", None)
assert display([conflict, saved]) == ("refresh required", None)
assert display([saved, conflict, refreshed]) == ("saved", "report-17-corrected")
assert display([other_job]) == ("unknown", None)
print("Seven checks passed, including all six delivery orders.")
```

To test the tests, first let every message for the job replace the current one. The reversed delivery order should expose that mistake. Then ignore disagreements at the same revision; the tests should catch the report link staying visible when it needs review. This exercise checks display state only. It does not run a real queue, database, model or concurrent reader.


## 45-minute tabletop test

Simulate four incidents in a practice agent platform: a sandbox crash after an output file is written, a lost result after a downstream tool call, two agents editing one file, and an overloaded queue.

For each, write the **durable state**, what is safe to retry, who owns recovery and what trace is required. Compare building the environment yourself against managed execution. Add estimated maintenance cost and operational ownership, not just instance pricing.

**Architect question:** A self-hosted sandbox looks cheaper per hour than a managed platform. Which hidden costs could reverse your decision over 12 months?

**Takeaway:** Before trusting a job to run unattended, prove a second worker can recover it or stop for the right person.

Related: [Build and Operate](/labs/ai-ready/build-operate/) · [Safe Handoffs](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/) · [Security](/labs/ai-ready/security-governance/).

**Source boundary:** Harvey/Modal product experience is speaker-reported; all SAP restrictions, platform choices and failure drills are independent architecture exercises.

*Editorial review covers the educational reasoning and practice examples. Speaker reports are not independent findings; no live SAP experiment was performed.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-30">2026-12-30</time><span>Defined the model, harness, job store, queue, dispatcher, worker, hook and fencing before the report case. Added a visual dispatch boundary and a local SQLite rehearsal of interrupted admission and repeated notices. No broker or live model was used.</span></li>
  <li><time datetime="2026-12-27">2026-12-27</time><span>Expanded the read-aloud report case with lease expiry, attempt fencing and conditional completion. Added a two-connection SQLite practice with 41 checks and ten deliberately incorrect variants; retained the single-worker and status/version exercises. No production concurrency or model test.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-22">2026-12-22</time><span>Added a status replay for late, duplicate and conflicting report updates.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a workflow-version exercise for resuming a saved report job after an upgrade or rollback.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the report walkthrough to show who accepts, runs, saves and reports the job. Added a separate database inspection at both stop points.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained the LLM, agent, worker and hook through one report job; added a runnable SQLite exercise that stops before and after the save.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with durable job records, input versions and a recovery rehearsal.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained how a durable job record supports recovery and why writes need reconciliation. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
