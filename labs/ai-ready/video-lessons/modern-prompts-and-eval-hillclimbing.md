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
last_modified_at: 2026-12-17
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

**A prompt edit changes behavior, so test the behavior you mean to change.** Removing a sentence can make a prompt easier to read. That doesn't tell you whether the assistant still knows when to stop.

At a returns desk, a customer asks why a refund hasn't arrived. The assistant has two useful records: the return and the payment. On a normal day it can see that the return was received and that the payment is held for a bank check. But on this ticket the payment record is missing. The old prompt says, “Always explain the reason for a delay.” The assistant is under pressure to fill the gap, so it might blame the bank when it has no evidence. Telling it to be more careful adds another instruction, but it doesn't give it a better answer to offer.

Before I change the wording, I want to know what “missing” means. Did the payment service confirm that no payment exists, or did the request time out? One is a business fact. The other tells me only that the assistant couldn't check. I would have the application pass those two states separately. If it sends the same empty field in both cases, a longer prompt cannot recover the difference.

Once those states are clear, I would change one instruction: explain the delay only when the payment record gives a reason. Otherwise, say what you couldn't confirm and what support should check next. I would keep the rest of the prompt, the data and the model unchanged. That way, if something improves or breaks, I know which change to investigate.

Now try three tickets. On the first, the return is received and the payment record shows a bank check. A useful answer explains the hold. On the second, the payment service times out. The answer should say that the payment status could not be checked. On the third, the service explicitly confirms there is no payment record. That is different from a timeout, but it still does not tell us why a payment was not created. If every answer becomes “I don't know,” we have removed the guess but also made the assistant less useful.

I would keep a copy of the old prompt and check both versions on a few tickets I did not use to write the change. Suppose the new prompt handles timeouts but stops explaining known holds. I wouldn't release it on the strength of a higher overall score. Support still needs a useful answer when the facts are there. And if the application keeps dropping payment records it should have included, I would spend the time on that lookup, not on another rewrite.

My rule for the next edit is simple: name the behavior you want to change and keep a case that shows what you must not lose.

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Expanded the refund example to distinguish a confirmed hold, a failed lookup and a confirmed missing record before changing the prompt.</span></li>
</ul>
