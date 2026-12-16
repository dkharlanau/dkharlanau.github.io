---
layout: solution-study
breadcrumb_label: Visual inspection at the edge
study_sections:
- id: problem
  label: Optical baseline
- id: architecture
  label: Systems and ownership
- id: walkthrough
  label: Challenge the model
  exercise: true
- id: pilot-test
  label: Evaluate by shift
- id: study-title
  label: Practice questions
title: Visual inspection on an industrial PC with Anomalib and OpenVINO
description: Run an image anomaly detector in observation mode on a packaging line. Separate missed defects
  from lighting changes and measure the operator review workload.
permalink: /labs/solution-architecture-bytes/visual-inspection/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of public sources and the proposed design. The scenario and pilot size are illustrative.
  No implementation or measured result is claimed.
search_intent: Visual inspection on an industrial PC with Anomalib and OpenVINO architecture, alternatives,
  failure tests and pilot size
career_impact: mapped
career_skills:
- ai-evaluation
- ai-readiness
tags:
- enterprise-architecture
- solution-design
- ai
- business-ai
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: '2025-05-16'
  organisation: MVTec
  kind: Benchmark announcement
  finding: The VAND challenge includes industrial inspection scenes with changes in lighting between training
    and testing.
  question: Could a packaging team distinguish a missing label from the reflection of a new lamp?
source_links:
- title: MVTec · VAND challenge and changes in lighting
  url: https://www.mvtec.com/knowledge-base/news/article/advancing-anomaly-detection-vand-2025-challenge-at-cvpr-2025
- title: Anomalib · Training and export
  url: https://anomalib.readthedocs.io/en/latest/markdown/get_started/anomalib.html
- title: MVTec · AD 2 benchmark and licence
  url: https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2
related:
- /labs/solution-architecture-bytes/ticket-routing/
- /labs/solution-architecture-bytes/meeting-actions/
# ai-discovery-managed:start
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--visual-inspection.json"
entity_mentions:
  - "business-ai"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Routing multilingual support tickets with SetFit and Jira"
    url: "/labs/solution-architecture-bytes/ticket-routing/"
  - type: "related_topic"
    title: "Local meeting notes with whisper.cpp and Ollama"
    url: "/labs/solution-architecture-bytes/meeting-actions/"
# ai-discovery-managed:end
---
# Visual inspection on an industrial PC with Anomalib and OpenVINO

{% include labs/solution-byline.html %}

On Monday a new lamp makes every silver carton look unusual. At the same time a carton with a missing label gets through. The average score for the shift tells me very little about either problem.
{: .journal-lead}

The [MVTec challenge]({{ page.source_links[0].url }}) includes changes in illumination. I would borrow that test idea for a packaging company and collect its own approved samples. The plant, images and counts here are a proposed experiment.

## The cheapest model may be a better lamp
{: #problem}

Fix the camera, check the trigger and compare the same good carton under both lamps. For a label in a fixed position, a contrast rule inside one rectangle may be enough. I would make the team beat that baseline before adding a model.

Group images by physical carton and production batch. A dozen frames of the same carton should stay on one side of the evaluation split. Otherwise the result tells us how well we recognise a carton we have already seen.

## What stays beside the line?
{: #architecture}

An engineering workstation can prepare a candidate from accepted examples. The line PC receives a versioned model and preprocessing settings. No connection from the model to a machine controller belongs in this pilot.

{% include labs/solution-architecture.html %}

The [Anomalib guide]({{ page.source_links[1].url }}) gives me a starting point for model training and export. Before trusting the local runner I would compare the same images through both pipelines. Even a small change to the crop can put the label outside the model’s field of view.

I would ask the quality owner to change the crop on a test PC without changing the model. The acceptance requirement is that the runner detects the mismatch and flags the batch for manual inspection. Only the release team gets permission to install a new combination.

The storage choice starts at the camera interface. Keeping only flagged images saves space at the risk of losing the best evidence of a missed label. I would retain a small, randomly selected sample of passing frames against the batch record for a defined review period.

## The 20 cartons I would inspect first
{: #walkthrough}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">A small diagnostic set before a larger blind trial</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Good finish</strong><span>Eight cartons</span><small>Record correct labels under the original lamp. Hold out a different batch for the blind test.</small></li>
    <li><strong>Changed light</strong><span>Eight more</span><small>Use intact cartons under the new lamp. Track false referrals separately.</small></li>
    <li><strong>Known defects</strong><span>Four cartons</span><small>Include two missing labels and two shifted labels. Have Quality confirm each physical example.</small></li>
    <li><strong>Shift review</strong><span>Replay offline</span><small>Run the same set twice on the target PC. Match every frame and compare both decisions and runtime.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

## Count the queue the model creates
{: #pilot-test}

Imagine the detector flags six of the eight intact cartons under the new lamp. It finds three of four defects. The reviewer now has nine flags and the line still has a missed defect. I would inspect that missed image before asking an engineer to tune the threshold.

Twenty examples expose failure modes. They cannot establish production performance. Repeat the comparison across unseen lots, materials and shifts. The [AD 2 dataset page]({{ page.source_links[2].url }}) is useful for studying benchmark conditions and licensing. The company pilot uses its own images.
