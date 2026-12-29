---
topics: ["productivity-execution-control", "daily-execution-review"]
layout: default
title: "Daily Execution Review Working Skill"
description: "Run a 10-minute structured daily review that tracks progress, surfaces blockers, and resets priorities so the team starts each day with clarity and alignment."
permalink: /skill-hub/productivity-execution-control/daily-execution-review-working-skill/
last_modified_at: 2026-06-12
status: reviewed
verified: true
evidence_urls: ["/scenarios/idoc-api-integration-failures-ownership/"]
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/productivity-execution-control/">Productivity and Execution Control</a></li>
    <li aria-current="page">Daily Execution Review</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <p class="eyebrow">Skill Hub — Productivity and Execution Control</p>
  <h1>Daily Execution Review Working Skill</h1>
  <p class="lead">Run a 10-minute structured daily review that tracks what was done, surfaces what is blocked, and resets priorities so the team starts each day with clarity and alignment.</p>
  <p><strong>Example</strong> · For the <a href="{{ page.evidence_urls.first | escape }}">integration incident</a>, close the day by naming the last confirmed hop, the next inspection and the person expected to report back.</p>

  <section>
    <h2>What this skill is for</h2>
    <p>Most teams lose half a day to context switching, status hunting, and priority confusion. The Daily Execution Review is a disciplined 10-minute habit that replaces chaos with a single shared record. The output is a Daily Execution Review Record: a brief document that states what was completed yesterday, what is in progress today, what is blocked, what changed overnight, and what the top priority is for the next day. The record is not a status report for management; it is a planning tool for the team. It ensures that everyone knows what matters today, that blockers are surfaced before they become crises, and that yesterday's decisions are not forgotten by tomorrow.</p>
  </section>

  <section>
    <h2>When to use this skill</h2>
    <ul>
      <li>At the start of each workday, before the team begins execution.</li>
      <li>After a weekend or holiday when context has been lost.</li>
      <li>When a new critical issue has arrived overnight and the day's plan must be adjusted.</li>
      <li>When a team member is returning from absence and needs to catch up quickly.</li>
      <li>When a distributed team needs asynchronous alignment across time zones.</li>
      <li>When an AI agent is reviewing a project's status and needs a structured daily summary to base decisions on.</li>
    </ul>
  </section>

  <section>
    <h2>Real work situations</h2>

    <h3>AMS support team: Monday morning chaos</h3>
    <p>An AMS support team starts Monday with 15 new tickets, three weekend alerts, and a pending system maintenance window. Without a daily review, each analyst picks their own starting point. Two analysts start on the same ticket. One analyst spends an hour on a low-priority issue while a credit block goes unaddressed. The team lead discovers the duplication at 11:00. With a Daily Execution Review, the team spends 10 minutes at 08:30: review the weekend alerts, identify the credit block as today's top priority, assign tickets to analysts, and flag the maintenance window as a capacity constraint. The team is aligned by 08:40 and executes with purpose.</p>

    <h3>Project team: mid-sprint drift</h3>
    <p>A project team is two weeks into a four-week sprint. The sprint plan is outdated because three new requirements arrived and two tasks took longer than estimated. Without a daily review, the team continues working on the original plan, completing tasks that are no longer on the critical path while the real deadline approaches unnoticed. With a daily review, the team notices the drift on day 8, adjusts the plan, cuts two low-priority stories, and reassigns capacity to the critical path. The sprint delivers its committed scope.</p>

    <h3>Remote consultant: solo work with multiple clients</h3>
    <p>A consultant works remotely for three clients. On Tuesday morning, they have pending work from all three. Without a daily review, they switch between tasks based on which email is most recent, making no progress on any single client. With a daily review, the consultant spends 10 minutes reviewing yesterday's record, confirming that client A's critical fix is today's top priority, blocking out four hours for it, and scheduling client B's work for tomorrow. The record is shared with each client so they know when to expect updates. The consultant's work is transparent and predictable.</p>
  </section>

  <section>
    <h2>Inputs required</h2>
    <ul>
      <li>Yesterday's Daily Execution Review Record (if available).</li>
      <li>Current task or ticket queue with status updates from the previous day.</li>
      <li>Calendar of meetings, deadlines, and system maintenance windows for today.</li>
      <li>New items that arrived overnight: tickets, emails, alerts, or messages.</li>
      <li>Blocker status: any escalations awaiting resolution.</li>
      <li>Team capacity: who is available, who is on leave, who has reduced capacity.</li>
      <li>Priority Triage Result or sprint plan that defines what should be worked on today.</li>
      <li>Notes from any stakeholder communications that affect today's plan (optional).</li>
    </ul>
  </section>

  <section>
    <h2>Questions to ask</h2>
    <ul>
      <li>What did I complete yesterday that I can mark as done?</li>
      <li>What did I start yesterday but not finish, and what is the next step?</li>
      <li>What is blocking me today that I need help with?</li>
      <li>What arrived overnight that changes my priorities?</li>
      <li>What is the single most important thing I must finish today?</li>
      <li>What meeting or commitment consumes my capacity today?</li>
      <li>What did I learn yesterday that changes how I approach today's work?</li>
      <li>What am I at risk of forgetting if I do not write it down?</li>
    </ul>
  </section>

  <section>
    <h2>Working method</h2>
    <ol>
      <li><strong>Review yesterday's record.</strong> Read the previous day's record. Check what was planned, what was completed, and what was deferred. This is the starting point for today's review.</li>
      <li><strong>Record completed work.</strong> List every task or ticket that was completed since the last review. Include the task ID and a one-sentence outcome. This builds a visible track record of progress.</li>
      <li><strong>Record in-progress work.</strong> List every task that is currently being worked on. Include the task ID, the next step, and the estimated time to completion. This shows what is active and where the team is invested.</li>
      <li><strong>Surface blockers.</strong> List every task that is blocked, with the blocker description, the escalation status, and the expected resolution time. If a blocker has no escalation, create one now using the Blocker Escalation skill.</li>
      <li><strong>Record new arrivals.</strong> List every new task, ticket, or request that arrived since the last review. For each, decide whether it displaces existing work, is added to the queue, or is declined. Use the Priority Triage skill if the queue is full.</li>
      <li><strong>Record plan changes.</strong> List any decision, discovery, or communication that changes today's plan. Example: "Vendor API delayed by 2 days. WP-005 shifts to next week. WP-006 moves up."</li>
      <li><strong>Define today's top priority.</strong> State the single most important task or outcome for today. This is the task that, if completed, makes the day a success even if everything else fails.</li>
      <li><strong>Confirm today's plan.</strong> List the tasks that will be worked on today, in order, with owners and time estimates. Include a buffer for unexpected work. The plan should fit within available capacity.</li>
      <li><strong>Write the Daily Execution Review Record.</strong> Use the template below. Keep it to one page. The record is for the team, not for management reporting.</li>
      <li><strong>Share the record.</strong> Publish the record in a shared channel, document, or tool where the team can see it. For distributed teams, the record replaces the stand-up meeting. For co-located teams, the record is the input to a 5-minute stand-up.</li>
      <li><strong>Review the record at the end of the day.</strong> Spend 2 minutes updating the record with what actually happened. This becomes the input for tomorrow's review.</li>
    </ol>
  </section>

  <section>
    <h2>Decision rules</h2>
    <ul>
      <li>If a new arrival has higher priority than an in-progress task, stop the in-progress task and start the new one. Do not try to do both unless capacity allows.</li>
      <li>If a blocker has been open for more than one day without escalation, escalate it now.</li>
      <li>If yesterday's top priority was not completed, it is today's top priority unless a new critical arrival displaces it.</li>
      <li>If the plan exceeds available capacity, remove the lowest-priority task from today's plan, not the lowest-effort task.</li>
      <li>If the team has more than three blockers, the review is a blocker resolution session, not a planning session. Focus on removing blockers before planning new work.</li>
      <li>If the record is longer than one page, it is too detailed. Move details to the task or ticket and keep the record at the summary level.</li>
      <li>If no work was completed yesterday, the record must explain why, not hide it.</li>
    </ul>
  </section>

  <section>
    <h2>Deliverables</h2>
    <ul>
      <li><strong>Daily Execution Review Record</strong> — One-page summary of completed work, in-progress work, blockers, new arrivals, plan changes, today's top priority, and today's plan. See template below.</li>
      <li><strong>Blocker Update</strong> — If any blockers are surfaced, an escalation note or status update is produced.</li>
      <li><strong>Priority Adjustment Log</strong> — Record of any tasks that were re-prioritized, deferred, or declined due to new arrivals.</li>
    </ul>
  </section>

  <section>
    <h2>Templates</h2>

    <h3>Daily Execution Review Record (compact)</h3>
    <pre><code>---
artifact: Daily Execution Review Record
date: YYYY-MM-DD
reviewer: &lt;name&gt;
status: draft | confirmed | closed
---

## Completed yesterday
- &lt;Task ID&gt;: &lt;One-sentence outcome&gt;
- &lt;Task ID&gt;: &lt;One-sentence outcome&gt;

## In progress
- &lt;Task ID&gt;: &lt;Next step&gt; — ETA &lt;time&gt;
- &lt;Task ID&gt;: &lt;Next step&gt; — ETA &lt;time&gt;

## Blockers
- &lt;Task ID&gt;: &lt;Blocker description&gt; — Escalation: &lt;ID or status&gt; — Expected: &lt;time&gt;
- &lt;Task ID&gt;: &lt;Blocker description&gt; — Escalation: &lt;ID or status&gt; — Expected: &lt;time&gt;

## New arrivals
- &lt;Task ID&gt;: &lt;Description&gt; — Decision: &lt;accept / defer / decline&gt;
- &lt;Task ID&gt;: &lt;Description&gt; — Decision: &lt;accept / defer / decline&gt;

## Plan changes
- &lt;Change description&gt; — Impact: &lt;what changed&gt;

## Today's top priority
&lt;Single task or outcome that defines success for today&gt;

## Today's plan
| Time | Task | Owner | Notes |
|------|------|-------|-------|
| 08:30 | Daily review | team | 10 min |
| 09:00 | &lt;Task ID&gt; | &lt;name&gt; | &lt;notes&gt; |
| 13:00 | &lt;Task ID&gt; | &lt;name&gt; | &lt;notes&gt; |
| 16:00 | End-of-day update | &lt;name&gt; | 2 min |

## End-of-day actuals
- Completed: &lt;list&gt;
- Deferred: &lt;list&gt;
- Blockers added: &lt;list&gt;
- Notes for tomorrow: &lt;list&gt;
</code></pre>
  </section>

  <section>
    <h2>Quality checklist</h2>
    <ul>
      <li>The review is completed within 10 minutes.</li>
      <li>Every completed task has a one-sentence outcome, not just a title.</li>
      <li>Every in-progress task has a clear next step and an ETA.</li>
      <li>Every blocker has an escalation status or a planned resolution action.</li>
      <li>New arrivals are classified as accept, defer, or decline with a rationale.</li>
      <li>Today's top priority is a single item, not a list.</li>
      <li>Today's plan fits within available capacity, including a buffer.</li>
      <li>The record is one page or less.</li>
      <li>The record is shared with the team before work begins.</li>
      <li>End-of-day actuals are recorded for use in tomorrow's review.</li>
    </ul>
  </section>

  <section>
    <h2>Common mistakes</h2>
    <ul>
      <li><strong>Turning the review into a 30-minute status meeting.</strong> Consequence: the team spends more time talking about work than doing it. The review becomes a burden and is skipped. The discipline collapses.</li>
      <li><strong>Reporting only to management instead of planning for the team.</strong> Consequence: the record is polished to impress rather than accurate to guide. The team does not trust it and maintains a separate private plan.</li>
      <li><strong>Hiding blockers or missed deadlines.</strong> Consequence: blockers fester until they become crises. The team loses the habit of surfacing problems early, which is the main purpose of the review.</li>
      <li><strong>Listing every task in detail instead of summarizing.</strong> Consequence: the record is unreadable and the review takes too long. Details belong in the task or ticket system, not in the daily record.</li>
      <li><strong>Not updating the record at end of day.</strong> Consequence: the next day's review starts with outdated information. The team must reconstruct what happened, wasting time and introducing error.</li>
    </ul>
  </section>

  <section>
    <h2>Weak output vs Strong output</h2>

    <h3>Weak output</h3>
    <p>A long chat thread on Monday morning where each team member says what they did last week and what they plan to do this week. No written record, no priorities, no blocker tracking. Some people join late and miss the context. Others multitask during the call. By Tuesday, no one remembers what was decided. The team reverts to email-based coordination.</p>
    <p><strong>Why it fails:</strong> The review is ephemeral and unaccountable. There is no artifact to refer to, no shared agreement on what matters today, and no mechanism to track blockers. The time is spent on storytelling rather than planning. The team is no more aligned after the review than before it.</p>

    <h3>Strong output</h3>
    <pre><code>---
artifact: Daily Execution Review Record
date: 2026-06-12
reviewer: Maria Chen
status: confirmed
---

## Completed yesterday
- CTB-2026-044: Updated payment terms for C-10001 to ZB15. Confirmed by AR team.
- WP-101: Credit management setup complete. Test customer C-10001 blocked at 50k EUR.

## In progress
- WP-102: Incompletion procedure mapping — next step: assign procedure ZO2C-01 in VA01 — ETA 4 hours
- BEN-2026-089: Transport authorization resolution — next step: basis team confirmation — ETA 2 hours

## Blockers
- WP-102: Blocked by BEN-2026-089 (missing S_TRANSPRT). Escalation: BEN-2026-089 open. Expected: 2026-06-13.

## New arrivals
- INC-2026-512: Report ZREPORT timeout in company code 200. Decision: accept — displaces WP-103 for today due to month-end impact.
- REQ-2026-089: Update API contract documentation. Decision: defer — no consumer deadline, triaged to next sprint.

## Plan changes
- Vendor API spec v2.1 delayed by 2 days. WP-005 shifts to 2026-06-16. WP-006 moves up to 2026-06-13.

## Today's top priority
Resolve BEN-2026-089 so WP-102 can proceed and test execution stays on schedule.

## Today's plan
| Time | Task | Owner | Notes |
|------|------|-------|-------|
| 08:30 | Daily review | team | 10 min |
| 09:00 | Follow up BEN-2026-089 | Dmitri | Contact basis lead if no response by 10:00 |
| 10:00 | INC-2026-512 diagnosis | Maria | Check SM50 and ST22 for timeout pattern |
| 14:00 | WP-102 (if unblocked) | Dmitri | Assign incompletion procedure and test |
| 16:00 | End-of-day update | Maria | 2 min |

## End-of-day actuals
- Completed: —
- Deferred: —
- Blockers added: —
- Notes for tomorrow: —
</code></pre>
  </section>

  <section>
    <h2>Agent instructions</h2>

    <h3>AI Prompt Pattern</h3>
    <p><strong>Role:</strong> Daily execution reviewer for a project or support team.</p>
    <p><strong>Context:</strong> You have yesterday's review record, the current task queue, new arrivals, and blocker status. You need to produce a Daily Execution Review Record that the team can use to plan today's work.</p>
    <p><strong>Task:</strong> Summarize completed work, in-progress work, blockers, new arrivals, and plan changes. Define today's top priority and today's plan. Keep it to one page.</p>
    <p><strong>Output format:</strong> Structured Daily Execution Review Record per the template, followed by end-of-day actuals.</p>

    <ul>
      <li><strong>Never skip the blocker section.</strong> If there are no blockers, state "None." If there are blockers, include escalation status and expected resolution time.</li>
      <li><strong>Always define a single top priority.</strong> Not two, not three. One task that defines success for the day.</li>
      <li><strong>Keep the record to one page.</strong> Details belong in the task or ticket system. The review is a summary, not a dump.</li>
      <li><strong>Classify every new arrival.</strong> Accept, defer, or decline with a one-word rationale. Do not leave new items unclassified.</li>
      <li><strong>Plan must fit capacity.</strong> Include a buffer. If the plan exceeds capacity, remove the lowest-priority item.</li>
      <li><strong>Record end-of-day actuals.</strong> Update the record with what actually happened so it becomes the input for tomorrow's review.</li>
      <li><strong>Do not hide missed deadlines or incomplete work.</strong> State what was planned, what was completed, and what was deferred with a reason.</li>
      <li><strong>Do not report to management in the review record.</strong> The record is for the team. If management needs a separate report, produce it as a different artifact.</li>
      <li><strong>Link to Atlas diagnostics</strong> when blockers involve SAP technical issues. Reference the relevant diagnostic page for context.</li>
    </ul>
  </section>

  <section>
    <h2>Related skills</h2>
    <ul>
      <li><a href="/skill-hub/productivity-execution-control/priority-triage-working-skill/">Priority Triage Working Skill</a> — Use to rank new arrivals and decide what displaces existing work.</li>
      <li><a href="/skill-hub/productivity-execution-control/blocker-escalation-working-skill/">Blocker Escalation Working Skill</a> — Use when a blocker surfaced in the review needs formal escalation.</li>
      <li><a href="/skill-hub/productivity-execution-control/follow-up-tracking-working-skill/">Follow-Up Tracking Working Skill</a> — Use to track commitments made during the review.</li>
      <li><a href="/skill-hub/productivity-execution-control/task-clarification-working-skill/">Task Clarification Working Skill</a> — Use when a new arrival is vague and needs clarification before it enters the plan.</li>
    </ul>
  </section>

  <section>
    <h2>Related Atlas pages</h2>
    <ul>
      <li><a href="/atlas/automation/operational-memory-for-sap-ams/">Operational Memory for SAP AMS</a> — How daily execution records build operational knowledge.</li>
      <li><a href="/atlas/ai-operations/ai-ready-process-documentation/">AI-Ready Process Documentation</a> — Context for structuring daily records so AI agents can consume them.</li>
    </ul>
  </section>

  <section>
    <h2>Verification status and limitations</h2>
    <p>This skill is a public working interpretation of daily execution review practices. It is not official Scrum, SAFe, ITIL, or SAP methodology. It focuses on a practical daily habit for enterprise teams where alignment and blocker visibility matter more than ritual adherence.</p>
    <p>Known limitations: the skill is designed for teams with a shared task queue or ticket system. It may need adaptation for teams that work on long-cycle tasks with no daily granularity. It assumes the team is available for a 10-minute review or can consume a written record asynchronously. For teams with extreme time-zone dispersion, the review may need to be purely asynchronous with a longer feedback loop. The skill does not replace project management tools or sprint planning ceremonies; it complements them with a daily tactical layer.</p>
  </section>
</article>
