---
layout: course-lesson
title: "The Code Is Correct. Is It the Right Change?"
description: "Practical AI Engineer lesson on product intent, code agents, design history, review. Source-based insights, SAP decisions and an exercise."
permalink: /labs/ai-ready/video-lessons/product-intent-for-coding-agents/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review decision provenance, rejected alternatives and ownership; product workflow remains speaker-attributed. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "preserve product intent and architecture decision history in AI coding"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [lead-decision, delivery-cicd, delivery-memory]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--product-intent-for-coding-agents.json"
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
# The Code Is Correct. Is It the Right Change?

**Before changing a rule, find out what it was put there to protect.** A passing test can show that a new feature works as written. It can’t tell you whether the feature still serves the people who use it.

A team asks for a “Confirm all” button on an order screen. There are forty orders in a queue, and confirming them one at a time is slow. A coding agent could add the button and write a test showing that all forty orders change status. Then a reviewer finds an old issue. The team removed the same button because people were confirming orders they hadn’t opened. The request makes sense, but going back to the old behaviour would bring the same problem back.

I’d take the current request and the old decision to the person who owns order review. Is the aim to confirm checked orders faster, or has the team actually decided that some orders no longer need individual checks? Those are different changes. In the first case, the button could confirm only the orders the reviewer has already opened and checked. In the second case, we need a new decision about which orders can skip a check and who accepts the risk.

For the narrower change, I’d give the agent the old decision and two cases to test. A checked order can be confirmed in the group. An unchecked order stays in the queue. If the old documents disagree about what counts as checked, I'd get an answer before the agent writes code that silently picks one meaning.

Before you approve a feature, ask what an earlier version taught the team. One example that preserves that lesson can tell you more than another happy-path test.

I'd keep the old decision beside the new example, not bury it in a conversation the next developer won't find. The issue can explain why review matters; a test can prove that an unchecked order stays pending. They do different jobs. If the policy changes later, update the decision and the test together so the next reader can tell what changed and why.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A team wants a Confirm all button back. A previous decision removed it because people confirmed orders they hadn't reviewed. Explain a narrower design and the two cases you'd test.

<details>
<summary>What to listen for in your answer</summary>
<p>Verify with the process owner that the goal is to confirm already checked orders faster. A checked order can be included; an unchecked order must stay in the queue. If the business wants to allow skipped checks, that is a new policy decision.</p>
</details>

Tom Moor (Linear) discusses missing product context in [What Your Coding Agent Can't See in the Code](https://aietalks.com/talks/what-your-coding-agent-cant-see-in-the-code). The same problem matters in long-lived ERP systems.

## Context is more than the repository

| Context source | What it tells the agent | Risk if missing |
| --- | --- | --- |
| Requirement or incident | Business pain and expected outcome | Solves the wrong problem |
| Architecture decision | Why one option was accepted | Reintroduces rejected design |
| Runbook / ownership map | Who operates and approves the behavior | No accountable owner |
| Past PR, revert or defect | Which approach failed before | Repeats a known mistake |
| Test and monitoring trace | Whether change works now | Concludes success from code alone |
| User research | What the UI must actually support | Adds confusing functionality |

The speaker describes a workflow: triage enriches a request, coding agents implement, reviewers inspect related history and team decisions, and selected lessons from comments/reverts are distilled back into instructions. Distillation is not the same as copying every old chat into a memory file.

## SAP example: a one-field change with hidden consequences

**Synthetic case:** A developer proposes automatically setting a shipping-related field whenever a customer is changed. The technical solution works in a unit test.

Before approval, the reviewer should ask:
- Was this field intentionally left under order-level control for some process variants?
- Does the change affect mass migration, UAT data or productive data?
- Are there previous defects or reversals showing why a global default was rejected?
- Who owns the rule: SD configuration, master data governance or an integration mapping?
- Is the new behavior standard, customization or landscape-specific?

For example, run the same change against one order that should inherit the value and one that must preserve an explicit override. If both get the default, don't merge just because the first test passed. A model can surface a past decision, but one PR comment does not establish a current business rule. Keep the source, version and owner with the decision.

## Compact decision record

~~~yaml
decision_id: SYN-DESIGN-042
problem: Missing shipping input on a subset of orders
options:
  - global_customer_default
  - order_level_control
recommended: order_level_control
why: Multiple process variants require different values
evidence:
  - synthetic-process-matrix-v2
risk_if_changed: Existing special processes may behave differently
owner: sales-solution-lead
review_when: New process variant or proven business gap
~~~

This record is synthetic. A useful decision history holds only **current** design choices and important rejected options, with links to proof. Old rules should have expiry or supersession metadata.

## A 40-minute practice loop

Choose one real **public** PR in a project you own. Compare its description with the original issue, previous related PRs and any documented decision. Add a five-line "why this is the right change" section—not a generic AI summary.

Then give a coding agent the same task with and without the decision history. Evaluate which version respects the product boundary and which introduces unnecessary functionality. The agent's final answer is not sufficient; inspect the diff and tests.

**Lead question:** When the best code implementation conflicts with a previously approved architecture decision, who can authorize the exception? What evidence would justify reopening that decision?

**Takeaway:** Before asking for a patch, give the agent the decision it must preserve and a case that would expose a violation.

Related: [Evidence-backed PRs](/labs/ai-ready/video-lessons/evidence-backed-ai-prs/) · [Decision Design](/ddd/) · [Source talk](https://aietalks.com/talks/what-your-coding-agent-cant-see-in-the-code).

**Source boundary:** Linear workflow details are drawn from the speaker's account. The SAP scenario and decision record are synthetic.

*Agent-reviewed educational interpretation; all SAP scenarios are synthetic. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Connected the previous product decision to a regression test for the new change. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
