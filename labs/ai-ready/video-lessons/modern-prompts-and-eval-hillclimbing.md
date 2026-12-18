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

**Treat a prompt edit like a change to software.** Name the behavior you want to change, keep the rest of the system steady for the comparison, and test that you haven't lost behavior people still need. A shorter prompt is easier to read. That doesn't mean it is better at the job.

## The assistant that always had a reason

Imagine a customer asks why a refund hasn't arrived. The assistant reads the return record and sees that the parcel was received. Normally it reads a payment record as well. In this case the payment service hasn't replied. The assistant says the bank is checking the refund. That explanation sounds ordinary, and there's a reason it keeps appearing. In the prompt, somebody wrote, “Always explain the reason for a delay.”

I wouldn't start by replacing that line with “Be careful and never guess.” The first question is what the model actually received. What if the application stores an empty payment field both when the service times out and when the service confirms that there isn't a payment record? No wording can turn that one field into two different facts. I would give the application a way to pass these results separately. A timeout says we couldn't check the payment. A confirmed missing record says that we looked and did not find one. Neither tells us that the bank is the reason.

This is a useful way to decide whether a fix belongs in the prompt. If the application collapsed two states into one, fix that boundary. If the application gave the model the correct state and the response still invented a reason, try changing the instruction. And if the next action is fixed by policy, such as not issuing a refund when the reference is unknown, enforce that rule in code. The prompt can explain what is missing. It should not be the only thing preventing a write.

## Change one behavior, not everything at once

Now that the input makes sense, I'd try an instruction that names the difference: explain a hold only if the payment record gives a reason. If we couldn't check, say that. If the lookup was successful and found no payment, explain what was and was not confirmed, without guessing why no payment was created.

Keep the older prompt and the new one. Run them against the same records, with the same model version, tools and settings. If we're changing the data contract as well, first check that the new state reaches the model. Then compare the instructions using that same new input. Otherwise a better answer could come from the data change, the wording or both. If the results vary from run to run, repeat a few cases before treating an improvement as reliable.

I'd ask support for three clear examples. One refund is held for a bank check; the answer should say so. One lookup times out; the answer should say the status could not be checked. One lookup completes and finds no payment record; the answer should say what it found without giving a reason it doesn't have. The review can start there, but I'd also find a few comparable tickets that we did not use to write the new prompt. A test built from the exact sentences in the instruction tells less about what happens with a real request.

## Keep the answer people still need

Suppose the new prompt never guesses the bank's involvement, but it stops reporting confirmed bank holds as well. You can present that as an improvement on missing records. You can't present it as a release win. Support still needs an answer when the facts are there. I'd write down the two checks separately: don't invent a reason on missing evidence, and do tell the customer the reason when there is evidence. That lets the team discuss both effects instead of hiding one in an average score.

If the new prompt is shorter, measure whether it actually costs less or is easier to maintain after those behavior checks pass. If you're also moving to another model, repeat the comparison there as a separate change. A useful instruction for one version might be redundant for another, or the reverse. It's the behavior that matters, not the age of the wording.

The review question I'd keep is **what should change, what must still work, and how will we know the difference?** If you can answer those three questions with cases the team understands, you have a better reason to keep the edit than “the prompt looks cleaner.”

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a refund investigation, controlled prompt comparison and a regression that hides a confirmed reason.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time> <span>Expanded the refund example to distinguish a confirmed hold, a failed lookup and a confirmed missing record before changing the prompt.</span></li>
</ul>
