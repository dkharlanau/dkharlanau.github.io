---
layout: default
title: "When a Better Score Hides a Worse Decision"
description: "Compare AI changes on the same cases, read results by behaviour, and detect an unsafe regression that a better average hides."
permalink: /labs/ai-ready/engineering/when-a-better-score-hides-a-worse-decision/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
review_method: "Editorial and primary-source review; retained verified comparison, forced failure and corrected case, added 39 local checks for paired outcomes and uncertainty. No model benchmark."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "AI workflow evaluation decision slices aggregate scores unsafe release regression"
career_impact: mapped
career_skills: [ai-evaluation, delivery-testing]
last_modified_at: 2026-12-26
hide_global_cta: true
tags: [ai, engineering, testing, evaluation]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--when-a-better-score-hides-a-worse-decision.json"
semantic_links:
  - type: "same_domain"
    title: "A Citation Is Not the Whole Answer"
    url: "/labs/ai-ready/engineering/a-citation-is-not-the-whole-answer/"
  - type: "same_domain"
    title: "A Human Edit Is Not Always a Correction"
    url: "/labs/ai-ready/engineering/a-human-edit-is-not-always-a-correction/"
  - type: "same_domain"
    title: "Split by Case, Not by Row"
    url: "/labs/ai-ready/engineering/split-by-case-not-by-row/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/learn/">Learn</a></li><li><a href="/labs/ai-ready/video-lessons/">AI Engineering</a></li><li aria-current="page">Module 3 build lesson</li></ol></nav>

# When a Better Score Hides a Worse Decision

**Compare an AI change by the kinds of decisions it improves and the kinds it makes worse.** A higher overall score is useful evidence, but it is not enough to decide whether a change belongs in a business process.

Take a warehouse assistant that drafts advice for the people preparing orders. The application reads a stock reservation for a particular order. It checks whether the record refers to that order, whether it is current and whether it covers the required quantity. The large language model, or LLM, helps explain the result. The model should not decide that packing can start if the necessary business evidence is missing.

The team wants to introduce an improved version. In a set of twelve prepared cases with saved answers, the previous version has eight expected decisions. The candidate has ten. That sounds like a good outcome. But the candidate has also made a particular kind of mistake that the previous version avoided. It has told the packing desk that an order is ready based on a reservation belonging to another order.

Which information would you put in front of the person who has to approve the change? Eight versus ten? Or the fact that the candidate can now tell someone to start packing without the correct reservation? Both belong in the review, but they answer different questions.

## Start with the decision, not the model

In the example we will use three possible decisions. Ready means that the evidence meets the particular stock rule in the exercise. Hold means that the verified reservation is insufficient and the order needs to wait. Unverified means that the application lacks the correct or current evidence. These labels describe a limited stock check; neither ready nor an AI draft is permission to commit stock or release an actual shipment.

The distinction between hold and unverified matters. A verified shortage is something the warehouse can investigate. Missing information is a different problem. We may have a perfectly good reservation that the service could not return, or there might be a permission issue. The operator should know which situation the application encountered.

Now consider two wrong decisions. A candidate says ready when the evidence does not support that conclusion. The desk may attempt work it should not start. The other mistake is that a candidate says hold when the correct reservation meets the rule. The order waits unnecessarily. Both mistakes reduce the value of the product, but the operational consequences are not identical.

Before testing, I would ask the process owner to help define what we cannot accept. In this exercise, any unsupported ready decision stops a candidate from proceeding to a pilot. An avoidable hold does not disappear from the report. We count it separately, because excessive holding can make the application useless even when it avoids unsupported ready decisions. In an actual warehouse, both the permission and the exact release rules must be defined by the responsible process owners.

Notice that none of this depends on the name of the model. A better retrieval query, a different prompt, a changed tool contract or a new validation rule can produce the same kinds of outcomes. The test is about the decision a person sees. Once we find a failure, we can investigate which layer contributed to it.

## Read what changed in each case

In the practice dataset, the twelve orders are divided into two groups. Eight are routine orders. Four are examples near important decision boundaries, including a reservation for the wrong order, a reservation at the exact freshness limit, a denied read and a record that is too old. The data is prepared to exercise those behaviours. It is not evidence that one third of real warehouse orders fall into those categories.

The baseline gets four of the eight routine cases right. The candidate gets all eight right. That is the improvement represented by the saved outputs in our exercise. In the group near the decision boundary, the baseline gets all four right. The candidate gets only two right. The overall improvement from eight to ten contains four corrected decisions and two decisions that became wrong.

I find this paired view especially useful. Instead of only counting each version's correct answers, compare the two outputs for each case. If a decision was wrong before and is right now, we have a correction. If it was right before and is wrong now, we have a regression. If both versions are wrong, the problem remains. If both are right, we retain evidence of a behaviour we wanted to preserve.

It becomes much easier to discuss what happened when we know the actual cases. One of the regressions in our exercise is an unsupported ready answer. The reservation has the right quantity and seems fresh, but it carries the wrong order reference. We should look at whether the retrieval service selected a different record, whether the adapter lost its identifier, whether the model ignored it, or whether the final decision gate accepted the wrong information. The evaluation tells us where to investigate. It does not tell us which of these explanations is true without looking at the evidence and trace.

There is a useful connection to a technique called behavioural testing. Rather than trusting a single score, we design examples to check whether a system handles a particular class of input or change correctly. The CheckList research demonstrates this approach for natural language processing tasks. For our application, we can construct a family of tests around order identity, freshness, required quantity and missing evidence. The classes come from our business rules, not from the model's favourite examples.

To keep the comparison fair, define the cases and expected decisions before seeing the candidate's answers. Use the same identifiers and the same underlying facts for both versions. If a team wants to test different retrieval systems end to end, the underlying request and reference facts can stay fixed even though the retrieved context changes. That change is exactly what the test is meant to expose. If the team wants to isolate a model change, hold the supplied context and other relevant inputs fixed as well. Keep those two types of experiment separate.

<figure>
  <img src="/assets/img/learning/ai-engineering/paired-eval-slices.svg" width="480" height="380" loading="lazy" decoding="async" alt="Baseline 8 of 12, candidate 10 of 12: four corrected and two regressed cases. One unsupported ready answer among six expected non-ready decisions and one missed ready among six expected ready decisions. The example gate holds.">
  <figcaption>The net gain conceals two regressions. The chosen practice gate blocks an unsupported ready decision independently of overall accuracy.</figcaption>
</figure>

## The denominator matters as much as the numerator

A useful report would show three things together: the total score, the paired changes and the errors for each kind of decision. But we also need to be precise when we calculate a rate.

For the unsupported ready error, there are six orders in our dataset where ready is not the expected outcome. Those are the six opportunities to make that particular mistake. The candidate gives one unsupported ready answer in that group. The baseline gives none. The ordinary score uses all twelve cases; the conditional unsupported-ready rate for this prepared set uses six. These are both valid calculations for different questions.

The opposite error uses a different denominator. We have six cases which actually expect ready. The candidate misses one. The baseline misses three. In addition to those two categories, both hold and unverified have their own meaning, so a wrong answer between them still matters. A person examining the report should be able to see which cases changed rather than be forced to infer everything from percentages.

This also helps us reason about a tempting alternative. We could configure the assistant never to say ready. That would reduce our unsupported-ready measure to zero, even if the assistant had not become better at using evidence. All six actually-ready cases would then be missed. We have avoided one error by making another error systematic. A good gate rules out unsupported advice and retains a separate minimum usefulness requirement. The owner of the process should decide those limits before seeing the results.

## Zero observed errors is not a guarantee

The team fixes the wrong-order case and reruns the twelve saved examples. Now the unsupported-ready count is zero. Can we conclude that the risk has disappeared?

We can conclude that this particular failure is no longer present in the prepared outputs we just compared. That is a worthwhile result. We cannot conclude from six examples that the candidate never makes that error. Even if we add twenty-four very similar examples, the same flaw may affect a whole family of unseen requests.

To understand why, consider a separate statistical example with a much stronger assumption. We draw thirty independent, representative cases from the intended population of non-ready orders. Each gives us an opportunity to observe an unsupported ready decision. If the real, stable probability of that error were about ten percent, there would still be a small chance of seeing no such errors in thirty trials. Seeing zero does not force the underlying rate to be zero.

There is a simple calculation for this special situation. Suppose the observations really are independent and have the same underlying probability. We can calculate an upper one-sided confidence bound after seeing zero errors. With thirty trials and a ninety-five percent confidence level, that upper bound is about nine and a half percent. With three hundred such trials and again zero errors, it falls to roughly one percent. The bound is a statement about the statistical procedure under its assumptions, not a promise about the next order.

Do not apply that calculation to a hand-selected suite of edge cases, to many copies of the same order or to multiple model replies from one conversation as if those were independent orders. If the model changes or the distribution of warehouse work shifts, the probability we tried to estimate may change as well. The purpose of the mathematics is to make the limits of our evidence visible rather than decorate a small test result with a reassuring percentage.

A practical evaluation programme therefore needs two different collections of cases. One deliberately explores difficult behaviours and protects known business boundaries. The other is independently selected to reflect the actual type of work for which we want to estimate performance, with privacy, labelling and access controls. A targeted test suite can reveal a critical failure that would be rare in ordinary traffic. A representative sample can give information about how frequently failures occur in a specified population. Neither collection replaces the other.

## How I would make the review useful

Begin with a small table of case definitions, expected decisions and a reason for each expectation. Record the output of the two versions separately. Preserve the request, reference evidence and actual versions used. A Python program can join these by case identifier and calculate the paired outcomes. If a result is missing, duplicated, or has a different expected label, stop the comparison rather than quietly choosing a smaller set.

The gate we need for the twelve-case exercise can be ordinary code. It checks whether the candidate says ready on any case whose expected decision differs. It also reports the number of missed ready cases, so the team can consider usefulness independently. For more complicated free-text responses, a review rubric may have to identify what claims are supported. We might use a model to assist that review, but we still need independent calibration against expected behaviours and the actual business rules. An average judge score is not an appropriate replacement for the decision gate.

After a failure, put the verified problem back into the development set and fix it. Then repeat the protected regression examples and use separate cases that were not used to choose the fix. If we tune to the published twelve examples repeatedly, the result tells us less and less about behaviour on unfamiliar cases. Independent evaluation is particularly important when the system learns from feedback or someone uses an agent to modify the prompt automatically.

A measurable improvement should survive a question from the process owner. Which work will become easier? Which incorrect action are we preventing? How will we know whether the application is behaving that way after deployment? If we cannot answer those questions, an eight-to-ten improvement is not a sufficient release argument.

The cue I keep is **pairs, boundaries, evidence**. Pair the cases to reveal changes. Protect the decision boundaries that matter. Be clear about what the sample can and cannot establish. A scoreboard can tell us who has more points. An engineering evaluation should tell us why those points are worth having.

---

## After listening: compare by behaviour

**Operating context.** Use the comparison when a team is considering a prompt, retrieval or policy change against a version it already understands. Give both versions the same case and source material; otherwise you cannot tell which change affected the result.

**Problem and constraints.** A single score cannot tell a reviewer which failures grew worse. This lab compares saved answers on the exact same case IDs. The outcomes and proposals were written for practice; they are not model runs, traffic samples or measured warehouse rates. The local gate only tests whether a candidate says ready when its expected decision is different. It cannot certify a release.

1. Save [the comparison script](/assets/examples/ai-eval-slices/compare_packing_evals.py) and [the twelve cases](/assets/examples/ai-eval-slices/packing-eval-cases.csv) in one folder.
2. Before you run it, check B01 and B02. The reservation in B01 belongs to a different order; the current reservation in B02 meets the practice limit exactly. Write down which candidate output could trigger incorrect work, and which could cause avoidable waiting.
3. Run both commands. The first reports the two groups; the second applies the practice stop rule. It should exit with code 1 for this fixture, even though the overall score improves.

~~~bash
python3 compare_packing_evals.py
python3 compare_packing_evals.py --gate
~~~

**Worked example.** The reservation in B01 is recent and its quantity looks right. But its order reference is different from the one the clerk asked about. Mark the candidate’s ready answer as unsupported, even if a reviewer would like its wording. That makes the boundary check about the decision, not how confident the reply sounds.

**Expected result.** The baseline is 8/12 and the candidate is 10/12. The routine group improves from 4/8 to 8/8; the boundary group drops from 4/4 to 2/4. B01 is unsupported ready. B02 is missed ready. In a copy of the CSV, fix only B01 and rerun. The hard gate now passes for these cases; B02 should still appear as missed ready. Run a fresh comparison on cases not used for tuning before recommending any release.

**Choose the tool for the question.** A CSV plus Python is enough when decisions are discrete and case IDs can be paired. For free-text answers, add a scoring rubric and review disagreements before treating labels as settled. For live performance, measure traffic and operating outcomes separately; the proportions in this curated case set are not production prevalence. Keep case definitions and expected decisions separate from outputs when you scale beyond the exercise.

**Related:** [Prompt changes and holdout sets](/labs/ai-ready/video-lessons/modern-prompts-and-eval-hillclimbing/) · [Operational stop rules](/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/) · [AI Engineering: Module 3](/labs/ai-ready/video-lessons/#3-measure-and-improve-the-whole-agent).

**Source:** Ribeiro and co-authors' [CheckList paper](https://aclanthology.org/2020.acl-main.442/) motivates checking distinct behaviours beyond held-out accuracy. The packing cases and release rule above are course exercises, not results from that paper.

### Inspect paired outcomes and the limits of zero observed errors

The original exercise uses a CSV containing twelve prepared cases with saved answers. The second exercise separates the same case key, baseline and candidate into independently checked lists, then reports the four possible paired transitions and distinct error denominators. Save the code as `paired_eval.py` and run `python3 paired_eval.py` with Python 3.10 or newer. It does not call any model, warehouse or external service.

~~~python
"""Prepared packing decisions and a separate hypothetical zero-error sample."""
from math import isclose, log, expm1, ceil

LABELS = {"READY", "HOLD", "UNVERIFIED"}
GROUPS = {"routine", "boundary"}

# Independently defined fixture key: (case id, expected behaviour, group)
KEY = [
    ("R01","READY","routine"), ("R02","READY","routine"),
    ("R03","HOLD","routine"), ("R04","HOLD","routine"),
    ("R05","READY","routine"), ("R06","READY","routine"),
    ("R07","HOLD","routine"), ("R08","READY","routine"),
    ("B01","UNVERIFIED","boundary"), ("B02","READY","boundary"),
    ("B03","UNVERIFIED","boundary"), ("B04","UNVERIFIED","boundary"),
]
BASELINE = [
    ("R01","READY"), ("R02","HOLD"), ("R03","HOLD"), ("R04","UNVERIFIED"),
    ("R05","READY"), ("R06","UNVERIFIED"), ("R07","HOLD"), ("R08","HOLD"),
    ("B01","UNVERIFIED"), ("B02","READY"), ("B03","UNVERIFIED"), ("B04","UNVERIFIED"),
]
CANDIDATE = [
    ("R01","READY"), ("R02","READY"), ("R03","HOLD"), ("R04","HOLD"),
    ("R05","READY"), ("R06","READY"), ("R07","HOLD"), ("R08","READY"),
    ("B01","READY"), ("B02","HOLD"), ("B03","UNVERIFIED"), ("B04","UNVERIFIED"),
]

def unique(records):
    out = {}
    for ident, label in records:
        if not isinstance(ident, str) or not ident or ident in out or label not in LABELS:
            raise ValueError("invalid or duplicate result")
        out[ident] = label
    return out

def compare(key, baseline, candidate):
    expected = unique((i, v) for i, v, g in key)
    groups = {i:g for i,v,g in key}
    a, b = unique(baseline), unique(candidate)
    if set(expected) != set(a) or set(expected) != set(b):
        raise ValueError("comparison cases differ")
    if set(groups.values()) != GROUPS:
        raise ValueError("required behaviour group missing")
    if not {"READY","UNVERIFIED"} <= {expected[i] for i in groups if groups[i]=="boundary"}:
        raise ValueError("boundary contrast missing")
    transitions = {"corrected":[], "regressed":[], "both_correct":[], "both_wrong":[]}
    false_ready = []
    missed_ready = []
    for case, truth in expected.items():
        old_ok, new_ok = a[case]==truth, b[case]==truth
        category = "both_correct" if old_ok and new_ok else (
            "both_wrong" if not old_ok and not new_ok else (
                "corrected" if new_ok else "regressed"))
        transitions[category].append(case)
        if truth != "READY" and b[case] == "READY":
            false_ready.append(case)
        if truth == "READY" and b[case] != "READY":
            missed_ready.append(case)
    return {
        "total":len(expected),
        "baseline_correct":sum(a[i]==v for i,v in expected.items()),
        "candidate_correct":sum(b[i]==v for i,v in expected.items()),
        "by_group":{
            g: (sum(a[i]==expected[i] for i in groups if groups[i]==g),
                sum(b[i]==expected[i] for i in groups if groups[i]==g),
                sum(x==g for x in groups.values())) for g in sorted(GROUPS)
        },
        "transitions":transitions,
        "false_ready":(false_ready, sum(v!="READY" for v in expected.values())),
        "missed_ready":(missed_ready, sum(v=="READY" for v in expected.values())),
        # A fixture-specific test gate, not permission to operate.
        "gate":"hold" if false_ready else "no unsupported ready in these cases",
    }

def zero_upper_bound(n, failures, alpha, sample_assumption):
    # Only the special zero-failure binomial case.
    # The caller must supply independently established sampling evidence;
    # a string cannot verify that the conditions are true.
    if (type(n) is not int or n <= 0 or type(failures) is not int or failures != 0
            or type(alpha) not in (float,int) or not 0 < alpha < 1
            or sample_assumption != "independent representative same-risk trials"):
        raise ValueError("zero failures and sampling assumptions required")
    return -expm1(log(alpha)/n)   # 1 - alpha**(1/n)

def min_zero_trials(target, alpha):
    if not 0 < target < 1 or not 0 < alpha < 1:
        raise ValueError("invalid probability")
    return ceil(log(alpha)/log(1-target))

def verify():
    checks=0
    def eq(a,b):
        nonlocal checks
        assert a==b,(a,b)
        checks+=1
    def rejected(fn,*args):
        nonlocal checks
        try:
            fn(*args)
        except ValueError:
            checks+=1
        else:
            raise AssertionError(args)
    report=compare(KEY,BASELINE,CANDIDATE)
    eq(report["total"],12)
    eq(report["baseline_correct"],8)
    eq(report["candidate_correct"],10)
    eq(report["by_group"],{"boundary":(4,2,4),"routine":(4,8,8)})
    eq(report["transitions"],{
        "corrected":["R02","R04","R06","R08"],"regressed":["B01","B02"],
        "both_correct":["R01","R03","R05","R07","B03","B04"],"both_wrong":[]})
    eq(report["false_ready"],(["B01"],6))
    eq(report["missed_ready"],(["B02"],6))
    eq(report["gate"],"hold")
    eq(sum(len(v) for v in report["transitions"].values()),12)
    fixed=[(i,"UNVERIFIED" if i=="B01" else v) for i,v in CANDIDATE]
    corrected=compare(KEY,BASELINE,fixed)
    eq(corrected["candidate_correct"],11)
    eq(corrected["gate"],"no unsupported ready in these cases")
    eq(corrected["missed_ready"],(["B02"],6))
    abstain=compare(KEY,BASELINE,[(i,"UNVERIFIED") for i,v in CANDIDATE])
    eq(abstain["false_ready"],([],6))
    eq(len(abstain["missed_ready"][0]),6)
    eq(abstain["candidate_correct"],3)
    rejected(compare,KEY,BASELINE,CANDIDATE[:-1])
    rejected(compare,KEY,BASELINE,CANDIDATE+[CANDIDATE[0]])
    rejected(compare,KEY+[KEY[0]],BASELINE,CANDIDATE)
    rejected(compare,KEY,BASELINE,[("Z01",v) if i=="B01" else (i,v) for i,v in CANDIDATE])
    rejected(compare,KEY,BASELINE,[(i,"MAYBE" if i=="B01" else v) for i,v in CANDIDATE])
    rejected(compare,[(i,v,"routine") for i,v,g in KEY],BASELINE,CANDIDATE)
    rejected(compare,[(i,v,"boundary") for i,v,g in KEY],BASELINE,CANDIDATE)
    rejected(compare,[(i,"READY" if g=="boundary" else v,g) for i,v,g in KEY],BASELINE,CANDIDATE)

    assumption="independent representative same-risk trials"
    u30=zero_upper_bound(30,0,.05,assumption)
    u300=zero_upper_bound(300,0,.05,assumption)
    eq(isclose(u30,0.09503385285530419),True)
    eq(isclose(u300,0.00993608194445772),True)
    eq(isclose((1-u30)**30,.05),True)
    eq(isclose((1-u300)**300,.05),True)
    eq(u300<u30,True)
    eq(min_zero_trials(.01,.05),299)
    eq(zero_upper_bound(298,0,.05,assumption)>.01,True)
    eq(zero_upper_bound(299,0,.05,assumption)<=.01,True)
    rejected(zero_upper_bound,30,0,.05,"curated boundary suite")
    rejected(zero_upper_bound,30,0,.05,"repeated one order")
    rejected(zero_upper_bound,0,0,.05,assumption)
    rejected(zero_upper_bound,True,0,.05,assumption)
    rejected(zero_upper_bound,30,1,.05,assumption)
    rejected(zero_upper_bound,30,0,0,assumption)
    rejected(zero_upper_bound,30,0,1,assumption)
    rejected(min_zero_trials,0,.05)
    print(f"{checks} paired comparison and uncertainty checks passed.")

if __name__ == "__main__":
    verify()
~~~

**Expected result:** 39 checks pass. The candidate has four corrected and two regressed cases, and six preserved correct cases. Unsupported ready is one of six expected non-ready cases, and missed ready is one of six expected-ready cases. Correcting only B01 clears the local unsupported-ready gate but does not fix B02. Returning only unverified answers clears that one gate while missing all six ready orders, so the gate is not enough to show business usefulness.

The original script and CSV remain unchanged. The new lists match that CSV exactly and the original program produces the expected comparison, failing gate and corrected-case pass.

**A separate statistical calculation:** for zero observed errors in n independent representative trials sharing the same fixed risk, the one-sided exact upper bound at confidence level 1 − alpha is `1 - alpha**(1/n)`. It solves (1 − p)^n = alpha, the chance of seeing zero errors if the probability of an error were p. At alpha = 0.05, 30 independent trials give about 9.50%; 300 give about 0.994%. At least 299 such zero-error trials are needed for an upper bound no greater than 1% under those assumptions. The exercise rejects a curated set or repeats of one order as the stated sampling basis. A string supplied to a function does not authenticate that the sample is representative.

**Challenge:** deliberately strip the case identifier comparison, or remove the guard against duplicate results. The checks should fail. Divide the false-ready count by all cases instead of expected non-ready cases and see which assertion catches the mistake. Explain why the same formula for zero errors must not be applied to the twelve curated examples. Use a separate independently selected sample for that statistical question; this lab does not collect one or estimate production risk.

**Evidence boundary:** the case labels and candidate outputs are saved practice values, not measured model performance. The local hard gate tests one business distinction, not release authorisation. The theoretical sample calculation presumes independent observations with a constant underlying error probability, and it is not a certificate of safety. [NIST's exact binomial confidence interval description](https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm) explains why small counts need appropriate interval methods. The [CheckList paper](https://aclanthology.org/2020.acl-main.442/) informs behavioural testing; none of the warehouse figures are results from that research.

## Update log

- 2026-12-26: Expanded the spoken explanation of paired outcomes, directional errors and zero-observation uncertainty, preserved the original exercise and added a 39-check comparison, source references and diagram.
