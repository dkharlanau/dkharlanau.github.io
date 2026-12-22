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
last_modified_at: 2026-12-22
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

**Save the result before you tell the user the job is done.** If the program stops halfway through, the next copy needs a reliable answer to a simple question: should I do the work, or is the result already there? A language model cannot answer that from a conversation. It needs a record that survives the process.

## The problem: a good answer can disappear

Say a sales analyst asks, “How did May compare with April for this product?” April shows 128 units and May shows 117. May is down by 11 units. It takes longer to open both reports than to do the subtraction.

Now put that comparison behind an assistant. The comparison finishes, but the program restarts just before it sends the answer to the browser. The analyst refreshes the page and still sees “Running.” Should we improve the prompt? Think about what went wrong. The system already had the correct number. What it lacked was a way to tell a new process that the number had been calculated.

There are two different promises here. First, the app can say, “I have accepted your request.” That should mean it saved a job record and can give you its reference. Later, it can say, “Here is your result.” That should mean the result is available to read again. Returning a message is not what makes either promise true.

## Where the LLM, agent and worker fit

Start at the web app. It receives the question and creates a job: a record with an ID, a product and the two report versions. Think of a version as the exact edition of the report. If someone replaces the May file while our job is waiting, using the latest file would quietly change the question. In this design the job refers to the original versions, so a later attempt compares the same inputs.

A **worker** is a running program that picks up a saved job and does work for it. It can be a Python process on your laptop. In a service it could run in a container, but the container is just a place to run it. The worker opens the job record first. If there is a completed result, it can return that result without calling the comparison again. Otherwise it runs the workflow.

If users can ask different questions in plain English, this is where the **agent** can help. The agent is the part of the application that gives a **large language model**, or LLM, the request and the available tools. The model can propose a tool call, such as “compare April and May.” The agent checks the proposed tool and arguments against what this job allows, then invokes ordinary code to perform the comparison. Python reads the given numbers and subtracts them. If every request already comes from a form with two report versions selected, I would skip the model and call Python directly. Adding a worker does not require adding an agent.

So where is the **platform**? In this example it is the part around the calculation: accept the job, store it, run it in a worker, and show the saved result on the next visit. A SQLite database file is enough to demonstrate that boundary. It does not replace all the scheduling or isolation a shared platform may need.

## What the hook saves

A **hook** is a function that the application calls at a named point. Here the worker calls a hook named “after compare” when the comparison returns a number, before the worker reports success. It passes the job ID and the result. The hook writes minus eleven to that row and marks it complete in the same database transaction. In this case a transaction means the reader never has to accept a “complete” job with half its record missing. The worker reports success only after the save returns. The model neither calls the hook nor writes the status.

Predict what happens if we stop the program just before the hook. The database still says “waiting” and has no result. A new worker can repeat the read-only calculation on the same reports. Now move the stop just after the hook, before the answer reaches the analyst. The database says “complete” and holds minus eleven. This time a new worker should return the saved number without running the comparison. The hook does not run after a crash. Another process opens the record and makes the recovery decision.

In practice, I would inspect the record at both stops, not rely only on a printed message. A useful extra test is to reject the database update and check that the worker does not announce success. If the platform cannot save an answer, saying “complete” would hide the actual failure from both the analyst and the next worker.

## When the same rule is not enough

Comparing two reports is read-only. Doing it twice costs time, but it does not change the reports. Submitting a purchase order is different: the receiving system might accept the order before our worker saves anything locally. A local “waiting” state does not mean the order was never placed. Save a stable business reference before sending, then check that reference with the system that owns the order. If the outcome remains unclear, hold the job for review rather than guessing or sending again.

A good way to remember the design is **accept, save, tell**. The app records what it accepted. The worker saves the outcome. Only then does it tell the user the work is finished.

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
  <li><time datetime="2026-12-22">2026-12-22</time><span>Added a status replay for late, duplicate and conflicting report updates.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a workflow-version exercise for resuming a saved report job after an upgrade or rollback.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the report walkthrough to show who accepts, runs, saves and reports the job. Added a separate database inspection at both stop points.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained the LLM, agent, worker and hook through one report job; added a runnable SQLite exercise that stops before and after the save.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with durable job records, input versions and a recovery rehearsal.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained how a durable job record supports recovery and why writes need reconciliation. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
