---
layout: default
title: "20 enterprise solution architecture patterns for SAP projects"
description: "Choose reusable architecture patterns by problem, implementation steps, benefits, drawbacks and failure tests in SAP-connected enterprise solutions."
permalink: /labs/solution-architecture-bytes/patterns/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-11
last_reviewed: 2026-12-11
review_method: "Agent editorial review of design heuristics against SAP extensibility, ISA-M, Azure and AWS pattern references; implementation examples are synthetic."
search_intent: "SAP enterprise architecture solution patterns when to use and avoid implementation trade-offs"
career_impact: mapped
career_skills: [integration-patterns, integration-recovery, lead-decision]
tags: [solution-architecture, sap-s4hana, integration-patterns, clean-core, reliability]
hide_global_cta: true
structured_data:
  type: TechArticle
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--patterns.json"
semantic_links:
  - type: parent_context
    title: "Solution Architecture Bytes"
    url: "/labs/solution-architecture-bytes/"
  - type: related_topic
    title: "Enterprise architecture tasks"
    url: "/labs/solution-architecture-bytes/tasks/"
  - type: related_topic
    title: "SAP enterprise integration patterns"
    url: "/labs/enterprise-context/integrations/"
# ai-discovery-managed:start
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--patterns.json"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — SAP S/4HANA design studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "same_domain"
    title: "SAP and enterprise architecture: practical task catalog"
    url: "/labs/solution-architecture-bytes/tasks/"
  - type: "integrates_with"
    title: "Transport demand integration: SAP S/4HANA and external TMS"
    url: "/labs/solution-architecture-bytes/transport-demand-integration/"
  - type: "parent_context"
    title: "SAP and AI learning labs"
    url: "/labs/"
  - type: "same_domain"
    title: "SAP Development Architecture — RAP, CAP, ABAP Cloud and Clean Core"
    url: "/labs/enterprise-context/development/"
  - type: "same_domain"
    title: "From a goods movement to an FI posting"
    url: "/labs/enterprise-context/finance-logistics/"
source_links:
  - title: "SAP S/4HANA Cloud Extensibility Options"
    url: "https://help.sap.com/docs/SAP_S4HANA_CLOUD/0f69f8fb28ac4bf48d2b57b9637e81fa/533228e1e854433ab16d013f161ca509.html"
  - title: "SAP Integration Solution Advisory Methodology"
    url: "https://help.sap.com/docs/integration-suite/sap-integration-suite/sap-integration-solution-advisory-methodology"
  - title: "SAP Integration Suite Capabilities"
    url: "https://help.sap.com/docs/integration-suite/sap-integration-suite/capabilities?locale=en-US"
  - title: "Azure Cloud Design Patterns"
    url: "https://learn.microsoft.com/azure/architecture/patterns"
  - title: "Queue-Based Load Leveling Pattern"
    url: "https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling"
  - title: "AWS Cloud Design Patterns"
    url: "https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/introduction.html"
  - title: "Transactional Outbox Pattern"
    url: "https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html"
# ai-discovery-managed:end
---
# 20 architecture patterns worth having at hand

A pattern is a reusable response to a recurring problem. A product is one way to implement it. This distinction matters: CAP is not a solution to unreliable delivery by itself, and an event broker does not tell us which system owns an order.

I use the following pattern vocabulary to prepare design discussions. Some entries are established architecture patterns; others are practical decision heuristics that I have grouped around enterprise work. The IDs are local to this catalog, not SAP identifiers or official pattern names.

Start with the [business task catalog](/labs/solution-architecture-bytes/tasks/) when the customer describes a requirement. This page focuses on system-level decisions, not ABAP class design; for programming-level patterns, see the [SAP Development Pattern Library](/atlas/sap/development-patterns/).

## Choosing before implementing

| Question | Why it changes the architecture |
|---|---|
| Can the standard process meet the requirement? | Avoid custom logic and duplicate data ownership unless there is a demonstrated gap. |
| Who owns the business transaction? | Decide whether to extend the system of record or build a separate application. |
| Does the user need an immediate final answer? | Synchronous API, asynchronous command, and cached read model have different semantics. |
| What happens when a system or connection fails? | Identify durable work, ambiguous outcomes, conflicts and recovery ownership. |
| What data and identity cross a boundary? | Choose authorization, connectivity, data minimization and audit before implementation. |
| What changes independently over time? | Assess versioning, coupling, upgrade effort, operational costs and support. |

Reject any option that fails a mandatory constraint before scoring cost or convenience. For remaining options compare functional fit, lifecycle stability, reliability, security, delivery complexity, recurring cost and available team skills. Use evidence rather than a numerical score with false precision. Change a decision when its assumptions change.

SAP's published extensibility model distinguishes key-user, developer and side-by-side approaches. ISA-M starts with technology-independent integration requirements and then maps them to suitable technologies. These are useful foundations, not reasons to force a specific SAP service into every design.

## Pattern catalog

<h3 id="p01">P01 — Standard-first fit</h3>

**Use when:** A request can be met by existing process configuration, apps or supported product capabilities.

**How to implement:** Run a fit-to-standard workshop; test the actual role, process and exception; document only the gaps.

**Benefit:** Lower custom lifecycle cost and fewer duplicated rules.

**Cost or limitation:** A standard option may still be unsuitable for a genuine offline, scale or regulatory constraint. Do not call a demo a fit proof.

**SAP-connected example:** A standard warehouse app handles receipt, but does it cover the required device and disconnected operation?

<h3 id="p02">P02 — Offline-first capture</h3>

**Use when:** Work must continue without a connection and delayed business confirmation is acceptable.

**How to implement:** Persist intent and reference data locally; scope downloads; synchronize on reconnect; reauthorize and revalidate; reconcile unknown outcomes.

**Benefit:** Resilience at the edge and responsive user experience.

**Cost or limitation:** Conflicts, device loss, stale data and security are real costs; cannot promise a globally committed transaction while disconnected.

**SAP-connected example:** MDK + Mobile Services + compatible OData, or a native client with a custom sync protocol.

<h3 id="p03">P03 — On-stack extension</h3>

**Use when:** A small change belongs close to an ERP-owned transaction or user experience.

**How to implement:** Try key-user extension first; for deeper logic assess released ABAP Cloud extension points and RAP; verify release and transport scope.

**Benefit:** Close to existing business rules and data; fewer remote round trips.

**Cost or limitation:** Tighter lifecycle coupling; released extension points may not cover requirements; not a substitute for an independent cross-system application.

**SAP-connected example:** Add an authorized field or validation to a standard process rather than duplicate the process in CAP.

<h3 id="p04">P04 — Side-by-side application</h3>

**Use when:** An application has an independent lifecycle, audience, data or cross-system orchestration.

**How to implement:** Choose CAP, ABAP environment or a suitable non-SAP runtime; model app-owned state; integrate via released contracts; deploy and operate separately.

**Benefit:** Independent release cycle and flexible UX or service composition.

**Cost or limitation:** More runtime, identities, network failures, consistency and support responsibilities.

**SAP-connected example:** A supplier portal that combines ERP purchase orders with documents owned by the portal.

<h3 id="p05">P05 — Publish/subscribe</h3>

**Use when:** Several independent consumers need to learn about a business change.

**How to implement:** Choose a supported event source; define event identity and schema; use topics/subscriptions; set retention, replay, ordering scope and consumer checkpoints.

**Benefit:** Producer does not need to know each consumer; consumers evolve independently.

**Cost or limitation:** Event delivery is not proof of final business state; consumers may lag, miss or receive duplicates; unsuitable for a synchronous decision.

**SAP-connected example:** Delivery updates consumed by a portal, warehouse analytics and a notification service; SAP Event Mesh or an existing approved broker.

<h3 id="p06">P06 — Read model and bounded cache</h3>

**Use when:** A query spans systems or the read load is too high for a transactional service.

**How to implement:** Define source, freshness, version and refresh mechanism; expose read-only projections; reconcile periodically; label stale data and fall back when necessary.

**Benefit:** Fast reads without stressing the transaction owner.

**Cost or limitation:** Stale or incomplete projections; extra storage and authorization enforcement; not suitable as authoritative ATP or pricing when freshness is critical.

**SAP-connected example:** Customer-facing order tracking with a last-updated timestamp. A credit dashboard can be equally fresh without being authorized to accept a new commitment. A projection should never acquire authority merely because its latency is low.

<h3 id="p07">P07 — Idempotent intake and reconciliation</h3>

**Use when:** A message or command can arrive twice or its outcome can be uncertain.

**How to implement:** Persist scoped request ID and immutable payload; protect unique intake; return prior result; use verified remote correlation or stop and reconcile ambiguous writes.

**Benefit:** Safe repeat delivery and traceable outcomes.

**Cost or limitation:** A local unique key does not make a remote ERP transaction atomic. Correlation must be proven.

**SAP-connected example:** Prevent two goods receipts or invoices for the same externally submitted business intent.

<h3 id="p08">P08 — Queue and bounded workers</h3>

**Use when:** Arrival rate is variable or processing must survive downstream downtime.

**How to implement:** Persist work; cap worker concurrency and downstream call rate; classify failures; monitor backlog age; reconcile and replay only eligible items.

**Benefit:** Smooth load and isolate short outages; allow asynchronous work.

**Cost or limitation:** Queue growth delays completion; concurrency can amplify SAP locks; poison messages and ordering need explicit handling.

**SAP-connected example:** Bulk material change requests, measured against the ERP lock and throughput limits.

<h3 id="p09">P09 — Optimistic concurrency and conflict review</h3>

**Use when:** Several people or applications can change the same object.

**How to implement:** Check supported version/ETag semantics; reject stale updates or route for review; never use blind last-write-wins for critical quantities.

**Benefit:** Avoid silently overwriting changes without long-lived locks.

**Cost or limitation:** Conflict resolution needs a business owner; version checks do not deduplicate creates.

**SAP-connected example:** Two operators update the same inventory-count task after reconnect.

A harder case occurs when two different documents compete for one resource. An ETag on each sales order cannot protect a shared credit limit. The version check or coordinated decision must cover the shared resource itself. See [the credit capacity experiment](/labs/solution-architecture-bytes/credit-capacity/).

<h3 id="p10">P10 — API facade and semantic adapter</h3>

**Use when:** External clients need stable contracts or two systems use different models.

**How to implement:** Define a narrow domain contract; translate identifiers, units and errors; use released APIs; validate fields and authorization; version contracts.

**Benefit:** Limits exposure and isolates mapping changes.

**Cost or limitation:** Adds another service, latency and contract ownership; avoid a pass-through facade without a concrete need.

**SAP-connected example:** Translate external order and partner identifiers to ERP semantics without leaking ERP internals.

<h3 id="p11">P11 — Synchronous request/reply</h3>

**Use when:** A business user needs an authoritative answer before the next action.

**How to implement:** Call a released API with explicit timeout and error semantics; propagate identity or use approved service authorization; classify ambiguous writes.

**Benefit:** Immediate feedback and simpler flow for short operations.

**Cost or limitation:** Remote availability becomes part of the user journey; timeout does not establish rollback.

**SAP-connected example:** Request a current order price before accepting an order. Distinguish a read, a simulation, an accepted request and a committed business action. A synchronous response is not automatically a durable business decision; the documented contract must say what was committed.

<h3 id="p12">P12 — Stage, validate, execute</h3>

**Use when:** Incoming files or messages need validation, correction or controlled mass processing.

**How to implement:** Store raw input and normalized records separately; run validation without posting; create approved batches; track row outcomes and reconcile.

**Benefit:** Errors become visible before writes; repeatable, auditable work.

**Cost or limitation:** Staged data can become stale and sensitive; storage, cleanup and approvals add overhead.

**SAP-connected example:** Check migrated BP records before execution and reconcile inserts/updates with target records.

<h3 id="p13">P13 — Human-in-the-loop workflow</h3>

**Use when:** A business judgment, policy exception or sensitive change needs accountable approval.

**How to implement:** Identify request, approver and executor; model transitions and deadlines; preserve evidence; revalidate current conditions before execution.

**Benefit:** Accountability and controlled exception handling.

**Cost or limitation:** Approval bottlenecks, stale decisions and segregation-of-duties risk; avoid approval for every trivial action.

**SAP-connected example:** A supervisor reviews an uncertain goods receipt or a discount above the permitted threshold.

<h3 id="p14">P14 — Authoritative data ownership</h3>

**Use when:** Multiple systems share master data or business attributes.

**How to implement:** Assign owner per object/attribute; define identity, mapping, allowed writers, change propagation and reconciliation.

**Benefit:** Less ambiguity over updates and conflict resolution.

**Cost or limitation:** Governance requires business agreement; a central hub does not automatically fix data quality.

**SAP-connected example:** MDG owns governed BP attributes while a consuming ERP owns explicitly local settings.

<h3 id="p15">P15 — Resilient integration operations</h3>

**Use when:** Interfaces must survive transient failures and be supportable.

**How to implement:** Define timeout, retry policy, backoff, safe replay, dead-letter handling, correlation and incident ownership; expose metrics and runbook.

**Benefit:** Faster recovery and fewer silent failures.

**Cost or limitation:** Retries can duplicate business writes or overload a failing system; error queues need active ownership.

**SAP-connected example:** Supplier ASN with an invalid material is reviewed, not retried indefinitely.

<h3 id="p16">P16 — Strangler and staged migration</h3>

**Use when:** An existing integration or application cannot be replaced in one release.

**How to implement:** Put a routing boundary in front of the old system; move scoped functions gradually; compare outcomes; document rollback and retirement.

**Benefit:** Reduces migration blast radius and allows incremental learning.

**Cost or limitation:** Dual-run complexity and unclear ownership; do not let temporary adapters become permanent without review.

**SAP-connected example:** Move one partner EDI flow at a time to a new integration platform.

<h3 id="p17">P17 — Reconciliation and evidence gate</h3>

**Use when:** Technical success is insufficient to prove business completeness or safe cutover.

**How to implement:** Define expected counts, keys, quantities or amounts; compare source and authoritative target; classify discrepancies; sign off or stop.

**Benefit:** Detects silent loss and incorrect outcomes; enables controlled recovery.

**Cost or limitation:** Reconciliation is not automatic correction; define tolerances and ownership.

**SAP-connected example:** Verify each accepted receipt against material documents, stock and PO history.

**Try it:** [Migration reconciliation and the equal-count trap](/labs/solution-architecture-bytes/migration-reconciliation/) reuses the existing Reconciliation as Code runtime. Compare correct and incorrect synthetic extracts, then see why a different declared cutoff blocks an otherwise passing comparison. A scoped data check remains separate from business acceptance.

<h3 id="p18">P18 — Identity and business authorization</h3>

**Use when:** Users or service accounts cross application and tenant boundaries.

**How to implement:** Federate enterprise identity; validate token audience/issuer; scope roles and object access server-side; protect secrets; audit and revoke access.

**Benefit:** Controlled access and attributable operations.

**Cost or limitation:** SSO alone grants no business authorization; technical accounts can bypass user scope if poorly designed.

**SAP-connected example:** A supplier portal limits PO access to the authenticated supplier, independently of UI filtering.

<h3 id="p19">P19 — Edge capture and evidence storage</h3>

**Use when:** Devices or external systems capture physical observations or attachments.

**How to implement:** Use supported device interfaces; assign event IDs; buffer locally; validate integrity and units; retain only approved evidence; link to ERP records.

**Benefit:** Decouples noisy physical input from business transactions.

**Cost or limitation:** Sensor output, scan or photo is not business truth; device lifecycle, data protection and retention require ownership.

**SAP-connected example:** Barcode, signature or scale observation becomes a validated receipt or inspection input.

<h3 id="p20">P20 — Deterministic core with AI assistance</h3>

**Use when:** Unstructured input or investigation needs interpretation but business writes require predictable rules.

**How to implement:** Compare rules and extraction baseline with AI; constrain output schema; retrieve authorized evidence; validate business rules; use review and measure errors.

**Benefit:** AI may reduce manual interpretation and investigation work.

**Cost or limitation:** Hallucinations, privacy, latency and cost; never treat confidence as authorization or transaction proof.

**SAP-connected example:** Extract a customer order from a PDF, then validate item, quantity, price and duplicates before approval.

## Worked comparison: one requirement, different patterns

The customer says: “We need to update two million materials.”

| Option | Advantage | Disadvantage | When to consider |
|---|---|---|---|
| Existing approved mass maintenance | Reuses available business validation and established operation | Object/field coverage and performance may not meet the need | First, if actual scope and volume fit |
| Staged approved API with a bounded worker pool | Explicit restart, validation and per-record outcomes | Requires custom execution state, rate control and reconciliation | When standard fit fails and a supported write contract exists |
| External file or data pipeline | Efficient preparation and mapping | A data pipeline does not grant permission to write ERP tables or replace business validation | Use for staging; write only via the approved mechanism |

The second option combines P08, P12 and P17. Start by testing a representative batch. Measure successful business changes, lock failures, elapsed time, queue growth and recovery behavior; tune concurrency within the backend's proven capacity. Do not extrapolate a small batch's peak rate to a two-million-record production load without measuring contention and bottlenecks.

A different requirement changes the choice: if only 500 records change once a month and standard maintenance covers the field, a separate queue service may be unnecessary.

## Minimal architecture decision record

Use this short format in a design meeting:

- Requirement and non-negotiable constraints.
- Authoritative owner, API/extension evidence and supported deployment scope.
- Viable options, benefits and failure boundaries.
- Proposed decision and the reason it fits.
- Smallest test that could disprove the decision.
- Remaining unknowns, effort range and operating owner.

An example skill is **architecture pattern selection**: given a new task, name the relevant patterns, defend why a simpler option does not meet the requirement, and specify how to prove that the selected design works. This skill grows from solving tasks; memorizing pattern names is not enough.

## Sources

- [SAP S/4HANA Cloud: extensibility options](https://help.sap.com/docs/SAP_S4HANA_CLOUD/0f69f8fb28ac4bf48d2b57b9637e81fa/533228e1e854433ab16d013f161ca509.html)
- [SAP Integration Solution Advisory Methodology](https://help.sap.com/docs/integration-suite/sap-integration-suite/sap-integration-solution-advisory-methodology)
- [SAP Integration Suite capabilities](https://help.sap.com/docs/integration-suite/sap-integration-suite/capabilities?locale=en-US)
- [Microsoft Azure: cloud design patterns](https://learn.microsoft.com/azure/architecture/patterns)
- [Microsoft Azure: queue-based load leveling](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling)
- [AWS: cloud design patterns](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/introduction.html)
- [AWS: transactional outbox pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

References checked on 2026-12-11. The application of each pattern to the SAP examples is a proposed design, not proof of API availability or a deployed solution. Verify the target edition, product scope and contract before building.

[Return to the task catalog](/labs/solution-architecture-bytes/tasks/) or [open the worked offline goods receipt case](/labs/solution-architecture-bytes/offline-goods-receipt/).
