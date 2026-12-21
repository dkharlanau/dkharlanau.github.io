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
last_modified_at: 2026-12-21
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

**Make each important claim in a pull request point to a result the reviewer can check.** “Tests passed” is not a claim about what the software does. It is a claim about a run. To connect the two, you need to see which revision ran and what the tests observed.

## A real example from this site: green CI, stale metadata

On 21 December 2026, an AI-assisted [change to this site](https://github.com/dkharlanau/dkharlanau.github.io/pull/708) updated a lesson's modification date but left its committed AI-readable sidecar with the old date. The pull request's [CI run passed](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/50779806867). That result was real, but it answered a narrower question than a reviewer needed: the job regenerated repository state in its working directory before checking it, so a consistency check could pass after the stale file had been repaired locally.

A separate [AI Search Trust run failed after the merge](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/50780988587), identifying the stale sidecar. The repository's automated state sync [subsequently corrected the committed file](https://github.com/dkharlanau/dkharlanau.github.io/commit/596727349c0ba0bb3167b8acf3e4d14bec8db33f). A [follow-up change](https://github.com/dkharlanau/dkharlanau.github.io/pull/711) added a check of committed knowledge metadata **before** CI regenerates state; the [dedicated check then passed](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/50783677797).

The practical distinction is between “the generator can produce consistent output” and “the files submitted for review are already consistent.” Both can be useful checks. They should not be presented as the same evidence. This case concerns this public site's own files. It does not establish that the stale date affected search rankings or that anyone relied on the sidecar. The linked records document the change and its correction. They are not an independent review or proof that every generated file will be correct in future changes.

## The customer number that looked empty

Picture a spreadsheet that a support team uses to import customer records. The first row has a blank customer number, the second contains three spaces, and the third has a valid identifier: zero, zero, four, two. In the spreadsheet, the first two cells look empty. The import program sees two different things: a missing value and a string of spaces. The third case matters too. Those leading zeros are part of the identifier. If a new cleaning step turns the number into forty-two, the import may accept the row and still get the wrong result.

A coding assistant proposes a fix. It changes the validator, runs a small test, and drafts a pull request that says, “Missing customer numbers are rejected.” Later, it spots what looks like a tidy-up and moves the cleaning step below the check that rejects an empty value. It pushes that revision. The green result from the first run still exists, and the sentence in the description has not changed. If you are reviewing this pull request, what can you honestly say?

You can say a check passed on the first revision. You can also read the new diff and see why that result may no longer apply. When the blank check moves before the cleaning step, a blank field may still be rejected. The field with three spaces may pass the check because it is not empty yet. The test that matters is not another run with a blank cell. It is a run on the current revision that includes the case the change could break.

## Read the diff before reading the summary

A pull request is a place to discuss a proposed code change. Its **head** is the newest commit on that proposal. A test runner might check that commit directly. It might instead test a temporary commit that combines the proposal with the destination branch. Both results can help. They answer different questions: does this proposal work by itself, and does it work with the version we're about to merge into? Write down what ran. If it was a combined version, record the source and target commits it combined. A green check on last week's combination need not answer today's integration question.

I would ask for three observations from the import test. Did the program reject the missing value? Did it reject the value made only of spaces? Did it preserve the valid number with its two leading zeros? The first two checks show that the bad rows stop. The third makes it harder to hide damage behind a stricter validator. If a report says only “three tests passed,” open the tests. A check with a good name can still make a weak assertion. For this example, “the row was accepted” is weaker than “the exact customer number was preserved.”

Then look at what happens before and after the fix. If the spaces-only row was already rejected before the change, this example does not reproduce the defect. If the final revision accepts the row, the evidence contradicts the description. If the case was never run, leave it as untested. These are different findings, and the next step depends on which one you have.

## Give the assistant a useful job

The continuous integration job, or CI job, is the program that runs tests when code changes. Let it produce the run reference, the tested revision and the results. For work tested on a laptop, record the revision, command, inputs and result there; say plainly that it was a local run. The language model can read that record, explain why a test is relevant and draft a shorter description. It should not fill in a missing result. If there is no record for the spaces-only case, the helpful sentence is “not tested on this revision.”

I would not build an evidence graph for one import and one reviewer. Start with a short claim and a link to the run next to it. Reuse the team's test runner. An index becomes useful when people need to follow the same requirement across several services and cannot do it from the pull request alone. Even then, a graph can connect records; it cannot make a weak test stronger.

One last distinction: passing this test does not prove that a downstream application accepted the uploaded file or assigned it to the right customer. It proves only what the validator observed. If the review is about the validator, that may be enough. If the proposal changes a shared parser or an upload format, test the affected callers and the file boundary as well. A spelling correction in a comment may not justify rerunning a long suite, but say why an older result is still relevant instead of claiming a new run happened.

My review cue is **claim, case, commit**. What do we say works? Which example would expose a mistake? And did that example run on the code we are reviewing?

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
  title: "Validate customer identifiers on import"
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

Start with the spreadsheet import in this lesson. Save the example as `pr_evidence.py` and run `python3 pr_evidence.py`. The letters stand in for three actual Git revisions. A passes; B moves the check before cleanup; C puts the steps back in order. The expected outputs are written independently of the validator. In particular, rejection is `None`, not empty text, and acceptance must preserve the exact identifier.

~~~python
CASES = {"blank": None, "spaces": "   ", "valid": "0042"}
EXPECTED = {"blank": None, "spaces": None, "valid": "0042"}

def validator(value, revision):
    value = "" if value is None else value
    if revision == "B":  # Later edit: the check moved before cleanup.
        return value.strip() if value else None
    cleaned = value.strip()
    return cleaned or None

def run(revision, names):
    return revision, {name: validator(CASES[name], revision) for name in names}

def classify(head, evidence):
    if evidence is None:
        return "not captured"
    revision, observations = evidence
    if revision != head:
        return "stale"
    if any(name in observations and observations[name] != want
           for name, want in EXPECTED.items()):
        return "contradicted"
    if not EXPECTED.keys() <= observations.keys():
        return "partial"
    return "supported"

all_cases = tuple(CASES)
assert classify("A", run("A", all_cases)) == "supported"
assert classify("B", run("A", all_cases)) == "stale"
assert classify("B", run("B", all_cases)) == "contradicted"
assert classify("C", run("C", ("blank",))) == "partial"
assert classify("C", run("C", all_cases)) == "supported"
assert classify("C", None) == "not captured"
assert classify("C", ("C", dict(EXPECTED, valid="42"))) == "contradicted"
assert classify("C", ("C", dict(EXPECTED, valid=None))) == "contradicted"
print("8 evidence checks passed")
~~~

Expect `8 evidence checks passed`. Predict the result for B before running it: the old report is stale; the fresh one is contradicted. Remove the revision comparison and rerun: the stale-evidence assertion should now fail. Put it back, then omit the check for `valid` by skipping that case in the first `any` expression. The leading-zero and reject-all assertions are there to expose that weaker review.

For a real pull request, get the run and tested code identity from the CI provider rather than from the PR description. For GitHub, the [check run API](https://docs.github.com/en/rest/checks/runs) exposes the reported check status, conclusion and associated commit. Inspect the job log or have the test job capture the revision actually checked out, especially if the workflow uses a temporary merge or overrides the checkout. A green conclusion is not a substitute for a test report that shows the cases and observations. The local exercise does not contact GitHub, run a model or test a downstream upload.

Now rewrite the claim for C in one sentence: “The validator rejected a missing and a spaces-only customer number and preserved `0042` in the local fixture run on C; the downstream upload was not tested.”

**Architect challenge:** A code-generation agent tested commit A, then changed one line and pushed commit B. Can the PR say “CI passed”? What tests are now stale, and who is authorized to merge?

**Takeaway:** If the code changed after the test, show a new run or name the evidence that is now stale.

The [previous lesson on agent improvement](/labs/ai-ready/video-lessons/self-improving-agents-eval-gates/) shows how to produce this kind of evidence before asking someone to approve an agent change.

**Related:** [Evals and Reliability](/labs/ai-ready/evals-reliability/) · [Build and Operate](/labs/ai-ready/build-operate/) · [Coding Agents Playbook](/labs/ai-ready/coding-agents/).

*Evidence boundary: Tracetoon and Relate features are described by the presenters and public project summaries; they are not independently benchmarked here. The evidence ledger and SAP file example are independent practice exercises. The educational design was agent-reviewed; the recording was not independently rechecked.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the spoken review walkthrough and added a Python exercise that separates stale, partial and contradictory proof from a supported claim.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a spaces-only customer number and a review method that ties each claim to the tested revision.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Turned exact-version test evidence into a practical review record. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
