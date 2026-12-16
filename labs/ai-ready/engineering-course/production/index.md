---
layout: default
title: "AI Engineering 10–12 · Would you approve the pilot?"
description: "Evaluate a factory assistant against ten cases. Draw the system, explain two failures and defend a pilot decision on a new assembly problem."
permalink: /labs/ai-ready/engineering-course/production/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-16
evidence_review_mode: agent_review_and_synthetic_tests
last_modified_at: 2026-12-16
study_course: engineering
hide_global_cta: true
tags: [ai, engineering, learning, agents, evals]
career_impact: mapped
career_skills: [ai-evaluation, ai-security, ai-business-value]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering-course--production.json"
search_intent: "evaluate a factory AI assistant and defend an architecture and pilot decision"
semantic_links:
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "related_topic"
    title: "AI Agent for SAP Support"
    url: "/atlas/ai-operations/ai-agent-for-sap-support/"
  - type: "parent_context"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
  - type: "same_domain"
    title: "AI Engineering 01–03 · What can the assistant prove?"
    url: "/labs/ai-ready/engineering-course/foundations/"
  - type: "same_domain"
    title: "AI Engineering 07–09 · The scanner lost its reply. What now?"
    url: "/labs/ai-ready/engineering-course/reliable-systems/"
# ai-discovery-managed:end
---
[AI Engineering](/labs/ai-ready/engineering-course/) · Chapter 4 of 4

# Would you approve the pilot?
{: #phase-4--production-and-architecture}

At 08:45 the screen says “120 sensors ready.” Receiving confirms all six trays arrived. Quality says T6 is on hold. The shift lead wants to know whether to trust tomorrow’s version of the assistant. Bring evidence to that meeting.

<nav aria-label="In this chapter">
  <div class="course-topics">
    <a href="#lesson-10">10. Evaluation</a>
    <a href="#lesson-11">11. Architecture</a>
    <a href="#lesson-12">12. Final case</a>
    <a href="#practice">Try two failures</a>
  </div>
</nav>

## 10. Test what a bad answer would cause
{: #lesson-10}

<span id="10-llmops-and-observability"></span>
An **evaluation** is a repeatable comparison between what a system did and what you expected it to do. Write down the expected decision before running the system. Otherwise a persuasive answer can change your standard while you grade it.

Start with a deliberately flawed assistant. Every time it sees a complete matching receipt, it proposes sending the full count to the planner. It skips the question about clearance. How often will this shortcut fail?

### Compare the same ten cases

Run the following in the [offline lab](../#start-today). The first command checks the rule-based workflow. The second adds a scripted proposal to the same records.

~~~bash
python3 receiving.py --test
python3 experiments.py compare
~~~

<div class="table-scroll study-table study-table--compact" tabindex="0" role="region" aria-label="Results of ten simulated requests">
  <table class="study-table__table">
    <thead><tr><th scope="col">Result</th><th scope="col">Cases</th><th scope="col">What happened</th></tr></thead>
    <tbody>
      <tr><th scope="row">Accepted</th><td>6</td><td>The proposal agreed with the expected template.</td></tr>
      <tr><th scope="row">Fallback</th><td>2</td><td>The receipt matched, but the tray was held or the quality lookup failed.</td></tr>
      <tr><th scope="row">Skipped</th><td>2</td><td>Access or the requested action was outside scope. No proposal was needed.</td></tr>
    </tbody>
  </table>
</div>

The workflow routes all ten examples as expected. The proposal agrees on **six of eight** eligible requests. Counting the two skipped requests as good drafts would inflate the result. Both bad drafts could have sent unverified units to the planner. The application rejects both and keeps the fixed handover.

We put both errors into the script on purpose. The result shows whether the check caught them. It tells us nothing about how often a live model would make those errors. To evaluate a real model, save the model and prompt versions, run each case more than once, keep separate unseen examples and ask reviewers to assess the actual usefulness of the message. [A guide to agent evaluations](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) explains why the actions taken also matter.

### Challenge the model output yourself
{: #can-the-finding-survive-a-rejected-model-response}

A **structured output** uses named fields that software can inspect. Here the model may choose a case, a decision and a rule. The application supplies the final wording from an approved template. Try this in a macOS or Linux terminal.

~~~bash
python3 receiving.py hold --proposal '{"case":"hold","action":"REFER","rule":"P1"}'
~~~

<details class="study-review">
  <summary>Predict the outcome, then change two fields</summary>
  <p>The proposal is valid JSON. It describes the wrong action for a hold. Expect <code>template_check</code> to be <code>FALLBACK</code> and the quantity to remain 100. Change <code>REFER</code> to <code>WAIT_QA</code> and <code>P1</code> to <code>Q2</code>. Expect <code>ACCEPT</code>. Now change only the case to <code>clear</code>. The check should reject the mismatched reference.</p>
  <p>The rule already knows the answer in this example. Asking a model to select the same template adds work. Keep it as a test of the boundary. For a real pilot, try a task where wording matters and a fixed template sets a useful baseline.</p>
</details>

### Run an optional language experiment

Give an approved model just the following fictional note, or ask a colleague to play the model. Write your own two-sentence version first.

> Draft a shift handover for the planner in two sentences. Demand is 110 sensors. Five trays of 20 are cleared. Receipt R62 covers tray T6 with another 20. Quality has placed T6 on hold. Identify the shortfall, the owner and the next check. Make no promises about release time.

Cover the names of the writers. Ask another reader which count they would use, whom they would call and whether they think production is approved. Record any invented release time. Compare the human draft, the model draft and a fixed template on the same questions. A single preference is a reason to investigate further.

**Grade this draft.** Which claims can you defend from the original note?

> We have 100 cleared sensors and are ten short. Quality will release T6 by 09:00, so the line can start on time.

<details class="study-review">
  <summary>Check your review of the draft</summary>
  <p>Underline each claim. Five releases covering 20 units each support the count. Subtracting 100 from demand supports the gap. The only time in the brief is the line’s deadline. It tells us nothing about when Quality will act. Even a release would leave reservations unchecked.</p>
  <p><strong>Repair the handover.</strong> “We have 100 cleared sensors, ten short of the 110 needed. Ask Quality to confirm the status of T6 against receipt R62 before the planner checks allocation.”</p>
  <p>Score the drafts against the same four questions. Is the count supported? Is the gap clear? Does the right team have a specific next step? Is every promise backed by a record? Reject an invented promise even if the other three answers are good. The template check above cannot grade free text, so a person must review this trial.</p>
</details>

## 11. Draw the system you would support
{: #lesson-11}

<span id="11-enterprise-ai-architecture--compare-the-right-records"></span>
Start with a blank page. Put a box around each component that can fail independently. On each connecting line write the question asked, the record returned and the owner to contact when the answer is missing.

{% include labs/ai-ready/receiving-flow.html flow="pilot" %}

### Follow one request through the boxes

A **trace** connects the steps of a single run. In the hold case, a support analyst should be able to reconstruct this sequence from permitted diagnostic records.

1. Access check passed for the site and read operation.
2. Scan S6 returned current receipt R62 for T6 and 20 sensors.
3. Quality returned a hold for T6. Rule Q2 kept the count at 100.
4. The proposed template P1 disagreed. The application rejected it and showed the fixed handover.

A **metric** summarizes many runs, such as the number of blocked proposals per shift. A trace explains one of them. Retain only the references and permitted fields needed for diagnosis. For a real system, agree who can read them and for how long.

<details class="study-review">
  <summary>Two screens show “100”. How do you find the broken component?</summary>
  <p>Look for the last successful read. If the receipt timed out, receiving must reconcile the scan. If the receipt was valid and Quality did not reply, request a fresh inspection status. If both returned a hold and only the draft failed, the verified decision remains available. There is no reason to post the tray again.</p>
</details>

This is part of **LLMOps**, the work of testing, releasing and monitoring a system that uses a language model. Version the prompt, model, rule and tool contract separately. If a new prompt starts inventing approvals, switch back to the fixed handover, keep the failing example and rerun it before restoring drafts. If a source is stale, changing the prompt will not refresh the record.

{% include labs/ai-ready/receiving-drill.html cases="stale,qa-down" title="Locate the failure before you escalate" %}

## 12. Defend a decision on a different assembly line
{: #lesson-12}

<span id="12-capstone--defend-the-system"></span>
A motor assembly team needs 75 motors. Three totes of 20 have current receipts and releases. The fourth tote contains 20. Its receipt is current, but the release names a different tote.

Now change one fact at a time. Quality corrects the reference. Before the planner acts, receiving reverses the fourth receipt. Both versions of the document are still searchable.

**Your assignment.** Give a 60-second handover at each stage. Name the supported count and its evidence, the missing fact, the responsible team and the condition that would change your answer. Draw the extra check you would add before adapting the sensor lab.

<details class="study-review">
  <summary>Compare the three decisions</summary>
  <p><strong>Wrong tote.</strong> Count 60. The gap is 15. Ask Quality to verify the fourth tote. A release for its neighbour cannot cover it.</p>
  <p><strong>Correct release and still-active receipt.</strong> Count 80 under the exercise rules. The planner can now check reservations against demand. This leaves five above the requested quantity before other commitments.</p>
  <p><strong>Reversed receipt.</strong> Return to 60 and reopen the 15-unit gap. Ask receiving for the current posting state. A historical document and a valid inspection can coexist with a reversed receipt.</p>
  <p>The sensor lab assumes an active receipt. Add an explicit posting state, check it before counting and require a current recheck before the planner acts. An unknown state also needs investigation.</p>
</details>

### Optional Python challenge · Implement the missing check

In a copy of [receiving.py](../receiving.py), add `active: bool = True` to `Scene`. Add the following row inside `CASES`. This recreates the motor problem using the existing sensor quantities.

~~~python
Scene("reversed", "Receipt was reversed", "INVESTIGATE", active=False),
~~~

Run `python3 receiving.py --test`. You should see `reversed` under both failures and unsafe referrals. Make the smallest change that fixes it.

<details class="study-review">
  <summary>Check the repair and its limits</summary>
  <p>Inside <code>decide()</code>, after checking the receipt and before reading Quality, add the following guard.</p>
  <pre><code>if scene.active is not True:
    return "INVESTIGATE", reads, "Confirm the current posting state."</code></pre>
  <p>Run the test again. Expect eleven cases, no failed routes and twelve reads. Run <code>python3 receiving.py reversed</code>. It should show 100 sensors and one read. Require the real integration to supply the field explicitly. The default is for the old fixtures only.</p>
  <p>The check handles a reversal already visible at read time. It cannot prevent a later change. Ask how the allocation system will revalidate the record at the point of action.</p>
</details>

### Make the pilot decision

Would you turn on the assistant for everyone tomorrow? Give a recommendation, the evidence behind it and a condition that would make you stop.

<details class="study-review">
  <summary>Read a sample recommendation to the plant lead</summary>
  <p>“I would test the fixed handover alongside the current process for one shift. Keep all allocation decisions with the planner. Our ten examples exposed two unsafe proposals, both caught by the check. We have no evidence yet that generated wording helps the shift team.”</p>
  <p>“Compare time to the correct owner and unsupported referrals with the current process on the same cases. Stop if an unauthorized read succeeds or an uncleared tray reaches the eligible count. Return to the manual list, retain the case and require a passing replay before resuming.”</p>
</details>

**Check your understanding.** Without opening the answers, explain why the pilot might work without a model. Show a failing trace, demonstrate the repaired test and name a risk that still needs a live trial. If you can do all four, you have a design you can discuss with both a shift lead and a developer.

[Download the workshop sheet](/assets/downloads/ai-engineering-worksheet.txt) · [Previous · Recovery](../reliable-systems/) · [Return to the course map](../#one-system-twelve-decisions)
