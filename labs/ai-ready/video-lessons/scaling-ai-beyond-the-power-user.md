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
last_reviewed: 2026-12-31
evidence_review_mode: selective_or_heuristic
review_method: "2026-12-31 manuscript and local flow-accounting example reviewed against DORA work visibility and Kanban Guide flow definitions. Agent page-level editorial review: Review system bottlenecks, shared playbooks and end-to-end value measurement; no productivity guarantee. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "scale AI adoption from individual consultant to SAP delivery team"
last_modified_at: 2026-12-31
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

**Principle: optimize the flow of accepted work, not the speed of producing individual outputs.** Saving time on one step is valuable if it removes a constraint on something the organization actually needs. Otherwise we may produce a growing queue of unfinished work.

Think about a small workshop. One station prepares wooden parts and another checks them before they leave the building. The first station buys a faster machine. Now it produces twice as many parts each hour, but the second station can still check only the same number. The owner may see a very busy workshop and many impressive piles of parts. The customer sees no improvement in delivery.

The same problem can happen when a team introduces AI. A large language model, or LLM, generates text or code from instructions and context. An agent uses the model together with tools, such as a connector to an issue tracker or a read-only business API. The surrounding application manages access, records tool results and decides what happens next. These are useful capabilities. They are not yet a delivery process.

A value stream is the sequence of activities through which a request becomes something useful for someone else. It includes preparation, waiting, decisions, corrections and handoffs. A work item is the unit we follow through that stream. In a support process it could be one investigation. Define its start and finish before measuring it. If we change the definition halfway through a pilot, the comparison no longer tells us what we think it does.

A team's throughput describes how many work items complete within a period. Work in progress describes items that have started but have not reached the defined finish. A backlog can include requests that have arrived but have not started. These terms depend on the boundary we choose. For our investigation example, I'll use a wider measure called open cases: everything received and not currently accepted. Some of those cases may be waiting for someone to start.

A bottleneck is the constraint that limits the flow through the system. It might be a person who can review only a certain number of cases, a slow source system, a decision that waits for approval, or an unnecessarily complicated process. The intervention depends on the real constraint. A faster model is one option, not the default answer.

The architecture therefore needs more than a prompt and a chat window. It needs a work item with a stable identity, an agreed path through the workflow, a way to retrieve reliable evidence, a definition of acceptance, and a record of those events. Then we can ask a useful question: does the assistant make that path better for the people who depend on the result?

## The diagnosis that saved thirty minutes and waited overnight

A consultant used to spend forty minutes preparing the first diagnosis of an integration incident. With an AI assistant, the draft is ready after ten minutes. At last, we have a measurable improvement.

But the reviewer looks at the diagnosis at the end of the day and sends it back. It says the customer update probably failed during replication, without identifying the relevant integration message or confirming the receiving-system record.

The consultant will investigate the case tomorrow. The first draft was genuinely faster. The team still doesn't have a diagnosis it can use.

I want to end this course by looking at the whole flow of work. If we understand where the time goes and what people need from the work, we can make a better decision about where artificial intelligence belongs.

Think about two clocks in that support process. The first starts when the consultant begins preparing a diagnosis and stops when a draft is available. The second starts when the incident arrives and stops when the next person accepts the evidence and can act on it.

Both clocks can tell us something useful. The first is a measure of part of the consultant's effort. The second tells us how long it took to reach a usable handoff. Improving the first doesn't guarantee a similar improvement in the second.

We also need to define a usable handoff. For our integration incident, the support team might need the customer record, reference to the relevant change or message, the observed destination state, and an appropriate next step.

If the receiving system is unavailable, a good diagnosis might say exactly which evidence is missing and which owner can investigate it. That is a useful handoff, even though the underlying business issue remains unresolved. We should distinguish the accepted investigation result from an update that has actually reached its destination.

Let's make the architecture concrete. The incident arrives in a ticket system. A task-oriented read service retrieves the relevant message and the destination record, using the access assigned to the incident team. A deterministic check compares the returned identifiers with the ticket. The agent passes the observations to the LLM for an explanation, and the harness keeps the references so that the reviewer can inspect them.

If the message is missing, the service must represent absence or uncertainty rather than quietly supplying a similar message. The model may explain why the evidence is insufficient. The application does not mark the investigation accepted until a reviewer, or an explicitly authorized automated check, confirms the defined standard. Any action that modifies a business document is a separate operation with its own policy.

This is a reusable task rather than a personal collection of clever prompts. The next consultant gets the same evidence contract, the same checks and the same way to handle uncertainty. The model can change without forcing the organization to invent its support process again.

Where could a model help? It might organize the permitted incident notes, interpret an unfamiliar error or make the evidence easier for the next person to understand. Ordinary code can verify known record identifiers and retrieve agreed observations. The support reviewer decides whether the findings meet the accepted standard. The process owner determines what should happen to the affected business records.

When we follow a ticket through those activities, we can see where it spends time. It may wait for an unavailable service. It may wait in a reviewer’s queue. Or it may come back because the relevant message reference is missing.

An AI productivity statistic that combines all those delays into one number won't tell us which part of the process to improve.

## Compare work under the same review standard

Let's plan a small trial. Choose one recurring incident type and agree on the minimum evidence required for the next support team to accept the diagnosis.

Then compare the ordinary process with the assistant-supported process on comparable cases. I'd include straightforward ones as well as cases with missing or conflicting observations.

If possible, have a few people try both approaches in different orders. A person who already knows the incident very well may use a shortcut that someone new to the team wouldn't know about. Comparing similar work under the same standard helps us understand what the new design contributes.

What should we record? When did the case arrive? When was the first draft prepared? When did review start, and when was the evidence accepted? How much active effort did the preparation and review require? Why did a ticket return for additional work?

A small spreadsheet can be enough for this first experiment. We don't need to record every keystroke or collect all the personal information that happens to appear in an incident. Relevant timestamps and a few clearly defined outcomes can help us locate the main source of delay.

It is important to keep unfinished cases in the picture. Suppose three incidents arrive in time for a noon review. With the original process, all three investigations are accepted by noon. With the AI-supported process, an easy one is accepted earlier, another contains the wrong customer reference, and a third is still waiting for missing evidence.

If we measure only the time taken for the one accepted AI-supported case, the new process could look very impressive. But at noon the team has one usable diagnosis compared with three in the original process.

This is a reason to measure both elapsed time and the number of accepted results, including the cases still open at a defined observation point. Important errors, such as using the wrong customer record, should also be visible independently of the averages.

There is another trap when we measure a team over several days. A ticket can be accepted in the morning and reopened in the afternoon because the evidence turns out to refer to the wrong change. A dashboard that counts every acceptance event can report two completed items when the same case is accepted twice. That is a different measure from the number of cases currently accepted.

A practical solution is to keep a small flow ledger. Record each relevant event with a stable event identifier, the case identifier, time, type of transition and evidence reference. An accepted event moves one open case to the accepted state. A reopened event moves the same case back. A duplicate delivery of an event must not create another transition. Decide how to account for other exits, such as a withdrawn request. They may reduce the open count, but they do not represent successful investigations.

We can reconcile the work at the end of a measurement period. Start with the open cases at the beginning. Add new arrivals and cases reopened during the period. Subtract valid acceptances and any other separately defined exits. The remainder should match the open cases at the end. This is simple accounting, not a prediction about how fast the team will work.

Suppose we begin a review window with four open investigations and one earlier accepted investigation. Three new cases arrive. The team accepts two, but the previously accepted case is reopened. We should end with six open investigations. The team performed two acceptance actions, yet the net accepted population increased by just one. Neither number is wrong. They answer different questions.

In the local example after the spoken lesson, we reconstruct those transitions from events and reject a repeated acceptance, unless the case was genuinely reopened first. We also ignore an exact duplicate event and exclude events beyond the observation cutoff. This prevents a retry of an export from inflating the report. A real export must establish the opening state and the completeness of the event stream. Without those, the accounting can be internally consistent and still describe only part of what happened.

Now consider two other situations. In the first, an assistant reduces drafting time by thirty minutes, but the reviewer spends twenty additional minutes looking for evidence. The active work has moved around the team. We need to improve the handoff. In the second, preparation and review both take only a few minutes, yet tickets wait until a weekly scheduled meeting. A better model would not solve that waiting time. We should discuss when review is available and whether the work can arrive in smaller batches.

Notice how the same observation, faster AI-assisted drafting, can lead to completely different next decisions.

## Make the next experiment smaller than the next purchase

I would choose the next improvement based on the constraint we actually observed.

If the reviewer is repeatedly missing the message reference, we can improve the checklist or write a small matching function. If the main difficulty is understanding an unfamiliar error message, a language model may be a useful interpreter. If the evidence already exists but is scattered across systems, design a task-oriented read operation that returns the relevant observations together.

Suppose we test a template and a deterministic check of the customer and change identifiers. We find that fewer tickets are returned for missing or incorrect references. Now the reviewers can work with the evidence more directly.

The next observation might show that the biggest delay is no longer preparation at all. It is the time the cases spend waiting for a reviewer. Continuing to optimize the preparation step may be less valuable than addressing the review schedule.

This is a useful idea from systems thinking: the performance of one component matters in relation to the flow of work it contributes to. The fastest component may not be the one that determines how quickly a useful outcome arrives.

There is also a financial question. Count the effort of the people preparing and reviewing the work, the model and tool calls, the maintenance of the shared workflow and any additional investigation that the assistant creates. If the same money now produces more useful accepted results under the same quality standard, that may be an improvement. If one pays for a subscription while another person spends extra time checking unreliable output, the subscription price alone tells very little.

One useful unit is the total cost of the pilot divided by the number of accepted results within its defined scope. If there are no accepted results, the cost per accepted result is undefined, not zero. Keep the open work and costs visible alongside the ratio. Never treat the model's response count as the number of successful cases. Do not assume a lower measured cost immediately becomes cash savings: time released from one task may be spent elsewhere, or it may be needed to deal with existing demand.

The team must also decide what to do with new capacity. If review is the constraint, limit how many new drafts enter the review queue while it is full. A shared workflow can expose which items wait, what evidence is missing and who owns the next step. The number of permitted open review items should be based on observed workload and adjusted with the people who do that work, not selected by the LLM.

I would be careful about generalizing the findings of a small trial. Different teams have different incident types, access restrictions, experience and review processes. A result on a few familiar cases can justify another bounded experiment. It does not establish savings across the company. Keep the assumptions visible, and don't expand a capability if critical errors or missing evidence are increasing.

The practice material for this final lesson explores how a measurement can hide incomplete work and how to choose a smaller intervention. It doesn't establish the improvement of any real team.

Now let's take a step back. At the beginning of the course, we looked at a warehouse decision that might not need an AI model at all. We followed tool calls and their uncertain outcomes, examined authorization, documentation and retrieval, explored graphs, tested AI behavior and considered the platform that makes those operations reliable.

There is one idea connecting those subjects which I would take into an architecture discussion. Start with what another person or system actually needs to happen, then work backwards to the evidence, the decisions and the components that can support that outcome. A language model is one of those components, not a substitute for understanding the process.

You can apply this even without building a new agent. Take a piece of work your team performs regularly. Follow it until somebody else can use its result. Ask which decision requires judgment, which fact can be verified directly, where the work waits and which failure would really matter. Choose a modest improvement that you can test on those conditions.

That's a good way to develop engineering judgment as artificial intelligence changes how we build software. The ability to produce an artifact more quickly is valuable. The ability to recognize whether it solves the right problem, with evidence you can defend, is what makes that speed useful.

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

### Reconcile the flow before trusting the dashboard

The earlier exercise compares a fixed cohort at one deadline. This example reconstructs the open and accepted case sets from a small chronological event stream. It covers only arrivals, evidence-approved acceptance and reopenings. There are no cancellations, transfers or withdrawals in this fixture. The opening snapshot must describe the same boundary as the events. Every event is already normalized and ordered by its source; the timestamps in minutes are illustrative. The example does not establish the completeness of a real ticket export.

Save as `flow_ledger.py` and run `python3 flow_ledger.py`.

~~~python
from dataclasses import dataclass


@dataclass(frozen=True)
class Event:
    event_id: str
    minute: int
    case: str
    kind: str
    evidence_ok: bool = False


def reconcile(opening, accepted_before, events, cutoff):
    opened = set(opening)
    accepted = set(accepted_before)
    if opened & accepted:
        raise ValueError("Overlapping opening states")
    seen = {}
    arrivals = completions = reopenings = 0
    previous_minute = -1
    for e in events:
        if e.event_id in seen:
            if seen[e.event_id] != e:
                raise ValueError("Conflicting event identity")
            continue
        if e.minute < previous_minute:
            raise ValueError("Events not ordered")
        previous_minute = e.minute
        if e.minute > cutoff:
            break
        seen[e.event_id] = e
        if e.kind == "arrival" and e.case not in opened | accepted:
            opened.add(e.case)
            arrivals += 1
        elif (e.kind == "accepted" and e.case in opened
              and e.evidence_ok):
            opened.remove(e.case)
            accepted.add(e.case)
            completions += 1
        elif e.kind == "reopened" and e.case in accepted:
            accepted.remove(e.case)
            opened.add(e.case)
            reopenings += 1
        else:
            raise ValueError("Invalid transition or missing evidence")

    assert len(opened) == len(opening) + arrivals + reopenings - completions
    assert len(accepted) == len(accepted_before) + completions - reopenings
    return opened, accepted, (arrivals, completions, reopenings)


opening = {"A", "B", "C", "D"}
accepted_before = {"X"}
e = [
    Event("1", 1, "E", "arrival"),
    Event("2", 2, "F", "arrival"),
    Event("3", 3, "G", "arrival"),
    Event("4", 4, "A", "accepted", True),
    Event("5", 5, "B", "accepted", True),
    Event("6", 6, "X", "reopened"),
    Event("7", 11, "C", "accepted", True),
]
expected = ({"C", "D", "E", "F", "G", "X"}, {"A", "B"}, (3, 2, 1))
assert reconcile(opening, accepted_before, e, 10) == expected
assert reconcile(opening, accepted_before, e[:5] + [e[4]] + e[5:], 10) == expected
assert reconcile(opening, accepted_before, e, 0) == (opening, accepted_before, (0, 0, 0))
assert reconcile(opening, accepted_before, e, 11)[2] == (3, 3, 1)
reaccepted = e[:6] + [Event("8", 7, "X", "accepted", True)]
assert reconcile(opening, accepted_before, reaccepted, 10)[2] == (3, 3, 1)

invalid = [
    Event("8", 7, "C", "accepted"),       # No evidence.
    Event("8", 7, "A", "accepted", True), # Already accepted.
    Event("5", 7, "C", "accepted", True), # Conflicting event ID.
    Event("8", 7, "Z", "reopened"),       # Unknown case.
]
for bad in invalid:
    try:
        reconcile(opening, accepted_before, e[:6] + [bad], 10)
    except ValueError:
        continue
    raise AssertionError("Invalid event accepted")
print("Nine flow-ledger checks passed.")
~~~

With the agreed cutoff, six cases remain open. The accepted population is two, compared with one when the period started. The three totals describe transitions, not three distinct new completions. The next acceptance of a reopened case is valid, but a repeated acceptance without a reopening is not. For a real system, also define event ordering when times are equal, validate the entire input before stopping at the first future event, determine how to handle late events and incomplete exports, and separate withdrawn work from completed work. The [Kanban Guide](https://kanbanguides.org/the-kanban-guide/) describes workflow boundaries and flow metrics; the ledger above is a tailored accounting exercise, not a standard Kanban metric or a measured productivity study.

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
  <li><time datetime="2026-12-31">2026-12-31</time><span>Explained value stream, work items, bottlenecks and agent architecture before the case; added local flow accounting with reopened cases and duplicate events.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Separated model, service and reviewer responsibilities. Added a local exercise that measures accepted diagnoses, reviewer effort and cases still waiting at the cutoff.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a handoff case and a team pilot that measures review effort and time to acceptance.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added a lightweight measurement method that keeps unfinished work visible. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
