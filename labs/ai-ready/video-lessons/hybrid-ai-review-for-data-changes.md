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

**Give each part of a data review to whoever can make that decision well.** Code can check a known format. A model can help spot a possible change in meaning. The person who owns the process still has to decide what the new instruction means.

A team adds a column called Action to a spreadsheet used for customer updates. The file opens and the checks are green. The migration team says a blank cell means leave the record alone. The team loading the file reads the same blank as permission to clear the current value. There is no header check that can settle that argument. The file can be well formed and still tell the two teams to do different things.

Here I would make the basic checks non-negotiable before introducing an AI reviewer. Check the fields and record protections on the exact version that will be used. If one of those checks never runs, the release has not earned a green light. Then let a read-only assistant compare the change with the instructions and point to conflicting passages. Ask the process owner to choose a meaning and record it. Once the rule is agreed, add an example where a blank could clear an existing value by mistake. It should stop the release if the file and rule no longer agree.

What I would look for first is not how many changes the team can approve faster. It is whether the review sends the right issue to the right person and stops the file when an important decision has not been made.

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a blank-cell example to show what code can check and what the process owner must decide.</span></li>
</ul>
