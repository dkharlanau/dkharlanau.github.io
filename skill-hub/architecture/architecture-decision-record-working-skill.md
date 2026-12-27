---
layout: default
title: "Architecture Decision Record"
description: "Write an architecture decision record with alternatives, evidence and a review trigger. Test a 30-second promise from commit to visibility."
permalink: /skill-hub/architecture/architecture-decision-record-working-skill/
last_modified_at: 2026-12-27
tags: [solution-architecture, architecture-decisions, decision-making]
status: reviewed
verified: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/architecture/">Architecture</a></li>
    <li aria-current="page">Architecture Decision Record</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <p class="eyebrow">Skill Hub — Architecture</p>
  <h1>Architecture Decision Record</h1>
  <p class="lead">Record why a significant architectural choice was made, what options were rejected, and what consequences follow.</p>

  <section>
    <h2 id="listen-context-choice-consequence-review">Listen: keep the reasoning behind an architecture decision</h2>
    <p>The principle behind an architecture decision record is simple: preserve the reason for the choice, the conditions under which it is valid, and the consequences the team agrees to own. A decision without its context is like a road sign with no map. It tells the next person where to turn, but gives them no way to know whether that is still the right direction.</p>
    <p>Suppose we need to distribute approved customer master changes from SAP Master Data Governance to three business systems. One manages orders, another manages delivery, and the third handles reporting. The business wants the order system to know about a customer&#x27;s change within thirty seconds during normal operation. Reporting can wait until the next hour. The delivery application sometimes becomes unavailable during maintenance. The question is not whether events are more modern than an API. It is how to distribute a committed business change reliably, while making each system&#x27;s readiness visible.</p>
    <h3>Understand the decision before you compare products</h3>
    <p>I would start by separating the business promise from the mechanism. When a steward approves a customer change, does that mean the new record has been saved in the authoritative system? Does it mean all three consumers have applied it? Or does it mean distribution has started? Those are different states. If we treat them as one status, we will build the wrong interface, no matter which technology we select.</p>
    <p>An architecture decision record, usually called an ADR, is a small document that captures a significant design choice. Think of it as the memory of a decision, not a specification for every component. It explains why we decided to take a particular route. A detailed interface contract, a sequence diagram, a test plan and an operating procedure can be linked to it, but they remain separate documents. That keeps the ADR short enough for an engineer to understand the reasoning before changing the design.</p>
    <p>The first thing to record is the actual decision question. I would write that we need to choose how approved customer changes reach the three consumers and how the business knows which changes are ready. This is more useful than asking whether we should implement an event broker. The latter already assumes that messaging is the solution. The former leaves room for direct calls, polling, durable messaging or even a combination.</p>
    <p>Next, establish constraints. Identity, authorisation and the ability to account for a committed change are mandatory. The thirty-second target has a scope: healthy dependencies and an agreed workload. We still need a policy for what happens when the delivery system is down. We also need to know who owns the authoritative record, whether consumers can accept updates independently, whether an existing supported interface is available, and how much operating capacity the team has. Some of these may be unknown. Write them down as questions and assign a responsible role, rather than pretending that they are already settled.</p>
    <h3>Compare the options using the same business promise</h3>
    <p>Consider the first option, a direct synchronous service call. The caller waits for the receiver to respond. If the receiver applies the change and confirms the result, we can show that consumer&#x27;s readiness immediately. This approach is easy to understand and may be entirely reasonable for a small integration with a highly available receiver. It also avoids introducing a message broker purely for architectural fashion.</p>
    <p>The difficult part is failure. If the authoritative record is already committed and the third call fails, rolling back the original database transaction may no longer be possible. The other two consumers might have applied the change. Even if the response is lost, the receiver could still have committed it. So a synchronous call is not a guarantee of immediate consistency across three independent systems. A direct-call design still needs an operation identifier, a clear retry policy and a way to reconcile uncertain outcomes. If it introduces a durable retry journal, account for that operating responsibility rather than drawing a deceptively simple arrow.</p>
    <p>The next option is asynchronous distribution using a durable messaging service. The source records that a change needs to be delivered, a publisher sends the event, and consumers process it independently. In a custom application, a transactional outbox is one way to record the business change and the intention to publish it in the same local database transaction. In SAP, first examine supported change and distribution mechanisms for the selected object and release. Do not assume we have the freedom to insert our own outbox inside standard SAP transactions. The principle is to establish a reliable handover from the committed business change to distribution, not to force a fashionable implementation.</p>
    <p>The consumers no longer all have to be online when the source saves the change. That is valuable when the delivery application goes into maintenance. But now readiness becomes a separate state. A broker can retain a message, yet the warehouse may not have applied it. We need to track the source version and each consumer&#x27;s result. We also need to handle repeated delivery, changes arriving out of order, and failures that require attention. Asynchronous delivery can reduce coupling in time, but it does not make the applications independent of the meaning of the data.</p>
    <p>A third option is a scheduled delta synchronisation, where a consumer or integration service periodically requests records changed since a known position. For the reporting system, waiting several minutes may be perfectly acceptable. There must be a reliable way to move the position forward without skipping changes, and a way to recognise repeated records. A scheduled batch can be a simpler and cheaper answer when freshness requirements are modest. If our order system genuinely needs changes within thirty seconds, a once-per-hour batch is not a viable answer for that part of the process.</p>
    <p>Notice how the comparison changes when we consider each consumer separately. A mixture of messaging for operational systems and scheduled data extraction for reporting could be a strong alternative. There is no need to require the same distribution cadence across the complete landscape. We should, however, preserve one authoritative identity and a consistent definition of the committed change.</p>
    <h3>Record why the decision was made and when to question it</h3>
    <p>Assume our project is able to support a durable asynchronous integration and that the business permits temporary pending states. I would recommend asynchronous distribution for the operational consumers, with a separate readiness record for each receiver. I would explicitly describe the reporting option and whether it is part of this ADR or a separate decision. This is a recommendation under declared conditions, not evidence that the integration has been implemented or tested.</p>
    <p>The reason is not simply decoupling. We want one consumer&#x27;s temporary unavailability not to prevent approval at the source or delivery to another consumer. The accepted cost is that we must operate queues, handle repeated messages, monitor delivery status and provide a reconciliation process. If the business insists that an order can only proceed immediately after all consumers confirm, the design must change or a business operation must remain blocked until the relevant confirmation arrives. That requirement cannot be solved by making event delivery faster on paper.</p>
    <p>The ADR should also explain how we will determine whether the chosen design is acceptable. For example, the team could simulate an unavailable delivery receiver and confirm that the order system still applies the intended customer version, while the unavailable receiver remains pending rather than appearing successful. After restoration, it should catch up without applying the same business effect twice. A healthy-path timing test should establish whether eligible operational updates meet the agreed freshness target. Set the number and distribution of updates, the measurement start and end points, and the expected results before performing the test.</p>
    <p>These are acceptance conditions for implementation. They are not claims that the design already meets them. If an architecture group accepts the decision before these experiments are complete, preserve that distinction in the record. The status can be accepted, while the evidence remains pending and the release remains blocked. A document is not a test report.</p>
    <p>When requirements include mandatory controls, do not bury them in a weighted comparison. Imagine an architecture option has the best cost and development score but cannot prevent an unauthorised consumer from receiving protected customer data. No number of points for speed can make that acceptable. First check mandatory constraints. Then compare the viable alternatives using factors such as operating cost, delivery time, freshness, support effort and reversibility. A matrix is useful as a conversation aid; it is not a machine that makes the decision on behalf of the accountable team.</p>
    <h3>Design for the next engineer, not only today&#x27;s meeting</h3>
    <p>I would store the record in version control, close to the project documentation. An identifier such as ADR-021 and a specific title make it searchable. Give it an owner, an actual decision date, the context, alternatives, rationale, accepted consequences, scope and review triggers. Add links to the agreed interface contract, supporting experiments and related decisions, if those artifacts exist. Keep proposed evidence clearly marked. A reviewer should be able to understand the decision without reading every linked document.</p>
    <p>The record must also say what would cause us to reconsider. For the distribution decision, one trigger could be a new requirement for an immediate confirmed outcome across several systems. Another could be repeated failures to meet the agreed freshness objective in healthy conditions. A change to the consumer contract, a loss of the team&#x27;s operating capacity, or the removal of a supported interface can also invalidate an assumption. A review trigger is not an instruction to automatically switch technologies. It is a reason to revisit the problem and assess the evidence.</p>
    <p>Suppose six months later the orders application changes. It must validate a customer&#x27;s credit-related readiness before accepting a specific transaction. The architecture team might add a synchronous check for that particular operation while retaining asynchronous master data distribution. The new ADR should explain precisely which earlier choice it replaces or qualifies. Keep the earlier rationale as history rather than silently editing it as though everybody had always agreed to the newer design. A link from the superseded decision to the replacement helps developers and support engineers find the current direction.</p>
    <p>We should also distinguish reversing a document from reversing an implementation. Changing a status in the decision log takes seconds. Removing a messaging platform after three consumers have been built around it could require contract changes, migration of pending work, new monitoring and a period of parallel operation. Record what must be reconciled before a switch. If some messages have already produced business effects, a replay or rollback may create duplicates. The transition plan needs to handle actual application state, not only configuration.</p>
    <p>This is especially important when an AI coding assistant helps design or implement an integration. It can compare options, draft an ADR, suggest tests and inspect a proposed change against a known decision. But its confident language does not establish agreement from a business owner, authorisation to change an interface or evidence of actual reliability. Give it the applicable decision identifiers, current requirements and approved constraints. Ask it to expose any conflict with an accepted decision and show the relevant code or test. Do not let generated text silently change the decision status or invent a sign-off. That belongs to the authorised review process.</p>
    <p>In a small project, I would not create an ADR for every library patch or variable name. Record the decisions that shape boundaries, external contracts, operational responsibility or expensive future changes. A mandatory platform constraint can itself justify a record if it has important consequences and leaves different feasible implementation choices. If there truly is no choice, document the constraint and its implications without inventing alternatives just to fill in a template.</p>
    <p>The mental model is context, choice, consequence and review. Can the next engineer explain what problem we faced, why the chosen alternative was suitable, what responsibility we accepted, and what evidence would make us reconsider? If they can, the record is doing its job. The value is not the number of records we write. It is the number of expensive misunderstandings we avoid.</p>
  </section>

  <section>
    <h2 id="after-listening-decision-evidence">After listening: connect the record to evidence</h2>
    <p>Create a proposed ADR for customer distribution. Keep the decision question neutral. Record direct calls, durable asynchronous delivery and relevant scheduled extraction as separate options. Identify mandatory constraints before weighting preferences. Write down the scope of the thirty-second target, the observation point, owner and review triggers. Mark every unperformed test as pending.</p>
    <p><strong>Write the review trigger so a colleague can test it.</strong> Suppose an approved change commits at 09:00:00. The broker receives it at 09:00:02 and the order screen first shows it at 09:00:47. Which timestamp would you put in the decision record?</p>
    <p>My proposed entry would read, “Measure from commit to visibility on the order screen under the agreed workload. The order team investigates any observation over 30 seconds. Check delivery, application and cache timestamps before changing the transport.” In this fictional trace the team owes an investigation. The broker receipt alone would hide a 17-second miss.</p>
    <p><a href="/decisions/#revisit">Revisit an overnight feed when the promise changes</a>. If the clerk needs a confirmed outcome before proceeding, use the <a href="/atlas/concepts/integration-pattern-decision-matrix/">integration matrix</a> to separate that decision from the reporting feed.</p>

    <p>Copy this standalone Python 3 example into <code>check_adr.py</code> and run <code>python3 check_adr.py</code>. It models decision eligibility and evidence status separately, tests stale or missing consumer confirmations and follows a replacement record without looping. It does not automate architectural approval. The acceptance evidence in the second example is a declared test fixture, not real integration evidence.</p>
    <pre><code class="language-python">from copy import deepcopy

# Illustrative decision contract; no real SAP or approval workflow.
record = {
    &quot;id&quot;: &quot;ADR-021&quot;, &quot;status&quot;: &quot;accepted&quot;, &quot;owner&quot;: &quot;integration architect&quot;,
    &quot;choice&quot;: &quot;durable_async&quot;, &quot;alternatives&quot;: {
        &quot;direct&quot;: {&quot;mandatory&quot;: True, &quot;operating_cost&quot;: 2},
        &quot;durable_async&quot;: {&quot;mandatory&quot;: True, &quot;operating_cost&quot;: 3},
        &quot;unrestricted&quot;: {&quot;mandatory&quot;: False, &quot;operating_cost&quot;: 1},
    },
    &quot;reviews&quot;: [&quot;freshness breach&quot;, &quot;changed confirmation requirement&quot;],
    &quot;required&quot;: [&quot;outage_isolation&quot;, &quot;replay&quot;, &quot;healthy_freshness&quot;],
    &quot;evidence&quot;: {},
}
def readiness(r):
    if r[&quot;choice&quot;] not in r[&quot;alternatives&quot;]:
        return &quot;invalid choice&quot;
    if not r[&quot;alternatives&quot;][r[&quot;choice&quot;]][&quot;mandatory&quot;]:
        return &quot;blocked constraint&quot;
    if not r[&quot;owner&quot;] or not r[&quot;reviews&quot;]:
        return &quot;incomplete record&quot;
    if r[&quot;status&quot;] != &quot;accepted&quot;:
        return &quot;decision not accepted&quot;
    if any(r[&quot;evidence&quot;].get(k) != &quot;pass&quot; for k in r[&quot;required&quot;]):
        return &quot;implementation unproven&quot;
    return &quot;eligible for release review&quot;

def consumer_readiness(expected_version, confirmations):
    return {k: v == expected_version for k, v in confirmations.items()}

def current_record(records, old_id):
    seen = set()
    while old_id not in seen:
        seen.add(old_id)
        r = records.get(old_id)
        if not r:
            return None
        if r[&quot;status&quot;] == &quot;accepted&quot;:
            return old_id
        if r[&quot;status&quot;] != &quot;superseded&quot;:
            return None
        old_id = r.get(&quot;replacement&quot;)
    return None

checks = 0
def verify(actual, expected):
    global checks
    assert actual == expected, (actual, expected)
    checks += 1

verify(readiness(record), &quot;implementation unproven&quot;)
ready = deepcopy(record)
ready[&quot;evidence&quot;] = dict.fromkeys(ready[&quot;required&quot;], &quot;pass&quot;)
verify(readiness(ready), &quot;eligible for release review&quot;)
for k in ready[&quot;required&quot;]:
    bad = deepcopy(ready)
    bad[&quot;evidence&quot;][k] = &quot;fail&quot;
    verify(readiness(bad), &quot;implementation unproven&quot;)
    del bad[&quot;evidence&quot;][k]
    verify(readiness(bad), &quot;implementation unproven&quot;)
bad = deepcopy(ready)
bad[&quot;choice&quot;] = &quot;unrestricted&quot;
verify(readiness(bad), &quot;blocked constraint&quot;)
bad[&quot;choice&quot;] = &quot;missing&quot;
verify(readiness(bad), &quot;invalid choice&quot;)
bad = deepcopy(ready)
bad[&quot;owner&quot;] = &quot;&quot;
verify(readiness(bad), &quot;incomplete record&quot;)
bad = deepcopy(ready)
bad[&quot;reviews&quot;] = []
verify(readiness(bad), &quot;incomplete record&quot;)
bad = deepcopy(ready)
bad[&quot;status&quot;] = &quot;proposed&quot;
verify(readiness(bad), &quot;decision not accepted&quot;)
verify(consumer_readiness(8, {&quot;orders&quot;: 8, &quot;delivery&quot;: 7, &quot;reporting&quot;: None}),
       {&quot;orders&quot;: True, &quot;delivery&quot;: False, &quot;reporting&quot;: False})
verify(consumer_readiness(8, {&quot;orders&quot;: 8, &quot;delivery&quot;: 8}), {&quot;orders&quot;: True, &quot;delivery&quot;: True})
history = {&quot;021&quot;: {&quot;status&quot;: &quot;superseded&quot;, &quot;replacement&quot;: &quot;034&quot;},
           &quot;034&quot;: {&quot;status&quot;: &quot;accepted&quot;}}
verify(current_record(history, &quot;021&quot;), &quot;034&quot;)
verify(current_record(history, &quot;034&quot;), &quot;034&quot;)
verify(current_record(history, &quot;999&quot;), None)
verify(current_record({&quot;021&quot;: {&quot;status&quot;: &quot;superseded&quot;, &quot;replacement&quot;: &quot;034&quot;}}, &quot;021&quot;), None)
verify(current_record({&quot;021&quot;: {&quot;status&quot;: &quot;superseded&quot;, &quot;replacement&quot;: &quot;021&quot;}}, &quot;021&quot;), None)
verify(current_record({&quot;021&quot;: {&quot;status&quot;: &quot;proposed&quot;}}, &quot;021&quot;), None)
print(f&quot;{checks} illustrative ADR checks passed&quot;)
</code></pre>
    <p>Expected result: 21 illustrative ADR checks passed. Change the constraint check to always allow a choice, remove the missing-evidence gate or accept a proposed replacement as current. The negative examples should fail. In real projects, ensure evidence is attributable to the actual reviewed version, workload and authorised sign-off; this simple example does not validate those bindings, distributed ordering, security or runtime performance.</p>
    <h3>Further reading</h3>
    <ul>
      <li><a href="https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/adr-process.html">AWS Prescriptive Guidance: ADR process</a> — decision lifecycle and implementation review.</li>
      <li><a href="https://docs.aws.amazon.com/prescriptive-guidance/latest/architectural-decision-records/best-practices.html">AWS: ADR best practices</a> — retain superseded records.</li>
      <li><a href="https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record">Microsoft Well-Architected Framework: maintain an ADR</a> — context, implications and repository organisation.</li>
    </ul>
  </section>

  <section>
    <h2>What this skill is for</h2>
    <p>This skill produces a concise, durable record of a significant architecture decision. It captures the context that forced a choice, the options that were considered, the decision that was made, and the consequences — positive and negative — that follow from it. The output prevents future teams from revisiting the same question without context, and it protects against the gradual erosion of architectural intent as personnel change.</p>
  </section>

  <section>
    <h2>When to use this skill</h2>
    <ul>
      <li>You must choose between two or more technical approaches and the choice will be hard to reverse.</li>
      <li>A design review identified a decision point that needs explicit documentation.</li>
      <li>A new team member or vendor is questioning a design choice that was made two years ago.</li>
      <li>An audit or compliance review requires evidence that architecture decisions were made with due diligence.</li>
      <li>You are standardizing decision records across a program so that all projects produce comparable documentation.</li>
    </ul>
  </section>

  <section>
    <h2>Real work situations</h2>
    <h3>Example 1: Synchronous vs asynchronous customer master distribution</h3>
    <p>A project must decide how to distribute customer master data from SAP MDG to three downstream systems. Option A is direct synchronous services with receiver confirmations. Option B is asynchronous notification and distribution through a supported SAP integration mechanism, with eventual convergence subject to recovery and reconciliation. The ADR proposes Option B because two downstream systems have lower availability than MDG and direct calls could propagate failures. Thirty seconds is a healthy-path freshness target to be validated, not a delivery guarantee. During outages, consumer readiness remains pending until confirmed.</p>

    <h3>Example 2: Custom development vs standard SAP functionality</h3>
    <p>A business unit requests a custom pricing calculation in SAP SD because the standard procedure does not support their regional discount matrix. The ADR records that custom development was rejected in favor of configuring the standard condition technique with a new condition type and scale base. The consequence is that the solution stays within clean core boundaries but requires more complex condition record maintenance.</p>

    <h3>Example 3: Cloud vs on-premise data warehouse</h3>
    <p>A company must replace its aging SAP Business Warehouse system. The ADR evaluates cloud data warehouse, SAP Datasphere, and on-premise HANA upgrade. It records that SAP Datasphere was chosen because it preserves existing BW query investments while adding cloud scalability. The consequence is a hybrid landscape with data federation complexity that the operations team must manage.</p>

    <h3>Example 4: Microservices vs modular monolith for extensions</h3>
    <p>A development team wants to build a set of extensions to SAP S/4HANA using microservices on SAP BTP. The ADR records that a modular monolith on BTP Cloud Foundry was chosen instead because the team size is four developers, the expected load is moderate, and the operational overhead of distributed tracing and service mesh exceeds the team's capacity. The consequence is that future scaling beyond the monolith will require a deliberate re-architecture.</p>
  </section>

  <section>
    <h2>Inputs required</h2>
    <ul>
      <li>The decision question, stated as a single sentence (for example: "How should customer master data be distributed to downstream systems?").</li>
      <li>The context: what situation, constraint, or requirement forces this decision now.</li>
      <li>Alternatives with descriptions and explicit feasibility or constraint reasons, not just one preferred option.</li>
      <li>Evaluation criteria: what dimensions matter (cost, time, risk, maintainability, scalability, compliance).</li>
      <li>Stakeholder input: who advocated for each option and why.</li>
      <li>Reversibility assessment: how hard and expensive it would be to change this decision later.</li>
    </ul>
  </section>

  <section>
    <h2>Questions to ask</h2>
    <ul>
      <li>What specific situation forces this decision now, rather than later or never?</li>
      <li>What is the cheapest option, what is the fastest option, and what is the safest option? Are they the same?</li>
      <li>Who will maintain this decision in two years, and do they have the skills for the chosen option?</li>
      <li>What happens if we need to reverse this decision in six months? What would it cost?</li>
      <li>Which option keeps us closest to standard SAP or standard platform functionality?</li>
      <li>What are we giving up by choosing this option? What capability do we lose?</li>
      <li>Does this decision create a new dependency, a new vendor lock-in, or a new single point of failure?</li>
    </ul>
  </section>

  <section>
    <h2>Working method</h2>
    <ol>
      <li><strong>State the decision question.</strong> Write one sentence that captures exactly what must be decided. Avoid framing the question to favor one option.</li>
      <li><strong>Describe the context.</strong> Explain the situation, constraints, and requirements that make this decision necessary. Include deadlines, budget limits, and regulatory factors.</li>
      <li><strong>Define evaluation criteria.</strong> List 3–5 criteria that will be used to compare options. Weight them if the team agrees on relative importance.</li>
      <li><strong>List options.</strong> Describe each option at a consistent level of detail. Include at least two viable options and a "do nothing" or status quo option where relevant.</li>
      <li><strong>Evaluate each option.</strong> Against each criterion, record pros, cons, and risks. Be honest about drawbacks of the option you prefer.</li>
      <li><strong>Make the decision.</strong> State which option is chosen and why. Cite the criteria that tipped the balance.</li>
      <li><strong>Record consequences.</strong> List positive consequences (what we gain) and negative consequences (what we accept or lose). Include technical debt, new dependencies, and skill requirements.</li>
      <li><strong>Assess reversibility.</strong> Rate the decision as easily reversible, moderately reversible, or irreversible. Describe what would be required to reverse it.</li>
      <li><strong>Assign ownership and review date.</strong> Name the person or role accountable for this decision. Set a date when the decision should be revisited.</li>
      <li><strong>Link related decisions.</strong> Reference other ADRs that this decision depends on or affects.</li>
    </ol>
  </section>

  <section>
    <h2>Decision rules</h2>
    <ul>
      <li>If only one option is viable, record the constraint, why alternatives are unavailable, and significant consequences. Use an ADR if the remaining decision is architecturally significant; do not invent alternatives.</li>
      <li>If the preferred option is custom development when a standard alternative exists, require explicit justification with named trade-offs.</li>
      <li>If a decision is irreversible or expensive to reverse, escalate to program or enterprise architecture for approval before recording.</li>
      <li>If an option introduces a new vendor or platform, evaluate exit cost and data portability explicitly.</li>
      <li>First eliminate options that fail mandatory constraints. If viable options are otherwise comparable, existing team skills and operating capacity may tip the balance; record why.</li>
      <li>If a decision contradicts a previous ADR, record the superseding relationship and update the status of the old ADR.</li>
      <li>If no owner has been assigned, record the question as proposed or unresolved rather than treating it as accepted.</li>
    </ul>
  </section>

  <section>
    <h2>Deliverables</h2>
    <ul>
      <li><strong>Architecture Decision Record (ADR)</strong> — The primary artifact: context, options, decision, consequences, reversibility, owner, review date.</li>
      <li><strong>Decision Log Entry</strong> — One-line summary for a master decision log: ID, date, question, decision, status.</li>
      <li><strong>Stakeholder Input Summary</strong> — Who advocated for which option and their key arguments (optional but valuable for contentious decisions).</li>
    </ul>
  </section>

  <section>
    <h2>Templates</h2>
    <h3>Architecture Decision Record (Markdown)</h3>
    <pre><code>---
artifact: Architecture Decision Record
id: ADR-001
date: YYYY-MM-DD
status: proposed | accepted | deprecated | superseded
owner: Name | Role
review_date: YYYY-MM-DD
---

## Decision question
<!-- One sentence. Example: How should customer master data be distributed to downstream systems? -->

## Context
<!-- What situation forces this decision? Constraints, requirements, deadlines. -->

## Evaluation criteria
<!-- 3-5 criteria used to compare options. Weight if agreed. -->

## Options considered

### Option 1: &lt;Name&gt;
- Description:
- Pros:
- Cons:
- Risks:

### Option 2: &lt;Name&gt;
- Description:
- Pros:
- Cons:
- Risks:

### Option 3: &lt;Name&gt; (if applicable)
- Description:
- Pros:
- Cons:
- Risks:

## Decision
<!-- Which option was chosen and why. Cite the criteria that tipped the balance. -->

## Consequences

### Positive
- 

### Negative
- 

## Reversibility
<!-- Easily reversible | Moderately reversible | Irreversible. What would be required to reverse? -->

## Acceptance evidence and review triggers
<!-- Required tests, evidence status, conditions for reconsideration, and links to authorised review -->

## Related decisions
<!-- Links to other ADRs this depends on or affects; supersedes/superseded by where applicable -->
</code></pre>

    <h3>Decision Log Entry</h3>
    <pre><code>| ID | Date | Question | Decision | Status | Owner | Review Date |
|----|------|----------|----------|--------|-------|-------------|
| ADR-001 | YYYY-MM-DD | How to distribute customer master data | Async via Event Mesh | Accepted | Integration Architect | YYYY-MM-DD |
| ADR-002 | YYYY-MM-DD | Custom pricing vs standard condition technique | Standard with new condition type | Accepted | SD Functional Lead | YYYY-MM-DD |
</code></pre>
  </section>

  <section>
    <h2>Quality checklist</h2>
    <ul>
      <li>The decision question is a single sentence with no embedded preference.</li>
      <li>Alternatives are described consistently; any non-viable option has an explicit blocking reason.</li>
      <li>Every option has at least one con or risk recorded honestly.</li>
      <li>The decision explicitly cites which criteria tipped the balance.</li>
      <li>Consequences include both positive and negative outcomes.</li>
      <li>Reversibility is rated and the reversal cost is described.</li>
      <li>A named owner and a review date are assigned.</li>
      <li>The ADR is linked to related decisions where applicable.</li>
      <li>The ADR has been shared with the team that will implement and operate it.</li>
    </ul>
  </section>

  <section>
    <h2>Common mistakes</h2>
    <ul>
      <li><strong>Mistake:</strong> Recording only the chosen option, not the rejected ones. <strong>Consequence:</strong> Future teams revisit the same question because they do not know why alternatives were discarded.</li>
      <li><strong>Mistake:</strong> Framing the decision question to favor one answer. <strong>Consequence:</strong> The ADR becomes rationalization, not documentation, and loses credibility.</li>
      <li><strong>Mistake:</strong> Omitting negative consequences. <strong>Consequence:</strong> The team is surprised by technical debt, operational burden, or capability loss that was known but not communicated.</li>
      <li><strong>Mistake:</strong> Writing ADRs for trivial decisions. <strong>Consequence:</strong> The decision log becomes noise, and important decisions are lost in volume.</li>
      <li><strong>Mistake:</strong> Never revisiting decisions. <strong>Consequence:</strong> An ADR accepted three years ago under different constraints continues to constrain the architecture even though the context has changed.</li>
    </ul>
  </section>

  <section>
    <h2>Agent instructions</h2>
    <p>When using this skill, an AI agent must:</p>
    <ol>
      <li><strong>Extract the decision question.</strong> If the user describes a situation without a clear question, help them formulate one neutral sentence.</li>
      <li><strong>Ask for credible alternatives and constraints.</strong> If the user presents only one option, ask what alternatives were considered or what the status quo would look like. Do not fabricate feasible choices.</li>
      <li><strong>Be honest about drawbacks.</strong> For every option, including the preferred one, list at least one con or risk. Do not sanitize the record.</li>
      <li><strong>Use the template.</strong> Produce the ADR in the exact Markdown template format provided. Fill every section.</li>
      <li><strong>Do not invent stakeholder input.</strong> If the user does not provide who advocated for which option, leave the stakeholder summary empty or ask for it.</li>
      <li><strong>Assess reversibility realistically.</strong> Do not default to "moderately reversible." Consider data migration, contract terms, skill retraining, and integration rework.</li>
      <li><strong>Link to related skills.</strong> If the ADR concerns integration, reference <a href="/skill-hub/integration-architecture/event-driven-architecture-working-skill/">Event-Driven Architecture</a> or <a href="/skill-hub/integration-architecture/api-integration-working-skill/">API Integration</a>. If it concerns data, reference <a href="/atlas/concepts/data-contracts/">Data Contracts</a>.</li>
    </ol>
  </section>

  <section>
    <h2>Related skills</h2>
    <ul>
      <li><a href="/skill-hub/architecture/solution-architecture-review-working-skill/">Solution Architecture Review</a> — The review process that often surfaces decisions needing ADRs.</li>
      <li><a href="/skill-hub/architecture/system-context-mapping-working-skill/">System Context Mapping</a> — Define the boundaries that decisions affect.</li>
      <li><a href="/skill-hub/integration-architecture/event-driven-architecture-working-skill/">Event-Driven Architecture</a> — Deep-dive for decisions about asynchronous patterns.</li>
      <li><a href="/skill-hub/integration-architecture/api-integration-working-skill/">API Integration</a> — Deep-dive for decisions about API design and ownership.</li>
    </ul>
  </section>

  <section>
    <h2>Related Atlas pages</h2>
    <ul>
      <li><a href="/atlas/concepts/sap-event-driven-architecture/">SAP Event-Driven Architecture</a> — Context for decisions about event-based integration in SAP landscapes.</li>
      <li><a href="/atlas/concepts/sap-clean-core-strategy/">SAP Clean Core Strategy</a> — How clean core principles constrain custom vs standard decisions.</li>
      <li><a href="/atlas/concepts/data-contracts/">Data Contracts</a> — How data agreements affect architectural choices.</li>
      <li><a href="/atlas/concepts/api-contracts/">API Contracts</a> — How API design commitments constrain and enable decisions.</li>
    </ul>
  </section>

  <section>
    <h2>Verification status and limitations</h2>
    <p>This skill is a public working interpretation of architecture decision recording practice. It is not an official standard from any framework body. It focuses on the lightweight ADR format suitable for project and program use. It does not cover enterprise architecture board governance, formal architectural review boards, or compliance-mandated decision processes. Use it as a practical method for capturing context and rationale, not as a substitute for organizational governance where required.</p>
  </section>
  <section>
    <h2>Update log</h2>
    <ul><li><time datetime="2026-12-25">25 December 2026</time>: added a spoken architecture decision walkthrough, refined distribution and constraint examples, and verified 21 local decision-evidence checks. No real SAP or production validation was performed.</li></ul>
  </section>
</article>
