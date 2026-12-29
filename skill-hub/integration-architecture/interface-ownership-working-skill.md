---
topics: ["integration-architecture", "interface-ownership"]
layout: default
title: "Interface Ownership Working Skill"
description: "Assign clear ownership to every interface, document who decides what, and prevent failures from sitting unresolved because no one is responsible."
permalink: /skill-hub/integration-architecture/interface-ownership-working-skill/
last_modified_at: 2026-12-25
status: reviewed
verified: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/integration-architecture/">Integration Architecture</a></li>
    <li aria-current="page">Interface Ownership</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <p class="eyebrow">Integration Architecture</p>
  <h1>Interface Ownership Working Skill</h1>
  <p class="lead">Map every interface in your landscape to a named owner for business decisions, technical decisions, and operational response. Close ownership gaps before they become incidents.</p>

  <section>
    <h2 id="listen-meaning-implementation-operation-consumption">Listen: give every integration decision an owner</h2>
    <p>The principle for assigning interface ownership is that every important action must have someone who is authorised to decide, someone who can carry it out, and a way to prove the result. A team name next to an interface is not enough. We need to know who owns the business meaning, who owns the implementation, who responds to failure, and who confirms that the receiving process still works.</p>
    <p>Imagine a company where customer master data is maintained centrally and distributed to a sales application. The central team manages a customer&#x27;s delivery terms. The sales application has its own local fields for the activities of a sales representative. A user changes the delivery terms through the approved central process, and the new values reach the sales application correctly. An hour later, a local background process writes an older version of the same fields back into the central system. The interface monitor reports successful messages in both directions, but the business data is now wrong.</p>
    <p>Who should fix this? The integration team may have built the transport exactly according to the agreed mapping. The source team may have approved the new delivery terms correctly. The receiving application may be using an old assumption about which fields it owns. We will waste time if we give the entire incident to whichever team first saw the error. But we will also waste time if nobody has responsibility for the complete investigation.</p>
    <h3>Separate data authority from technical ownership</h3>
    <p>Start by identifying the business fact that is being exchanged. In this example, a delivery term has a defined business meaning and is maintained at a defined level. A general customer field may have one value across the organisation. A sales-area field can legitimately have different values for the same customer in different sales organisations or distribution channels. An interface contract must identify the attribute and its relevant organisational scope. The fact that one system can store the field does not demonstrate that it has permission to maintain it.</p>
    <p>I would ask the business owner to establish the authoritative maintenance rule. Perhaps the central master data service is responsible for delivery terms, while the sales application is responsible for a local customer classification. If a representative needs to request a change to centrally owned terms, the sales application may submit that request to the governance process, but should not directly overwrite the approved value. That is a different operation. A request for a change is not the same as an approved change.</p>
    <p>In a real SAP landscape, verify which Business Partner or customer attributes are involved, which organisational keys define the record, and which application functions and integration mechanisms support the required behaviour. I would not assume that all fields in a given table have the same authority or that a customer&#x27;s identity is sufficient to identify the target record. The business rule may vary by field, organisational scope and phase of a migration. Keep those distinctions visible rather than declaring one entire system the owner of everything.</p>
    <p>The interface mapping should implement the approved rule. An inbound update to a target record might include several fields, but some of them are not owned by the sender. The receiver should reject or exclude unauthorised changes under the agreed contract while preserving fields for which no valid update was intended. It must be clear whether an absent attribute means no change, an explicit empty value means clear, or the entire payload represents a complete replacement. These semantics matter when a later update from one system contains a stale copy of a field owned somewhere else.</p>
    <p>A middleware team is responsible for implementing the mapping and delivery behaviour assigned to it. That team is not automatically the owner of customer delivery terms merely because the information passes through a middleware runtime. The application team remains responsible for enforcing its business update boundary, including changes made through other channels. If an interface defect is caused by incorrect mapping, the integration team needs to correct the mapping. If the receiving application&#x27;s update logic writes a protected attribute, its technical owner needs to correct that application behaviour. Agree the boundary based on evidence, not on the names of the teams.</p>
    <h3>Give four ownership roles concrete decisions</h3>
    <p>I would begin with four roles, then add others where the risk requires them. The business owner establishes the semantics, authoritative sources and acceptable business outcomes. The technical owner maintains the integration contract and implementation, coordinates incompatible changes, and establishes the technical recovery design. The operational owner monitors the service, receives alerts, performs the first agreed investigations and coordinates restoration. The consumer representative confirms how downstream applications use the contract and whether a proposed change is compatible with their processes.</p>
    <p>This is a practical framework rather than a universal industry standard. In a small team, one person may cover several roles. A larger programme may have separate application owners, security and privacy owners, a platform operator, an incident manager and several consumer representatives. The important point is that the responsibility for each action is explicit. We should not give the same role contradictory obligations, or assume that a person has approval or production access merely because we designate them as owner in a document.</p>
    <p>Take a contract change as an example. The sales application now requires an additional attribute to distinguish urgent deliveries. The business owner determines whether it is an existing central field, a locally owned field or a new business requirement. The technical owner determines the compatible change strategy. If the interface must begin requiring a new attribute, older consumers may fail when they omit it. The consumer representatives test the actual effects in their applications and coordinate their migration. The operational owner updates monitoring and recovery procedures before the change is released.</p>
    <p>I would use a change record with the interface identity, current and proposed versions, intended business semantics, affected consumers, compatibility evidence and approval. If existing consumers cannot accept the new contract, consider supporting both versions during a defined transition, introducing an explicitly compatible optional addition, or coordinating a deliberate cutover. Azure Architecture Center&#x27;s API design guidance discusses the impact of changes and versioning on consumers. Not every additional field is safe for every consumer, because implementations may validate schemas strictly or depend on existing meanings. The test evidence matters more than whether a change looks small in the source code.</p>
    <p>A responsibility matrix can help organise this. A common format is RACI: Responsible, Accountable, Consulted and Informed. Responsible means the role performing the work. Accountable means the role that owns the decision or outcome under the organisation&#x27;s governance. Consulted roles provide information and help assess consequences. Informed roles need to know the decision or status. I would assign these responsibilities per action, rather than merely creating one RACI for the entire landscape. Approval of a new business field, deployment of an integration flow and permission to replay a production transaction are different decisions.</p>
    <h3>Follow an incident without handing it around</h3>
    <p>Return to our original problem: the correct delivery terms appeared in the sales application, but a later operation overwrote the central record. The operational team receives the incident. It should establish the affected customer and sales-area identity, the relevant source change and the later operation that produced the incorrect value. We need the operation timestamps, their sources, the before and after records and relevant processing evidence. A successful technical status is necessary information at some boundaries, but does not explain whether the update was permitted.</p>
    <p>The operational owner becomes the coordinator for the initial response under the agreed service process. That does not mean personally implementing all possible corrections. They may ask the central application team to establish the authoritative record history, the sales application team to examine its outbound update operation, and the integration team to inspect any transformation. Keep one incident record with the current business impact, these investigation tasks and an accountable coordinator. Technical tasks can move between teams without throwing away the overall responsibility for getting the business process restored.</p>
    <p>SAP Cloud ALM offers configured Integration and Exception Monitoring event and follow-up actions. It can help deliver alerts or tickets to the appropriate teams when the managed components and event rules are configured. But a monitoring tool cannot invent the business owner or decide whether an observed change was authorised. The operational process needs explicit owners, escalation routes, business context and access to the necessary evidence. Configure alerts to reach those roles, then check that a test alert actually creates actionable work rather than just appearing on a dashboard.</p>
    <p>If the incident is severe or crosses several service boundaries, a designated incident commander can coordinate decisions and communication under the organisation&#x27;s incident process. Google SRE describes such coordination roles separately from the people performing operational tasks. That is a useful distinction. One accountable coordinator should keep the restoration effort moving while experts establish the actual cause. It does not give the coordinator unlimited technical or commercial authority.</p>
    <p>In the example, suppose the central business owner confirms the delivery terms are correct and the outbound sales application is not allowed to change them. The application owner reviews the evidence and identifies the offending update. The authorised technical team implements the corrected rule and tests a central update as well as a local update containing protected fields. The authorised data owner decides how to restore affected records from reliable evidence. The operational team tracks the correction and verifies the target business values. A communication owner keeps affected users informed. No part of that sequence requires the incident coordinator to guess which change to deploy or directly overwrite production data.</p>
    <h3>Make ownership useful when people are unavailable</h3>
    <p>A good ownership record includes an interface identity, business domain, source and consumers, relevant data authority rules, current contract version, criticality, accountable roles, support contact, approved recovery procedures and escalation route. Add the date of the last confirmation and the owner of the record itself. It must be accessible to the people who need it, without exposing credentials or restricted customer information.</p>
    <p>Suppose the operational team discovers that the technical owner has moved to a different project. Do not automatically choose the application management team as the new owner, or assign a source-domain lead without their agreement. Propose the appropriate role, obtain acceptance through the governance process and define interim coverage while the responsibility is unresolved. Escalate critical gaps according to the business impact and agreed response targets; avoid universal deadlines that may be unrealistic for a particular organisation. An interface with no owner is an explicit risk even if the technical monitoring is green.</p>
    <p>The same applies to deprecation. If monitoring shows no traffic for twelve months, it may be appropriate to investigate retirement. But the interface might run only at year-end, or the monitoring inventory might be incomplete. Identify consumers and contractual commitments, confirm their migration or removal, obtain the appropriate business and technical decisions and verify the expected shutdown behaviour. An absence of recent observations is not proof that no consumer depends on the interface.</p>
    <p>An AI assistant can help search an ownership directory, summarise an incident or propose which roles appear relevant. It should operate on the current approved records and clearly describe missing or conflicting responsibilities. It must not invent an assignee, grant rights, change production data or approve recovery just because a role was found in a ticket. If the organisation has a current authorisation process, enforce it separately from the generated suggestion. A model can help navigate the organisation, but it cannot create accountability on its behalf.</p>
    <p>I would rehearse one realistic incident before handing an important interface over to operations. Ask the operational owner to identify the authoritative value, the technical team that owns an update error, the business role that approves a corrective action and the consumer who confirms restoration. Then remove the primary contact from the exercise and test the escalation route. Record whether the required roles actually accept their responsibilities and can obtain the necessary evidence.</p>
    <p>The memory cue is meaning, implementation, operation and consumption. The business owner decides what the information means and who may change it. The technical owner ensures the exchange follows that contract. The operational owner makes sure incidents progress to a verified outcome. The consumer representative establishes whether the receiving process continues to work. A clear interface has all four responsibilities, not merely a line connecting two boxes on an architecture diagram.</p>
  </section>

  <section>
    <h2 id="after-listening-ownership-contract">After listening: verify the ownership boundary</h2>
    <p>Define one versioned interface with two consumers. Document who owns each relevant attribute at its organisational scope, who confirmed each role, who coordinates an incident and what coverage exists if the primary contact is unavailable. Decide which roles approve a contract change and which consumers must validate it. Save the following standalone Python 3 fixture as <code>ownership_contract.py</code> and run <code>python3 ownership_contract.py</code>.</p>
    <pre><code class="language-python">from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Interface:
    id: str
    version: int
    business: str | None
    technical: str | None
    operational: str | None
    consumers: tuple
    confirmed: bool
    alternate: str | None

i = Interface(&quot;IF-01&quot;, 2, &quot;data-owner&quot;, &quot;application-owner&quot;,
              &quot;operations&quot;, (&quot;sales-app&quot;, &quot;warehouse&quot;), True, &quot;backup-ops&quot;)

# Declared field authority for this illustrative sales-area contract.
authority = {
    (&quot;C100&quot;, &quot;A&quot;, &quot;delivery_terms&quot;): &quot;master&quot;,
    (&quot;C100&quot;, &quot;B&quot;, &quot;delivery_terms&quot;): &quot;master&quot;,
    (&quot;C100&quot;, &quot;A&quot;, &quot;local_class&quot;): &quot;sales-app&quot;,
}

def permitted_change(sender, customer, area, fields):
    return all(authority.get((customer, area, field)) == sender for field in fields) and bool(fields)

def readiness(record):
    if not record.confirmed or not all((record.business, record.technical, record.operational)):
        return &quot;unresolved ownership&quot;
    if not record.consumers or not record.alternate:
        return &quot;gap in coverage&quot;
    return &quot;ready for handoff review&quot;

def incident_contact(record, absent):
    if readiness(record) != &quot;ready for handoff review&quot;:
        return &quot;escalate&quot;
    if record.operational not in absent:
        return record.operational
    if record.alternate not in absent:
        return record.alternate
    return &quot;escalate&quot;

def release_decision(record, version, business_approved, technical_approved, consumer_tests):
    if readiness(record) != &quot;ready for handoff review&quot; or record.version != version:
        return &quot;hold&quot;
    if not (business_approved and technical_approved):
        return &quot;hold&quot;
    if any(consumer_tests.get(c) != &quot;pass&quot; for c in record.consumers):
        return &quot;hold&quot;
    return &quot;eligible for release review&quot;

assert permitted_change(&quot;master&quot;, &quot;C100&quot;, &quot;A&quot;, [&quot;delivery_terms&quot;])
assert not permitted_change(&quot;sales-app&quot;, &quot;C100&quot;, &quot;A&quot;, [&quot;delivery_terms&quot;])
assert permitted_change(&quot;sales-app&quot;, &quot;C100&quot;, &quot;A&quot;, [&quot;local_class&quot;])
assert not permitted_change(&quot;sales-app&quot;, &quot;C100&quot;, &quot;B&quot;, [&quot;local_class&quot;])
assert not permitted_change(&quot;sales-app&quot;, &quot;C200&quot;, &quot;A&quot;, [&quot;local_class&quot;])
assert not permitted_change(&quot;sales-app&quot;, &quot;C100&quot;, &quot;A&quot;, [&quot;local_class&quot;, &quot;delivery_terms&quot;])
assert not permitted_change(&quot;master&quot;, &quot;C100&quot;, &quot;A&quot;, [])
assert readiness(i) == &quot;ready for handoff review&quot;
assert readiness(replace(i, confirmed=False)) == &quot;unresolved ownership&quot;
assert readiness(replace(i, technical=None)) == &quot;unresolved ownership&quot;
assert readiness(replace(i, business=None)) == &quot;unresolved ownership&quot;
assert readiness(replace(i, operational=None)) == &quot;unresolved ownership&quot;
assert readiness(replace(i, alternate=None)) == &quot;gap in coverage&quot;
assert readiness(replace(i, consumers=())) == &quot;gap in coverage&quot;
assert incident_contact(i, set()) == &quot;operations&quot;
assert incident_contact(i, {&quot;operations&quot;}) == &quot;backup-ops&quot;
assert incident_contact(i, {&quot;operations&quot;, &quot;backup-ops&quot;}) == &quot;escalate&quot;
assert incident_contact(replace(i, confirmed=False), set()) == &quot;escalate&quot;
good = {&quot;sales-app&quot;: &quot;pass&quot;, &quot;warehouse&quot;: &quot;pass&quot;}
assert release_decision(i, 2, True, True, good) == &quot;eligible for release review&quot;
assert release_decision(i, 1, True, True, good) == &quot;hold&quot;
assert release_decision(i, 2, False, True, good) == &quot;hold&quot;
assert release_decision(i, 2, True, False, good) == &quot;hold&quot;
assert release_decision(i, 2, True, True, {&quot;sales-app&quot;: &quot;pass&quot;}) == &quot;hold&quot;
assert release_decision(i, 2, True, True, {&quot;sales-app&quot;: &quot;pass&quot;, &quot;warehouse&quot;: &quot;fail&quot;}) == &quot;hold&quot;
print(&quot;24 illustrative ownership checks passed&quot;)
</code></pre>
    <p>Expected: 24 illustrative ownership checks passed. The application must not change central delivery terms or attributes outside the declared customer and sales area. A role that has not accepted responsibility remains unresolved, the backup is selected when the primary is absent, and an old contract version or missing consumer test blocks the proposed release. These values model separate trusted decisions; this script does not authenticate a sender, grant rights, implement a live SAP mapping or approve a release. Actual ownership, access, correction and incident response must be verified with the accountable people and systems.</p>
    <h3>Further reading</h3>
    <ul>
      <li><a href="https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design">Azure Architecture Center: Web API Design</a> — consumer compatibility and versioning.</li>
      <li><a href="https://help.sap.com/docs/cloud-alm/applicationhelp/configuring-events">SAP Help: Integration and Exception Monitoring events</a> — configured follow-up actions.</li>
      <li><a href="https://sre.google/workbook/incident-response/">Google SRE Workbook: Incident Response</a> — coordination, communication and operations roles.</li>
    </ul>
  </section>

  <section>
    <h2>What this skill is for</h2>
    <p>This skill helps you inventory all interfaces in a landscape, classify them by type and criticality, <mark class="key-idea">assign four distinct ownership roles per interface</mark>, document the ownership matrix, identify gaps, and establish a change process so ownership stays current.</p>
  </section>

  <section>
    <h2>When to use this skill</h2>
    <ul>
      <li>Post-merger or platform consolidation requires an interface cleanup.</li>
      <li>A new project is handing over integrations to AMS or operations.</li>
      <li>Recurring interface failures sit unresolved for days because teams point at each other.</li>
      <li>An audit finding notes missing governance or unclear responsibilities for integrations.</li>
      <li>A schema change breaks a consumer and no one knows who approved it.</li>
      <li>The AMS team receives alerts but does not know which business unit to contact for data validation.</li>
    </ul>
  </section>

  <section>
    <h2>Real work situations</h2>
    <h3>Situation 1: IDoc failures sit unresolved</h3>
    <p>Customer master messages from SAP to a CRM are rejected by the receiver. In an SAP inbound IDoc scenario, status 51 may identify an application posting error. The SAP basis team says the IDoc is correct. The CRM team says the data is wrong. The middleware team says the routing is fine. After three days, a sales manager complains that new customers cannot be created. <mark class="key-idea">No one was clearly responsible for end-to-end resolution.</mark></p>
    <h3>Situation 2: Schema change without approval</h3>
    <p>A developer adds a mandatory field to a customer API to support a new project. Two downstream systems start failing because they do not send the new field. There is no documented owner who approves schema changes, so the developer assumed it was safe.</p>
    <h3>Situation 3: AMS team lacks business context</h3>
    <p>The AMS monitoring tool alerts on a failed file transfer. The AMS operator can see the technical error but does not know which business process is affected, who validates the file content, or whether the failure is urgent. The alert sits unactioned for hours.</p>
  </section>

  <section>
    <h2>Inputs required</h2>
    <ul>
      <li>Interface inventory: all known APIs, IDocs, RFCs, file transfers, events.</li>
      <li>System landscape diagram showing sources, targets, and middleware.</li>
      <li>Organizational chart or team directory.</li>
      <li>Existing <a href="/skill-hub/integration-architecture/integration-sla-working-skill/">SLAs, SLOs, or operational agreements</a>.</li>
      <li>Incident history for the last 6–12 months (to find pain points).</li>
      <li>Middleware configuration: queues, topics, routing rules.</li>
      <li>Project documentation for recent or upcoming interfaces.</li>
    </ul>
  </section>

  <section>
    <h2>Questions to ask</h2>
    <ul>
      <li>Who approves schema or format changes for this interface?</li>
      <li>Who is paged when this interface fails outside business hours?</li>
      <li>Who validates data quality at the source system?</li>
      <li>Who validates data quality at the target system?</li>
      <li>Who pays for middleware capacity increases for this interface?</li>
      <li>Who decides when this interface is deprecated?</li>
      <li>Who ensures the interface complies with security and privacy policies?</li>
      <li>What is the escalation path when the owner is unresponsive?</li>
    </ul>
  </section>

  <section>
    <h2>Working method</h2>
    <ol>
      <li><strong>List all interfaces.</strong> Gather from middleware, SAP (WE02, SM58, BD87), API gateways, file transfer logs, and project docs. Include active, dormant, and planned interfaces.</li>
      <li><strong>Classify by type and criticality.</strong> Tag each interface as API, IDoc, RFC, file, or event. Rate criticality by business impact: critical, major, minor, dormant.</li>
      <li><strong>Define four ownership roles per interface.</strong>
        <ul>
          <li><strong>Business owner:</strong> approves schema changes, validates semantics, decides deprecation.</li>
          <li><strong>Technical owner:</strong> designs and maintains the interface, approves implementation changes.</li>
          <li><strong>Operational owner:</strong> monitors, responds to alerts, performs first-line diagnosis.</li>
          <li><strong>Consumer representative:</strong> speaks for downstream consumers, validates compatibility.</li>
        </ul>
      </li>
      <li><strong>Document in ownership matrix.</strong> Record interface ID, source, target, direction, type, criticality, version, confirmed owners, escalation and relevant field authority. See template below.</li>
      <li><strong>Identify gaps.</strong> <mark class="key-idea">Flag interfaces with missing owners, conflicting claims, or owners who have left the organization.</mark></li>
      <li><strong>Assign missing owners.</strong> For each gap, propose an owner based on domain, system, or incident history. Get written confirmation.</li>
      <li><strong>Define change process.</strong> Document how ownership is updated when systems change, teams reorganize, or projects end.</li>
      <li><strong>Validate with incident drill.</strong> Simulate a failure for a critical interface. Verify that the operational owner knows who to contact and that the business owner can make decisions.</li>
    </ol>
  </section>

  <section>
    <h2>Decision rules</h2>
    <ul>
      <li>If an interface has no business owner, propose an appropriate domain role, obtain acceptance through governance and record interim coverage.</li>
      <li>If the operational owner is missing, identify the appropriate support service and obtain confirmed assignment; escalate any unresolved coverage gap.</li>
      <li>If a consumer is external or from another business unit, designate a consumer representative.</li>
      <li>If ownership is disputed between two teams, escalate to the architecture or governance board.</li>
      <li>If critical ownership is unresolved, escalate according to the agreed impact and response targets; arrange confirmed interim coverage rather than assume authority.</li>
      <li>When ownership changes, update the agreed directory and notify affected roles under the defined change process and service commitments.</li>
      <li>A prolonged absence of observed traffic can justify deprecation review; verify dormant schedules, actual consumers and commitments before retirement.</li>
      <li>Where an interface crosses legal or jurisdictional boundaries, involve the appropriate security, privacy, legal or compliance roles as required by the organisation.</li>
    </ul>
  </section>

  <section>
    <h2>Deliverables</h2>
    <ul>
      <li><strong>Interface Ownership Matrix</strong> — All interfaces with owners and criticality. Link to <a href="/skill-hub/artifact-templates/">Interface Ownership Matrix template</a>.</li>
      <li><strong>Ownership Gap Report</strong> — Missing owners, risks, and assignment actions.</li>
      <li><strong>RACI for Interface Changes</strong> — Who is responsible, accountable, consulted, informed for schema, infra, and deprecation changes.</li>
      <li><strong>Runbook for Ownership Updates</strong> — How to update the matrix when teams or systems change.</li>
    </ul>
  </section>

  <section>
    <h2>Templates</h2>
    <h3 id="interface-ownership-matrix">Interface Ownership Matrix (Compact)</h3>
    <pre><code>---
artifact: Interface Ownership Matrix
id: IOM-001
date: YYYY-MM-DD
scope: System landscape | Project | Domain
---

## Interfaces

| Interface ID | Source | Target | Direction | Type | Criticality | Business Owner | Technical Owner | Operational Owner | Consumer Rep | SLA | Status |
|--------------|--------|--------|-----------|------|-------------|----------------|-----------------|-------------------|--------------|-----|--------|
| IF-001 | SAP S/4 | Salesforce | Outbound | API | Critical | MDM Lead | Integration Lead | AMS Team | CRM Lead | 4h | Active |
| IF-002 | SAP S/4 | Warehouse | Outbound | IDoc | Major | Logistics Mgr | SAP Dev | AMS Team | WH Ops | 8h | Active |
| IF-003 | Bank | SAP S/4 | Inbound | File | Critical | Finance Mgr | SAP Dev | AMS Team | Treasury | 2h | Active |

## Ownership gaps

| Interface ID | Missing Role | Risk | Action | Assignee | Due Date |
|--------------|--------------|------|--------|----------|----------|
| IF-004 | Business Owner | No one approves schema changes | Propose Sales role; obtain acceptance | Integration Lead | YYYY-MM-DD |
| IF-005 | Operational Owner | Alerts go to unmonitored mailbox | Confirm support coverage | AMS Manager | YYYY-MM-DD |

## Unowned interfaces
<!-- Interfaces discovered but not in any ownership model -->

## Change process
<!-- How ownership is updated when systems change -->

## Review frequency
<!-- Quarterly recommended -->
</code></pre>
  </section>

  <section>
    <h2>Quality checklist</h2>
    <ul>
      <li>Every active interface has a named business owner.</li>
      <li>Every active interface has a named technical owner.</li>
      <li>Every active interface has a named operational owner.</li>
      <li>Critical interfaces have a consumer representative.</li>
      <li>Change process is documented and communicated.</li>
      <li>Matrix is reviewed at a risk-based agreed cadence and upon ownership or contract changes.</li>
      <li>Ownership gaps have assigned resolution owners and due dates.</li>
      <li>Incident drill confirmed that operational owners know escalation paths.</li>
    </ul>
  </section>

  <section>
    <h2>Common mistakes</h2>
    <ul>
      <li><strong>Mistake:</strong> Assigning only a technical owner and forgetting the business owner. <strong>Consequence:</strong> Schema changes are approved by developers who do not understand business semantics.</li>
      <li><strong>Mistake:</strong> Creating the ownership matrix once and never updating it. <strong>Consequence:</strong> Owners have left, teams have reorganized, and the matrix is fiction.</li>
      <li><strong>Mistake:</strong> Assuming the vendor or external partner owns everything. <strong>Consequence:</strong> Internal accountability is missing; the vendor is blamed for internal decisions.</li>
      <li><strong>Mistake:</strong> No escalation path when the owner is unresponsive. <strong>Consequence:</strong> Incidents stall because the primary owner is on vacation and no one knows who covers.</li>
      <li><strong>Mistake:</strong> Ownership matrix stored in a personal file or wiki with no access for AMS. <strong>Consequence:</strong> The people who need it during an incident cannot find it.</li>
    </ul>
  </section>

  <section>
    <h2>Agent instructions</h2>
    <ul>
      <li><strong>Gather context first:</strong> Collect the interface inventory, system landscape, org chart, and incident history before assigning owners.</li>
      <li><strong>Use the Interface Ownership Matrix template:</strong> Produce a filled matrix, not a list of recommendations.</li>
      <li><strong>Ask who is paged, who approves, who validates:</strong> These questions reveal the real owners better than org charts.</li>
      <li><strong>Identify gaps explicitly:</strong> List every interface with a missing role, the risk, and the proposed assignee.</li>
      <li><strong>Avoid generic language:</strong> Do not write "clear ownership is important." Write "Propose the MDM Lead as business owner for IF-001; acceptance pending" until the assignment is confirmed.</li>
      <li><strong>Link to Atlas diagnostics:</strong> Reference <a href="/atlas/diagnostics/sap-interface-monitoring-diagnostics/">SAP Interface Monitoring Diagnostics</a> and <a href="/atlas/diagnostics/sap-integration-error-handling-diagnostics/">SAP Integration Error Handling Diagnostics</a> for operational context.</li>
    </ul>
  </section>

  <section>
    <h2>Related skills</h2>
    <ul>
      <li><a href="/skill-hub/integration-architecture/integration-sla-working-skill/">SLA &amp; SLO Design</a> — Assign ownership for service-level commitments, measurements, and breach actions.</li>
      <li><a href="/skill-hub/integration-architecture/api-integration-working-skill/">API Integration</a> — Design interfaces after ownership is clear.</li>
      <li><a href="/skill-hub/integration-architecture/integration-observability-working-skill/">Integration Observability</a> — Build monitoring around owned interfaces.</li>
      <li><a href="/skill-hub/integration-architecture/integration-error-handling-working-skill/">Integration Error Handling</a> — Define error response for owned interfaces.</li>
      <li><a href="/skill-hub/architecture/system-context-mapping-working-skill/">System Context Mapping</a> — Map the landscape before inventorying interfaces.</li>
    </ul>
  </section>

  <section>
    <h2>Related Atlas pages</h2>
    <ul>
      <li><a href="/atlas/concepts/integration-ownership-model/">Integration Ownership Model</a> — Conceptual foundation.</li>
      <li><a href="/atlas/diagnostics/idoc-aif-integration-diagnostics/">IDoc / AIF Integration Diagnostics</a> — Operational patterns for owned interfaces.</li>
      <li><a href="/atlas/diagnostics/sap-interface-monitoring-diagnostics/">SAP Interface Monitoring Diagnostics</a> — Monitoring interfaces.</li>
      <li><a href="/atlas/diagnostics/sap-integration-error-handling-diagnostics/">SAP Integration Error Handling Diagnostics</a> — Error handling for owned interfaces.</li>
    </ul>
  </section>

  <section>
    <h2>Verification status and limitations</h2>
    <p>This skill is a public working interpretation of integration ownership practice. It is not official SAP, ITIL, or vendor documentation. The four-role model is a practical simplification; some organizations may need additional roles (security, compliance, legal). The skill assumes the interface inventory can be discovered from middleware and SAP; in heavily decentralized landscapes, discovery may require manual effort.</p>
  </section>
  <section>
    <h2>Update log</h2>
    <ul><li><time datetime="2026-12-25">25 December 2026</time>: added a spoken ownership walkthrough, clarified field authority, incident coordination, confirmed role assignments and compatibility decisions, and ran 24 local illustrative checks.</li></ul>
  </section>
</article>
