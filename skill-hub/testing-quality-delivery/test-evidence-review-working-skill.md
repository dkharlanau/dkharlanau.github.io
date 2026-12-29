---
topics: ["testing-quality-delivery", "test-evidence-review"]
layout: default
title: "Test Evidence Review Working Skill"
description: "Check a test result against its stated goal. Match the inputs, expected outcome and observed behavior to evidence a reviewer can reproduce."
permalink: /skill-hub/testing-quality-delivery/test-evidence-review-working-skill/
last_modified_at: 2026-12-25
status: reviewed
verified: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/testing-quality-delivery/">Testing, QA, and Delivery Validation</a></li>
    <li aria-current="page">Test Evidence Review</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <p class="eyebrow">Skill Hub — Testing, QA, and Delivery Validation</p>
  <h1>Test Evidence Review Working Skill</h1>
  <p class="lead">Produce a Test Evidence Review Report that confirms executed test results are complete, accurate, traceable to requirements, and credible enough for audit and release decisions.</p>

  <section>
    <h2 id="listen-claim-execution-observation-decision">Listen: what does a test result actually prove?</h2>
    <p>The principle for reviewing test evidence is that a pass belongs to a particular claim, a particular execution and a particular observed result. A screenshot on its own is not a pass. It becomes evidence only when we know what it shows, how it relates to the test we intended to perform, and whether the observed behaviour actually satisfies that test.</p>
    <p>Imagine an enterprise project changing the distribution of a customer&#x27;s delivery priority from a master data system to SAP S/4HANA. The business has approved a rule: if a customer in sales organisation A changes from normal to urgent delivery, the corresponding customer sales record in the receiving system must reflect that change within five minutes. Changes for another sales organisation must remain unaffected. This sounds like a small requirement. A tester takes a screenshot of the interface monitor showing a successful message, attaches it to a test case and marks the case passed. Would you accept the result?</p>
    <p>I would want to know more. Perhaps the message is for another customer. Perhaps the new priority was already present in the receiving system before the test began. Perhaps the receiving program completed normally but updated the wrong sales organisation. Or perhaps the test was executed against yesterday&#x27;s code, before the latest transport was imported. Every one of these situations can produce a green screen. None gives us the evidence we need for the specific requirement.</p>
    <h3>Start with the claim, not the attachment</h3>
    <p>Let us make the requirement concrete. Customer C100, sales organisation A, initially has normal priority. Customer C100 in sales organisation B has its own existing value. The approved operation changes only the target sales record for organisation A. The evidence needs to show the relevant initial values, the authorised source change, the transfer identity, the receiving operation and the actual target state. The five-minute deadline starts from the agreed source commit point and ends when the correct target value is observable at the defined business observation point.</p>
    <p>There are actually three different checks hidden inside this requirement. The first is correctness: the new value appears in the right customer record and organisational scope. The second is timeliness: the correct result becomes available within the agreed deadline. The third is isolation: the unrelated sales record remains unchanged. If we only verify the status of an interface message, we have not tested the entire requirement.</p>
    <p>Write the expected results before running the test. For example, organisation A must become urgent, organisation B must retain normal, and the correct value must be visible within five minutes of the recorded source commit. Specify what happens if the interface cannot complete the operation during the allowed window. The requirement might apply only under declared healthy-system conditions, with a separate test for retry and recovery. We should not change the expected result after seeing the actual one simply to make a test pass.</p>
    <p>A traceability matrix connects requirements with test cases. It helps us ask whether every agreed behaviour has been addressed. But there is a second connection: the case must point to an actual execution. A requirement link and a green test-plan row are not enough. Create an execution identifier for each run, including the case revision, target release or deployed version, environment, test data references, start time and relevant observation times. Record the actual result and the supporting evidence against that execution. The ISTQB Foundation Level syllabus describes traceability between the test basis and test work products; this is one way to apply that principle in an integration project.</p>
    <h3>Follow the business change through its boundaries</h3>
    <p>The source may tell us a master data change has been saved successfully. That is the first observation. We need to identify the committed change, not just the customer number, because the same customer may change more than once. Then follow the relevant distribution operation into the integration layer. Its logs can show the source message, correlation reference, transformation and transmission result. The receiver provides a separate processing result. Finally, inspect the appropriate target business record and its organisational key.</p>
    <p>Some SAP integrations use IDocs, or intermediate documents. In the standard inbound processing context, SAP describes status fifty-three as successful application posting and fifty-one as an application error. These are useful observations for that boundary. They do not independently establish that every intended field has the correct value, that a subsequent downstream system received it, or that a particular timing requirement was met. For a web service or event-driven integration, the same principle applies. An HTTP success, broker acknowledgement or successful integration flow can be useful without proving the business outcome in the target application.</p>
    <p>A practical evidence review follows a chain. Which source version did we change? Which message or operation represents that version? Which application result relates to it? Which business record was affected, and which values did we observe? Where does the chain stop? If a link is missing, the reliable conclusion is about the last proven boundary, not the next one that we hope is correct.</p>
    <p>The distinction matters when the target already contains the expected value. Suppose the priority is urgent in both the source and target at the start of the test. The tester performs an update and sees urgent afterwards, but no new target change can be shown. The observed value alone does not establish that the operation worked. In a controlled test, choose an initial state that differs from the expected state, or use a reliable operation-specific application record or version evidence to connect the result to the intended change. If we cannot establish that connection, the outcome remains unproven.</p>
    <p>That rule becomes especially important for automated comparisons. A script may report that twenty thousand source and target values match. This can be valuable for reconciliation. It does not automatically demonstrate that today&#x27;s delta operation successfully delivered those values. Static agreement and successful propagation are separate questions. Test both if the release requires both.</p>
    <h3>Know which environment and version were actually tested</h3>
    <p>Imagine the developer fixes an error in the mapping. The first test ran against build one, and the actual correction is in build two. The tester finds an attractive screenshot from the earlier execution. It shows the correct field value. If the declared case is testing build two, that screenshot belongs to the wrong execution. Even when the values look right, it is not valid evidence for this release.</p>
    <p>In continuous integration, a run identifier and commit SHA can connect a test result to the software source version. In an SAP change project, we often need additional context. Record the relevant imported transports, the system and client, configuration or mapping versions, and the test data setup. A code revision alone may not describe the runtime that we actually used. A configuration value or the failure of a transport import can change the result without changing the source code in a repository.</p>
    <p>Also distinguish execution time, observed event time and when a file was saved or exported. An export may legitimately occur the next day if it contains a reliable record of yesterday&#x27;s test. Conversely, a screenshot captured during the correct meeting can show an old document. Do not accept evidence just because its file timestamp falls within the test window, and do not reject an export merely because it was prepared later. Verify the event identity and actual observation time against the expected run. For a distributed system, account for time zones, clock differences and measurement accuracy, especially where the requirement is close to a timing boundary.</p>
    <p>There is another useful distinction here. Tests can be run, yet the evidence may be missing. They can fail and have perfectly adequate evidence. They can pass according to the tester but remain unverified from the reviewer&#x27;s point of view. Keep execution status, observed outcome and evidence review status separate. Missing evidence is not proof that nobody performed a test; it is a reason not to count the result as a verified pass. A well-documented business failure is valuable information, not a poor evidence package.</p>
    <h3>Review the failed example and its correction</h3>
    <p>A valid defect retest connects the original failure to a correction and a new execution on the relevant version. Suppose the first run changed organisation A and unintentionally cleared the value in organisation B. The fix corrects the update scope. The retest uses equivalent initial data, triggers the same relevant operation and checks both organisations. We record the original error, the change or transport that addresses it, the new evidence, and related regression tests. A screenshot of the corrected value in organisation A without the isolation check does not prove that the original issue is resolved.</p>
    <p>Sometimes the initial bug was reported without complete evidence, or the original version is no longer available. The team should not fabricate a before screenshot. We can document the original report and its limitations, reproduce the reported behaviour on an appropriate version if feasible, and execute a targeted test of the proposed correction. If that cannot establish the claimed fix, be explicit about the remaining uncertainty. The decision about accepting the risk belongs to the authorised quality process.</p>
    <p>For a larger programme, I would put the evidence record in a test management repository or a controlled document store. Capture structured identifiers in a manifest and link to the underlying logs, screenshots or records. Use machine-readable assertions for values, scope and timings when possible. A manual screenshot is useful for some user-interface behaviours; structured extraction can be more reliable when thousands of business records need to be compared. A checksum can help detect a changed file, but cannot prove that the original observation was true. Preserve both appropriate provenance and access controls. Do not publish customer information or unrestricted technical logs as proof of expertise.</p>
    <p>An AI assistant can help inspect the relationships between test cases and evidence, find missing attachments, highlight inconsistent identifiers, and summarise a failure for a reviewer. It can even propose an additional negative test. But we should not let a language model infer a pass from a persuasive description, fill in missing timestamps or sign on behalf of the QA owner. Use deterministic checks for exact identifiers, expected values and numeric limits, and send ambiguous results to an accountable reviewer. Restrict the assistant to the evidence it is allowed to read. A report is not a new source of truth merely because it is written in professional language.</p>
    <h3>Turn evidence into a release decision</h3>
    <p>Suppose a test cycle contains one hundred mandatory scenarios. Ninety-five are supported by evidence of correct behaviour, three have reliable evidence of failure and two have unresolved evidence gaps. We can report a verified pass count of ninety-five out of one hundred planned scenarios, alongside the failed and unverified counts. We must not remove the evidence gaps from the denominator simply to advertise a better percentage. The release decision considers the actual severity, scope, required coverage and approved exceptions. A small number of critical failures can be more important than a large number of passing low-risk tests.</p>
    <p>I would use the report to make three things clear to the release owner: what was demonstrated, what was demonstrated to be wrong, and what remains unknown. If a critical result is unproven, either obtain reliable evidence through a targeted re-execution or follow the decision process for a properly documented exception. A waiver is not a passing test. Retain the scope, expiry and authorised acceptance of the risk separately, and do not allow an evidence reviewer to invent approval. In regulated environments, the organisation may require additional validation, signatures and retention controls. This working method does not replace them.</p>
    <p>The memory cue is claim, execution, observation, decision. Can you trace the requirement to the exact test, the test to the actual observation, and the observation to the conclusion that it supports? Can you explain which business effects remain unproven? If you can do that, an evidence review becomes an architectural and delivery skill rather than an administrative collection of screenshots.</p>
  </section>

  <section>
    <h2 id="after-listening-evidence-binding">After listening: bind the evidence to its execution</h2>
    <p>Prepare a test for a single customer with two sales areas. Define the initial state, changed value, untouched scope, source commit, target observation, deployed version and deadline before execution. The following Python 3 fixture models a small, declared test contract. It does not authenticate records or call a real SAP system. The Boolean attribution flag represents the result of separately verified operation-specific evidence; it is not itself proof.</p>
    <p>Save as <code>test_evidence.py</code> and run <code>python3 test_evidence.py</code>.</p>
    <pre><code class="language-python">from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Case:
    id: str = &quot;TC-01&quot;
    version: int = 2
    requirement: str = &quot;R-01&quot;
    execution: str = &quot;run-23&quot;
    environment: str = &quot;QA-100&quot;
    release: str = &quot;release-2&quot;
    operation: str = &quot;change-23&quot;
    commit_time: int = 100
    deadline: int = 300
    customer: str = &quot;C100&quot;

@dataclass(frozen=True)
class Evidence:
    case: str = &quot;TC-01&quot;
    version: int = 2
    requirement: str = &quot;R-01&quot;
    execution: str = &quot;run-23&quot;
    environment: str = &quot;QA-100&quot;
    release: str = &quot;release-2&quot;
    operation: str = &quot;change-23&quot;
    customer: str = &quot;C100&quot;
    source_commit: int = 100
    target_observed: int = 320
    exported: int = 900
    attributed: bool = True
    before_a: str = &quot;normal&quot;
    after_a: str = &quot;urgent&quot;
    before_b: str = &quot;normal&quot;
    after_b: str = &quot;normal&quot;
    inbound_status: int = 53

def review(case, evidence):
    if evidence is None:
        return &quot;unverified&quot;
    bindings = [(&quot;id&quot;, &quot;case&quot;), (&quot;version&quot;, &quot;version&quot;),
                (&quot;requirement&quot;, &quot;requirement&quot;), (&quot;execution&quot;, &quot;execution&quot;),
                (&quot;environment&quot;, &quot;environment&quot;), (&quot;release&quot;, &quot;release&quot;),
                (&quot;operation&quot;, &quot;operation&quot;), (&quot;customer&quot;, &quot;customer&quot;),
                (&quot;commit_time&quot;, &quot;source_commit&quot;)]
    if any(getattr(case, a) != getattr(evidence, b) for a, b in bindings):
        return &quot;unverified&quot;
    if (not evidence.attributed or evidence.before_a != &quot;normal&quot;
        or evidence.before_b != &quot;normal&quot; or evidence.target_observed &lt; case.commit_time
        or evidence.exported &lt; evidence.target_observed):
        return &quot;unverified&quot;
    if (evidence.after_a != &quot;urgent&quot; or evidence.after_b != evidence.before_b
        or evidence.inbound_status != 53
        or evidence.target_observed - case.commit_time &gt; case.deadline):
        return &quot;verified failure&quot;
    return &quot;verified pass&quot;

c, e = Case(), Evidence()
assert review(c, e) == &quot;verified pass&quot;
assert review(c, None) == &quot;unverified&quot;
for name, bad in [(&quot;case&quot;, &quot;TC-02&quot;), (&quot;version&quot;, 1), (&quot;requirement&quot;, &quot;R-02&quot;),
                  (&quot;execution&quot;, &quot;run-22&quot;), (&quot;environment&quot;, &quot;QA-200&quot;),
                  (&quot;release&quot;, &quot;release-1&quot;), (&quot;operation&quot;, &quot;change-22&quot;),
                  (&quot;customer&quot;, &quot;C200&quot;), (&quot;source_commit&quot;, 99)]:
    assert review(c, replace(e, **{name: bad})) == &quot;unverified&quot;
assert review(c, replace(e, attributed=False)) == &quot;unverified&quot;
assert review(c, replace(e, before_a=&quot;urgent&quot;)) == &quot;unverified&quot;
assert review(c, replace(e, before_b=&quot;urgent&quot;)) == &quot;unverified&quot;
assert review(c, replace(e, target_observed=99)) == &quot;unverified&quot;
assert review(c, replace(e, exported=319)) == &quot;unverified&quot;
assert review(c, replace(e, exported=86400)) == &quot;verified pass&quot;
assert review(c, replace(e, after_a=&quot;normal&quot;)) == &quot;verified failure&quot;
assert review(c, replace(e, after_b=&quot;urgent&quot;)) == &quot;verified failure&quot;
assert review(c, replace(e, inbound_status=51)) == &quot;verified failure&quot;
assert review(c, replace(e, target_observed=400)) == &quot;verified pass&quot;
assert review(c, replace(e, target_observed=401)) == &quot;verified failure&quot;
assert review(c, replace(e, after_a=&quot;normal&quot;, inbound_status=53)) == &quot;verified failure&quot;

def tally(planned, outcomes):
    if len(planned) != len(set(planned)) or not set(outcomes) &lt;= set(planned):
        raise ValueError(&quot;unexpected or duplicate case identity&quot;)
    return {k: sum(outcomes.get(case, &quot;unverified&quot;) == k for case in planned)
            for k in (&quot;verified pass&quot;, &quot;verified failure&quot;, &quot;unverified&quot;)}

assert tally([&quot;a&quot;, &quot;b&quot;, &quot;c&quot;], {&quot;a&quot;: &quot;verified pass&quot;, &quot;b&quot;: &quot;verified failure&quot;}) == {
    &quot;verified pass&quot;: 1, &quot;verified failure&quot;: 1, &quot;unverified&quot;: 1}
try:
    tally([&quot;a&quot;], {&quot;b&quot;: &quot;verified pass&quot;})
except ValueError:
    pass
else:
    raise AssertionError(&quot;unexpected case accepted&quot;)
print(&quot;25 illustrative evidence checks passed&quot;)
</code></pre>
    <p>Expected: 25 illustrative evidence checks passed. Missing or mismatched evidence is unverified. A valid observation of an incorrect business value is a verified failure, even with inbound status 53. An export prepared later can be valid, and an observation at the exact deadline passes. A release report counts all planned scenarios, including the unverified ones. The checks model only the specified case; they do not establish production timing, authenticity, security, SAP configuration or regulatory compliance.</p>
    <h3>Further reading</h3>
    <ul>
      <li><a href="https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf">ISTQB Foundation Level syllabus 4.0.1</a> — test work products, traceability and test completion.</li>
      <li><a href="https://help.sap.com/docs/ABAP_PLATFORM_NEW/166400f6be7b46e8adc6b90fd20f3516/4d5a541da3d8230ae10000000a15822b.html">SAP Help: inbound processing status notes</a> — application processing result.</li>
    </ul>
  </section>

  <section>
    <h2>What this skill is for</h2>
    <p>Test execution produces evidence: screenshots, logs, IDoc numbers, order numbers, and status records. These observations may establish a test outcome when they are attributable to the intended execution and compared with its expected result. However, evidence is often incomplete, inconsistent, or untraceable. Screenshots are missing. Test cases are marked "passed" without evidence. Expected results are not stated. Defects are linked to the wrong requirement. This skill reviews the test evidence systematically to ensure it is complete, accurate, traceable, and credible. The output is a Test Evidence Review Report that identifies gaps, requests corrections, and records the reviewer’s scoped assessment for the authorised QA and audit process.</p>
  </section>

  <section>
    <h2>When to use this skill</h2>
    <ul>
      <li>Test execution has finished and the evidence must be reviewed before QA sign-off.</li>
      <li>An audit or compliance review requires evidence that testing was performed and documented.</li>
      <li>Test cases are marked passed but the evidence is missing, vague, or inconsistent.</li>
      <li>A defect was found during testing and the evidence does not clearly show the failure and the retest.</li>
      <li>The project lead suspects that test results were padded or that failed cases were marked passed without proper resolution.</li>
      <li>Test evidence must be handed over to operations or support as part of the release documentation.</li>
    </ul>
  </section>

  <section>
    <h2>Real work situations</h2>

    <h3>Missing screenshots in a regulatory audit</h3>
    <p>A pharmaceutical company requires documented evidence for every validated SAP change. The test team executed 50 cases and marked them all passed. The evidence review discovers that 12 cases have no screenshots, 5 screenshots show a different system client than the test environment, and 3 cases have no traceability to requirements. The review must request the missing evidence, verify the client consistency, and add the requirement links before the audit. Without review, there is a risk that the audit or release cannot establish the required evidence. The counts are illustrative, not a reported audit.</p>

    <h3>Inconsistent IDoc status evidence</h3>
    <p>A test case verifies that customer IDocs process successfully within five minutes. The evidence shows the IDoc number and a status 53 screenshot, but the timestamp on the screenshot is from a different day than the test execution date. The review must flag the inconsistency, request the correct evidence, and verify the actual processing time. Without review, the five-minute claim is unverified. Determine which execution the screenshot refers to and measure from the agreed start to the correct business outcome.</p>

    <h3>Defect retest without before-and-after evidence</h3>
    <p>A defect in the pricing procedure was fixed and retested. The test case is marked passed, but the evidence only shows the after-fix screenshot. The review connects the original failure report, the relevant correction and the post-fix execution. If original evidence is unavailable, document that limitation and reproduce the issue where feasible. Otherwise the claimed resolution may remain unproven.</p>
  </section>

  <section>
    <h2>Inputs required</h2>
    <ul>
      <li>Test Case Document with planned cases, expected results, and traceability links.</li>
      <li>Test execution log or report showing which cases were executed, by whom, and when.</li>
      <li>Test evidence attachments: screenshots, logs, documents, IDoc numbers, order numbers, and report outputs.</li>
      <li>Defect log showing defects found, their status, and retest evidence.</li>
      <li>Traceability matrix showing requirements mapped to test cases and defects.</li>
      <li>Environment configuration records showing which system and client were used for each test.</li>
      <li>Review criteria from the QA policy or regulatory standard defining what evidence is required.</li>
    </ul>
  </section>

  <section>
    <h2>Questions to ask</h2>
    <ul>
      <li>Does every executed test case have evidence attached, and does the evidence match the case description?</li>
      <li>Does the evidence show the system identifier (client, URL, environment) used for the test?</li>
      <li>Does the evidence include the expected result, the actual result, and a clear indication of pass or fail?</li>
      <li>Are dates and timestamps in the evidence consistent with the test execution schedule?</li>
      <li>For failed cases, is there evidence of the failure, the defect report, and the retest after fix?</li>
      <li>Does every case trace to a requirement, and does every defect trace to a case and a requirement?</li>
      <li>Is the evidence readable, complete, and stored in a location that is accessible for audit?</li>
      <li>Are there cases that were marked passed but the evidence is missing, ambiguous, or from a different test?</li>
    </ul>
  </section>

  <section>
    <h2>Working method</h2>
    <ol>
      <li><strong>Gather the evidence package.</strong> Collect all test execution reports, evidence attachments, defect logs, and traceability matrices. Ensure the package is complete and versioned.</li>
      <li><strong>Verify evidence completeness.</strong> For every test case marked as executed, check that evidence is present. If a case is missing evidence, flag it as "evidence gap" and request the tester to provide it.</li>
      <li><strong>Verify evidence accuracy.</strong> Check that the evidence matches the test case description. For example, if the case tests a credit block, the evidence must show the blocked order, not a successful order. If the case tests business propagation through IDoc processing, trace the operation, relevant status and actual target result. Mismatches are flagged as "evidence mismatch."</li>
      <li><strong>Verify environment consistency.</strong> Check that the system, client, URL, or environment name visible in the evidence matches the approved test environment. Evidence from a different environment cannot establish the declared run unless an authorised test design explicitly includes that environment.</li>
      <li><strong>Verify traceability.</strong> Confirm that every test case links to a requirement and that every defect links to a test case and a requirement. Orphan evidence (cases with no requirement, defects with no case) is flagged as "traceability gap."</li>
      <li><strong>Verify defect closure evidence.</strong> For each closed defect, check the original report, correction version and targeted retest. Document unavailable original evidence and any unresolved reproduction or attribution gap; do not fabricate a failure record.</li>
      <li><strong>Verify timestamp consistency.</strong> Check that dates and timestamps in the evidence are consistent with the test execution schedule. An export may be created later; investigate actual observation times inconsistent with the claimed execution and preserve the attribution.</li>
      <li><strong>Document findings in the review report.</strong> Use the template below. For each finding, state the case ID, the finding type (gap, mismatch, traceability, closure, timestamp), the severity, and the required correction.</li>
      <li><strong>Request corrections.</strong> Send the report to the test lead or tester with a deadline for corrections. Re-review the corrected evidence before finalizing the report.</li>
      <li><strong>Certify the evidence package.</strong> Once all findings are resolved, produce a final Test Evidence Review Report that certifies the evidence as complete, accurate, and traceable. Include the reviewer name, date, and scope of the certification.</li>
    </ol>
  </section>

  <section>
    <h2>Decision rules</h2>
    <ul>
      <li>If a test case has no attributable evidence, mark its outcome unverified. Preserve the reported execution status separately; missing evidence does not prove it was never executed.</li>
      <li>If evidence is from a different environment than the approved test scope, flag the mismatch and request attributable evidence or re-execution.</li>
      <li>If a defect is closed without retest evidence, reopen the defect and require retest evidence before closing it again.</li>
      <li>If evidence is ambiguous, leave the outcome unverified until the relevant observation and identity are established.</li>
      <li>Distinguish event and observation times from file creation or export times. Accept a later export only when its contents reliably bind to the intended execution; investigate disagreements regardless of their magnitude.</li>
      <li>If the traceability matrix is missing or incomplete, require it to be updated before the evidence is certified.</li>
      <li>If all findings are resolved and the evidence package is complete, the package is certified for QA sign-off and audit.</li>
    </ul>
  </section>

  <section>
    <h2>Deliverables</h2>
    <ul>
      <li><strong>Test Evidence Review Report</strong> — Per test cycle or per release. Contains findings, corrections requested, and certification status. See template below.</li>
      <li><strong>Corrected Evidence Package</strong> — Updated evidence attachments that address all findings.</li>
      <li><strong>Certification Statement</strong> — Formal statement that the evidence package is complete, accurate, and traceable, signed by the reviewer.</li>
    </ul>
  </section>

  <section>
    <h2>Templates</h2>

    <h3>Test Evidence Review Report (compact)</h3>
    <pre><code>---
artifact: Test Evidence Review Report
cycle: &lt;Test cycle or release&gt;
reviewer: &lt;Name&gt;
date: &lt;YYYY-MM-DD&gt;
---

## Scope
- Test cases reviewed: &lt;count&gt;
- Evidence items reviewed: &lt;count&gt;
- Defects reviewed: &lt;count&gt;
- Requirements traced: &lt;count&gt;

## Findings
| Case ID | Finding Type | Severity | Description | Required Correction | Status |
|---------|--------------|----------|-------------|---------------------|--------|
| TC-001 | Evidence gap | High | No screenshot attached | Provide attributable observation of saved order | Open |
| TC-002 | Mismatch | Medium | Screenshot shows different material than case specifies | Re-execute with correct material or separately approve a changed test definition | Open |
| TC-003 | Traceability | High | Case not linked to any requirement | Link to REQ-003 and update matrix | Open |
| TC-004 | Closure | High | Defect DEF-001 closed without retest evidence | Provide attributable retest and obtain authorised closure | Open |
| TC-005 | Timestamp | Low | Later export; operation identity and observation time verified | Accept with note | Closed |

## Summary
- Findings open: &lt;count&gt;
- Findings closed: &lt;count&gt;
- Evidence package status: Not certified / Not certified — corrections pending / Certified

## Certification
- **Status:** Not certified / Certified
- **Scope:** Evidence package for cycle &lt;name&gt;
- **Certified by:** ___________________ Date: _________
</code></pre>
  </section>

  <section>
    <h2>Quality checklist</h2>
    <ul>
      <li>Every executed test case has evidence that is present, readable, and matches the case description.</li>
      <li>Evidence is from the approved test environment, not from production or an unapproved system.</li>
      <li>Every case traces to a requirement, and every defect traces to a case and a requirement.</li>
      <li>Every closed defect has a traceable original report, correction and retest, with evidence limitations documented.</li>
      <li>Timestamps in evidence are consistent with the test execution schedule.</li>
      <li>The review report documents every finding with a type, severity, and required correction.</li>
      <li>All findings are resolved before the evidence package is certified.</li>
      <li>The certification statement is signed, dated, and scoped to a specific test cycle or release.</li>
    </ul>
  </section>

  <section>
    <h2>Common mistakes</h2>
    <ul>
      <li><strong>Accepting test results without reviewing evidence.</strong> Consequence: cases are marked passed with no proof. The evidence may not support audit or release approval.</li>
      <li><strong>Ignoring environment mismatches in evidence.</strong> Consequence: evidence from production or a different client is accepted as valid. The test does not actually prove the change works in the target environment.</li>
      <li><strong>Allowing defect closure without retest evidence.</strong> Consequence: defects are assumed fixed but were never verified. The original defect may recur, causing rework.</li>
      <li><strong>Reviewing evidence only for failed cases.</strong> Consequence: passed cases with missing or incorrect evidence are overlooked, and the pass rate is inflated. The coverage claim is false.</li>
      <li><strong>Storing evidence in inaccessible locations.</strong> Consequence: when the audit or support team needs the evidence, it cannot be found. The certification is meaningless if the package is lost.</li>
    </ul>
  </section>

  <section>
    <h2>Weak output vs Strong output</h2>

    <h3>Weak output</h3>
    <p>A simple confirmation: "All test cases have been executed and passed. Evidence is attached in the shared folder. No issues found." No review of individual evidence items, no traceability check, no environment verification, no defect closure verification, no findings, no certification.</p>
    <p><strong>Why it fails:</strong> It is not a review; it is a statement of trust. If evidence is missing, mismatched, or from the wrong environment, the confirmation is false. It cannot be used in an audit or a retrospective. It provides no basis for improvement.</p>

    <h3>Strong output</h3>
    <pre><code>---
artifact: Test Evidence Review Report
cycle: UAT Wave 2
reviewer: &lt;Example reviewer role&gt;
date: &lt;Example date&gt;
---

## Scope
- Test cases reviewed: 45
- Evidence items reviewed: 45
- Defects reviewed: 5
- Requirements traced: 12

## Findings
| Case ID | Finding Type | Severity | Description | Required Correction | Status |
|---------|--------------|----------|-------------|---------------------|--------|
| TC-001 | Evidence gap | High | No screenshot of saved order | Provide attributable evidence | Open |
| TC-002 | Mismatch | Medium | Screenshot shows material M-002 instead of M-001 | Re-execute with M-001 | Open |
| TC-003 | Traceability | High | Not linked to requirement | Link to REQ-003 | Open |
| DEF-001 | Closure | High | Closed without retest evidence | Provide retest screenshot | Open |
| TC-005 | Timestamp | Low | Exported later; actual observation bound to run | Accept with note | Closed |

## Summary
- Findings open: 4
- Findings closed: 1
- Status: Not certified — corrections pending

## Certification
- **Status:** Not certified — corrections pending
- **Scope:** UAT Wave 2 evidence package
- **Certified by:** Not signed — example only
</code></pre>
  </section>

  <section>
    <h2>Agent instructions</h2>

    <h3>AI Prompt Pattern</h3>
    <p><strong>Role:</strong> Test evidence reviewer for an enterprise SAP project.</p>
    <p><strong>Context:</strong> You have test execution reports, evidence attachments, defect logs, and a traceability matrix. You need to produce a Test Evidence Review Report that verifies completeness, accuracy, traceability, and environment consistency.</p>
    <p><strong>Task:</strong> Review every executed case for evidence presence and accuracy. Verify environment consistency. Verify traceability. Verify defect closure evidence. Document findings and request corrections. Prepare the scoped report for authorised human review; do not certify or approve a release on behalf of the reviewer.</p>
    <p><strong>Output format:</strong> Test Evidence Review Report in Markdown, using the compact template with a findings table and a certification section.</p>

    <ul>
      <li><strong>Never certify an evidence package without reviewing every executed case.</strong> A sampling approach is acceptable only if the sampling method is documented and approved; otherwise, review every case.</li>
      <li><strong>Always flag evidence outside the approved test environment.</strong> Evidence from production or a different client does not prove the change works in the target environment.</li>
      <li><strong>Always require retest evidence for closed defects.</strong> Connect the reported failure, correction and post-fix execution. Flag unavailable original evidence and unresolved risks instead of inventing a record.</li>
      <li><strong>Always verify traceability.</strong> Orphan cases and orphan defects are gaps that must be fixed before certification.</li>
      <li><strong>Always document findings with severity and required corrections.</strong> Vague findings like "check evidence" are not actionable.</li>
      <li><strong>Do not invent evidence, timestamps, or traceability links.</strong> Use the inputs provided. If inputs are missing, flag the gap as a finding.</li>
      <li><strong>Link to Atlas diagnostics</strong> when findings touch SAP-specific evidence. For example, IDoc status evidence should be evaluated against <a href="/atlas/diagnostics/sap-idoc-status-diagnostics/">SAP IDoc Status Diagnostics</a> for correct status codes.</li>
    </ul>
  </section>

  <section>
    <h2>Related skills</h2>
    <ul>
      <li><a href="/skill-hub/testing-quality-delivery/test-case-design-working-skill/">Test Case Design</a> — Provides the cases and expected results that evidence must match.</li>
      <li><a href="/skill-hub/testing-quality-delivery/qa-review-sign-off-working-skill/">QA Review and Sign-Off</a> — Uses the certified evidence package for the quality gate.</li>
      <li><a href="/skill-hub/testing-quality-delivery/defect-triage-classification-working-skill/">Defect Triage and Classification</a> — Provides the defect log that the evidence review verifies.</li>
      <li><a href="/skill-hub/decision-validation/traceability-matrix-working-skill/">Traceability Matrix</a> — Provides the requirement-to-case mapping that the review verifies.</li>
    </ul>
  </section>

  <section>
    <h2>Related Atlas pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-idoc-status-diagnostics/">SAP IDoc Status Diagnostics</a> — Reference for evaluating IDoc evidence and status codes.</li>
      <li><a href="/atlas/diagnostics/sap-background-job-diagnostics/">SAP Background Job Diagnostics</a> — Context for reviewing batch job execution evidence.</li>
      <li><a href="/atlas/diagnostics/sap-credit-management-diagnostics/">SAP Credit Management Diagnostics</a> — Reference for credit block evidence verification.</li>
    </ul>
  </section>

  <section>
    <h2>Verification status and limitations</h2>
    <p>This skill is a public working interpretation of test evidence review practices. It is not official ISTQB, GxP, or SAP documentation. It focuses on enterprise contexts where test evidence must be credible for audit, compliance, and release decisions.</p>
    <p>Known limitations: the skill assumes that evidence is stored in a retrievable format (screenshots, logs, documents). It does not cover video recordings or automated test tool exports, which may require specialized review methods. It does not address regulatory validation standards (e.g., FDA 21 CFR Part 11) that require electronic signatures and audit trails on the evidence itself. The review process combines structured checks and human assessment; sampling and regulated validation require separately approved methods. The local model above is illustrative.</p>
  </section>
  <section>
    <h2>Update log</h2>
    <ul><li><time datetime="2026-12-25">25 December 2026</time>: added a spoken lesson on execution-bound test evidence, clarified unverified vs failed outcomes and defect retesting, removed an implied signed example and added 25 locally executed illustrative checks.</li></ul>
  </section>
</article>
