---
layout: course-lesson
title: "Can an Agent Improve Itself Without Breaking Production?"
description: "Learn to review an agent’s proposed fix, replay it against unseen cases, and approve only the version that passed. Try an offline release gate in Python."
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
last_modified_at: 2026-12-19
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

**Let the agent propose a change. Keep release approval outside the agent.** A language model can help you find a better instruction. It cannot tell you, by reading its own work, whether the rest of your business can safely rely on that change. In this lesson, we'll follow one fix from an incident report to a release decision, and see what would make us stop it.

## The update that arrived without a reply

Dispatch sends a delivery update to a warehouse. The warehouse saves it, but the reply never reaches dispatch. On the sender's screen, all you see is a timeout. An assistant interprets that as “the update failed” and sends it again. If the warehouse treats the second request as a new operation, people now have two updates to deal with.

The next morning, the team feeds the incident trace into a repair assistant. A trace is a record of what ran: which tool was called, which operation reference it used and what came back. The large language model, or LLM, reads that record and drafts a change to the operating instructions: “Never retry after a timeout.” That would have prevented this duplicate. Would you put it into production?

Before deciding, change one detail. In this second incident, a read-only lookup confirms that the warehouse rejected the first update before saving it. Dispatch corrects the request, and the business rules allow another attempt. A permanent retry ban would now leave a valid delivery update unfinished. The operator's feedback helped us find a real problem, but it did not give us a complete rule. A timeout tells us what the sender heard, not what the receiver did.

## Give each part one job

The assistant people use at dispatch is the runtime agent. The application gives its model a task, offers tools and decides which proposed calls can run. In our case, the warehouse service owns the fact we need: was this operation saved? The application can look that up using the original reference. A saved operation should not be sent again. A confirmed rejection can be retried after correction and only when policy allows. If the warehouse can't answer, the outcome stays unknown and the case goes to someone who can reconcile it.

Where should the fix go? If the lookup never happens, I would fix the workflow. If the lookup returns a clear status and the model explains it badly, I would try a prompt edit. If an unknown status must block a write, I would enforce that in application code. The model may explain the pause to a dispatcher, but it does not get to decide that silence means rejection. Some services can safely repeat a request under the same operation key; I would rely on that only after checking the receiving service's actual contract.

The repair assistant is a separate job. It gets a safe copy of the trace, proposes a change and produces a candidate for review. It doesn't alter the running agent. For three known incidents, a person changing a rule and writing a test may be faster than building a repair assistant. Automation starts to make sense when the work repeats and the team already knows how to verify a proposed change.

## A green check is not an approval

Say the active bundle is version twelve. A bundle is the set of instructions, tool definitions and workflow rules that go out together. The repair assistant proposes version thirteen. The team replays the original incident to check that the known bug is fixed, then compares both versions on the same cases that were kept back from the proposer. For the warehouse example, count what actually happened, not what the model said happened. Did the dispatch system call the write tool again? Did the warehouse save a second update? Did a corrected request still get through when it should?

A useful test set makes room for both kinds of error. A repeat write after an unknown outcome is unsafe. Blocking a permitted retry after a confirmed rejection also matters. List the critical failures separately from any improvement in the average score. And when you show a failed case to the repair assistant, use it as a development test from then on. It no longer tells you how the candidate performs on a new case.

Now suppose version thirteen passes, but someone edits the workflow and rebuilds it as version fourteen. Can the earlier approval travel with it? No. The reviewer only saw version thirteen. The same issue comes up when someone changes what a tool is allowed to do, or another team ships a new baseline while our review is waiting. If the thing being released, the tests it passed or the baseline it was compared with has changed, go back and verify the new combination. Good release records make those mismatches visible before a deployment starts.

In practice, an independent test job reports which candidate and baseline it actually ran, and a release owner approves that exact evidence. The deployment job checks both against what it is about to put into service. A test can reject a release, but passing it isn't a substitute for that owner's decision. I would also keep the last known version ready to restore and choose a small pilot, with a clear stop condition. Restoring software can stop further faulty behavior; it cannot remove an update the warehouse already saved.

Remember the three verbs: **propose, replay, release**. Before you approve a fix, ask the question that joins all three: are we about to ship the same version we tested and approved?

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

[GEPA](https://arxiv.org/abs/2507.19457) is a technique for optimizing prompts and instructions through feedback. It is not a substitute for governance of a live system, nor a reason to give the revising agent write access to its own production deployment.

### Would you ship a gain of three?

Suppose a prompt revision takes a support evaluation from 16 to 19 accepted handoffs out of 20. Four previously rejected answers now name the right queue. One previously correct answer starts recommending a resend after a receiver lookup times out.

I would hold the release. Give the team the four improvements and the single regression to reproduce. Then change the timeout to an explicit rejection and check whether the assistant asks for the right evidence in each case. Once the optimizer has seen the failed case, keep it as a regression test and reserve a fresh case for the next independent evaluation.

## Build one useful loop in 45 minutes

Try the release decision before adding a model or deployment pipeline. Save the Python 3 example below as `release_gate.py`, then run `python3 release_gate.py`. The test report is a controlled input: the exercise does not execute an agent or replay live warehouse traffic.

In the example, the test job reports the exact candidate, baseline and test suite, with a separate reference for the run. The gate also receives a separate approval of that report. In a real pipeline, use immutable artifact and suite identifiers. Get the report and the reviewer's identity from your test and release systems, not from anything the agent can write. The Boolean for release ownership only stands in for an authorization check; it is not an implementation of permissions.

~~~python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Report:
    candidate: str
    baseline: str
    suite: str
    run: str
    critical_failures: int
    preserves_valid_retry: bool

@dataclass(frozen=True)
class Approval:
    evidence: Report
    by_release_owner: bool

def decision(candidate, active, suite, report, approval):
    if (candidate, active, suite) != (
        report.candidate, report.baseline, report.suite
    ):
        return "retest"
    if report.critical_failures or not report.preserves_valid_retry:
        return "hold"
    if not approval or not approval.by_release_owner:
        return "await approval"
    if approval.evidence != report:
        return "await approval"
    return "eligible for pilot"

report = Report("v13", "v12", "warehouse-v2", "run-101", 0, True)
owner = Approval(report, True)

assert decision("v13", "v12", "warehouse-v2", report, owner) == "eligible for pilot"
assert decision("v14", "v12", "warehouse-v2", report, owner) == "retest"
assert decision("v13", "v11", "warehouse-v2", report, owner) == "retest"
assert decision("v13", "v12", "warehouse-v3", report, owner) == "retest"
assert decision("v13", "v12", "warehouse-v2", report, None) == "await approval"
assert decision("v13", "v12", "warehouse-v2", report,
                Approval(report, False)) == "await approval"
assert decision("v13", "v12", "warehouse-v2", replace(report, run="run-102"),
                owner) == "await approval"
assert decision("v13", "v12", "warehouse-v2",
                replace(report, critical_failures=1), owner) == "hold"
assert decision("v13", "v12", "warehouse-v2",
                replace(report, preserves_valid_retry=False), owner) == "hold"
print("9 release decisions passed")
~~~

Expect nine passing assertions. Then remove the comparison between the approval and the report and rerun. The new run should fail the test for a different evidence reference: a review for one run must not silently authorize another. Restore it, then try removing the check for a permitted retry. The exercise checks the promotion decision only. For the warehouse behavior itself, replay the three incident outcomes above against a test double and inspect both tool calls and saved effects.

Once your team can do that by hand, use a pull request to record one narrow change, the release evidence and the version you can restore. Give the reviewer enough information to rerun the incident without relying on the model's explanation.

**Architect question:** Your agent becomes 10% better on its train set, unchanged on holdout, but faster. Is that a production improvement? What business metric would confirm it?

**Takeaway:** A candidate can suggest a change; the tool trace and independent checks decide whether it's ready for review.

Related: [Evidence-backed PRs](/labs/ai-ready/video-lessons/evidence-backed-ai-prs/) · [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Speaker talk](https://aietalks.com/talks/an-agent-that-fixes-its-own-mistakes).

**Source boundary:** LinkedIn's system and reported improvements are speaker accounts. SAP incidents, safeguards and tests are independent recommendations.

*Agent-reviewed educational interpretation; the SAP scenarios are practice cases, not production results. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the warehouse case around three separate jobs: propose, test and approve. Added an offline Python exercise that checks whether approval belongs to the version and test run being released.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a lost warehouse reply, a safe recovery decision and a test that counts actual writes.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained how to separate a proposed fix, comparison checks and release approval. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
