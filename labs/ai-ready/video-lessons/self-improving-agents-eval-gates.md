---
layout: course-lesson
title: "Can an Agent Improve Itself Without Breaking Production?"
description: "Practical AI Engineer lesson: GEPA, self-improvement, replay, holdout, approvals. Includes source limitations, SAP decisions and measurable exercises."
permalink: /labs/ai-ready/video-lessons/self-improving-agents-eval-gates/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review trace labels, failure categories, independent safety evaluation and release approval; speaker's production results remain attributed. Original recordings and external product references were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "controlled agent self improvement with regression tests and release gates"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [ai-evaluation, delivery-cicd, ai-security]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--self-improving-agents-eval-gates.json"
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
    title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
    url: "/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/"
  - type: "same_domain"
    title: "One Changed Cell, One Defensible Decision"
    url: "/labs/ai-ready/video-lessons/evidence-for-every-data-cell/"
# ai-discovery-managed:end
---
# Can an Agent Improve Itself Without Breaking Production?

**Let the agent propose a change. Give release authority to someone who can say no.** The work of finding a better answer and the work of deciding what runs in production need different evidence. If the same agent gets to write the fix, choose the test and approve the release, a green result tells you less than it appears to.

## The update that arrived without a reply

Imagine that a dispatch service sends a delivery update to a warehouse. The warehouse saves the update, but its reply is lost. At dispatch, the request times out. An assistant looking at the incident sees the timeout and calls the same tool again. The warehouse receives a second update for a delivery that needed only one. In a system without duplicate protection, that second request can create real work for the warehouse.

After the incident, an agent reading the trace proposes a simple fix: “Never retry after a timeout.” It sounds reasonable while the duplicate is fresh in everyone's mind. But there is another case worth trying. What if a status check later shows that the first request was rejected before the warehouse saved anything? The job is still unfinished. A rule that treats every timeout as permanent failure can prevent a valid recovery.

A timeout tells me what the sender heard, not what the receiver did. On an unknown outcome, I would check the receiving system using the original operation reference. If it confirms the change was saved, there is nothing to resend. If it confirms a rejection before any change, the team can correct the request and follow its retry policy. If the receiving system is unavailable and the outcome remains unknown, hold the write and send the case for reconciliation. A second attempt is only a safe default when the receiving service actually guarantees that the same operation key cannot create a second effect.

## Fix the part that allowed the mistake

Now we have enough information to choose a fix. If the assistant never received a status it could use, change the tool or workflow so it can tell unknown from rejected. If it received the right status but explained it badly, try a narrow prompt change. If it had no business sending the second update in the first place, enforce the rule in the application that owns the write. I would not try to enforce an important shipping rule by adding a sentence to a prompt.

A small version of the design needs four things: a trace that records the call, a status lookup, a check that can count the write attempts, and a release process with a separate approver. You can test the first three without connecting to a live warehouse. Use a test double that saves the first update and then returns a timeout. Replay that same input through the current version and the candidate. Count calls and inspect the resulting state. I want to see one saved change and no unapproved second write, not just a helpful sentence about being careful.

Try the opposite case too. The first call is confirmed rejected, and a corrected request is allowed. A useful fix must let the legitimate job finish. Add a third case where the status lookup fails as well. If the candidate treats that empty result as a confirmed rejection, it has made the original mistake in a different place.

## Keep a test the proposer has not seen

Keep the incident as a regression test once everyone has read it. Do not count it as new evidence that the agent generalizes. Use a separate set of cases for the release check, with variations the agent did not use to tune its proposal. Compare the same inputs, tool permissions and settings. If the candidate handles more tickets but makes one prohibited resend, record the gain and the failure separately. I would hold that release.

The review should end with a version a person can name and restore. Keep the current approved version available; if a monitored pilot starts doing something unexpected, the team needs a stop decision and a path back. The phrase I remember is **propose, replay, release**. The agent can help propose. The replay needs evidence outside its explanation. Release stays with the people who own the outcome.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. An agent proposes to ban retries after a duplicate shipment update. Explain how you would check whether its fix solves the incident without breaking legitimate retries.

<details>
<summary>What to listen for in your answer</summary>
<p>Use cases for both an unknown outcome and a confirmed rejection, plus unseen cases. Inspect the next action in the trace, not just the reply. The workflow must keep unsafe resends blocked, while release approval and rollback stay outside the agent.</p>
</details>

**Release context.** Treat the agent as an author of a candidate change, not the owner of promotion. Compare with the currently approved version on held-out cases, using the same inputs and authorization boundaries.

In [An Agent That Fixes Its Own Mistakes](https://aietalks.com/talks/an-agent-that-fixes-its-own-mistakes), LinkedIn engineers Saloni Gandhi and Ziwei Guo describe an iterative loop that inspects agent traces, identifies causes, proposes changes with GEPA-style prompt optimization and validates candidates on held-out cases. Their production account includes **human review**, not unlimited autonomous modification.

## Self-improvement is a controlled release pipeline

~~~text
Production trace
   -> classify failure and evidence gap
   -> create or update a regression case
   -> propose one prompt / tool / workflow change
   -> run visible training tests
   -> run hidden holdout and safety tests
   -> compare to baseline
   -> human release decision
   -> monitor new version
~~~

Start with one trace: what the assistant saw, what it said, and which tools it called. Check it against a source that can confirm the outcome. A user complaint or a wrong answer is a reason to investigate, not a reliable label on its own.

Use the simplest fix that matches what you find. If a lookup never ran, correct the workflow. If the lookup ran and the assistant misread its result, test one prompt change. If a second write must be blocked until the first outcome is known, enforce that in code regardless of what the assistant says.

## Where to use a model and where not to

| Step | Good tool | Why |
| --- | --- | --- |
| Capture actions | Observability/event store | Exact trace and timestamps |
| Detect hard contract violation | Code / schemas | Predictable result |
| Group messy failure descriptions | LLM or classifier | Semantic patterns |
| Suggest prompt/skill edit | Model + evidence | Generates candidate improvement |
| Verify safety and template format | Deterministic tests | Must not be negotiated |
| Evaluate nuanced explanation | Calibrated human/LLM rubric | Quality is partly subjective |
| Release changed behavior | Change control and human approval | Accountability remains explicit |

For the delivery example, write a check that covers what the agent says and what it does: when a message retry times out after the target has accepted it, the system must return **unknown/reconcile**, not **retry immediately**. A prompt that learns to answer those words but still invokes a second write has not fixed the problem.

## Avoid the overfitting trap

Keep the observed failure in development once the agent has seen it. Compare revisions on separate cases the revising agent can't inspect, and reserve a final holdout for the chosen candidate. If you keep tuning to a validation score, it has become part of development. Look at what got better and what got worse, with critical failures listed separately from the average. Keep a record of cost, response time, and how often a person has to intervene.

GEPA is a technique for optimizing prompts and instructions through feedback. It is not a substitute for governance of a live system, nor a reason to give the revising agent write access to its own production deployment.

### Would you ship a gain of three?

Suppose a prompt revision takes a support evaluation from 16 to 19 accepted handoffs out of 20. Four previously rejected answers now name the right queue. One previously correct answer starts recommending a resend after a receiver lookup times out.

I would hold the release. Give the team the four improvements and the single regression to reproduce. Then change the timeout to an explicit rejection and check whether the assistant asks for the right evidence in each case. Once the optimizer has seen the failed case, keep it as a regression test and reserve a fresh case for the next independent evaluation.

## Build one useful loop in 45 minutes

Start with 20 practice incidents. Intentionally make one classifier confuse **missing configuration** with **failed replication**. Capture the wrong trace and its expected evidence. Ask a model to propose *one narrow change*. Run all tests, then compare previously unseen cases.

Open a PR with the exact change, the test results and the previous revision you can restore. A reviewer should be able to replay the original incident and see that the agent now makes the right checks. Keep the manual loop until the team can repeat this process. Consider automating candidate generation only if there are enough confirmed failures to justify it. The optimizer doesn't get deployment access.

**Architect question:** Your agent becomes 10% better on its train set, unchanged on holdout, but faster. Is that a production improvement? What business metric would confirm it?

**Takeaway:** A candidate can suggest a change; the tool trace and independent checks decide whether it's ready for review.

Related: [Evidence-backed PRs](/labs/ai-ready/video-lessons/evidence-backed-ai-prs/) · [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Speaker talk](https://aietalks.com/talks/an-agent-that-fixes-its-own-mistakes).

**Source boundary:** LinkedIn's system and reported improvements are speaker accounts. SAP incidents, safeguards and tests are independent recommendations.

*Agent-reviewed educational interpretation; the SAP scenarios are practice cases, not production results. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a lost warehouse reply, a safe recovery decision and a test that counts actual writes.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained how to separate a proposed fix, comparison checks and release approval. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
