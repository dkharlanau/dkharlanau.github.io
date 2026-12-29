---
layout: default
title: "Change Data Capture (CDC)"
description: "Understand CDC in SAP: initial and delta loads, CDS extraction, SLT, Datasphere replication flows, and consistency checks."
tags:
  - concept
  - sap-wm
  - sap-s4hana
  - sap-datasphere
  - ai-operations
  - integration
  - data-architecture
permalink: /atlas/concepts/cdc-change-data-capture/
parent: Concepts
atlas_section: concepts
level: 2
status: reviewed
verified: true
review_method: agent_source_review
last_reviewed: 2026-12-13
last_modified_at: 2026-12-29
author: Dzmitryi Kharlanau
search_intent: "How does SAP CDC keep an initial load and subsequent changes consistent?"
robots: index,follow
sitemap: true
source_links:
  - title: "Loading and Replicating Data from ABAP CDS Views"
    url: https://help.sap.com/docs/SAP_LANDSCAPE_TRANSFORMATION_REPLICATION_SERVER_FOR_SAP_S4HANA/6c1517d53535498181a2c12d31d1b54a/369eff37c3144f5b894d84d8dc7ff645.html
  - title: "Configure the Run Settings of a Replication Flow"
    url: https://help.sap.com/docs/SAP_DATASPHERE/c8a54ee704e94e15926551293243fd1d/3f5ba0c5ae3944c1b7279bb989a2a5b5.html
  - title: "SAP S/4HANA and Other ABAP Sources for Replication Flows"
    url: https://help.sap.com/docs/SAP_DATASPHERE/c8a54ee704e94e15926551293243fd1d/3f70579c92434f4f88471bba2bd70893.html
related:
  - /atlas/maps/data-mesh-architecture-map/
  - /atlas/concepts/data-mesh-for-sap-landscapes/
  - /atlas/concepts/data-product/
  - /atlas/concepts/sap-data-product/
  - /atlas/concepts/data-federation/
  - /atlas/sap/business-events/
  - /atlas/sap/sap-s4hana/
  - /atlas/sap/sap-datasphere/
study_example:
  comparison: true
  anchor: delta-handoff
  name: How can a green delta load miss a change?
  description: A change data capture (CDC) example starts with a snapshot at position 100. A balance of 40 becomes 55 at position
    101 while the copy runs. If the first delta starts at 102, the replica still shows 40. The job can process every change
    it received and still miss the one that mattered.
  citation: https://help.sap.com/docs/data-intelligence-cloud/sap-data-intelligence-abap-integration-guide/55b2a17f987744cba62903e97dd99aae.html
  reference: Loading and Replicating Data from ABAP CDS Views in SAP S/4HANA
  prompt: Where does the delta reader start?
  mode: trace
  stages: Copy|Change|Replica
  cases:
  - label: Start at 101
    at: 2
    finding: The replica reaches 55 when it applies change 101.
    summary: How do I prove the copy caught up?
    detail: Compare the same account at a common cutoff. Keep both the snapshot boundary and the first applied change so you
      can explain how the value arrived.
  - label: Start at 102
    at: 1
    finding: Change 101 falls into the gap.
    summary: Why will a successful rerun still show 40?
    detail: Reading from 102 again skips the same update. Check how the connector defines its starting position before planning
      a repair. The positions here are illustrative.
  related_example: /atlas/concepts/data-lineage/#margin-lineage
  related_label: Trace the stale balance back from a report
---

# Change Data Capture (CDC)

> **Scope:** Initial loads and delta capture in selected SAP extraction and replication paths.

{% include atlas/trust-block.html %}

Change Data Capture is a way to keep a target copy of data current by moving the changes that happened after a known point, rather than reading the whole source again. In practice, the useful model is not simply “real-time replication.” It is a chain: establish a consistent starting state, capture inserts, updates, and deletes, move them in the right sequence, and apply them to the target without losing or duplicating changes.

That distinction matters in SAP landscapes because several technologies can participate in that chain. ABAP CDS extraction, SAP Landscape Transformation Replication Server (SLT), SAP Datasphere replication flows, and other data-provisioning mechanisms do not all capture changes in the same way. “CDC” describes the change-capture pattern; it does not name one universal SAP product or protocol.

## The initial load and the delta belong to one consistency problem

A CDC process normally starts with an initial load. That gives the target its baseline. After that point, delta processing applies only records that changed. The difficult part is the boundary between the two: changes can continue in the source while the initial copy is being built, so the capture mechanism must make sure those changes are not lost during the handover.

The target also needs enough information to reproduce the source state. An insert must create a record, an update must identify the record that changed, and a delete must remove or invalidate the corresponding target record. Keys, change order, delete handling, and restart behavior therefore matter as much as replication speed. A pipeline that is only “fast” can still be wrong if it misses deletes or resumes from the wrong position.

{% include study-comparison.html %}

## Separate change capture, delivery and business events

CDC records or exposes changes, which can reduce the amount of data read after an initial load. The mechanism can use database triggers, a source-specific change log, an extraction framework, or another delta implementation. Polling describes how often a consumer checks; it can be used to retrieve captured changes. A periodic full-table read and a periodic read of a change stream are different designs.

A [business event](/atlas/sap/business-events/) solves a different problem. It tells a consumer that a meaningful business change happened. CDC is usually concerned with data-state changes needed for replication. A table-level change saying that one row was updated does not automatically tell a consumer why the business object changed or which business action should follow. Event-driven integration and CDC can complement each other, but they should not be treated as synonyms.

## SAP has several CDC paths

In an SAP S/4HANA landscape, the right mechanism depends on the source object and the consumer.

**ABAP CDS extraction** can expose delta-capable views. SAP documents a trigger-based CDC mechanism for CDS extraction in which changes to the underlying tables are recorded. For simple projection-style views, the mapping between the CDS view and the underlying table keys can be derived automatically. More complex views, especially those with joins, can require explicit mapping through the `Analytics.dataExtraction.delta.changeDataCapture.mapping` annotation. This is why “it is a CDS view” is not enough to conclude that the view is suitable for CDC.

**SAP SLT Replication Server** works closer to the table layer. In real-time replication mode, SAP describes SLT as trigger-based: database triggers record table changes for later transfer to the target. The same product can also run replication on a schedule. This is a useful reminder that the capture mechanism and the delivery frequency are separate design choices.

**SAP Datasphere replication flows** move data between supported sources and targets. SAP documents Initial Only, Initial and Delta, and Delta Only load types; the supported operations depend on the connector and target. Do not assume that every delta path transfers deletions. Check the exact source, target and load type, then test deletion handling and recovery against the intended consumer state.

## The CDS model determines what can be captured safely

CDS-based CDC is often misunderstood as a switch that can be added to any view. The mapping has to let the framework relate changes in the underlying tables back to the extracted CDS records. SAP's current ABAP documentation distinguishes automatic mapping for simple cases from explicit mapping for more complex joins.

This has an architectural consequence: an analytical view designed for rich consumption is not automatically a good extraction contract. A wide view with joins, calculated semantics, and many associations may be convenient for a report but difficult or unsupported for delta capture. Sometimes a simpler extraction view is the better boundary, with semantic enrichment applied later in the data platform.

The same caution applies to keys. “CDC requires a primary key” is too broad as a universal rule. SAP documents selected replication-flow scenarios for source objects without a declared primary key: for example, CDS views with Initial Only into a Datasphere file space, and an ODP Initial and Delta case into a standard space with manually configured unique, non-null target key columns. Other source and target combinations have different restrictions. Check whether the selected path can identify and apply changes unambiguously.

## Freshness is a run setting, not the definition of CDC

CDC is often sold internally as “real time,” but practical freshness depends on capture delay, replication frequency, backlog, network time, and target processing. In SAP Datasphere's documented **On Delta Interval** setting, the default frequency is 60 minutes and can be changed; zero requests immediate replication of source changes. This interval setting applies only to that delta-run mode. It is not an end-to-end latency guarantee.

That does not make zero the correct default. SAP warns that delta frequency can materially affect system load, and Datasphere billing for replication-flow jobs is tied to job duration. A five-minute business freshness requirement and a nightly analytical requirement should not receive the same replication design merely because both can use CDC.

## A practical S/4HANA-to-Datasphere example

In this hypothetical example, a team needs sales-order item data in SAP Datasphere with frequent updates. A suitable extraction-enabled CDS view provides the source contract. The replication flow first performs the initial load. When quantities or dates later change in S/4HANA, the source delta mechanism records those changes and the replication flow consumes and applies them to the target according to its run settings.

If the target falls behind, the useful question is not simply “Is CDC running?” We need to locate the boundary that stopped moving: did the source record the change, is the delta-capable object still valid, is the replication flow active, is there a backlog between capture and consumption, and did the target apply the record successfully? That sequence turns an abstract “stale data” incident into a concrete consistency problem.

The same example also shows why CDC should not replace business semantics. A replicated change to an item quantity is data evidence. If another application needs to react to a business event such as an order being created or released, a business-event contract may be the clearer integration boundary.

For the broader cutover decision, use the [data migration validation guide](/skill-hub/problem-solving-operations/data-migration-validation-working-skill/) to reconcile identities, exceptions and business use across the intended population.

## Source references

- SAP Help Portal — [Analytics Annotations](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/44ec04bc8de24103b400d261fde99462/c2dd92fb83784c4a87e16e66abeeacbd.html), including `Analytics.dataExtraction` and trigger-based CDC annotations for ABAP CDS.
- SAP Help Portal — [Loading and Replicating Data from ABAP CDS Views in SAP S/4HANA](https://help.sap.com/docs/data-intelligence-cloud/sap-data-intelligence-abap-integration-guide/55b2a17f987744cba62903e97dd99aae.html), including automatic and explicit CDC mapping.
- SAP Help Portal — [Loading and Replicating Data from ABAP CDS Views with SLT](https://help.sap.com/docs/SAP_LANDSCAPE_TRANSFORMATION_REPLICATION_SERVER_FOR_SAP_S4HANA/6c1517d53535498181a2c12d31d1b54a/369eff37c3144f5b894d84d8dc7ff645.html), including trigger-based extraction and key mapping.
- SAP Help Portal — [Creating a Configuration](https://help.sap.com/docs/SAP_LANDSCAPE_TRANSFORMATION_REPLICATION_SERVER_FOR_SAP_S4HANA/6c1517d53535498181a2c12d31d1b54a/84f36f563126c31ee10000000a441470.html), describing SLT real-time trigger-based replication and scheduled alternatives.
- SAP Help Portal — [Configure the Run Settings of a Replication Flow](https://help.sap.com/docs/SAP_DATASPHERE/c8a54ee704e94e15926551293243fd1d/3f5ba0c5ae3944c1b7279bb989a2a5b5.html), covering Initial Only, Initial and Delta, Delta Only, and delta-load frequency.
- SAP Help Portal — [SAP S/4HANA and Other ABAP Sources for Replication Flows](https://help.sap.com/docs/SAP_DATASPHERE/c8a54ee704e94e15926551293243fd1d/3f70579c92434f4f88471bba2bd70893.html), including source-object and key restrictions for replication flows.

## Verification limitations

CDC capabilities vary by SAP product, release, source object, connector, and target. A supported delta mechanism in one extraction path does not imply support in another. Before implementation, verify the current source-object requirements, supported load type, restart behavior, and operational limits for the exact landscape.

## Related Atlas pages

- [Data Federation](/atlas/concepts/data-federation/)
- [Data Mesh for SAP Landscapes](/atlas/concepts/data-mesh-for-sap-landscapes/)
- [Data Product](/atlas/concepts/data-product/)
- [SAP Data Product](/atlas/concepts/sap-data-product/)
- [Business Events](/atlas/sap/business-events/)
- [SAP Datasphere](/atlas/sap/sap-datasphere/)
- [SAP S/4HANA](/atlas/sap/sap-s4hana/)
