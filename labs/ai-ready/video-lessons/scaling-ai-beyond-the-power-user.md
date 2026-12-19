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
last_modified_at: 2026-12-19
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

The handoff is where I would draw the system boundary. An LLM can read the permitted notes and draft an explanation. It can even suggest where to look next. A service or a simple script can check that the message and destination record refer to the same customer and the same change. The reviewer decides whether those observations support the diagnosis. The person who owns the process still decides what to do about it. None of these steps requires the model to close a ticket or send a failed message again.

There is also a difference between a good diagnosis and a successful update. The reviewer may accept “we couldn't read the destination; this team now needs to check it.” That is a sound diagnosis with a next action. It is not permission to tell the business that the update arrived. I would make that distinction explicit in the ticket, so the assistant cannot save time by sounding more certain than the evidence allows.

I would follow a few tickets from arrival to acceptance. Write down when the ticket arrived, when it first reached a reviewer and when the evidence was accepted. Keep a separate record of the minutes people actively spent preparing and reviewing it. Those numbers tell different stories. A ticket can wait six hours for somebody who needs only five minutes to review it. Making that person two minutes faster will not remove the six-hour queue.

Also write down why tickets come back. For missing references, start with a shared checklist. For a message reference that points to the wrong customer, use a fixed validation that compares the records. If the consultant still spends most of the time reading unfamiliar records and forming a plausible explanation, then try an assistant there. Ask it to separate observations from hypotheses and to name what it couldn't confirm. You can run that experiment without letting it change data or close tickets.

## Compare work under the same review standard

I'd start with one repeated task and two people. Agree that an accepted diagnosis must identify the business record and the relevant message, state what the destination confirmed, and show the next action if evidence is missing. Use comparable cases for the baseline and pilot. Keep normal updates separate from difficult exceptions so a week of easy cases doesn't turn into a claim that the assistant was faster. If possible, let the same people try both approaches and vary which they use first.

A spreadsheet is enough for the first round. Give each ticket a row with its case type, the three timestamps, preparation and review minutes, and a reason if it came back. Keep open tickets visible, with their age at the end of the pilot. If you compare only tickets that closed, the tickets that waited longest can drop out of the result. Report the number still waiting alongside the typical time for those accepted. A small pilot can tell you where to look next, not promise the same gain to every team.

Here is a trap you can see with only three tickets. At noon, the old process has three accepted diagnoses. With the new process, one easy ticket is accepted sooner, a second contains a reference to the wrong customer, and the third is still waiting. If you look only at the time for accepted tickets, the new process wins. If you ask how many reliable diagnoses the team could use by noon, it loses. Both numbers can be true. It's the difference between timing the one car that got through and counting the cars still in the queue.

Consider two ways the pilot might turn out. In one, drafting falls by thirty minutes but review takes an extra twenty because the evidence jumps between sources. Keeping the tool and improving the handoff may make sense. In the other, review effort doesn't change and every ticket waits until a single weekly review. That is mainly a scheduling problem. Buying another model is unlikely to help either case until we know which delay we are trying to remove.

## Make the next experiment smaller than the next purchase

If review is the constraint, try handing over one evidence packet with stable references and a plain statement of what remains unknown. If the team starts to accept sound diagnoses sooner, check whether that improvement holds on exception cases and with more than one consultant. If the acceptance rate falls or critical evidence goes missing, don't widen the pilot just because drafting is easier.

If the team spends more time repeating the same checks, make that the next experiment. Keep the reviewer and the acceptance rule. Change only the handoff: include the exact record, the relevant message, the status at the destination and any missing evidence. For a repeated check on known fields, try ordinary code before giving the model a longer prompt. If the delay comes from waiting for an available reviewer, a scheduled review slot or a smaller batch may do more than either tool. Use the cause of the delay to choose what to change.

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

## A 15-minute exercise: measure the handoff

The cases below are fixed practice inputs, not pilot results. Use the same three case IDs and a cutoff 120 minutes after the start. For each case, record arrival, first draft, the time an approval was marked, minutes spent reviewing by the cutoff, and whether the evidence supports the diagnosis. A properly supported “destination unknown” can pass; a reference to the wrong record cannot.

Save as `team_flow.py` and run `python3 team_flow.py`. In the exercise, evidence is pre-labelled so you can focus on what the dashboard counts. In a real pilot, check the source, message, destination and the proposed conclusion before giving the case that label.

~~~python
from statistics import median

# Arrival, first draft, approval marker, reviewer minutes, evidence OK.
manual = {
    "A": (0, 40, 70, 13, True),
    "B": (10, 50, 85, 12, True),
    "C": (20, 60, 100, 14, True),
}
assisted = {
    "A": (0, 10, 45, 9, True),
    "B": (10, 20, 60, 37, False),  # Wrong customer reference.
    "C": (20, 30, 135, 38, True),  # Not ready at minute 120.
}


def summarize(cases, cutoff=120):
    draft_delays, accepted_delays, open_ages = [], [], []
    reviewer_minutes, unsupported_approvals = 0, 0
    for arrival, draft, approval, review, evidence_ok in cases.values():
        if arrival > cutoff:
            continue
        if draft is not None and draft <= cutoff:
            draft_delays.append(draft - arrival)
        reviewer_minutes += review
        marked = approval is not None and approval <= cutoff
        if marked and evidence_ok:
            accepted_delays.append(approval - arrival)
        else:
            open_ages.append(cutoff - arrival)
            unsupported_approvals += int(marked and not evidence_ok)

    return (
        median(draft_delays) if draft_delays else None,
        median(accepted_delays) if accepted_delays else None,
        len(accepted_delays),
        sorted(open_ages),
        reviewer_minutes,
        unsupported_approvals,
    )


assert summarize(manual) == (40, 75, 3, [], 39, 0)
assert summarize(assisted) == (10, 45, 1, [100, 110], 84, 1)
assert summarize({}) == (None, None, 0, [], 0, 0)
assert summarize({"A": (0, None, None, 0, False)}) == (
    None, None, 0, [120], 0, 0
)
assert summarize({"B": assisted["B"]})[2] == 0
assert summarize({"C": assisted["C"]})[2] == 0
assert summarize({"D": (121, 130, 140, 0, True)})[2:] == (0, [], 0, 0)
print("7 checks passed. Manual: 3 accepted; assisted: 1 accepted.")
~~~

Read each result in this order: median draft delay, median delay for accepted cases, count accepted, ages of the cases still open, total reviewer minutes, and unsupported approval markers. A median is the middle of the observed delays. The assisted median of forty-five minutes is based on just one accepted case. It does not describe the two cases still open. In the practice inputs, the assisted path leaves two unresolved and more than doubles review work. The marker on the wrong customer is a separate quality failure, even if a later correction is possible.

As a negative control, change `if marked and evidence_ok:` to `if marked:` and run again. The second assertion must fail: you have counted a diagnosis with the wrong customer as usable. Restore the condition, then try counting late approvals as if they arrived before the cutoff. That must also fail. The exercise checks the measurement logic; it has not run an LLM or measured a team.

For a real comparison, export basic ticket events to a spreadsheet or a small script. Use the same case types and window for both approaches, then check a sample of approvals against their evidence. Record rework and cases that are still waiting. The [DORA guide to work visibility](https://dora.dev/capabilities/work-visibility-in-value-stream/) explains how to examine upstream and downstream steps together.

## A 30-day experiment

Choose **one repeated team problem**, not five AI products. For example, preparing a diagnostic response to a failed master-data replication.

Week 1: measure current time, sources and rework. Week 2: create a shared read-only playbook with synthetic test cases. Week 3: pilot with two consultants and human review. Week 4: measure accepted results, review time and new failure modes.

Use similar cases across two people and log which cases they could not complete. Compare time to accepted diagnosis, how often a reviewer sent it back, and whether the evidence met the same standard. Before starting, agree who can stop the pilot. If a wrong-record diagnosis is accepted, pause expansion and review how the check was missed. If preparation gets faster but the team accepts fewer sound diagnoses by the checkpoint, fix the handoff before widening the pilot. Don't extrapolate from one enthusiastic user.

**Lead-level question:** Your manager says "everyone has ChatGPT, so SAP delivery should be 50% faster." How would you challenge the assumption respectfully, propose an experiment and agree on a business metric?

**Takeaway:** A faster draft matters when the team can accept the result sooner without losing evidence or quality.

Related: [Business AI](/labs/business-ai/) · [Decision Design](/ddd/) · [Talk source](https://aietalks.com/talks/why-ai-makes-you-100x-faster-but-not-your-company).

**Source boundary:** The organizational thesis is drawn from the talk. Quantified gains are not assumed. SAP scenarios and the experiment are proposals, not reported project results.

*Agent-reviewed educational interpretation; all SAP scenarios are synthetic. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-19">2026-12-19</time><span>Separated model, service and reviewer responsibilities. Added a local exercise that measures accepted diagnoses, reviewer effort and cases still waiting at the cutoff.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a handoff case and a team pilot that measures review effort and time to acceptance.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added a lightweight measurement method that keeps unfinished work visible. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
