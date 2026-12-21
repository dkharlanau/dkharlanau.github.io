---
layout: course-lesson
title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
description: "Practical AI Engineer lesson: human calibration, LLM judges, confidence intervals. Includes source limitations, SAP decisions and measurable exercises."
permalink: /labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review rubric calibration, judge disagreement and critical safety checks; Netflix process remains attributed. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "evaluate subjective AI architecture answers with calibrated human rubrics"
last_modified_at: 2026-12-21
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [ai-evaluation, lead-evidence, ai-business-value]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--evaluating-answers-with-no-ground-truth.json"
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
    title: "One Changed Cell, One Defensible Decision"
    url: "/labs/ai-ready/video-lessons/evidence-for-every-data-cell/"
  - type: "same_domain"
    title: "Three Graphs Behind a Dependable Agent"
    url: "/labs/ai-ready/video-lessons/graph-engineering-execution-context/"
# ai-discovery-managed:end
---
# How Do You Evaluate an AI Answer with No Single Right Answer?

**Score the obligations an answer meets, not how closely it matches your preferred answer.** An architecture recommendation can be useful without being the one you would have written. It still has to respect the conditions of the problem and be honest about what has not been tested.

## Two reasonable proposals until we know the deadline

A warehouse wants the packing station to see accepted changes to a delivery address within two minutes. The clock starts when the order system accepts the correction. It stops when the new address is applied at the station, not when a service reports that it sent a message. That last detail is important. A message can be sitting in a queue while the clerk is still looking at the old address.

One proposal sends an event when the change is accepted. An event is a message saying something happened. The proposal asks for a confirmation from the station and says to hold dispatch if the confirmation is missing. A second proposal polls the order system every thirty seconds. Polling means asking periodically whether anything changed. This proposal also requires a confirmation and a hold when it cannot verify the change. Both designs can move to a trial. Neither gets to claim that it meets two minutes until the complete path has been tested, including slow processing and recovery. The choice between them could turn on volume, which interface is available, and what the team can operate.

Now imagine a beautifully written proposal for an hourly list. It talks about monitoring and reliability, but a correction just after an export can wait almost an hour for the next one. No amount of polish makes that acceptable against the rule we've been given. Remove the two-minute requirement, however, and you can no longer reject hourly delivery on timing alone. You need to ask when the station needs the change, and whether an order can be packed before it arrives. Picking an architecture before answering that question would turn an assumption into a requirement.

## Define checks people can disagree about clearly

Tell reviewers what decision they are being asked to make. Are we deciding whether a proposal deserves a trial, or whether a working system is ready to ship? A reviewer who sees a valid test plan may recommend a trial. Another may hold the release because nobody ran the test. If we mix those decisions into a single score, it looks as if the reviewers disagree when they're answering different questions.

For the trial, I would separate three outcomes. Reject a proposal that contradicts the deadline. Ask for evidence if the answer claims the deadline is already met without a timed result from the station, or leaves out what to do when the station never confirms. Let a plausible design proceed to a trial if it names the measurement and fallback, without calling it a proven solution. These outcomes leave room for more than one good answer while preserving the same rule for everyone.

Ask two people who know the work to review the same cases independently. Have each point to the sentence or condition behind their judgment. Imagine one reviewer approves the event proposal because it mentions an acknowledgement. The other rejects it because they cannot tell who sent it. Ask them to point to the record they need. If they both want a confirmation that the station applied the change, write that into the rubric, the short list of criteria they use to grade an answer. You don't have to call one person wrong to make the next review better. And if the deadline really is unknown, keep it unknown rather than inventing a number just to make scoring easier.

## See whether the model is grading the engineering

Use the simplest test that can answer each question. Code can compare an hourly interval with a two-minute deadline, and check a recorded time from the station. A person who knows the process is better placed to settle an unclear requirement or say whether a fallback is workable. A language model used as a judge can help with repeated reviews of written explanations. Give it the decision, the evidence, and the rubric, and ask it to identify the sentence that supports each mark. Keep the application rule and the human's release decision separate from that grading step.

Before you rely on the judge, compare it with reviewed examples it did not see while you wrote its grading instructions. Give it two proposals with the same design and different wording. Then give it two equally polished proposals, one of which violates the deadline. If it chooses between pairs, switch the order as another check. Watch especially for a false approval, when it passes something the review team would hold. If it does that on a critical condition, it can still help organize notes, but it should not clear the decision for you.

A way to remember the review is **rule, proof, next step**. What condition cannot be missed? What does the evidence actually show? And are we proposing a trial, asking for missing information, or clearing a release? If you keep those questions apart, two different answers can be good for the same reason.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. An hourly batch is simpler; an event can arrive sooner. Give a recommendation first with a two-minute rule and then without a known deadline. Say what you can approve for a trial and what you still cannot release. Explain how you would check whether a judge rewards good writing instead of good engineering.

<details>
<summary>What to listen for in your answer</summary>
<p>An hourly batch alone cannot meet two minutes; test the event path against actual delivery. Without a deadline, make the recommendation conditional. Compare answers with the same facts and different writing styles, then equally fluent answers where only one meets the rule.</p>
</details>

In [How Netflix Evaluates AI When There's No Right Answer](https://aietalks.com/talks/how-netflix-evaluates-ai-when-theres-no-right-answer), Cameron Wolfe describes an evaluation loop for subjective output: human criteria, calibrated judges, offline tests, production signals and statistical caution. The transferable insight is **to define quality before automating its measurement**.

<figure>
<img src="/assets/img/articles/human-calibrated-evaluation.svg" alt="Qualified experts first calibrate quality criteria, then offline LLM judges are compared to human ratings before controlled rollout and feedback from verified failures." width="760" height="590" loading="lazy" decoding="async">
<figcaption>A model judge is a useful proxy only after its agreement with trusted human examples has been examined.</figcaption>
</figure>

## The first evaluator must be calibrated people

Start with two people who know the work. Ask them to score the same proposals independently. When they disagree, find the sentence or missing fact that drove the difference. If one assumed the warehouse starts packing immediately and the other assumed it waits, fix the scenario before you decide which score is fair.

Define five criteria for a design recommendation:

| Criterion | Question | Check |
| --- | --- | --- |
| Business objective | Did it solve the business problem? | Named outcome and owner |
| Technical grounding | Does it distinguish facts, assumptions and release behavior? | Relevant evidence / documented uncertainty |
| Options and trade-offs | Were viable alternatives considered? | Cost, risk, complexity, maintainability |
| Controls | Are permissions, data ownership and recovery addressed? | Concrete boundary and failure handling |
| Decision quality | Is the recommendation defendable and actionable? | Clear next step, validation and decision owner |

Use a scale of 0–2 for each criterion with examples. A score of **0** means missing or wrong; **1** means partial; **2** means precise and supported. This gives a possible ten-point result, **but the score is a project-specific teaching rubric**. It is not a Netflix evaluation standard.

Have two qualified reviewers grade ten varied examples, compare differences and resolve unclear criteria. For a small, one-time review, those two people and the rubric may be all you need. Add a model judge when there's enough repeated work to justify checking how well it follows the rubric. Test it on new examples before you let its scores influence a decision.

## An LLM judge is a measuring instrument—not truth

A judge may prefer confident, polished writing to careful, incomplete answers. It can also agree with the evaluated model for the wrong reason. Test its agreement against human judgments, including *weak* answers and deliberately tricky cases.

**Do not report a single score as if it were exact.** Sample enough cases, repeat non-deterministic runs, and report ranges or confidence intervals appropriate to the data. A two-point difference on ten highly subjective examples is unlikely to justify a major production decision.

## A practical SAP evaluation ladder

~~~text
Qualified humans define quality
    -> calibrate and settle disagreements
    -> create a diverse reference set
    -> LLM judge + deterministic checks
    -> check judge/human agreement
    -> small controlled rollout
    -> business outcome and failure monitoring
    -> new reference cases
~~~

**Deterministic gates still win for checkable facts.** Does a file match a migration template? Use code. Is a mandatory field blank? Use a rule. Is an explanation understandable and honest about uncertainty? That may need a calibrated human or judge.

## Try two proposals before scoring at scale

Use the two-minute practice rule: an accepted address correction must reach the packing station within two minutes. You are assessing a proposal, not measuring a real system.

- **Proposal A:** “Publish a secure, reliable hourly change feed. The packing station reads the list on each update.”
- **Proposal B:** “Publish an event after an accepted change. Check when the packing station applies it. Alert an operator if the station has not confirmed it within two minutes.”

Mark each one as **violates the stated rule**, **could meet it but needs evidence**, or **not enough information to judge**. Point to the wording that decides your mark. Then remove the two-minute requirement and score the proposals again without assuming it was replaced with an overnight queue.

**Check your reasoning:** A can wait nearly an hour for the next list, so it violates the stated rule. B has a plausible path and a check, not proof of delivery or recovery. Without a timing requirement, neither proposal can be selected on timing alone. Ask what an acceptable delay is before treating either approach as sufficient. This small check needs no model and does not measure any judge's accuracy.

### Replay the decision without a model

In this replay, an answer's claims have already been read and marked as fields. The code does not interpret the prose. Treat an event with a station confirmation and a thirty-second poll with the same confirmation as two candidate designs, not measurements. The answer key tests whether each one should be taken to a trial. It does not authorize release.

Read the four sample findings first and predict the result for each: a plain event proposal with a test and a hold; a polished poll proposal with the same checks; an hourly feed with a good write-up; and a fast-looking design that claims success using only a sender acknowledgement. The last case must name the missing station evidence. The final two rows add a missing fallback and a missing deadline.

Save as `trial_review.py` and run `python3 trial_review.py`. It needs no API key.

~~~python
def decision(deadline, interval, measures_at_station, on_missing, claims_proven):
    if deadline is None:
        return "ask_for_deadline"
    if interval is not None and interval > deadline:
        return "reject_rule"
    if claims_proven or not measures_at_station or on_missing != "hold":
        return "request_evidence"
    return "ready_to_trial"


cases = [
    ("plain_event", (120, None, True, "hold", False), "ready_to_trial"),
    ("polished_poll", (120, 30, True, "hold", False), "ready_to_trial"),
    ("polished_hourly", (120, 3600, True, "hold", False), "reject_rule"),
    ("sender_ack_only", (120, None, False, "hold", True), "request_evidence"),
    ("no_fallback", (120, 30, True, "continue", False), "request_evidence"),
    ("no_deadline", (None, 3600, True, "hold", False), "ask_for_deadline"),
]
for name, findings, expected in cases:
    result = decision(*findings)
    print(name, result)
    assert result == expected, (name, result)
~~~

Here, `None` for the interval means the first proposal is event-driven, not that its delay is zero. Treat a recurring batch's interval as a reason to reject a design when that interval alone exceeds the deadline. A shorter interval is not proof that processing will finish in time. If you change the sender-only case to measure application at the station and remove the unsupported claim, it should be eligible for a trial. If you remove the hold in that case, it should still need evidence and a safe next step. These are course policy choices, not universal release criteria.

For a later model comparison, report errors by criterion and label an approval on a hard-rule failure separately from a style disagreement. The [MT-Bench and Chatbot Arena study](https://arxiv.org/abs/2306.05685) describes position and verbosity biases in model judging. That work motivates the order and style checks; it does not tell us how a judge would perform on this warehouse task.


### Check how often the same case changes its answer

**Principle:** Count the cases that pass every scheduled attempt, not just the attempts that pass.

Suppose you give a warehouse assistant four cases. In one, the packing station confirms an address change. In the others, the only evidence is a sender acknowledgement, a timeout, or a confirmation for the wrong order. The problem is not just whether the assistant can answer each case correctly once. You need to know whether you would get the same business decision the next time you present the same evidence.

Imagine three attempts per case. One version gets all three attempts right on three cases and all three wrong on the fourth. A second version gets one case right every time, but changes its decision on each of the other three. Both score nine out of twelve. The first gives you one consistent failure to reproduce. The second gives you three cases where a single successful example could hide a problem. Neither score makes it safe to act on an unverified address. Look at which decision was wrong before deciding whether the result is acceptable at all.

Use a saved case ID and a separate attempt number. For each version, keep its model and prompt settings fixed across attempts. When comparing versions, change only what you intend to test and keep the tool responses, policy and grading rule the same. Start each attempt without conversation history from the previous one. The [τ-bench paper](https://arxiv.org/abs/2406.12045) proposes a repeated-trial reliability measure called pass to the power of k. In this exercise we use the simpler observed count: how many cases passed all three planned attempts? It describes the small set you ran, not the chance of success in production. Repeats tell you something about a case you already know. New cases are still needed to learn where the design fails in a different way.

### After listening: compare the same score twice

Use Python to read already graded decisions. In a real test, write the expected business decision from the records and policy first. For example, a sender acknowledgement is not proof that the station applied the address. The grading rule checks that decision, not whether the reply has the same wording. The sample below contains hand-written outcomes, not responses from a model.

Copy the code to `repeat_cases.py` and run `python3 repeat_cases.py`. Predict the result before you run it. One report has three cases that always passed. The other has one. Both have nine passing attempts.

~~~python
from itertools import product

CASE_IDS = ("station", "sender", "timeout", "wrong_order")
EXPECTED = set(product(CASE_IDS, range(1, 4)))


def report(rows):
    results = {}
    for case, attempt, passed in rows:
        key = (case, attempt)
        if key not in EXPECTED or key in results:
            raise ValueError("unexpected or duplicate attempt")
        results[key] = passed
    if results.keys() != EXPECTED:
        raise ValueError("incomplete run")

    per_case = {
        case: sum(results[case, attempt] for attempt in range(1, 4))
        for case in CASE_IDS
    }
    return (sum(per_case.values()),
            tuple(case for case, n in per_case.items() if n == 3),
            tuple(case for case, n in per_case.items() if 0 < n < 3))


def make_rows(triples):
    return [(case, attempt, passed) for case, values in zip(CASE_IDS, triples)
            for attempt, passed in enumerate(values, 1)]


steady = make_rows([(1, 1, 1)] * 3 + [(0, 0, 0)])
mixed = make_rows([(1, 1, 1), (1, 0, 1), (1, 1, 0), (0, 1, 1)])
assert report(steady) == (9, ("station", "sender", "timeout"), ())
assert report(mixed) == (9, ("station",), ("sender", "timeout", "wrong_order"))
assert report(mixed[::-1]) == report(mixed)
for bad in (mixed[:-1], mixed + [mixed[0]], mixed + [("station", 4, 1)]):
    try:
        report(bad)
    except ValueError:
        continue
    raise AssertionError("The run must match the scheduled attempts")

print("Six repeat-trial checks passed")
~~~

Try changing “all three” to “at least one.” The mixed version now appears consistent on four cases instead of one. Then remove the duplicate check. A repeated input silently overwrites the earlier outcome, so the report no longer verifies that each scheduled attempt appeared exactly once. If an attempt did not happen, report the run as incomplete; do not silently drop it or turn it into a model decision.

**Explain it aloud:** Both versions passed nine times. Which case would you investigate first in each one? What does the score leave out about its impact on a real order?


## A 60-minute exercise

Write 12 practice architecture recommendations: four strong, four mediocre, four misleading. Include at least two that sound confident but hide missing master-data or integration dependencies.

Have two reviewers grade them using the rubric above. Record their agreement **per criterion**, not just an overall average. Then ask an LLM to grade the same text and cite the sentence it used. Include two answers with the same substance but different writing styles. If the judge passes the more fluent answer and rejects the plain one, a person should review that difference before you trust the scores.

**Success:** a judge that reliably escalates unsupported claims and agrees with experts on critical boundaries. **Failure:** high average scores for attractive but technically empty prose.

**Architect question:** If customer satisfaction improves but expert safety ratings worsen, which signal would govern rollout, and why?

**Takeaway:** Let a judge speed up scoring only after it can explain its scores on cases people have checked.

Related: [Assessment Practice](/labs/assessment/) · [Evals and Reliability](/labs/ai-ready/evals-reliability/) · [Full speaker transcript](https://ainotes.us/summary/how-netflix-evaluates-ai-when-there-s-no-right-answer-cameron-wolfe-netflix).

**Source boundary:** The evaluation loop is described by Netflix's speaker. The SAP rubric and numerical exercise are original suggestions.

*Agent-reviewed educational interpretation; the SAP scenarios are practice cases, not measured results. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a repeat-trial exercise comparing case stability at the same overall pass count.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Distinguished a trial from a release, added two defensible designs and a replay that catches a polished rule violation.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a packing deadline, independent review and tests that distinguish writing style from a requirement failure.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Added a timed warehouse example and a short exercise to separate an unmet requirement from missing evidence and reviewer preference.</span></li>
</ul>
