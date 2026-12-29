---
layout: default
review_method: agent_editorial_review
content_updated_at: 2026-12-26
last_modified_at: 2026-12-29
level: 2
search_intent: "How do I investigate an activated MDG change missing from one DRF target?"
title: "SAP MDG to S/4HANA — why did DRF skip one receiver?"
description: "Compare DRFOUT selection, replication filters and DRFLOG entries for two receivers when an activated master-data change reaches only one S/4HANA system."
permalink: /atlas/diagnostics/sap-mdg-to-s4-replication-diagnostics/
source_links:
  - title: "Data Replication Framework transactions, filters and logs"
    url: https://help.sap.com/docs/SUPPORT_CONTENT/carab/3362176074.html
  - title: "Manual replication and filter criteria in an S/4HANA example"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/685d789fde7247da9e5c87f2b7c79907/758ae9cabbb54d7d929c19d5e8ac95da.html
  - title: "Display of object replication status"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/543df06bbf584228ad293552d4ece873.html
  - title: "Maintaining Purchasing Data in Material Master Record"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/407eb65334e6b54ce10000000a174cb4.html
  - title: "Execution of Data Replication - SAP Easy Access"
    url: https://help.sap.com/docs/SAP_MASTER_DATA_GOVERNANCE/78acea0406954a8182c26c01b46539ad/117062e7226f450d8a94b15a891e33f3.html
  - title: "Replicate by Replication Model"
    url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/0b9242641ab64ebfb72d09506de3b182.html?locale=en-us
  - title: "Display Replication Status (MDG cloud edition)"
    url: https://help.sap.com/docs/mdg-ce/application-help-mdg-ce/display-replication-status
atlas_section: diagnostics
domain: SAP AMS
subdomain: Master data and MDG
concept_type: diagnostic guide
sap_area: "MDG / S/4HANA replication"
business_process: Master data governance
status: reviewed
verified: true
last_reviewed: 2026-12-10
author: Dzmitryi Kharlanau

tags:
  - master-data
  - sap-mdg
  - diagnostics
  - replication
related:
  - /atlas/diagnostics/sap-business-partner-replication-diagnostics/
  - /atlas/diagnostics/sap-key-mapping-diagnostics/
  - /atlas/diagnostics/sap-soap-diagnostics/
  - /atlas/diagnostics/sap-cvi-synchronization-diagnostics/
robots: index,follow
sitemap: true
study_example:
  comparison: true
  anchor: receiver-selection
  name: How many material changes should reach the second receiver?
  description: An MDG run covers twelve material changes active before the cutoff. In this example the first receiver gets
    all twelve. The second accepts only materials extended to plant B. Six updated records appear there. Compare their keys
    with the eligible set before treating the difference as a replication failure.
  citation: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/685d789fde7247da9e5c87f2b7c79907/758ae9cabbb54d7d929c19d5e8ac95da.html
  reference: SAP S/4HANA manual replication and filter criteria
  prompt: How many materials qualify for plant B?
  mode: measure
  maximum: 12
  unit: expected
  remainder: out of scope
  cases:
  - label: Six
    value: 6
    finding: The counts agree. The keys may still differ.
    summary: Could one change still be missing?
    detail: Yes. Five expected keys plus one unexpected key also make six. Compare both lists and then the changed fields
      on each matching record.
  - label: Nine
    value: 9
    finding: At least three expected updates are missing.
    summary: Why only a lower bound?
    detail: If one of the six records falls outside the filter, only five expected updates have arrived. Trace an absent
      key from the actual selection to the outbound payload.
  - label: Twelve
    value: 12
    finding: Six expected updates are missing.
    summary: Would a broader filter help?
    detail: All twelve already qualify under the stated rule. Confirm the implementation used that rule at run time. If
      the six missing changes were sent, inspect the receiver’s processing results.
  related_example: /atlas/diagnostics/sap-business-partner-replication-diagnostics/#partner-address-version
  related_label: Trace a missing field when the partner exists on both sides
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/diagnostics/">Diagnostics</a></li>
    <li aria-current="page">SAP MDG to S/4 Replication Diagnostics</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Diagnostic</p>
    <h1>SAP MDG to S/4HANA — why did DRF skip one receiver?</h1>
    <p class="note-subtitle">Two receivers can finish the same replication run with different records. Reconstruct each receiver’s selection before deciding which changes went missing.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>Worked example · <a href="#receiver-selection">Check the second receiver’s selection</a></p>
    <p>Start with the active value in SAP Master Data Governance (MDG) and the time it became effective. Then find the Data Replication Framework (DRF) run that should have included that change. In a classic SAP GUI setup, use <code>DRFLOG</code> for the replication history. Keep <code>DRFOUT</code> for examining the replication options and any separately approved run.</p>
    <h2 id="listen-follow-one-change-to-each-target">Listen: Follow one change to each target</h2>
    <h3>One change, two responsibilities</h3>
    <p>In a distributed system, a successful replication is not a property of the source record alone. It is a statement about a particular change, a particular receiver and a particular business result. If we understand that principle, we can diagnose a surprising number of master-data incidents without starting by changing the integration configuration.</p>
    <p>Consider a company that makes small industrial pumps. It has a central master-data system and two factories. Each factory uses its own SAP S/4HANA system. Both factories buy the same pump seal, but the second factory uses a different plant code. The two systems do not have to use identical technical keys. They do have to agree on the meaning of the material and the fields that each factory is supposed to receive.</p>
    <p>On Monday morning, the data team changes the purchasing group for this material in central SAP Master Data Governance, or MDG. A purchasing group represents the buyer or group of buyers responsible for purchasing activities. In this case, the old group is 110 and the new one is 120. Both factories should receive the change within their agreed replication window. The first factory sees group 120. The second still sees group 110. A colleague suggests executing replication again. That suggestion sounds reasonable, especially if someone is waiting to create a purchase order. But before we execute anything, we need to understand what exactly was supposed to happen.</p>
    <p>There are several quite different explanations. Perhaps the second factory was never included in the selection. Perhaps its message contained the material but not the changed field. Perhaps the message is waiting in an integration platform. Perhaps the receiver accepted the request but could not apply the value. Or perhaps it applied the correct value and a later process replaced it. All of these paths can give the user the same experience: an old value on the screen. They do not have the same solution.</p>
    <h3>Establish the expectation before reading the log</h3>
    <p>The first useful piece of evidence is the approved source change. I want to know the object type, central key, changed field, plant or other organisational scope, and the time that the value became active. A change request can exist before the result is active. When we compare the target with a proposed value rather than the active data, we may diagnose a failure that never occurred.</p>
    <p>The second piece is the distribution rule. Who should receive the field, in what form, and when? A purchasing attribute that is valid for one factory may deliberately be excluded from another. A local value in a receiver can even be correct when it differs from the value in the central system. The business owner needs to establish the expected transformation and ownership. We cannot use equality between two database cells as the universal definition of success.</p>
    <p>For our pump seal, both factories really do require the new attribute. In the second factory we also know its local material key and plant. There is an agreed five-minute delivery window in this example, not an SAP standard. If someone checks after thirty seconds, a scheduled process may still be operating normally. If the attribute is used in a different planning process, the business might require a different window. The architecture needs a measurable expectation before the support team can call something late.</p>
    <p>Now we can draw a small evidence map, even on paper. Across the top are the two factories. Down the side are the source change, the selection, the outgoing message, the application of the change and the current value in the target. We keep the results for each receiver separate. A green mark in the first column is useful as a comparison. It cannot fill an empty cell in the second column.</p>
    <h3>What DRF actually controls</h3>
    <p>The Data Replication Framework, or DRF, helps manage the distribution of master data. A replication model groups outbound implementations. An outbound implementation describes how data for a business object is transferred, with a relationship to the receiving systems and applicable settings. These are configuration concepts, not another name for the material itself.</p>
    <p>In a classic SAP GUI environment, the two configuration entry points are DRFIMG for the replication settings and DRFF for applicable filter criteria. For execution and diagnosis, there are two other transactions. DRFOUT executes a replication; DRFLOG helps us examine the history. In other deployments the applications and available details can differ. There is a useful distinction between opening a configuration or a log for investigation and starting a process that sends master data. The second is an operational action. It belongs to an authorised run with an agreed scope.</p>
    <p>Our next step is therefore to find the actual run associated with the missing change. We need the model, outbound implementation, receiver, mode, time and object selection. Say the source change became active at ten minutes past nine, and the last scheduled run for the second factory finished at five minutes past nine. That run cannot establish the delivery of a change which was not active yet. The right question is whether a later run should have picked it up.</p>
    <p>Now move the timeline forward. There is a later run for each target. The log for the first factory confirms that the material was selected. The second run has a successful overall result, but its log does not list individual objects. What can we conclude? Only that a run exists and its reported overall status is successful. We still need evidence that this material and relevant scope were included. A missing line in a summary is not proof that the system skipped an object. Inspect the available detail, the actual selection and the outbound reference. Only then describe a specific exclusion.</p>
    <p>In this case the data engineer finds selection evidence for a plant filter that excluded the required second-plant scope. If the second plant is deliberately outside the replication agreement, the problem is an incorrect expectation. If the business owner confirms the second plant is required and the real selection excluded that material, it is a source-side scope problem. We should correct that narrow rule through the normal change process, not remove filters globally just to make the symptom disappear.</p>
    <p>There is another useful test. A manually selected replication may work while a scheduled change-based run fails. SAP's documentation distinguishes replication modes, including changes, manual selection and initialisation. The mode and effective criteria matter. A successful manual test only tells us about that test's execution. It does not prove that the scheduled path would select the same data tomorrow. Compare those paths before declaring the issue resolved. Where a supported test-run option is available, it can help inspect scope without an actual delivery. Confirm the behavior for the chosen implementation and version first.</p>
    <h3>Follow the right message, then look at the target</h3>
    <p>Let us change one fact in the case. The plant rules were correct and the actual outbound record proves that the material was selected for the second factory. We are no longer investigating the same boundary. We now check whether the relevant field and organisational scope were included in the message sent for this receiver.</p>
    <p>The master data may exist centrally while its message is incomplete. A filter may select the object but the outbound representation may omit a segment or field. Custom mapping or a receiver-specific transformation can also change what is delivered. This is why I compare the intended target value with the actual message at the boundary, using the correct business key. A payload sent to the first factory is not evidence about the payload for the second factory.</p>
    <p>When the field is present, follow the message through the real configured route. An ABAP web-service monitor or an integration platform may have a correlated request and response. The important thing is to match those records to the same object change and receiver. Tools depend on the transport and the landscape. A technical acknowledgement is evidence of the step it acknowledges. It need not establish a successful application update, especially where processing continues asynchronously, after the original request has returned.</p>
    <p>It is possible to see a warning about confirmation even when the receiving system has already applied the data. SAP's cloud MDG documentation describes such a situation when the receiver is not configured to return the SOAP confirmation. It is equally possible to see an earlier successful result while the latest change is missing. We should not turn either status colour into more evidence than it actually represents.</p>
    <p>At the receiver, resolve the central identifier to the correct local object and plant, then inspect the actual field and its history. If the mapped object does not exist or the local organisational extension is missing, there may be a receiver-side prerequisite, not a replication-filter defect. If the field was rejected by a validation, the application error belongs to that step. If a record was saved with the correct value and later changed, we have a different investigation: which writer changed it and which system owns the field?</p>
    <p>The most convincing resolution proves the intended value on the right target, under the expected business interpretation. A later correct read cannot necessarily prove that a particular message caused the update. For that conclusion we need correlated application evidence. This distinction matters if the same field has several writers. We can close a business discrepancy when the expected data is independently verified, but the incident's original cause may still be unknown.</p>
    <h3>From troubleshooting to an architecture decision</h3>
    <p>The design question is how to reduce the cost of the next incident. I do not want an analyst to spend an hour switching between systems just to discover which receiver has the latest change. For a critical field I would keep a small reconciliation record, outside the particular transport implementation if necessary. It should connect a source object and change reference, intended target, relevant scope, expected value or protected digest, evidence about selection and transfer, and a timestamped target observation. A digest is useful only when it is calculated over the same agreed representation on both sides.</p>
    <p>This is not a proposal for a universal new SAP status table. It is a support and reconciliation pattern. Standard application logs and supported interfaces should be used first. A separate record is justified only when the evidence that crosses systems cannot be joined reliably using the existing tools. It must have clear access restrictions, retention rules and an owner.</p>
    <p>AI can assist here by reading authorised diagnostic evidence and suggesting the next question. It should not infer a plant-filter error from a successful run with missing detail. Nor should it decide that a manual replication is safe because a user reports that a field is missing. Treat the model as an assistant with read-only access, and require a separate, controlled decision before changing selection rules or sending data again. A deterministic evidence check can make these boundaries much harder to overlook, even without an LLM.</p>
    <p>To prepare for a solution architecture interview, try explaining our case without naming any SAP transaction. One source approved a change. Two receivers had different outcomes. The first point where documented expectations and observed behavior differ tells us where to investigate next. Then bring the tools back into the explanation. This is the skill I want to keep: distinguish the intended distribution, the particular attempt and the verified target state, instead of treating replication as a single green or red light.</p>

    <h2>After listening</h2>
    <p>Explain why the same old value can result from a missing scheduled selection, an incomplete outbound payload, or a later writer. For the two factories, write one expected target record for each and identify which evidence is missing before considering an authorised rerun.</p>
    <p>The Python exercise models one receiver at a time. True and false are established facts; None means unknown. In this bounded fixture, a correlated target read means the exact mapped target, scope, expected interpretation and observation time have been established, not that a particular application message caused the value. A matching run is relevant to the active change and receiver. The function returns a next investigation question, not a diagnosis, an SAP status mapping, or permission to write. It calls no SAP service.</p>
    <pre><code class="language-python">from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Evidence:
    expected: bool | None
    active: bool | None
    matching_run: bool | None
    selected: bool | None
    matching_message: bool | None
    correct_payload: bool | None
    target_read_correlated: bool | None
    target_value_correct: bool | None

def next_question(e):
    """Teaching fixture, not an SAP status mapper or execution policy."""
    if any(v is not None and type(v) is not bool for v in vars(e).values()):
        return "invalid evidence"
    if e.expected is not True:
        return "confirm intended distribution"
    if e.active is not True:
        return "confirm active source change"
    # Target correctness and causal attribution are distinct.
    if e.target_read_correlated is True and e.target_value_correct is True:
        return "target verified; cause separate"
    if e.matching_run is not True:
        return "find matching run"
    if e.selected is None:
        return "establish actual selection"
    if e.selected is False:
        return "investigate selection"
    if e.matching_message is not True:
        return "correlate outbound evidence"
    if e.correct_payload is not True:
        return "establish payload content"
    if e.target_read_correlated is not True:
        return "resolve and inspect target"
    if e.target_value_correct is None:
        return "establish actual target value"
    return "trace application and later writers"

BASE = Evidence(True, True, True, True, True, True, True, False)
CASES = [
    (BASE, "trace application and later writers"),
    (replace(BASE, expected=False), "confirm intended distribution"),
    (replace(BASE, expected=None), "confirm intended distribution"),
    (replace(BASE, active=False), "confirm active source change"),
    (replace(BASE, active=None), "confirm active source change"),
    (replace(BASE, matching_run=False), "find matching run"),
    (replace(BASE, matching_run=None), "find matching run"),
    (replace(BASE, selected=None), "establish actual selection"),
    (replace(BASE, selected=False), "investigate selection"),
    (replace(BASE, matching_message=False), "correlate outbound evidence"),
    (replace(BASE, matching_message=None), "correlate outbound evidence"),
    (replace(BASE, correct_payload=False), "establish payload content"),
    (replace(BASE, correct_payload=None), "establish payload content"),
    (replace(BASE, target_read_correlated=False), "resolve and inspect target"),
    (replace(BASE, target_read_correlated=None), "resolve and inspect target"),
    (replace(BASE, target_value_correct=None), "establish actual target value"),
    (replace(BASE, target_value_correct=True), "target verified; cause separate"),
    (replace(BASE, target_value_correct=True, matching_message=None), "target verified; cause separate"),
    (replace(BASE, target_value_correct=True, target_read_correlated=False), "resolve and inspect target"),
    (replace(BASE, expected=None, target_value_correct=True), "confirm intended distribution"),
    (replace(BASE, active=False, target_value_correct=True), "confirm active source change"),
    (replace(BASE, matching_run=False, selected=True), "find matching run"),
    (replace(BASE, selected=False, correct_payload=False), "investigate selection"),
    (replace(BASE, selected=None, correct_payload=True), "establish actual selection"),
    (replace(BASE, matching_message=False, correct_payload=True), "correlate outbound evidence"),
    (replace(BASE, active=1), "invalid evidence"),
    (replace(BASE, target_value_correct="green"), "invalid evidence"),
]
if __name__ == "__main__":
    for evidence, expected in CASES:
        actual = next_question(evidence)
        assert actual == expected, (evidence, expected, actual)
    print(f"{len(CASES)} cases passed; no replication action produced.")
</code></pre>
    <p>Run the 27 cases. Notice how an unknown selection result is not an exclusion, an unrelated run cannot prove selection, and a correct observed value does not prove the cause of that state. The fixture intentionally does not calculate replication SLA or decide whether to repeat an SAP run. It is designed to teach evidence boundaries, not to replace the application logs.</p>
    <p>Primary references: <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/407eb65334e6b54ce10000000a174cb4.html">Maintaining Purchasing Data in Material Master Record</a>; <a href="https://help.sap.com/docs/SAP_MASTER_DATA_GOVERNANCE/78acea0406954a8182c26c01b46539ad/117062e7226f450d8a94b15a891e33f3.html">Execution of Data Replication - SAP Easy Access</a>; <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/0b9242641ab64ebfb72d09506de3b182.html?locale=en-us">Replicate by Replication Model</a>; <a href="https://help.sap.com/docs/mdg-ce/application-help-mdg-ce/display-replication-status">Display Replication Status (MDG cloud edition)</a>. These document product-specific mechanisms and examples, not a tested customer configuration. The original diagnostic checklist follows.</p>

    <h2>Which step differs between the two receivers?</h2>
    <p>For the same object and change, record the replication model, outbound implementation, target system, run time and selection criteria. Confirm whether the route uses scheduled changes, direct replication or a manual selection. Available filters and log detail depend on the implementation. A manual run can pick one material explicitly. A scheduled run may select a different set. Compare the actual selection criteria before using the manual result to explain the schedule.</p>
    <ol>
    <li><strong>No run for the intended target.</strong> Verify receiver assignment and the schedule. A job that finished before activation could not have selected the later value. Check the <a href="/atlas/diagnostics/sap-background-job-diagnostics/">actual background run</a>.</li>
    <li><strong>The run exists, but the object is absent.</strong> Compare filter values and the run’s scope with the active object. Verify that the available log actually lists individual keys before concluding that the object was excluded.</li>
    <li><strong>The object was sent.</strong> Follow the outbound reference through the configured channel. For <a href="/atlas/diagnostics/sap-soap-diagnostics/">ABAP web services</a>, match the request and any confirmation. For ALE, follow the <a href="/atlas/diagnostics/sap-outbound-processing-diagnostics/">outbound IDoc</a>. Check the target object under its <a href="/atlas/diagnostics/sap-key-mapping-diagnostics/">mapped key</a>.</li>
    </ol>
    <h2>Is the missing update a selection problem?</h2>
    <p><strong>Synthetic example.</strong> Two receivers use different plant filters. A material is extended to plant A. The first receiver accepts plant A, while the second accepts only plant B. Replicating the material again under the same criteria will leave the second receiver unchanged.</p>
    <p>Now change one fact. The material also has a valid plant B extension that predates both runs. Inspect the second implementation’s actual selection and outbound content. If the message contains the expected segment, switch to the receiver’s validation and application logs. Expanding the source filter would miss the cause and risk distributing unrelated records.</p>

{% include study-comparison.html %}

    <h2>Agree on the expected result</h2>
    <p>Have the data owner confirm which target should receive which fields. For a <a href="/atlas/diagnostics/sap-business-partner-replication-diagnostics/">Business Partner</a>, separate delivery from <a href="/atlas/diagnostics/sap-cvi-synchronization-diagnostics/">local customer or supplier synchronization</a>. Reconcile one approved object, its target key and the exact changed value before considering a wider replication run.</p>

    <h2>Update log</h2>
    <p>26 December 2026: added a spoken two-receiver investigation, evidence-boundary exercise, and edition-specific documentation references.</p>

    <h2>SAP documentation</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/carab/3362176074.html">Data Replication Framework transactions, filters and logs</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/685d789fde7247da9e5c87f2b7c79907/758ae9cabbb54d7d929c19d5e8ac95da.html">Manual replication and filter criteria in an S/4HANA example</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/543df06bbf584228ad293552d4ece873.html">Display of object replication status</a></li>
    </ul>
  </div>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
