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
last_modified_at: 2026-12-19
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

**Principle: release only what you can tie to the actual file, the agreed rule, and the checks that ran.** A passing report is useful only if it answers the right question about the thing you are about to release.

## The blank cell with two meanings

Alex looks after a customer update file. The business has added an Action column so an operator can tell the receiving system what to do with each field. One row already has a delivery rule called “Scheduled.” The new file leaves its Action cell empty. Take a moment and decide what you expect the system to do with that row.

The team that prepares the file reads the blank as “leave the delivery rule alone.” The team that built the loader reads it as “clear the field and let the default take over.” The file opens. The columns are in the right order. Even the schema check passes. A schema is the contract for the shape of the data: the columns you expect and the kinds of values they can hold. A passing shape check does not settle what a blank is supposed to *do*.

I would put one row in front of the person who owns the process. Do they want the target to keep “Scheduled,” or do they want to remove it? For our case, the owner chooses a rule: blank keeps the current value; removing it requires an explicit “clear” action, and that action is not allowed on a protected record. Another team might decide that an empty action is invalid. Either policy can be reasonable. What matters is that the team can predict the outcome of the same row before opening the release file.

## Give each reviewer a job they can do well

Once the policy is agreed, give the repeatable checks to a program. Check the columns. Run a sample through the actual loader or the code that interprets the file. Confirm that blank keeps “Scheduled,” that an explicit clear works on an eligible row, and that the same clear is rejected on a protected row. These checks answer different questions. A valid header does not prove protected records are safe, and a check that rejects every clear can pass the protected example while breaking ordinary work.

Where would I use an LLM, a large language model? A read-only review tool can look at the file changes and the relevant instructions, then point Alex to the exact places that disagree. It might also notice that a ticket mentions a downstream report that was not listed in the change. The model returns a finding and its sources. It does not run the mandatory checks merely by describing them, and it does not decide which definition the business should adopt. If it finds a conflict, show the source text and the question the owner needs to answer. If the written policy is short and clear, start with code and a human review. A second reader only helps if it can find evidence the first one missed.

Now picture the release gate. It is a small program between the reviewed work and the step that makes it available. A build or release job calls it with the exact file, the version of the decision rule, the actual check results, and any required approval. It replies “eligible,” “wait for a check,” or “hold for review,” with a reason you can act on. That separates the person or software offering advice from the component responsible for admitting the change.

## The two green reports that should stop you

The first report is for the right file. The schema check passed, but the service that checks protected records timed out. There is no failing assertion, so the dashboard looks calm. Would you let it through? I would not. “Failed” means the check found a problem. “Did not run” means we still do not know. The first needs a fix to the input. The second needs the check to run on that input. If a tool reports incomplete results, the release gate must be able to tell.

The second report has all the required successes. After the run, someone exports a new copy under the same name. The new file says “clear” where the earlier file had a blank. The successful report is still good evidence about the earlier file. It says nothing about the later one. I would keep the checked bundle fixed, tie the results to that version and release that same bundle. An approval for different bytes, or for the same bytes interpreted under a changed policy, sends us back for a fresh check.

Compare this with the previous lesson. There, the target database asked whether one row was still in the state somebody approved. Here, the delivery process asks whether it has the right proof for the file and rule it wants to release. Passing this gate does not make the target current. Both checks can matter on the same day.

I would pilot this with a few known cases before introducing an AI reviewer. Count the dangerous changes that got through and the valid changes that were blocked, separately. Then measure how long the team took to reach a sound decision. If an AI comment adds reading time without finding useful gaps, leave it out. If it consistently provides a reference the team missed, keep it in the review step, not in the approval role.

The line I would use in a release review is **same file, same rule, required checks**. If we cannot answer one of those questions, we know what evidence to get before we press the button.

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
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rebuilt the spoken case and added a Python release gate for the exact file, policy, required check results and protected approval.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson to separate a valid file, an agreed business rule, a check that did not run and evidence for the exact release file.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a blank-cell example to show what code can check and what the process owner must decide.</span></li>
</ul>
