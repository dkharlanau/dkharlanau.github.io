---
topics: ["productivity-execution-control", "follow-up-tracking"]
layout: default
title: "Follow-Up Tracking Working Skill"
description: "Track a commitment from the original meeting to closure. Agree on the goal, owner and due date and check the evidence of completion."
permalink: /skill-hub/productivity-execution-control/follow-up-tracking-working-skill/
last_modified_at: 2026-06-12
status: reviewed
verified: true
evidence_urls: ["/scenarios/vendor-supplier-master-data-procurement-issues/"]
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/productivity-execution-control/">Productivity and Execution Control</a></li>
    <li aria-current="page">Follow-Up Tracking</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <p class="eyebrow">Skill Hub — Productivity and Execution Control</p>
  <h1>Follow-Up Tracking Working Skill</h1>
  <p class="lead">Capture and track every commitment made in meetings and messages so nothing is forgotten, every promise has an owner and a deadline, and accountability is visible to the whole team.</p>
  <p><strong>Example</strong> · Turn the <a href="{{ page.evidence_urls.first | escape }}">supplier case</a> into a follow-up with the purchasing data owner. Request confirmation against the affected organization and set a time to recheck the order.</p>

  <section>
    <h2>What this skill is for</h2>
    <p>Meetings and messages generate invisible commitments. Someone says "I will send the API spec by Wednesday" and no one writes it down. Wednesday passes, the spec is missing, and the project slips. This skill captures every commitment at the moment it is made, assigns an owner and a deadline, and tracks it until completion. The output is a Follow-Up Tracker: a living document that lists every open commitment with its source, owner, deadline, status, and any blockers. The tracker turns verbal promises into tracked obligations. It prevents the slow erosion of trust that happens when commitments are forgotten, and it gives the team a single source of truth for what is owed and by when.</p>
  </section>

  <section>
    <h2>When to use this skill</h2>
    <ul>
      <li>During or immediately after a meeting where decisions or promises were made.</li>
      <li>When a stakeholder sends a message with an implied or explicit commitment.</li>
      <li>When a project has multiple vendors or teams and handoffs depend on promised deliverables.</li>
      <li>When a team member is managing multiple threads and cannot remember every promise.</li>
      <li>When a commitment is approaching its deadline and the owner has not provided an update.</li>
      <li>When an AI agent is monitoring a project and needs to know what has been promised and what is overdue.</li>
    </ul>
  </section>

  <section>
    <h2>Real work situations</h2>

    <h3>Project kickoff: six promises, no tracker</h3>
    <p>A project kickoff meeting ends with six verbal commitments: the SAP basis team will provide system access by Tuesday, the vendor will deliver the API spec by Wednesday, the business analyst will confirm the account group mapping by Thursday, the test lead will prepare the test environment by Friday, the security team will approve the firewall rule by Monday, and the project manager will schedule the steering committee by Wednesday. No one writes them down. By Friday, three are missed. The project manager spends the next week chasing people and reconstructing what was promised. A Follow-Up Tracker would have captured all six at the meeting, assigned owners and deadlines, and sent a summary to all participants within 30 minutes of the meeting ending. Overdue items would be flagged automatically.</p>

    <h3>AMS support: recurring "I will check and get back to you"</h3>
    <p>A support analyst tells a business user: "I will check the background job log and get back to you." The business user waits. Two days later, they send a follow-up email. The analyst is on a different shift and does not remember the conversation. The business user escalates to the service manager. A Follow-Up Tracker would have captured the commitment at the moment it was made, with a deadline of 24 hours. If the analyst had not updated it, the tracker would have flagged the overdue item and the service manager could have intervened before the business user had to ask.</p>

    <h3>Integration project: cross-team handoff with no accountability</h3>
    <p>A middleware team promises to deliver a test message by Thursday so the SAP team can validate the mapping on Friday. The message is not delivered. The SAP team waits idle on Friday. On Monday, the middleware team says they were waiting for a certificate from the security team. The SAP team asks why they were not told. The middleware team says they mentioned it in a chat thread. No one can find the thread. A Follow-Up Tracker would have captured the original commitment, the dependency on the security team, and the expected delivery date. When the certificate was delayed, the tracker would have been updated, and the SAP team would have known to reallocate their Friday capacity.</p>
  </section>

  <section>
    <h2>Inputs required</h2>
    <ul>
      <li>Meeting notes, chat transcripts, or email threads where commitments were made.</li>
      <li>Names of participants and their roles, to identify who has the authority to fulfill each commitment.</li>
      <li>Project or task context that defines why the commitment matters and what depends on it.</li>
      <li>Any existing tracker or task list where commitments are already recorded (to avoid duplication).</li>
      <li>Deadline constraints from the project plan or sprint schedule.</li>
      <li>Escalation contacts for when commitments are missed.</li>
      <li>Historical data on which owners or teams have a pattern of missed commitments (optional).</li>
    </ul>
  </section>

  <section>
    <h2>Questions to ask</h2>
    <ul>
      <li>What was the exact promise? What artifact or action is expected?</li>
      <li>Who is the single owner responsible for delivering the promise?</li>
      <li>By what date and time must the promise be fulfilled?</li>
      <li>What depends on this promise, and what is the consequence of a missed deadline?</li>
      <li>Is there a dependency that the owner needs to fulfill the promise?</li>
      <li>How will the owner communicate completion: email, ticket update, document upload, or meeting?</li>
      <li>Who should be notified if the promise is at risk of being missed?</li>
      <li>Has this owner made and missed similar promises before?</li>
    </ul>
  </section>

  <section>
    <h2>Working method</h2>
    <ol>
      <li><strong>Capture commitments in real time.</strong> During a meeting or immediately after reading a message, write down every commitment. Do not trust memory. If a commitment is vague, ask for clarification before recording it.</li>
      <li><strong>Convert vague promises into specific commitments.</strong> "I will look into it" becomes "I will check the background job log and report the status by 2026-06-14 17:00." If the owner cannot be specific, record the ambiguity and flag it for clarification.</li>
      <li><strong>Assign one owner per commitment.</strong> If multiple people are involved, name the single person who is accountable for the outcome. If ownership is shared, split the commitment into separate items.</li>
      <li><strong>Set a deadline.</strong> Every commitment must have a date and, where relevant, a time. If the owner does not propose a deadline, propose one and confirm it. Deadlines are not suggestions; they are part of the commitment.</li>
      <li><strong>Record the source.</strong> Note the meeting name, date, message thread, or ticket where the commitment was made. This provides context and evidence if the commitment is disputed.</li>
      <li><strong>Record dependencies.</strong> If the owner needs something from someone else to fulfill the commitment, record that dependency and its owner. This prevents surprises.</li>
      <li><strong>Publish the tracker.</strong> Share the tracker with all participants within 30 minutes of the meeting or message exchange. This creates a shared record and gives the owner a chance to correct any misinterpretation.</li>
      <li><strong>Review the tracker daily.</strong> Check for overdue items, approaching deadlines, and items at risk. Use the daily execution review to surface follow-up status.</li>
      <li><strong>Follow up before the deadline.</strong> If a commitment is due tomorrow and no update has been received, send a polite reminder with the tracker entry. Do not wait until the deadline has passed.</li>
      <li><strong>Record completion or closure.</strong> When a commitment is fulfilled, mark it complete and record the completion date. If a commitment is no longer needed, mark it cancelled with a reason. If a commitment is missed, mark it overdue and initiate escalation.</li>
      <li><strong>Archive closed commitments.</strong> Move completed and cancelled items to an archive section or separate document. Keep the active tracker clean and current.</li>
    </ol>
  </section>

  <section>
    <h2>Decision rules</h2>
    <ul>
      <li>If a commitment has no owner, it is not a commitment. It is a wish. Record it as "unowned" and escalate for assignment.</li>
      <li>If a commitment has no deadline, it is not a commitment. It is an intention. Propose a deadline and confirm it.</li>
      <li>If a commitment is vague, it is not a commitment. It is a placeholder. Ask for specificity before recording it as a tracked item.</li>
      <li>If a commitment depends on another commitment, the dependent deadline must be later than the dependency deadline plus a buffer.</li>
      <li>If an owner misses a deadline without communication, mark the item overdue and send one reminder. If no response within 24 hours, escalate.</li>
      <li>If a commitment is completed but the quality is insufficient, mark it complete but create a new follow-up for the correction.</li>
      <li>If a commitment is made in a meeting with more than six people, send the tracker to all participants, not just the owner. Accountability is public.</li>
    </ul>
  </section>

  <section>
    <h2>Deliverables</h2>
    <ul>
      <li><strong>Follow-Up Tracker</strong> — Living document with every open commitment, its owner, deadline, source, dependency, status, and any blockers. See template below.</li>
      <li><strong>Meeting Summary with Follow-Ups</strong> — One-page summary of the meeting with a tracker attached, sent to all participants within 30 minutes.</li>
      <li><strong>Overdue Report</strong> — Periodic list of overdue commitments with owners, ages, and escalation status.</li>
    </ul>
  </section>

  <section>
    <h2>Templates</h2>

    <h3>Follow-Up Tracker (compact)</h3>
    <pre><code>---
artifact: Follow-Up Tracker
project / team: &lt;name&gt;
updated: YYYY-MM-DD HH:MM
status: active
---

## Open commitments
| ID | Commitment | Owner | Deadline | Source | Dependency | Status | Notes |
|----|------------|-------|----------|--------|------------|--------|-------|
| FU-001 | &lt;Specific action or artifact&gt; | &lt;name&gt; | YYYY-MM-DD | &lt;meeting / message&gt; | &lt;dependency or none&gt; | open | &lt;notes&gt; |
| FU-002 | &lt;Specific action or artifact&gt; | &lt;name&gt; | YYYY-MM-DD | &lt;meeting / message&gt; | &lt;dependency or none&gt; | at risk | &lt;notes&gt; |
| FU-003 | &lt;Specific action or artifact&gt; | &lt;name&gt; | YYYY-MM-DD | &lt;meeting / message&gt; | &lt;dependency or none&gt; | overdue | &lt;notes&gt; |

## Completed this period
| ID | Commitment | Owner | Completed | Notes |
|----|------------|-------|-----------|-------|
| FU-004 | &lt;Specific action or artifact&gt; | &lt;name&gt; | YYYY-MM-DD | &lt;notes&gt; |

## Cancelled
| ID | Commitment | Owner | Cancelled | Reason |
|----|------------|-------|-----------|--------|
| FU-005 | &lt;Specific action or artifact&gt; | &lt;name&gt; | YYYY-MM-DD | &lt;reason&gt; |
</code></pre>

    <h3>Meeting Summary with Follow-Ups (compact)</h3>
    <pre><code>---
artifact: Meeting Summary with Follow-Ups
meeting: &lt;name&gt;
date: YYYY-MM-DD
participants: &lt;list&gt;
---

## Decisions
- &lt;Decision 1&gt;
- &lt;Decision 2&gt;

## Follow-ups
| ID | Commitment | Owner | Deadline | Status |
|----|------------|-------|----------|--------|
| FU-006 | &lt;action&gt; | &lt;name&gt; | YYYY-MM-DD | open |
| FU-007 | &lt;action&gt; | &lt;name&gt; | YYYY-MM-DD | open |

## Next meeting
- Date: YYYY-MM-DD
- Purpose: &lt;reason&gt;
</code></pre>
  </section>

  <section>
    <h2>Quality checklist</h2>
    <ul>
      <li>Every open commitment has a specific, verifiable action or artifact.</li>
      <li>Every open commitment has a single named owner.</li>
      <li>Every open commitment has a deadline with a date and, where relevant, a time.</li>
      <li>The source of every commitment is recorded (meeting, message, or ticket).</li>
      <li>Dependencies are recorded and their deadlines are earlier than the dependent commitment.</li>
      <li>The tracker is updated within 30 minutes of the meeting or message exchange.</li>
      <li>Overdue items are flagged and have an escalation action.</li>
      <li>At-risk items are flagged before the deadline, not after.</li>
      <li>Completed items are archived with a completion date.</li>
      <li>The tracker is shared with all relevant stakeholders, not just the owners.</li>
    </ul>
  </section>

  <section>
    <h2>Common mistakes</h2>
    <ul>
      <li><strong>Trusting memory instead of writing commitments down.</strong> Consequence: commitments are forgotten within hours. The team learns that verbal promises are unreliable and stops making them, replacing trust with bureaucracy.</li>
      <li><strong>Recording vague promises as concrete commitments.</strong> Consequence: the tracker shows "look into API issue" with no definition of what "look into" means. The owner does something minimal and marks it complete. The requester is dissatisfied but cannot say why.</li>
      <li><strong>Assigning commitments to groups instead of individuals.</strong> Consequence: no one takes ownership. The commitment sits open until someone volunteers or it becomes critical.</li>
      <li><strong>Waiting until the deadline to follow up.</strong> Consequence: the owner has no warning and misses the deadline. The dependent work is delayed. The tracker becomes a record of failures rather than a prevention tool.</li>
      <li><strong>Not sharing the tracker with participants.</strong> Consequence: the owner does not know they are tracked, the requester does not know the status, and the tracker is a private fiction that does not reflect reality.</li>
    </ul>
  </section>

  <section>
    <h2>Weak output vs Strong output</h2>

    <h3>Weak output</h3>
    <p>A meeting ends with a verbal agreement that "everyone will do their part." No written record. Two days later, the project manager asks for status updates in a chat. Three people respond. Two do not. One person says they did not know they were supposed to do anything. The project manager sends a new message summarizing what they remember. It is incomplete and inaccurate. The cycle repeats at the next meeting.</p>
    <p><strong>Why it fails:</strong> There is no single source of truth for commitments. Each person maintains their own memory, which diverges within hours. Accountability is impossible because there is no evidence of what was promised. The team spends more time reconstructing the past than executing the future.</p>

    <h3>Strong output</h3>
    <pre><code>---
artifact: Follow-Up Tracker
project / team: S/4HANA O2C Phase 1
updated: 2026-06-12 09:30
status: active
---

## Open commitments
| ID | Commitment | Owner | Deadline | Source | Dependency | Status | Notes |
|----|------------|-------|----------|--------|------------|--------|-------|
| FU-012 | Deliver API spec v2.1 for /shipment/create | Vendor account manager | 2026-06-14 | Kickoff meeting 2026-06-09 | Security certificate approval | at risk | Certificate still pending. Vendor says they will deliver draft without it. |
| FU-013 | Confirm account group mapping for 50 customers | Business analyst Anna | 2026-06-13 | Process review 2026-06-11 | None | open | Anna confirmed she has the list. No blockers. |
| FU-014 | Provide system access for test client 300 | Basis team lead | 2026-06-12 | Kickoff meeting 2026-06-09 | None | overdue | No response to reminder sent 2026-06-11. Escalating to project manager. |
| FU-015 | Prepare test environment with test data | Test lead Sarah | 2026-06-16 | Kickoff meeting 2026-06-09 | FU-014 (system access) | open | Waiting for FU-014. If delayed, will use client 200 fallback. |
| FU-016 | Schedule steering committee for go/no-go | Project manager | 2026-06-15 | Kickoff meeting 2026-06-09 | None | open | Proposed date 2026-06-18. Awaiting confirmation from steering members. |

## Completed this period
| ID | Commitment | Owner | Completed | Notes |
|----|------------|-------|-----------|-------|
| FU-010 | Approve firewall rule for WMS interface | Security team | 2026-06-11 | Rule active. Tested from DEV. |
| FU-011 | Deliver vendor onboarding checklist | Vendor account manager | 2026-06-10 | Checklist received and reviewed. |

## Cancelled
| ID | Commitment | Owner | Cancelled | Reason |
|----|------------|-------|-----------|--------|
| — | — | — | — | — |
</code></pre>
  </section>

  <section>
    <h2>Agent instructions</h2>

    <h3>AI Prompt Pattern</h3>
    <p><strong>Role:</strong> Follow-up tracker for project and operational meetings.</p>
    <p><strong>Context:</strong> You have meeting notes, chat transcripts, or email threads containing commitments. You need to produce a Follow-Up Tracker that captures every commitment with an owner, deadline, and source.</p>
    <p><strong>Task:</strong> Extract commitments, convert vague promises into specific actions, assign owners, set deadlines, record dependencies, and produce a tracker in the compact format. Send a meeting summary with follow-ups to all participants.</p>
    <p><strong>Output format:</strong> Structured Follow-Up Tracker per the template, followed by a Meeting Summary with Follow-Ups.</p>

    <ul>
      <li><strong>Never trust memory.</strong> Capture commitments in real time from the meeting notes or transcript. If a commitment is not in the notes, ask for clarification.</li>
      <li><strong>Always convert vague promises into specific commitments.</strong> "I will look into it" is not trackable. "I will check the job log and report status by Thursday" is.</li>
      <li><strong>Every commitment must have one owner.</strong> If multiple people are involved, split the commitment or name the accountable person.</li>
      <li><strong>Every commitment must have a deadline.</strong> If none is given, propose one and confirm it.</li>
      <li><strong>Record the source of every commitment.</strong> Meeting name, date, message thread, or ticket number.</li>
      <li><strong>Record dependencies explicitly.</strong> If a commitment depends on another, link them in the tracker.</li>
      <li><strong>Send the tracker to all participants within 30 minutes.</strong> This creates a shared record and allows correction.</li>
      <li><strong>Flag overdue and at-risk items before the deadline.</strong> Do not wait for failure to report risk.</li>
      <li><strong>Do not invent commitments.</strong> Only record what was explicitly promised. If something is implied but not stated, flag it as "tentative."</li>
      <li><strong>Link to Atlas diagnostics</strong> when follow-ups involve SAP technical commitments. Reference the relevant diagnostic page for context.</li>
    </ul>
  </section>

  <section>
    <h2>Related skills</h2>
    <ul>
      <li><a href="/skill-hub/productivity-execution-control/daily-execution-review-working-skill/">Daily Execution Review Working Skill</a> — Use to review follow-up status during the daily review.</li>
      <li><a href="/skill-hub/productivity-execution-control/blocker-escalation-working-skill/">Blocker Escalation Working Skill</a> — Use when a follow-up is overdue and the owner is not responding.</li>
      <li><a href="/skill-hub/productivity-execution-control/priority-triage-working-skill/">Priority Triage Working Skill</a> — Use when new follow-ups compete with existing work for capacity.</li>
      <li><a href="/skill-hub/productivity-execution-control/task-clarification-working-skill/">Task Clarification Working Skill</a> — Use when a follow-up commitment is vague and needs to be clarified before tracking.</li>
    </ul>
  </section>

  <section>
    <h2>Related Atlas pages</h2>
    <ul>
      <li><a href="/atlas/automation/operational-memory-for-sap-ams/">Operational Memory for SAP AMS</a> — How follow-up tracking builds institutional memory.</li>
      <li><a href="/atlas/ai-operations/ai-ready-process-documentation/">AI-Ready Process Documentation</a> — Context for structuring follow-up records so AI agents can consume them.</li>
    </ul>
  </section>

  <section>
    <h2>Verification status and limitations</h2>
    <p>This skill is a public working interpretation of follow-up tracking practices. It is not official ITIL, PMP, or SAP methodology. It focuses on practical tracking for enterprise teams where commitments are made in meetings and messages and are frequently forgotten without a structured record.</p>
    <p>Known limitations: the skill assumes that commitments are made in a context that can be captured (meetings, messages, tickets). It does not cover informal hallway conversations that are not documented. It assumes the tracker is maintained by someone with authority to follow up and escalate. For very large projects with hundreds of commitments, the tracker may need to be managed in a tool rather than a document. The skill does not replace formal project management tools or contract management systems; it complements them with a lightweight tracking layer.</p>
  </section>
</article>
