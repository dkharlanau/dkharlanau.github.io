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

**Design for the worker to disappear.** Before a job starts, decide what the next worker will need to know if the first one stops halfway through.

A colleague asks an agent to compare two sales reports and save the differences. The agent writes the file just before the computer restarts. When the job comes back, the screen says it’s still running. One person wants to run it again. Another asks if they can use the file that’s already in the folder. The file has a familiar name, but nobody knows which copy of the reports it used.

I’d give the job a reference and record the two input versions before it starts. Then I’d save the result somewhere the next worker can reach. On restart, the worker can check whether a finished file belongs to that job and those inputs. If the file can't be verified, this read-only comparison can usually run again from the saved inputs. It doesn’t need a more capable model to make that choice.

Change one detail. Instead of saving a report, the worker submits an order to another system. It sends the order, then loses the reply. Now a repeat could create a second order. I’d first look for the original order using a reference assigned before the send. If there’s no reliable way to do that, I’d stop and leave a clear record for the process owner. Scheduling more workers cannot repair that gap.

Before you add a new platform component, interrupt one job on purpose. Try one interruption before the action and one just after it. A good recovery design gives the next worker enough evidence to continue or enough reason to stop.

I'd start with a durable job record, which just means the next worker can still read it after a restart. Store the input references there and save the finished comparison with the same job reference. That gives us a simple recovery check before we add a larger platform. An external write needs its own record of what was sent and what the receiving system did.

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained how a durable job record supports recovery and why writes need reconciliation. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
