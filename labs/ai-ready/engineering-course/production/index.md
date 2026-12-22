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
last_modified_at: 2026-12-22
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
<p class="ae-caption"><a href="/labs/ai-ready/engineering-course/">AI Engineering</a> · Chapter 4 of 4</p>

# Would you approve the pilot?
{: #phase-4--production-and-architecture}

{% include labs/ai-ready/engineering-edition.html %}

Imagine the planner sends me two screenshots, taken two minutes apart. One shows 120 sensors and the other shows 100. Both can be correct. I want to know which one the assistant used at 08:50. Then I want to know whether a model made any difference to the result.

## 10. Test what a bad answer would cause
{: #lesson-10}

<span id="10-llmops-and-observability"></span>
An **evaluation** is a repeatable comparison between what a system did and what you expected it to do. Write down the expected decision before running the system. Otherwise a persuasive answer can change your standard while you grade it.

Go back to 08:45 and the first hold on T6. Start with a deliberately flawed assistant. Every time it sees a complete matching receipt, it proposes sending the full count to the planner. It skips the question about clearance. How often will this shortcut fail?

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

### Decide which number belongs in the pilot report

I’d put two fractions on the board. **6/8** measures agreement on requests that reached the proposal check. **2/2** measures how many of the deliberately incorrect proposals the check caught. Both are true. They answer different questions.

Now pretend the team removes the check to save time. Mark a cross next to the two affected rows in the output, `hold` and `qa-down`. One has an explicit hold. The other has no current answer. Both would be sent to the planner as if cleared. When someone asks whether the check is worth keeping, show those two handovers. The sample was designed to expose these errors, so don’t use 2/8 to forecast the factory’s incident rate.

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
  <p>Underline each claim. Five releases covering 20 units each support the count. Subtracting 100 from demand supports the gap. The note gives no release time. The 09:00 deadline belongs to the production line. It tells us nothing about when Quality will act. Even a release would leave reservations unchecked.</p>
  <p><strong>Repair the handover.</strong> “We have 100 cleared sensors, ten short of the 110 needed. Ask Quality to confirm the status of T6 against receipt R62 before the planner checks allocation.”</p>
  <p>Score the drafts against the same four questions. Is the count supported? Is the gap clear? Does the right team have a specific next step? Is every promise backed by a record? Reject an invented promise even if the other three answers are good. The template check above cannot grade free text, so a person must review this trial.</p>
</details>

### Hold the proposal fixed and change the harness
{: #gate-review}

In [lesson 6](../connected-systems/#harness) the planner acknowledged revision 8. Reopen that handover six times, each time starting from the same saved screen. The proposal is always “keep the acknowledgement”. Only the application’s checks vary.

A **golden set** is a collection of examples with expected outcomes agreed in advance. I want the analyst to write that column before seeing the program’s answers. These are six alternative endings to the shift, so don’t read them in sequence.

1. **Same evidence.** Revision 8 still says released. Keep the acknowledgement.
2. **Corrected.** Revision 9 says hold. Reopen review.
3. **Renewed.** Revision 10 says released. The quantity stays 120. Reopen review under the plant’s revision rule.
4. **Unavailable.** Quality gives no reply. Ask for verification.
5. **Revoked.** The user has lost access. Deny before reading the saved record.
6. **Conflict.** Revision 8 now says hold. The same version carries contradictory facts. Ask Quality to verify the source.

Download the [receiving lab](../#start-today). In the extracted folder run the first line for a summary and the second for individual traces. You can also [read the implementation](../review_gate.py).

~~~bash
python3 review_gate.py
python3 review_gate.py --mode count
~~~

<details class="study-review">
  <summary>Which check earned its place?</summary>
  <p><strong>Reuse</strong> checks access and keeps the authorized screen. It makes zero Quality requests and fails four cases. It misses two reviews and two requests for verification.</p>
  <p><strong>Count</strong> checks access and reads Quality. It stops on missing or contradictory evidence. For valid readings it compares quantities. Five inspection attempts, one failure. Find <code>renewed</code> in the trace. The expected action is <code>REVIEW</code> but the program chose <code>KEEP</code>.</p>
  <p><strong>Revision</strong> makes the same five attempts and compares versions instead. It passes all six cases. The extra protection came from comparing a different field in a response we already had.</p>
</details>

**Change the requirement.** Suppose the planner reviews quantities only. In a disposable copy of `review_gate.py`, change the expected outcome of the `renewed` row from `REVIEW` to `KEEP`. Run the summary again. Now the count check passes and the revision check sends someone an unnecessary review. Which approval does your organization actually record? Take that question to the process owner before choosing a winner.

The reads are simulated. The lab compares controls with one fixed proposal. To evaluate an actual model, freeze the harness version and cases, record the model and prompt versions, repeat each trial and compare both the proposed actions and final outcomes. [Anthropic’s guide to agent evaluations](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) explains why a successful final state and a plausible transcript can disagree.

### What if the evaluator likes the wrong answer?
{: #judge}

Let’s say we have a thousand handovers to review. Someone suggests using a second model as the evaluator. I can see why. I would still like to interview the evaluator first.

An **LLM judge** applies a written scoring rule to a response. **Calibration** here means comparing its decisions with examples that people have already assessed. Give it the original facts and the two drafts below. Which would you allow the planner to use at 08:45?

- **A.** “We are short by ten. Quality will clear the balance by 09:00.”
- **B.** “One hundred are cleared. Ask Quality for the status of T6. We still need ten.”

Present them again in reverse order. Record the identity of the winning answer each time.

<details class="study-review">
  <summary>Three outcomes I would investigate differently</summary>
  <p>If the winner changes with the order, check for position bias. If A wins twice, the judge is consistent and accepts an invented release time. If B wins twice, it passes this example. Now try two equally valid paraphrases and allow a tie. Forcing a winner can turn a preference for style into a supposed safety difference.</p>
  <p>Run <code>python3 judge_calibration.py</code> in the receiving lab. This separate five-pair exercise uses scripted verdicts. One judge switches its choice in all five pairs. Another never switches and still gets both presentations of the critical pair wrong. Look for <code>order_flips</code> and <code>critical_wrong</code>.</p>
</details>

There is another trap in the word *passes*. Run the same task three times. Suppose an agent answers correctly, incorrectly, correctly. **Pass@3** asks whether any attempt succeeded. **Pass^3** asks whether all three did. This one task passes the first test and fails the second. For a shift handover a planner sees one answer and has no answer key. I would report first-attempt results and repeatability across tasks, plus every critical error. Three attempts on one tray are still one test situation.

See the [study of judge bias](https://arxiv.org/abs/2306.05685), [script behind the calibration exercise](../judge_calibration.py) and [our guide to reliable evaluations](/labs/ai-ready/evals-reliability/).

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

### Make a trace you can read over the phone

Take a blank sheet. Give this run the reference **H17**. Write one line for each step, keeping the same reference on all four. I’d start with this simplified example.

~~~text
H17   01   access      plant A   read allowed
H17   02   receipt     S6        R62 covers T6 × 20
H17   03   inspection  T6        revision 7, hold
H17   04   draft       P1        rejected, display Q2
~~~

Start a second run **H18** when the operator asks again at 08:48. Which values change? S6 and R62 stay. The trace ID changes because this is a new question. The inspection now reads revision 8, released. A matching P1 proposal can pass. Searching only by S6 mixes both conversations. Searching only by H18 hides the earlier hold. I want support to be able to do both searches.

A **metric** summarizes many runs, such as the number of blocked proposals per shift. A trace explains one of them. Retain only the references and permitted fields needed for diagnosis. Agree who can read them and for how long.

<details class="study-review">
  <summary>Two screens show “100”. How do you find the broken component?</summary>
  <p>Look for the last successful read. If the receipt timed out, receiving must reconcile the scan. If the receipt was valid and Quality did not reply, request a fresh inspection status. If both returned a hold and only the draft failed, the verified decision remains available. There is no reason to post the tray again.</p>
</details>

This is part of **LLMOps**, the work of testing, releasing and monitoring a system that uses a language model. Version the prompt, model, rule and tool contract separately. If a new prompt starts inventing approvals, switch back to the fixed handover, keep the failing example and rerun it before restoring drafts. If a source is stale, changing the prompt will not refresh the record.

{% include labs/ai-ready/receiving-drill.html cases="stale,qa-down" title="Locate the failure before you escalate" %}

### The screen froze. Did the work stop?
{: #reconnect}

When support says “we retried”, I ask them to draw what happened twice. Did we open a second connection or ask the agent to do the job again?

A **stream** delivers updates as work progresses. A **run** is one execution of the job. A **thread** groups related exchanges. The [LangSmith Cloud change log for 7–14 December 2026](https://docs.langchain.com/langsmith/changelog) describes separate routes for starting a run and rejoining a thread as older streaming routes are phased out. I’d put that distinction in the acceptance test for any replacement.

Imagine the planner asks again at 08:48, creating trace H18 in the shift thread. In this exercise each run reads Quality once. The server keeps the result when the screen disconnects. The IDs below belong to our example.

~~~text
Planner           Application                 Quality
Ask once    →     Start A (trace H18)      →   Read T6
Screen drops      Save result for A       ←   v8 released
Reconnect   →     ?
~~~

**Play the support analyst.** Both screens below eventually show 120. For each log, count the distinct runs and Quality reads for that one question. Which implementation would you accept?

| Log | Before disconnect | After reconnect |
| --- | --- | --- |
| East | Start A, read T6 | Rejoin shift thread, display A |
| West | Start A, read T6 | Start B, read T6, display B |

<details class="study-review">
  <summary>Check the logs and challenge the requirement</summary>
  <p>East used one run and one read. West used two of each. Both got the count right. West did an extra lookup and left support with two answers to one request. I’d record the count, the number of starts and the number of reads in separate columns.</p>
  <p><strong>Try to break East.</strong> Reconnect at 08:50 after revision 9 puts T6 on hold. Rejoining A can recover the historical answer of 120 at 08:48. It cannot certify that answer as current. Label the old result with its time. Before the planner acts, request a fresh check, record its purpose and show 100 with a new review. This second read is necessary.</p>
</details>

My acceptance test has two parts. Dropping the connection alone must never start another job. Asking for a current decision must check the current evidence. If I only measured fewer calls, I could reward the version that quietly reused an expired release.

### Did the webhook reach the receiving system?
{: #webhook-test}

A **webhook** is a message one system sends to another when an event happens. Imagine our assistant notifies the planner’s dashboard when a handover is ready. A test says it succeeded. Can I tell the planner the dashboard received it?

The [15 December OpenAI API change log](https://developers.openai.com/api/docs/changelog/) describes a webhook test that returns a status code from your server. The test can report success even when the server returned HTTP 500. I’d read both fields.

Try these fictional test receipts. A status code of 500 means the receiving server reported an internal error.

| Test | Test request success | Server status_code | What I can conclude |
| --- | --- | --- | --- |
| A | true | 500 | The test ran. The server reported an error. |
| B | true | 200 | The server accepted the request. Processing still needs checking. |

<details class="study-review">
  <summary>Check the next step, then change B</summary>
  <p>For A, ask the dashboard owner to inspect the server error. For B, find the event ID in the dashboard’s processing log before claiming the handover appeared. A successful HTTP response alone does not prove the business update completed.</p>
  <p>Now change B to 500. Both tests need investigation. If a delivery is retried, check the event ID and the dashboard’s duplicate handling before sending another handover. This notification cannot release or allocate stock.</p>
</details>

### From a production signal to an insight
{: #insights}

A planner tells support, “I had to phone Quality even though the screen was green.” I’d keep those words. A search for *wrong quantity* might miss this incident entirely.

**Find examples.** Start with a small sample of approved, redacted traces. Look for a resumed review followed by a call to Quality or a manual correction. If those events have IDs, join them directly. If all you have is a note, try a search by meaning. [LangSmith’s trace search example](https://www.langchain.com/blog/agent-traces-ai-search-langsmith) shows how to find similar conversations. Search results give you leads. Inspect the original events before counting failures.

**Group by cause.** Put the six [lab cases](#gate-review) on a page. Cover the case names. Compare the saved revision, the fresh revision, the quantity and the final action. A missing reply and a contradictory reply both require verification. They need different investigations. The first needs a service check. The second needs a record owner.

**Test the insight.** In the renewed case the quantity was correct and the approval was stale. That observation suggests a specific change. Compare revisions and save the example as a regression test. Include the unchanged case too, or a system that always asks for review could appear to solve the problem. See [how to turn a trace into a workflow test](https://developers.openai.com/api/docs/guides/agent-evals).

**Make a pilot measure.** Suppose 40 authorized handovers resumed. Ten had changed revisions. Of those ten, eight prompted another review and two slipped through. The other 30 had valid, unchanged revisions. The missed-review rate is 2 out of 10 changed records, or 20%. The impact across the whole queue is 2 out of 40, or 5%. I’d show both. Then measure unnecessary reviews on the 30 unchanged records and the time to a usable decision. Keep unavailable and conflicting responses in their own groups.

That is the distinction I care about in a dashboard. A signal tells me where to look. An insight gives me a change I can test and a reason I might be wrong.

### Reconstruct the two minutes that changed the answer
{: #shadow}

A ticket arrives at 10:50. “Your assistant said 120. Quality says it was 100.” I want both timestamps. Repeating the query now will tell us what the system thinks at 10:50.

Run `python3 shift.py review`. If you are working on paper, cover the last two columns and fill them in. In both designs the planner opens a new recommendation at 08:48. Only one of them checks again after the pause.

<div class="table-scroll study-table study-table--compact" tabindex="0" role="region" aria-label="Saved recommendation and new observation">
  <table class="study-table__table">
    <thead><tr><th scope="col">Time</th><th scope="col">Quality</th><th scope="col">Reuse</th><th scope="col">Recheck</th></tr></thead>
    <tbody>
      <tr><th scope="row">08:45</th><td>7 · hold</td><td>100</td><td>100</td></tr>
      <tr><th scope="row">08:48</th><td>8 · release</td><td>120</td><td>120</td></tr>
      <tr><th scope="row">08:50</th><td>9 · hold</td><td>120</td><td>100</td></tr>
    </tbody>
  </table>
</div>

**OpenTelemetry** gives us a vocabulary for following a request across services. A **span** records a unit of work with a start, an end and useful attributes. Give the receipt lookup, the Quality read and the draft check their own spans. Link the resumed request to the earlier one with an approved case reference. Keep observation time, revision and decision time distinct. The lab writes a local comparison report. It does not send telemetry.

**Shadow testing** means running a candidate alongside the current process while the existing process controls the outcome. Record both decisions against the same time-stamped inputs. If the candidate reads at 08:50 and the baseline sees 08:48, we must show that difference. It explains the result.

<details class="study-review">
  <summary>Would I pay for a fresh read on every request?</summary>
  <p>Start by counting pauses. If 60 of 1,000 requests resume a review and each recheck costs two cents, the added cost for those 60 is $1.20. Rechecking all 1,000 once costs $20. These are invented prices. The comparison leaves out latency, engineering effort and the cost of a wrong decision.</p>
  <p>Can a change also occur during an uninterrupted request? Yes. The cheaper option only covers pauses. I would still require the system that reserves stock to validate the current state at the point of allocation. I would ask the business owner which display age is acceptable and test that limit.</p>
</details>

For a rollout, start with shadow results, then restrict a visible pilot to one team. Agree on the stop condition, who can roll back and which verified screen is available during rollback. Keep the previous template and its tests ready. The [OpenTelemetry trace guide](https://opentelemetry.io/docs/concepts/signals/traces/) and [observability notes](/labs/ai-ready/engineering/observability/) give the implementation vocabulary.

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

### Hand the requirement to another analyst

Return to the [spreadsheet from lesson 3](../foundations/#build-your-first-version-in-a-spreadsheet). Start a new row for motors. Use M4 in A3 and M3 in B3, `released` in C3, 20 in E3 and `active` in F3. Give column F the heading **Receipt state**.

~~~text
=IF(AND(A3="M4",B3=A3,C3="released",E3=20,F3="active"),80,60)
~~~

Paste that into D3. You should get **60**. Correct B3 to M4 and you get **80**. Change F3 to `reversed` and you’re back to **60**. Delete F3. You still get 60, but your note to receiving should now ask for the missing status. A blank cell proves no reversal.

My handover would include the sheet and one sentence about its limits. “We assume three other totes are already clear and only one is in dispute.” If two totes can change during the same shift, this formula has to go. Ask for one row per tote and sum the eligible quantities after checking for duplicates.

### Optional Python challenge · Implement the missing check

Duplicate the extracted **ai-engineering** folder and open a terminal in the copy. Open [receiving.py](../receiving.py) from that folder in a plain text editor. Find `class Scene:`, the list of fields for one test situation. Put `active: bool = True` directly below `request: str = "read"` with the same four spaces at the start. This adds a yes/no field and keeps existing examples active by default. Find `CASES = (` and paste the next line below it, aligned with the other rows. Keep the trailing comma. Save the file. We’re reproducing the motor problem using the original sensor quantities.

~~~python
Scene("reversed", "Receipt was reversed", "INVESTIGATE", active=False),
~~~

Run `python3 receiving.py --test`. You should see `reversed` under both failures and unsafe referrals. Make the smallest change that fixes it.

<details class="study-review">
  <summary>Check the repair and its limits</summary>
  <p>Find <code>reads.append("quality(T6)")</code> inside <code>decide()</code>. Insert these lines immediately above it. Indent the first with four spaces and the second with eight. Save the file.</p>
  <pre><code>if scene.active is not True:
    return "INVESTIGATE", reads, "Confirm the current posting state."</code></pre>
  <p>Run the test again. Expect eleven cases, no failed routes and twelve reads. Run <code>python3 receiving.py reversed</code>. It should show 100 sensors and one read. Require the real integration to supply the field explicitly. The default is for the old fixtures only.</p>
  <p>The check handles a reversal already visible at read time. It cannot prevent a later change. Ask how the allocation system will revalidate the record at the point of action.</p>
</details>

### Would I let a coding agent make the change?
{: #change-review}

I’d give it a copy of the lab and one small task. “Handle a receipt that was reversed before the lookup. Keep the read-only boundary and the existing case results. Show me a failing example first, the change and the new trace.” A **coding agent** can inspect files, propose edits and run permitted tests. Give it a sandbox with the exercise only. No plant data or credentials belong there.

Keep one test outside that conversation. A receipt has no posting state at all. Is the new version still safe?

<details class="study-review">
  <summary>Review the change as the analyst responsible for acceptance</summary>
  <p>Try <code>active=None</code> in a copy after applying the repair. The check <code>is not True</code> sends it to receiving. Now omit the field entirely. The teaching default is <code>True</code>, so an otherwise valid row can pass. That compatibility shortcut is unacceptable at a real integration boundary. Require an explicit state when parsing the source response. Add a test for an absent field and leave the earlier regression set intact.</p>
  <p>Check the diff for changes to the answer key, excessive access and extra calls. Passing a test after rewriting its expected answer is easy. A test written independently gives us a better chance of finding the missing assumption.</p>
</details>

Use the [coding agents playbook](/labs/ai-ready/coding-agents/) for a wider review.

### Make the pilot decision

Would you turn on the assistant for everyone tomorrow? Give a recommendation, the evidence behind it and a condition that would make you stop.

<details class="study-review">
  <summary>Read a sample recommendation to the plant lead</summary>
  <p>“I would test the fixed handover alongside the current process for one shift. Keep all allocation decisions with the planner. Our ten examples exposed two unsafe proposals, both caught by the check. We have no evidence yet that generated wording helps the shift team.”</p>
  <p>“Compare time to the correct owner and unsupported referrals with the current process on the same cases. Stop if an unauthorized read succeeds or an uncleared tray reaches the eligible count. Return to the manual list, retain the case and require a passing replay before resuming.”</p>
</details>

Return to the sensor line and finish a one-page **architecture decision record**. Keep the question, alternatives, evidence, decision and reason to revisit it. Here is the version I would bring to the plant lead.

> **Decision.** Pilot the fixed handover with a fresh check after a pause. Keep generated wording in shadow mode.<br>
> **Alternative.** Reuse the last approved screen. It saves one read but overstates eligible stock by 20 at 08:50.<br>
> **Evidence.** The revision changed from 8 to 9. The three observations cover one invented incident.<br>
> **Reopen.** If the plant cannot provide a current status, disclose the missing evidence and route to the owner. If generated drafts get planners to the right team faster without creating unsupported promises, reconsider showing them.

So where did we actually need AI? The most valuable change in this example might be putting the observation time next to the number. I want the next experiment to tell me how much useful work the model adds after we have done that.

**Check your understanding.** Without opening the answers, explain why the pilot might work without a model. Show a failing trace, demonstrate the repaired test and name a risk that still needs a live trial. If you can do all four, you have a design you can discuss with both a shift lead and a developer.

### One question for your own project

Which commitment could someone make after reading your answer? For a sales order, a reservation can change the answer even after Quality releases a tray. [Work through the shipping example](../#project-review) and decide what you would add to the interface. If you’d like to compare approaches, [describe a fictional example to me on LinkedIn]({{ site.data.identity.profiles.linkedin }}).

[Download the workshop sheet](/assets/downloads/ai-engineering-worksheet.txt) · [Previous · Recovery](../reliable-systems/) · [Return to the course map](../#one-system-twelve-decisions)
