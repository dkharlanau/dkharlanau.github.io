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
last_reviewed: 2026-12-30
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review deterministic checks, contextual review and protected decisions; avoid copying a company-reported automation rate. Original recordings were not independently rechecked; checked current official CI and policy-test documentation and the prepared release-evidence exercise; no live SAP or vendor experiment claimed."
search_intent: "risk based AI review of master data changes"
last_modified_at: 2026-12-30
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

**Principle: let each component make only the kind of decision it can justify.** A program can verify an explicit rule. A language model can help us understand a change in its wider context. An authorized business owner can decide whether a new rule or unresolved risk is acceptable. I would not combine these three responsibilities into a single AI approval.

What exactly are we building when we add an AI reviewer to a data engineering process? We need a description of the proposed change, the rules that govern it, and a way to evaluate the evidence before the change is released.

A rule is a statement about expected behavior. If the rule says that only three action values are allowed, we can write code that compares each input with that list. We call this a deterministic check because the same input and rule will produce the same result. It does not require a large language model.

An LLM has a different job. It can read a proposed change alongside documentation and explain a possible inconsistency. For example, the code might use a new field that another application interprets differently. The model can suggest what to investigate and show the relevant passages. It cannot establish that every downstream system has been checked merely by saying that the change looks safe.

The application around the model, sometimes called a harness, chooses the permitted sources and tools, assembles the context, validates the model response and keeps the findings. The model could return a proposed dependency with the reference that supports it. The harness checks whether the reference really belongs to the retrieved material. It does not grant the model permission to change the business rule or publish the file.

Continuous integration, or CI, is a useful place to run these different checks. It builds and tests a specific version of the changes. A separate release gate reads the evidence from those tasks and checks whether the required conditions have actually been satisfied. A person approves the changes that require human authority. That approval is connected to the exact proposed change, not just a general ticket about the work.

Notice that the gate is ordinary application logic. It should be possible to explain its decision without asking a model why it gave a particular answer. This is a useful arrangement even if we later replace the LLM with another model.

Let's follow a small customer-data update through that architecture. It will help us understand why a green report can mean something quite different from a justified release.

## The blank cell with two meanings

Take a customer record with a delivery setting called Scheduled. We have a simple file format that contains an Action column. In the row for this customer, the action is empty.

There is a misunderstanding between two teams. The business team thinks that an empty action means leave the value as it is. The people developing the loader think it means clear the field so the system uses its default.

The file has the right columns, it uses the expected formats and there are no invalid characters. A schema check passes. That check tells us that the data has the expected shape. It doesn't tell us what the receiving application will do with the empty action.

Before we even talk about AI, I would ask the process owner to clarify the rule. Let's agree for this example that a blank action means keep the existing value. An explicit Clear action removes the value, except on protected records. An explicit Set action can apply an allowed new value. Anything the agreed format doesn't support should be refused.

Now suppose we write a test for the empty action, but use a customer whose existing value is already blank. Both interpretations will produce exactly the same empty field. The test could be green even if the loader does the wrong thing.

We need to choose a starting state where the difference is visible. Set the initial value to Scheduled and apply the blank action. It must remain Scheduled. Apply Clear to an eligible record and it must become empty. On a protected record, Clear must be rejected, and no change should be made.

It's worth testing a successful legitimate action as well as refusals. A program that refuses every request may look very safe in a collection of negative tests and still fail to do its job.

## Give each reviewer a job they can do well

Think about the evidence that becomes available once we run those tests. We can establish that a particular version of the interpreter preserves an existing setting when the action is empty, clears the value in an allowed case and refuses a prohibited clear.

Where does an AI reviewer offer something different? A language model may be able to inspect the change, the procedure documentation and a set of related project files. It might discover that the old documentation gives another meaning to an empty field, or that a downstream report expects a particular action value. That could be a useful finding. I'd want the model to identify the relevant passage or code instead of just saying that it sees a potential risk.

Such a finding is not the same thing as a failing executable test. Sometimes documentation is outdated and the software is correct. Sometimes the documentation is right and the implementation is wrong. The person responsible for the process needs to settle the inconsistency. Then we can represent the agreed behavior in tests.

I would never treat a model's sentence saying all checks passed as a substitute for the recorded output of those checks. Get the actual result from the test runner. Keep the reviewer's suggestions and the evidence from the check program separate.

Now let's place those pieces into the release process. Before the file is released, an application can run a gate. That is a program that checks the required conditions. It determines whether we have the right artifact, the agreed rule version, the required passing results and approval wherever the policy requires it.

The gate isn't there to make the business decision itself. It enforces the decisions the team has already specified, or holds the release when it still needs somebody to act.

Suppose our reviewer identifies a new special case. Certain customers have a delivery condition that should be maintained differently. Even if that is a convincing concern, I wouldn't let the model quietly add an exception to the policy and approve its own change. The owner needs to confirm how the case should work, and the developers need to add a representative test. This is one of the ways a language model can help improve the verification process without becoming the person who authorizes the change.

## The two green reports that should stop you

Let's follow two releases through that gate.

In the first, the team ran the schema check and it passed. Another check, responsible for the protected records, failed to produce a result because the verification service timed out. The status page shows a green schema check, and there is no reported failure from the second one.

Would you allow the release?

I can't establish that the protected-record rule was respected. A check which was never completed is different from a check that ran and found no failures. There should be an explicit unknown or missing-result state, and the gate should hold until it obtains the required evidence.

Now consider the second release. This time the team really ran all the checks, and they passed. Afterwards, a colleague exports a new copy of the update file using the same filename. In this copy the empty action has become an explicit Clear.

The test report is still genuine. It describes the previous file, not the file we are about to release.

A filename is not a stable identity for a set of bytes. One useful way to identify an artifact is a cryptographic hash, a value calculated from its contents. A change in those contents can be detected when we compare a suitable hash. The release gate can check that the bundle about to be sent is the one whose checks actually ran.

The agreed rule also needs a version. Imagine that the action semantics changed after we tested the file. The identical bytes could now have a different effect. A matching artifact hash alone is not enough if the test was based on a different policy.

One practical implementation would keep the tested release bundle with its manifest, containing the identity of the files, version of the agreed behavior, required check observations and the appropriate approval. The release step can compare what it's going to send with that manifest. If the evidence doesn't match, don't treat the old green result as a pass for the new release.

There's still a gap between a legitimate release and the later action against production data. The target record may change while the batch is waiting. The checks on an artifact do not automatically provide the conditional-write protection we discussed in the previous episode. The exact target update must enforce the relevant conditions when it acts.

For an initial trial, I would test the gate itself on four straightforward examples. A valid file with matching results and policy can become eligible when the required approval is present. A required result that is missing must block it. A different file with old passing results must block it. And a changed policy needs new evidence, even if the file hasn't changed.

The exercise in the lesson helps you explore this kind of behavior without a real customer-data deployment. In a production process, the checks need to be connected to the real interpreter, exact release artifact, current policy and actual authorization.

## What was actually covered by the checks?

There is another failure I would investigate before introducing automatic approvals. Even when a report belongs to the right file and rule version, it may describe only part of the work.

Return to our delivery update. This time the file contains two records. On the first, the action is blank and the existing value should be preserved. On the second, the action is Clear. We have already agreed that clearing a protected record is prohibited.

The runner checks the shape of the whole file. It also checks the meaning of the action and the protection rule for the first record. But a filter in the review pipeline accidentally excludes the second record from those checks. The program reports that every test it executed passed. The file has not changed, the policy version is correct, and the approval may be genuine.

What is missing? Not another model opinion. We need evidence for the second record.

Before running the checks, let the application identify all the records and their required checks using an approved policy. In this deliberately small example, there is one schema check for the whole file and two checks for every record: action semantics and record protection. For the two records that gives us five obligations. The report has three passing results, not five. The missing two results cannot be filled by a sentence from the AI reviewer.

This gives us a distinction between expected coverage and observed coverage. Expected coverage is the work we require. Observed coverage tells us which parts were actually evaluated. In a real system, not every rule applies to every record. We should determine whether a rule applies using the agreed policy and the actual properties of the record. A check which is not applicable for a documented reason is different from one which was silently skipped.

Think of a set of seats in a small review room. The policy assigns a seat to each piece of necessary evidence before the results arrive. A passing result occupies only the seat corresponding to its actual record and check. Two copies of the same passing result cannot occupy two different seats. This is more useful to remember than the total number of passing tests.

<figure>
  <img src="/assets/img/articles/ai-review-expected-coverage.svg" alt="Five required evidence slots: file schema, action semantics and protection for record A, action semantics and protection for record B. Three have passing results and two are missing, so the gate holds the release." width="560" height="420" loading="lazy" decoding="async">
  <figcaption>All reported checks can pass while required checks remain missing.</figcaption>
</figure>

The same problem can arise at the level of a CI job. [GitHub's documentation](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-jobs-with-conditions) explains that a job skipped by a condition can still report a successful status for merge protection. This is useful when the job really is irrelevant. For a required business check, however, I would inspect the actual result rather than interpret a green status as proof that an evaluator ran.

How could we implement this? A manifest identifies the candidate, the approved policy, and the expected set of evidence keys. Each result uses the same identities and names the record and the check it evaluated. A gate compares those keys with the expected set. Missing results, duplicates, an unexpected scope and a refused or skipped check have distinct explanations. The result producer must be trusted; accepting a report written by the unreviewed file or by the AI would defeat the purpose.

The important detail is who establishes the expected set. If we build it from the results that happened to arrive, it will always look complete. We must derive it independently from the candidate and approved rules. We should also validate that the candidate itself has unique record identities. Otherwise two rows with the same identifier might collapse into one obligation.

We can start with a Python program to make that comparison explicit. In a larger environment, a policy engine such as [Open Policy Agent](https://www.openpolicyagent.org/docs/policy-testing) can express deterministic rules and test them. A CI runner executes the relevant checks, while the release gate verifies their evidence. Policy test coverage and the candidate's required business checks are related, but measuring which pieces of policy code ran is not the same as proving that every required record was assessed.

I would test both the evaluator and the final gate. Give the gate the complete prepared set, then omit one required check, duplicate another, or replace a result with one for an unrelated record. All three changes should prevent eligibility. That doesn't prove the business rule is right. It proves that the gate refuses a report whose evidence does not meet the requirement we stated.

Now consider the cost of adding another AI reviewer. If it makes long lists of suggestions but nobody can use them to find a real issue, we might create more work for human reviewers. If it consistently finds important inconsistencies that would otherwise be missed, it can be a valuable addition. I'd compare those findings on reviewed cases instead of assuming that more review comments mean a better release.

Keep the central distinction in mind when somebody asks you to approve a change. Which facts do our checks establish? Which questions need interpretation or further evidence? And who owns the decision about the remaining risk?

Once those questions can be answered for the exact release bundle, the green report finally has a clear meaning.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. Explain the difference between a protected-record check that did not run and a full set of passing checks for an older copy of the file. What would you ask the team to do in each case? Where could a read-only AI review help?

<details>
<summary>What to listen for in your answer</summary>
<p>If a required check did not run, run it on the candidate before deciding. If the checked copy differs, rerun all required checks on the exact release copy and current rule. The LLM can point to conflicting instructions, but the owner decides what blank means and the release gate tests the agreed proof.</p>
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

### Try the release gate in Python

Save this as `review_gate.py` and run `python3 review_gate.py` with Python 3.10 or later. No model or account is required. The first file leaves Action blank. The second file keeps the name but changes that row to clear. The exercise compares exact bytes for a small file. In a real pipeline, release the immutable artifact that the checks used; keep the check reports and approval in trusted records. Do not let the file or the model claim its own approval.

~~~python
from dataclasses import dataclass, replace

REQUIRED = {"schema", "protected_records", "action_semantics"}


@dataclass(frozen=True)
class Evidence:
    artifact: bytes
    policy: str
    checks: dict[str, str]


def decide(artifact, policy, report, *, meaning_changed=False,
           unresolved_source=False, owner_approval=None):
    # The caller treats policy, report and approval as trusted records.
    if not policy:
        return "ASK_POLICY_OWNER"
    if (artifact, policy) != (report.artifact, report.policy):
        return "RERUN_ON_THIS_VERSION"
    if any(report.checks.get(name) == "fail" for name in REQUIRED):
        return "BLOCK_FAILED_CHECK"
    if any(report.checks.get(name) != "pass" for name in REQUIRED):
        return "WAIT_FOR_REQUIRED_CHECK"
    if unresolved_source:
        return "REVIEW_CONFLICT"
    if meaning_changed and owner_approval != (artifact, policy):
        return "REVIEW_MEANING_CHANGE"
    return "ELIGIBLE_FOR_RELEASE"


a = b"customer,action\nC-204,\n"
b = b"customer,action\nC-204,clear\n"
all_pass = Evidence(a, "blank-means-keep-v2", {name: "pass" for name in REQUIRED})
p = all_pass.policy
missing = replace(all_pass, checks={"schema": "pass", "action_semantics": "pass"})
skipped = replace(all_pass, checks={**all_pass.checks, "protected_records": "not_run"})
failed = replace(all_pass, checks={**all_pass.checks, "action_semantics": "fail"})

assert decide(a, p, all_pass) == "ELIGIBLE_FOR_RELEASE"
assert decide(a, "", all_pass) == "ASK_POLICY_OWNER"
assert decide(b, p, all_pass) == "RERUN_ON_THIS_VERSION"
assert decide(a, "blank-means-clear-v3", all_pass) == "RERUN_ON_THIS_VERSION"
assert decide(a, p, missing) == "WAIT_FOR_REQUIRED_CHECK"
assert decide(a, p, skipped) == "WAIT_FOR_REQUIRED_CHECK"
assert decide(a, p, failed) == "BLOCK_FAILED_CHECK"
assert decide(a, p, all_pass, unresolved_source=True,
              owner_approval=(a, p)) == "REVIEW_CONFLICT"
assert decide(a, p, all_pass, meaning_changed=True,
              owner_approval=(b, p)) == "REVIEW_MEANING_CHANGE"
assert decide(a, p, all_pass, meaning_changed=True,
              owner_approval=(a, p)) == "ELIGIBLE_FOR_RELEASE"
print("10 gate cases passed; no release performed.")
~~~

**Expected result:** the original file with all required passes is eligible. A changed file or changed policy needs fresh checks. Failed, missing and not-run checks are not eligible. A meaning change needs approval for the exact file and policy; an unresolved source conflict still needs review.

For a failure rehearsal, remove only the check that waits for missing results and rerun the script. The assertion for the missing protected-record check must fail. This exercise tests the gate against prepared reports. It does not validate a CSV loader, authenticate an approver or demonstrate that a model found a real dependency.

A tool such as [GitHub branch protection](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-status-checks-before-merging) can require named checks before a merge. Configure a final check that verifies the presence and outcome of the expected results. The merge checks and the approval to release a particular file are separate controls.

### Check the scope of passing results
{: #check-required-evidence-scope}

Save as `review_coverage.py` and run `python3 review_coverage.py`. This example receives unique record identities from an independent, trusted parsing step and prepared results already bound to the same candidate and approved policy. Every record requires both checks under the chosen example policy. It does not execute a loader, verify report provenance, inspect permissions or approve a real release.

~~~python
from dataclasses import dataclass

CHECKS = ("action_semantics", "protected_records")


@dataclass(frozen=True)
class Result:
    record: str
    check: str
    status: str


def expected_keys(records):
    records = tuple(records)
    if not records or any(not r or r == "@file" for r in records):
        raise ValueError("invalid record identity")
    if len(set(records)) != len(records):
        raise ValueError("duplicate candidate record")
    return {("@file", "schema")} | {
        (record, check) for record in records for check in CHECKS
    }


def evidence_gate(records, results):
    required = expected_keys(records)
    observed = {}
    for result in results:
        key = (result.record, result.check)
        if key not in required:
            return "UNEXPECTED_SCOPE"
        if key in observed:
            return "DUPLICATE_RESULT"
        observed[key] = result.status
    if any(status == "fail" for status in observed.values()):
        return "FAILED_CHECK"
    if any(observed.get(key) != "pass" for key in required):
        return "INCOMPLETE_EVIDENCE"
    return "COVERAGE_COMPLETE"


records = ("A", "B")
complete = [Result(*key, "pass") for key in sorted(expected_keys(records))]
only_a = [r for r in complete if r.record != "B"]
assert len(complete) == 5 and len(only_a) == 3
assert evidence_gate(records, complete) == "COVERAGE_COMPLETE"
assert evidence_gate(records, only_a) == "INCOMPLETE_EVIDENCE"
assert evidence_gate(records, only_a + [only_a[-1]]) == "DUPLICATE_RESULT"
assert evidence_gate(records, complete + [
    Result("C", "protected_records", "pass")
]) == "UNEXPECTED_SCOPE"
assert evidence_gate(records, [
    Result(r.record, r.check, "skipped") if r.record == "B" else r
    for r in complete
]) == "INCOMPLETE_EVIDENCE"
assert evidence_gate(records, [
    Result(r.record, r.check, "fail") if r.record == "B" else r
    for r in complete
]) == "FAILED_CHECK"
print("Seven coverage checks passed; no release performed.")
~~~

A complete evidence set is only one input to the earlier release gate. The real pipeline must also authenticate the checked artifact, rule revision, result producer and required approval. A complete set of passing results does not prove the policy covers every real-world risk.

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
  <li><time datetime="2026-12-30">2026-12-30</time><span>Explained deterministic rules, LLM review, harness and release authority before the case; added an independently enumerated evidence-coverage example, diagram and executable check.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rebuilt the spoken case and added a Python release gate for the exact file, policy, required check results and protected approval.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson to separate a valid file, an agreed business rule, a check that did not run and evidence for the exact release file.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a blank-cell example to show what code can check and what the process owner must decide.</span></li>
</ul>
