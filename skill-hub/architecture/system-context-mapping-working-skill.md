---
topics: ["architecture", "system-context-mapping"]
layout: default
title: "System Context Mapping"
description: "Define what a system does, what it depends on, what depends on it, and where the integration boundaries lie."
permalink: /skill-hub/architecture/system-context-mapping-working-skill/
last_modified_at: 2026-12-26
status: reviewed
verified: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/architecture/">Architecture</a></li>
    <li aria-current="page">System Context Mapping</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <p class="eyebrow">Skill Hub — Architecture</p>
  <h1>System Context Mapping</h1>
  <p class="lead">Draw the system boundary around the decision you need to make. One option is to show every service. That helps with debugging but can hide the people and external systems that need to agree on the interface.</p>

  <section>
    <h2 id="listen-responsibility-changes-hands">Listen: Where responsibility changes hands</h2>
    <p>A system context map should tell us where responsibility changes hands. It is not enough to know that two systems are connected. We need to know what crosses the boundary, who is allowed to make a business decision, and what the receiving side can expect. If we cannot explain that in simple language, a more detailed technical diagram will probably make the confusion harder to see rather than solve it.</p>
    <p>Imagine a company that sells specialist equipment to businesses. A sales representative receives a new customer request and enters it in a customer relationship management application. The company uses a master data governance service to review customer information and a separate enterprise resource planning system to create sales orders. There is also a credit assessment service and a reporting platform. All five systems may contain the name of the same company. That does not mean all five have the right to change it, or that they agree on what it means for a customer to be ready for business.</p>
    <p>Suppose the sales representative wants to create an order for a customer that was approved ten minutes ago. The sales application says the customer is ready, but the order system rejects the request. The credit service also has no result. The first question is not which system has a bug. It is what each system promised to do. If the governance service approved the customer but has not published the record yet, we have one type of problem. If the record has arrived and the order system has not accepted it, we have another. If a credit decision is required but was never made, we have a different business problem entirely. A good context map gives the team a way to distinguish these situations before a developer starts writing a fix.</p>
    <h3>Put the right system in the middle</h3>
    <p>For this case, let us put the governance service in the middle. Its purpose is to maintain approved customer master data and make that data available to the parties that need it. Notice the boundary in that sentence. It does not create an order, calculate a credit limit or promise that goods can be delivered. A credit assessment may use customer information, but the assessment belongs to a different business responsibility. The company has to agree on that separation. The product names alone do not establish it.</p>
    <p>This is also why I would draw a system context map before choosing the integration technology. We can draw the sales user, the sales application, the governance service, the order system, the credit service and the reporting platform. However, we should only put a direct relationship on the context map when those two parties actually communicate with one another. If a report reads an approved customer from the order system, there is no direct connection between the reporting platform and the governance service just because the original information came from there. We can show that wider path on a landscape or a data lineage view.</p>
    <p>Think of the map like the plan of a railway station. It shows the entrances, the destinations and where passengers change trains. It does not need to show every electrical cable under the floor. Later, we might need to examine the route that carries an individual request through the station. That is a different view. The purpose of the context view is to tell a sales manager, an analyst and a developer which parts take part in the system and why.</p>
    <p>The C4 model offers a useful distinction here. A system context diagram shows a software system in its surroundings, including the people and other software systems that interact with it. A container diagram goes inside it and shows its applications and data stores. A sequence diagram can explain the order in which a particular exchange takes place. Trying to put those three views into one drawing often produces a picture that is difficult to use for any of them. Start at the boundary, then choose the next view according to the question.</p>
    <h3>Follow a fact, not just a connection</h3>
    <p>Now follow the customer name through the case. The sales application sends a proposed name and the required registration information. A data steward checks the proposal in the governance service. An approved name can then be published to the order system. The reporting team might receive a copy from the order system. At each step the same value can have a different meaning. The proposal is something a person asked for. The approved record is a decision. A reporting copy is information available for analysis at a particular time.</p>
    <p>This distinction becomes even more important when we have multiple fields. A master data governance service may own the approved legal name while the sales team owns a contact preference, and the credit service owns the credit assessment. We should not write that the governance service owns every field about the customer. That would imply a power it may not have. Instead, name the field group or decision, its authority, the conditions under which that authority applies, and the consumers that keep copies.</p>
    <p>Consider what happens if a sales application discovers a spelling mistake. It can send a proposal for a corrected legal name. That proposal can be entirely legitimate, but it does not replace the approved name until the responsible service has accepted the change. The same application might be able to update a contact preference directly if the organization has assigned it that responsibility. The context map makes these two interactions different, even if both use the same API gateway. One is a request to change an authoritative record. The other is a change by the authority itself.</p>
    <p>A system that keeps a copy is not necessarily an owner. That sounds obvious until an integration stops working. A team might update a copy manually because a sales order is urgent. The immediate order may succeed, but when synchronization resumes the value can be overwritten, or two systems may now distribute conflicting records. The map should make it possible to explain whether this manual action is an allowed recovery procedure or an unauthorized change. It should never hide the exception by quietly calling the copy another source of truth.</p>
    <h3>Give every arrow a business meaning</h3>
    <p>I would now name each exchange using a verb and a business object. The sales application submits a customer change proposal. The governance service sends an approved customer revision. The order system acknowledges that it applied that revision, or reports that it could not. A data steward approves or rejects the proposal. These phrases tell us far more than arrows labelled REST, events or integration. A protocol tells us how a message travels. It does not tell us what it means.</p>
    <p>There are two directions in the exchange between governance and the order system. The approved revision goes one way; the result of applying it goes the other. A synchronous API call can carry its response on that same connection, while an asynchronous exchange may produce a separate result later. The drawing can use separate directional relationships when the business meanings differ. The important part is that acceptance of the request, publication of the change and application of the change are not treated as the same event.</p>
    <p>Imagine revision seven is approved. An integration service accepts the message and returns a successful response. Perhaps it has only put the message into a durable queue. We cannot conclude that the order system is ready to use revision seven at this point. We need evidence from the receiving boundary. Depending on the design, that could be an explicit application acknowledgement, a status API, or a reconciliation process that reads the applied revision. The actual contract must tell us which of these is authoritative. A green message count on an integration dashboard is not a business acknowledgement.</p>
    <p>The credit service has its own relationship with the order system. It may supply an assessment that the order system evaluates under the company&#x27;s credit policy. We can show the information and the authority without pretending that an assessment alone guarantees an order will be accepted. Other controls may still reject it. The context map should express that distinction clearly: one system supplies a decision or an input, and another performs a business transaction under the rules for that transaction.</p>
    <h3>Design across the boundary, not around the owner</h3>
    <p>Let us change the case. A proposal arrives for a customer whose tax classification must be supplied by a finance team. The governance service can check whether a required field is present. It may not be the business authority that decides the correct classification. A developer could add a rule to infer the tax classification from a country and a company name. But if that inference creates a value without the required authority, it has crossed the wrong boundary. Even an accurate prediction in a hundred sample records would not give the service permission to make that decision.</p>
    <p>The same reasoning applies to a language model. Imagine an AI assistant reads a request from a sales representative, extracts the proposed customer name, and checks whether the evidence contains a registration number. The application may let the model suggest a correction or prepare a change request. That is very different from letting it approve a customer. The model produces a proposal; the governance workflow and authorized steward decide whether it becomes an approved record. The assistant must not bypass this relationship by writing directly to the order system. A context map can help identify which AI tools require read access and which possible actions must remain behind a controlled interface.</p>
    <p>Where should that AI assistant appear in the map? If it is a separate service directly interacting with the governance service, draw it as an adjacent system. If it is an implementation detail inside the governance application, it belongs in the next level of detail. In either case, its authority should still be limited by the application design. We should not place the model in the middle of every diagram simply because it is a new technology. The middle is the system that we have chosen to understand.</p>
    <h3>Turn the map into a useful engineering tool</h3>
    <p>I would keep the first version small enough to review with real owners. Write a short purpose statement, draw the direct relationships, and make a list of authoritative fields and decisions. Then take each relationship and ask a few questions: what starts the exchange, what evidence tells us it succeeded, what can fail, and who can repair it? For a manual approval the evidence might be a workflow decision tied to a particular revision. For a published customer record it might be a versioned event and a receiving-system acknowledgement. For a report it might be the last successful refresh time rather than a live transaction status.</p>
    <p>The integration mechanism belongs in the interface summary. For example, an SAP master data governance implementation can use change requests, approval, activation and distribution, as described in the SAP product documentation. The exact deployment, supported interfaces, configuration and data responsibilities must be checked for the particular implementation. We could use a supported OData service for a lookup and an event for an approved change where the systems support these patterns. A message broker does not automatically give us exactly-once business processing. A receiving service still needs a way to identify the revision and handle repeated or out-of-order deliveries.</p>
    <p>We can keep the diagram as text in a repository, draw it in a collaborative diagram tool, or represent the relationships in a small structured file. I like a structured companion file when teams need to compare changes or check the map automatically. The file can record the source, destination, intent, information group, business authority, and success evidence. A picture can be generated from that record, but a visual tool is not required to begin. Most of the useful work is deciding what those relationships mean and getting the relevant people to agree.</p>
    <p>Then use a real change to challenge the map. The sales team asks to send an approved customer directly to the order system, without the governance step, to reduce the time before an order can be created. We can see that this would create a new route for a value owned by the governance service. We should separate the route change from the authority change. Perhaps we can reduce publication delay while preserving approval. Perhaps the business decides to delegate a limited authority to the sales application and accepts the additional controls. Either proposal needs a clear decision. Simply adding another arrow is not a decision.</p>
    <p>Another useful challenge is the removal of a system. If the reporting platform is unavailable, customer approval and order creation may continue. If the governance service is unavailable, the sales team may still collect proposals but cannot claim that new proposals have been approved. If the order system is unavailable, a published revision might remain pending until the receiving service can apply it. These answers depend on the actual contract and recovery design; do not assume them from the system names. This exercise shows us which dependencies affect ordinary work, which affect freshness of information and which prevent a business decision.</p>
    <p>The map cannot demonstrate that a message was delivered, that the software has the necessary access control, or that the system meets a particular response time. It describes intended relationships and boundaries. For incident investigation, use the map to locate the exchange, then use the relevant traces, status records and reconciliation evidence to establish what really happened. For implementation, supplement it with API contracts, data definitions and sequence diagrams. For an architectural review, compare the intended map with the actual deployment and permissions. Keep the date and the owners of the last review visible, and flag a missing or disputed relationship instead of inventing one.</p>
    <p>Here is a simple test for whether your map is useful. Take a business fact, such as an approved customer name, and see if you can answer four questions without looking at the source code. Who proposes it? Who decides it? Who receives it? Who proves that it arrived? You may need more than one system to answer those questions, and that is normal. The goal is to know where the next responsibility begins. If two teams disagree, the map has helped us find a real architecture problem, not a drawing problem.</p>
  </section>

  <section>
    <h2 id="after-listening-context-map">After listening: Check a boundary before you change it</h2>
    <p>Use a simple text map first; draw it in a diagram tool when the relationships are agreed. The following example uses a local Python 3 script, with no external libraries, credentials, network, model or SAP connection. It checks an explicit example policy, not a discovered production landscape.</p>
    <ol>
      <li>Name Governance as the system in scope. Draw Sales, Order, Steward and AI assistant around it. Credit and Reporting belong in the wider landscape but are not direct neighbors in this example.</li>
      <li>Copy the relationship and authority records below into a file named <code>check_context.py</code>, including the checks, and run <code>python3 check_context.py</code>. Expect the nineteen illustrative checks to pass.</li>
      <li>Read the relationship tuples as source, destination, purpose, field group and required evidence type. Compare a publication from the authority with a proposal from the assistant. Remove the receiving acknowledgement or replace an applied revision with a queue receipt.</li>
      <li>Before using such a check in a real project, agree the inventory independently with the owners, define permitted direct relationships and authenticated evidence, and test against actual interfaces. An empty map passes the structural validator: this is deliberate, to show that structural consistency does not establish completeness.</li>
    </ol>
    <pre><code class="language-python"># An agreed example design, not an exported SAP landscape.
SYSTEM = &quot;Governance&quot;
PARTIES = {&quot;Sales&quot;, SYSTEM, &quot;Order&quot;, &quot;Steward&quot;, &quot;AI assistant&quot;}
AUTHORITY = {
    &quot;legal_name&quot;: SYSTEM,
    &quot;contact_preference&quot;: &quot;Sales&quot;,
}
# source, target, intent, field group, evidence
RELATIONS = [
    (&quot;Sales&quot;, SYSTEM, &quot;propose&quot;, &quot;legal_name&quot;, &quot;request_id&quot;),
    (&quot;Steward&quot;, SYSTEM, &quot;review&quot;, &quot;legal_name&quot;, &quot;review_decision&quot;),
    (&quot;AI assistant&quot;, SYSTEM, &quot;propose&quot;, &quot;legal_name&quot;, &quot;request_id&quot;),
    (SYSTEM, &quot;Order&quot;, &quot;publish&quot;, &quot;legal_name&quot;, &quot;publication_id&quot;),
    (&quot;Order&quot;, SYSTEM, &quot;applied&quot;, &quot;legal_name&quot;, &quot;applied_revision&quot;),
    (&quot;Sales&quot;, SYSTEM, &quot;publish&quot;, &quot;contact_preference&quot;, &quot;publication_id&quot;),
    (SYSTEM, &quot;Sales&quot;, &quot;applied&quot;, &quot;contact_preference&quot;, &quot;applied_revision&quot;),
]
INTENTS = {
    &quot;propose&quot;: &quot;request_id&quot;,
    &quot;review&quot;: &quot;review_decision&quot;,
    &quot;publish&quot;: &quot;publication_id&quot;,
    &quot;applied&quot;: &quot;applied_revision&quot;,
}


def validate(relations, authority):
    errors = []
    if len(relations) != len(set(relations)):
        errors.append(&quot;duplicate relationship&quot;)
    for source, target, intent, field, evidence in relations:
        if source not in PARTIES or target not in PARTIES:
            errors.append(&quot;unknown party&quot;)
        if source == target or SYSTEM not in (source, target):
            errors.append(&quot;not a direct context relationship&quot;)
        if field not in authority or authority[field] not in PARTIES:
            errors.append(&quot;unknown authority&quot;)
        if intent not in INTENTS or INTENTS[intent] != evidence:
            errors.append(&quot;wrong evidence type&quot;)
        if intent == &quot;publish&quot; and authority.get(field) != source:
            errors.append(&quot;publication by non-authority&quot;)
        if intent == &quot;review&quot; and (source, target) != (&quot;Steward&quot;, SYSTEM):
            errors.append(&quot;review outside agreed workflow&quot;)
        if intent == &quot;applied&quot; and not any(
            (a, b, c, d) == (target, source, &quot;publish&quot;, field)
            for a, b, c, d, _ in relations
        ):
            errors.append(&quot;acknowledgement without publication&quot;)
    for source, target, intent, field, _ in relations:
        if intent == &quot;publish&quot; and (
            target, source, &quot;applied&quot;, field, &quot;applied_revision&quot;
        ) not in relations:
            errors.append(&quot;missing receiving evidence&quot;)
    return errors


def applied_revision(expected, result):
    # Matching acknowledgement, not transport success or a stale result.
    return (
        result.get(&quot;kind&quot;) == &quot;applied&quot;
        and result.get(&quot;customer&quot;) == expected[&quot;customer&quot;]
        and result.get(&quot;field&quot;) == expected[&quot;field&quot;]
        and result.get(&quot;revision&quot;) == expected[&quot;revision&quot;]
        and result.get(&quot;receiver&quot;) == expected[&quot;receiver&quot;]
    )


assert validate(RELATIONS, AUTHORITY) == []
expected = dict(customer=&quot;C-17&quot;, field=&quot;legal_name&quot;, revision=7, receiver=&quot;Order&quot;)
confirmed = dict(expected, kind=&quot;applied&quot;)
assert applied_revision(expected, confirmed)
bad_maps = [
    RELATIONS + [(&quot;Sales&quot;, &quot;Order&quot;, &quot;publish&quot;, &quot;legal_name&quot;, &quot;publication_id&quot;)],
    RELATIONS + [(&quot;AI assistant&quot;, SYSTEM, &quot;publish&quot;, &quot;legal_name&quot;, &quot;publication_id&quot;)],
    RELATIONS + [(&quot;AI assistant&quot;, SYSTEM, &quot;review&quot;, &quot;legal_name&quot;, &quot;review_decision&quot;)],
    RELATIONS + [(&quot;Reporting&quot;, SYSTEM, &quot;propose&quot;, &quot;legal_name&quot;, &quot;request_id&quot;)],
    RELATIONS + [(&quot;Sales&quot;, SYSTEM, &quot;propose&quot;, &quot;tax_class&quot;, &quot;request_id&quot;)],
    RELATIONS + [(&quot;Sales&quot;, SYSTEM, &quot;propose&quot;, &quot;legal_name&quot;, &quot;publication_id&quot;)],
    RELATIONS + [RELATIONS[0]],
    [row for row in RELATIONS if row != RELATIONS[4]],
    [row for row in RELATIONS if row != RELATIONS[3]],
    RELATIONS + [(&quot;Governance&quot;, &quot;Governance&quot;, &quot;propose&quot;, &quot;legal_name&quot;, &quot;request_id&quot;)],
]
for case in bad_maps:
    assert validate(case, AUTHORITY), case
for changes in [
    {&quot;kind&quot;: &quot;queued&quot;}, {&quot;revision&quot;: 6}, {&quot;revision&quot;: 8},
    {&quot;customer&quot;: &quot;C-18&quot;}, {&quot;receiver&quot;: &quot;Sales&quot;}, {&quot;field&quot;: &quot;contact_preference&quot;}
]:
    result = dict(confirmed, **changes)
    assert not applied_revision(expected, result), result
assert validate([], AUTHORITY) == []  # A checker cannot prove inventory completeness.
print(&quot;19 illustrative checks passed; inventory completeness and real delivery not tested.&quot;)
</code></pre>
    <p>The map check cannot authenticate a receiving system or prove successful delivery. The sample matching function only compares the expected fields with a provided result. It needs authenticated, independently collected evidence in a real integration. Teach-back: explain why a queue receipt, a steward's approval and an applied record revision are three distinct facts.</p>
    <h3>Further reading</h3>
    <ul>
      <li><a href="https://c4model.com/diagrams/system-context">C4 system context diagram</a> and <a href="https://c4model.com/introduction">C4 levels of detail</a> for choosing the right view.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/56a57357f2b1aa6be10000000a4450e5.html">SAP Master Data Governance (Classic Mode)</a> for change request, approval, activation and distribution concepts; check your edition and configuration.</li>
    </ul>
    <h3>Update log</h3>
    <ul><li>2026-12-26: Added a spoken walkthrough of context boundaries, authority and receiving evidence, with local illustrative checks. Clarified that examples describe agreed responsibilities rather than universal SAP behavior.</li></ul>
  </section>

  <section>
    <h2>What this skill is for</h2>
    <p>This skill produces a clear, bounded description of a single system within its environment. It answers: what is this system's responsibility, what does it need from other systems, what do other systems need from it, and where are the integration boundaries? The output is used during design, onboarding, incident response, and change impact analysis to prevent scope creep and boundary confusion.</p>
  </section>

  <section>
    <h2>When to use this skill</h2>
    <ul>
      <li>You are designing a new system and need to define what it will and will not do.</li>
      <li>You are onboarding a development or operations team and they need to understand system boundaries.</li>
      <li>An incident spans multiple systems and no one can agree which system is responsible for the failure.</li>
      <li>You are planning a change to one system and need to know which other systems might break.</li>
      <li>You are documenting a legacy system whose original architects have left the organization.</li>
    </ul>
  </section>

  <section>
    <h2>Real work situations</h2>
    <h3>Example 1: SAP MDG as master data hub</h3>
    <p>A company uses SAP MDG to govern material and customer master data. The system context map defines that MDG receives creation requests from SAP S/4HANA (via workflow), enriches and validates them, and distributes golden records to S/4HANA, Salesforce, and the data warehouse. In this example, the agreed map shows that MDG does not perform transactional processing, does not store historical pricing, and does not send data to the logistics platform. This boundary prevents a project from incorrectly asking MDG to handle shipment tracking data.</p>

    <h3>Example 2: Custom pricing engine on SAP BTP</h3>
    <p>A development team builds a custom pricing engine on SAP BTP that calculates complex regional discounts. The system context map defines that the engine receives product and customer data from S/4HANA via OData, receives competitor price feeds from an external market data service, and returns calculated prices to S/4HANA and a mobile sales app. The map explicitly states that the engine does not update master data, does not handle currency conversion, and does not store historical prices. This prevents scope creep during enhancement requests.</p>

    <h3>Example 3: Data warehouse in a mixed landscape</h3>
    <p>A SAP Datasphere instance serves as the enterprise data warehouse. The context map shows that it receives replicated data from S/4HANA CDS views, master data from MDG, and sales forecasts from Salesforce. It provides reporting to Power BI, self-service analytics to business users, and aggregated feeds to a planning system. The map records that Datasphere does not receive real-time transactional events, does not write back to S/4HANA, and is not the system of record for any master data. This boundary prevents operational teams from expecting real-time operational reporting.</p>

    <h3>Example 4: Integration middleware after a merger</h3>
    <p>After a merger, SAP Integration Suite becomes the central integration layer. The context map defines that it routes messages between S/4HANA, the acquired company's ERP, Salesforce, and logistics platforms. It performs protocol translation, message mapping, and basic error handling. It does not store business data long-term, does not perform business logic validation, and does not serve as a backup for failed downstream systems. This clarity prevents the integration team from being asked to implement data archiving or business rule enforcement.</p>
  </section>

  <section>
    <h2>Inputs required</h2>
    <ul>
      <li>The system name, version, and primary purpose (one sentence).</li>
      <li>List of systems that send data or events to this system (upstream dependencies).</li>
      <li>List of systems that receive data or events from this system (downstream dependencies).</li>
      <li>Human actors who interact with the system (users, administrators, data stewards).</li>
      <li>Data flows: what data enters, what data leaves, and what data is stored.</li>
      <li>Integration mechanisms: APIs, events, files, database links, message queues.</li>
      <li>Known boundary disputes: areas where other teams have asked this system to do something outside its scope.</li>
    </ul>
  </section>

  <section>
    <h2>Questions to ask</h2>
    <ul>
      <li>If this system were removed tomorrow, which business processes would stop and which would continue?</li>
      <li>Which data does this system create, which does it receive, and which does it only pass through?</li>
      <li>What is the one thing this system does that no other system in the landscape does?</li>
      <li>Which requests from other teams have you rejected because they were outside this system's scope?</li>
      <li>What is the slowest or most unreliable integration point, and what happens when it fails?</li>
      <li>Who is responsible for this system when it is healthy, and who is responsible when it fails?</li>
      <li>What would a new developer get wrong about this system's boundaries in their first week?</li>
    </ul>
  </section>

  <section>
    <h2>Working method</h2>
    <ol>
      <li><strong>Name the system and state its primary purpose.</strong> One sentence. If you cannot state it in one sentence, the system's scope is probably undefined.</li>
      <li><strong>Identify the system in the center of a context diagram.</strong> Draw or describe the system as a single box. Everything else is outside.</li>
      <li><strong>Map upstream systems.</strong> List every system that sends data, events, commands, or requests to this system. For each, note the data, the mechanism, and the frequency.</li>
      <li><strong>Map downstream systems.</strong> List every system that receives data, events, or responses from this system. For each, note the data, the mechanism, and whether the delivery is synchronous or asynchronous.</li>
      <li><strong>Map human actors.</strong> List users, administrators, and operators who interact with the system. Note what they do and what they expect.</li>
      <li><strong>Define what the system does not do.</strong> Explicitly list responsibilities that are commonly assumed but outside scope. This is the most valuable part of the map.</li>
      <li><strong>Map data at rest.</strong> Note what data the system stores, how long it retains it, and whether it is the system of record for that data.</li>
      <li><strong>Identify integration boundaries.</strong> For each interface, note the protocol, the data format, the ownership, and the error handling approach.</li>
      <li><strong>Validate with stakeholders.</strong> Review the map with the system owner, upstream and downstream system owners, and operations. Correct misattributions.</li>
      <li><strong>Publish and maintain.</strong> Store the map where developers, operations, and project teams can find it. Review when the system changes or when boundary disputes recur.</li>
    </ol>
  </section>

  <section>
    <h2>Decision rules</h2>
    <ul>
      <li>If the directions have distinct business meanings or failure modes, label them separately. A synchronous response can be described with its request when they form one exchange.</li>
      <li>If an integration uses a shared database or file system, classify it as a high-coupling boundary that requires explicit ownership.</li>
      <li>If a human actor performs a function that could be automated but is not, note it as a manual boundary, not as a system capability.</li>
      <li>If the system stores data but is not the system of record, note the actual system of record and the synchronization mechanism.</li>
      <li>If a boundary is disputed between two teams, record both views, flag the dispute, and escalate to architecture governance.</li>
      <li>If a map becomes difficult to read, keep the actual direct relationships and use focused views or a separate landscape diagram. Decompose into subsystems only when the system boundary and audience justify it.</li>
      <li>If an upstream system is external or SaaS, note the SLA, support channel, and escalation path explicitly.</li>
    </ul>
  </section>

  <section>
    <h2>Deliverables</h2>
    <ul>
      <li><strong>System Context Map</strong> — Diagram or structured text showing the system at the center with upstream, downstream, and human actors.</li>
      <li><strong>Boundary Definition Document</strong> — Text description of what the system does, what it does not do, and why.</li>
      <li><strong>Interface Summary</strong> — Table of all integration points with direction, data, mechanism, and ownership.</li>
      <li><strong>Data Responsibility Matrix</strong> — Table of data elements stored, with system of record, retention, and synchronization notes.</li>
    </ul>
  </section>

  <section>
    <h2>Templates</h2>
    <h3>System Context Map (Text format)</h3>
    <pre><code>
## System: &lt;Name&gt;

### Primary purpose
<!-- One sentence. Example: Govern and distribute golden master data for materials and customers. -->

### Upstream systems (send to this system)

| System | Data / Event | Mechanism | Frequency | Owner |
|--------|--------------|-----------|-----------|-------|
| SAP S/4HANA | Material creation request | MDG workflow trigger | On demand | MDM Team |
| Salesforce | Customer update event | Event Mesh | Real-time | CRM Team |

### Downstream systems (receive from this system)

| System | Data / Event | Mechanism | Frequency | Owner |
|--------|--------------|-----------|-----------|-------|
| SAP S/4HANA | Golden material record | Configured replication interface | Batch, hourly | MDM Team |
| Data Warehouse | Master data snapshot | OData extract | Daily | Data Team |

### Human actors

| Actor | Action | System area |
|-------|--------|-------------|
| Data Steward | Review and approve master data changes | MDG workflow inbox |
| MDM Administrator | Monitor distribution errors | MDG error log |

### What this system does NOT do

- Does not perform transactional processing (sales, procurement, production).
- Does not store historical pricing or contract terms.
- Does not send data directly to the logistics platform.
- Does not replace source system validation; it adds governance layer validation.

### Data at rest

| Data element | System of record | Retention | Notes |
|--------------|------------------|-----------|-------|
| Golden material master | This system (MDG) | Confirm retention policy | Confirm archive criteria |
| Customer master | This system (MDG) | Confirm retention policy | Verify privacy and legal requirements |

### Integration boundaries

| Interface ID | Direction | Protocol | Data format | Error handling | Owner |
|--------------|-----------|----------|-------------|----------------|-------|
| IF-001 | Inbound | OData | JSON | Retry 3x, then alert | Integration Team |
| IF-002 | Outbound | Configured replication interface | Agreed message schema | Queue and retry, verify application | Integration Team |
</code></pre>
  </section>

  <section>
    <h2>Quality checklist</h2>
    <ul>
      <li>The system's primary purpose is stated in one sentence.</li>
      <li>Every upstream and downstream system is named with specific data and mechanism.</li>
      <li>Material exclusions are listed to clarify boundaries, without inventing exclusions merely to reach a count.</li>
      <li>Every integration point has a defined error handling approach.</li>
      <li>Data at rest is listed with system of record and retention.</li>
      <li>The map has been validated by the system owner and at least one adjacent system owner.</li>
      <li>Human actors are included, not just systems.</li>
      <li>No boundary dispute remains unflagged or unresolved.</li>
    </ul>
  </section>

  <section>
    <h2>Common mistakes</h2>
    <ul>
      <li><strong>Mistake:</strong> Drawing the system context map as a network diagram without defining boundaries. <strong>Consequence:</strong> The diagram shows connectivity but not responsibility, and incident response teams still argue about ownership.</li>
      <li><strong>Mistake:</strong> Omitting what the system does not do. <strong>Consequence:</strong> Scope creep is inevitable because every adjacent team assumes the system can absorb new responsibilities.</li>
      <li><strong>Mistake:</strong> Treating a shared database as a clean integration boundary. <strong>Consequence:</strong> Changes by one team break another team's queries, and no one knows who is responsible.</li>
      <li><strong>Mistake:</strong> Creating the map once and never updating it. <strong>Consequence:</strong> New integrations, retired systems, and changed data flows make the map misleading.</li>
      <li><strong>Mistake:</strong> Including only technical systems and ignoring human actors. <strong>Consequence:</strong> Manual steps, approvals, and data steward actions are invisible, leading to automation proposals that ignore human checkpoints.</li>
    </ul>
  </section>

  <section>
    <h2>Agent instructions</h2>
    <p>When using this skill, an AI agent must:</p>
    <ol>
      <li><strong>Start with the primary purpose.</strong> Do not produce a context map until the system's one-sentence purpose is confirmed.</li>
      <li><strong>Use the text template.</strong> Generate the System Context Map in the exact Markdown template format. Include all sections: upstream, downstream, actors, does NOT do, data at rest, integration boundaries.</li>
      <li><strong>Be specific about mechanisms.</strong> Do not write "integrated with SAP." Write "receives material master via IDoc from SAP S/4HANA, batch hourly."</li>
      <li><strong>Explicitly list negative boundaries.</strong> The "does NOT do" section is mandatory. Ask the user for common scope creep requests if they cannot list them.</li>
      <li><strong>Flag missing ownership.</strong> If any integration point lacks an owner, flag it and ask for assignment.</li>
      <li><strong>Do not invent systems.</strong> If the user describes a system but cannot name adjacent systems, list placeholders and ask for confirmation.</li>
      <li><strong>Link to Atlas for integration patterns.</strong> If the system is part of an SAP landscape, reference <a href="/atlas/concepts/sap-integration-architecture/">SAP Integration Architecture</a> and <a href="/atlas/concepts/event-driven-architecture/">Event-Driven Architecture</a> for pattern guidance.</li>
    </ol>
  </section>

  <section>
    <h2>Related skills</h2>
    <ul>
      <li><a href="/skill-hub/architecture/capability-mapping-working-skill/">Capability Mapping</a> — Map the business functions that the system supports.</li>
      <li><a href="/skill-hub/architecture/solution-architecture-review-working-skill/">Solution Architecture Review</a> — Review a design against the boundaries this map defines.</li>
      <li><a href="/skill-hub/integration-architecture/interface-ownership-working-skill/">Interface Ownership</a> — Define ownership for each integration boundary.</li>
      <li><a href="/skill-hub/sap-ams/change-impact-analysis-working-skill/">Change Impact Analysis</a> — Assess how changes affect the mapped boundaries.</li>
    </ul>
  </section>

  <section>
    <h2>Related Atlas pages</h2>
    <ul>
      <li><a href="/atlas/concepts/sap-integration-architecture/">SAP Integration Architecture</a> — Patterns and constraints for SAP system boundaries.</li>
      <li><a href="/atlas/concepts/event-driven-architecture/">Event-Driven Architecture</a> — How event patterns affect system context and coupling.</li>
      <li><a href="/atlas/concepts/api-contracts/">API Contracts</a> — How API agreements define integration boundaries.</li>
      <li><a href="/atlas/concepts/data-contracts/">Data Contracts</a> — How data agreements constrain what crosses system boundaries.</li>
    </ul>
  </section>

  <section>
    <h2>Verification status and limitations</h2>
    <p>This skill is a public working interpretation of system context mapping practice. It is not official C4 model, UML, or ArchiMate documentation. It focuses on the lightweight text-based context map suitable for project and operational use. It does not cover detailed container or component-level decomposition. Use it as a boundary-clarification tool for teams that need to agree on system responsibilities, not as a comprehensive modeling methodology.</p>
  </section>
</article>
