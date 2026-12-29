---
topics: ["ai-assisted-analysis", "validate-ai-generated-requirements"]
layout: default
title: "Validate AI-Generated Requirements Working Skill"
description: "Check AI-generated requirements for hallucinations, missing context, fake certainty, and hidden assumptions before they enter a requirements document."
permalink: /skill-hub/ai-assisted-analysis/validate-ai-generated-requirements-working-skill/
last_modified_at: 2026-12-26
status: reviewed
verified: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/ai-assisted-analysis/">AI-Assisted Analysis</a></li>
    <li aria-current="page">Validate AI-Generated Requirements</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <p class="eyebrow">Skill Hub — AI-Assisted Analysis</p>
  <h1>Validate AI-Generated Requirements</h1>
  <p class="lead">Check AI-generated requirements for hallucinations, missing context, fake certainty, and hidden assumptions before they enter a requirements document.</p>

  <section>
    <h2 id="listen-claim-evidence-authority">Listen: claim, evidence and authority</h2>
    <p><strong>Principle: an AI-generated requirement is a proposal until the right evidence supports it.</strong> Good language can make a proposed rule easier to understand. It cannot make a stakeholder's decision, prove what a system can do, or establish that every important case has been considered.</p>
    <p>Imagine a business analyst gathering requirements for changes to sales orders. Customer service wants to be able to modify a delivery address when a customer calls. A workshop note explains that the change should be possible before warehouse processing begins. The analyst asks an AI assistant to prepare a complete requirements document. The resulting draft looks professional. It says that all open orders can be changed, that the updated address will appear in the warehouse immediately, and that the existing integration API can update the relevant field. It also describes an approval step for changes above a certain value. None of those details was actually agreed in the workshop. Some might be useful suggestions, but the draft has turned a short business request into a series of decisions.</p>
    <p>This is what makes AI-assisted requirements work interesting. The faster we produce plausible statements, the more careful we have to be about the boundary between describing an idea and committing the organisation to it. A developer who receives an approved requirement does not necessarily know that a sentence came from an AI assistant. A tester will design tests around the expected behaviour. A project manager will estimate delivery according to the recorded scope. The earlier an unsupported statement enters this chain, the more people may build work on top of it.</p>
    <h3>Separate the different kinds of statements</h3>
    <p>A good place to begin is with the original workshop note. Do not begin by editing the generated paragraph until it sounds better. Ask what we actually know. Customer service wants to change a delivery address. The change is intended to be permitted before warehouse processing begins. What does the phrase warehouse processing begins mean in this landscape? Is it a delivery created in SAP, a task started in the warehouse, an accepted warehouse request, or another operational event? The workshop note may not yet answer that question. It is a meaningful gap, not something the AI should silently fill.</p>
    <p>There are several kinds of statement in a requirements document. A business need explains the value or the problem that the organisation wants to address. A business rule gives a condition under which a decision is permitted or required. A functional requirement describes what the system must do. A non-functional requirement defines a quality or operational property, such as how quickly the update must become visible. A constraint limits the solution, for example that a certain existing interface must be used. An assumption describes something that is not yet established but could affect the design. A proposed implementation is a possible way to achieve a requirement. These are not interchangeable even if they appear under the same heading in a generated document.</p>
    <p>Consider the sentence “The system shall immediately update the warehouse address using the standard API before picking starts.” I can read it in one breath, but the sentence contains several claims. There is a required outcome, a timing promise, an eligibility condition and a proposed integration approach. If we put one confidence label on that sentence, what exactly have we verified? We might have confirmed the business outcome but not the timing. The API might exist but not support a change after a certain document status. The meaning of picking starts might still need an operational definition. Splitting the sentence into its component claims exposes the questions that have to be settled.</p>
    <p>A helpful analogy is a shopping receipt. A total price can look perfectly reasonable even when one of the items is wrong. We can find the problem much more easily if we can inspect each line. With requirements, the lines are claims with different authorities. We need to know who can confirm the business rule, who can establish the current system capability, and which evidence can establish a timing expectation. The language model can help us create that list, but it is not any of those authorities.</p>
    <h3>What kind of evidence actually supports the claim?</h3>
    <p>Think about three different sources. A workshop decision approved by the process owner might establish that customer service may request a change before a specified operational event. The documentation of a particular SAP release can describe available API operations and entities. A test in the intended configuration can show whether the proposed change behaves as expected for a particular order status. Those sources answer different questions. The documentation cannot approve the organisation's policy. The business owner's agreement cannot prove that the selected API supports the operation. A successful technical test on an early-stage order cannot establish that the same update is allowed after picking has started.</p>
    <p>This is particularly relevant for SAP projects, which may use different product editions, releases, configuration and extension strategies. SAP's <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/19d48293097f4a2589433856b034dfa5/55728e0c722c42f3bfa7b21e64cdf2ce.html">Sales Order item documentation</a> describes how the availability of an update depends on system behaviour, settings and document status. The documentation is valuable when comparing an API claim, but we must verify that it applies to the actual product edition and interface used in the design. A field appearing in an API reference does not mean it is writable in every condition. If the assistant names an unfamiliar field, look for it in the relevant official schema, service metadata or authorised target-system documentation, rather than treating the spelling as evidence that the field exists.</p>
    <p>An equally common problem is a hidden performance promise. Suppose the draft says the warehouse must see the new address immediately. The organisation may use an asynchronous integration that queues changes. A technical acknowledgement may arrive within a second, but the warehouse might still be processing a previous revision. What does immediately mean in this context? Is the real requirement to acknowledge the customer's request within two seconds, to make the change visible in the warehouse within thirty seconds, or to prevent the old address being used before the correct revision is applied? These alternatives have different engineering consequences. A useful assistant should identify the ambiguity and propose questions, not select a number so that the document appears complete.</p>
    <p>We also need the relevant scope. A statement about one market or sales organisation might be correct for that part of the business and incorrect for another. A technical result from a test tenant might not describe the production configuration. A process decision made six months ago may have been replaced. When recording evidence, put down the source identifier, the relevant section or observation, the scope and the version. Ask if the source really supports the proposed meaning, not just whether a few of the same words appear in it.</p>
    <h3>A requirement can be correct and the draft still be incomplete</h3>
    <p>Checking only the sentences that an AI generated cannot find every problem. Suppose the assistant writes a correct requirement for changes before picking starts, with a valid reference to the business decision. It still omits what should happen if the customer calls after the warehouse has started work. There is no fabricated fact in that draft, but the omission matters. The developer may implement the allowed case and leave the prohibited case to an error message that nobody has agreed to.</p>
    <p>The same applies to a dependency. The new address may need to be transmitted, confirmed by the warehouse, and presented accurately to customer service. If an update cannot be applied, who owns the exception? Does the user see the requested address, the current confirmed address, or both? If an automated process sends the same request again, how is the business operation identified? We do not need to answer all these questions immediately. We do need an independent way of seeing that they are relevant.</p>
    <p>Start with the agreed process scope, original stakeholder needs and important business scenarios, then compare the generated artifact with that independent inventory. Use one normal case, one boundary case and one exception case when they reveal a useful difference. Include the process owner, operational teams, data owner and the people responsible for integration and support when the scope touches them. This is not a request to add every possible role to every requirement. It is a check for the missing authority behind a material decision.</p>
    <p>SAP Activate's <a href="https://learning.sap.com/courses/discovering-sap-activate-agile-project-delivery/explore-phase-overview_f9f503a3-54e9-4868-855c-5b88f879c6ad">Explore phase guidance</a> explains the role of fit-to-standard discussions in confirming business needs and forming the backlog. An AI-generated list can speed up preparation for that work, but it should not turn a proposal into a confirmed gap before the business process has been examined. If the standard solution already satisfies the need, the goal is not to invent another custom feature simply because the draft used the words the system shall.</p>
    <h3>Make the status of each claim useful</h3>
    <p>Many requirements documents contain a field called confidence. I would be careful about asking a language model to set it. A response can sound certain although it has no relevant supporting record. The <a href="https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence">NIST Generative AI Profile</a> identifies confabulation and other information risks in generative AI systems, and discusses verification of sources and outputs. A model's own statement about its confidence is not a substitute for that verification.</p>
    <p>Instead, record the status of each claim relative to its evidence. A supported claim has relevant evidence for its scope and version. A proposed rule that has not yet been agreed belongs in the assumption or decision queue. A system claim for which we lack the applicable documentation or test evidence needs review. A claim contradicted by a current relevant source should be marked as a conflict and resolved with the appropriate owner. A demonstrably false reference can be removed from the proposed implementation while retaining the original business need for discussion. We should never manufacture an error for the sake of filling a hallucination log. A missing record may mean that access was limited, not that the record does not exist.</p>
    <p>There is a further distinction between supported and approved. An existing system manual can show that a field is available. It does not approve the use of that field in the project. A process owner may approve a revised business rule without approving a particular integration design. For the final document, record the person or role entitled to confirm each decision, the exact version of the claim they reviewed and the decision they made. When we change the meaning of a requirement, the old approval cannot automatically transfer to it. Keep the revised item in review until the appropriate person has considered the change. This is important even if the revised sentence looks almost identical to the previous one.</p>
    <p>An AI assistant can help here by extracting candidate claims from authorised workshop notes, listing referenced system objects, suggesting acceptance examples and locating relevant approved documentation. It should return the proposed claim and the source passages separately, so that a reviewer can compare them. A deterministic rule can check that each required claim identifier has an evidence record and that the record uses the required scope and revision. A schema can ensure that the output has the expected fields. Neither of those checks can prove that an arbitrary paragraph in a source logically entails the proposed requirement; the matching evidence still needs competent interpretation. A second model can suggest what to challenge, but it does not become the business owner by agreeing with the first.</p>
    <h3>Build a review workflow you can actually use</h3>
    <p>I would keep the workflow small enough to fit into a normal working day. Save the original workshop notes and the raw AI draft as separate artifacts where the team is allowed to store them. Identify the independent set of business scenarios and material claims that must be covered. Split the AI's statements into claims, give each one a stable identifier, and record which decisions are still open. Then assign the questions to the appropriate reviewers: the process owner for a policy, the integration specialist for a technical capability, the support team for an operational procedure and the person authorised to accept a performance target for the actual service.</p>
    <p>The next part is not a request to write a more polished document. For each claim, compare the proposed meaning with the relevant evidence. If the source is wrong, outdated or outside the scope, retain the question. If the need is clear but the implementation is not, preserve the need and reopen the design choice. After review, publish a concise brief that separates accepted statements from assumptions and open questions. The issue log should explain what was changed and why. If a process owner now says that after warehouse processing starts a change must be handled as an exception, record the decision and update the acceptance cases. Do not write an implementation detail that no one has selected yet.</p>
    <p>The paper exercise below tests a small version of this workflow with illustrative records. The independent inventory requires an allowed change, a blocked change, a supported API operation and a delivery-time target. The candidate must cover exactly those claims, meaning and scope; the evidence supplied must come from the expected kind of authority and apply to the current version. An open assumption or a conflict is not an admitted requirement. The example also checks that an approval applies to the precise claim version and the owner entitled to approve it. A real project would need authenticated records and access control, separate approval policies, a verified source inventory and subject-matter review. We are testing the logic of a review gate, not performing a SAP system validation or a real business approval.</p>
    <p>If the team wants to measure the benefit of AI assistance, do not count how many requirements the model wrote. Compare the time required to reach a useful reviewed brief, the number of unsupported claims, the omissions found by stakeholders, and the amount of rework caused by incorrect requirements. Compare it with a reasonable manual baseline over similar tasks. A fast first draft followed by a slow corrective workshop may save less time than expected. A shorter draft which exposes the missing questions may be more valuable than an apparently comprehensive document.</p>
    <p>The mental model is <strong>claim, evidence, authority.</strong> Identify the claim that a developer or tester could act on. Find the evidence required to establish its meaning and viability. Then record who can accept that particular decision. When AI is part of the workflow, this distinction lets the model help with the work without quietly taking responsibility for the result.</p>
    <h2 id="after-listening-claim-review">After listening: check the requirements before admitting them</h2>
    <p>Save this Python 3 example as <code>claim_review.py</code> and run <code>python3 claim_review.py</code>. The independent inventory specifies four structured propositions and their required evidence types and authorities. The candidates, evidence and approvals are prepared teaching records, not real SAP claims or approvals. Each record must match the exact scope, claim version, meaning and kind. The example expects one evidence record and approval per material claim; a real project may need multiple independent records and approval roles. The evidence is already expressed in a structured proposition: the program does not infer entailment from text, verify evidence authenticity, inspect SAP or validate actual business decisions. The exact authority and source-version mappings are assumptions supplied by the independent reviewer, not derived from the AI draft.</p>
    <pre><code class="language-python">"""Illustrative structured requirement gate; no SAP or AI calls."""
from copy import deepcopy

def index(rows, label):
    keys = [r["id"] for r in rows]
    if len(keys) != len(set(keys)):
        raise ValueError(f"duplicate {label} identity")
    return {r["id"]: r for r in rows}

def review(inventory, draft, evidence, approvals):
    errors = []
    try:
        expected = index(inventory, "inventory")
        proposed = index(draft, "claim")
        sources = index(evidence, "evidence")
        decisions = index(approvals, "approval")
    except ValueError as e:
        return [str(e)]
    for label, actual in (("claim", proposed), ("evidence", sources),
                          ("approval", decisions)):
        if set(actual) != set(expected):
            errors.append(f"{label} coverage differs")
    for rid, exp in expected.items():
        if rid not in proposed or rid not in sources or rid not in decisions:
            continue
        claim, source, decision = proposed[rid], sources[rid], decisions[rid]
        contract = ("id", "kind", "meaning", "scope", "version")
        if any(claim[k] != exp[k] for k in contract):
            errors.append(f"{rid}: changed claim")
        if claim["status"] != "supported":
            errors.append(f"{rid}: unresolved claim")
        if any(source[k] != claim[k] for k in contract):
            errors.append(f"{rid}: evidence scope or meaning differs")
        if (source["source_kind"] != exp["source_kind"]
                or source["source_authority"] != exp["source_authority"]
                or source["source_version"] != exp["source_version"]
                or not source["record_ref"] or source["finding"] != "supports"):
            errors.append(f"{rid}: evidence not sufficient")
        if (any(decision[k] != claim[k] for k in contract)
                or decision["approver"] != exp["approver"]
                or decision["outcome"] != "approved"
                or not decision["record_ref"]):
            errors.append(f"{rid}: approval not established")
    return errors

def example():
    scope = "order-address-change / market A"
    # The inventory is supplied independently from the proposed draft.
    specs = [
        ("R1", "rule", "allow before warehouse-start", "process-decision", "sales-owner", "decision-v2", "sales-owner"),
        ("R2", "rule", "route after warehouse-start to exception", "process-decision", "warehouse-owner", "decision-v3", "warehouse-owner"),
        ("R3", "capability", "address operation available in agreed scope", "technical-observation", "integration-specialist", "target-test-v4", "integration-owner"),
        ("R4", "quality", "confirmed change within agreed target", "service-target", "service-owner", "target-v2", "service-owner"),
    ]
    inventory = [
        dict(id=rid, kind=kind, meaning=meaning, scope=scope, version="claim-v2",
             source_kind=source_kind, source_authority=authority,
             source_version=source_version, approver=approver)
        for rid,kind,meaning,source_kind,authority,source_version,approver in specs
    ]
    # Prepared teaching records, not actual source artifacts or approvals.
    draft, evidence, approvals = [], [], []
    for row in inventory:
        claim = {k: row[k] for k in ("id", "kind", "meaning", "scope", "version")}
        draft.append({**claim, "status":"supported"})
        evidence.append({**claim, "source_kind":row["source_kind"],
                         "source_authority":row["source_authority"],
                         "source_version":row["source_version"],
                         "record_ref":"example-evidence-"+row["id"], "finding":"supports"})
        approvals.append({**claim, "approver":row["approver"],
                          "record_ref":"example-approval-"+row["id"], "outcome":"approved"})
    return inventory, draft, evidence, approvals

def changed(bundle, group, row, key, value):
    copy = deepcopy(bundle)
    copy[group][row][key] = value
    return copy

def checks():
    data = example()
    assert review(*data) == []
    for group in range(1,4):
        for mode in ("missing", "duplicate", "unexpected"):
            x=deepcopy(data)
            if mode == "missing":
                x[group].pop(1)
            elif mode == "duplicate":
                x[group].append(x[group][0].copy())
            else:
                x[group].append({**x[group][0], "id":"OTHER"})
            assert review(*x), (group,mode)
    wrong = [
        (1,0,"meaning","allow all open orders"),
        (1,0,"scope","market B"),
        (1,0,"version","claim-v3"),
        (1,0,"kind","candidate design"),
        (1,0,"status","assumption"),
        (1,0,"status","needs review"),
        (1,0,"status","conflict"),
        (2,0,"meaning","allow all open orders"),
        (2,0,"scope","market B"),
        (2,0,"version","claim-v1"),
        (2,0,"kind","capability"),
        (2,2,"source_kind","vendor-manual"),
        (2,2,"source_authority","sales-owner"),
        (2,2,"source_version","target-test-v3"),
        (2,2,"record_ref",""),
        (2,2,"finding","does not establish"),
        (2,2,"finding","contradicts"),
        (3,0,"meaning","allow all open orders"),
        (3,0,"kind","capability"),
        (3,0,"scope","market B"),
        (3,0,"version","claim-v1"),
        (3,0,"approver","model"),
        (3,0,"outcome","proposed"),
        (3,0,"record_ref",""),
    ]
    for group,row,key,value in wrong:
        assert review(*changed(data,group,row,key,value)), (group,row,key,value)
    # Coordinated but unauthorised edits to every downstream artifact.
    for key, value in (("meaning","allow all open orders"), ("scope","market B"), ("version","claim-v3")):
        x=deepcopy(data)
        for group in range(1,4):
            x[group][0][key]=value
        assert review(*x), key
    # Order of the rows is not material.
    x=deepcopy(data);x[1].reverse();x[2].reverse();x[3].reverse()
    assert not review(*x)
    print("38 illustrative claim-review checks passed")

if __name__ == "__main__":
    checks()
</code></pre>
    <p>Expected output: <code>38 illustrative claim-review checks passed</code>. Try dropping the blocked-change claim, accepting a manual for a different version, or changing the meaning in the claim, evidence and approval together without changing the independent inventory. Each case must be held. Ask which assumptions would have to be independently confirmed in an actual project.</p>
    <h3>Update log</h3>
    <ul><li><strong>2026-12-26:</strong> Added a spoken explanation and 38 local checks on claim coverage, evidence authority and exact-version approvals. Clarified illustrative system-object examples, evidence status versus model confidence, and that an error log must not invent errors. No live SAP or AI model call.</li></ul>
  </section>

  <section>
    <h2>What this skill is for</h2>
    <p>AI can draft requirements quickly, but it invents fields, omits stakeholders, and states business rules with fake confidence. This skill provides a structured validation workflow to catch these failures before the requirements reach a stakeholder or a system. The output is a validated requirements brief where every item has a confidence label and a traceable source.</p>
  </section>

  <section>
    <h2>When to use this skill</h2>
    <ul>
      <li>After using AI to generate or expand a requirements draft.</li>
      <li>Before sending AI-generated requirements to business stakeholders for review.</li>
      <li>When AI output references SAP transactions, tables, or fields you do not recognize.</li>
      <li>When integrating AI-generated content into an official requirements document or backlog.</li>
      <li>When a stakeholder challenges a requirement and the only source is an AI session.</li>
    </ul>
  </section>

  <section>
    <h2>Real work situations</h2>
    <h3>AI invents a field that does not exist</h3>
    <p>An AI drafts requirements for a sales pricing workflow and names a customer credit override field without evidence that the particular object exists or supports that operation in the target release. If accepted, the development team might design around an unavailable field. Verify the object and relevant behaviour before accepting the proposed implementation.</p>
    <h3>AI omits a critical integration prerequisite</h3>
    <p>An AI drafts requirements for an invoice integration and covers message mapping, error handling and monitoring, but leaves out whether the partner agreement supports the planned message and whether the selected interfaces are available in the target edition and release. These unanswered prerequisites can block the technical design.</p>
    <h3>AI assumes real-time data availability</h3>
    <p>An AI drafts requirements for a real-time operational dashboard and assumes the SAP data warehouse supports near-real-time latency. The actual warehouse is batch-updated nightly. If the requirement is accepted without checking the actual refresh interval, the first demonstration can expose a delay that defeats the intended use case.</p>
  </section>

  <section>
    <h2>Inputs required</h2>
    <ul>
      <li><strong>AI-generated requirements draft</strong> — the raw output from the AI tool.</li>
      <li><strong>System documentation</strong> — SAP module guides, existing configuration, transaction reference.</li>
      <li><strong>Stakeholder interview notes</strong> — to verify that the AI captured the right people and needs.</li>
      <li><strong>Business process maps</strong> — to confirm that the AI described the actual process, not an idealized one.</li>
      <li><strong>Existing requirements baseline</strong> — if any (optional).</li>
    </ul>
  </section>

  <section>
    <h2>Questions to ask</h2>
    <ul>
      <li>Which SAP transactions, tables, or fields does the AI reference, and do they exist in this version?</li>
      <li>Which business rules are stated, and who in the organization confirmed them?</li>
      <li>Which stakeholders are mentioned, and who is missing from the AI output?</li>
      <li>What assumptions does the AI make about system behavior, data availability, or process timing?</li>
      <li>What evidence does the AI provide for each claim, and is the evidence verifiable?</li>
      <li>Does the AI confuse a need with a solution, or a symptom with a requirement?</li>
    </ul>
  </section>

  <section>
    <h2>Working method</h2>
    <ol>
      <li><strong>Freeze the AI output.</strong> Save the raw AI-generated requirements as a separate document so you can compare before and after.</li>
      <li><strong>Flag every system-specific claim.</strong> Highlight every mention of a transaction code, table name, field name, configuration object, or API endpoint.</li>
      <li><strong>Cross-reference with system documentation.</strong> Verify each flagged claim against SAP Help, existing system documentation, or a sandbox system. Mark verified, unverified, or false.</li>
      <li><strong>Check for missing stakeholders.</strong> Compare the AI output against the stakeholder list from the project. Flag any missing owners, reviewers, or approvers.</li>
      <li><strong>Surface hidden assumptions.</strong> Read each requirement and ask: what must be true for this to work? List assumptions that the AI never stated.</li>
      <li><strong>Assess evidence status.</strong> For each claim, record whether the applicable evidence supports it, contradicts it, or leaves a decision open. Do not rate model confidence as proof.</li>
      <li><strong>Label each requirement.</strong> Apply one of: <strong>Verified</strong>, <strong>Assumption</strong>, <strong>Needs Review</strong>, <strong>Hallucination</strong>, <strong>Conflict</strong>.</li>
      <li><strong>Produce a validated brief.</strong> Rewrite the requirements with labels, sources, and a log of what was corrected or removed.</li>
      <li><strong>Share the hallucination log.</strong> Document what the AI got wrong so the team can improve prompts or avoid the same patterns.</li>
    </ol>
  </section>

  <section>
    <h2>Decision rules</h2>
    <ul>
      <li>If the AI claims a field or transaction exists, verify it in the system before accepting the requirement.</li>
      <li>If the AI states a business rule, find the business owner who confirmed it; otherwise label it as an assumption.</li>
      <li>If the AI omits a stakeholder who owns the affected data or process, add them and flag the gap.</li>
      <li>If the AI is confident but provides no applicable evidence, mark the claim as an assumption or Needs Review according to the type of missing evidence.</li>
      <li>If the AI contradicts current, applicable documentation, flag the conflict and confirm it with the responsible reviewer. Establish scope and version before treating either statement as authoritative.</li>
      <li>If a system-object claim is demonstrated to be false, remove the unsupported implementation detail and log the finding. Keep the independently supported business need for review.</li>
      <li>If two requirements depend on the same assumption, group them and elevate the assumption to a risk.</li>
    </ul>
  </section>

  <section>
    <h2>Deliverables</h2>
    <ul>
      <li><strong>Validated Requirements Brief</strong> — requirements with confidence labels and sources.</li>
      <li><strong>Hallucination Log</strong> — a list of invented or false claims found in the AI output.</li>
      <li><strong>Assumption Register</strong> — unstated assumptions that must be verified before implementation.</li>
      <li><strong>Stakeholder Gap List</strong> — missing stakeholders who need to be consulted before the requirements are finalized.</li>
    </ul>
  </section>

  <section>
    <h2>Templates</h2>
    <h3>Validated Requirements Brief</h3>
    <pre><code>---
title: Validated Requirements Brief
source: AI-generated draft + human validation
project: [project name]
validated_by: [name]
date: [YYYY-MM-DD]
---

## Requirement V-001
- **Statement**: [exact requirement text]
- **Confidence**: [Verified / Assumption / Needs Review / Hallucination / Conflict]
- **Source**: [AI output, stakeholder interview, system doc, unknown]
- **System claim**: [transaction / table / field mentioned]
- **Verification result**: [confirmed / not found / contradicts doc]
- **Stakeholder**: [owner or reviewer]
- **Assumption**: [what must be true]
- **Risk if assumption is wrong**: [consequence]

## Hallucination Log
| # | AI Claim | Actual Status | Impact |
|---|----------|---------------|--------|
| 1 | [claim] | [false / unverified] | [what would have gone wrong] |

## Assumption Register
| # | Assumption | Affects Requirements | Owner to Verify |
|---|------------|----------------------|-----------------|
| 1 | [assumption] | [V-001, V-002] | [stakeholder name] |
</code></pre>
  </section>

  <section>
    <h2>Quality checklist</h2>
    <ul>
      <li>[ ] Every requirement has a confidence label.</li>
      <li>[ ] Every system-specific claim is verified or flagged as unverified.</li>
      <li>[ ] Every stakeholder mentioned in the source material is present, or the gap is documented.</li>
      <li>[ ] The error log contains the demonstrated errors, if any; do not add an entry simply because a system-specific claim was made.</li>
      <li>[ ] No requirement enters the final document with a "Hallucination" label.</li>
      <li>[ ] The assumption register links assumptions to specific requirements.</li>
      <li>[ ] The brief can be read by someone who did not see the AI output and still makes sense.</li>
    </ul>
  </section>

  <section>
    <h2>Common mistakes</h2>
    <ul>
      <li><strong>Mistake:</strong> Trusting the AI's tone of confidence as evidence. <strong>Consequence:</strong> A hallucinated field or transaction enters the requirements document and wastes development time.</li>
      <li><strong>Mistake:</strong> Skipping cross-reference because the requirement "looks right." <strong>Consequence:</strong> A plausible-sounding but incorrect business rule is adopted, creating downstream compliance or process failure.</li>
      <li><strong>Mistake:</strong> Accepting AI output without traceability to source. <strong>Consequence:</strong> When stakeholders challenge a requirement, there is no evidence of who said it or why it was included.</li>
      <li><strong>Mistake:</strong> Treating hallucinations as minor errors that can be ignored. <strong>Consequence:</strong> The team loses an opportunity to study recurrent errors and improve verification.</li>
    </ul>
  </section>

  <section>
    <h2>Weak output vs Strong output</h2>
    <h3>Weak output — bad AI usage</h3>
    <p>A consultant pastes an AI-generated sales order change into a document without checking whether a proposed extension field or write operation exists in the target edition. The draft also assumes that all sales organisations share the same incompletion procedure. Both are unresolved claims, not valid implementation inputs.</p>
    <h3>Strong output — good AI usage</h3>
    <p>The consultant uses AI to draft requirements, then checks the named interface and fields against the target edition and applicable metadata. Any demonstrated error is logged, and claims lacking evidence remain open. The assumption register records an unresolved ATP timing claim. The brief marks the item Needs Review and identifies the SD lead as the reviewer. The team can seek a decision without inventing a system object.</p>
  </section>

  <section>
    <h2>Agent instructions</h2>
    <h3>AI Prompt Pattern</h3>
    <pre><code>Role: You are a requirements validation assistant.
Context: I have an AI-generated requirements draft for a [SAP module / business process] project. I need you to validate it.
Tasks:
1. Flag every mention of a transaction code, table, field, or configuration object.
2. Compare each claim against applicable source evidence with scope and version. Separate a business decision from proof of system capability.
3. Identify missing stakeholders from this list: [list].
4. Surface hidden assumptions.
5. Label each requirement as Verified, Assumption, Needs Review, Hallucination, or Conflict.
6. Output a validated brief in the template format provided.
Constraints: Do not invent system objects. Do not present assumptions as facts. If you cannot verify a claim, label it as unknown.</code></pre>
    <h3>Agent dos</h3>
    <ul>
      <li>Ask for the system documentation or SAP version before validating system claims.</li>
      <li>Produce the hallucination log and assumption register as separate artifacts.</li>
      <li>Link each claim to a relevant source document or stakeholder decision; record scope, version and the authority required for approval.</li>
      <li>Flag conflicts between AI output and existing documentation explicitly.</li>
    </ul>
    <h3>Agent don'ts</h3>
    <ul>
      <li>Do not trust the AI's confidence level as evidence.</li>
      <li>Do not skip cross-referencing because a claim "sounds right."</li>
      <li>Do not merge hallucinated requirements into the validated brief.</li>
      <li>Do not present your own assumptions as verified facts.</li>
    </ul>
  </section>

  <section>
    <h2>Related skills</h2>
    <ul>
      <li><a href="/skill-hub/business-analysis/requirements-elicitation-working-skill/">Requirements Elicitation</a> — capturing original stakeholder needs before AI generation.</li>
      <li><a href="/skill-hub/business-analysis/gap-analysis-working-skill/">Gap Analysis</a> — comparing validated requirements against current state.</li>
      <li><a href="/skill-hub/agent-usage-guide/">Agent Usage Guide</a> — general rules for how agents should use Skill Hub.</li>
    </ul>
  </section>

  <section>
    <h2>Related Atlas pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-process-audit/">SAP Process Audit</a> — structured diagnostic frame for cross-process audits.</li>
      <li><a href="/atlas/diagnostics/sap-incompletion-procedure-diagnostics/">SAP Incompletion Procedure Diagnostics</a> — example of how specific SAP diagnostics surface hidden requirements.</li>
    </ul>
  </section>

  <section>
    <h2>Verification status and limitations</h2>
    <p>This skill is a public working interpretation of AI-assisted requirements validation. It is not an official SAP, BABOK, or vendor guideline. The validation steps assume access to system documentation or a sandbox environment; if neither is available, the confidence labels will be less reliable. AI tools change frequently; the hallucination patterns described here are representative, not exhaustive. Use this skill as a structured starting point, not as a guarantee of accuracy.</p>
  </section>
</article>
