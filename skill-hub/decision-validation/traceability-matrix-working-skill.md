---
topics: ["decision-validation", "traceability-matrix"]
layout: default
title: "Traceability Matrix Drafting Working Skill"
description: "Map requirements to source, design, test, and release so that every requirement can be traced from origin to verification and no requirement is orphaned."
permalink: /skill-hub/decision-validation/traceability-matrix-working-skill/
last_modified_at: 2026-12-25
status: reviewed
verified: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/decision-validation/">Decision & Validation</a></li>
    <li aria-current="page">Traceability Matrix</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <p class="eyebrow">Skill Hub — Decision & Validation</p>
  <h1>Traceability Matrix Drafting Working Skill</h1>
  <p class="lead">Map every requirement from its origin through design, test, and release so that gaps, orphans, and untested requirements are visible before they become production defects.</p>

  <section>
    <h2 id="listen-scope-links-evidence-candidate">Listen: scope, links, evidence and candidate</h2>
    <p>The principle is simple: trace the version, not just the name. A connection between a requirement and a test tells us what we intended to verify. It does not tell us that the right version of the software was tested, or that the result is still relevant. That distinction matters most when a release is close and several teams are changing the same business process.</p>
    <p>Imagine that you are responsible for an order intake service. The service receives an order from a customer&#x27;s portal and creates a sales order in the enterprise system. The project looks almost finished. The requirements are approved, the design has been reviewed, and the testing dashboard is green. Someone asks if we can deploy on Monday. You open the traceability matrix. Every row has a requirement, a design reference and a test reference. There are no empty cells. Would you approve the release?</p>
    <p>I would first want to know which question the green status answers. Are all requirements connected to tests? Have the tests actually been executed? Were they executed against the software we plan to deploy? These are three different questions. A good traceability matrix lets us answer each one separately.</p>
    <h3>A change that looks small</h3>
    <p>Let us give the order service a specific business rule. A request arrives with a customer identifier, an order identifier and the items to purchase. The business wants protection against duplicate orders. A timeout in the portal should not create another sales order when the portal sends the same request again. The initial requirement says the external order identifier is unique across the entire portal.</p>
    <p>The engineers build a small service with a database record for each accepted identifier. The service checks this record when it receives a new request. If that identifier has already been processed, the service returns the earlier outcome rather than creating a second order. The design also describes what happens when the service cannot tell whether the remote system has accepted the request yet.</p>
    <p>Now the business adds another sales channel. It turns out that two channels can issue the same order number. The number still identifies an order within one channel, but it does not identify an order across the whole enterprise. If the service continues to use only the order number, it might return another channel&#x27;s order. That could be both a business error and an information access problem.</p>
    <p>The revised requirement uses two fields together: channel and external order identifier. An identity belongs to the authorised channel. The policy for repeated requests still applies, but the scope has changed. This is not a cosmetic edit. It changes the meaning of the identity used by the database, the service and, potentially, every downstream consumer that displays or reconciles the business order.</p>
    <p>The acceptance tests need to change as well. Repeating the same identifier within channel A must not create another order. Sending that number from authorised channel B must be treated as a separate order. A request must not retrieve channel A&#x27;s result if the caller is not authorised to see it. If the same channel and identifier arrive with different order details, the service must follow an agreed conflict policy rather than silently creating a second order or overwriting the first. Existing records need a migration decision too. We cannot simply assume that changing the key in new code fixes existing data.</p>
    <h3>A matrix is a view of relationships</h3>
    <p>Think about a traceability matrix as a map with directions. The source tells us why an obligation exists. The requirement states the obligation. A design describes how the system will meet it. An acceptance criterion describes a condition we must verify. A test exercises that condition. A test result records what happened. The release identifies what software and configuration will actually be delivered. Each arrow has a meaning.</p>
    <p>In the simplest spreadsheet, all these objects appear in a row. That is perfectly reasonable for a small project. However, there is no rule that each requirement has exactly one test. Our duplicate protection requires several tests. One test can also provide evidence for multiple criteria if the observations really support each one. A database constraint and an application flow may both contribute to a single requirement. It is more natural to store those relationships as separate links when the project grows.</p>
    <p>There is another reason I like the map analogy. You can follow it in either direction. If the business changes its identity policy, we can follow the links forward toward designs, test cases, data migration and release candidates. If a defect appears in production, we can follow the links backward to the design and the requirement that defined the expected result. If there is no path, it does not automatically mean the software is wrong. It means we have found a gap in our knowledge that needs investigation.</p>
    <p>A map becomes useful only when its landmarks are precise. Take requirement R17. Suppose the first version describes an identifier unique across all channels and the second version describes an identifier unique within a channel. An ordinary link that says test T12 verifies R17 is now ambiguous. We need to know whether the link refers to version one or version two. We also need to know which revision of T12 contains the new expected outcomes.</p>
    <p>The stable identifier helps us find the history of an object. The revision tells us which meaning we are discussing. Do not overwrite yesterday&#x27;s meaning when you approve today&#x27;s. Otherwise, yesterday&#x27;s successful test can appear to validate a rule which did not exist at the time.</p>
    <h3>Four different kinds of evidence</h3>
    <p>I would separate four kinds of information on the release view. The first is the approved scope. For our example, it might contain the revised identity requirement, including all the criteria we just discussed. That scope is agreed by the relevant business and technical owners. A later change should go through change control rather than appearing silently in a generated report.</p>
    <p>The second is planned coverage. We have named the design components and written tests for each criterion. It is now possible to ask whether both channels are covered, whether the conflict policy is covered and whether we have designed the access check. We still have no evidence that any of these behaviours work.</p>
    <p>The third is execution evidence. A test runner has actually run a particular revision of the test against a particular build in an identified environment. It has recorded an outcome and, ideally, the observation that supports it. A pass without the right build is historical information. A planned test is not an executed test. A test with a missing result is unknown, not successful.</p>
    <p>The fourth is the release identity. Which build, container image, package or transport set do we plan to deploy? What configuration needs to travel with it? Can we show that the test evidence applies to those contents? If the build changes after the tests complete, we have a new candidate. Some evidence may be reusable under a documented impact analysis. But copying the previous green status across without that decision is not a safe default.</p>
    <p>For example, a change to a database uniqueness constraint may require testing both the service and the migration of existing records. A documentation correction might not require rerunning every integration test. This is where an architect uses judgment. The matrix does not replace that judgment. It gives us the information to make it explicit.</p>
    <h3>How to make the links useful in practice</h3>
    <p>Start by recording stable references. If your requirements live in an application lifecycle management tool, use the work item identifiers instead of a title that might change. Keep the accepted requirement revision or an approved baseline reference. Link the relevant criteria, the design decisions and the implementation changes. If the tool does not retain all the versions you need, record an explicit reference to an immutable export or commit rather than assuming a mutable web page is the evidence.</p>
    <p>In a small project I would begin with two sheets. One lists requirements, versions and criteria. The other lists links and their targets. Test runs belong in a third list if there are repeated executions. This saves you from putting six test IDs and six dates into one spreadsheet cell. You can then group the relationships into a readable release view rather than asking everyone to maintain a very wide matrix.</p>
    <p>Tools such as Azure Boards, Azure Pipelines and Azure Test Plans already support links between work items, code changes, builds and tests. That gives a team a practical place to start. But the fact that a work item appears in a successful build does not in itself establish satisfaction of every acceptance criterion. Configure and maintain the links according to your team&#x27;s version and release policy. A project using GitHub can associate pull requests and commits with work items, retain test results against the corresponding build, and record which artifact is deployed. For software packages that support it, artifact attestations can help establish where an artifact was built and from which source. An attestation is provenance, not proof that the business rule is correct.</p>
    <p>In an SAP landscape, the same discipline applies to changes carried by transports and to configuration in a particular system or client. Identify the approved transport set, verify what was actually imported and record the environment of the relevant tests. If a remote service or workflow changes without a corresponding SAP transport, the scope must include that change too. The business behaviour belongs to the process, not to one application team&#x27;s deployment tool.</p>
    <p>Where does an AI assistant fit? It can help an analyst find possible links in specifications, pull requests and test descriptions. The important word is possible. Suppose a model finds a test called Duplicate Order and connects it to the new channel-specific rule. The title sounds right, but the test may still execute the old global key scenario. A useful assistant should show the proposed link, the exact source and the reason it thinks they match. It should allow the analyst to reject the link or mark it for review. An application checks identifiers, revision references, release scope and authorised evidence deterministically. The model does not approve the requirement or assume that an unavailable test passed.</p>
    <h3>A release conversation you can actually have</h3>
    <p>Return to our Monday deployment. The matrix currently has two criteria in the revised rule selected for today&#x27;s demonstration: repeat in the same channel without another order, and allow a different channel to use the same number. The access and conflict criteria are important too; imagine they remain explicit entries in the wider release scope and must also be checked there. A simplified exercise cannot authorise the whole release.</p>
    <p>For the first two criteria, the report finds a design for the revised identity. Both tests are linked. But the first test was executed against the previous build and the second has not run at all. The planned coverage looks complete, while the actual release evidence is incomplete. We now have a useful answer for the release manager: we know exactly which results are missing and which build needs to be verified.</p>
    <p>Suppose the tests are run on the new candidate and both pass with the expected observations. The traceability check can now say that the two selected criteria have current passing evidence. That is a narrower claim than saying the entire release is ready. It does not cover penetration testing, load, recovery or an actual remote transaction. Equally, if tomorrow&#x27;s build changes, a report must not inherit today&#x27;s verdict blindly.</p>
    <p>A production defect can also teach us something about the matrix. Let us say someone reports that an order from channel B unexpectedly returns an order from channel A. Search for the affected behaviour, follow the links to the identity criterion and inspect the test evidence. Maybe the test existed, but the data contained different numbers for each channel. In that case the test never exercised the important collision. Maybe the test was fine, but production used a configuration that the test environment did not have. Maybe the requirement itself never addressed the channel boundary. These are different causes and they need different corrective actions.</p>
    <p>The mental model I would remember is scope, links, evidence and candidate. Scope says what we owe. Links say where we intend to prove it. Evidence says what actually happened. Candidate says to which release that evidence belongs. If any one of these is uncertain, name the uncertainty. The aim is not to produce a prettier table. It is to make the next engineering decision easier to explain, challenge and reproduce.</p>
  </section>

  <section>
    <h2 id="after-listening-versioned-traceability">After listening: distinguish planned coverage from current release evidence</h2>
    <p>For an illustrative two-criterion subset of the order-intake policy, link each criterion revision to its approved design revision and required test revisions. Build B2 includes the revised identity design; B1 does not. Each run specifies test revision, candidate, environment and execution sequence. The check treats every selected link as required. An absent run, latest failed or ambiguous result, missing observation or unlinked criterion cannot count as current passing evidence. Save as <code>trace.py</code> and run <code>python3 trace.py</code> with Python 3.10 or newer.</p>
    <pre><code class="language-python">from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Link:
    criterion: str
    revision: int
    design: str
    test: str
    test_revision: int

@dataclass(frozen=True)
class Run:
    test: str
    test_revision: int
    build: str
    target: str
    sequence: int
    outcome: str
    observation: str

def assess(scope, links, runs, builds, build, environment):
    # The candidate manifest lists approved design revisions.
    manifest = builds.get(build)
    if not scope or not manifest:
        return &quot;scope or candidate unknown&quot;, {}
    states = {}
    for criterion, revision in scope:
        selected = [l for l in links if
                    (l.criterion, l.revision) == (criterion, revision)]
        if not selected:
            states[criterion] = &quot;unlinked&quot;
            continue
        if any(not l.design or l.design not in manifest for l in selected):
            states[criterion] = &quot;design not in candidate&quot;
            continue
        evidence = []
        for link in selected:
            relevant = [r for r in runs if
                (r.test, r.test_revision, r.build, r.target) ==
                (link.test, link.test_revision, build, environment)]
            if not relevant:
                evidence.append(&quot;not executed&quot;)
                continue
            latest = max(r.sequence for r in relevant)
            current = [r for r in relevant if r.sequence == latest]
            if len(current) != 1:
                evidence.append(&quot;ambiguous result&quot;)
            elif current[0].outcome != &quot;pass&quot;:
                evidence.append(&quot;not passed&quot;)
            elif not current[0].observation.strip():
                evidence.append(&quot;observation missing&quot;)
            else:
                evidence.append(&quot;current pass&quot;)
        states[criterion] = next(
            (s for s in evidence if s != &quot;current pass&quot;), &quot;current pass&quot;)
    verdict = (&quot;selected criteria passed&quot; if
               all(s == &quot;current pass&quot; for s in states.values())
               else &quot;evidence incomplete&quot;)
    return verdict, states

scope = [(&quot;same-channel&quot;, 2), (&quot;different-channel&quot;, 2)]
links = [Link(&quot;same-channel&quot;, 2, &quot;identity-design@2&quot;, &quot;T12&quot;, 2),
         Link(&quot;different-channel&quot;, 2, &quot;identity-design@2&quot;, &quot;T13&quot;, 1)]
builds = {&quot;B1&quot;: {&quot;identity-design@1&quot;}, &quot;B2&quot;: {&quot;identity-design@2&quot;},
          &quot;B3&quot;: {&quot;identity-design@2&quot;}}
a = Run(&quot;T12&quot;, 2, &quot;B2&quot;, &quot;QA&quot;, 10, &quot;pass&quot;, &quot;one order after replay&quot;)
b = Run(&quot;T13&quot;, 1, &quot;B2&quot;, &quot;QA&quot;, 11, &quot;pass&quot;, &quot;two scoped orders&quot;)
both = [a, b]

def check(*, s=scope, l=links, r=both, m=builds, build=&quot;B2&quot;, env=&quot;QA&quot;):
    return assess(s, l, r, m, build, env)

checks = 0
def expect(actual, expected):
    global checks
    assert actual == expected, (actual, expected)
    checks += 1

expect(check()[0], &quot;selected criteria passed&quot;)
expect(check()[1][&quot;same-channel&quot;], &quot;current pass&quot;)
expect(check(r=[])[0], &quot;evidence incomplete&quot;)
expect(check(r=[])[1][&quot;same-channel&quot;], &quot;not executed&quot;)
expect(check(r=[a])[1][&quot;different-channel&quot;], &quot;not executed&quot;)
expect(check(r=[replace(a, build=&quot;B1&quot;), b])[1][&quot;same-channel&quot;], &quot;not executed&quot;)
expect(check(r=[replace(a, target=&quot;DEV&quot;), b])[1][&quot;same-channel&quot;], &quot;not executed&quot;)
expect(check(r=[replace(a, test_revision=1), b])[1][&quot;same-channel&quot;], &quot;not executed&quot;)
expect(check(l=[replace(links[0], revision=1), links[1]])[1][&quot;same-channel&quot;], &quot;unlinked&quot;)
expect(check(l=[links[0]])[1][&quot;different-channel&quot;], &quot;unlinked&quot;)
expect(check(l=[replace(links[0], design=&quot;identity-design@1&quot;), links[1]])[1][&quot;same-channel&quot;],
       &quot;design not in candidate&quot;)
expect(check(l=[replace(links[0], design=&quot;&quot;), links[1]])[1][&quot;same-channel&quot;],
       &quot;design not in candidate&quot;)
expect(check(build=&quot;B3&quot;)[0], &quot;evidence incomplete&quot;)
expect(check(build=&quot;unknown&quot;)[0], &quot;scope or candidate unknown&quot;)
expect(check(s=[])[0], &quot;scope or candidate unknown&quot;)
expect(check(r=[a,b,replace(a, sequence=12, outcome=&quot;fail&quot;)])[1][&quot;same-channel&quot;],
       &quot;not passed&quot;)
expect(check(r=[a,b,replace(a, sequence=9, outcome=&quot;fail&quot;)])[0], &quot;selected criteria passed&quot;)
expect(check(r=[a,b,replace(a, outcome=&quot;fail&quot;)])[1][&quot;same-channel&quot;], &quot;ambiguous result&quot;)
expect(check(r=[replace(a, observation=&quot; &quot;),b])[1][&quot;same-channel&quot;], &quot;observation missing&quot;)
expect(check(r=[replace(a, outcome=&quot;blocked&quot;),b])[1][&quot;same-channel&quot;], &quot;not passed&quot;)
expect(check(r=[replace(a, outcome=&quot;skipped&quot;),b])[1][&quot;same-channel&quot;], &quot;not passed&quot;)
extra = Link(&quot;same-channel&quot;, 2, &quot;identity-design@2&quot;, &quot;T14&quot;, 1)
expect(check(l=links+[extra])[1][&quot;same-channel&quot;], &quot;not executed&quot;)
c = Run(&quot;T14&quot;, 1, &quot;B2&quot;, &quot;QA&quot;, 12, &quot;pass&quot;, &quot;committed order inspected&quot;)
expect(check(l=links+[extra], r=both+[c])[0], &quot;selected criteria passed&quot;)
expect(check(s=scope+[(&quot;access&quot;,2)])[1][&quot;access&quot;], &quot;unlinked&quot;)
expect(check(r=[a,b,replace(a,build=&quot;B3&quot;, sequence=20,outcome=&quot;fail&quot;)])[0],
       &quot;selected criteria passed&quot;)
expect(check(env=&quot;UAT&quot;)[0], &quot;evidence incomplete&quot;)
print(f&quot;{checks} illustrative traceability checks passed&quot;)
</code></pre>
    <p>Expected: 26 illustrative traceability checks passed. Try changing one passing run to B1, a different test revision or DEV. The selected evidence becomes incomplete. A later failed execution on B2 cannot inherit an earlier pass. Nine deliberately faulty checker variants were rejected by the same assertions.</p>
    <p>This is a deterministic check of supplied fixture records, not an implementation or verification of order deduplication. It assumes trusted, unique criterion IDs in the scope, valid revision references and authoritative sequence numbers. It does not authenticate evidence, inspect actual build contents, establish absence of failures or prove production readiness. Extend the scope with authorised access, conflict, migration and recovery criteria; verify actual observations, environment and artifact identity with the responsible owners.</p>
    <h3>Further reading</h3>
    <ul>
      <li><a href="https://learn.microsoft.com/en-us/azure/devops/pipelines/test/requirements-traceability">Microsoft Learn: Requirements traceability</a></li>
      <li><a href="https://learn.microsoft.com/en-us/azure/devops/cross-service/end-to-end-traceability">Microsoft Learn: End-to-end traceability</a></li>
      <li><a href="https://docs.github.com/en/actions/concepts/security/artifact-attestations">GitHub Docs: Artifact attestations and provenance</a></li>
    </ul>
  </section>

  <section>
    <h2>What this skill is for</h2>
    <p>A requirement that cannot be traced to a test is a requirement that may never be verified. An acceptance test with no traceable criterion warrants review; regression and exploratory tests can instead trace to an identified risk or investigation objective. This skill creates and maintains traceability matrices that link requirements to their sources, design artifacts, test scenarios, and release packages. The matrix becomes a diagnostic tool: it reveals orphan requirements with no tests, orphan tests with no requirements, and gaps where design or implementation is missing. It indexes the evidence that auditors and release managers can inspect; the matrix alone is not proof that approved requirements have been satisfied.</p>
  </section>

  <section>
    <h2>When to use this skill</h2>
    <ul>
      <li>Requirements are approved and need to be tracked through design, build, and test.</li>
      <li>A requirement changes mid-project and you need to know which design documents, test cases, and code modules are affected.</li>
      <li>Test planning starts and you need to measure coverage: which requirements have tests and which do not.</li>
      <li>An audit or compliance review asks for evidence that all requirements were tested before release.</li>
      <li>A release is scoped and you need to bundle only the requirements, tests, and transports that belong together.</li>
      <li>A production defect occurs and you need to trace it back to the requirement it violates.</li>
    </ul>
  </section>

  <section>
    <h2>Real work situations</h2>

    <h3>SAP S/4 upgrade: order-to-cash process changes</h3>
    <p>An upgrade project changes pricing procedures, delivery blocks, and billing routines. The traceability matrix maps each business requirement to the SAP functional design document, the configuration change in the transport request, the test scenario in the test tool, and the release package. Without the matrix, a changed pricing requirement may not be included in the test scope, leaving incorrect invoice pricing undetected.</p>

    <h3>Integration project: e-commerce order intake</h3>
    <p>A new e-commerce channel sends order requests to SAP through an integration service. The matrix maps an approved order-creation time target to the interface design, mapping specification, integration scenarios, observed timing and monitoring policy, and deployed release. The same method applies to web APIs and event consumers. Without the matrix, the monitoring alert is built but never linked to the requirement, so when the alert fires in production, no one knows which requirement it validates or who owns the response.</p>

    <h3>Regulatory compliance: customer master data validation</h3>
    <p>A tax regulation requires that customer tax numbers be validated before invoice creation. The matrix maps the regulatory source to the validation rule in the business rules catalog, the MDG change request configuration, the test scenario for invalid tax numbers, and the audit report. Without a reliable link to the actual test result, the audit may not be able to demonstrate that the approved control was verified.</p>
  </section>

  <section>
    <h2>Inputs required</h2>
    <ul>
      <li>Approved requirements list with unique IDs and source references.</li>
      <li>Design documents: functional specifications, configuration guides, interface mappings, workflow definitions.</li>
      <li>Test plan or test scenario set with IDs and descriptions.</li>
      <li>Release plan or transport list showing what will be deployed and when.</li>
      <li>Source documents: stakeholder requests, regulatory texts, defect reports, change requests.</li>
      <li>Tool selection: spreadsheet, ALM tool (Jira, Azure DevOps), or simple Markdown table.</li>
      <li>Change log or version history of requirements, designs, and tests (if available).</li>
    </ul>
  </section>

  <section>
    <h2>Questions to ask</h2>
    <ul>
      <li>Which requirement has no design artifact? Who will create it?</li>
      <li>Which requirement has no test scenario? Is it untested or was the test never written?</li>
      <li>Which test scenario does not trace to any requirement? Is it an orphan test or a missing requirement?</li>
      <li>Which design change affects which requirements, and have the related tests been updated?</li>
      <li>Which requirements are included in the upcoming release, and do they have complete traceability chains?</li>
      <li>Which requirements were deferred, and are they excluded from the current release traceability?</li>
      <li>What is the minimum viable traceability: source → requirement → test → release, or do we need more dimensions?</li>
    </ul>
  </section>

  <section>
    <h2>Working method</h2>
    <ol>
      <li><strong>List all requirements.</strong> Create a column with requirement IDs and short descriptions. Include status: approved, deferred, or changed.</li>
      <li><strong>Identify traceability dimensions.</strong> Decide which columns you need. Minimum: Source → Requirement → Design → Test → Release. Add columns for Owner, Priority, or Compliance if needed.</li>
      <li><strong>Map requirements to sources.</strong> For each requirement, link to the stakeholder request, regulation, defect, or change request that originated it. If a requirement has no source, flag it as orphan.</li>
      <li><strong>Map requirements to design.</strong> For each requirement, link to the functional specification, configuration document, or code module that implements it. If a requirement has no design link, flag missing design evidence; investigate rather than infer implementation state.</li>
      <li><strong>Map requirements to tests.</strong> For each requirement, link to the test scenario or test case that verifies it. If a requirement has no test link, flag missing planned coverage; inspect actual current results separately.</li>
      <li><strong>Map requirements to releases.</strong> For each requirement, link to the release package, transport request, or deployment plan that contains it. If a requirement is approved but not assigned to a release, flag it as unscheduled.</li>
      <li><strong>Identify gaps and orphans.</strong> Scan the matrix for empty cells, broken links, and mismatches. Produce a Gap Report with severity and owner.</li>
      <li><strong>Establish change control.</strong> When a requirement changes, update all downstream links. When a test is added, link it to the requirement. When a release is scoped, verify all included requirements have complete chains.</li>
      <li><strong>Maintain and review.</strong> Agree a maintenance cadence with the owners; resolve material changes before a release decision. Review regularly for gaps and stale links.</li>
    </ol>
  </section>

  <section>
    <h2>Decision rules</h2>
    <ul>
      <li>If an in-scope testable criterion has no sufficient current evidence, flag it as a release readiness gap. Do not equate definition of a test with an executed pass.</li>
      <li>If a test has no traceable basis, investigate its purpose; link to an approved criterion or known risk, or document its retirement. Do not invent a requirement or delete useful regression tests merely to clear a warning.</li>
      <li>If a requirement changes, assess all affected downstream links and evidence before the next decision. Preserve the previous baseline; explicitly justify any reused evidence.</li>
      <li>If a release excludes a requirement, document the deferral and remove the requirement from the release traceability.</li>
      <li>If a source document is updated, verify that linked requirements are still valid and update if not.</li>
      <li>If the matrix has more than seven dimensions, consider splitting into multiple matrices to avoid unreadability.</li>
      <li>If a requirement is approved but has no design or release assignment, it is not ready for build.</li>
    </ul>
  </section>

  <section>
    <h2>Deliverables</h2>
    <ul>
      <li><strong>Traceability Matrix</strong> — Table or tool artifact linking requirements to source, design, test, and release. See template below.</li>
      <li><strong>Gap Report</strong> — List of missing sources, design links, planned coverage and current execution evidence, with severity and owner.</li>
      <li><strong>Orphan Register</strong> — Running list of items that were removed from the matrix and why, for audit trail.</li>
    </ul>
  </section>

  <section>
    <h2>Templates</h2>

    <h3>Traceability Matrix (Markdown compact)</h3>
    <pre><code>---
artifact: Traceability Matrix
id: TM-001
project: &lt;Project Name&gt;
dimensions: Source, Requirement, Design, Test, Release
last_updated: YYYY-MM-DD
---

| Req ID | Requirement | Source | Design Doc | Test Scenario | Release | Status | Owner |
|--------|-------------|--------|------------|---------------|---------|--------|-------|
| REQ-001 | &lt;Short description&gt; | SRC-001 | FSD-001 | TS-001 | REL-1.0 | planned | &lt;Name&gt; |
| REQ-002 | &lt;Short description&gt; | SRC-002 | — | TS-002 | REL-1.0 | missing design | &lt;Name&gt; |
| REQ-003 | &lt;Short description&gt; | — | FSD-003 | TS-003 | REL-1.0 | orphan source | &lt;Name&gt; |
| REQ-004 | &lt;Short description&gt; | SRC-004 | FSD-004 | — | REL-1.0 | untested | &lt;Name&gt; |

## Gap Report

### Untested Requirements
- REQ-004: &lt;description&gt;. Action: &lt;what to do&gt;. Owner: &lt;name&gt;. Due: &lt;date&gt;.

### Orphan Tests
- TS-005: &lt;description&gt;. No linked requirement. Action: investigate the test basis and retain legitimate regression coverage. Owner: &lt;name&gt;.

### Missing Design Links
- REQ-002: &lt;description&gt;. No design document. Action: create FSD. Owner: &lt;name&gt;. Due: &lt;date&gt;.

## Change Log
| Date | Change | Affected Req IDs | Updated By |
|------|--------|------------------|------------|
| YYYY-MM-DD | &lt;description&gt; | REQ-001, REQ-002 | &lt;Name&gt; |
</code></pre>

    <p>These matrix rows are planning examples, not executed test evidence. In a real release, maintain a separate execution register with criterion revision, test revision, candidate ID, test environment, result ID, observed outcome and execution time. A planned row becomes current pass only after the required results have been checked for the intended candidate and environment.</p>

    <h3>Traceability Matrix (spreadsheet compact)</h3>
    <pre><code>Columns: Req ID | Requirement | Source ID | Source Type | Design Doc | Test ID | Release | Status | Owner | Gap Notes

Status values: planned | current pass | stale | failed | evidence missing | missing design | deferred

Use conditional formatting to highlight missing or stale evidence (yellow), failed checks (red), and current passing evidence (green). Never assign green merely because a test is linked.
</code></pre>
  </section>

  <section>
    <h2>Quality checklist</h2>
    <ul>
      <li>Every approved requirement traces to at least one source document or stakeholder request.</li>
      <li>Every approved requirement traces to at least one design artifact or implementation item.</li>
      <li>Every in-scope testable criterion traces to sufficient planned tests and their current results, or an explicit gap.</li>
      <li>Every in-scope requirement traces to the exact candidate; approved deferrals remain visible.</li>
      <li>No test scenario exists without a linked requirement, unless it is explicitly labeled as regression or exploratory.</li>
      <li>The matrix records accepted revisions and is updated before any affected decision; ownership and cadence are agreed.</li>
      <li>All gaps are documented in a Gap Report with severity, owner, and due date.</li>
    </ul>
  </section>

  <section>
    <h2>Common mistakes</h2>
    <ul>
      <li><strong>Creating the matrix after testing is complete.</strong> Consequence: the matrix is a backward-looking record, not a planning tool. Gaps are discovered too late to fix.</li>
      <li><strong>Not updating the matrix when requirements change.</strong> Consequence: the matrix becomes stale, tests verify outdated requirements, and release scope is unclear.</li>
      <li><strong>Adding too many dimensions.</strong> Consequence: the matrix becomes unreadable and maintenance is abandoned. Use a compact release view built from separate relationships when a single table becomes hard to maintain.</li>
      <li><strong>Treating traceability as a one-time documentation task.</strong> Consequence: the matrix is accurate on day one and wrong by day ten. Traceability is a living artifact.</li>
      <li><strong>Not linking to the actual artifact IDs.</strong> Consequence: the matrix says "see FSD" but does not name the document, so no one can find it.</li>
    </ul>
  </section>

  <section>
    <h2>Weak output vs Strong output</h2>

    <h3>Weak output</h3>
    <p>A sparse table with vague references and no status: "Requirements are linked to designs and tests where applicable. Most requirements have coverage. Some gaps exist in the test area. The matrix is stored in the project folder." No requirement IDs, no test IDs, no release IDs, no gap owners, no due dates.</p>
    <p><strong>Why it fails:</strong> Cannot be used for planning, auditing, or release scoping. No one can find the artifacts. No one is accountable for gaps. The matrix is a decorative document.</p>

    <h3>Strong output</h3>
    <pre><code>---
artifact: Traceability Matrix
id: TM-S4-O2C-2026-001
project: S/4 Order-to-Cash Enhancement
last_updated: 2026-06-12
---

| Req ID | Requirement | Source | Design Doc | Test Scenario | Release | Status | Owner |
|--------|-------------|--------|------------|---------------|---------|--------|-------|
| REQ-101 | Credit limit block at 50k EUR | CR-2026-044 | FSD-101 | TS-101, TS-102 | REL-2.3 | planned | A. Kumar |
| REQ-102 | Emergency order bypass | CR-2026-044 | FSD-102 | — | REL-2.3 | untested | A. Kumar |
| REQ-103 | Incompletion procedure for incoterms | DEF-2025-891 | FSD-103 | TS-103 | REL-2.3 | planned | M. Chen |
| REQ-104 | Delivery block for incomplete orders | DEF-2025-891 | — | TS-104 | REL-2.3 | missing design | R. Patel |

## Gap Report — 2026-06-12

### Critical
- REQ-102 (Emergency order bypass): approved but no test scenario. Blocks REL-2.3. Action: create TS-105 by 2026-06-14. Owner: A. Kumar.
- REQ-104 (Delivery block): approved but no design document. Blocks REL-2.3. Action: create FSD-104 by 2026-06-15. Owner: R. Patel.

### Major
- TS-201 (Pricing check): no linked requirement. Orphan from REL-2.2. Action: verify if still needed or remove. Owner: M. Chen. Due: 2026-06-13.
</code></pre>
  </section>

  <section>
    <h2>Agent instructions</h2>

    <h3>AI Prompt Pattern</h3>
    <p><strong>Role:</strong> Traceability analyst for an enterprise SAP project.</p>
    <p><strong>Context:</strong> You have an approved requirements list, design documents, test scenarios, and a release plan. You need to build or update a traceability matrix.</p>
    <p><strong>Task:</strong> Create a Traceability Matrix linking requirements to source, design, test, and release. Identify gaps and orphans. Produce a Gap Report with severity and owner.</p>
    <p><strong>Output format:</strong> Markdown table with columns: Req ID, Requirement, Source, Design Doc, Test Scenario, Release, Status, Owner. Follow with a Gap Report section.</p>

    <ul>
      <li><strong>Always use actual artifact IDs.</strong> Do not write "see FSD." Write "FSD-101."</li>
      <li><strong>Flag missing evidence and distinguish planned, executed, failed, stale and unknown states. Never infer a passing result from a link.</li>
      <li><strong>Update the matrix when requirements change.</strong> Do not produce a static snapshot. Include a change log.</li>
      <li><strong>Keep dimensions practical.</strong> Use a compact view; keep distinct relationships, revisions and execution records in the underlying data.</li>
      <li><strong>Do not invent artifacts.</strong> If a design document does not exist, flag it as missing. Do not make up an ID.</li>
      <li><strong>Link to Atlas diagnostics</strong> when requirements touch SAP processes. For example, order-to-cash requirements should reference <a href="/scenarios/delivery-billing-block-order-to-cash-delays/">Delivery Billing Block Order-to-Cash Delays</a> for process context.</li>
    </ul>
  </section>

  <section>
    <h2>Related skills</h2>
    <ul>
      <li><a href="/skill-hub/business-analysis/requirements-elicitation-working-skill/">Requirements Elicitation Working Skill</a> — Use to produce the requirements list that feeds the matrix.</li>
      <li><a href="/skill-hub/business-analysis/acceptance-criteria-working-skill/">Acceptance Criteria Working Skill</a> — Use to define the test scenarios that trace to requirements.</li>
      <li><a href="/skill-hub/decision-validation/test-scenario-derivation-working-skill/">Test Scenario Derivation Working Skill</a> — Use to create the test scenarios that populate the Test column.</li>
    </ul>
  </section>

  <section>
    <h2>Related Atlas pages</h2>
    <ul>
      <li><a href="/atlas/diagnostics/sap-process-audit/">SAP Process Audit</a> — Diagnostic context for linking requirements to actual process behavior and system checks.</li>
      <li><a href="/scenarios/delivery-billing-block-order-to-cash-delays/">Delivery Billing Block Order-to-Cash Delays</a> — Scenario with traceability from business pain to process touchpoints and system checks.</li>
    </ul>
  </section>

  <section>
    <h2>Verification status and limitations</h2>
    <p>This skill is a public working interpretation of traceability practices. It is not official IEEE, CMMI, or SAP documentation. It focuses on practical traceability for enterprise projects where requirements must be demonstrably tested before release.</p>
    <p>Known limitations: the skill assumes requirements have unique IDs and that design and test artifacts exist or can be created. The local checker illustrates a small versioned traceability view; it does not establish automated trace extraction, authentic build provenance or actual execution in an enterprise system. It does not address regulatory traceability for safety-critical systems or medical devices.</p>
  </section>
  <section>
    <h2>Update log</h2>
    <ul><li><time datetime="2026-12-25">25 December 2026</time>: added a spoken walkthrough of changing order identity and versioned release evidence, clarified planned versus executed coverage and reviewed the release rules; ran 26 illustrative local checks and nine deliberately faulty variants.</li></ul>
  </section>
</article>
