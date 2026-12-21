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
last_modified_at: 2026-12-21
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
