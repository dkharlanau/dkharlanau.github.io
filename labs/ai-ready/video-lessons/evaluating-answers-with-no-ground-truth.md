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
last_reviewed: 2026-12-30
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review rubric calibration, judge disagreement and critical safety checks; Netflix process remains attributed. Original recordings were not independently rechecked; current evaluator documentation and position-bias research checked; prepared paired-order exercise, no live SAP or vendor experiment claimed."
search_intent: "evaluate subjective AI architecture answers with calibrated human rubrics"
last_modified_at: 2026-12-30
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

**Principle: define what makes an answer acceptable before asking a model to judge it.** An evaluation should check the requirements and evidence that matter for the decision. It should not reward an answer simply because it looks like the one we expected.

An evaluation, or eval, is a way to compare an observed result with an agreed expectation. Sometimes it is quite simple. If a calculation must return one hundred and twenty euros, ordinary code can check that amount. But how do we assess an architecture recommendation? Two engineers may suggest different technologies and still satisfy the same business requirement.

This is where a rubric becomes useful. A rubric is a set of criteria that explains what we expect to find in a satisfactory answer. For an architecture proposal, it could ask whether the suggested design addresses a business requirement, explains the dependencies and distinguishes assumptions from established facts.

We can then choose the evaluator. A deterministic check is suitable for a fixed rule or a numerical result. A qualified person can settle a disputed requirement. A large language model, or LLM, can examine an explanation and suggest which criteria it satisfies. When we put a model in that evaluation role, we often call it an LLM judge.

The system around the judge has its own responsibilities. It assembles the question, the approved criteria, the candidate answers and relevant supporting information. It records the model's findings, verifies their format and decides whether the evaluation is complete. The judge can point to evidence in a proposal, but that is not the same as measuring the behavior of a solution or authorizing it for use.

I would distinguish three questions. Does a proposal violate an agreed requirement? Does it describe a credible design worth testing? And has an implementation demonstrated the required behavior? We need different evidence for each answer. Let's work through a familiar integration decision.

## Two reasonable proposals until we know the deadline

Let's look at a small example. A customer corrects the shipping address for an order. Somebody at the warehouse is about to print the delivery label, but their workstation still shows the old address.

The business has agreed that the address correction should reach the packing station within two minutes.

One architect says we should publish an event whenever the order system accepts a correction. An event is a record that something happened, which a receiving service can process.

Another architect says the packing station could look for changes every thirty seconds. That's polling: the receiving application periodically asks a source whether new information is available.

Which proposal satisfies the requirement?

Before we can answer, we need to decide what those two minutes actually measure. For this example, the clock starts when the correction is accepted by the order system. It stops when the relevant address version is applied at the packing station, where the employee prints the label.

The first architecture might publish the event immediately. But the receiving application could be unavailable or have a backlog. Publishing an event does not establish when it has been applied.

The second architecture asks for changes every thirty seconds. But one of its requests might time out, or the station might return the data to a queue and apply it later. A polling interval is not an end-to-end delivery guarantee.

Both proposals could be reasonable candidates for a controlled trial if they describe how to verify that the change has actually reached the station and what to do when the confirmation is missing. Neither has established that a deployed solution meets the deadline until it has been tested.

Now let's add a third proposal. The architect wants to export all changes once every hour. A correction that arrives just after an export may wait almost an hour before it is included. Under the fixed two-minute requirement, this schedule cannot work, even if the design is supported by good monitoring and reliable interfaces.

If the business didn't need the correction until the next morning, a batch solution might be worth considering. The problem isn't that batches are always bad. It's that this batch schedule conflicts with this particular requirement.

## Define checks people can disagree about clearly

Let's imagine we have several architecture proposals to assess and we want to develop a consistent way to review them.

I would first define the decision we are making. Are we choosing a candidate to test, or deciding that the implemented design is ready to put into production?

To select a trial, I want the proposal to explain how it intends to meet the two-minute requirement and measure the complete route. The design must also say how the station protects the business process when the latest address is not confirmed. If the design already contradicts the deadline, it should not be selected.

For a production release, we need evidence from actual execution. We would want records showing the time the source accepted a correction, the time the station applied that particular version, and the behavior under the failure conditions agreed for the trial. A sensible plan to measure those things does not establish that the result has been achieved.

Now we can build a rubric, which is a set of criteria that reviewers use to assess an answer.

Instead of writing "architecture is excellent," I would define questions that can be answered with evidence. Does the proposal measure from source acceptance to application at the station? Does it describe how to distinguish receipt of a technical message from application of the address? Does it explain what happens when the relevant version cannot be confirmed?

If we required a specific tool, we might accidentally reject a perfectly suitable architecture. The event design could use an application-level receipt. The polling design could read the version that is currently applied at the station. Both may provide evidence of the same business outcome, although their technical implementations look different.

Try giving these cases to two people who understand the process. Ask them to review independently before comparing the results.

One reviewer might accept a proposal because it includes an acknowledgement. The other might reject it because the acknowledgement only proves that an HTTP request was received. I wouldn't resolve that disagreement by averaging the two ratings. It tells us something is missing from the criterion. We both need the relevant version to be applied at the station, so let's state that explicitly.

Sometimes the business itself has not decided how to handle a late correction. Does the station block label printing, warn the clerk, or allow a particular exception? That is not something a grader should quietly decide. The rubric can identify an unanswered requirement and direct it to the appropriate owner.

Once the expected evidence is clear, the reviewer can accept multiple convincing ways of meeting the requirement.

## See whether the model is grading the engineering

Now suppose the team has a considerable number of written designs and wants help reviewing them.

A language model used as a judge can read a proposal, compare it with the rubric, and suggest which criteria the proposal satisfies. It can also identify the passage in the document that supports each assessment. I would try that as a way to help organize the review, not as a way to measure a system that hasn't been built.

Let's give the judge a clear example. One proposal is written in polished, persuasive English. It promises that an event is instant and that the architecture is reliable by design. A shorter proposal is less elegant but defines the exact start and finish of the two-minute measurement, includes an application-level confirmation and handles missing proof.

If the judge prefers the first response because it sounds more sophisticated, it is not applying our engineering criteria well enough.

I would test the judge using examples that people have already reviewed. Include two descriptions of an equivalent design, written in different styles. Include two similarly polished descriptions where one violates the deadline. If the judge is comparing two candidates, reverse their order and see whether the decision changes for no technical reason.

This is a kind of calibration: comparing a measuring instrument with a reference we trust for the intended job. Here the reference comes from independently reviewed responses under an agreed rubric. It's not a claim that human reviewers always agree or that an AI judge is always wrong. It's a way to discover whether the instrument preserves the distinctions that actually matter.

Ordinary code can perform some of those checks very directly. It can compare a proposed export interval against a fixed deadline, or calculate the time between two recorded timestamps. A process owner can settle the requirements. A model may help reviewers find and explain differences in written proposals.

## Does the judge prefer the proposal or its position?

We can make the order check much more useful by deciding how to interpret the two results before we run the model.

Return to the warehouse case. We have an event-based design and a polling design. In this example, both explain how to confirm that the station has applied the correct address and how to handle missing confirmation. The business also wants us to consider maintainability. A pairwise comparison asks the evaluator to assess two proposals against that same set of requirements.

Give the judge the event proposal first and polling second. Ask it to say which proposal is stronger for the defined purpose, or to report that there is no meaningful preference or insufficient evidence. Suppose it chooses the first proposal.

Now give it the same two texts, the same evidence and the same rubric in the opposite order. Polling is first, and the event proposal is second. The judge again chooses the first proposal.

This is not two votes in favor of the event design. The first result refers to events, while the second refers to polling. The evaluator's position preference has remained the same, but its preference between the actual proposals has changed.

Imagine that we store the model's answers in a spreadsheet as A and B. If those letters refer to the positions shown to the model, a later calculation cannot treat them as permanent names for the designs. We need an identifier attached to the proposal itself. That identifier stays the same when we swap the presentation order.

<figure>
  <img src="/assets/img/articles/judge-position-identity.svg" alt="The same two proposals appear in opposite orders. Selecting the first position in both turns selects Event and Poll respectively, so the gate sends the conflicting comparison for review." width="440" height="560" loading="lazy" decoding="async">
  <figcaption>Map a position back to the proposal identity before combining judgments.</figcaption>
</figure>

The comparison software should retain the original arrangement for each trial. When the model reports a preference, the software uses that arrangement to identify the selected proposal. In our example, I would hold a comparison with conflicting preferences for review. If the model chooses the event design in both arrangements, the preference is consistent across those two trials. It might still be a bad judgment.

A problem I often see in evaluating systems is that people use consistency as if it meant correctness. Imagine a judge that always prefers hourly batches in this particular warehouse scenario. It might select the hourly proposal regardless of where we place it. Our order test would find a stable preference, even though the agreed deadline rules that proposal out. Stability tells us something about the evaluation process. It doesn't settle whether the business requirement is met.

This is why I'd keep the deterministic checks separate from the comparative score. A proposal that breaks a hard requirement must not become eligible because a model prefers its writing or finds its architecture easier to maintain. We can use a comparison to help choose among designs that are eligible to test. We still need the evidence from the actual trial before approving an implementation.

What would I build to explore this? A small evaluation harness with a set of reviewed proposals, stable identifiers, one version of the rubric and two independent orders. An LLM can return an explicit choice and the supporting text, or report insufficient evidence. The application verifies both judgments refer to the intended pair and that the scheduled orders are complete. It records agreements, conflicting preferences, ties and unresolved results separately.

If one judgment is missing, do not record a completed comparison. If both are ties, don't convert that to a winning proposal. If the two disagree, investigate rather than pretending that two model calls constitute independent human votes. On a real benchmark, random variation can also cause a disagreement. A flipped preference in one pair alone does not establish a persistent position bias. Repeat the experiment with reviewed examples and both orders, account for the additional calls, and compare the results with expert decisions.

I'd investigate the judge's false approvals on hard constraints before allowing it to help with important decisions. If we adjust its instructions based on the failures we found, those examples become development material. We need separate examples to evaluate the revised judge. And we should also check false refusals, because we don't want it to reject valid polling architectures just because our first successful example used events.

The local exercise with this lesson illustrates grading and eligibility using practice proposals. It does not measure delivery latency or the accuracy of a live judge. If you build an evaluation service, preserve the rubric version, judge configuration and reviewed evidence so you can investigate disagreements later.

Let's finish with the two architects from the beginning. The event and polling designs may both be legitimate, provided they meet the same agreed criteria. The hourly export does not meet the fixed timing requirement, however nicely it is described.

That's the kind of judgment we want the evaluation to support: identify the requirement, distinguish a plan from measured evidence, and make a defensible decision about the next step. The grade itself is less interesting than being able to explain why the proposal earned it.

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


### Replay an order-sensitive judge without calling a model

The [MT-Bench and Chatbot Arena study](https://arxiv.org/abs/2306.05685) examines position and verbosity effects. The [systematic position-bias study](https://arxiv.org/abs/2406.07791) examines results across different judges and tasks. These motivate checking both arrangements; they are not a measurement of this warehouse scenario.

This small example uses prepared verdicts. The program knows the stable IDs of two proposals and verifies that exactly the two required arrangements were assessed. It handles ties, abstentions and missing or malformed reports separately. A consistent preference is not an eligibility or release decision. Save as `pair_review.py` and run with Python 3.10 or later.

~~~python
from dataclasses import dataclass


@dataclass(frozen=True)
class Judgment:
    order: tuple[str, str]
    verdict: str


def compare_pair(ids, results):
    if (len(ids) != 2 or any(type(i) is not str or not i for i in ids)
            or ids[0] == ids[1]):
        raise ValueError("expected two distinct proposal IDs")
    expected = {tuple(ids), tuple(reversed(ids))}
    seen = {}
    for j in results:
        if j.order not in expected or j.order in seen:
            raise ValueError("unexpected or duplicate arrangement")
        if j.verdict == "first":
            seen[j.order] = j.order[0]
        elif j.verdict == "second":
            seen[j.order] = j.order[1]
        elif j.verdict in ("tie", "abstain"):
            seen[j.order] = None if j.verdict == "abstain" else ()
        else:
            raise ValueError("unknown verdict")
    if set(seen) != expected:
        return ("incomplete", None)
    values = tuple(seen.values())
    if None in values:
        return ("unresolved", None)
    if values == ((), ()):
        return ("tie", None)
    if values[0] == values[1]:
        return ("consistent_preference", values[0])
    return ("conflicting", None)


ids = ("EVENT", "POLL")
rev = ids[::-1]
assert compare_pair(ids, [
    Judgment(ids, "first"), Judgment(rev, "second")
]) == ("consistent_preference", "EVENT")
assert compare_pair(ids, [
    Judgment(ids, "first"), Judgment(rev, "first")
]) == ("conflicting", None)
assert compare_pair(ids, [
    Judgment(ids, "tie"), Judgment(rev, "tie")
]) == ("tie", None)
assert compare_pair(ids, [
    Judgment(ids, "first"), Judgment(rev, "abstain")
]) == ("unresolved", None)
assert compare_pair(ids, [Judgment(ids, "first")]) == ("incomplete", None)
for bad in [
    [Judgment(ids, "first"), Judgment(ids, "second")],
    [Judgment(("OTHER", "POLL"), "first")],
    [Judgment(ids, "winner")],
]:
    try:
        compare_pair(ids, bad)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid pair accepted")
print("Eight paired-order checks passed; no model called.")
~~~

This example assumes the recorded arrangements really correspond to the same candidate text versions, source evidence, rubric and judge settings. A production harness must establish those identities and retain the raw evidence. For a consistent preference, check the selected proposal's eligibility separately with the earlier deterministic trial-review exercise. A repeated preference for a one-hour export does not override the two-minute requirement.

**Implementation options.** Python is sufficient for remapping verdicts and comparing recorded results. To run a larger evaluation suite, [Promptfoo documents rubric-based model graders](https://www.promptfoo.dev/docs/configuration/expected-outputs/model-graded/llm-rubric/) and [custom Python assertions](https://www.promptfoo.dev/docs/configuration/expected-outputs/python/). Configure the judge explicitly, keep deterministic checks independent, and retain each case's record. Model-graded assertions may call a configured model and incur charges; this exercise does not run them. The [OpenAI evaluation best-practices guide](https://developers.openai.com/api/docs/guides/evaluation-best-practices) discusses pairwise evaluation and calibration. Its [Evals migration guide](https://developers.openai.com/api/docs/guides/evals) documents that the hosted Evals service shut down on 30 November 2026; do not base a new integration on the retired endpoints. Current tools can change; the independent evaluation contract remains the same.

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
  <li><time datetime="2026-12-30">2026-12-30</time><span>Explained rubrics, evaluators and harness responsibilities before the warehouse case. Added a paired-order comparison with stable proposal identities, explicit ties and unresolved judgments; checked current evaluation tooling documentation.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a repeat-trial exercise comparing case stability at the same overall pass count.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Distinguished a trial from a release, added two defensible designs and a replay that catches a polished rule violation.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a packing deadline, independent review and tests that distinguish writing style from a requirement failure.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Added a timed warehouse example and a short exercise to separate an unmet requirement from missing evidence and reviewer preference.</span></li>
</ul>
