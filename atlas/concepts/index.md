---
author: "Dzmitryi Kharlanau"
layout: default
content_model: landing_page
title: "Atlas Concepts — Business and SAP Concepts"
description: "Curated business and SAP concept explanations, decision frameworks, and operating models for operational analysis and support work."
permalink: /atlas/concepts/
last_modified_at: 2026-11-22
status: reviewed
verified: true
tags:
  - sap-ams
  - business-process
  - concepts
related:
  - /atlas/concepts/order-to-cash/
  - /atlas/concepts/sap-atp-is-not-inventory/
  - /atlas/maps/order-to-cash-map/
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li aria-current="page">Concepts</li>
  </ol>
</nav>

<section class="section atlas-hero">
  <p class="eyebrow">Atlas Concepts</p>
  <h1>Concepts explained from the business problem outward.</h1>
  <p class="lead">This section holds reviewed concept pages for SAP-heavy operations. Each page focuses on what the concept means, why it matters, what usually breaks, and how to reason about it without pretending every SAP landscape behaves the same way.</p>
</section>

<section class="section" aria-labelledby="data-architecture-review-heading">
  <header class="section-heading">
    <p class="eyebrow">In editorial review</p>
    <h2 id="data-architecture-review-heading">Data architecture: a decision-led field guide</h2>
    <p>Original practical synthesis of data warehouse, lakehouse, fabric and mesh choices, with SAP examples and a working skill. Review candidate; not yet a verified Atlas article.</p>
  </header>
  <p><a href="/atlas/concepts/data-architecture-field-guide/">Open the Data Architecture Field Guide</a> · <a href="/skill-hub/architecture/data-architecture-selection-working-skill/">Practice the selection skill</a></p>
</section>

{% include atlas/reviewed-directory.html prefix="/atlas/concepts/" title="Reviewed SAP concepts and decision frameworks" description="Browse the currently reviewed process explanations and decision frameworks. Review status belongs to each linked page." %}

<section class="section">
  <header class="section-heading">
    <p class="eyebrow">Data engineering · working guide</p>
    <h2>Choose a data format for the work it needs to do.</h2>
    <p>CSV, JSON, Parquet, ORC, Avro and more — with SAP examples, S3 and dbt boundaries, plus a runnable local lab. This guide is pending editorial review.</p>
  </header>
  <div class="atlas-card-grid">
    <a class="atlas-card" href="/atlas/concepts/data-file-formats/">
      <h2>Data File Formats: What to Use, When and Why</h2>
      <p>A practical decision table covering exchange, streaming, analytics, lake tables, data quality and schema controls.</p>
      <span class="link-arrow">Open field guide</span>
    </a>
  </div>
</section>

<section class="section">
  <header class="section-heading">
    <p class="eyebrow">Pilot Concepts</p>
    <h2>Reviewed pages and new decision frameworks</h2>
  </header>
  <div class="atlas-card-grid">
    <a class="atlas-card" href="/atlas/concepts/sap-atp-is-not-inventory/">
      <h2>SAP ATP Is Not Inventory</h2>
      <p>Why available-to-promise is customer commitment logic, not a warehouse stock report.</p>
      <span class="link-arrow">Read concept</span>
    </a>
    <a class="atlas-card" href="/atlas/concepts/order-to-cash/">
      <h2>Order to Cash</h2>
      <p>The end-to-end process that connects demand capture, fulfillment, billing, and payment.</p>
      <span class="link-arrow">Read concept</span>
    </a>
    <a class="atlas-card" href="/atlas/concepts/sap-stock-exists-not-promisable/">
      <h2>SAP Stock Exists but Is Not Promisable</h2>
      <p>Why visible stock can still fail commitment, allocation, channel, or date logic.</p>
      <span class="link-arrow">Read concept</span>
    </a>
    <a class="atlas-card" href="/atlas/concepts/store-receiving-sap-retail/">
      <h2>Store Receiving in SAP Retail</h2>
      <p>The handoff from logistics delivery to sellable inventory and store operations.</p>
      <span class="link-arrow">Read concept</span>
    </a>
    <a class="atlas-card" href="/atlas/concepts/sap-clean-core-strategy/">
      <h2>SAP Clean Core Strategy</h2>
      <p>Keep the core standard, extend at the edges, and know where the line is.</p>
      <span class="link-arrow">Read concept</span>
    </a>
    <a class="atlas-card" href="/atlas/concepts/consulting-principles-for-sap/">
      <h2>Consulting Principles for SAP Programmes</h2>
      <p>Five principles for running SAP engagements with traceable decisions and observable outcomes.</p>
      <span class="link-arrow">Read concept</span>
    </a>
    <a class="atlas-card" href="/atlas/concepts/sap-ams-cost-reduction-framework/">
      <h2>SAP AMS Cost Reduction Framework</h2>
      <p>Separate real operating cost reduction from lower ticket counts and hidden support work.</p>
      <span class="link-arrow">Read framework</span>
    </a>
    <a class="atlas-card" href="/atlas/concepts/sap-extension-retain-rebuild-retire-framework/">
      <h2>SAP Extension Retain, Rebuild, or Retire Framework</h2>
      <p>Decide which custom logic still earns its place and which parts of the extension portfolio should go.</p>
      <span class="link-arrow">Read framework</span>
    </a>
    <a class="atlas-card" href="/atlas/concepts/enterprise-ai-around-sap-decision-framework/">
      <h2>Enterprise AI Around SAP Decision Framework</h2>
      <p>Place AI where it reduces effort, and keep deterministic control where certainty matters.</p>
      <span class="link-arrow">Read framework</span>
    </a>
    <a class="atlas-card" href="/atlas/concepts/sap-transformation-recovery-framework/">
      <h2>SAP Transformation Recovery Framework</h2>
      <p>Recover programmes that are adding transition complexity faster than they reduce operating friction.</p>
      <span class="link-arrow">Read framework</span>
    </a>
  </div>
</section>

<section class="section">
  <header class="section-heading">
    <p class="eyebrow">Learning guide — under review</p>
    <h2>From stored files to trustworthy analytics</h2>
  </header>
  <p><a href="/atlas/concepts/s3-dbt-analytics-explained/">Amazon S3 and dbt: from raw files to a number you can defend</a> explains storage, SQL compute, transformation, and test responsibilities with a synthetic order example.</p>
  <p>Continue with the <a href="/skill-hub/dama-dmbok/s3-dbt-analytics-working-skill/">S3 + dbt analytics exercise</a> to practise grain, reconciliation, and decision-making. Both new pages are review candidates, not yet verified Atlas content.</p>
</section>

<section class="section">
  <header class="section-heading">
    <p class="eyebrow">Related</p>
    <h2>Related Atlas pages</h2>
  </header>
  <ul>
    <li><a href="/atlas/concepts/order-to-cash/">Order to Cash</a></li>
    <li><a href="/atlas/concepts/sap-atp-is-not-inventory/">SAP ATP Is Not Inventory</a></li>
    <li><a href="/atlas/concepts/sap-ams-cost-reduction-framework/">SAP AMS Cost Reduction Framework</a></li>
    <li><a href="/atlas/concepts/enterprise-ai-around-sap-decision-framework/">Enterprise AI Around SAP Decision Framework</a></li>
    <li><a href="/atlas/maps/order-to-cash-map/">Order to Cash Map</a></li>
  </ul>
</section>

{% include atlas/author-block.html %}
{% include atlas/disclaimer.html %}
