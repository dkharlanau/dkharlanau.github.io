---
layout: course-lesson
title: "Your PR Says Tests Passed. Show the Evidence."
description: "Investigate a green build that repaired a stale file before checking it. Compare two copies of one commit and test whether the change affects a real decision."
permalink: /labs/ai-ready/video-lessons/evidence-backed-ai-prs/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-30
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review exact-SHA evidence, stale tests and deterministic migration checks; vendor tools not benchmarked. Original recording not independently rechecked; current GitHub event/checkout/merge queue documentation reviewed, public incident references retained, local integration-identity example added; no live SAP or vendor experiment claimed."
search_intent: "verify AI generated pull request claims with exact commit evidence"
last_modified_at: 2026-12-30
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

**Principle: test evidence belongs to the material that was actually tested.** A passing result does not automatically apply to a new version of the code, to another environment, or to a combination of changes that the test never examined.

A coding agent can help us write a change, prepare tests and explain the results. Its large language model, or LLM, generates suggestions. The application around the model gives it access to the repository and tools such as a terminal. We should still distinguish the description the model produces from the observations recorded by those tools.

A pull request is a proposal to change a repository. It contains the latest commit on the proposed branch, called the head, and a destination branch, often called main. The head is not necessarily the version that will run after the proposal is merged. The destination branch can change while we review the request.

Continuous integration, or CI, is the automated process that checks proposed or committed changes. A runner is the machine or environment that executes a job. It checks out a particular version of the files, installs or loads dependencies and executes commands. Those commands might compile software, run tests or generate additional files from source data.

A generator is a program that derives an output from another source. For example, a website can create an index from its articles. A consistency check can compare the saved index against what the generator should produce. If the goal is to review the state of the submitted files, the check needs to examine those files before repairing them.

What should a reviewer take from a successful run? At a minimum, the result should identify the files that were checked, which test or command was executed, and what behavior was actually observed. A review system can connect these pieces of evidence to the claim in the pull request. It must not turn a model's confident description of a test into a passed test result.

This helps explain a counterintuitive situation: a check can pass correctly and yet fail to establish the point we care about. There is a useful example in the public history of this site.

## A real example from this site: green CI, stale metadata

On December twenty-first, twenty twenty-six, an AI-assisted [change to this site](https://github.com/dkharlanau/dkharlanau.github.io/pull/708) updated the modification date of a lesson. The repository also has companion files which describe pages in a format that software can read. The date in one of those files should have changed as well, but the submitted copy still contained the old date.

The pull request's [CI run passed](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/50779806867).

If we only look at the green result, it seems strange that the metadata disagreement could survive. But there is a reason.

The workflow regenerated some of the repository state before examining it. By the time the job checked the local companion file, it could already have been repaired by the generator. The job was able to validate the regenerated state. It did not establish that the files originally submitted for review were consistent.

After the merge, a separate [AI Search Trust run failed and identified the stale file](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/50780988587). An automated state sync [corrected the committed file](https://github.com/dkharlanau/dkharlanau.github.io/commit/596727349c0ba0bb3167b8acf3e4d14bec8db33f). A [follow-up change](https://github.com/dkharlanau/dkharlanau.github.io/pull/711) added a check of the committed metadata before regeneration, and the [dedicated check then passed](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/50783677797).

Think of the two different states of the files as two folders on your desk. The first contains the files someone submitted. The second contains what we get after executing a generator against those files. There are two valid questions here. Can the generator produce consistent metadata? And are the submitted files already consistent?

Inspecting the second folder helps with the first question. It cannot answer the second question if the generator repaired the disagreement. The right materials need to be examined at the right point in the process.

That is the interesting engineering lesson. It doesn't establish that the incident affected search rankings or caused a problem for a particular reader. It shows how a genuine passing check can support a narrower statement than the one we thought it supported.

## The customer number that looked empty

To make this easier to picture, let's leave the website and work through a small data import. A support team needs to load a list of customer numbers. One spreadsheet cell is empty, another contains only three spaces, and another contains the valid identifier zero, zero, four, two.

The first two should be rejected. The third should be accepted with all four of its characters intact.

A coding assistant creates a validator that removes surrounding whitespace, then checks whether the result is empty. The tests pass. Later, the logic changes. The new function checks whether the input is empty before trimming the spaces.

Somebody updates the pull request and leaves the earlier passing result in the description.

If we try the whitespace-only cell against the changed code, the validation checks a string that contains three spaces. It isn't technically empty at that moment. After trimming, it could return an empty accepted value. The result is wrong even though the code change looks almost trivial.

A reviewer might run a test using an actually empty cell. That test still rejects the invalid input. The green result tells us the basic example works, but it doesn't establish that the change preserves the behavior for whitespace-only values.

There are two separate problems here. We may have a test from a previous revision, and we may have a test set that doesn't expose the failure. Rerunning exactly the same insufficient test addresses only the first problem.

## Read the diff before reading the summary

Imagine that the pull request is in front of you. The description says all invalid customer numbers are rejected.

Start by locating the relevant code change and the assertion in the test. A test name like Reject invalid customer numbers is helpful for navigating the file, but it doesn't tell us what the test actually checks. We need the input, the expected output and the observed result.

For our case, the validator should distinguish rejection from an accepted empty string. The downstream importer needs to know that an invalid row was refused, not merely that the returned value happens to be empty text.

We should also test a valid identifier. If the new function always rejects everything, it will pass the negative cases but become useless to the people preparing the import. If it converts the string to a number, it may remove the leading zeros even though it accepts the valid row. A good positive example protects the legitimate behavior we intend to keep.

One technique I find helpful is deliberately introducing an incorrect change in an isolated test copy. Reverse the order of the trim and check, run the relevant test and see whether that test detects the failure. Then restore the correct implementation and check that it passes again. This is a simple way to examine the strength of the actual assertion. We're not inventing a failing production run; we're testing whether the test can recognize a known regression.

Which version did we examine? A pull request is a proposal to change the repository. Its head is the latest commit on that proposal. Some CI jobs run directly on that commit. Others create a temporary version combining the changes with a particular revision of the destination branch.

Those are both legitimate test targets, but their identity matters. If the pull request changes again, or the branch it combines with changes, an earlier result may no longer establish the behavior of the latest candidate.

## A passing result can become stale even if the head stays the same

Take the customer import from our example. The proposed branch rejects empty identifiers and prepares valid rows for a receiving service. We test it against the current main branch, whose importer requires a customer number in the output. The result is green.

While the pull request is waiting for review, another team merges a change to main. The importer now requires a sales area as well. The new import contract reflects an agreed change in business requirements. The validator on our proposed branch has not changed, and the developer has not touched any of the files in the other team's change.

Both changes can be merged without a textual conflict. But if our proposed branch prepares a row with only the customer number, the latest receiving application will reject it. This is a dependency between components, not necessarily a conflict between lines of source code.

The head is exactly the same as before. The base has changed. The earlier test tells us that the branch could work with the old version of the destination. It does not tell us that the combined version works with the new import contract.

<figure>
  <img src="/assets/img/articles/pr-integration-evidence-boundary.svg" alt="The same proposed head H is tested with base B1, producing merge snapshot M1 and a passing run. Base changes to B2 while head H stays unchanged. The new integration snapshot M2 needs fresh evidence; M1 does not establish its behavior." width="440" height="560" loading="lazy" decoding="async">
  <figcaption>A stable head alone does not identify a stable integration candidate.</figcaption>
</figure>

There are several legitimate ways to test a proposed change. A head-only test examines the branch itself. It can establish that the validator rejects blank identifiers and preserves the leading zeros of a valid identifier. That is good evidence for those particular cases. A test of an integration candidate examines a proposed combination of changes, including the destination version. It can help us discover a compatibility problem such as the newly required sales area.

Git identifies each commit using a commit identifier. For integration evidence, I would record the head and base that went into the tested combination, together with the actual checked-out commit. That last part matters because a workflow can be configured to check out a different version from the one indicated by the event that triggered it.

For example, with GitHub Actions, a pull request workflow commonly checks out a temporary merge commit by default. A workflow can instead request the pull request head explicitly. If someone changes the checkout step after writing the evidence collector, a report might keep recording the expected merge revision while the test is actually running against the head. Recording the revision observed inside the runner helps avoid that confusion.

The goal is not to insist that every small check must run against a merge commit. A focused unit test and a broader integration test are useful for different questions. The review record should say which type of evidence it contains. We can then decide whether it is enough for the planned action.

Suppose we want to approve the change for integration with the latest main. I would ask a release checker to compare the expected integration candidate with the test target and the result from the runner. If the base moved, if the actual checkout differed, or if the run cannot be found, we need to investigate or rerun the relevant check. A result tied to the older candidate remains useful historical evidence. It just does not authorize a claim about the new one.

Some teams use a merge queue, which combines changes with the current destination and, where applicable, changes already in the queue, then tests that combination. The queue does not magically reveal all business dependencies. It helps ensure the required checks run on the relevant combination. If nobody wrote a test for the new required sales area, a fresh green integration check could still miss the problem.

The two questions travel together. Did the test run against the right material? And would the test detect the failure we are concerned about? We should not choose between those questions. A perfect test on the wrong version is not enough, and the correct checkout cannot compensate for a weak test.

There is a practical constraint on reusing an old test result. Suppose the latest commit only corrects a spelling mistake in the help text. The earlier validator test might still be relevant, if we can establish that the validator, its dependencies and test inputs have not changed. But if a later commit changes even one of those inputs, we need to examine its effect or run the test again. I would not use the original green badge as a blanket statement about all subsequent changes.

I would distinguish different cases in the review. A missing run means we have no corresponding test result. A run from an old revision may be genuine but stale. A result that contradicts our expected behavior is negative evidence. A passing run that covers only a limited case is evidence of that case, not of the broader claim. The status report shouldn't present all four in the same reassuring way.

## Give the assistant a useful job

A useful approach is to connect engineering claims with the evidence required to support them.

In our example, the claim is that invalid empty or whitespace-only customer identifiers do not enter the accepted result, and that valid identifiers retain their original representation. For the review, attach the exact changed revision, the test command, the relevant inputs and observed outcomes, and the link or reference to the result.

That doesn't need to be a large platform. A small review record alongside the pull request can make it much easier for someone to investigate a claim.

Where could a coding assistant help? It can compare the description with the changed code, identify a claim that has no corresponding evidence, suggest a missing test or explain what an existing assertion covers. It is particularly useful when several changes and their verification results are spread across a project.

But let the test runner or other trusted observation produce the result. If the assistant describes a test that it never ran, that is a test proposal, not a passed check. If somebody executed it on a development machine, record that result and its environment rather than describing it as a production verification.

The small validator exercise on the site lets you practice inspecting these cases. The scope is deliberately narrow. Three correct outcomes don't prove that a downstream customer system accepts an entire file; a change to that interface would need separate evidence.

Return for a moment to the two website folders. We needed to inspect the original change and the generated result separately. In the validator case, we need to inspect the current candidate and a test that actually reveals the difference. These are variations of the same review principle.

Before approving a generated change, I would ask what precise behavior it promises, which case could show that the promise is false, and whether that case actually ran against the material we are approving.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A pull request says tests passed, but the last edit changed how the import handles spaces. Explain what evidence you would ask for before approving and when a wider test is justified.

<details>
<summary>What to listen for in your answer</summary>
<p>Ask for results tied to the proposed commit, covering a blank cell, a spaces-only value and a valid number. If the shared rule serves several imports, check affected callers too. Say what was not rerun rather than treating old results as new proof.</p>
</details>

## Did the check repair its own evidence?

To investigate a green build like the one above, take two clean copies of the exact commit under review. Use the same tool versions and inputs in both. Pick one tracked output, such as the companion file for the lesson that changed.

1. **Copy A.** Run the consistency check before running any generator. Save its exit status, the mismatch and the file as committed. Verify that the check itself left the file untouched.
2. **Copy B.** Run the generator, compare the file with the committed version and repeat the check. Save the diff even if the check passes.

If A reports a stale date, B changes that date and B passes, the reviewer can reproduce the gap. Attach the diff to the review, commit the corrected output and run the first check on the new revision. If the generator changes the file on every run, isolate the changing field before attributing the difference to the patch.

A second question is whether the tests can catch a change in meaning. [Try the €10,000 approval rule](/lab/documentation-workbench/#boundary-test) and name the one input that separates the two versions. Then decide [which failure should stop a pilot](/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/).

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

### Check the identity of the integration run

Keep the original validator exercise. Then distinguish head-only evidence from a check of the current combination. The expected target below is supplied by a trusted integration planner: it contains the proposed head, the selected base and the identity of the prepared merge snapshot. In an actual pipeline, resolve those values from the repository and the CI provider, verify the merge snapshot really corresponds to that combination, capture `git rev-parse HEAD` inside the runner before the test and record any subsequent source changes. Do not derive the target solely from the same report that claims it was tested.

Save this prepared exercise as `integration_evidence.py` and run `python3 integration_evidence.py`. The symbolic identifiers represent Git commits; the example checks the consistency of the declared evidence, not Git ancestry, authenticity, test coverage or release approval.

~~~python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Target:
    head: str
    base: str
    checkout: str

@dataclass(frozen=True)
class Run:
    scope: str
    target: Target
    actual_checkout: str | None
    conclusion: str

def assess(current, report):
    if report is None or report.actual_checkout is None:
        return "not captured"
    if report.scope != "integration":
        return "not integration evidence"
    if report.target != current:
        return "stale target"
    if report.actual_checkout != current.checkout:
        return "wrong checkout"
    if report.conclusion == "failure":
        return "failed"
    if report.conclusion != "success":
        return "not passed"
    return "integration run passed"

old = Target("H", "B1", "M1")
current = Target("H", "B2", "M2")
green = Run("integration", old, "M1", "success")
fresh = Run("integration", current, "M2", "success")

assert assess(old, green) == "integration run passed"
assert assess(current, green) == "stale target"
assert assess(current, replace(fresh, scope="head",
                               actual_checkout="H")) == "not integration evidence"
assert assess(current, replace(fresh, actual_checkout="H")) == "wrong checkout"
assert assess(current, fresh) == "integration run passed"
assert assess(current, replace(fresh, conclusion="failure")) == "failed"
assert assess(current, replace(fresh, conclusion="skipped")) == "not passed"
assert assess(current, replace(fresh, actual_checkout=None)) == "not captured"
print("Eight integration-identity checks passed")
~~~

Expected result: all eight checks pass. A previous successful run on the same head and an older base is stale for the new combination. A run with the current target written in its report but the wrong actual checkout must not support the integration claim. In a real test, also record the evaluated inputs, required cases and observations. A separate repository test demonstrates two non-conflicting changes whose combination changes a required-field outcome. In a local checkout with Git and pytest installed, run `python3 -m pytest -q tests/test_pr_integration_evidence.py` to reproduce the two merge snapshots and the changed result.

**Tooling note, 30 December 2026.** The official [GitHub Actions event documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request) distinguishes the pull request merge ref from the head commit. A workflow may override checkout, so keep the observed revision. The separate [merge group event](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#merge_group) is relevant when a repository uses a [merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue). The prepared example does not replicate the provider's queue, branch protection, or authorization, and does not change site CI.

Now rewrite the claim for C in one sentence: “The validator rejected a missing and a spaces-only customer number and preserved `0042` in the local fixture run on C; the downstream upload was not tested.”

**Architect challenge:** A code-generation agent tested commit A, then changed one line and pushed commit B. Can the PR say “CI passed”? What tests are now stale, and who is authorized to merge?

**Takeaway:** If the code changed after the test, show a new run or name the evidence that is now stale.

The [previous lesson on agent improvement](/labs/ai-ready/video-lessons/self-improving-agents-eval-gates/) shows how to produce this kind of evidence before asking someone to approve an agent change.

**Related:** [Evals and Reliability](/labs/ai-ready/evals-reliability/) · [Build and Operate](/labs/ai-ready/build-operate/) · [Coding Agents Playbook](/labs/ai-ready/coding-agents/).

*Evidence boundary: Tracetoon and Relate features are described by the presenters and public project summaries; they are not independently benchmarked here. The evidence ledger and SAP file example are independent practice exercises. The educational design was agent-reviewed; the recording was not independently rechecked.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-30">2026-12-30</time><span>Put the engineering principle and CI components first. Explain stale integration evidence when the base changes and verify the actual checkout against the intended target. Added a diagram and local integration-evidence exercise.</span></li>
  <li><time datetime="2026-12-27">2026-12-27</time><span>Added a two-copy check for a generator that can mask stale committed output.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the spoken review walkthrough and added a Python exercise that separates stale, partial and contradictory proof from a supported claim.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a spaces-only customer number and a review method that ties each claim to the tested revision.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Turned exact-version test evidence into a practical review record. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
</ul>
