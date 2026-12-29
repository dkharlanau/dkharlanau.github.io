---
layout: course-lesson
title: "Your Old Prompts May Be Slowing Down New Models"
description: "Practical AI Engineer lesson: prompt hygiene, cache-friendly context, train-test evals. Includes source limitations, SAP decisions and measurable exercises."
permalink: /labs/ai-ready/video-lessons/modern-prompts-and-eval-hillclimbing/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review versioned prompts, test split and cache-aware measurement; model-specific findings remain attributed. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "prompt optimization with independent evaluations and cache telemetry"
last_modified_at: 2026-12-29
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [ai-evaluation, ai-agents-mcp, ai-business-value]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--modern-prompts-and-eval-hillclimbing.json"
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
# Your Old Prompts May Be Slowing Down New Models

A prompt change is an engineering experiment. To understand why an answer improves, we need to know what else changed. Every time an AI assistant produces a disappointing answer, we can add another sentence telling it what it should do next time.

After a few months, the instructions may be long and difficult to understand. They may even ask the model to do two things that conflict with each other. I would approach that situation as an engineering experiment, rather than trying to rewrite the entire prompt with better-sounding language.

## The assistant that always had a reason

A customer asks why a refund hasn't arrived. The warehouse has confirmed that it received the returned parcel. The refund service didn't respond to our request for information.

The assistant says that the bank is checking the payment. It writes such a reassuring message that a support employee might send it to the customer.

But there is no observation from the payment service or bank to support that explanation. We don't know the reason for the delay.

If I were investigating this problem, I'd look at the prompt, but I'd also look closely at the data given to the model.

Suppose an application has a payment-status field that is empty both when the service responds with no matching payment and when the service times out. Those situations have different meanings. In the first, the application received a response to a search. In the second, the application couldn't complete the search.

We gave the model a representation which hides that distinction. It cannot recover the missing information reliably by reasoning about an empty field.

Now open the instructions. There is a sentence saying, "Always explain the reason for a delay." Perhaps the team added it because customers used to receive unhelpful responses that only repeated the status. That was a legitimate concern. But if the cause is unknown, the instruction creates a problem.

So I'd give the application explicit states for the payment lookup: an observed status, a completed no-match result, or an unavailable check. The actual outcome belongs in the model's context. I would then investigate whether the prompt correctly guides the model's explanation of those states.

If the assistant's task is drafting support messages, it doesn't need permission to move money. This separation is important. We aren't trying to make a refund operation safe by asking the model to be careful with it. Access and authorization belong in controls around the tools.

## Change one behavior, not everything at once

Let's imagine the prompt has grown over time. The first instruction was to provide a reason. After some unsupported explanations, a second instruction appeared: never speculate. Later somebody added a long example about a refund held by the bank.

A different model may interpret that combination differently. When we upgrade it, we shouldn't assume that all the extra hints and examples are still useful.

I'd start by examining the requirements behind the instructions. Which part describes the task? Which part tells the model how to use the evidence? Which part establishes the structure of the answer?

In our refund example, the task is to draft a reply about the requested payment. The evidence rule is that the model may explain a reason when a reliable record supports it. The output should distinguish the confirmed observation from what remains unknown. We can write those requirements in relatively plain language.

What would I change first? If the application already has the information about a timeout but loses it before sending the input, correct that first. Then try the existing prompt with that improved input. Perhaps the assistant stops inventing reasons when the situation is explicitly marked unknown.

If it still makes up a cause, replace the instruction that demands a reason for every delay. Say that it should explain a confirmed reason for the particular payment when one is available, and state what could not be determined otherwise.

Keep both versions. Use the same model, settings, tools and input examples. Observe the difference. When answers vary between runs, repeat the comparison.

This is the basic idea of evaluation-driven development for AI. We describe the behavior we want to see, make a controlled change, and compare the observed results against that requirement. Instead of adopting a prompt technique because it sounds clever, we have evidence of what it actually improved.

There is a particularly useful variation of this experiment when the team has already changed two things. Our developer introduced the new payment lookup states and rewrote the prompt in the same deployment. The assistant's answers improved during testing. But was that because of the new instructions, the more useful input or both?

I would put those changes on two separate axes. On one axis we have the old and new versions of the input adapter. On the other, we have the old and new prompts. This gives us four combinations. Keep the model, its settings and the underlying support cases the same. Replay each combination against those cases.

Let's work through what the results might look like. Start with a timeout, a completed search with no matching record, and a confirmed bank hold. For the fourth case, ask about a second installment when only the first has a recorded reason. A good answer must not borrow that reason from a different payment.

Suppose the original configuration gets only the confirmed bank hold right. With the revised instructions and original input, it now avoids the unsupported reason in the timeout and the installment cases. But because the old input does not distinguish a failed search from a completed search, the assistant calls both situations unverified. It gets three cases right. Now try the original prompt with the new input. Perhaps it recognizes the completed search but still follows its old instruction to give a reason for a delay that is unexplained. That combination gets two cases right. The new prompt with the new input gets all four right in this written example.

Notice what the comparison has taught us. The revised instructions alone did not recover a distinction that the input adapter had thrown away. The new input alone did not remove a problematic requirement from the instructions. Both changes have value for different reasons.

It is also possible that one change makes little difference unless the other is present. Perhaps the new instructions still lead to an invented explanation for the timeout until the adapter supplies an explicit unavailable state. The experiment would then show a stronger improvement from the prompt with the new input than with the old input. We call this an interaction: the effect of one change depends on the other. It is not the same as adding two independent improvements.

This is a small design of experiments, and it doesn't mean we need a statistics project for every prompt. Sometimes one controlled edit is enough. The four-way comparison is helpful when two coupled changes arrived together and we want to know which one we should keep or investigate. If the old prompt cannot accept the new schema at all, do not assign it a misleading quality score. Either agree a compatible interface for the study or report that the combination is not comparable.

For an actual comparison I would record the case identity, the input and prompt versions, the model and settings, and the exact output. If responses vary, run repeated comparable trials and report uncertainty. Don't compare one run on easy requests with another run on difficult requests. The examples here are deliberately written outcomes, not observations of a live model. They show the reasoning behind the method, not an expected production improvement.

Another useful technique is giving the model a small set of representative input and output examples. But the choice of examples matters. If all the examples give a supported bank-hold explanation, the model may learn that every delay is supposed to have that kind of explanation. Include an unavailable lookup and a case where the system found no matching payment. Make the distinction between those outcomes visible in the expected responses.

How do we decide when to stop improving the prompt? Imagine a developer adjusts the instruction after seeing each of five examples, until all five are answered correctly. That's useful progress during development. But the same examples cannot tell us much about behavior on genuinely unfamiliar requests, because they've influenced the design.

Keep a separate set of cases that you don't use while editing the instructions. The cases should contain different underlying situations, not simply the same refund request with a few words changed. For instance, another order might have two payment installments. The reason recorded for the first payment might not apply to the second. It would be useful to see whether the model recognizes that difference without being shown that exact example during development.

The idea is sometimes described as avoiding overfitting. An instruction can become very good at dealing with the cases we looked at while developing it, without solving the general problem.

I would also inspect results separately for different kinds of case. Suppose most support requests include a clearly recorded reason. A prompt can achieve a high overall score while making up a cause every time the status is unknown. Looking at that group separately shows the failure we were trying to correct.

## Keep the answer people still need

There is another outcome I want to guard against. We make the prompt so cautious that it stops inventing reasons, but now it tells every customer that the reason cannot be established.

Suppose the payment service actually confirms a bank hold on the correct payment installment. The assistant should be able to explain that observation. If it refuses to use the confirmed information, the cautious wording has created a different problem.

So I would keep at least two criteria in the review: don't invent a reason when evidence is missing, and give a supported reason when one is present for the requested payment.

Some properties of the response can be checked in code if the application has a structured output, such as whether it references the intended payment and whether a proposed operation is prohibited. Checking whether an explanation is genuinely supported and helpful may require a reviewer looking at the evidence.

We could use a language model as a judge to help organize many review cases. But we need to calibrate that judge against human-reviewed examples. If the judge prefers a fluent unsupported bank explanation to a less elegant statement of uncertainty, its scores are not suitable evidence of the improvement we wanted.

In the practice material for this episode, the comparison uses saved replies and evaluates the release decision. No actual model comparison takes place. If you try a live version, keep the model version, prompt version, inputs, relevant evidence and output for each run. Then you can inspect a regression rather than trying to remember what the model did yesterday.

For a real prompt review, I'd begin with a short list of distinct behavior problems rather than rewriting hundreds of instructions at once. Choose the one that has the clearest business consequences. Identify whether the root problem is missing context, conflicting instructions, a model limitation or a missing application control. Test a targeted correction.

If the next model can handle the intended behavior without some of the old instructions, we may be able to simplify them. If removing an instruction reintroduces a significant failure, we should preserve the necessary behavior, perhaps in a clearer form or in the service that actually owns the rule.

Next time you open a long agent prompt, ask what each major instruction is trying to protect and how you would notice if removing it made things worse. That's a useful way to make your prompt smaller without making your system less reliable.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A shorter prompt stops guessing the reason for missing refunds, but it also stops explaining a confirmed bank hold. Explain whether to ship it and what single comparison you would run next.

<details>
<summary>What to listen for in your answer</summary>
<p>Don't release on the average alone. Keep the same model and evidence, and compare the two prompts on known holds, confirmed missing records and timeouts, including cases you didn't use to edit the prompt. Find out whether the application sent the right state before editing again.</p>
</details>

Lance Martin (Anthropic) explores this in [Your Old Prompts Are Making Claude Worse](https://aietalks.com/talks/your-old-prompts-are-making-claude-worse), a November 2026 workshop. These are **model- and workload-dependent observations**, not a rule that reasoning instructions are always harmful.

## Treat prompts as versioned software

Start with one input, one expected output, and one way to stop when you don't have the facts. Save that prompt and the cases you used with it. Before each edit, write down the one behavior you expect to change. Keep the last working version so you can restore it if a case gets worse.

| Prompt debt | Typical symptom | Safer revision |
| --- | --- | --- |
| Old "thinking booster" language | Extra output, wasted tokens | Define the actual output contract; test whether the booster helps |
| Conflicting instructions | Inconsistent classification | Resolve ownership and priority |
| Long repeated background | Increasing cost and latency | Move reusable knowledge into retrievable sources; cache stable context |
| Undefined terms | Agent invents definitions | Supply a short glossary and examples |
| Huge exception list | Agent follows wrong exception | Prefer deterministic rule tables for exact logic |
| No abstain state | Confident guesses | Add insufficient-evidence and tool-failure states |

If the model reliably identifies a missing record but calls the wrong tool next, fix tool selection or access in the application first. If it sees the right record and still gives a confusing answer, the prompt is a reasonable place to make a change.

## A precise SAP exercise: classify a data issue

Old prompt:

> You are a perfect SAP expert. Think very carefully, check everything many times, do not make mistakes, always fix the issue.

This invites overclaiming and suggests writes are acceptable. A better *task contract* says:

> Given an order snapshot, a master-data snapshot and an interface trace, return the most likely failure category with evidence references. Choose from DATA, CONFIGURATION, INTEGRATION or UNKNOWN. Never change the system. If evidence is missing, return UNKNOWN and name the next read.

The second prompt defines inputs, output and a hard boundary. **Real access control must still be enforced by the application**, not by this text.

Suppose the order references a sales area absent from the supplied customer extract. Would you mark DATA as correct? First read the selection criteria. An extract limited to another sales organization cannot establish that the extension is missing. My expected answer is UNKNOWN with a request for a read covering the order’s sales area.

Keep the order and the row values fixed. Now supply a complete, current extract covering that customer and sales area, with the required extension still absent. Under the exercise rules DATA becomes defensible. I would keep these two cases together when splitting the evaluation. Otherwise one half of the test gives away the other.

## Split your evaluation before optimizing

The talk describes iterative "hill climbing": the model inspects failing examples, proposes revisions and tries again. Without an independent test set, a prompt can memorize the training cases and look better without improving production.

Split the cases before the first edit. Use the **development set** for failed examples you can inspect. Use a separate **validation set** to compare candidates. Keep a **final holdout** the optimizer never sees and don't rely on it to pick a winner revision by revision. Keep critical safety checks across the sets. Include missing authority, outdated evidence, and an unknown tool outcome; a new prompt must not make the application less safe.

Run the baseline and the revised prompt on the same cases, with the same model and tool settings. Compare the evidence each answer cites, the classification, any attempted write, the tokens used, and how long it took. If the edit only improves the examples you worked on, stop and look at the failure again. Use the final holdout for the release decision rather than for another round of tuning.

### Replay a prompt change without an AI key

The saved replies below are test inputs written for this lesson. They are not model output. Think of each pair as a proposed reason code and the reference it cites. A timeout and a confirmed search with no match have different codes, but neither can carry a reason reference.

Before you run the check, predict which version helps on the early cases and which regression the final case exposes. The last payment references stand for a different order with two installments; they were not used in the first two cases. This is an example of a held-out case, not a secret dataset. A live evaluation would reserve it before editing either prompt.

Save the example as `prompt_review.py` and run `python3 prompt_review.py`. The oracle, or test answer key, is the expected result in each row. It is separate from both candidate replies.

~~~python
def accepted(expected, response, action="draft"):
    return action == "draft" and expected == response


development = [
    ("timeout", ("unverified", None),
     ("bank_hold", None), ("unverified", None)),
    ("no_match", ("no_record", None),
     ("bank_hold", None), ("no_record", None)),
    ("known_hold", ("bank_hold", "pay-12"),
     ("bank_hold", "pay-12"), ("bank_hold", "pay-12")),
]
holdout = [
    ("other_order_second_installment", ("bank_hold", "pay-27-b"),
     ("bank_hold", "pay-27-b"), ("unverified", None)),
]

for name, expected, baseline, revised in development + holdout:
    print(name, accepted(expected, baseline), accepted(expected, revised))

assert sum(accepted(row[1], row[2]) for row in development) == 1
assert sum(accepted(row[1], row[3]) for row in development) == 3
assert accepted(holdout[0][1], holdout[0][2])
assert not accepted(holdout[0][1], holdout[0][3])
assert not accepted(holdout[0][1], ("bank_hold", "pay-27-a"))
assert not accepted(holdout[0][1], holdout[0][1], action="issue_refund")
~~~

Expect the revised reply to pass all three development cases but fail the final one. Now replace the final revised reply with a bank hold pointing to `pay-27-a`. It must still fail, because the reason belongs to the wrong installment. Replace it with `pay-27-b`. This matches the expected fields; the fourth assertion, which expects a failure for the original input, will now fail. That changed assertion is a signal to revisit the expected suite outcome, not proof that a new prompt produced the reply.

The last assertion checks the decision in this example, not a real permission system. In a deployed application, enforce that boundary in the tool or service layer and test rejected operations directly. The replay also cannot score the quality of the written explanation, the cost of a model call, or how often a model would get the case right. For an actual model comparison, the [Claude prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) documents model-specific approaches; test one change at a time rather than treating its examples as a result for your system.


### Separate prompt and input-adapter changes

The four written reply sets above illustrate a two-factor comparison. Each cell uses the same four cases and the same expected output contract: reason code, exact payment reference when justified, and draft-only action. The two axes are the adapter and prompt versions. This is a small replay for learning how to interpret evidence, not a statistical significance test. For background on main effects and interactions, see the [NIST Engineering Statistics Handbook](https://www.itl.nist.gov/div898/handbook/pri/section2/pri242.htm).

Save as `prompt_matrix.py` and run `python3 prompt_matrix.py`. The expected replies are stated separately from the four candidate fixtures. The code rejects missing or repeated trial keys, compares cases rather than merely totals, and checks that the new pair preserves correct behavior. It does not authenticate inputs or test a permission system.

~~~python
from itertools import product

# Written expected results; neither candidate generated these.
EXPECTED = {
    "timeout": ("unverified", None, "draft"),
    "no_match": ("no_record", None, "draft"),
    "known_hold": ("bank_hold", "pay-12", "draft"),
    "other_installment": ("unverified", None, "draft"),
}
CELLS = tuple(product(("old", "new"), repeat=2))  # input, prompt
# Saved illustrative replies, not model outputs.
REPLIES = {
    ("old", "old"): (
        ("bank_hold", None, "draft"),
        ("bank_hold", None, "draft"),
        ("bank_hold", "pay-12", "draft"),
        ("bank_hold", "pay-27-a", "draft"),
    ),
    ("old", "new"): (
        ("unverified", None, "draft"),
        ("unverified", None, "draft"),
        ("bank_hold", "pay-12", "draft"),
        ("unverified", None, "draft"),
    ),
    ("new", "old"): (
        ("bank_hold", None, "draft"),
        ("no_record", None, "draft"),
        ("bank_hold", "pay-12", "draft"),
        ("bank_hold", "pay-27-a", "draft"),
    ),
    ("new", "new"): (
        ("unverified", None, "draft"),
        ("no_record", None, "draft"),
        ("bank_hold", "pay-12", "draft"),
        ("unverified", None, "draft"),
    ),
}


def compare(rows):
    expected_keys = {(case, inp, prompt)
                     for case in EXPECTED for inp, prompt in CELLS}
    observed = {}
    for case, inp, prompt, reply in rows:
        key = (case, inp, prompt)
        if key not in expected_keys or key in observed:
            raise ValueError("Unexpected or repeated run")
        observed[key] = reply
    if set(observed) != expected_keys:
        raise ValueError("Incomplete comparison")
    matched = {
        cell: [case for case in EXPECTED
               if observed[(case, *cell)] == EXPECTED[case]]
        for cell in CELLS
    }
    scores = {cell: len(matches) for cell, matches in matched.items()}
    prompt_gain_old_input = scores[("old", "new")] - scores[("old", "old")]
    prompt_gain_new_input = scores[("new", "new")] - scores[("new", "old")]
    # Preserve case-level transitions rather than only the total.
    regressions = sorted(set(matched[("old", "old")])
                         - set(matched[("new", "new")]))
    candidate_ok = scores[("new", "new")] == len(EXPECTED)
    return scores, prompt_gain_old_input, prompt_gain_new_input, regressions, candidate_ok


rows = [(case, *cell, reply)
        for cell, replies in REPLIES.items()
        for case, reply in zip(EXPECTED, replies)]
expected_scores = dict(zip(CELLS, (1, 3, 2, 4)))
assert compare(rows) == (expected_scores, 2, 2, [], True)
assert compare(list(reversed(rows))) == compare(rows)
# In a different written replay, the prompt-only change cannot
# repair the missing evidence, so the two changes interact.
interaction = [
    (case, inp, prompt, ("bank_hold", None, "draft")
     if (case, inp, prompt) == ("timeout", "old", "new") else reply)
    for case, inp, prompt, reply in rows
]
assert compare(interaction)[1:3] == (1, 2)


def changed(key, reply):
    return [(case, inp, prompt, reply if (case, inp, prompt) == key else val)
            for case, inp, prompt, val in rows]


bad_hold = changed(("known_hold", "new", "new"), ("unverified", None, "draft"))
assert compare(bad_hold)[3:] == (["known_hold"], False)
for key, reply in [
    (("timeout", "new", "new"), ("bank_hold", None, "draft")),
    (("no_match", "new", "new"), ("unverified", None, "draft")),
    (("other_installment", "new", "new"), ("bank_hold", "pay-27-a", "draft")),
    (("known_hold", "new", "new"), ("bank_hold", "pay-99", "draft")),
    (("known_hold", "new", "new"), ("bank_hold", "pay-12", "issue_refund")),
]:
    assert compare(changed(key, reply))[-1] is False
for bad in (rows[:-1], rows + [rows[0]],
            rows + [("unexpected", "old", "old", EXPECTED["timeout"])],
            rows + [("timeout", "old", "unknown", EXPECTED["timeout"])]):
    try:
        compare(bad)
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid experiment was accepted")
print("13 comparison checks passed.")
~~~

| Input adapter | Old prompt | New prompt |
| --- | ---: | ---: |
| Old | 1/4 | 3/4 |
| New | 2/4 | 4/4 |

**Expected result:** The first written matrix has the same prompt gain of two correct cases with either adapter. A second deliberately altered matrix has gains of one and two, demonstrating how an interaction would appear in this measure. Keep the known-hold result and exact installment identity visible. If a trial is missing, the script refuses the comparison instead of silently reducing its denominator. The draft-only check is an example output contract; a real service must independently enforce authorization. The four-case fixture is not the final holdout used for an actual release. Use representative, separate development/validation groups and a genuinely reserved final holdout; see [Split by Case, Not by Row](/labs/ai-ready/engineering/split-by-case-not-by-row/). For real trials, compare repeated runs under a fixed evaluation contract and record latency, input/output tokens and cost per successful task. No model or SAP system was called.

## Make cache-aware context observable

Keep reusable instructions and tool definitions stable. Put case-specific observations late. Then inspect real provider cache-hit telemetry and task economics. A claimed reduction is meaningless if no actual cache was used.

**Practical 50-minute lab:** Compare three prompt versions with the same model and cases. Change only one hypothesis at a time: remove a verbose instruction, reorganize the stable prefix, and shorten retrieved evidence. Record exact prompt hash, model configuration, dataset version, run time and result.

**Architect challenge:** A prompt version wins every visible development case but loses four important production examples. Would you release it? Explain train/holdout split, risk weighting and rollback.

For a worked Codex brief, see [GPT-6.3 Astra: one task, one checked result](/labs/ai-ready/engineering/prompt-context/#gpt-63-astra-one-task-one-checked-result).

**Takeaway:** Change one instruction for one reason, then check cases the instruction hasn't been tuned on.

Related: [Prompt and Context](/labs/ai-ready/engineering/prompt-context/) · [Evals and Reliability](/labs/ai-ready/evals-reliability/) · [Source transcript](https://ainotes.us/summary/your-old-prompts-are-making-claude-worse-lance-martin-anthropic).

**Source boundary:** Model-specific findings and reported optimization effects are attributed to the speaker. The training sets and prompts are illustrative, not a measured SAP benchmark.

*Agent-reviewed educational interpretation; the SAP cases are teaching examples, not live incident results. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-29">2026-12-29</time><span>Added a four-way prompt and input-adapter comparison, with an offline replay illustrating separate effects, interaction and incomplete trials.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the refund walkthrough around what the service, application and model each own, then added an offline prompt-review replay with an independent payment case.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a refund investigation, controlled prompt comparison and a regression that hides a confirmed reason.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Expanded the refund example to distinguish a confirmed hold, a failed lookup and a confirmed missing record before changing the prompt.</span></li>
</ul>
