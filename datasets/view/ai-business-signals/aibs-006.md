---
layout: default
title: "C-Suites Are Trusting AI in Live Decision-Making"
description: "Review an SAP-sponsored survey of executives about trust in AI and distinguish stated preferences from actual decision authority."
permalink: /datasets/view/ai-business-signals/aibs-006/
sitemap: true
last_modified_at: 2026-04-13T08:37:04+00:00
dataset_detail_page: true
---

<div class="dataset-hero">
  <p class="eyebrow">Dataset entry</p>
  <h1 class="dataset-hero__title">C-Suites Are Trusting AI in Live Decision-Making</h1>
  <div class="dataset-hero__meta">
    <span class="pill pill--dataset">ai-business-signals</span>
    <span class="pill pill--type">ai_business_signal</span>
    <span class="pill">aibs-006</span>
    <span class="pill">executives</span> <span class="pill">decision-making</span> <span class="pill">sap</span> <span class="pill">governance</span> <span class="pill">trust</span>
  </div>
  <div class="dataset-actions">
    <a class="button" href="/datasets/ai-business-signals/aibs-006.json">Open JSON</a>
    <a class="button button--secondary" href="/datasets/ai-business-signals/">Back to list</a>
  </div>
</div>

<div class="neub-card dataset-entry-lead"><strong>Purpose</strong> · <span data-record-field="intent">Document how AI is entering executive decision loops in large enterprises.</span><p><strong>Try it</strong> · For example, ask who approves a recommendation. Reported trust in a survey is not a delegation of authority.</p></div>

<div class="dataset-grid dataset-grid--wide">
  <div class="neub-card">
    <h2>License &amp; citation</h2>
    <p>Creator: <strong>Dzmitryi Kharlanau</strong> (SAP Lead).</p>
    <p>Canonical: <a href="https://dkharlanau.github.io/datasets/view/ai-business-signals/aibs-006/">https://dkharlanau.github.io/datasets/view/ai-business-signals/aibs-006/</a></p>
    <p>License: <a href="https://creativecommons.org/licenses/by-nc/4.0/" target="_blank" rel="noopener noreferrer">CC BY-NC 4.0</a> (non-commercial only, attribution with source link required).</p>
    <p>Collection: <a href="/datasets/">Dataset Bytes catalog</a></p>
    <p>Repository: <a href="https://github.com/dkharlanau/dkharlanau-datasets" target="_blank" rel="noopener noreferrer">https://github.com/dkharlanau/dkharlanau-datasets</a></p>
    <p>Suggested citation: Dzmitryi Kharlanau. “C-Suites Are Trusting AI in Live Decision-Making” (dataset bytes). CC BY-NC 4.0. https://dkharlanau.github.io/datasets/view/ai-business-signals/aibs-006/</p>
    <p>Details: <a href="/legal/datasets/">/legal/datasets/</a></p>
    <p><a class="link-arrow" href="https://www.linkedin.com/in/dkharlanau" target="_blank" rel="noopener noreferrer">LinkedIn</a></p>
  </div>
</div>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Dataset",
  "name": "C-Suites Are Trusting AI in Live Decision-Making",
  "description": "Review an SAP-sponsored survey of executives about trust in AI and distinguish stated preferences from actual decision authority.",
  "url": "https://dkharlanau.github.io/datasets/view/ai-business-signals/aibs-006/",
  "isAccessibleForFree": true,
  "license": "https://creativecommons.org/licenses/by-nc/4.0/",
  "citation": "Dzmitryi Kharlanau. “C-Suites Are Trusting AI in Live Decision-Making” (dataset bytes). CC BY-NC 4.0. https://dkharlanau.github.io/datasets/view/ai-business-signals/aibs-006/",
  "@id": "https://dkharlanau.github.io/datasets/view/ai-business-signals/aibs-006/",
  "identifier": "https://dkharlanau.github.io/datasets/view/ai-business-signals/aibs-006/",
  "isPartOf": {
    "@id": "https://dkharlanau.github.io/datasets/"
  },
  "creator": {
    "@type": "Person",
    "@id": "https://dkharlanau.github.io/#dkharlanau",
    "name": "Dzmitryi Kharlanau",
    "url": "https://dkharlanau.github.io/"
  },
  "distribution": [
    {
      "@type": "DataDownload",
      "encodingFormat": "application/json",
      "contentUrl": "https://dkharlanau.github.io/datasets/ai-business-signals/aibs-006.json"
    }
  ],
  "keywords": [
    "executives",
    "decision-making",
    "sap",
    "governance",
    "trust"
  ]
}
</script>

<div class="dataset-json">
<details open>
<summary>JSON (copy / reuse)</summary>

<pre><code class="language-json">{
  "id": "aibs-006",
  "title": "C-Suites Are Trusting AI in Live Decision-Making",
  "type": "ai_business_signal",
  "theme": "executive-adoption",
  "intent": "Document how AI is entering executive decision loops in large enterprises.",
  "published_on": "2025-03-12",
  "coverage_period": "Survey fielded December 9-20, 2024",
  "source": {
    "organization": "SAP",
    "title": "New Research Finds That Nearly Half of Executives Trust AI Over Themselves",
    "url": "https://news.sap.com/2025/03/new-research-executive-trust-ai/",
    "publisher_type": "primary",
    "methodology": "Wakefield Research survey sponsored by SAP; 300 U.S. C-level executives at companies with at least $1 billion in annual revenue."
  },
  "fact": {
    "primary_stat": "44% of executives said they would override a decision they had already planned to make based on AI insights.",
    "supporting_stats": [
      "38% said they would trust AI to make business decisions on their behalf.",
      "48% said they use generative AI daily and 15% said they use it multiple times per day.",
      "55% said they work at firms where AI-driven insights have replaced or frequently bypass traditional decision-making."
    ]
  },
  "business_relevance": [
    "Executive demand for AI-assisted decision-making is already here.",
    "Governance and explainability requirements rise sharply when AI moves from drafting to actual decision influence."
  ],
  "dzmitryi_commentary": "This matters because top-down demand will hit operations before controls are mature. In SAP and enterprise support contexts, that means decision support needs traceability: source grounding, policy boundaries, and visibility into when AI is advisory versus when it can trigger action.",
  "focus_fit": [
    "ai-strategy",
    "governance",
    "decision-support",
    "responsible-ai"
  ],
  "tags": [
    "executives",
    "decision-making",
    "sap",
    "governance",
    "trust"
  ],
  "meta": {
    "schema": "dkharlanau.dataset.byte",
    "schema_version": "1.1",
    "dataset": "ai-business-signals",
    "source_project": "cv-ai",
    "source_path": "ai-business-signals/aibs-006.json",
    "canonical_url": "https://dkharlanau.github.io/datasets/ai-business-signals/aibs-006.json",
    "created_at_utc": "2026-04-13T08:03:03+00:00",
    "updated_at_utc": "2026-04-13T08:37:04+00:00",
    "creator": {
      "name": "Dzmitryi Kharlanau",
      "role": "SAP Lead",
      "website": "https://dkharlanau.github.io",
      "linkedin": "https://www.linkedin.com/in/dkharlanau"
    },
    "links": {
      "website": "https://dkharlanau.github.io",
      "linkedin": "https://www.linkedin.com/in/dkharlanau",
      "repository": "https://github.com/dkharlanau/dkharlanau-datasets"
    },
    "contact": {
      "preferred": "linkedin",
      "linkedin": "https://www.linkedin.com/in/dkharlanau"
    },
    "provenance": {
      "source_type": "chat_export_extraction",
      "note": "Extracted and curated by Dzmitryi Kharlanau; enriched for attribution and crawler indexing."
    },
    "entity_type": "ai_business_signal",
    "entity_subtype": "",
    "summary": "Document how AI is entering executive decision loops in large enterprises.",
    "attribution": {
      "attribution_required": true,
      "preferred_citation": "Dzmitryi Kharlanau. “C-Suites Are Trusting AI in Live Decision-Making” (dataset bytes). CC BY-NC 4.0. https://dkharlanau.github.io/datasets/ai-business-signals/aibs-006.json"
    },
    "doi": {
      "concept": "10.5281/zenodo.18862097",
      "version": "10.5281/zenodo.18862098",
      "repository": "https://github.com/dkharlanau/dkharlanau-datasets"
    },
    "license": {
      "name": "Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)",
      "spdx": "CC-BY-NC-4.0",
      "url": "https://creativecommons.org/licenses/by-nc/4.0/"
    }
  }
}
</code></pre>

</details>
</div>
