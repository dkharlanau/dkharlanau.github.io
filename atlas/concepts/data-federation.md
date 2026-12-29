---
layout: default
title: "Data Federation in SAP Datasphere"
description: "Compare federated remote access and replication in SAP Datasphere, including pushdown, freshness, security and workload trade-offs."
tags:
  - concept
  - sap-s4hana
  - sap-datasphere
  - ai-operations
  - integration
  - data-architecture
permalink: /atlas/concepts/data-federation/
parent: Concepts
atlas_section: concepts
level: 2
status: reviewed
verified: true
review_method: agent_source_review
last_reviewed: 2026-12-13
last_modified_at: 2026-12-29
content_updated_at: 2026-12-29
study_example:
  comparison: true
  anchor: federation-and-replication-solve-different-constraints
  name: "Federation and replication solve different constraints"
  description: "A local replica can keep a report in SAP Datasphere available during a source outage. At 09:00, data current through 08:40 meets a 30-minute freshness limit and fails a 5-minute limit. Check the last included source change before using the report."
  citation: "https://help.sap.com/docs/SAP_DATASPHERE/be5967d099974c69b77f4549425ca4c0/4dd95d7bff1f48b399c8b55dbdd34b9e.html"
search_intent: "When should SAP Datasphere use federated remote access instead of replication?"
author: Dzmitryi Kharlanau
robots: index,follow
sitemap: true
related:
  - /atlas/maps/data-mesh-architecture-map/
  - /atlas/concepts/data-mesh-for-sap-landscapes/
  - /atlas/concepts/data-product/
  - /atlas/concepts/semantic-layer/
  - /atlas/sap/sap-datasphere/
  - /atlas/sap/sap-analytics-cloud/
  - /atlas/sap/sap-s4hana/
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li> <li><a href="/atlas/">Knowledge Atlas</a></li> <li><a href="/atlas/concepts/">Concepts</a></li> <li aria-current="page">Data Federation</li></ol></nav>

# Data Federation

> **Scope**: Remote data access and federation decisions in SAP analytics landscapes.

Data federation lets a query use data held in another system without first creating a separate persisted copy in the analytical platform. The source remains where the data lives; the federating layer provides a virtual access path to it.

That sounds simple, but one distinction matters immediately: **federation is not the same thing as real-time replication**. A federated access path queries the remote source, subject to the platform's execution and caching behavior. Real-time replication copies source changes into a local replica where the source and connector support it. Both can provide fresh data, but neither label alone proves a specific freshness or consistency guarantee.

## A remote table can be federated or replicated

SAP Datasphere makes this distinction visible through remote tables. When a supported remote table is deployed with remote data access, its data is read from the source through a virtual table and is not stored locally in Datasphere. SAP documents this as the default behavior for remote tables.

For supported connections, the same remote table can instead use replicated access. Datasphere can create a snapshot copy, refresh it on a schedule, or maintain a real-time replica where the source and connector support change data capture. Once that happens, queries read the replica table rather than the remote source.

This is why the object name alone is not enough. A “remote table” may currently be federated or replicated. The useful question is: **where will this query actually read the data from?**

## Federation moves query cost to runtime

Federation can avoid a separate replication pipeline and reduce duplicated storage. It makes the analytical result more directly dependent on the source and the connection at query time; caching or other persisted layers can change the exact path and freshness.

Performance therefore depends on more than the analytical model. Network latency, source workload, adapter behavior, filters, joins, and query pushdown all matter. When the source and adapter can execute filters or aggregations remotely, less data needs to cross the connection. When pushdown is weak, a seemingly simple analytical request can move much more data than expected.

SAP's current Datasphere guidance reflects this difference. For SAP HANA sources, SAP recommends Smart Data Access for remote access because it can provide stronger query pushdown, while replication-oriented scenarios use other acquisition mechanisms where local copies are the goal. The architectural point is broader than one adapter: federation works best when the remote source can serve the analytical workload efficiently.

## Federation and replication solve different constraints

At 09:00 the report opens, but the source is offline. Planning accepts data up to 30 minutes old. Dispatch needs an update within the last 5 minutes. Can both teams use the same copy?

<figure class="study-evidence" aria-labelledby="outage-clock">
  <figcaption id="outage-clock">Example with a local SAP Datasphere replica and no other live dependencies. All times are local on the same day.</figcaption>
  <dl class="study-evidence__stages">
    <div><dt>Replica current through</dt> <dd><strong>08:40</strong></dd></div>
    <div><dt>Source goes offline</dt> <dd><strong>08:50</strong></dd></div>
    <div><dt>Report requested</dt> <dd><strong>09:00</strong></dd></div>
    <div><dt>Age of data</dt> <dd><strong><data value="20">20</data> min</strong></dd></div>
  </dl>
</figure>

<p data-study-compare="limit" data-question="Which team needs the report?">The outage began ten minutes ago, but the copy was already ten minutes behind. Measure from the last source change included in the replica. Starting the clock at the outage would hide half the delay.</p>

<details class="study-answer" data-case="Planning" data-limit="30">
  <summary>Planning · 30 minutes</summary>
  <div class="study-answer__body"><p>The replica meets that limit by ten minutes. Show the 08:40 cutoff to the team. An uncached federated read still needs the source to answer.</p></div>
</details>
<details class="study-answer" data-case="Dispatch" data-limit="5">
  <summary>Dispatch · 5 minutes</summary>
  <div class="study-answer__body"><p>The same replica is 15 minutes too old. Opening the dashboard proves availability only. Hold the decision until a current read or a verified refresh meets the limit.</p></div>
</details>

A local replica can keep a report in SAP Datasphere available during a source outage. At 09:00, data current through 08:40 meets a 30-minute freshness limit and fails a 5-minute limit. Check the last included source change before using the report.

Check the replication state in [Monitoring Remote Tables](https://help.sap.com/docs/SAP_DATASPHERE/be5967d099974c69b77f4549425ca4c0/4dd95d7bff1f48b399c8b55dbdd34b9e.html). Reconcile the last included source change with the report cutoff. A refresh completion time alone may tell you very little about missing changes.

There is no reliable rule such as “federate small data, replicate big data.” Volume matters, but workload shape matters more.

<div class="table-scroll study-table study-table--stacked" tabindex="0" role="region" aria-label="Federation and replication by requirement">
  <table class="study-table__table" role="table">
    <thead role="rowgroup">
      <tr role="row">
        <th role="columnheader" scope="col">Requirement</th>
        <th role="columnheader" scope="col">Federation usually fits better when…</th>
        <th role="columnheader" scope="col">Replication usually fits better when…</th>
      </tr>
    </thead>
    <tbody role="rowgroup">
      <tr role="row">
        <th role="rowheader" scope="row">Freshness</th>
        <td role="cell" data-label="Federation">access to source state is needed and the source can serve it within the required latency</td>
        <td role="cell" data-label="Replication">a local copy must stay close to the source through supported scheduled or real-time updates</td>
      </tr>
      <tr role="row">
        <th role="rowheader" scope="row">Workload</th>
        <td role="cell" data-label="Federation">queries are selective and the source can execute them efficiently</td>
        <td role="cell" data-label="Replication">consumers repeatedly scan, join, or transform large datasets</td>
      </tr>
      <tr role="row">
        <th role="rowheader" scope="row">Availability</th>
        <td role="cell" data-label="Federation">the source and network can be available at query time</td>
        <td role="cell" data-label="Replication">analytics should continue from a local copy when the source is unavailable</td>
      </tr>
      <tr role="row">
        <th role="rowheader" scope="row">Data movement</th>
        <td role="cell" data-label="Federation">avoiding another persisted copy is important</td>
        <td role="cell" data-label="Replication">local processing, history, or transformation justifies the copy</td>
      </tr>
      <tr role="row">
        <th role="rowheader" scope="row">Change capture</th>
        <td role="cell" data-label="Federation">no local replica is required</td>
        <td role="cell" data-label="Replication">change data capture is available and a continuously updated replica is useful</td>
      </tr>
    </tbody>
  </table>
</div>

The decision can also change over time. A remote table can start as federated access during exploration, then move to replication when repeated workloads begin to stress the source. The consumer-facing model does not necessarily have to change just because the physical access pattern changes.

Before choosing, test representative queries with the source owner: measure latency and remote workload at expected concurrency, inspect which filters and joins are pushed down, and compare the results with a suitably refreshed replica. Record the permitted staleness, source maintenance window and recovery owner. If either approach misses its requirement, a hybrid or a different model may be needed; a single successful query is not a capacity test.

## “Live” can hide more than one remote hop

Consider an SAP S/4HANA data source exposed to SAP Datasphere through a supported connection. Datasphere imports a source object as a remote table, a model is built on top of it, and SAP Analytics Cloud consumes that model through a live connection.

If the remote table remains federated, a user action in Analytics Cloud can ultimately cause Datasphere to query the S/4HANA-side source. If the remote table is switched to replicated access, the same analytical model may read the local replica instead. The word “live” at the consumption layer therefore does not tell us where every underlying dataset is physically read.

This also explains why capability restrictions must be checked at each boundary. For example, SAP's current documentation for live connections from SAP Analytics Cloud to SAP Datasphere lists planning and smart features as unsupported for that connection type. That is a consumption-layer limitation, not a general property of data federation itself.

## Virtual access does not create business semantics

Federation answers **how data is accessed**, not **what the data means**. A remote table can expose source fields without giving consumers a stable definition of revenue, open quantity, customer hierarchy, currency conversion, or fiscal period.

That semantic work still belongs in the appropriate source or modeling layer. In SAP Datasphere, views and analytic models can add reusable business structure on top of remote or replicated data. This separation is useful because the physical access strategy can change while the analytical contract remains stable.

The same caution applies to security. A federated path does not automatically mean that source-system business authorizations are reproduced unchanged in every consuming layer. Datasphere permissions, connection credentials, source privileges, and the identity model of the specific connector all remain part of the design.

## The support boundary follows the data path

Federation makes the runtime path part of analytics operations. A slow or failed query may originate in the consuming model, Datasphere query plan, remote-table configuration, connection or agent, network path, source authorization, or source workload. The most useful diagnosis follows that chain instead of treating the dashboard as the system where the problem must live.

That is also the main operational difference from replication. With federation, source availability and source performance are felt at query time. With replication, the analytical query is less dependent on the source at that moment, but the replication process introduces its own freshness, monitoring, and recovery responsibilities.

## Source references

- SAP Help Portal — [Monitoring Remote Tables](https://help.sap.com/docs/SAP_DATASPHERE/be5967d099974c69b77f4549425ca4c0/4dd95d7bff1f48b399c8b55dbdd34b9e.html).
- SAP Help Portal — [Acquiring Data](https://help.sap.com/docs/SAP_DATASPHERE/d4f3c5a0bb074d09ae9b42b2b9bd7a08/023bae1b232c426e98a06b969ae1a047.html).
- SAP BTP Guidance Framework — [Data Virtualization](https://help.sap.com/docs/sap-btp-guidance-framework/integration-architecture-guide/data-virtualization).
- SAP Help Portal — [Importing Entities with Semantics from SAP S/4HANA](https://help.sap.com/docs/SAP_DATASPHERE/c8a54ee704e94e15926551293243fd1d/845fedbd28574aa8b84239df848936f6.html).
- SAP Help Portal — [Live Data Connections to SAP Datasphere](https://help.sap.com/docs/SAP_ANALYTICS_CLOUD/00f68c2e08b941f081002fd3691d86a7/ad4281e2875949f0b4d45d1072ff4c38.html).

## Verification limitations

Connection types, adapter capabilities, replication modes, query pushdown, identity handling, and SAP Analytics Cloud live-connection features vary by source and release. Verify the exact connection and product documentation before using this page as an implementation design.

## Related Atlas pages

- [Change Data Capture](/atlas/concepts/cdc-change-data-capture/) — initial and delta-load consistency.
- [SAP Master Data Replication Patterns](/atlas/data-quality/sap-master-data-replication-patterns/) — compare distribution choices.
- [Data Mesh for SAP Landscapes](/atlas/concepts/data-mesh-for-sap-landscapes/).
- [Semantic Layer](/atlas/concepts/semantic-layer/) — define reusable analytical meaning.
