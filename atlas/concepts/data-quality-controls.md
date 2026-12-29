---
layout: default
title: 'Data Quality Controls: Prevent, Detect and Correct'
description: Design preventive, detective and corrective data quality controls, assign
  an owner and measure whether exceptions are resolved.
tags:
- concept
- sap-master-data
- sap-s4hana
- sap-datasphere
- data-quality
- ai-operations
- automation
permalink: /atlas/concepts/data-quality-controls/
parent: Concepts
robots: index,follow
sitemap: true
verified: true
last_reviewed: '2026-12-10'
related:
- /atlas/data-quality/sap-master-data-quality/
- /atlas/data-quality/master-data-governance-failure-modes/
- /atlas/diagnostics/sap-cvi-synchronization-diagnostics/
status: reviewed
last_modified_at: 2026-12-29
content_updated_at: 2026-12-29
search_intent: How do preventive, detective and corrective data quality controls work
  in SAP?
atlas_section: concepts
domain: Data quality
subdomain: Master data governance
concept_type: control guide
sap_area: MDG / master data
business_process: Master data governance
level: 2
review_method: agent_source_review
expert_context:
  enabled: false
source_links:
- title: MDG Data Quality Management
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/03f3f2e3d99a47b39fc106e52304e665.html
- title: Configure Validation
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/8141ae36176c4eb8a0289122de31891e.html
- title: MDG Duplicate Check
  url: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/4d523f354bf74b049cfd5f59aa56aac4.html
- title: Procure-to-pay and three-step verification
  url: https://learning.sap.com/courses/explaining-payables-invoice-processing/exploring-the-procure-to-pay-process_d7a4061e-3d6a-44ff-bab5-e548bc258dfc
study_example:
  comparison: true
  anchor: supplier-denominator
  name: Can three supplier exceptions mean a worse rate?
  description: Three failed supplier records give a 3% exception rate across 100 records and 10% across a subset of 30. Only
    the first run can be compared directly with the earlier 8% if it repeats the same data quality rule on the same 100 suppliers.
  citation: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/03f3f2e3d99a47b39fc106e52304e665.html
  reference: Working with MDG, Data Quality Management
  prompt: Which population did the rerun cover?
  mode: measure
  maximum: 10
  unit: percent failing
  cases:
  - label: All 100
    value: 3
    finding: Five fewer records fail across the original population.
    summary: Did the correction fix five suppliers?
    detail: Compare the two lists of supplier IDs. Six old failures might have cleared while one new failure appeared. A net
      drop of five cannot identify the records that changed.
  - label: Subset of 30
    value: 10
    finding: Three divided by 30 gives one failure in ten.
    summary: Has quality deteriorated?
    detail: The subset may contain the highest-risk suppliers. Rerun the original rule across all 100 or calculate the earlier
      rate for exactly these 30 before drawing a trend.
  related_example: /atlas/concepts/data-lineage/#margin-lineage
  related_label: Trace a changed input to the reports that use it
---

# Data quality controls: prevent, detect and correct


A data quality control is not simply a mandatory field. It is any control that helps keep data fit for a defined business use. Some controls stop bad data before it is saved, some detect problems after the fact, and some support correction once a problem is known.

That distinction matters in SAP because data quality problems appear at different layers. A missing tax classification may block an order. A duplicate business partner may not fail immediately but can fragment reporting and credit exposure. A stale analytical extract may be technically valid and still be unsuitable for a daily decision.

## Start with the business use, not the dimension list

Terms such as completeness, validity, consistency, timeliness, uniqueness, and accuracy are useful, but they are not controls by themselves. The useful question is: **what must be true for this data to support the process safely?**

For a business partner, that might mean required address fields, valid tax information, and a review of potential duplicates using the configured matching process. For an analytical data product, the concern may be freshness, reconciliation to a source total, and stable semantics. The same field can therefore have different quality expectations in different processes.

We usually separate controls into three layers:

1. **Preventive controls** reject or constrain data before it enters the productive process.
2. **Detective controls** measure existing data and surface exceptions, duplicates, or rule violations.
3. **Corrective controls** route bad data to an owner or governed process for repair.

A strong design uses all three where the business risk justifies them. Trying to prevent every possible error at entry time often creates unusable forms and brittle rules; detecting everything downstream leaves operations cleaning up avoidable problems.

## Where SAP MDG fits

SAP Master Data Governance provides several mechanisms that belong to different parts of this control model. In MDG processes, validation can check whether a record meets defined quality requirements before it is accepted. For a cloud-ready MDG validation step, SAP illustrates a rule requiring address fields before saving; the actual rule depends on the process and configuration.

MDG also supports duplicate checking for master data. For example, when a new business partner is created, configured matching logic can compare entered attributes with existing records and warn about potential duplicates. A match score is a signal for review, not proof that two records represent the same entity; the behavior depends on the configured search and thresholds.

For ongoing quality management, SAP MDG Data Quality Management supports validation rules, derivation scenarios, data quality KPIs, evaluation results, and trend monitoring for supported master-data domains. This is important because a rule that protects one change request does not tell us whether thousands of existing records are already inconsistent.

## Operational controls are related, but not the same thing

S/4HANA process configuration can also protect data and transactions: required fields, incompletion checks, status controls, tolerances, and business validations all reduce the chance that unusable information moves forward. These controls are valuable, but we should not label every process check as “data quality governance.”

A three-way match, for example, is primarily a transactional control over purchasing and invoice processing. It may reveal a data problem, but its main purpose is not to maintain master-data quality. Keeping that distinction clear makes ownership easier: master-data governance, application configuration, and process control are related disciplines, not interchangeable labels.

## A practical control chain

Suppose supplier bank data is business-critical. A sensible control chain might look like this:

- validate required structure when the record is created or changed;
- apply approval for sensitive changes;
- run duplicate or consistency checks where they are meaningful;
- monitor existing records for rule violations;
- route exceptions to an accountable data owner;
- measure whether the exception population is actually shrinking.

The last step is often missed. A monitoring rule can be a detective control, but a count alone does not establish that anyone will investigate or correct the exceptions. Assign a threshold, owner and response.

## A small measurement example

Suppose the scope is 100 suppliers in one purchasing organisation. Eight fail a required-data rule, giving a baseline of 8%. Keep the supplier IDs, rule version and run date. After correcting the records, the team reports just three failures. Before calling that an improvement, ask which records the team checked.

{% include study-comparison.html %}

## What we would check when quality drops

When a quality KPI worsens, the first question is not “which tool failed?” We check whether the business rule changed, whether a new source or migration introduced data, whether a validation stopped running, whether users found a workaround, and whether the metric itself still represents the intended business rule. Good quality management treats the rule, the process, and the measurement as one system.

## Related guides

- [SAP master data quality diagnostics](/atlas/data-quality/sap-master-data-quality/) — trace data defects to their business effects.
- [Master data governance failure modes](/atlas/data-quality/master-data-governance-failure-modes/) — investigate ownership and governance gaps.
- [CVI synchronization diagnostics](/atlas/diagnostics/sap-cvi-synchronization-diagnostics/) — distinguish a local synchronization problem from missing business data.

## Source references

- SAP Help Portal — [Working with MDG, Data Quality Management](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/03f3f2e3d99a47b39fc106e52304e665.html)
- SAP Help Portal — [Configure Validation](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/8141ae36176c4eb8a0289122de31891e.html)
- SAP Help Portal — [Duplicate Check](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/6d52de87aa0d4fb6a90924720a5b0549/4d523f354bf74b049cfd5f59aa56aac4.html)

- SAP Learning — [Procure-to-pay and three-step verification](https://learning.sap.com/courses/explaining-payables-invoice-processing/exploring-the-procure-to-pay-process_d7a4061e-3d6a-44ff-bab5-e548bc258dfc)

## Verification limitations

Exact validation, matching, and monitoring options depend on the master-data domain, deployment model, and enabled SAP components. An AI agent reviewed the claims against the linked sources on 10 December 2026. The measurement example is hypothetical; no live SAP system or actual quality improvement was tested. The same rule engine or quality metric should not be assumed for every data object.

{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
