---
topics: ["architecture", "non-functional-requirements"]
layout: default
title: "Non-Functional Requirements"
description: "Define measurable quality attributes — performance, availability, security, maintainability — that constrain the solution."
permalink: /skill-hub/architecture/non-functional-requirements-working-skill/
last_modified_at: 2026-12-25
status: reviewed
verified: true
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/skill-hub/">Skill Hub</a></li>
    <li><a href="/skill-hub/architecture/">Architecture</a></li>
    <li aria-current="page">Non-Functional Requirements</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <p class="eyebrow">Skill Hub — Architecture</p>
  <h1>Non-Functional Requirements</h1>
  <p class="lead">Define measurable quality attributes — performance, availability, security, maintainability — that constrain the solution.</p>


  <section>
    <h2 id="listen-outcome-conditions-target-proof">Listen: give a quality requirement a measurable business meaning</h2>
    <p>The principle I use for a non-functional requirement is that we must define the business outcome that needs to remain acceptable, the conditions under which it must remain acceptable, and the evidence we need to prove it. Only then should we select a technical target. This is important because the number we put into a requirements document often determines the architecture, the testing cost and the operational commitments of an entire project.</p>
    <p>Imagine a distribution company replacing its order portal. The business says the new system must be fast, reliable and secure. Every vendor can agree with those three words. But the warehouse has a cut-off time at four o&#x27;clock. A customer who places an order just before that cut-off expects a clear answer about whether it has been accepted. If the portal displays a success message but the ERP does not receive the order for another hour, has the requirement been met? From the buyer&#x27;s point of view, the answer may be no. The portal has delivered a fast screen, not necessarily a reliable order process.</p>
    <p>That is the difference between a functional requirement and a quality requirement. The functional requirement describes what the system must do. In this case, accept a valid customer&#x27;s order. A quality requirement specifies a characteristic or constraint of that behaviour. How quickly must the system acknowledge the request? How soon must the accepted order become available for fulfilment? Under what workload? What happens when the connection to the ERP is unavailable? Those questions cannot be answered by naming a faster database or a newer integration platform.</p>
    <h3>Begin with the business journey</h3>
    <p>I would ask the business owner to describe a normal day and the difficult part of that day. How many orders arrive? Do they arrive evenly throughout the working day, or does most of the work arrive in the last thirty minutes before the cut-off? Are there many small orders or a few with hundreds of items? Do users operate from a managed desktop in the office or a warehouse device with limited network quality? These distinctions determine which load and failure conditions we need to reproduce.</p>
    <p>Suppose we agree that the first pilot will handle ten order submissions per second during a ten-minute peak, with a declared mix of small and large orders and a representative network delay. This is an example workload, not a general recommendation for SAP. It is a proposed condition that the business and technical teams would validate. The acceptance test should record its data volume, software versions, available capacity, cache state and dependency configuration. Without those details, a benchmark can be almost impossible to reproduce.</p>
    <p>Now separate an immediate acknowledgement from the actual business outcome. For a synchronous design, a user may expect the ERP-confirmed order number in the response. For an asynchronous design, the portal may acknowledge receipt quickly and then provide the result after processing. The second approach can absorb a temporary downstream outage or burst of traffic, but only if we have durable acceptance, a clear pending state and an agreed deadline for the outcome. A two-second acknowledgement is not equivalent to a two-second confirmed order. If both architectures are being compared, their measurements must describe equivalent customer promises.</p>
    <h3>Choose the evidence before the number</h3>
    <p>A service level indicator, or SLI, measures a property of the delivered service. A service level objective, or SLO, specifies the target for that indicator across an agreed window. A service level agreement, or SLA, is a formal agreement with obligations and consequences. A business acceptance threshold for a new system need not be a contractual SLA or a recurring production SLO, but we should be explicit about which type of decision we are making. They can use similar measurements for different purposes.</p>
    <p>For our example, I would define one indicator for an order attempt: a request within the agreed scope is good if it receives the correct outcome within two seconds. The denominator contains all eligible attempts, including requests that time out or fail. If the actual order remains pending, it is not counted as a confirmed order simply because an HTTP response arrived quickly. An expected rejection of an invalid order might be a correct outcome for a different test category; decide that classification in advance. Avoid silently excluding errors from a latency calculation simply because they do not have a normal response duration.</p>
    <p>Here is a small calculation. Imagine one hundred eligible attempts. Ninety-four complete correctly in about one second. Four complete correctly after three seconds. Two fail. If we calculate the ninety-fifth percentile only across the ninety-eight successful completions, that percentile can still be around one second. Using the nearest-rank definition, the required rank is the ninety-fourth value, which is one of the fast results. The successful-response latency metric looks excellent. But only ninety-four out of one hundred attempts met the agreed correct-and-timely outcome. If the objective were ninety-five percent, the test fails. Both numbers can be mathematically correct while answering different business questions.</p>
    <p>Percentiles are useful when we need to understand the distribution of response times. The ninety-fifth percentile is a value at or below which approximately ninety-five percent of the observations fall, according to the chosen estimator. It is more informative than an average if a small number of users regularly encounter slow responses. But it must be paired with the denominator and outcome definition. I would keep completed-response percentiles, timeout and error counts, and the combined good-event indicator. The Google SRE workbook discusses this kind of service-level indicator and the value of measuring from a user-relevant point.</p>
    <p>Suppose the production owner agrees to a ninety-nine-point-nine percent timely-correct objective over a thirty-day window. For a period with one hundred thousand eligible attempts, that permits at most one hundred bad outcomes under the defined counting rule. That is an error budget expressed as a number of events. It is not permission to do one hundred damaging transactions or ignore security constraints. The organisation can choose to spend some engineering effort improving reliability when the budget is being consumed too quickly, rather than debating each incident from first principles.</p>
    <p>Do not confuse event-based availability with a time-based uptime objective. A thirty-day period contains forty-three thousand two hundred minutes. A ninety-nine-point-nine percent time-based availability target corresponds to forty-three point two minutes of permitted unavailability if all minutes count. The same percentage evaluated by requests can produce a very different result, especially when activity is concentrated around the shipping cut-off. Decide which measure answers the actual business question. You can track both.</p>
    <h3>Make the workload and observation point explicit</h3>
    <p>For an application performance test, choose the observation point that matches the promise. Browser timing can show the experience from the user&#x27;s perspective. An application trace can explain where the duration was spent. A database trace can diagnose a slow query. Those are useful at different levels. Measuring a backend call does not prove that the complete Fiori page loaded in the required time. Measuring every request from the browser may add useful network effects but requires consistent device and test conditions.</p>
    <p>To build a repeatable workload, a tool such as Grafana k6 can define request arrival rates and pass or fail thresholds. The team needs to decide whether load is determined by a fixed number of simulated users, or whether requests should continue arriving at a specified rate independent of previous responses. The distinction matters when a service slows under pressure. If the test client waits for each response before submitting the next request, the offered workload may decrease just as the service becomes overloaded. For an independently arriving workload, account for iterations that the generator did not start. They must not silently disappear from the evidence. A test with fewer actual attempts than intended may be inconclusive rather than a pass. The k6 documentation explains its arrival-rate executors, dropped iterations and threshold behaviour.</p>
    <p>I would test the business result too. A response that reports success with an incorrect price or duplicated order cannot be counted as good merely because an HTTP status code is successful. In another run, we might observe latency and a legitimate business rejection under controlled inputs. Decide which outcomes are supposed to be returned for each case, and use a separate correctness check. As a practical alternative to a large performance suite, a simple repeatable workload may be enough to reveal a slow dependency early in design. But it does not establish readiness at the agreed peak until we have tested that peak or an evidence-backed equivalent.</p>
    <h3>Recovery is not just restarting servers</h3>
    <p>Next I would discuss failure and recovery. The Recovery Time Objective, or RTO, is the maximum agreed duration for restoring the defined service after a failure. The Recovery Point Objective, or RPO, describes the acceptable loss of recoverable data in terms of time. They are independent: a service may recover quickly from an older backup or slowly from an almost current recoverable state. AWS Well-Architected guidance recommends defining both objectives from the business impact and testing the actual recovery capability.</p>
    <p>Suppose a failure happens at ten in the morning. The infrastructure is healthy again twelve minutes later, but order processing is not ready until ten forty-seven, after replay and reconciliation of pending orders. Under an objective of restoring usable order processing within thirty minutes, the recovery test fails. The application was on a green dashboard after twelve minutes. The business process was not. Establish the actual recovery point too. If the recovered and verified data includes all required transactions through nine fifty-two, its measured gap is eight minutes. That may meet a fifteen-minute data-loss objective, if there are no other missing transactions or unresolved consistency problems. It is evidence from the recovered state, not simply the time a backup job last reported success.</p>
    <p>The design may include a durable queue or transaction log, redundancy, an available recovery environment and a tested replay process. Their costs should be compared against the required recovery capability. A warm standby might be appropriate for a critical operational flow, while a backup and restore process may be sufficient for a non-critical reporting workload. But no architecture automatically guarantees a chosen RTO or RPO. Rehearse failure of realistic dependencies and the ability to bring the entire flow back to a reconciled state. Keep the recovery runbook, operating owner and actual observations.</p>
    <h3>Handle quality attributes that do not fit a simple number</h3>
    <p>A security requirement is not always best expressed as a percentage. A user without permission for a particular customer record must not be able to read that record through the endpoint, regardless of how many other requests were correct. We can identify the policy, the actor, the object and the operation. Then we can verify the expected denial in representative negative checks, inspect the implementation and perform the applicable security review. That establishes the evidence for the control; it does not guarantee absence of every possible vulnerability.</p>
    <p>For a warehouse mobile application, secure transport, remote server authentication, device or user authentication, offline data protection and server-side authorisation are distinct controls. Certificate pinning constrains which remote identity the app trusts; it does not by itself authenticate the device or user. If the risk profile and selected platform control require pinning, evaluate certificate rotation and renewal, because a pinned identity can prevent the app connecting after an unplanned change. Consult the applicable security owner and documented OWASP MASVS controls. The protocol and algorithm choices in a project are examples to be validated against its risk, compatibility and policy, not universal regulatory requirements.</p>
    <p>This matters when a quality requirement has no existing monitoring method. The need does not disappear. If it is essential, include the missing verification mechanism in the design, assign an owner and track that evidence gap. If the proposed target is genuinely negotiable, the appropriate stakeholders can revise it. Legal, contractual or mandatory security obligations may not be negotiable simply because the team lacks a convenient test. The decision must follow the applicable approved requirements rather than a generic prioritisation rule.</p>
    <p>In an architecture discussion I would bring three things to a review: the requirement with its boundary and conditions, an explicit method for verifying it, and the trade-off we are asking the business to accept. We can then decide whether we need a simpler design with better evidence, more capacity, a different integration contract, or extra engineering investment. My memory cue is outcome, conditions, target, proof. Identify the useful outcome, define when it must hold, agree its measurable or verifiable target, and establish what counts as evidence.</p>
  </section>

  <section>
    <h2>What this skill is for</h2>
    <p>This skill produces a set of non-functional requirements (NFRs) that constrain a solution design with measurable quality attributes. It moves beyond adjectives like "fast" or "secure" to specific, testable statements like "95th percentile response time under 2 seconds at 1,000 concurrent users" or "RPO under 15 minutes, RTO under 4 hours." The output is used during solution design, vendor evaluation, acceptance testing, and operational handover.</p>
  </section>

  <section>
    <h2>When to use this skill</h2>
    <ul>
      <li>A project has detailed functional requirements but no quality targets, and the vendor proposal lacks performance commitments.</li>
      <li>An existing system is failing under load and you need to define what "enough" means before investing in scaling.</li>
      <li>You are writing a request for proposal and need NFRs that vendors can price and test against.</li>
      <li>An operations team is taking over a system and needs measurable targets for monitoring and alerting.</li>
      <li>A compliance audit found that security and availability requirements were never documented.</li>
    </ul>
  </section>

  <section>
    <h2>Real work situations</h2>
    <h3>Example 1: SAP Fiori launch performance</h3>
    <p>A company rolls out SAP Fiori to 5,000 users. The functional requirements cover which apps and transactions are needed. The NFR work defines that the Fiori launchpad must load in under 3 seconds on a standard corporate laptop with 100 ms latency to the data center, and that search results must return in under 2 seconds for the 95th percentile. Without these numbers, the project cannot validate whether performance issues are in the app, the network, or the backend.</p>

    <h3>Example 2: Integration platform availability</h3>
    <p>A new SAP Integration Suite tenant will handle order-to-cash flows between S/4HANA and a CRM. The business states that "the integration must be reliable." The NFR work translates this into: message delivery success rate of 99.95%, maximum retry duration of 24 hours, alert generation within 5 minutes of failure, and RTO of 2 hours for critical flows. These targets drive the monitoring design and the SLA with the operations team.</p>

    <h3>Example 3: Data warehouse query performance</h3>
    <p>A SAP Datasphere implementation must support month-end reporting for 200 concurrent analysts. The NFR work defines that standard reports must complete in under 30 seconds, ad-hoc queries on pre-aggregated data in under 120 seconds, and that the system must handle a specified two-times-peak workload within the same agreed latency and error thresholds. These numbers determine the sizing, the aggregation strategy, and the need for query optimization.</p>

    <h3>Example 4: Mobile warehouse application security</h3>
    <p>A custom mobile app for SAP EWM runs on handheld devices in a warehouse. The NFR work defines that the security owner requires authenticated encrypted transport, independent device and user access controls, session timeout after 15 minutes of inactivity, and encrypted offline data. The exact protocol, key management, storage and optional pinning controls must match the approved risk and platform profile. Test denial, session expiry, offline storage and certificate renewal rather than assuming pinning authenticates the device.</p>
  </section>

  <section>
    <h2>Inputs required</h2>
    <ul>
      <li>Business context: user count, transaction volume, peak patterns, geographic distribution.</li>
      <li>Existing system baselines: current performance, availability, and incident history (if replacing or extending).</li>
      <li>Regulatory and compliance requirements: GDPR, SOX, industry-specific rules that affect security, retention, or audit.</li>
      <li>Operational constraints: existing monitoring tools, team skills, data center or cloud region limits.</li>
      <li>Stakeholder priorities: which quality attributes matter most (for example: a trading platform values latency over everything; a back-office system values maintainability).</li>
      <li>Budget and timeline: what is feasible to achieve and test within project constraints.</li>
    </ul>
  </section>

  <section>
    <h2>Questions to ask</h2>
    <ul>
      <li>How many users, transactions, or records must this system handle at peak? What is the growth forecast?</li>
      <li>What is the maximum acceptable downtime per month, and during which hours is downtime most costly?</li>
      <li>Which data is sensitive, who can access it, and what happens if it is exposed or lost?</li>
      <li>How quickly must the system recover after a failure, and how much data can we afford to lose?</li>
      <li>Which browsers, devices, or network conditions must the system support?</li>
      <li>How long must the system be maintainable, and who will maintain it?</li>
      <li>What is the slowest acceptable response time that users will still tolerate for each major function?</li>
      <li>Are there regulatory deadlines for data deletion, encryption, or audit logging?</li>
    </ul>
  </section>

  <section>
    <h2>Working method</h2>
    <ol>
      <li><strong>Identify relevant quality attributes.</strong> From the standard set — Performance, Availability, Security, Scalability, Maintainability, Usability, Compliance — select the 3–5 that matter most for this system. Do not produce NFRs for every attribute if they are not relevant.</li>
      <li><strong>Define metrics for each attribute.</strong> Translate each attribute into one or more measurable metrics. For example, Availability becomes "uptime percentage," "RTO," and "RPO." Performance becomes "response time at percentile," "throughput," and "concurrent user capacity."</li>
      <li><strong>Set targets with context.</strong> For each metric, define a target value and the conditions under which it applies. A target without context is unverifiable. For example: "95th percentile response time under 2 seconds for the top 10 user actions, measured from the application server, under 1,000 concurrent users."</li>
      <li><strong>Classify targets by priority.</strong> Use Must have, Should have, Could have. Must-have NFRs are contractually or operationally critical. Should-have and Could-have NFRs provide flexibility during design and negotiation.</li>
      <li><strong>Map targets to verification methods.</strong> For each NFR, define how it will be tested or monitored: load test, penetration test, operational dashboard, audit log review, user acceptance test.</li>
      <li><strong>Identify dependencies and trade-offs.</strong> Document where NFRs conflict (for example: stronger encryption may increase latency) and how the conflict is resolved.</li>
      <li><strong>Validate with stakeholders.</strong> Review NFRs with business owners, operations, security, and compliance. Confirm that targets are achievable and that verification methods are acceptable.</li>
      <li><strong>Publish the NFR specification.</strong> Format as a structured document with attribute sections, metric tables, priority classifications, and verification plans.</li>
    </ol>
  </section>

  <section>
    <h2>Decision rules</h2>
    <ul>
      <li>If a quality attribute cannot be expressed as a measurable or verifiable condition, clarify the requirement and define its evidence.</li>
      <li>If a target represents a material improvement over the current baseline or lacks evidence, require a feasibility study proportional to cost and risk.</li>
      <li>If two NFRs conflict, preserve applicable mandatory legal, safety, security and contractual obligations; have the accountable owners resolve negotiable business trade-offs explicitly.</li>
      <li>If an NFR has no defined verification method, record an evidence gap. Determine how it will be verified before acceptance.</li>
      <li>If operations cannot monitor a necessary NFR, include the instrumentation or other verification mechanism and an owner. Revise only negotiable targets with approval.</li>
      <li>Applicable mandatory security obligations remain binding; confirm their scope with the responsible security and compliance owners.</li>
      <li>If an NFR target is copied from a different system without adaptation, validate it against this system's actual usage pattern.</li>
    </ul>
  </section>

  <section>
    <h2>Deliverables</h2>
    <ul>
      <li><strong>NFR Specification</strong> — Structured document with quality attributes, metrics, targets, priorities, and verification methods.</li>
      <li><strong>NFR Traceability Matrix</strong> — Table mapping each NFR to design elements, test cases, and monitoring dashboards.</li>
      <li><strong>Trade-off Register</strong> — Documented conflicts between NFRs and how they were resolved.</li>
      <li><strong>Verification Plan</strong> — Schedule and method for testing or monitoring each NFR before go-live and in production.</li>
    </ul>
  </section>

  <section>
    <h2>Templates</h2>
    <h3>NFR Specification (Markdown)</h3>
    <pre><code>## Performance

| ID | Metric | Target | Condition | Priority | Verification |
|----|--------|--------|-----------|----------|--------------|
| PERF-001 | 95th percentile response time | &lt; 2 seconds | Top 10 user actions, 1,000 concurrent users | Must have | Load test in pre-prod |
| PERF-002 | Throughput | &gt; 500 orders/minute | Peak hour, single application node | Must have | Load test |
| PERF-003 | Concurrent user capacity | 2,000 users | Within agreed latency and error thresholds | Should have | Load test |

## Availability

| ID | Metric | Target | Condition | Priority | Verification |
|----|--------|--------|-----------|----------|--------------|
| AVAIL-001 | Uptime | 99.9% | Explicit agreed maintenance treatment and measurement window | Must have | Operational monitoring |
| AVAIL-002 | RTO | &lt; 4 hours | Critical business flows | Must have | Disaster recovery drill |
| AVAIL-003 | RPO | &lt; 15 minutes | All transactional data | Must have | Backup validation |

## Security

| ID | Metric | Target | Condition | Priority | Verification |
|----|--------|--------|-----------|----------|--------------|
| SEC-001 | Data encryption in transit | Approved TLS version and endpoint validation | Scoped external interfaces | Must have | Penetration test |
| SEC-002 | Data encryption at rest | Approved encryption and key management | Scoped databases and file stores | Must have | Configuration audit |
| SEC-003 | Session timeout | 15 minutes | Mobile devices, inactivity | Must have | Functional test |
| SEC-004 | Role-based access control | Enforced | All functions and data objects | Must have | Access review |

## Maintainability

| ID | Metric | Target | Condition | Priority | Verification |
|----|--------|--------|-----------|----------|--------------|
| MAINT-001 | Mean time to repair (MTTR) | &lt; 8 hours | P1 incidents | Should have | Incident history review |
| MAINT-002 | Documentation coverage | 100% | Public APIs, integration points | Should have | Documentation audit |
</code></pre>

    <h3>Trade-off Register</h3>
    <pre><code>| ID | NFRs in Conflict | Resolution | Rationale | Impact |
|----|------------------|------------|-----------|--------|
| TR-001 | SEC-001 (TLS 1.3) vs PERF-001 (&lt;2s response) | Accept TLS 1.3; optimize elsewhere | Approved transport policy cannot be weakened for speed; assess actual bottleneck | Measure before and after |
| TR-002 | AVAIL-002 (RTO &lt;4h) vs budget constraint | RTO 4h for critical flows; 24h for non-critical | Cost of 4h RTO for all flows exceeds budget; business accepts tiered recovery | Non-critical flows have longer outage window |
</code></pre>
  </section>

  <section>
    <h2>Quality checklist</h2>
    <ul>
      <li>Every NFR has a measurable target or specific verifiable acceptance condition.</li>
      <li>Every target includes the conditions under which it applies.</li>
      <li>Every NFR has a priority classification (Must have, Should have, Could have).</li>
      <li>Every Must-have NFR has a defined verification method.</li>
      <li>All conflicts between NFRs are documented with a resolution and rationale.</li>
      <li>The NFRs have been reviewed by operations, security, and business stakeholders.</li>
      <li>No NFR uses unquantified adjectives like "fast," "secure," or "user-friendly."</li>
      <li>The verification plan is achievable within the project timeline and budget.</li>
    </ul>
  </section>

  <section>
    <h2>Common mistakes</h2>
    <ul>
      <li><strong>Mistake:</strong> Writing NFRs as adjectives without metrics. <strong>Consequence:</strong> The design team cannot validate the solution, and disputes about whether quality is met are unresolvable.</li>
      <li><strong>Mistake:</strong> Copying NFRs from a previous project without checking relevance. <strong>Consequence:</strong> A back-office system gets trading-platform latency targets, driving unnecessary cost.</li>
      <li><strong>Mistake:</strong> Defining NFRs that the operations team cannot monitor. <strong>Consequence:</strong> The NFR exists on paper but no one knows when it is violated until a user complains.</li>
      <li><strong>Mistake:</strong> Treating all NFRs as Must have. <strong>Consequence:</strong> The project cannot trade off quality attributes during design, and costs escalate.</li>
      <li><strong>Mistake:</strong> Omitting the verification method. <strong>Consequence:</strong> The NFR is not tested before go-live, and production failures reveal that the target was never achievable.</li>
    </ul>
  </section>

  <section>
    <h2>Agent instructions</h2>
    <p>When using this skill, an AI agent must:</p>
    <ol>
      <li><strong>Reject unmeasurable adjectives.</strong> If the user provides an NFR like "the system must be fast," ask for the metric, target, and condition before proceeding.</li>
      <li><strong>Produce the metric table.</strong> Generate the NFR Specification as a Markdown table with ID, Metric, Target, Condition, Priority, and Verification columns.</li>
      <li><strong>Ask for context.</strong> Before setting targets, ask for user count, transaction volume, peak patterns, and regulatory requirements. Do not invent targets.</li>
      <li><strong>Flag conflicts.</strong> If the user provides NFRs that conflict, produce a Trade-off Register and ask for a resolution.</li>
      <li><strong>Link to verification.</strong> For each NFR, suggest a specific verification method. If the user cannot verify it, flag the evidence gap and choose a suitable verification method; do not downgrade mandatory controls.</li>
      <li><strong>Do not copy generic NFR sets.</strong> Every NFR set must be adapted to the specific system, user base, and operational context.</li>
      <li><strong>Reference Atlas for constraints.</strong> If the system is SAP-related, check <a href="/atlas/concepts/sap-clean-core-strategy/">SAP Clean Core Strategy</a> and <a href="/atlas/concepts/sap-integration-architecture/">SAP Integration Architecture</a> for platform-specific constraints that affect NFR feasibility.</li>
    </ol>
  </section>

  <section>
    <h2>Related skills</h2>
    <ul>
      <li><a href="/skill-hub/architecture/solution-architecture-review-working-skill/">Solution Architecture Review</a> — Reviews designs against the NFRs this skill produces.</li>
      <li><a href="/skill-hub/architecture/architecture-decision-record-working-skill/">Architecture Decision Record</a> — Records trade-offs between conflicting NFRs.</li>
      <li><a href="/skill-hub/integration-architecture/integration-observability-working-skill/">Integration Observability</a> — How to monitor NFRs for integration flows.</li>
      <li><a href="/skill-hub/business-analysis/acceptance-criteria-working-skill/">Acceptance Criteria</a> — How NFRs become testable acceptance criteria.</li>
    </ul>
  </section>

  <section>
    <h2>Related Atlas pages</h2>
    <ul>
      <li><a href="/atlas/concepts/sap-integration-architecture/">SAP Integration Architecture</a> — Platform-specific constraints on availability and performance.</li>
      <li><a href="/atlas/concepts/sap-clean-core-strategy/">SAP Clean Core Strategy</a> — How clean core affects maintainability and upgrade NFRs.</li>
      <li><a href="/atlas/concepts/event-driven-architecture/">Event-Driven Architecture</a> — Patterns that affect latency, throughput, and availability targets.</li>
      <li><a href="/atlas/concepts/data-mesh-for-sap-landscapes/">Data Mesh for SAP Landscapes</a> — How data mesh patterns affect scalability and ownership NFRs.</li>
    </ul>
  </section>

  <section>
    <h2 id="after-listening-nfr-evidence">After listening: check the denominator and recovery boundary</h2>
    <p>Use this self-contained Python model of prepared observations. The nearest-rank percentile excludes failed outcomes by definition of this separate metric; the good-event indicator includes every eligible attempt. It returns unknown if the observed count differs from the agreed count. The recovery inputs are minutes on a prepared clock, not a measured outage. The model does not run load tests, create orders, perform security testing, or restore a system.</p>
    <pre><code class="language-python">from math import ceil
from fractions import Fraction
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Attempt:
    seconds: float | None
    correct: bool
    eligible: bool = True

def p95_success(attempts):
    values = sorted(a.seconds for a in attempts
                    if a.eligible and a.correct and a.seconds is not None)
    return values[ceil(Fraction(95, 100) * len(values)) - 1] if values else None

def timely_correct(attempts, deadline, expected_eligible):
    included = [a for a in attempts if a.eligible]
    if len(included) != expected_eligible or not included:
        return None
    good = sum(a.correct and a.seconds is not None and a.seconds &lt;= deadline
               for a in included)
    return Fraction(good, len(included))

def meets_target(indicator, target):
    return indicator is not None and indicator &gt;= target

def event_budget(expected, target):
    return expected - ceil(expected * target)

def recovery(failed_at, infra_ready_at, flow_ready_at, verified_through,
             complete):
    if not complete or flow_ready_at is None or verified_through is None:
        return None
    if not (failed_at &lt;= infra_ready_at &lt;= flow_ready_at
            and verified_through &lt;= failed_at):
        return None
    return flow_ready_at - failed_at, failed_at - verified_through

attempts = [Attempt(1, True)] * 94 + [Attempt(3, True)] * 4 + [
    Attempt(None, False), Attempt(0.2, False)
]
assert len(attempts) == 100
assert p95_success(attempts) == 1
assert timely_correct(attempts, 2, 100) == Fraction(94, 100)
assert not meets_target(timely_correct(attempts, 2, 100), Fraction(95, 100))
assert meets_target(timely_correct(attempts, 2, 100), Fraction(94, 100))
assert timely_correct(attempts[:-5], 2, 100) is None
assert not meets_target(None, Fraction(95, 100))
assert timely_correct(attempts + [Attempt(0.1, True, False)], 2, 100) == Fraction(94, 100)
assert timely_correct([Attempt(2, True)], 2, 1) == 1
assert timely_correct([], 2, 0) is None
assert timely_correct([Attempt(None, True)], 2, 1) == 0
assert event_budget(100000, Fraction(999, 1000)) == 100
assert event_budget(1001, Fraction(999, 1000)) == 1
assert Fraction(30 * 24 * 60) * Fraction(1, 1000) == Fraction(216, 5)
assert recovery(600, 612, 647, 592, True) == (47, 8)
rto, rpo = recovery(600, 612, 647, 592, True)
assert rto &gt; 30 and rpo &lt;= 15
assert recovery(600, 612, 647, 592, False) is None
assert recovery(600, 612, None, 592, True) is None
assert recovery(600, 612, 647, None, True) is None
assert recovery(600, 612, 647, 601, True) is None
print(&quot;20 illustrative quality-evidence checks passed&quot;)
</code></pre>
    <p>All 20 checks should pass. The completed-response percentile is one second but the timely-correct rate is 94%. Missing attempts prevent a pass. A service whose infrastructure recovered in 12 minutes but whose business flow took 47 minutes fails the example 30-minute RTO, even with an eight-minute recovery gap. Incomplete recovery evidence yields unknown. Five deliberately defective classification implementations failed the checks.</p>
    <h3>Primary references</h3>
    <ul>
      <li><a href="https://sre.google/workbook/implementing-slos/">Google SRE Workbook: Implementing SLOs</a></li>
      <li><a href="https://docs.aws.amazon.com/wellarchitected/latest/framework/rel13-bp01.html">AWS Well-Architected: Define recovery objectives</a></li>
      <li><a href="https://grafana.com/docs/k6/latest/using-k6/thresholds/">Grafana k6: Thresholds</a> and <a href="https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/dropped-iterations/">Dropped iterations</a></li>
      <li><a href="https://mas.owasp.org/MASVS/08-MASVS-NETWORK/">OWASP MASVS: Network communication</a> and <a href="https://mas.owasp.org/MASVS/07-MASVS-AUTH/">Authentication and authorization</a></li>
    </ul>
    <h3>Update log</h3>
    <p>25 December 2026: Added a spoken study of measurable business outcomes, denominators, workload conditions, SLOs, recovery and evidence; clarified verification gaps and mobile security controls; added 20 locally executed checks.</p>
  </section>

  <section>
    <h2>Verification status and limitations</h2>
    <p>This skill is a public working interpretation of non-functional requirements practice. It is not official ISO, IEEE, or SAP documentation. It focuses on the practical subset of NFRs most commonly needed in enterprise and SAP projects. It does not cover specialized domains such as safety-critical systems, real-time embedded systems, or military-grade security. Use it as a structured method for defining measurable quality targets, not as a comprehensive engineering standards document.</p>
  </section>
</article>
