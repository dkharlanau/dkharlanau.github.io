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

**Measure when the next person can accept the result, not when the first person finishes a draft.** A faster draft matters. But it is only one step in the work, and it can make the next step harder if reviewers have to recreate the evidence.

## The diagnosis that saved thirty minutes and waited overnight

Imagine a consultant investigating why a customer's details did not reach another system. It used to take forty minutes to prepare a diagnosis. With an assistant, a draft is ready in ten. It says the update probably failed during replication, but it doesn't identify the message or the destination record. The reviewer asks for both. The ticket comes back at the end of the day and goes into tomorrow's queue. The drafting gain is real. So is the delay.

I would follow a few tickets from arrival to acceptance. Write down when the ticket arrived, when it first reached a reviewer and when the evidence was accepted. Keep a separate record of the minutes people actively spent preparing and reviewing it. Those numbers tell different stories. A ticket can wait six hours for somebody who needs only five minutes to review it. Making that person two minutes faster will not remove the six-hour queue.

Also write down why tickets come back. For missing references, start with a shared checklist. For a message reference that points to the wrong customer, use a fixed validation that compares the records. If the consultant still spends most of the time reading unfamiliar records and forming a plausible explanation, then try an assistant there. Ask it to separate observations from hypotheses and to name what it couldn't confirm. You can run that experiment without letting it change data or close tickets.

## Compare work under the same review standard

I'd start with one repeated task and two people. Agree that an accepted diagnosis must identify the business record and the relevant message, state what the destination confirmed, and show the next action if evidence is missing. Use comparable cases for the baseline and pilot. Keep normal updates separate from difficult exceptions so a week of easy cases doesn't turn into a claim that the assistant was faster. If possible, let the same people try both approaches and vary which they use first.

A spreadsheet is enough for the first round. Give each ticket a row with its case type, the three timestamps, preparation and review minutes, and a reason if it came back. Keep open tickets visible, with their age at the end of the pilot. If you compare only tickets that closed, the tickets that waited longest can drop out of the result. Report the number still waiting alongside the typical time for those accepted. A small pilot can tell you where to look next, not promise the same gain to every team.

Consider two ways the pilot might turn out. In one, drafting falls by thirty minutes but review takes an extra twenty because the evidence jumps between sources. Keeping the tool and improving the handoff may make sense. In the other, review effort doesn't change and every ticket waits until a single weekly review. That is mainly a scheduling problem. Buying another model is unlikely to help either case until we know which delay we are trying to remove.

## Make the next experiment smaller than the next purchase

If review is the constraint, try handing over one evidence packet with stable references and a plain statement of what remains unknown. If the team starts to accept sound diagnoses sooner, check whether that improvement holds on exception cases and with more than one consultant. If the acceptance rate falls or critical evidence goes missing, don't widen the pilot just because drafting is easier.

My test is **faster for whom, up to which point, and with what evidence?** Use it in the next project meeting. It brings the conversation back from how quickly someone can fill a screen to how quickly the team can make a decision it can stand behind.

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a handoff case and a team pilot that measures review effort and time to acceptance.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added a lightweight measurement method that keeps unfinished work visible. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
