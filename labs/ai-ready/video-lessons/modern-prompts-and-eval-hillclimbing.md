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
last_modified_at: 2026-12-19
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

**Remove a prompt instruction only after you know which behavior it was protecting.** A shorter prompt is easier to read, but the reason to ship it is that the assistant still does the work people need. To find that out, change one thing and compare both versions on the same cases.

## The assistant that always had a reason

A customer writes to ask why a refund hasn't arrived. The support screen confirms that the warehouse received the parcel. The refund service, which is a separate source, has not replied. The assistant drafts a familiar answer: the bank is checking the payment. Support has no record of a bank check. The draft sounds helpful, but someone reading it now has a reason to wait that the company cannot verify.

The language model did not read the payment system on its own. The application looked up the return, called the payment service, and assembled the results for the model. The model's job was to write a reply using those facts. It had an old instruction: “Always explain the reason for a delay.” That might have encouraged more helpful replies when a reason was usually available. Here it also asks for an explanation when the facts cannot support one.

Before editing the text, I'd check what the application sent. Suppose it passes the same blank payment field when a lookup times out and when the payment service responds with no matching record. Those outcomes are different. In one case we could not check. In the other we checked the available payment records and found no match. No instruction can reliably recover a distinction the application has thrown away. Give the model an explicit result from the lookup and an evidence reference where one exists.

Then decide what belongs where. The service provides the facts. The application keeps the lookup outcomes distinct and controls what the assistant is allowed to do. The prompt tells the model how to put the evidence into a useful reply. If the assistant is only meant to draft a reply, do not even give it a refund tool. If a later design needs that tool, authorization and approval belong with the application that can enforce them. You don't want the ability to move money to depend on which draft reads better.

## Change one behavior, not everything at once

On the corrected input, try replacing the old instruction with a narrower one: explain a delay when the payment record gives a reason. If you couldn't check, say so. If the search returned no match, explain what the search did and did not establish. This gives the support agent something to use while keeping the difference between absent evidence and a failed check.

Keep both prompts in version control. Run them with the same model version, tools, inputs and settings. I'd replay an ordinary bank hold, a timeout, and a successful search with no payment reference. If the baseline still invents a cause on the timeout and the revision doesn't, we have a specific result we can discuss. If both do well on that case, the old wording might not be causing the problem after all. Check several representative cases and repeat runs where responses vary. If you also change the model, that is a second experiment. Do not give the prompt all the credit for a change you made in two places.

A subtle trap is to keep editing against the same five tickets until they all pass. You can end up teaching the prompt the phrasing of those tickets instead of the general rule. Set aside cases before you edit, by underlying case rather than by sentence. A second wording of the same refund is not independent evidence. A new order with two payment installments poses a better question: can the answer use the record for the correct installment rather than borrowing a reason from the other one?

## Keep the answer people still need

Imagine the shorter prompt passes every missing-evidence example. On the new order, though, the payment service has confirmed a bank hold for the requested installment, and the draft only says, “I can't confirm why.” That answer avoids a guess, but it also hides a supported fact. It deprives support of the result this assistant was built to provide. Mark that as a regression. Separate two checks: do not invent a reason, and do give a supported reason for the right payment when it exists.

Some of those checks are cheap to run without a model. Code can compare the reference in a saved reply with the payment we asked about and reject an unexpected write request. A human can then judge whether the wording is clear and useful. Whether a particular model writes better replies, uses fewer tokens, or responds faster is a separate question for real model runs. The exercise after the article uses saved replies so you can see the release logic before spending money on that comparison.

Three questions make the decision easier to remember: **What should change? What must stay? What case could prove us wrong?** Start there when a prompt gets too long. Some instructions can go. Others are a clue that the model is missing a fact, or that the application never enforced a rule it should own.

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
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the refund walkthrough around what the service, application and model each own, then added an offline prompt-review replay with an independent payment case.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a refund investigation, controlled prompt comparison and a regression that hides a confirmed reason.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Expanded the refund example to distinguish a confirmed hold, a failed lookup and a confirmed missing record before changing the prompt.</span></li>
</ul>
