---
layout: default
title: "SAP solution design navigator — choose an implementation approach"
description: "Choose SAP standard, RAP, CAP, integration, workflow or external software by business constraints, ownership, failure risks and practical proof."
permalink: /labs/solution-architecture-bytes/solution-navigator/
author: "Dzmitryi Kharlanau"
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: 2026-12-11
last_reviewed: 2026-12-11
review_method: "Agent editorial review of decision method, synthetic value example and transfer exercises; product fit remains conditional on release and target-system evidence."
search_intent: "How to choose SAP standard RAP CAP BTP integration workflow or external solution architecture"
career_impact: mapped
career_skills: [integration-cleancore, integration-patterns, lead-decision]
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--solution-navigator.json"
semantic_links:
  - type: parent_context
    title: "Solution Architecture Bytes"
    url: "/labs/solution-architecture-bytes/"
  - type: related_topic
    title: "Enterprise architecture tasks"
    url: "/labs/solution-architecture-bytes/tasks/"
  - type: related_topic
    title: "Enterprise solution patterns"
    url: "/labs/solution-architecture-bytes/patterns/"
# ai-discovery-managed:start
primary_topic: "sap-s4hana"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--solution-navigator.json"
entity_mentions:
  - "sap-integration"
semantic_links:
  - type: "same_domain"
    title: "Enterprise architecture market demand — public RFPs and real projects"
    url: "/labs/solution-architecture-bytes/market-demand/"
  - type: "parent_context"
    title: "Solution Architecture Bytes — SAP S/4HANA design studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "same_domain"
    title: "Business Request Radar — enterprise architecture problems and options"
    url: "/labs/solution-architecture-bytes/business-requests/"
  - type: "parent_context"
    title: "SAP and AI learning labs"
    url: "/labs/"
  - type: "same_domain"
    title: "Document management for 65,000 users: architecture and sizing"
    url: "/labs/solution-architecture-bytes/enterprise-document-management/"
  - type: "same_domain"
    title: "From a goods movement to an FI posting"
    url: "/labs/enterprise-context/finance-logistics/"
source_links:
  - title: "SAP Integration Solution Advisory Methodology"
    url: "https://help.sap.com/docs/integration-suite/sap-integration-suite/sap-integration-solution-advisory-methodology"
  - title: "SAP Cloud Application Programming Model"
    url: "https://cap.cloud.sap/docs/"
  - title: "ABAP RESTful Application Programming Model"
    url: "https://help.sap.com/docs/abap-cloud/abap-rap/abap-restful-application-programming-model?source=redirect"
  - title: "Azure Cloud Design Patterns"
    url: "https://learn.microsoft.com/azure/architecture/patterns"
# ai-discovery-managed:end
---
# A solution navigator for enterprise design discussions

A customer describes a slow process, an Excel file that has become critical, or an approval that keeps going to the wrong person. I use this page to turn that request into a short design brief: the outcome, viable alternatives, an owner and the first test. We can do useful architecture work before we have delivered that exact solution, provided we make the limits of our evidence clear.

## Turn the request into a decision

Consider a **synthetic practice request**: “Send our partner only the customer block changes.” The wording already suggests a solution. I would first establish the problem behind it.

1. **Name the outcome.** Does the partner need the current block within five minutes, or every block and unblock in order? Is the cost unwanted partner messages, SAP reads or middleware executions? Write one observable result.
2. **Find the non-negotiable conditions.** Record the edition and release, data scope, security rules, approved platforms and maximum delay. Mark unavailable facts as unknown. “Prefer events” is a preference; “preserve every committed transition” is a requirement.
3. **Assign ownership.** Who owns the block, customer-key mapping, delivery acknowledgement and unresolved exceptions? A customer record in two systems does not imply that both may change it.
4. **Compare a small set of routes.** Check a released source filter first, then reuse the existing integration with state comparison. Consider events or polling if they meet the contract. Do not build a new platform merely to reduce one receiver's traffic.
5. **Try to break the recommendation.** Set, clear and restore a block; delay an event; lose the receiver's response. Check the required business result. An ordinary successful message cannot settle those questions.
6. **Make a conditional recommendation.** State what fits, what remains unproven and what result would change the choice. Give the next test an owner. A known mandatory failure removes an option from this scope unless an accepted workaround closes the gap.

The [selective BP replication case](/labs/solution-architecture-bytes/selective-bp-replication/) develops the data flow, acknowledgement and recovery model. Its proposed design must still be tested against the actual source and receiver contracts.

## Choose the first route to investigate

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Business needs and candidate implementation routes">
<table class="study-table__table">
<thead><tr><th scope="col">Requirement</th><th scope="col">First route</th><th scope="col">Alternative and trade-off</th><th scope="col">First proof</th></tr></thead>
<tbody>
<tr><th scope="row">Change a screen or field</th><td>Standard configuration or supported key-user extension</td><td>Developer extension for missing business logic; more lifecycle work</td><td>Demonstrate roles and released extension points</td></tr>
<tr><th scope="row">New ERP transaction or worklist</th><td>Standard app; evaluate on-stack RAP and Fiori</td><td>Side-by-side app for independent data or lifecycle; remote consistency cost</td><td>Confirm released business object and write contract</td></tr>
<tr><th scope="row">Partner portal</th><td>Existing approved product</td><td>CAP or another backend with an API facade; identity and operating work</td><td>Prove partner isolation and authorized writes</td></tr>
<tr><th scope="row">Work without a network</th><td>Standard mobile capability; assess connectivity improvement</td><td>MDK/Mobile Services or native offline stack; synchronization complexity</td><td>Disconnect, capture, reconnect, revalidate and recover</td></tr>
<tr><th scope="row">Exchange data</th><td>Supported interface and approved integration platform</td><td>Another platform if a gap remains; extra support responsibility</td><td>Show valid mapping, recovery and ownership</td></tr>
<tr><th scope="row">Notify several applications</th><td>Released events plus approved broker</td><td>Polling when delay is acceptable; intermediate states may be lost</td><td>Test duplicate, missing and late messages</td></tr>
<tr><th scope="row">Route approvals</th><td>Standard workflow and responsibility data</td><td>Released agent logic or BPM; duplicated policy and bypass risk</td><td>Test forbidden actions through API and UI</td></tr>
<tr><th scope="row">Process millions of records</th><td>Standard batch and mass processing</td><td>Staging plus bounded workers; locks and recovery become explicit work</td><td>Measure throughput, contention and restart</td></tr>
<tr><th scope="row">Manage external documents</th><td>Existing ECM or supported attachments</td><td>Content service with stable references; retention and access obligations</td><td>Check permissions, broken links and restoration</td></tr>
<tr><th scope="row">Interpret documents or evidence</th><td>Rules and extraction baseline</td><td>AI assistance with validation and review; evaluation and operating cost</td><td>Test representative, missing-evidence and unsafe-input cases</td></tr>
</tbody>
</table>
</div>

These are investigation routes, not confirmed product capabilities for every installation. RAP and CAP are development models; choosing one does not provide a workflow, broker or document repository by itself. Verify edition, release, scope, licensing and supported APIs. SAP's [integration methodology](https://help.sap.com/docs/integration-suite/sap-integration-suite/sap-integration-solution-advisory-methodology), [CAP documentation](https://cap.cloud.sap/docs/) and [RAP documentation](https://help.sap.com/docs/abap-cloud/abap-rap/abap-restful-application-programming-model?source=redirect) are starting points for those checks.

## Five gates before recommending a solution

**Process fit.** Demonstrate the nearest standard process with a negative case. Missing functionality, wrong master data, wrong configuration and poor usability need different fixes.

**Ownership.** Identify the authoritative owner of each object, attribute and state transition. A portal may own a draft while ERP owns the posted order. Include responsibility for correcting exceptions after go-live.

**Consistency and latency.** Distinguish an authoritative answer, an accepted request and a projection that may lag. Current-state polling cannot reconstruct a short-lived state that changed again before the read.

**Contract and access.** Confirm the released API or extension, field semantics, identity boundary and actual authorization. Test the action that must be denied as well as the action that should succeed.

**Operability.** Define retry safety, reconciliation, retention, monitoring, deployment and rollback. Identify who can replay a failed request and how they know whether it already took effect.

A high average score cannot compensate for a failed mandatory gate. An attractive document platform that cannot meet a required residency condition is not eligible for that design. An unknown mandatory capability remains an open decision; it does not count as half a pass. Rank cost, usability and development effort only among options that can meet the required outcome.

## Keep evidence separate from confidence

For each important claim, record both **capability status** and **evidence**. “Documented” says where a claim comes from; it does not mean the feature has been enabled or tested in our system.

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Capability claims and their evidence boundaries">
<table class="study-table__table">
<thead><tr><th scope="col">Record</th><th scope="col">What it allows us to say</th><th scope="col">What still needs checking</th></tr></thead>
<tbody>
<tr><th scope="row">Supported in documentation</th><td>A named source describes the scoped behavior</td><td>Release, configuration, roles and actual data</td></tr>
<tr><th scope="row">Observed in a local experiment</th><td>The published synthetic input produced the recorded output</td><td>SAP contracts, real concurrency and operational behavior</td></tr>
<tr><th scope="row">Partial or workaround</th><td>Only part of the requirement is covered directly</td><td>Whether the extra step meets acceptance criteria at an acceptable cost</td></tr>
<tr><th scope="row">Unknown or conflicting</th><td>The current evidence does not settle the claim</td><td>A named source or test that can change the decision</td></tr>
</tbody>
</table>
</div>

A missing section in one screen does not establish a product-wide limitation. A rejected action in a defined role may still be enough to reject that particular setup for the required task. Keep the tested scope with the conclusion.

## Check whether the improvement is worth building

I would ask for the current workload before estimating an automation. Here is a **synthetic calculation**, not measured customer savings.

Assume 1,000 cases per month, six minutes of manual work per case and a proposed two-minute assisted process. The gross capacity released would be `1,000 × (6 − 2) / 60 = 66.7 hours/month`. Subtract an assumed 12 hours of exception review and eight hours of operation: **46.7 hours/month of possible net capacity**.

If only 60% of cases can use the new process, the same assumptions give `600 × 4 / 60 − 12 − 8 = 20 hours/month`. That difference may change the choice between a small rule-based improvement and a custom application. Released time becomes a financial benefit only if the organization can use it; it is not automatically a salary saving. Implementation, subscriptions, training and transition effort still need separate estimates.

Measure the baseline, eligible share, remaining review time, errors and operating effort during the pilot. If the result does not improve the agreed outcome, revise the scope or stop. Some work is justified by a mandatory control rather than time saved; state that reason explicitly.

## Copy a decision brief

Fill this in before drawing the architecture. One clear sentence per field is enough to expose most missing decisions.

```text
Request and source:
Business outcome, baseline and acceptance threshold:
In-scope objects, organizational levels and exclusions:
System edition/release and mandatory constraints:
Owners: business state / mapping / execution / exceptions:
Options: standard / existing-platform extension / different route:
Evidence for each mandatory capability: source or test; open gaps:
Recommendation and the condition that would reverse it:
Smallest falsifying test: data, action, expected result, owner:
Effort range, recurring costs and assumptions:
Next decision: proceed / revise / stop; evidence required:
```

This brief is a working architecture decision record (ADR). Attach payload examples or test results when they explain a decision. Avoid filling it with product descriptions that apply equally to every option.

## Build one small thing and defend the result

These are proposed practice tasks. The linked cases state which experiments have actually been run. Use synthetic data and keep the first implementation separate from a production integration.

- **[Offline goods receipt](/labs/solution-architecture-bytes/offline-goods-receipt/):** begin with one receipt intent and one retry. Lose the acknowledgement after the simulated posting. The proof goal is one business effect and a recoverable result. Then explain what changes when two devices submit different intents for the same delivery.
- **[Selective BP replication](/labs/solution-architecture-bytes/selective-bp-replication/):** compare latest-state synchronization with every-transition delivery. The proof goal is a trace showing which states the receiver actually sees. Change the requirement to preserve a brief block; decide which design must change.
- **[Invoice approval and identity](/labs/solution-architecture-bytes/approval-routing-and-identity/):** create a small responsibility matrix with a missing owner, delegation and self-approval. The proof goal is a decision table with an explicit exception route. Challenge it with a direct API call that avoids the visible workflow.
- **[Migration reconciliation](/labs/solution-architecture-bytes/migration-reconciliation/):** compare two synthetic extracts with equal row counts but different business content. The proof goal is a reproducible exception report and a decision on whether the scoped comparison can proceed to business review. Then remove the organizational level from a key and explain why the comparison becomes unsafe.

- **[Credit capacity](/labs/solution-architecture-bytes/credit-capacity/):** let two sales channels independently see EUR 30,000 available and each request EUR 20,000. Run the local counterexample. The proof goal is one shared capacity invariant, not merely two successful responses. Then change the policy to permit a documented override.

For a larger follow-up, the [transport demand case](/labs/solution-architecture-bytes/transport-demand-integration/) adds grouping, corrections and an external planning owner. Choose it after you can explain the smaller recovery experiment.

## Change one assumption before defending the design

I find counterexamples more useful than long lists of technologies. A recommendation that works under one condition may become the wrong design under another. Use these short exercises to identify the boundary that changed, not just a different product.

{% capture decision_drills %}
| Starting recommendation | New business condition | What you must reconsider |
|---|---|---|
| Offline receipt capture | The warehouse must update unrestricted stock immediately | Whether an offline request can count as a confirmed posting; identify the safe operational fallback. |
| Selective BP replication | A compliance system needs every intermediate block and unblock | Current-state reconciliation versus ordered, durable transitions; determine what the source can actually publish. |
| Enterprise document platform | External suppliers upload records that internal users must not see by default | Tenant/object isolation, ownership, retention and permission revocation; prove denied access across search and download. |
| Shared credit authority | A second ERP must issue binding confirmations during an outage | Whether a hard shared limit is still achievable; investigate provisional acceptance, allocated local capacity or a proven reservation contract. |
| Migration reconciliation | Source and target values match, but open orders cannot be processed | The acceptance boundary: master-data correctness versus end-to-end business execution. |
{% endcapture %}
<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Architecture counterfactual exercises">
{{ decision_drills | markdownify | replace: '<table>', '<table class="study-table__table">' }}
</div>

For each change, give a 60-second answer with three elements: the original assumption that no longer holds, the smallest viable design adjustment, and the evidence that would justify accepting it. Avoid redesigning the entire landscape when one responsibility or contract can change.

## Explain the recommendation in 30 seconds

**Practice before opening the answer.** A synthetic customer needs the latest block within five minutes, already has a DRF feed, and has not yet proved receiver retry behavior. Recommend a starting point, name the main risk and request one useful test.

<details>
<summary>Compare with a suggested answer</summary>
<p>I would first reuse the existing feed and compare the relevant block value before sending an update. This fits the current-state requirement and avoids adding another transport platform. The main risk is an uncertain result when the receiver applies a change but its response is lost. I would test that failure and confirm a safe retry or reconciliation path before approving the design. If every transition becomes mandatory, we must revisit the source change contract.</p>
</details>

A useful answer connects the business requirement to a choice, a limitation and a next action. For a two-minute version, add ownership, the strongest alternative and what would reverse the recommendation.

## Continue with a real request

- [Market demand and current projects](/labs/solution-architecture-bytes/market-demand/) — public requirements and reported implementations, with evidence limits.
- [Business Request Radar](/labs/solution-architecture-bytes/business-requests/) — sourced problems and competing approaches.
- [Task catalog](/labs/solution-architecture-bytes/tasks/) — find a similar recurring requirement.
- [Pattern catalog](/labs/solution-architecture-bytes/patterns/) — inspect the reusable mechanism, benefits and disadvantages.
- [SAP development architecture](/labs/enterprise-context/development/) and [enterprise integration patterns](/labs/enterprise-context/integrations/) — follow the relevant technical boundary.

The selection method and exercises are independent design guidance. The [Azure architecture pattern catalog](https://learn.microsoft.com/azure/architecture/patterns) provides additional pattern definitions; it does not establish the fit of a candidate in an uninspected landscape.
