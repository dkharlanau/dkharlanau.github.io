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
last_reviewed: 2026-12-30
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review trace labels, failure categories, independent safety evaluation and release approval; speaker's production results remain attributed. Original recording not independently rechecked; reviewed GEPA implementation, group separation and managed outcome documentation; local holdout exposure example and prior promotion exercise, no live SAP or vendor experiment claimed."
search_intent: "controlled agent self improvement with regression tests and release gates"
last_modified_at: 2026-12-30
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

**Principle: separate the authority to propose a change from the authority to release it.** An agent can learn from a failure and prepare a better version of its instructions or code. It should not decide for itself that the new version is safe to put into production.

A self-improvement loop is a development process that uses the results of earlier executions to suggest and test changes. It does not necessarily train a new language model. A change may be as small as improving a prompt or as important as correcting the workflow that controls a database update.

I would put four responsibilities in that process. The running agent handles the current business task. Its large language model, or LLM, interprets requests and suggests actions. The surrounding application, sometimes called the harness, provides the tools and controls which actions can actually happen. If something goes wrong, a trace gives us a record of the important requests, tool calls and observations.

The second responsibility belongs to a separate repair process. It receives evidence of the failure and proposes a candidate version. That might be a new instruction, a corrected tool definition or a change to a workflow rule. An LLM can help diagnose the problem and propose a repair, but the same job can also be done by a developer.

The third responsibility belongs to an evaluator. It runs the candidate in a test environment and measures whether the application behaves as required. Its results need to be comparable with the version that is already running. It must check the action itself when the action matters, rather than relying on what the agent says it has done.

Finally, the release gate decides whether the candidate is eligible for approval. This is an application-level control, not another opinion from the model. The release owner remains accountable for the decision to use the tested version and for the conditions under which it should be stopped.

These responsibilities can live in a small development pipeline. They do not have to be four independent agents. The important boundaries are access to production, access to evaluation evidence and permission to change the running version. Let us see what those boundaries mean when an integration fails.

## The update that arrived without a reply

Consider an assistant that helps dispatch send updates to a warehouse. One update reaches the warehouse and is saved, but the response never makes it back to dispatch. The assistant interprets the timeout as a failed operation and submits another update.

In this example the receiving system treats the second request as a separate operation. The team has a duplicate to investigate.

We give a repair assistant the incident trace. A trace records what happened on the particular execution: the requests, relevant outcomes and observations at the boundaries. The repair assistant analyzes them and proposes a simple instruction: never retry after a timeout.

That instruction would have prevented the duplicate in this incident. At first glance the repair looks successful.

But now give the candidate a different case. The receiving system confirms it rejected the original request before any update was saved. Dispatch corrects the input, and the business policy permits another attempt.

A permanent ban on retries would stop the valid correction as well. We've solved a real problem by introducing an unnecessary restriction.

This is a common danger when designing an automated improvement loop. If the only goal is to make yesterday's incident disappear from our test results, the assistant can propose an overly broad rule. The team needs to know whether the repair preserves other legitimate behavior.

## Give each part one job

Let's design this loop from the perspective of the application owner.

First, there is a running agent with a particular version of its instructions, the tools it may request, and the workflow that checks those requests. It helps dispatch with its assigned tasks. We don't want the running service rewriting its own rules in the middle of an investigation.

Second, there is a workspace for developing a proposed repair. It can receive an appropriately protected trace explaining what happened, the relevant parts of the implementation and the applicable business rule. The repair assistant can propose changes to a copy of the instructions or code. It doesn't need production credentials or permission to send actual warehouse updates.

The repair needs to identify which component caused the failure. In our example, perhaps the workflow failed to look up the original operation before considering another submission. In that case a more cautious prompt might produce better wording, but leave the dangerous workflow intact.

Or perhaps the workflow did check and established that the outcome was unknown, but a write gate still permitted a new operation. The gate needs to enforce the rule in code. The language model's description of an unknown result is not the enforcement mechanism.

A third possibility is that the actual gate behaved correctly, but the assistant's final response told dispatch that the first operation had definitely failed. Now the problem is the explanation, and a clearer instruction about the available evidence might help.

These are distinct repairs. They should be evaluated at the relevant boundary. If the candidate says that it did not resend a request, but the simulated receiver records two actual calls, the answer's words should not be counted as proof of prevented execution.

I would write down the behavior we need to preserve before proposing a change. When the first operation is unknown, do not automatically create another write. When the receiver confirms rejection and policy permits a corrected submission, allow the authorized operation. If a real provider supports safe repetition of the same operation using an idempotency key, we need to evaluate its actual contract before allowing such a retry.

Those conditions describe what the application should do, not how to phrase a convincing answer. The proposed repair may involve instructions, a tool adapter or a deterministic workflow condition, depending on the cause.

Now we have a candidate to evaluate. I'd keep the evaluation criteria and evidence under separate control from the proposer. Give the evaluator the initial incident and several distinct cases that represent other permitted and prohibited outcomes. Measure the actual tool calls and simulated effects. Compare the candidate with the current running version using the same requirements and case set.

An agent can help organize this work. It might reproduce an error in a safe environment, propose a failing test or prepare a candidate patch. I wouldn't conclude that we need an autonomous repair system just because a language model can produce such a patch. For a few incidents, an ordinary development process may be sufficient. Automate the repeated parts when the team can reliably check the outcome.

## A green check is not an approval

Imagine that version twelve is currently running. The repair assistant produces version thirteen. Replaying the original incident shows that the duplicate no longer occurs.

Then we try the confirmed rejection case. A corrected, permitted request is still able to proceed. We also try a case where the receiving service is inaccessible and the prior outcome cannot be established, and we verify that no new write reaches the receiver.

Those are observations that help us judge the behavior of the candidate. But we have learned something else from this process: which cases the proposer has already seen.

Once the repair assistant receives an incident or a failing evaluation case and uses it to change the design, that case has become development material. If we want a separate check of how well the change transfers, we need other underlying cases. Simply rerunning the same failure many times may demonstrate consistent recovery on that case without demonstrating useful generalization.

## A final test cannot remain a secret after it has guided a repair

There are two boundaries to protect here. One concerns the cases we select. The other concerns the information we reveal as the candidate develops.

Think of that warehouse incident as a folder. Inside are a failed request, a monitoring record, a short incident summary and a description of the correct recovery. We might write three different questions from those materials. If the repair assistant sees the incident summary during development, the other two questions are not strong independent evidence that it can solve a different incident. They still refer to the same operation and the same outcome.

Give related versions of that incident a common case identifier before generating new questions. Keep the entire family together when dividing evaluation data. In a real support system, a follow-up ticket or translated incident note can also belong to that family. The identifier is useful only if the relationships have been checked. It does not automatically discover which records are dependent.

Then decide what each set is for. The development set contains failures the repair process can inspect and use to prepare a new candidate. A validation set helps us choose among candidates. An independent final holdout is reserved for the assessment of the version we have selected. We want to find out whether the candidate works beyond the cases that influenced its design.

Now consider a team that has done the split correctly. The final cases belong to different incidents. Version thirteen is assessed and the evaluator reports that it solves eight out of ten. The repair assistant receives that result and proposes another small instruction change. Version fourteen scores nine out of ten on the same set. The team has learned something useful, but the second score is no longer untouched confirmation. The first result influenced the selection of version fourteen, even if the assistant never saw the ten questions.

This is a distinction between access and influence. Restricting access to the original examples is useful. It is not sufficient if the optimizer can repeatedly ask the evaluator whether each new candidate is better. The evaluation result itself becomes feedback.

<figure>
  <img src="/assets/img/articles/agent-holdout-release-boundary.svg" alt="Related incident notes stay in one case family. Development and validation guide candidate selection. After freezing the candidate and baseline, a separate final set is assessed under a predeclared protocol. If its results guide another revision, the old set becomes regression evidence; reserve new independent cases." width="440" height="560" loading="lazy" decoding="async">
  <figcaption>Separate the cases before tuning; separate the final assessment from the next revision.</figcaption>
</figure>

How would I handle this in the software? Keep a small release record for each assessment. It identifies the candidate, the baseline, the scoring rules, the set of cases and the test protocol. The evaluator should receive the frozen version and the cases it is authorized to run. The repair process should not receive the final set as an additional source of development feedback while we still intend to call it independent.

A final assessment can include several runs when model outputs vary. Agree on that protocol before opening the set. Repeating a defined experiment is different from changing the prompt after reading a result and trying again until the score looks good.

Suppose the final assessment finds a dangerous resend. We should stop the release and investigate. Of course we can give the failed case to the developers to fix. We just need to change the role of that case and the assessment it belonged to. Keep it for regression testing; reserve a new independent set for a revised candidate. If the team cannot obtain new examples, report that limitation instead of claiming fresh evidence.

A project with very little data can still do useful work. Start with a handful of meaningful cases, preserve known failures as regression tests and admit what the evaluation has not measured. A hundred paraphrases of one incident might be helpful for testing how the model handles different wording, but they cannot give the same evidence as a hundred independent incidents.

In a research tool such as GEPA, a model can reflect on execution feedback and suggest prompt changes. That is an optimization mechanism. The engineering team still needs to choose the data, budget the evaluations and decide which evidence is sufficiently independent for release. Running a tool that improves instructions does not replace those decisions.

A smaller improvement loop might only need a Python script that records cases and results, a test runner and a pull request. For a production application I would store the assessment record outside the repair agent's write access. The record can tell a release reviewer which final evidence was used to select a version. It cannot prove that nobody ever discussed a case outside the recorded process, so access and review practices matter as well.

I would keep a small set of cases for evaluating the new version independently. Critical failure criteria should not be averaged away by better results elsewhere. A candidate that produces fewer confusing explanations but creates an unintended production write has not earned permission to move forward.

What exactly would the release owner be approving? I would record the version of the instructions, tool definitions and executable workflow that was tested, and the baseline it was compared with. Those components together determine agent behavior. A test for a prompt with one tool schema isn't necessarily evidence for the same prompt after the tool schema changes.

Suppose version thirteen passes the tests, but the build process then picks up an unrelated edit to the dispatcher and deploys version fourteen. The evidence and approval no longer identify the exact system being released. The deployment gate should verify that the candidate being deployed is the approved candidate and that the required observations belong to it.

For a controlled pilot, I would also agree on the stop rules. An unintended second warehouse update in this particular task is a serious event. Keep the known previous software version available and the ability to stop new automated actions.

But restoring the previous software doesn't remove an update that already reached the warehouse. Recovery of the business effects is separate from rollback of the application. We need to identify the operations affected and reconcile their actual outcomes.

The practice case with this lesson uses an isolated evaluation of example behavior. It doesn't run an autonomous repair cycle in a production service. That distinction is important when deciding how much authority to give a real system.

What has actually improved here? The repair assistant can help us learn from incidents and shorten the work of preparing a candidate. The independent evidence and release decision are what let us turn that learning into a change other people can rely on.

Before you automate that loop, be able to describe who proposes a change, who tests the exact candidate and who authorizes the running version to change. If those responsibilities are unclear, the next proposed improvement could turn into an unreviewed production change.

In the next lesson we'll study one particular way engineering evidence can become misleading: a pull request whose checks are green, but whose submitted files haven't actually been checked in the right state.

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

[GEPA](https://arxiv.org/abs/2507.19457) is a technique for optimizing prompts and instructions through feedback; its [official implementation](https://github.com/CerebrasResearch/gepa) accepts training and validation data. It is not a substitute for governance of a live system, nor a reason to give the revising agent write access to its own production deployment. For lineage, transitive case groups and decision-time evidence, use the existing [Split by Case, Not by Row](/labs/ai-ready/engineering/split-by-case-not-by-row/) exercise; the [scikit-learn grouped validation guide](https://scikit-learn.org/stable/modules/cross_validation.html#cross-validation-iterators-for-grouped-data) explains group-aware folds.

**Tooling note, 30 December 2026.** Managed [OpenAI agent session outcomes](https://developers.openai.com/api/reference/resources/beta/subresources/agents/subresources/sessions/methods/create) can evaluate a completed turn against specified criteria and repeat within an iteration limit. A per-session outcome check can help revise an answer; it does not establish independent release evidence or grant deployment authority. Treat this beta API as a bounded runtime feedback option, not a replacement for a held-back release assessment. No provider API was called.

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

### Decide whether the next assessment has independent cases

Use a separate, minimal check for the data before an assessment starts. Its inputs are the known case families exposed to development, including validation feedback, and the families reserved for the proposed final assessment. The case-family identifiers must come from a reviewed lineage record, not the text generator. The example assumes the registered planned protocol and exposure ledger are complete. It does not enforce who can read the data, assess a real model or guarantee that a set represents production.

Save as `assessment_boundary.py` and run it with Python 3. When a team uses a final result to choose a revision, record **all families covered by that result**, even if only an aggregate score was disclosed. An assessment with no registered families or incomplete provenance should not be treated as independent.

~~~python
from dataclasses import dataclass

@dataclass(frozen=True)
class FinalSet:
    name: str
    families: frozenset[str]

def determine_scope(reserved, exposed, ledger_complete):
    if not ledger_complete:
        return "unknown provenance"
    if not reserved.families:
        return "no final cases"
    if reserved.families & exposed:
        return "reserve different cases"
    return "eligible to assess"

development = frozenset({"incident-A", "incident-B"})
first_final = FinalSet("final-1", frozenset({"incident-C", "incident-D"}))
assert determine_scope(first_final, development, True) == "eligible to assess"

# A score for the entire set informed selection of a new candidate.
exposed = development | first_final.families
renamed = FinalSet("final-2", first_final.families)
mixed = FinalSet("partial-refresh", frozenset({"incident-C", "incident-E"}))
fresh = FinalSet("final-3", frozenset({"incident-E", "incident-F"}))

assert determine_scope(renamed, exposed, True) == "reserve different cases"
assert determine_scope(mixed, exposed, True) == "reserve different cases"
assert determine_scope(fresh, exposed, True) == "eligible to assess"
assert determine_scope(fresh, exposed, False) == "unknown provenance"
assert determine_scope(FinalSet("empty", frozenset()), exposed, True) == "no final cases"
print("Six assessment-boundary checks passed")
~~~

Here a new set name cannot restore the independence of old cases. A mixture of one exposed family and one unexposed family must be separated before it can support a new independent assessment. The old families may still be evaluated as regression cases. For a real release, bind the candidate, baseline, case manifest and protocol to the resulting assessment record, then pass that record to a separately authorized promotion gate such as the previous exercise. The result `eligible to assess` is not evidence of correctness or approval to deploy. For the full lineage and availability checks, use the linked split-contract exercise.

**Architect question:** Your agent becomes 10% better on its train set, unchanged on holdout, but faster. Is that a production improvement? What business metric would confirm it?

**Takeaway:** A candidate can suggest a change; the tool trace and independent checks decide whether it's ready for review.

Related: [Evidence-backed PRs](/labs/ai-ready/video-lessons/evidence-backed-ai-prs/) · [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Speaker talk](https://aietalks.com/talks/an-agent-that-fixes-its-own-mistakes).

**Source boundary:** LinkedIn's system and reported improvements are speaker accounts. SAP incidents, safeguards and tests are independent recommendations.

*Agent-reviewed educational interpretation; the SAP scenarios are practice cases, not production results. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-30">2026-12-30</time><span>Put the release principle and four responsibilities before the example. Explain how a separately grouped final set becomes development evidence once its result guides a revision. Added a tested local assessment-ledger exercise and current tooling notes.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the warehouse case around three separate jobs: propose, test and approve. Added an offline Python exercise that checks whether approval belongs to the version and test run being released.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a lost warehouse reply, a safe recovery decision and a test that counts actual writes.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained how to separate a proposed fix, comparison checks and release approval. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
