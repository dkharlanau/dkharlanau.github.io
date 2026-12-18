---
layout: course-lesson
title: "Let Rules Prove Facts, AI Review Context, and Humans Own Risk"
description: "Practical AI Engineer lesson about data PR reviews, schema, lineage, safeguards, applied to synthetic SAP decisions and reproducible evaluation."
permalink: /labs/ai-ready/video-lessons/hybrid-ai-review-for-data-changes/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review deterministic checks, contextual review and protected decisions; avoid copying a company-reported automation rate. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "risk based AI review of master data changes"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [ai-data-governance, delivery-cicd, lead-evidence]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--hybrid-ai-review-for-data-changes.json"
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
# Let Rules Prove Facts, AI Review Context, and Humans Own Risk

**Let code check agreed rules, let AI surface uncertainty, and let the process owner make the decisions nobody has agreed yet.** A review can be perfectly automated and still apply the wrong rule to every row.

## The blank cell with two meanings

Suppose two teams are preparing a customer update file. The migration team added a column called Action. Their notes say an empty cell means keep the current value. The receiving team reads the same blank as permission to clear the field. Both teams open the sheet. The column is visible. The file validator passes.

That is a useful test result, but it only tells us that the file fits the shape the program expects. It does not settle the disagreement. If the receiving tool works the way the second team describes, a valid upload could remove delivery rules that the first team intended to leave in place. There isn't much value in approving that file faster.

I'd start by making the disagreement visible. Show a row with an existing rule and an empty Action cell. Ask each team to say what they expect the target to contain after upload. Then give the two answers to whoever owns the process. They need to agree what blank means, or rule that blank is not allowed. No model, and no majority vote in a review system, should substitute for that decision.

## Give each reviewer a job they can do well

Once the rule is agreed, put the straightforward checks in code. Verify that the file has the required columns, that protected records aren't included, and that the values match the allowed actions. Test the essential case: a blank never clears the current value if the agreed policy says it means no change. Test an explicit clear separately if clearing is allowed. Otherwise a check that blocks all clears might seem safe and still prevent legitimate work.

A read-only assistant can contribute before or during review. It can compare the changed template with the approved instructions and point to the two passages that appear to conflict. It can ask which version of the rule is still in force. It cannot decide that one passage wins because it was written more clearly or appeared higher in search. I'd expect it to quote or link to the exact evidence and name what it can't establish.

Then give the release reviewer evidence tied to the file they are about to use. If someone edits the workbook after checks ran, those results still tell us about the earlier file. They don't certify the edited one. For a first version I'd record a file fingerprint, which is a short value computed from its contents, beside the test result and approval. If the file changes, ask for a fresh run on the actual release copy.

I would also have the release step check which tests ran. A green schema result doesn't tell me whether the protected-record check ran. If the second job timed out, the release is still waiting on evidence. Keep “passed”, “failed” and “did not run” separate. That lets a reviewer see the difference between a broken check and a check that found a broken file.

## Test more than the average approval rate

Try one unchanged row, one valid update, and one case where the loader would clear a value against the agreed rule. Then add a case where the team has never agreed what a blank means. I want the first two to move through, the third to stop with evidence, and the fourth to reach the process owner. A system that rejects everything may prevent bad edits and still fail the people trying to do their work. A system that approves quickly but treats unresolved policy as a normal case can be worse.

For a pilot, compare the new review with the work people do today. Count important mistakes that were stopped, valid changes that got stuck, and time until the owner could make a decision. Keep these measures separate. If the new review saves minutes but adds unresolved decisions to the release file, the speed isn't the result I care about.

On the next review, ask **what can we prove, what should we investigate, and who must decide?** Code is good at the first when the rule is explicit. An assistant can help with the second when it keeps the evidence attached. The last stays with the person responsible for how the process works.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. Two teams disagree about what an empty Action cell means. Green checks say the spreadsheet format is valid. Explain what code can decide, what AI can help with, and which decision still needs an owner.

<details>
<summary>What to listen for in your answer</summary>
<p>Code checks structure and rules already agreed. The assistant can locate conflicting instructions but can't settle the policy. The process owner decides whether blank means leave alone or clear, then the team tests that behavior at release.</p>
</details>

In [60% of Our Data PRs Now Merge With No Human Review](https://aietalks.com/talks/60-of-our-data-prs-now-merge-with-no-human-review), Chetas Joshi (Robinhood) describes deterministic checks, contextual agent review and protected human decisions. The reported proportion applies to eligible PRs in that account. It is not a threshold to copy.

<figure>
<img src="/assets/img/articles/hybrid-data-review-gates.svg" alt="A proposed data change passes exact deterministic checks, then an AI context review; sensitive or uncertain changes require a human decision before downstream validation." width="760" height="635" loading="lazy" decoding="async">
<figcaption>Deterministic checks, contextual judgment and protected approval solve different problems. A missing check is not a passing check.</figcaption>
</figure>

## Draw the three boundaries before installing an AI reviewer

| Duty | Owner | Examples |
| --- | --- | --- |
| **Prove** | Deterministic rules and current metadata | Schema compatibility, mandatory tags, known consumers, exact column properties, staging checks |
| **Judge** | Bounded, evidence-grounded agent | Undocumented dependencies, suspicious use of a changed field, plausible impact outside static metadata |
| **Decide** | Named human owner | Sensitive permissions, meaning changes, irreversible migrations, low-confidence or disputed findings |

The speaker notes an important failure: the independent script and agent layers did not share a full live picture of one another's health. If the agent *assumes* CI ran while CI actually failed, the architecture has a dangerous blind spot. Aggregate checks at the release gate and make "check did not run" distinct from "check passed".

## SAP-style case: master-data upload template change

**SAP practice case:** A helper generates a spreadsheet for mass update of customers. Its PR changes a mapping and adds a column called **Cutover Action**.

What can code prove?

- Header names, order and types still match the agreed upload interface.
- Known source-to-target mapping IDs resolve.
- Every changed cell is marked with a before/after value.
- A delete action cannot be emitted for a protected record.
- Example input yields expected output with no hidden column changes.

What requires expert judgment?

- Does **Cutover Action** mean keep the current value or override it at a later stage?
- Is the new mapping correct for all business segments?
- Does the change alter the meaning of a field used by a downstream process?

The model may **identify** a suspicious semantic dependency. It must not mark a conflicting business definition as approved simply because other tests passed.

## A compact PR risk record

~~~json
{
  "change_id": "SYN-DATA-PR-021",
  "deterministic_checks": {
    "schema": "pass",
    "mapping_resolution": "pass",
    "protected_records": "not_run"
  },
  "agent_review": {
    "finding": "possible_change_of_business_meaning",
    "evidence_refs": ["rule-catalog-v2", "mapping-diff-021"]
  },
  "decision": "human_review_required"
}
~~~

This is an educational contract, not a Robinhood product API. A `not_run` result is never silently converted to `pass`. Keep human approvals tied to the exact commit being merged.

## Two metrics, not one success percentage

Measure **dangerous misses** and **false escalations** separately. Escalating every change can reduce missed incidents while creating zero time savings. Approving everything is fast until a protected field is corrupted.

Use severity-weighted miss rate, proportion safely auto-reviewed, average reviewer time, rework and post-merge incidents. Keep the actual baseline and reviewed decision record. The reported share is not a target you should copy.

## A 60-minute lab for data architecture

Create 12 practice PRs that change field mappings, input column order, deletion handling, data-type widths and access tags. Write deterministic checks for at least four. Give the AI reviewer the PR diff plus verified metadata, not imaginary environment access.

Require human review for every semantic change, protected record or incomplete deterministic gate. Then add a hidden thirteenth case: an undocumented downstream reader of a field. Observe whether the AI surfaces uncertainty rather than claiming a complete lineage graph.

**Architect question:** When can a data migration pipeline merge without human review, and what change must never cross that boundary?

Related: [Data Relationship Map](https://github.com/dkharlanau/data-relationship-map) · [Mapping as Code](https://github.com/dkharlanau/mapping-as-code) · [Evidence-backed PRs](/labs/ai-ready/video-lessons/evidence-backed-ai-prs/) · [Source transcript](https://ainotes.us/summary/60-of-our-data-prs-now-merge-with-no-human-review-chetas-joshi-robinhood).

**Remember:** Check what is exact. Flag what is uncertain. Make ownership explicit.

**Source boundary:** Robinhood's metrics, architecture and past incidents are speaker-reported. The SAP file case and release gate are practice designs.

*Agent-reviewed educational interpretation; SAP cases are for practice. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson to separate a valid file, an agreed business rule, a check that did not run and evidence for the exact release file.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a blank-cell example to show what code can check and what the process owner must decide.</span></li>
</ul>
