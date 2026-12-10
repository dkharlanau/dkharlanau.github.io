---
layout: default
content_updated_at: 2026-12-10
title: "SAP Incident Lab — Synthetic Cases for Diagnosis Practice"
description: "A small, transparent dataset of synthetic SAP support incidents for practising diagnosis, evidence collection, ownership, recovery decisions, and verification."
permalink: /datasets/incident-lab/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-08-16
last_modified_at: 2026-08-16
tags:
  - SAP
  - AMS
  - diagnostics
  - incident-management
  - dataset
structured_data:
  type: Dataset
  name: "SAP Incident Lab"
  description: "Synthetic SAP support incidents designed for diagnosis and decision practice. The cases contain no production or customer data."
  distribution:
    - "@type": DataDownload
      encodingFormat: application/json
      contentUrl: https://dkharlanau.github.io/datasets/incident-lab/cases.json
    - "@type": DataDownload
      encodingFormat: application/schema+json
      contentUrl: https://dkharlanau.github.io/datasets/incident-lab/cases.schema.json
---

# SAP Incident Lab

Use this dataset to practise evidence collection and review decisions. Incident Lab is a small practice dataset for SAP support and operations work. It is designed around a simple question: **what evidence would you need before making a technical or business decision?**

The cases are synthetic. They do not contain production data, customer names, system identifiers, tickets, or copied project material. This makes the dataset safe to inspect and useful for repeatable exercises.

## What is inside

- [Cases in JSON](/datasets/incident-lab/cases.json) — incident situations with symptoms, context, evidence and decision points.
- [JSON Schema](/datasets/incident-lab/cases.schema.json) — the contract used to validate the dataset structure.

The cases can be used to practise five things: separating symptoms from causes, asking for evidence, finding the correct owner, choosing a safe recovery path, and defining how the result will be verified.

## Usage

A useful incident review should not start with a transaction code. Start with business impact and observable facts. Then move through the chain:

**Impact → Evidence → Ownership → Hypothesis → Safe action → Verification → Prevention**

The dataset supports this flow without pretending that a short case can reproduce a real SAP landscape. The point is decision quality, not theatre.

## Try a case

Start with the case that matches the problem you want to practise. The cases are synthetic and do not prescribe a production action.

- <span id="idoc-status-51"></span>[An inbound IDoc has status 51](/atlas/diagnostics/sap-idoc-status-diagnostics/) — separate the status from the application error.
- <span id="qrfc-queue"></span>[A qRFC queue is blocked](/atlas/diagnostics/sap-qrfc-trfc-diagnostics/) — identify the first failed unit and preserve ordering.
- <span id="bp-replication"></span>[A Business Partner change has not reached the target](/atlas/diagnostics/sap-business-partner-replication-diagnostics/) — trace activation, transport and target validation.
- <span id="purchase-order-output"></span>[A purchase order output is missing](/atlas/diagnostics/sap-purchase-order-creation-diagnostics/) — start with the purchase order and collect output-specific evidence.

The [browser exercise](/agent-tools/incident-lab/) lets you write a response and compare it with the case notes. The exercise is a review candidate and requires human judgment.

## Help improve a case

Try a case with a colleague and compare the evidence you would request and the decisions you would defer. If a case skips a plausible explanation, links to the wrong source, or suggests an unsafe shortcut, [send a correction or source](/research/collaborate/#corrections). Please keep customer information and production identifiers out of the example.

## Update policy

The dataset is updated only when a case, field, or validation rule changes. Each update should keep the JSON Schema and examples aligned, and the page review date records when the public contract was checked.

## Trust boundary

**What this dataset can show:** a consistent diagnostic method, explicit assumptions, structured evidence and repeatable reasoning exercises.

**What it cannot show:** production experience, customer outcomes, benchmark results, or proof that one recovery action is correct for every SAP system. Real incidents depend on configuration, releases, integrations, data and operational constraints.

For the wider operating model, see [AMS Next Gen](/notes/ams/). For technical investigation patterns, use [Atlas Diagnostics](/atlas/diagnostics/). For business process and integration context, continue to [Enterprise Context Lab](/labs/enterprise-context/).

{% include resource-measurement.html %}
