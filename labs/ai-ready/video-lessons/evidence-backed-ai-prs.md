---
layout: course-lesson
title: "Your PR Says Tests Passed. Show the Evidence."
description: "How to keep AI-generated pull requests reviewable: source provenance, exact commit tested, trace evidence and falsifiable claims."
permalink: /labs/ai-ready/video-lessons/evidence-backed-ai-prs/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review exact-SHA evidence, stale tests and deterministic migration checks; vendor tools not benchmarked. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "verify AI generated pull request claims with exact commit evidence"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, pull-requests, github, testing, evidence, provenance, video-learning]
career_impact: mapped
career_skills: [delivery-cicd, delivery-testing, lead-evidence]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--evidence-backed-ai-prs.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "When a Better Score Hides a Worse Decision"
    url: "/labs/ai-ready/engineering/when-a-better-score-hides-a-worse-decision/"
  - type: "same_domain"
    title: "AI Ready — Evals and Reliability"
    url: "/labs/ai-ready/evals-reliability/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
# ai-discovery-managed:end
---
# Your PR Says Tests Passed. Show the Evidence.

**Attach the proof to the version you want someone to approve.** When the version changes, the old test result still means something, but it may no longer answer the question in front of you.

Say a colleague fixes a spreadsheet import that accepts rows without customer numbers. You watch them run a test with an empty cell. The import rejects the row. An hour later, they tidy up the code that handles spaces, push the final version, and leave a note saying the tests passed. You open the change just before lunch, ready to approve it. What would you want to see?

I’d check which version ran the test. Then I’d look for a row whose customer number contains only spaces. A blank cell and a cell full of spaces can look identical on screen, but the program can treat them differently. If the last edit changed how it handles spaces, the earlier test can be both correct and beside the point. I’d want the changed version to reject both bad rows and still accept an ordinary row with a valid number.

That doesn’t mean we need to rerun every check after someone corrects a typo in a comment. The scope of the change matters. For a small edit, the relevant test run and a clear note about what wasn't checked may be enough. If the same rule is used by several imports, one test on the spreadsheet is too narrow. Find the other callers and decide which ones need their own checks.

When you review the next change, look at the claim that would change your decision and ask which result supports it. If the result belongs to a different version, you know exactly what to ask for.

A short record is enough to start: what claim the reviewer should trust, which commit produced the evidence, and where to find the result. A build system can fill in the commit reference when it runs. If someone pushes another revision, the old record stays useful as history, but the reviewer can see that it no longer belongs to the current one.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A pull request says tests passed, but the last edit changed how the import handles spaces. Explain what evidence you would ask for before approving and when a wider test is justified.

<details>
<summary>What to listen for in your answer</summary>
<p>Ask for results tied to the proposed commit, covering a blank cell, a spaces-only value and a valid number. If the shared rule serves several imports, check affected callers too. Say what was not rerun rather than treating old results as new proof.</p>
</details>

A pull request can show that a change passed the cases the team agreed to run. It cannot tell you what to do when a new failure shows up in a pilot. In the [Module 4 workshop](/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/) you can write and rehearse that decision before rollout.

**Source:** Stephen Chin and Cassandra Chin, *“Your PR Says the Tests Passed. Prove It.”*, AI Engineer, 10 November 2026 (23 min). [Original talk and presentation](https://ai.engineer/talks/gbeuC0ud1p4-your-pr-says-tests-passed-prove-it).

## The difference between explanation and evidence

The talk describes Tracetoon, which reconstructs a pull request's background from agent session traces, and a Relate-backed graph that connects code, decisions and recorded verification before prose is written. The tooling is interesting, but the underlying problem matters more: your reviewer needs the source of each meaningful claim.

| PR statement | What could support it | What would not prove it |
| --- | --- | --- |
| “The new validation works.” | Test code plus a passing run on the submitted revision | A confident model explanation |
| “Nothing else changed.” | Exact base/head diff and file scope | A list the agent remembers |
| “We ran checks.” | Command, run ID, status, tested commit SHA and timestamp | A check from a previous branch |
| “The issue is fixed.” | Reproduction before; passing regression after | Successful compilation only |
| “Deployment is safe.” | Required approvals, checks and rollout controls | A green unit-test badge alone |

Start with the claim that would change the reviewer's decision. Add one regression test that fails before the fix and passes after it. In the pull request, link to the run, name the test and record the exact revision the run tested. If that revision differs from the one under review, explain why or rerun it. Mark a missing run **not captured** and a failing check **failed**. For the spreadsheet example, I would want two results side by side: a blank or whitespace-only customer number is rejected, and a valid row still imports.

## A compact evidence ledger

~~~yaml
pull_request:
  title: "Add synthetic BP data validation"
  head_sha: "<actual commit from GitHub>"
  change_scope:
    - "validator rule"
    - "regression fixtures"
  claims:
    - id: C1
      text: "Rejects missing mandatory field"
      proof: "test-case-validation-03"
    - id: C2
      text: "Site build passes"
      proof: "workflow-run-id"
  checks:
    - command: "run the project's documented tests"
      status: "not_captured"
      tested_sha: null
  remaining_risks:
    - "target integration behavior not tested"
~~~

This is an editorial training contract, **not** a production schema generated by Tracetoon or GitHub. Replace placeholders with actual evidence. A human owner must still decide whether the proof covers the business requirement.

## Why an evidence graph helps

Consider the chain:

~~~text
Business requirement
  -> changed rule / implementation
     -> test case
        -> test run + log
           -> tested commit
              -> reviewer decision
~~~

A graph is helpful when you need to traverse those relationships repeatedly. It also helps detect orphan claims (“this fixes production”) that have no linked test or business observation. But you do **not** need a graph database for five PRs. A small JSON manifest and normal GitHub checks may be enough.

I’d start with the ledger and existing CI links. I’d add a shared evidence index only if people regularly have to trace the same requirement across several repositories or releases. A graph that stores stale links makes the problem harder to see; someone still has to own the links.

## A SAP-flavored case

A migration helper changes the file used to mass-update customer attributes. The PR description says *“The output matches the upload template.”* That claim needs more than one happy-path screenshot.

Useful proof includes: column count, order and names; type and date formatting; exactly which cells changed; insert/update/delete classification; stable file generation; and negative cases with missing mappings. These are deterministic properties—test them with code, not another LLM.

The model may summarize the test evidence and identify a gap. It should not invent a passing status or treat an unrecorded manual check as successful.

## 30-minute review exercise

Take one completed PR in a sample repository. Write down five claims from its description. For each claim locate the exact proof: changed file, test name, run ID, commit SHA, timestamp and result.

Classify each claim **supported**, **contradicted**, **not tested**, or **unknown**. Rewrite the PR in plain English using only supported statements.

**Architect challenge:** A code-generation agent tested commit A, then changed one line and pushed commit B. Can the PR say “CI passed”? What tests are now stale, and who is authorized to merge?

**Takeaway:** If the code changed after the test, show a new run or name the evidence that is now stale.

**Related:** [Evals and Reliability](/labs/ai-ready/evals-reliability/) · [Build and Operate](/labs/ai-ready/build-operate/) · [Coding Agents Playbook](/labs/ai-ready/coding-agents/).

*Evidence boundary: Tracetoon and Relate features are described by the presenters and public project summaries; they are not independently benchmarked here. The evidence ledger and SAP file example are original, synthetic exercises. The educational design was agent-reviewed; the recording was not independently rechecked.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Turned exact-version test evidence into a practical review record. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
