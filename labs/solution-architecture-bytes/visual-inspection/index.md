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
last_modified_at: '2026-12-24'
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

A vision system cannot distinguish a change in the product from a change in the way it sees the product unless we give it a way to make that distinction. Before choosing a model, design the observation process. The camera, lighting and timing are part of the measurement instrument.
{: .journal-lead}

Think about a packaging line where every carton should have a label in a defined position. The quality team wants to identify missing or displaced labels without asking an operator to examine every item. One morning, maintenance replaces the lamp over the line. The silver packaging now reflects light differently. A detector trained on the previous images starts raising alarms even when the labels are correct. Can we really say the quality of the products became worse, or have we changed the instrument that measures them?

This is a useful problem to explore because detecting unusual images and identifying unacceptable products are not quite the same task. The [MVTec challenge]({{ page.source_links[0].url }}) deliberately examines industrial anomaly detection under changes in illumination. We can borrow the idea for a packaging line. We cannot assume that performance on a published benchmark predicts performance on our own products.

## Define what the camera needs to prove
{: #problem}

I would start with a question for the quality engineer: what exactly makes the carton unacceptable? Is the label completely missing, does it have the wrong text, or is its position outside an allowed area? These conditions call for different techniques. A missing label might be detected by comparing contrast or shape inside a fixed rectangle. Reading a printed batch number might require optical character recognition, followed by a comparison against the actual manufacturing order. A scratch or unfamiliar surface defect may be a better candidate for anomaly detection.

A model is not the first component I would buy. I would fix the camera position, arrange consistent lighting and capture an image when each carton reaches the inspection point. The trigger might come from a photoelectric sensor or an existing packaging controller. It tells the camera when a product is in view. The camera connection carries the image to an industrial PC. Each observation receives a unique identity and refers to a product or batch. Otherwise, even a correct visual result may belong to the wrong carton.

The first baseline could be an OpenCV inspection rule. Crop a region around the expected label, check contrast and position, and compare the result with an agreed physical tolerance. The crop is simply the part of the image that contains the feature we care about. There is no language model or agent needed for this step. If the rule reliably solves the requirement across the real materials and lighting conditions, its simplicity may be a considerable advantage.

When the defect varies in shape or when it is not realistic to describe every possible appearance using rules, I would evaluate a trained anomaly detector. Anomaly detection often learns a representation of acceptable examples and estimates how unusual a new example is. Unlike a classifier trained on a known list of defect types, it may be helpful when good examples are plentiful and representative defects are scarce. But an unusual image is not automatically a defective product.

## Keep observation, inference and judgment separate
{: #architecture}

I see three main layers. The first is image acquisition: the sensor trigger, camera, illumination and image capture. The second is inference, where a local application prepares the image and runs a model. The third is quality judgment: a decision policy, an operator review screen and the record of what the operator actually observed. The machine controller and existing quality procedures continue to operate independently during the pilot.

{% include labs/solution-architecture.html %}

Anomalib is a library for developing anomaly detection models. I would use it on an engineering workstation to prepare a candidate using approved samples. For example, a feature-based model can describe normal areas of a product and identify regions that look different. This approach is useful when we can collect good cartons systematically but have relatively few defect images. Its output can include an anomaly score and, depending on the model, a map of the areas that contribute to the prediction.

OpenVINO has a different responsibility. As an inference toolkit, it can run a compatible exported model on a supported target device. The [Anomalib guide]({{ page.source_links[1].url }}) provides the training and export starting point. On the line PC, the application reads the released model, compiles it for the selected device and passes appropriately prepared image data to it. The [OpenVINO inference pipeline documentation](https://docs.openvino.ai/2026/openvino-workflow/running-inference.html) explains this distinction between a model and the inference request. Depending on the selected model and export configuration, some preprocessing or postprocessing may already be part of the exported model. I would inspect the actual input and output contract rather than automatically applying the same operations twice.

This detail matters. Resizing an image, changing the colour channel order or moving the crop can change the meaning of a model's input. A new model running with an old preprocessing configuration may still return a number. The number does not tell us that we have built the right pipeline. I would release the full combination: model, camera profile, preprocessing, decision threshold and expected input dimensions. The runner verifies the bundle identity before enabling observation. A separate release owner approves changes.

Before installing an export, compare predictions on the same approved images through both the training-side and target-device pipelines. Check the numerical differences and the decisions near the agreed threshold. A faster candidate is not an improvement if its decisions become inconsistent.

The architecture also needs a business record. For each inspection, save the observation identity, capture time, product reference, bundle version, model score, referral decision and later human assessment. A camera timeout or incompatible configuration produces a system fault, not a passing inspection. In a future integration with an enterprise quality system, the confirmed assessment and its evidence would be separate from the initial machine prediction. A message saying that a defect was suspected should not automatically become a rejected stock quantity.

If the PC restarts or the connection to the review application fails, preserve the locally recorded observations and show which ones still need attention. Use a stable observation reference when retrying an upload. If the local disk or review capacity is exhausted, the existing manual quality process remains the fallback; the application must visibly report that it cannot provide the expected observation service.

There is also a practical reason to keep inference local. A line may produce several images every second, and moving every full-resolution image to a remote service creates network and storage requirements. A local PC can process frames without requiring a round trip. That does not guarantee that it will keep up. I would measure time from trigger to result, queue size and missed triggers on the actual target, rather than quoting a benchmark from a different machine.

## Let us challenge the detector
{: #walkthrough}

Suppose we have twenty cartons. Eight acceptable cartons are captured under the original lamp. Another eight acceptable cartons are captured under a different illumination condition. Four cartons have known label defects, confirmed by the quality team. We want to understand whether the camera and model recognise the defect or simply react to a change in the appearance of the scene.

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

Imagine that the detector refers six of the eight intact cartons under the new lamp and three of the four defective cartons. Assume none of the eight cartons under the original lamp is referred. The result is nine operator referrals, including six false alarms. One defective item escaped referral. That is a very different picture from merely reporting the number of correctly classified images.

The model finds three out of four known defects, so its observed recall on this tiny set is seventy-five percent. Its precision among the nine referrals is one third. Neither percentage is a reliable estimate of production performance. The sample is intentionally small and designed to reveal failure modes. I would use it to ask better questions, then evaluate with a larger, independently selected test set.

One useful next step is to repeat the comparison with stable lighting and the simple region-of-interest rule. If the rule reliably recognises the missing labels, it may be the better operational option for that defect type. If the anomaly detector finds examples that the rule cannot handle, its additional cost may be justified. I would not combine the two simply because both techniques are available. Define which rule or model decides which kind of observation and how disagreements reach the reviewer.

## Measure the conditions under which it fails
{: #pilot-test}

For the larger evaluation, split the images by physical carton and production batch, not randomly by individual frame. A camera can capture several nearly identical pictures of one carton. If some appear in training and others in the blind test, a detector may look more reliable than it is. Keep a separate evaluation set for new material, lighting changes, shift variation and product types. The [MVTec AD 2 benchmark page]({{ page.source_links[2].url }}) is valuable for understanding challenging industrial conditions, but check its non-commercial licence before using its images. A company pilot can use its own approved samples.

The reviewer workload deserves its own measure. Let's say the line presents a thousand items an hour and the detector refers five percent of them. That is fifty additional reviews an hour. If the review process can resolve thirty, the backlog will grow even if the model produces an answer in milliseconds. The acceptance criteria therefore cover the number of missed defects, false referrals by condition, observation coverage, latency and review capacity. Quality, throughput and the practical cost of implementing the solution belong in the same decision.

For a release test, alter the crop version without changing the model and confirm that the runner reports an incompatible bundle. Disconnect the camera in a controlled software test and confirm that missing observations are visible. Replay a delayed upload and check that it does not create duplicate inspection records. Review a random sample of passing observations as well as every referral, subject to the approved retention policy. A dataset consisting only of items the model already suspects cannot tell us what the model missed.

My mental model for edge inspection is measure, recognise, decide. First make the image a reliable measurement. Then choose a recognition technique that fits the physical requirement. Finally, make sure the decision is still owned by the appropriate quality process. An anomaly score is one contribution to that decision. It is not proof that a product is acceptable or unacceptable.

**After listening: Calculate the review burden.** For twenty proposed cartons, compare referral counts under the old lamp, new lamp and known defect set. Then test mismatched model bundles, missed capture and data leakage by carton or batch. Twelve local decision assertions passed; no inference model, camera or industrial controller was exercised.

## Update log

- **24 December 2026:** Expanded the narrated architecture for image acquisition, recognition, quality ownership, model bundles, evaluation and review capacity.
