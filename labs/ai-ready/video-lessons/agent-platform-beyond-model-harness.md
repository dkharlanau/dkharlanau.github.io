---
layout: course-lesson
title: "The Agent Was Fine. The Platform Failed."
description: "How to build reliable agent platforms with sandboxes, durable state, scheduling, tenancy and recovery for enterprise work."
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
last_modified_at: 2026-12-17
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

**Design the job so another worker can finish it.** A model can choose the right next step and still leave the business in an awkward position if the process that runs it disappears. Recovery starts with what the system saved before the crash, not with what the next model can guess.

## The report with the right name and the wrong inputs

Imagine a sales analyst asks for a comparison of two monthly reports. The worker saves a file called “April differences.” Just then, the machine restarts. The dashboard still says the job is running. There is a file in the output folder, but an analyst replaced one of the input sheets during the morning. Did this run use the old sheet or the new one? The file name does not tell us.

I would give the job a stable reference and record the two input versions when the request is accepted. If the files don't already have version IDs, a fingerprint of each saved file can identify the exact bytes. Save the finished report with the job reference and those input versions. Now the next worker can decide whether the output is complete and belongs to this run. It does not have to ask a model whether the file looks finished.

There is a second detail here. What if the worker stops halfway through writing the report? For a first implementation I'd write to a temporary file and, on a local filesystem that supports it, replace the final file in one operation when the write is complete. For object storage I'd store the output under its own key, then publish the reference only when it's ready. The job record can point to the finished result. If there is no usable result, a read-only comparison can run again against the original inputs. It should not silently pick up newer ones.

## Leave the recovery decision outside the model

Start with a small queue, a database for job records and storage the next worker can reach. The agent harness is the part that passes context to the model and runs its approved tools. The worker is the process or container where that harness runs. The queue and job record live outside that worker so the work does not disappear with it. You might use one local process and SQLite for a rehearsal, and a managed queue and shared database later. The boundary matters more than the choice of provider.

I would keep the job states simple at first: waiting, running, complete and needs review. A worker claims a job for a limited period. If it stops renewing its claim, another worker may take over. That doesn't prove the first worker is gone. It could have paused and then resumed. For shared results, make sure a worker whose claim expired cannot overwrite the current output. And for an external write, don't treat an expired claim as permission to repeat the action.

Suppose the same worker submits an order instead of producing a report. It sends the request and never receives the reply. Now there may already be an order in the receiving system. Save the operation reference before the send and check for the result there before replaying it. If the destination cannot confirm the outcome and does not guarantee duplicate protection, stop and leave the case with the process owner. A queue can deliver a job again; it cannot tell you whether the customer already has an order.

## Rehearse the break before choosing the platform

Run the report job twice in a test workspace. Stop it once before the final file is ready and once after the file is ready but before the dashboard says complete. A replacement worker should either create the right report from the same inputs or recognize the finished file. Then try an order simulator that saves the request but drops the reply. Check the receiving record, not just the worker log. One order is the expected result.

The shorthand I'd use is **job, inputs, outcome**. Can the next worker find the job, retrieve the same inputs and check what actually happened? If the answer is no, fix that first. A larger model or another worker won't put the missing evidence back.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A worker stops after saving a comparison file. Another stops after submitting an order and losing the reply. Explain why the recovery path isn't the same.

<details>
<summary>What to listen for in your answer</summary>
<p>Check that the file belongs to the original job and input versions; if needed, rerun the read-only comparison on those inputs. For the order, reconcile the original reference with the receiving system before any replay. Stop for review if the outcome can't be established.</p>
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

For SAP work, the workspace should receive **synthetic data by default**. Production read access requires an approved adapter, minimal scope and auditable identity; production write access is separate and narrowly approved. Avoid putting a privileged SAP credential into a general-purpose sandbox environment.

## Four checks for an agent platform

**Who owns the job after the model process crashes?** The durable job record and orchestrator, not the conversation alone.

**What if an agent runs the same task twice?** Use stable operation IDs and duplicate protection at the action boundary.

**What if ten agents use one repository?** Define branch/worktree isolation, ownership and merge gates. A common filesystem without coordination is not collaboration.

**How do we know it improved delivery?** Measure completed/accepted tasks, CI rework, review time, failures, resource use and cost. Agent output volume is not business value.

### Stop the worker one line earlier

Suppose a worker sends an order, saves the returned order number and then records the job as complete. Kill it after it saves the number. Recovery looks easy. The next worker can look up the order.

Move the interruption back one line. The receiving system accepts the order and the worker loses the reply before it can save the order number. Assign a stable reference before sending and check whether the receiving system can look it up. If it cannot, recovery is unresolved: preserve the record and hand it to the owner rather than sending the order again. In a test, interrupt the worker at both points. The check passes only if the next worker can recover the existing result or stop with a clear reason without creating a duplicate.

## 45-minute tabletop test

Simulate four incidents in a synthetic agent platform: a sandbox crash after an output file is written, a lost result after a downstream tool call, two agents editing one file, and an overloaded queue.

For each, write the **durable state**, what is safe to retry, who owns recovery and what trace is required. Compare building the environment yourself against managed execution. Add estimated maintenance cost and operational ownership, not just instance pricing.

**Architect question:** A self-hosted sandbox looks cheaper per hour than a managed platform. Which hidden costs could reverse your decision over 12 months?

**Takeaway:** Before trusting a job to run unattended, prove a second worker can recover it or stop for the right person.

Related: [Build and Operate](/labs/ai-ready/build-operate/) · [Safe Handoffs](/labs/ai-ready/video-lessons/safe-multi-agent-handoffs/) · [Security](/labs/ai-ready/security-governance/).

**Source boundary:** Harvey/Modal product experience is speaker-reported; all SAP restrictions, platform choices and failure drills are independent architecture exercises.

*Editorial review covers the educational reasoning and synthetic examples. Speaker reports are not independent findings; no live SAP experiment was performed.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with durable job records, input versions and a recovery rehearsal.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained how a durable job record supports recovery and why writes need reconciliation. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
