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
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review harness versus runtime/control-plane responsibilities and four recovery cases; vendor experience remains attributed. Original talk and transcript were not independently rechecked in this pass; no live SAP or vendor experiment claimed."
search_intent: "reliable enterprise agent platform sandbox state and recovery"
last_modified_at: 2026-12-24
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

## The problem: a good answer can disappear

A sales analyst asks an assistant to compare two monthly reports. The calculation is simple. April shows a hundred and twenty-eight units, May shows a hundred and seventeen. May is down by eleven.

The worker finishes the calculation, but its process stops before the answer reaches the browser. The analyst refreshes the page. The screen still says Running.

Where would you start investigating? We could examine the prompt and the language model, but neither explains why a result that we already calculated has disappeared.

To build an agent that people can depend on, we have to think about the software that receives the request, runs the work, saves the result and lets the user recover it after something goes wrong. Those responsibilities belong to the platform around the agent.

## Where the LLM, agent and worker fit

Let's follow the analyst's request from the beginning. She chooses a product and two versions of its monthly report. She presses a button to start the comparison.

The browser can immediately acknowledge the click. But that only tells the user that the browser responded. It doesn't establish that the server has recorded the job.

I would have the application store a small job record with a job identifier, the chosen report references and its current status. After it has done that, the application can return a meaningful acceptance reference. If the user refreshes the page, the application can use that identifier to find the existing job rather than create another one.

The report references matter because they define the question. If the May report is updated after the job was accepted, we don't silently switch to the latest numbers. That would be a different comparison. Pin the job to the actual source versions it was meant to use.

A worker is a program assigned to perform the job. It can be an ordinary Python process, or a service operating in a container. It reads the saved job, obtains the relevant reports and computes the difference. If the job is already completed and its result is stored, the worker can retrieve that result instead of repeating the calculation.

Now, where does the agent appear in this architecture? If the analyst uses a chat interface and asks an open-ended question, the language model can help identify the requested month, product and intended comparison. The agent application manages the conversation, confirms the relevant references and controls the proposed tool calls.

The function that compares the agreed reports can still be ordinary code. If the user selected them on a form, there might be no need to use a language model at all. But we still need a reliable way of handling the job if the operation runs in the background.

This is one reason I wouldn't begin a platform design by picking an agent framework. I'd first decide what the application must be able to promise to the user. We can do a surprisingly useful local experiment with a Python function and a SQLite database, which is a database that can store the job records in a file.

For a larger shared platform, we would need to think about additional responsibilities. A scheduler decides which waiting jobs can start. The system must allocate work to workers, avoid uncontrolled simultaneous attempts, and define what happens when a worker becomes unavailable. Quotas limit the resources one caller can consume. Isolation controls the data and tools a particular job can access. Observability helps the team see whether a request failed during calculation, while saving or during delivery of the result.

None of those responsibilities needs to be delegated to the language model simply because the application uses one. We can implement the controls in the platform.

## What the hook saves

Now let's return to our little comparison. The worker has just calculated minus eleven. Before it announces that the job is complete, it calls a function named after compare.

This is an example of a hook. A hook is code which an application invokes at a defined point in its execution. It can be a way to extend or organize the behavior of a program without mixing every responsibility into the main calculation.

For this worker, the after-compare hook receives the job identifier and the result. It opens the database and saves the value, then changes the job's state to completed as part of the same transaction.

Why do these two writes need to be related? Suppose the worker first marks the job completed and then saves the value. If it stops between those steps, the person opening the job sees a completed result that doesn't exist.

If we reverse the writes, we could have a saved value but the job still looks pending. Another process might then repeat the work unnecessarily.

A database transaction is a way to make related changes take effect as a unit. Here it should ensure that another process reads either the previous waiting state or the completed state with its result. The event that tells the browser about completion can be sent after this durable write, but that notification is a separate operation.

Think about the difference between a hook and a recovery guarantee. A hook doesn't automatically run after a process has been killed. If the program stops just before invoking it, the hook hasn't saved anything. Recovery depends on the durable state which the next process can actually read.

Let's try that in the local exercise. Stop the worker immediately before the hook. The saved job remains waiting, with no stored result. A new worker can read the original job references and repeat the calculation.

Move the stop to just after the transaction. The browser might not have received the response, but another worker can inspect the database and see that the result is already saved. It can return minus eleven without computing again.

This is a useful way to design a hook in real code. Define what event triggers it, which arguments it receives, what it needs to save, and what the application does if it fails. We can then test the component separately. A prompt that asks an agent to remember its answer would not provide the same guarantee when the process restarts.

In our read-only local practice, there is a single simple job path. A shared platform with several concurrent workers needs an enforced ownership and version policy so a late attempt cannot replace a newer result. The small database exercise isn't designed to prove that larger policy.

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

Close the article and take about a minute to explain the path aloud: request, worker, agent, model, tool and hook. Then say what a new worker should do if the hook already saved the result. What changes if the tool submitted an order instead?

<details>
<summary>What to listen for in your answer</summary>
<p>The worker runs the agent; the LLM suggests a tool; Python compares the reports; the hook saves the result. Reopen the job record first. Reuse a complete result or rerun the read-only tool on the saved versions. For an order, verify the original reference with the receiving system or stop for review.</p>
</details>

**Recovery problem.** A worker can finish a side effect before it saves a completion status. A replacement worker needs the original request ID and an authoritative way to check that result before it retries.

Two November talks examine this boundary: Joey Wang (Harvey), [The Agents Were Fine. Everything Around Them Broke](https://aietalks.com/talks/the-agents-were-fine-everything-around-them-broke), and Akshat Bubna (Modal), [Don't Vibe Code Your Agent Infrastructure](https://aietalks.com/talks/dont-vibe-code-your-agent-infrastructure). Both are vendor perspectives; the failure questions apply outside their products.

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
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-22">2026-12-22</time><span>Added a status replay for late, duplicate and conflicting report updates.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a workflow-version exercise for resuming a saved report job after an upgrade or rollback.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the report walkthrough to show who accepts, runs, saves and reports the job. Added a separate database inspection at both stop points.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained the LLM, agent, worker and hook through one report job; added a runnable SQLite exercise that stops before and after the save.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with durable job records, input versions and a recovery rehearsal.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained how a durable job record supports recovery and why writes need reconciliation. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
