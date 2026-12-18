---
layout: course-lesson
title: "One Consultant Gets Faster. Why Does the Team Still Work the Same?"
description: "Practical AI Engineer lesson on AI adoption, standardized process, organizational outcomes. Source-based insights, SAP decisions and an exercise."
permalink: /labs/ai-ready/video-lessons/scaling-ai-beyond-the-power-user/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review system bottlenecks, shared playbooks and end-to-end value measurement; no productivity guarantee. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "scale AI adoption from individual consultant to SAP delivery team"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [lead-team, ai-business-value, lead-stakeholders]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--scaling-ai-beyond-the-power-user.json"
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
# One Consultant Gets Faster. Why Does the Team Still Work the Same?

**Measure the work from the first request to the result the team can accept.** If the handoff takes two days, making the first draft faster may leave the main problem untouched.

A consultant used to spend forty minutes preparing a diagnosis for a failed customer update. With an assistant, it takes ten. By the next afternoon, the ticket is still waiting for review: the draft doesn’t name the message reference or say which record the consultant checked. The reviewer asks for both, and the ticket goes back to the queue. Thirty minutes were saved at the start. The person waiting for an answer may never notice.

I’d take a few similar tickets and mark when each arrived, when someone first sent it for review, and when the reviewer accepted it. Keep the return reasons with those times. If missing references are common, agree on a short checklist first. If a reference is present but often belongs to the wrong customer, a fixed check may solve that. If getting to a good answer still takes a long time because people must read unfamiliar records and compare them, that’s a more useful place to try an assistant.

Then try it with two people on comparable cases. Keep the same review standard. Compare the time to an accepted result, and count the tickets the reviewer had to send back. If the draft got faster but the reviewer now spends longer checking it, you’ve moved the work. If both can finish sooner and the evidence stays sound, you have a reason to keep going.

Look at where the next person has to wait or ask again. That will usually give you a better first job for automation than the task with the most impressive demo.

You don't need a dashboard to find the first delay. A small sheet with those three times and a reason for each return is enough for the pilot. Keep complete cases and cases still waiting separate. Otherwise the slowest work can disappear from the calculation just because it hasn't finished yet.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. An assistant cuts drafting time from forty minutes to ten, but tickets still wait overnight for review. Explain what you would measure and what you would try before buying another tool.

<details>
<summary>What to listen for in your answer</summary>
<p>Track arrival, first review submission and final acceptance, plus returns and reviewer effort. If missing references cause rework, agree a checklist; if references point to the wrong record, test a fixed validation. Compare similar tickets under the same review standard.</p>
</details>

Mitchell Troyanovsky (Basis) discusses this problem in [Why AI Makes You 100x Faster but Not Your Company](https://aietalks.com/talks/why-ai-makes-you-100x-faster-but-not-your-company). The title is not an improvement to assume in a business case.

## A systems-thinking diagnosis

A project follows a chain:

~~~text
Business request -> clarification -> design -> build -> review -> transport
                 -> tests -> data -> approval -> deployment -> support
~~~

Making *build* twice as fast does little if review, data readiness and approval dominate end-to-end cycle time. The bottleneck simply moves. AI can also create **more unfinished work** if it accelerates task generation faster than the organization can validate outcomes.

This is a classic constraint problem: optimize the **flow of completed value**, not one person's keystrokes.

## Three patterns that scale better than private prompts

| Pattern | What the team gets | Minimum control |
| --- | --- | --- |
| Shared task playbook | Same definition of done for repeat work | Owner, input contract, approved output |
| Evidence-backed review | Faster acceptance, fewer repeated questions | Tests, trace and exact artifact version |
| Reusable data / automation tool | Repeatable steps across people and projects | Access scope, eval fixtures, rollback |

For an SAP transformation team, a shared **data validation workflow** may provide more value than ten private assistants that each compare customer exports differently.

## The architecture is also an operating model

The speakers' message about **opinionated agents** is that users should not have to invent the process every time. In a complex project, "opinionated" means enforcing agreed quality and escalation paths while letting experts challenge exceptions. It must not become an excuse to hide decisions from users.

A useful AI job charter defines:
- Business outcome: e.g., reduce time from defect arrival to evidence-backed triage.
- Input contract: what data is allowed, fresh and authoritative.
- Output: recommendation, evidence, uncertainties and decision owner.
- Autonomy limit: read/prepare/write.
- Measurement: cycle time, accepted resolution, rework, incidents and total cost.

## A 30-day experiment

Choose **one repeated team problem**, not five AI products. For example, preparing a diagnostic response to a failed master-data replication.

Week 1: measure current time, sources and rework. Week 2: create a shared read-only playbook with synthetic test cases. Week 3: pilot with two consultants and human review. Week 4: measure accepted results, review time and new failure modes.

Use similar cases across two people and log which cases they could not complete. Compare time to accepted diagnosis, how often a reviewer sent it back, and whether the evidence met the same standard. If preparation gets faster but review time or return rates rise, fix the handoff before widening the pilot. Don't extrapolate from one enthusiastic user.

**Lead-level question:** Your manager says "everyone has ChatGPT, so SAP delivery should be 50% faster." How would you challenge the assumption respectfully, propose an experiment and agree on a business metric?

**Takeaway:** A faster draft matters when the team can accept the result sooner without losing evidence or quality.

Related: [Business AI](/labs/business-ai/) · [Decision Design](/ddd/) · [Talk source](https://aietalks.com/talks/why-ai-makes-you-100x-faster-but-not-your-company).

**Source boundary:** The organizational thesis is drawn from the talk. Quantified gains are not assumed. SAP scenarios and the experiment are proposals, not reported project results.

*Agent-reviewed educational interpretation; all SAP scenarios are synthetic. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added a lightweight measurement method that keeps unfinished work visible. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
