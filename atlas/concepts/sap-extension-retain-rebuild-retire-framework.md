---
layout: default
title: "SAP Extension Retain, Rebuild, or Retire Framework"
description: "A management-level framework for deciding which SAP custom developments should be kept, redesigned, replaced, or removed."
permalink: /atlas/concepts/sap-extension-retain-rebuild-retire-framework/
atlas_section: concepts
domain: Business operations
subdomain: SAP architecture and operating model decisions
concept_type: decision framework
sap_area: SAP extensibility and clean core
business_process: Cross-process operations
status: reviewed
verified: true
level: 2
last_reviewed: 2026-07-25
last_modified_at: 2026-12-25
author: Dzmitryi Kharlanau
source_links:
  - title: "SAP: Custom Code Migration Guide for SAP S/4HANA 2025"
    url: https://help.sap.com/doc/9dcbc5e47ba54a5cbb509afaa49dd5a1/2025.000/en-US/CustomCodeMigration_EndtoEnd.pdf
    schema_type: DigitalDocument
  - title: "SAP: Usage Data Collection"
    url: https://help.sap.com/docs/sap_netweaver_as_abap_for_soh_740/ba879a6e2ea04d9bb94c7ccd7cdac446/ca200f7002394c809d90873e19e5ac84.html
  - title: "SAP BTP Developer Guide: Develop"
    url: https://help.sap.com/docs/btp/btp-developers-guide/develop-abap
tags:
  - concepts
  - architecture
  - clean-core
  - custom-development
related:
  - /atlas/concepts/sap-transformation-recovery-framework/
robots: index,follow
sitemap: true
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/concepts/">Concepts</a></li>
    <li aria-current="page">SAP Extension Retain, Rebuild, or Retire Framework</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Knowledge Atlas</p>
    <h1>SAP extension retain, rebuild, or retire framework</h1>
    <p class="note-subtitle">Clean core decisions are useful only when they reduce future operating friction.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <h2 id="listen-responsibility-placement-retirement">Listen: responsibility, placement and retirement</h2>
    <p>The first decision about custom code is whether the business still needs the behaviour. Where the code runs is the second decision. If we reverse those two questions, a clean-core programme can spend a great deal of money rebuilding precisely the things that it should have removed.</p>

    <p>Imagine a distributor preparing for an SAP S/4HANA upgrade. The current system has a custom order check. Before a sales order is accepted, the system checks whether a product can be sold to a particular type of customer in a particular country. It also records a reason when the order is rejected. The original implementation is twelve years old. Nobody wants to break it, but every major release seems to require another round of testing. One architect proposes moving it to a separate application on SAP Business Technology Platform, or BTP. Another suggests replacing it with standard configuration.</p>

    <p>Both proposals could be sensible, but neither is ready for approval. We still have to understand exactly which decision the business needs. Is the rule a legal control? Does it protect an agreement with a supplier? Was it designed to compensate for something missing from a previous ERP release? These are three very different reasons for having a check. We cannot choose the right architecture until we know which reason applies.</p>

    <h3>Discover the responsibility, not just the source code</h3>

    <p>I would begin with an ordinary order. A customer asks to buy ten units of a product. What information does the system use to decide whether to accept that request? Where does the information come from? Who maintains it, and who can change it? What happens if the information is missing? Finally, what does the sales team see when an order is rejected?</p>

    <p>We can follow this path through the application and write down the obligations it reveals. The rule must use the relevant customer category, product and destination. It must return the right business decision at the point where an order becomes binding. It must explain a rejection to the people who can resolve it. And if the source of the rule is not available, the system must follow an agreed exception process. An empty answer cannot quietly become permission.</p>

    <p>Notice how we have changed the language of the discussion. We are no longer talking about keeping a program. We are talking about keeping a business capability. A capability is the ability to produce a defined outcome under particular conditions. The old program is only one implementation of that ability. It may contain several responsibilities that deserve different decisions.</p>

    <p>For instance, the current program could validate the order, prepare an error message and store a history of decisions. A standard check might replace the validation while leaving the reporting need open. Keeping the original code merely because we need its history would be excessive. Equally, deleting the history because we no longer need the validation would be careless. We need to separate the responsibilities before we can separate the code.</p>

    <h3>Usage tells us where to look</h3>

    <p>Now consider another extension, a report with no recorded executions in the last three months. Is this a good retirement candidate? It is a good candidate for investigation. That is different from permission to remove it.</p>

    <p>Suppose the report helps finance reconcile stock adjustments at year end. We collected usage information between February and April. Of course it looks unused. The observation took place during the wrong business cycle. A similar problem occurs with a recovery program that runs only after a rare integration failure. It can be valuable precisely because people rarely have to use it.</p>

    <p>SAP provides tools for analysing custom ABAP code. The Custom Code Migration application can use collected usage information to help define which code needs to be considered in a migration. The SAP S/4HANA 2025 migration guide advises collecting a long enough history to include period-end activities, ideally a full year. The precise tool and scope depend on the source system and release. Usage information is evidence about observed execution, not a complete map of business obligations.</p>

    <p>What would convince me that a report can disappear? I would look at the business calendar and monitoring coverage. I would investigate callers, scheduled jobs, interfaces, operational instructions, retained data and any external consumers. I would speak to the owner of the original responsibility. Then we would agree how to confirm that the business still works without the report. A documented decision to stop a report is not the same as a successful retirement.</p>

    <h3>Choose what needs to survive</h3>

    <p>There are four useful choices. We can retain the capability in its current form, replace it with standard functionality, rebuild it with a better design, or retire it entirely. These choices apply to a business responsibility rather than to every object in a technical inventory. One application may contain responsibilities that move in different directions.</p>

    <p>Retaining is reasonable if we have a genuine need, a supported implementation and an owner who can operate it. It may be the right short-term answer while an upgrade is already under pressure. But I would attach a review condition. If a retained extension later relies on an interface that is no longer supported, or requires twice the expected support effort, the decision must be examined again. Retain does not mean keep forever.</p>

    <p>Replacing with standard is attractive when the business accepts the standard result. Take our distributor. We might find a supported configuration that prevents the same prohibited sales. The test is not whether a configuration screen looks promising. It is whether the orders that must be accepted and rejected receive the expected result, including exceptions, authorizations and the moment of the check.</p>

    <p>Rebuilding is appropriate when we must retain a capability but the current implementation causes unacceptable friction. Suppose there is now a requirement to combine SAP order data with a supplier's product restrictions service. A separate validation component may have a useful role in communicating with that service. We would still have to decide what occurs during a delay, what restrictions are stored locally, how long they remain valid, and which application makes the final order decision.</p>

    <p>Finally, retirement is suitable when the need no longer exists. Perhaps a regional report was created for a process that closed two years ago. The business owner confirms that there is no successor requirement. Even here we need a transition plan. Retired software may have data that must be retained or exported, and integrations which expect a response. Deletion is usually the last step, not the first.</p>

    <h3>Where should a surviving extension live?</h3>

    <p>This is the point where clean core becomes a technical design question. A core system should use supported extension mechanisms and well-defined contracts, so that changes to the standard product do not unnecessarily break custom functionality. Clean core does not mean that every custom instruction has to run on another machine.</p>

    <p>SAP documents several forms of extensibility. Key user extensibility provides certain configuration and application extension options within the system. Developer extensibility using ABAP Cloud can support custom logic within an appropriate application environment through released interfaces and extension points. Side-by-side extensibility places a separate application on a platform such as BTP and connects it through supported APIs or events. The available choices depend on the edition, release and specific application.</p>

    <p>Here is the important distinction. Where must the business decision take effect? If the order check must prevent a transaction from being committed, a notification that arrives after the order was saved cannot replace it. An event-driven service is excellent for reviewing accepted orders or sending an alert. It is not automatically an appropriate place to enforce a rule before the order is accepted.</p>

    <p>Imagine implementing the check as a remote service called by the order process. What if the service is slow? Do we allow the order, reject it, or put it into a state that requires review? The business must authorize that policy. A network failure should never choose the policy for us. We would need a time limit, appropriate retry behaviour, visibility into failure, and a way to recover the order without accidentally creating it twice. A separate runtime can isolate some kinds of change, but it introduces another boundary we must manage.</p>

    <p>Where possible, I prefer a supported local control for an obligation that must be enforceable inside the order transaction. A separate component can help to maintain or distribute the information used by that control, if freshness and ownership are explicit. That is a design preference, not a claim that a suitable extension point exists for every order application. Check the actual system and the released contract for that purpose before promising the solution.</p>

    <h3>Measure the complete cost of a change</h3>

    <p>Let us return to the two competing proposals. Standard configuration costs money to adopt because people must learn it, data may need adjustment, and several order channels must be tested together. Rebuilding separately costs money too. We need to develop, deploy, monitor and support another service. It may also have advantages that neither of the other choices provides.</p>

    <p>Here is a small numerical example. Retaining the extension requires twenty thousand euros of immediate work and fifty-five thousand a year to operate and change. A standard replacement costs one hundred and twenty thousand to introduce, then twenty-five thousand per year. These are illustrative planning figures, not actual customer costs or SAP prices.</p>

    <p>Over three years, retaining costs one hundred and eighty-five thousand euros. Standard costs one hundred and ninety-five thousand. If we are only interested in the next three years, retaining wins on this simple calculation. Over five years, retaining costs two hundred and ninety-five thousand, while standard costs two hundred and forty-five thousand. The difference turns in favour of standard after about three years and four months, assuming the savings start immediately and costs stay constant.</p>

    <p>But we need to be honest about the biggest assumption. The standard process must actually meet the requirements. If we introduce fifteen thousand euros of extra annual manual work because it does not cover a meaningful exception, the apparent five-year advantage disappears. Even worse, if a required regulatory check fails, it does not matter that the spreadsheet predicted savings. We cannot treat an unacceptable control failure as a cheap architectural option.</p>

    <p>That is why I compare eligible options only after establishing process fit. Estimate costs using a shared time period, the same business scope and a realistic transition. Include recurring support, regression tests, platform consumption that really changes, and the time people spend coordinating deployments. An extension that is free to run can be expensive to change. A paid platform can be worth its cost if it enables a valuable capability with less overall friction.</p>

    <h3>Make retirement reversible until the evidence is sufficient</h3>

    <p>Before removing the current logic, I would plan the change like a small business migration. First collect examples of accepted and rejected orders and identify which applications rely on the result. Next test the target behaviour in a suitable environment. Separate any shadow comparison, where a proposed calculation is evaluated without deciding the actual order, from the authoritative check. A comparison must not accidentally send messages or post a second order.</p>

    <p>At cutover, agree who owns the active decision and how we will know if something has gone wrong. Do not leave two controls that apply competing interpretations of the same business restriction. Keep a documented recovery route and a time-bounded way to restore the previous behaviour where feasible. Data changes may make a simple software rollback impossible, so design and test the recovery path rather than trusting a switch. The <a href="/labs/solution-architecture-bytes/integration-cutover/">order integration cutover study</a> explores active ownership and recovery in a migration.</p>

    <p>When the old component is no longer needed, reconcile outstanding cases and check consumers that still depend on the old output. A support team may need historical decisions after the new implementation is active. Preserve this ability for the applicable retention period. Only then remove unnecessary dependencies, schedules, permissions and code through the normal change process. We cannot count the expected savings until the operational burden has actually been removed.</p>

    <p>There is a useful distinction here between the architectural recommendation and the release decision. We may recommend replacing the validation because the business case is compelling. We may still be unable to switch it off today because recovery tests are missing. That is not a contradiction. The recommendation describes the preferred destination. The release decision asks whether the evidence permits the next action.</p>

    <p>If you want a short way to remember this process, use three questions. What responsibility survives? Where can it be enforced? What evidence lets us end the old implementation? These questions help us see beyond the name of a platform. In an interview, I would rather explain one extension through that reasoning than list twenty extensibility products. It shows how an architect connects a real business obligation with a technical boundary and the cost of living with the decision over time.</p>

    <h2 id="after-listening-extension-portfolio">After listening: test the portfolio decision and removal gate</h2>
    <p>Use two independent outputs: a cost-ranked list of feasible target options and a gate for removing the old implementation. The example uses the figures in the discussion, whole euros, constant annual costs and no discounting. The gate represents an agreed evidence requirement for this case, not a universal SAP deletion rule. Each Boolean represents evidence that a responsible person or verified process has checked. The exercise cannot measure real usage, identify actual ABAP dependencies or make a production decision.</p>
    <p>Copy the code into <code>portfolio.py</code> and run <code>python3 portfolio.py</code> using Python 3. No SAP system, external service or credentials are needed. First look at the three- and five-year totals. Then imagine that the standard option failed a control test, and see why it disappears from the eligible list. Finally change one field of the retirement record at a time: a required business cycle is missing, a consumer is still active, or the replacement is not authoritative. Even when standard wins the economic comparison, removal must remain blocked.</p>
    <pre><code class="language-python">from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Option:
    name: str
    change: int
    annual: int
    controls_pass: bool
    owner: bool
    supported: bool

def compare(options, years):
    eligible = [o for o in options if o.controls_pass and o.owner and o.supported]
    return sorted(((o.change + years * o.annual, o.name)
                   for o in eligible))

@dataclass(frozen=True)
class Retirement:
    requirement_disposition: str
    business_owner_approved: bool
    observation_cycles: frozenset
    required_cycles: frozenset
    monitoring_complete: bool
    dependency_inventory_complete: bool
    open_consumers: int
    retention_ready: bool
    recovery_tested: bool
    replacement_active: bool = False

def retirement_gate(r):
    return (
        (r.requirement_disposition == "removed" or
         (r.requirement_disposition == "replaced" and r.replacement_active))
        and r.business_owner_approved
        and r.required_cycles &lt;= r.observation_cycles
        and r.monitoring_complete
        and r.dependency_inventory_complete
        and r.open_consumers == 0
        and r.retention_ready
        and r.recovery_tested
    )

retain = Option("retain", 20000, 55000, True, True, True)
standard = Option("standard", 120000, 25000, True, True, True)
rebuild = Option("rebuild", 150000, 35000, True, True, True)
options = [retain, standard, rebuild]
checks = [
    compare(options, 3) == [(185000, "retain"), (195000, "standard"),
                            (255000, "rebuild")],
    compare(options, 5) == [(245000, "standard"), (295000, "retain"),
                            (325000, "rebuild")],
    compare([retain, replace(standard, annual=40000)], 5)[0] ==
    (295000, "retain"),
    compare([retain, replace(standard, controls_pass=False)], 5) ==
    [(295000, "retain")],
    compare([replace(standard, owner=False)], 5) == [],
    compare([replace(standard, supported=False)], 5) == [],
    compare([], 5) == [],
]
cycles = frozenset({"ordinary", "year-end", "recovery"})
ready = Retirement("replaced", True, cycles, cycles, True, True, 0,
                   True, True, True)
checks += [
    retirement_gate(ready),
    retirement_gate(replace(ready, requirement_disposition="removed",
                            replacement_active=False)),
]
# Each otherwise identical case must block removal.
faults = [
    {"requirement_disposition": "unknown"},
    {"requirement_disposition": "required"},
    {"replacement_active": False},
    {"business_owner_approved": False},
    {"observation_cycles": frozenset({"ordinary"})},
    {"monitoring_complete": False},
    {"dependency_inventory_complete": False},
    {"open_consumers": 1},
    {"retention_ready": False},
    {"recovery_tested": False},
    {"open_consumers": -1},
]
for fault in faults:
    checks.append(not retirement_gate(replace(ready, **fault)))
# A recommendation for the destination is not permission to remove the old code.
checks.append(compare(options, 5)[0][1] == "standard" and
              not retirement_gate(replace(ready, recovery_tested=False)))
assert all(checks), [i for i, c in enumerate(checks) if not c]
print(f"{len(checks)} local checks passed ({len(faults)} blocked variants)")
</code></pre>
    <p>The expected result is 21 local checks, including 11 blocked variants. For a real portfolio, replace the illustrative inputs with a named capability owner, a representative monitoring window, dependency evidence, process-fit tests, a cost model and an approved change/recovery plan. SAP's <a href="https://help.sap.com/doc/9dcbc5e47ba54a5cbb509afaa49dd5a1/2025.001/en-US/CustomCodeMigration_EndtoEnd.pdf">Custom Code Migration Guide for SAP S/4HANA 2025</a> discusses collection and scoping; the <a href="https://help.sap.com/docs/sap-btp-guidance-framework/extension-architecture-guide/getting-started-with-extensibility">SAP extension architecture guidance</a> distinguishes on-stack and side-by-side choices. Confirm the applicable release and released API or extension point before implementation. The exercise does not perform an SAP conversion, validate a real extension or estimate actual platform cost.</p>
    <h3>Update log</h3>
    <p><strong>25 December 2026:</strong> added the spoken decision walkthrough, an explicit distinction between transaction enforcement and separate runtime placement, a worked lifecycle-cost comparison, and a local evidence-gated retirement exercise. Existing framework, references and tables retained. The local exercise was executed; no SAP system was accessed.</p>

    <h2>Core idea</h2>
    <p>Most extension portfolios are not managed as portfolios. They are inherited. One report, user exit, sidecar app, integration rule, or workflow exception at a time. The result is a landscape where nobody can answer a basic management question: which custom logic still creates enough business value to justify its full lifecycle cost?</p>

    <h2>Symptoms visible to management</h2>
    <ul>
      <li>Every upgrade, release, or rollout triggers a fresh inventory of unknown dependencies.</li>
      <li>Clean core is discussed, but the organisation cannot name which custom logic should survive the programme.</li>
      <li>Support teams know which enhancements are fragile, but architecture forums still treat them as fixed facts.</li>
      <li>Local workarounds become permanent because nobody owns retirement.</li>
    </ul>

    <h2>Why common programmes fail</h2>
    <ul>
      <li>They ask where the code should run before asking whether the rule should still exist.</li>
      <li>They move custom logic off the ERP core without removing the operational burden attached to it.</li>
      <li>They assess technical feasibility but not business differentiation, run cost, supportability, or exit options.</li>
      <li>They classify extensions once during the project and never review them again.</li>
    </ul>

    <h2>What should be assessed</h2>
    <ul>
      <li><strong>Business necessity:</strong> does the extension protect a real differentiator, a legal requirement, or only a historical preference?</li>
      <li><strong>Standard gap maturity:</strong> is the gap still real, or did standard SAP catch up?</li>
      <li><strong>Operational burden:</strong> how much monitoring, testing, support knowledge, access control, and integration recovery does the extension create?</li>
      <li><strong>Change amplification:</strong> how many other components need to change whenever this one changes?</li>
      <li><strong>Retirement feasibility:</strong> what process, data, and ownership work is required to remove it safely?</li>
    </ul>

    <h2>Decision classes</h2>
    <ul>
      <li><strong>Retain:</strong> keep it because the value is clear, the ownership is explicit, and the operating cost is acceptable.</li>
      <li><strong>Rebuild:</strong> keep the capability, but redesign the implementation because the current form creates upgrade or support debt.</li>
      <li><strong>Replace with standard:</strong> use current SAP capability because the historic custom difference no longer justifies itself.</li>
      <li><strong>Retire:</strong> remove the logic because it protects no meaningful business outcome and mostly preserves old habits.</li>
    </ul>

    <h2>Use evidence before proposing retirement</h2>
    <p>SAP's <a href="https://help.sap.com/doc/9dcbc5e47ba54a5cbb509afaa49dd5a1/2025.000/en-US/CustomCodeMigration_EndtoEnd.pdf">Custom Code Migration Guide for SAP S/4HANA 2025</a> describes using collected usage data to scope ABAP custom code for a system conversion. SAP also documents <a href="https://help.sap.com/docs/sap_netweaver_as_abap_for_soh_740/ba879a6e2ea04d9bb94c7ccd7cdac446/ca200f7002394c809d90873e19e5ac84.html">usage-data collection</a> for identifying when an ABAP program or procedure was used. These sources concern ABAP analysis in the documented versions; they do not decide the business value of every extension or cover every side-by-side application.</p>
    <p><strong>Synthetic example:</strong> a custom report has no recorded use in a three-month observation window, but its owner says it supports a year-end reconciliation. That observation alone does not justify retirement. Check the monitoring coverage and the relevant reporting cycle, identify downstream consumers, and ask the owner to confirm whether a standard alternative meets the requirement. Record the decision and evidence before scheduling a change.</p>
    <p>This framework is a decision aid, not an SAP retirement procedure. Tool availability, collected data, dependencies, and change controls vary by landscape and release. Sources checked 17 November 2026.</p>

    <h3>Would you retire half an extension?</h3>
    <p>Suppose a sales portal calculates available credit and also keeps the reference used to find an order after a timeout. The project demonstrates that the configured SAP check can replace the calculation. Which part can we switch off?</p>
    <p>I would retire the calculation once both sales channels pass the same control tests. I would keep the lookup until support can find every order in the agreed recovery window, including those placed before cutover. Removing the table on Friday can make Monday’s retry the most expensive order of the week.</p>
    <p>Test that decision with the <a href="/labs/solution-architecture-bytes/credit-capacity/">shared credit limit experiment</a>. Then decide where the remaining lookup belongs. Give the lookup a retirement condition of its own.</p>

    <h2>Compare lifecycle cost before choosing a target</h2>
    <p>Estimate the cost of maintaining the current capability and the cost of moving to each feasible alternative. Use a common scope, start date and planning horizon. Include the business work required to adopt a standard process, integration and testing changes, support, licences or consumption, upgrade work and a practical exit. Count a shared platform charge only to the extent that the decision changes it. Existing spend that cannot be recovered is useful history, but it is not a future cost of either option.</p>
    <p>First exclude options that cannot satisfy a material requirement. Then compare the remaining costs and record what the estimate omits. For SAP S/4HANA Cloud, <a href="https://help.sap.com/docs/btp/btp-developers-guide/develop-abap">SAP describes on-stack and side-by-side extensions</a> with different runtime and lifecycle boundaries. Whether either option fits a specific release, transaction and business requirement needs verification in that landscape. A separate runtime can add a useful ownership boundary and also requires support, connectivity and change coordination.</p>

    <h3>A fictional extension portfolio decision</h3>
    <p>A company uses custom logic to apply a customer-specific order check. The business owner confirms that the check is required. The team has yet to establish whether standard configuration meets all conditions. The figures below are invented to illustrate a decision. They do not describe a customer or estimate SAP prices.</p>
    <table>
      <thead><tr><th scope="col">Option</th><th scope="col">Change cost</th><th scope="col">Annual run and change cost</th><th scope="col">Three-year total</th><th scope="col">Five-year total</th></tr></thead>
      <tbody>
        <tr><th scope="row">Retain current logic</th><td>€20,000</td><td>€55,000</td><td>€185,000</td><td>€295,000</td></tr>
        <tr><th scope="row">Replace with standard</th><td>€120,000</td><td>€25,000</td><td>€195,000</td><td>€245,000</td></tr>
        <tr><th scope="row">Rebuild separately</th><td>€150,000</td><td>€35,000</td><td>€255,000</td><td>€325,000</td></tr>
      </tbody>
    </table>
    <p>Each total is the one-time change cost plus the annual cost for the stated number of years. Values are constant, with no discounting. On these assumptions, retaining costs €10,000 less over three years. Standard costs €50,000 less over five years and recovers its additional €100,000 change cost after roughly three years and four months, assuming an immediate €30,000 annual saving. Rebuilding separately has no cost advantage in either period under these assumptions.</p>
    <p>The result changes if the standard option needs extra process work or cannot meet the requirement. For example, €15,000 more in annual exception handling increases its five-year total to €320,000. The current logic would then be cheaper over that period. Retiring the check is an option only if the business owner establishes that the requirement itself can be removed or met elsewhere. It has been excluded from this fictional comparison because the requirement is still needed.</p>
    <p>These totals do not price business disruption or the impact of a failed control. A team can add a separately supported estimate, or record those risks beside the totals when reliable figures are unavailable. If a rebuild offers a material capability the other options cannot provide, compare that value explicitly instead of treating all three options as equivalent.</p>

    <h3>What evidence would change the decision?</h3>
    <ul>
      <li><strong>Process fit.</strong> Run the same accepted and rejected orders through standard behaviour and the existing logic. Obtain the process owner's decision on any difference.</li>
      <li><strong>Real operating cost.</strong> Measure support, regression testing and releases over a representative period. Identify which licence and infrastructure costs actually change.</li>
      <li><strong>Integration and recovery.</strong> Trace ownership, data freshness, failure handling and the effect of a lost response. Account for a separate runtime and its support.</li>
      <li><strong>Adoption and transition.</strong> Include training, parallel running, data correction, cutover and the retirement of old interfaces. Identify who pays for each.</li>
      <li><strong>Exit.</strong> Identify data exports, reusable tests, contract terms and the effort to replace the chosen option at the end of the horizon.</li>
    </ul>
    <p>For an actual decision, record the evidence, owner, recommended option and the condition that would cause another review. The <a href="/labs/enterprise-context/decisions/clean-core-extension-placement/">extension placement decision card</a> examines the transaction and lifecycle boundary in more detail. The linked SAP development guidance was checked on 21 December 2026.</p>

    <h2>Architecture and organisational implications</h2>
    <p>An extension decision is not complete until someone owns the capability, the data consequences, the integration consequences, and the run-state support model. A technically clean rebuild on BTP can still make the operating landscape worse if it adds another runtime with no owner, weak monitoring, and unclear retirement rules. For a change that affects interfaces, compare the ownership, recovery and lifecycle costs of <a href="/atlas/concepts/point-to-point-vs-middleware-vs-event-bus/">direct connections, middleware and an event bus</a> before choosing how to integrate it.</p>

    <h2>Where AI may help, and where it is the wrong tool</h2>
    <p>AI can help inventory extension documentation, cluster duplicate patterns, and summarize where similar rules appear across a portfolio. It does not replace extension economics, process ownership, regression design, or the business decision to accept standardisation. Deterministic inventory and traceability work should come first.</p>

    <h2>Expected decision outputs</h2>
    <ul>
      <li>An extension portfolio segmented into retain, rebuild, replace, and retire decisions.</li>
      <li>A named owner and lifecycle expectation for each surviving extension.</li>
      <li>A shortlist of custom logic that blocks upgrades or creates disproportionate run cost.</li>
      <li>A retirement backlog tied to measurable complexity reduction.</li>
      <li>A clearer clean-core position grounded in operating reality rather than slogans.</li>
    </ul>

    <p>The useful clean-core question is not "can this be moved out of SAP?" It is "will the business need less expensive coordination after we do it?"</p>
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
      <li><a href="/atlas/concepts/sap-clean-core-strategy/">SAP Clean Core Strategy</a></li>
      <li><a href="/atlas/concepts/composable-erp-for-sap-operations/">Composable ERP for SAP Operations</a></li>
      <li><a href="/scenarios/custom-extensions-driving-sap-change-cost/">When SAP custom extensions make change slower and more expensive</a></li>
      <li><a href="/atlas/concepts/sap-transformation-recovery-framework/">SAP Transformation Recovery Framework</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
