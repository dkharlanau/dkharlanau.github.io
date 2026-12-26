---
layout: default
title: "SAP Transformation Recovery Framework"
description: "A management-level framework for recovering SAP transformation programmes that are adding complexity faster than they are reducing risk."
permalink: /atlas/concepts/sap-transformation-recovery-framework/
atlas_section: concepts
domain: Business operations
subdomain: SAP transformation recovery
concept_type: decision framework
sap_area: Transformation architecture and operating model
business_process: Cross-process operations
status: reviewed
verified: true
level: 2
last_reviewed: 2026-07-25
author: Dzmitryi Kharlanau
tags:
  - concepts
  - transformation
  - architecture
  - integration
related:
  - /atlas/concepts/sap-extension-retain-rebuild-retire-framework/
robots: index,follow
sitemap: true
last_modified_at: 2026-12-26
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/concepts/">Concepts</a></li>
    <li aria-current="page">SAP Transformation Recovery Framework</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Knowledge Atlas</p>
    <h1>SAP transformation recovery framework</h1>
    <p class="note-subtitle">Recovery starts when the programme stops confusing movement with simplification.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <h2 id="listen-own-prove-retire">Listen: own, prove, retire</h2>
    <p><strong>Principle: a transformation wave is only useful if the organisation can operate the resulting transition state.</strong> Recovery is not primarily about making a delayed project move faster. It begins by finding the business responsibilities that became harder to exercise during the transformation and making the next architectural change reduce that difficulty.</p>
    <p>Imagine an organisation moving from an old ERP landscape to SAP S/4HANA in several waves. The first group of sales organisations has moved. Some fulfilment and accounting processes still run in connected systems. A temporary interface was added to keep the two environments in touch. A spreadsheet reconciliation was introduced to check the new flow. During the next wave a second team adds a different reconciliation and a support group begins to correct outstanding records by hand. Each decision made sense locally. Six months later, the programme has delivered several milestones, but it takes three people and two systems to explain why a delivery cannot be invoiced. The problem is not necessarily that an interface is broken. The problem is that the business state, the technical state and the operational responsibility have become difficult to bring together.</p>
    <p>This is the kind of situation for which I would use a recovery framework. The objective is not to find someone to blame, redesign every application, or announce a new methodology. It is to restore the ability to make and execute a sound decision in a landscape that is already operating. There will be customers, documents, contractual commitments and people who cannot wait for the target architecture to arrive. We have to take their current process seriously.</p>
    <h3>Investigate the operating state, not the milestone chart</h3>
    <p>A useful distinction is between current architecture, transition architecture and target architecture. The current architecture is the actual collection of applications, responsibilities and connections that exists today. A target describes the arrangement we intend to reach. A transition describes an intermediate configuration that the business must use on the way there. Think of rebuilding a railway while keeping some tracks open. You may need a temporary platform. But as long as passengers are using it, that platform is a real part of the railway. Someone has to maintain it, and removing it requires a safe alternative. A slide showing the final station does not tell you how to operate the temporary one.</p>
    <p>In the ERP example, the transition might involve an order captured in the new system and delivery progress arriving from an old warehouse solution. For the business, the order still has to be fulfilled, invoiced or legitimately cancelled. If a customer service employee changes the order, which application has the authority to accept the change? If the warehouse has already started work, which process checks whether changing the order is still allowed? Which record tells finance what can be billed? These questions are not answers to the same question about which application is the system of record. They concern distinct business responsibilities. A system may own the order while another owns the observed result of a physical warehouse operation.</p>
    <p>The architect's first task is to choose one flow with a real operating problem. Follow an order from acceptance to shipment and billing. Use a completed example and a failed example within the same scope. Draw the desired business documents and the actual documents. Mark the system that can make each change, the connection that transfers the result and the team that owns the exception. Compare the timestamps, identifiers and versions that the teams can legitimately inspect. The result should be a short map that shows which responsibilities are clear and which require a decision. This cannot be done from the transport list alone because a successful deployment tells us little about whether an end-to-end commitment was completed.</p>
    <p>Monitoring tools can make that investigation faster. SAP Cloud ALM offers integration and exception monitoring for supported connected components as well as business process monitoring with relevant key performance indicators. Its <a href="https://help.sap.com/docs/cloud-alm/applicationhelp/business-process-monitoring">business process monitoring documentation</a> explains the process views, and SAP's <a href="https://help.sap.com/docs/sap-btp-guidance-framework/integration-architecture-guide/end-to-end-integration-monitoring">integration architecture guidance</a> describes how integration monitoring brings together technical information across components. Configure the appropriate supported scope and permissions first. An apparently empty monitoring dashboard might mean that the flow was quiet, or that evidence was not collected. A successful transmission does not prove that the receiving application created the expected business document. Monitoring helps us ask better questions; it is not a substitute for defining the expected business outcome.</p>
    <h3>Reduce transition debt without removing a necessary control</h3>
    <p>The phrase technical debt is familiar to developers. They often use it to describe a design choice that saves time now but raises the cost of future changes. Transition architecture has an additional kind of debt. A temporary connection, workaround, reconciliation or manual control may be necessary precisely because the programme is halfway through a migration. That does not make it a mistake. The debt appears when the purpose of the temporary component becomes unclear, the team cannot say when it can leave, or someone makes a permanent dependency on it without updating the plan.</p>
    <p>Imagine the first reconciliation sheet checks that orders accepted in the new system reached the old fulfilment system. It might be a sensible temporary control. The second spreadsheet now tracks delivery results because the new billing process has encountered exceptions. Do not simply delete the first spreadsheet because the programme wants fewer manual tasks. If it is the only way that missing accepted orders are detected, removing it makes the dashboard look cleaner while losing a control. Equally, do not assume that both spreadsheets need to survive into the target state. We should identify the business failure each control detects, decide what future evidence will detect it instead, and make the replacement independent enough to verify the actual flow.</p>
    <p>For each temporary item, I would write down five things: what business responsibility it protects, what depends on it today, who owns it, what observable condition permits its retirement, and when that condition will be reviewed. The review date is important, but it is not the retirement condition. An interface can reach the end of its scheduled lifespan while an active downstream process still needs it. On the other hand, an expired item that always receives a new date without a decision is a warning sign. The owner of the exception should explain why we still need it, how it will be controlled and which work is required to get rid of it. A date is useful for asking the question; evidence answers it.</p>
    <p>Let us take one concrete decision. The old order-status bridge is still sending warehouse progress into the new SAP environment. A project manager wants to remove the bridge in the next release. The warehouse team confirms that its current process still depends on that route. Even if the replacement interface has passed a technical test, we cannot remove the existing route until the business population it covers has a verified successor. We should know which orders remain open, which systems will complete them, which outstanding changes will use the new route, and how the support team will find an order that did not arrive. A new consumer that is tested only with newly created records may leave the old population uncovered. The decision depends on the operational transition, not on the creation date of the new integration.</p>
    <p>That is different from deciding whether a custom extension should be retained or rebuilt. An extension portfolio decision asks whether the responsibility should continue and where to implement it. A transition debt decision asks whether its temporary arrangement can be removed at this stage without losing a responsibility or control. The two decisions can interact, but they should not be collapsed into a single work item with a green status.</p>
    <h3>Restore authority before increasing delivery speed</h3>
    <p>When a programme is under pressure, an obvious response is to add more people and run more work in parallel. Parallel work can help if the separate parts have stable responsibilities. If the central problem is ambiguous authority, however, more delivery may produce more contradictory rules. Suppose two teams change how a sales order is released. Each makes its own flow faster, but each assumes that the other system still checks the final version. The result is a process that may now permit a decision which neither team intended to permit. The recovery action is to settle the authority question before asking the developers to deliver another implementation.</p>
    <p>An ownership map is useful here only when it is precise enough to guide a decision. Do not list SAP as the owner of everything and label the rest of the landscape external. For each critical business action and relevant scope, specify which service or system accepts the change, which other systems hold a view, who can approve an exception, and how the support team recognises the expected result. An application may hold a copy of an address for local delivery purposes without having the authority to change the customer master. Similarly, a warehouse solution can report a confirmed physical event without becoming the owner of every order attribute. The logical boundary is about what the system is allowed to decide, not about how many systems exist.</p>
    <p>Now split the next change into steps with explicit outcomes. Clarify which scope is already operating under the new authority. Resolve the critical unsupported scope first. Introduce the minimum necessary control or connection. Test the complete outcome and let the operating team practise handling the exception. Only then retire the redundant transition component when its dependencies and successor evidence allow it. In that sequence we can verify the effect of each decision. If everything is bundled into a single large wave, a problem may leave the organisation unsure which part to roll back and which business changes have already occurred. Reversing a deployment does not automatically reverse shipments, payments or commitments that happened after it.</p>
    <p>There is a commercial consequence. Every extra interface or manual reconciliation has a cost in monitoring, incidents, testing and onboarding. Some of these costs belong in the temporary transition budget; others will remain after the project team leaves. If a programme measures only the capital investment and the number of released features, the operational cost can simply move from the project to the support organisation. I would ask the sponsor to pick a small number of operating outcomes that should improve after the next wave. For example, fewer orders awaiting manual status correction, shorter time to identify the responsible team, or fewer parallel controls for the same business state. Define the population and time window, distinguish new orders from the historical backlog, and count unresolved items separately. A falling incident count may be less reassuring if the business also stopped reporting problems.</p>
    <h3>The recovery gate must be smaller than a new transformation programme</h3>
    <p>There is a risk that a recovery framework becomes another source of work. We could add a new register, weekly presentation, committee and thirty new attributes for every interface. Instead, take a single business flow and introduce a modest decision gate for the proposed change. The gate is an agreement on the evidence needed before the next wave can proceed. It does not replace normal testing, security, finance, business or change approvals.</p>
    <p>For example, the scope is one sales organisation and its order fulfilment and billing responsibility. Every in-scope critical action must have an identified current operational authority. The expected outcome must be independently defined for all sampled orders, including a difficult case and an outstanding historical item if the change affects that population. Outstanding exceptions must be visible, classified and owned. A critical unresolved exception stops the learning release decision. For every temporary component being removed, the gate checks that no active dependency still requires it and that the replacement control has been demonstrated on the affected scope. Finally the support team must demonstrate that it can diagnose the agreed failure case using the information and access it will have after handover.</p>
    <p>SAP Activate makes readiness, deployment and transition to operations part of the implementation methodology; SAP's <a href="https://learning.sap.com/courses/discovering-sap-activate-implementation-tools-and-methodology/describing-the-methodology-structure_d959f6fc-ebfc-4143-94b3-6b83a6339b8b">methodology overview</a> explains the phases and workstreams. The gate described here is an example of a small recovery decision record that can sit within that approach, rather than a claim to be a standard SAP quality gate. During a real programme, local controls, relevant contractual conditions and formal approvers still define whether deployment is authorised.</p>
    <p>What about an AI assistant? This is a useful place to use one carefully. A language model could review authorised architectural decision records and identify which temporary components lack retirement conditions. It could group support notes by business flow or propose questions for the recovery workshop. But ask it to attach the source evidence and distinguish a question from an established fact. A missing document might be inaccessible to the model rather than nonexistent. The model does not appoint the operational owner, clear a critical exception, approve a new wave or decide that the old interface is no longer required. Rules can check whether each required evidence item is present. People who own the business and operating responsibilities still need to decide whether the evidence is sufficient.</p>
    <p>The exercise after this article uses a small local decision record. It checks the exact scope and identities, distinguishes independently observed results from expected results, requires a current named owner and allows removal of a temporary bridge only when dependencies and replacement checks support it. It is a deterministic teaching model. It does not inspect SAP, perform testing in a real environment or grant a release approval. If the proposed wave changes, the old evidence must not silently apply to the new one.</p>
    <p>The question I would take into a recovery workshop is simple: if the programme stops tomorrow, who can operate what we have built today? If that answer depends on a particular developer, a private spreadsheet or an undocumented assumption, the transformation has work to do. We can remember the method with three words: <strong>own, prove, retire.</strong> Establish present authority, prove the next operational outcome and retire temporary arrangements only when the evidence supports it. The point of recovery is not just to make the next milestone possible. It is to make the organisation easier to operate after that milestone has passed.</p>
    <h2 id="after-listening-transition-recovery">After listening: test a transition decision</h2>
    <p>Run the following local Python example as <code>transition_review.py</code>. The plan contains independently stated expected outcomes, named authorities, a known exception inventory with severity, proposed bridge removal and an agreed support exercise. Evidence is supplied for the exact scope and revision. The gate returns reasons to withhold a proposed decision, or an empty list meaning only that this illustrative record has passed its checks. The strings are example references, not authenticated evidence. A real release requires independently collected complete populations, identity and approval verification, evidence integrity, current timestamps and authoritative sources for dependencies, exception severity and ownership. This model does not establish those facts, check live system access, test finance controls or authorize a release.</p>
    <pre><code class="language-python">"""Illustrative transition review, not a real SAP release authority."""
from copy import deepcopy

def evaluate(plan, evidence):
    reasons = []
    key = (plan["scope"], plan["revision"])
    if (evidence["scope"], evidence["revision"]) != key:
        return ["evidence belongs to another decision"]
    expected = plan["actions"]
    rows = evidence["observations"]
    identifiers = [r["action"] for r in rows]
    if len(identifiers) != len(set(identifiers)) or set(identifiers) != set(expected):
        reasons.append("observation population differs")
    for r in rows:
        action = r["action"]
        target = expected.get(action)
        if target is None:
            continue
        if not target["authority"]:
            reasons.append(f"{action}: missing authority")
        if r["authority"] != target["authority"]:
            reasons.append(f"{action}: authority differs")
        if not r["record_ref"] or not target["expectation_ref"]:
            reasons.append(f"{action}: missing record")
        if (not r["observed_by"] or not target["expected_by"]
                or r["observed_by"] == target["expected_by"]):
            reasons.append(f"{action}: independent observation missing")
        if r["outcome"] != target["outcome"]:
            reasons.append(f"{action}: outcome differs")
    issue_ids = [r["id"] for r in evidence["exceptions"]]
    if len(issue_ids) != len(set(issue_ids)) or set(issue_ids) != set(plan["known_exceptions"]):
        reasons.append("exception population differs")
    for issue in evidence["exceptions"]:
        if issue["id"] not in plan["known_exceptions"]:
            continue
        critical = plan["known_exceptions"][issue["id"]]
        if issue["critical"] != critical:
            reasons.append(f"{issue['id']}: severity differs")
        if issue["open"] and (critical or not issue["owner"] or not issue["review_date"]):
            reasons.append(f"{issue['id']}: unresolved exception")
    removals = evidence["removal_checks"]
    bridges = [r["bridge"] for r in removals]
    if len(bridges) != len(set(bridges)) or set(bridges) != set(plan["remove"]):
        reasons.append("retirement population differs")
    for item in removals:
        bridge = item["bridge"]
        if bridge not in plan["remove"]:
            continue
        if item["active_dependencies"]:
            reasons.append(f"{bridge}: active dependency")
        if not item["owner"] or not item["replacement_record"]:
            reasons.append(f"{bridge}: replacement evidence missing")
        if set(item["covered_actions"]) != set(plan["remove"][bridge]):
            reasons.append(f"{bridge}: successor scope differs")
    support = evidence["support"]
    if (support["case"] != plan["support_case"] or not support["owner"]
            or not support["diagnosed"] or not support["record_ref"]):
        reasons.append("handover exercise missing")
    return reasons

def example():
    plan = {
        "scope": "sales-org-A",
        "revision": "wave-3-v2",
        "actions": {
            "new-order": {"authority": "new ERP", "outcome": "accepted",
                          "expected_by": "process-owner", "expectation_ref": "fixture-E1"},
            "open-order": {"authority": "warehouse", "outcome": "fulfilled",
                           "expected_by": "process-owner", "expectation_ref": "fixture-E2"},
            "billing": {"authority": "new ERP", "outcome": "billed",
                        "expected_by": "finance-owner", "expectation_ref": "fixture-E3"},
        },
        "known_exceptions": {"ISS-1": False},
        "remove": {"status-bridge": ["new-order", "open-order"]},
        "support_case": "missing-delivery-result",
    }
    evidence = {
        "scope": plan["scope"], "revision": plan["revision"],
        "observations": [
            {"action": a, "authority": r["authority"], "outcome": r["outcome"],
             "observed_by": "test-team", "record_ref": "fixture-O"+str(i)}
            for i,(a,r) in enumerate(plan["actions"].items(),1)
        ],
        "exceptions": [{"id": "ISS-1", "open": True, "critical": False,
                        "owner": "operations", "review_date": "example-next-review"}],
        "removal_checks": [{"bridge": "status-bridge", "active_dependencies": [],
                            "owner": "integration", "replacement_record": "fixture-R1",
                            "covered_actions": ["new-order", "open-order"]}],
        "support": {"case": "missing-delivery-result", "owner": "operations",
                    "diagnosed": True, "record_ref": "fixture-S1"},
    }
    return plan, evidence

def change(evidence, path, value):
    result = deepcopy(evidence)
    node = result
    for key in path[:-1]:
        node = node[key]
    node[path[-1]] = value
    return result

def checks():
    plan, evidence = example()
    assert not evaluate(plan, evidence)
    cases = [
        (["scope"], "other-sales-org"),
        (["revision"], "wave-3-v1"),
        (["observations"], evidence["observations"][:-1]),
        (["observations"], evidence["observations"]+[evidence["observations"][0]]),
        (["observations",0,"action"], "extra-order"),
        (["observations",0,"authority"], "legacy ERP"),
        (["observations",0,"outcome"], "delivered"),
        (["observations",0,"record_ref"], ""),
        (["observations",0,"observed_by"], "process-owner"),
        (["observations",0,"observed_by"], ""),
        (["exceptions"], []),
        (["exceptions"], evidence["exceptions"]*2),
        (["exceptions",0,"critical"], True),
        (["exceptions",0,"owner"], ""),
        (["exceptions",0,"review_date"], ""),
        (["removal_checks"], []),
        (["removal_checks"], evidence["removal_checks"]*2),
        (["removal_checks",0,"active_dependencies"], ["open-order"]),
        (["removal_checks",0,"covered_actions"], ["new-order"]),
        (["removal_checks",0,"replacement_record"], ""),
        (["removal_checks",0,"owner"], ""),
        (["support","case"], "unrelated-case"),
        (["support","diagnosed"], False),
        (["support","record_ref"], ""),
        (["support","owner"], ""),
    ]
    for path, value in cases:
        assert evaluate(plan, change(evidence, path, value)), path
    assert evaluate(change(plan, ["actions","new-order","authority"], ""), evidence)
    assert evaluate(change(plan, ["actions","new-order","expectation_ref"], ""), evidence)
    assert not evaluate(plan, change(evidence, ["exceptions",0,"open"], False))
    critical_plan = change(plan, ["known_exceptions","ISS-1"], True)
    honest_issue = change(evidence, ["exceptions",0,"critical"], True)
    assert evaluate(critical_plan, honest_issue)
    assert evaluate(critical_plan, evidence)
    assert not evaluate(critical_plan, change(honest_issue, ["exceptions",0,"open"], False))
    print("32 illustrative recovery checks passed")

if __name__ == "__main__":
    checks()
</code></pre>
    <p>Expected output: <code>32 illustrative recovery checks passed</code>. Try replacing the evidence revision with the preceding wave, removing the historical order from the observation set or retaining an active dependency. Each must prevent the demonstration gate from passing. Ask why a completed deployment and a resolved technical exception cannot prove that an old process population is covered.</p>
    <h3>Update log</h3>
    <ul><li><strong>2026-12-26:</strong> Added a podcast-ready explanation of transition architecture, operating authority, retirement evidence and support handover, with an offline decision model and 32 checks. No actual SAP environment, live migration or release approval tested.</li></ul>

    <h2>Core idea</h2>
    <p>Transformation programmes rarely fail because the target slide was wrong. They fail because temporary states become permanent, ownership stays blurred, and the cost of coordination grows faster than the value of the change. Recovery means restoring decision clarity: what should be simplified now, what debt is temporary, who owns each business state, and which parts of the programme are only moving complexity around.</p>
    <p>For a recovery workshop, choose one failed flow and reconstruct the expected documents and owners from the last successful run. Business-process monitoring can give the team a shared point of reference. <a href="https://help.sap.com/docs/cloud-alm/applicationhelp/integration-exception-monitoring">Integration &amp; Exception Monitoring</a>.</p>

    <h2>Signals that recovery is needed</h2>
    <ul>
      <li>More platforms, integrations, and exceptions exist after each wave, but fewer things feel simpler.</li>
      <li>Programme status is reported by milestones, while business teams complain about coexistence confusion and slower change.</li>
      <li>Temporary interfaces, dual controls, and reconciliation steps keep extending their expiry dates.</li>
      <li>Support incidents rise because nobody can tell which system, team, or rule currently owns the process.</li>
    </ul>

    <h2>Why common recovery attempts fail</h2>
    <ul>
      <li>They restart governance without removing the decisions that made the programme hard to operate.</li>
      <li>They push for more delivery speed when the real issue is unresolved state ownership.</li>
      <li>They review target architecture but ignore the transition architecture that the business is actually living with.</li>
      <li>They treat custom logic, data, integration, and support handover as separate workstreams when they are causing one operating problem.</li>
    </ul>

    <h2>What should be assessed first</h2>
    <ul>
      <li><strong>State ownership:</strong> for each critical process, which system is the operational writer today?</li>
      <li><strong>Temporary architecture:</strong> which bridges, facades, reconciliations, and parallel controls still exist, and what is their retirement condition?</li>
      <li><strong>Extension burden:</strong> which custom developments or sidecars make every wave slower?</li>
      <li><strong>Data reliability:</strong> where does master data or key mapping instability create cross-system confusion?</li>
      <li><strong>Support transfer:</strong> can operations actually run the new shape without rediscovering how it works?</li>
    </ul>

    <h2>Recovery workstreams</h2>
    <ul>
      <li><strong>Clarify authority:</strong> remove dual-write and ambiguous ownership where possible.</li>
      <li><strong>Simplify the transition state:</strong> retire temporary patterns that no longer have a justified purpose.</li>
      <li><strong>Re-sequence change:</strong> stop bundling architecture cleanup, process redesign, and platform migration into one opaque wave.</li>
      <li><strong>Rebuild decision controls:</strong> require explicit cost, risk, and retirement logic for new exceptions.</li>
      <li><strong>Stabilize the run state:</strong> treat support knowledge, monitoring, and release evidence as part of transformation, not as aftercare.</li>
    </ul>

    <h2>Architecture and organisational implications</h2>
    <p>Transformation recovery is not only a PMO exercise. It often requires architecture to approve less, not more; process owners to accept standardisation or explicit exceptions; and AMS to become part of programme design because the run state is where transition debt becomes visible.</p>

    <h2>Where AI may help, and where it will not rescue the programme</h2>
    <p>AI can help inventory temporary patterns, summarize dependency evidence, and accelerate document retrieval across a fragmented programme. It will not fix unresolved ownership, weak cutover design, or uncontrolled coexistence. Deterministic architecture and operating-model decisions still have to be made by people.</p>

    <h2>Expected decision outputs</h2>
    <ul>
      <li>A clear map of transition debt with retirement dates and owners.</li>
      <li>A shortlist of architectural and process simplifications that reduce future operating cost.</li>
      <li>A decision on which custom or temporary components should be retired before the next wave.</li>
      <li>A more realistic release and handover model for the transformed landscape.</li>
      <li>A shared definition of what "simpler after the programme" should actually mean.</li>
    </ul>

    <p>Recovery becomes possible when the programme stops asking how to deliver the next wave faster and starts asking which part of the landscape should become easier to live with afterwards.</p>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Article details</summary>
    <dl>
      <div><dt>Domain</dt><dd>Business operations</dd></div>
      <div><dt>Type</dt><dd>decision framework</dd></div>
      <div><dt>Reviewed</dt><dd>2026-07-25</dd></div>
    </dl>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related pages</h2>
    <ul>
      <li><a href="/atlas/concepts/sap-extension-retain-rebuild-retire-framework/">SAP Extension Retain, Rebuild, or Retire Framework</a></li>
      <li><a href="/atlas/concepts/composable-erp-for-sap-operations/">Composable ERP for SAP Operations</a></li>
      <li><a href="/atlas/concepts/sap-integration-architecture/">SAP Integration Architecture</a></li>
      <li><a href="/scenarios/custom-extensions-driving-sap-change-cost/">When SAP custom extensions make change slower and more expensive</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
