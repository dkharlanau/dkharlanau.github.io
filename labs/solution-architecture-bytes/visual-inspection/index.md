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
last_modified_at: '2026-12-26'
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

Start with a question for the quality engineer: what exactly makes the carton unacceptable? Is the label completely missing, does it have the wrong text, or is its position outside an allowed area? These conditions call for different techniques. A missing label might be detected by comparing contrast or shape inside a fixed rectangle. Reading a printed batch number might require optical character recognition, followed by a comparison against the actual manufacturing order. A scratch or unfamiliar surface defect may be a better candidate for anomaly detection.

The first investment is not a model. Fix the camera position, arrange consistent lighting and capture an image when each carton reaches the inspection point. The trigger might come from a photoelectric sensor or an existing packaging controller. It tells the camera when a product is in view. The camera connection carries the image to an industrial PC. Each observation receives a unique identity and refers to a product or batch. Otherwise, even a correct visual result may belong to the wrong carton.

The first baseline could be an OpenCV inspection rule. Crop a region around the expected label, check contrast and position, and compare the result with an agreed physical tolerance. The crop is simply the part of the image that contains the feature we care about. There is no language model or agent needed for this step. If the rule reliably solves the requirement across the real materials and lighting conditions, its simplicity may be a considerable advantage.

When the defect varies in shape or when it is not realistic to describe every possible appearance using rules, a trained anomaly detector is worth comparing. Anomaly detection often learns a representation of acceptable examples and estimates how unusual a new example is. Unlike a classifier trained on a known list of defect types, it may be helpful when good examples are plentiful and representative defects are scarce. But an unusual image is not automatically a defective product.

## Keep observation, inference and judgment separate
{: #architecture}

I see three main layers. The first is image acquisition: the sensor trigger, camera, illumination and image capture. The second is inference, where a local application prepares the image and runs a model. The third is quality judgment: a decision policy, an operator review screen and the record of what the operator actually observed. The machine controller and existing quality procedures continue to operate independently during the pilot.

{% include labs/solution-architecture.html %}

Anomalib is a library for developing anomaly detection models. Use it on an engineering workstation to prepare a candidate using approved samples. For example, a feature-based model can describe normal areas of a product and identify regions that look different. This approach is useful when we can collect good cartons systematically but have relatively few defect images. Its output can include an anomaly score and, depending on the model, a map of the areas that contribute to the prediction.

OpenVINO has a different responsibility. As an inference toolkit, it can run a compatible exported model on a supported target device. The [Anomalib guide]({{ page.source_links[1].url }}) provides the training and export starting point. On the line PC, the application reads the released model, compiles it for the selected device and passes appropriately prepared image data to it. The [OpenVINO inference pipeline documentation](https://docs.openvino.ai/2026/openvino-workflow/running-inference.html) explains this distinction between a model and the inference request. Depending on the selected model and export configuration, some preprocessing or postprocessing may already be part of the exported model. Inspect the actual input and output contract rather than automatically applying the same operations twice.

This detail matters. Resizing an image, changing the colour channel order or moving the crop can change the meaning of a model's input. A new model running with an old preprocessing configuration may still return a number. The number does not tell us that we have built the right pipeline. Release the full combination: model, camera profile, preprocessing, decision threshold and expected input dimensions. The runner verifies the bundle identity before enabling observation. A separate release owner approves changes.

Before installing an export, compare predictions on the same approved images through both the training-side and target-device pipelines. Check the numerical differences and the decisions near the agreed threshold. A faster candidate is not an improvement if its decisions become inconsistent.

The architecture also needs a business record. For each inspection, save the observation identity, capture time, product reference, bundle version, model score, referral decision and later human assessment. A camera timeout or incompatible configuration produces a system fault, not a passing inspection. In a future integration with an enterprise quality system, the confirmed assessment and its evidence would be separate from the initial machine prediction. A message saying that a defect was suspected should not automatically become a rejected stock quantity.

If the PC restarts or the connection to the review application fails, preserve the locally recorded observations and show which ones still need attention. Use a stable observation reference when retrying an upload. If the local disk or review capacity is exhausted, the existing manual quality process remains the fallback; the application must visibly report that it cannot provide the expected observation service.

There is also a practical reason to keep inference local. A line may produce several images every second, and moving every full-resolution image to a remote service creates network and storage requirements. A local PC can process frames without requiring a round trip. That does not guarantee that it will keep up. Measure time from trigger to result, queue size and missed triggers on the actual target, rather than quoting a benchmark from a different machine.

## A correct prediction can still describe the wrong carton

We have another engineering problem before we can evaluate the model. Even if the model recognises every missing label, we must be able to say which carton its prediction describes. Two cartons travel through our small inspection station one after the other. The first has a good label. The second has no label. The camera captures both and the computer starts two inference requests. Because the requests can take different amounts of time, the result for the second carton may arrive first.

What happens if the application simply attaches the next result to the next waiting carton? It could report that the first carton has a defect and the second carton has a good label. Both predictions may have been correct for their images; our system has placed them on the wrong physical objects. Buying a better model or reducing its threshold would not solve that problem.

For a simple first implementation, one capture followed by one synchronous inference request is easier to understand. Synchronous means the calling part of the program waits for that request to finish before continuing its sequence. At higher throughput, the capture program may need to submit another image while the model is still working on the previous one. Asynchronous inference allows that overlap. It does not guarantee that requests complete in the order in which we submitted them.

The distinction matters most at the point where a digital record meets the physical process. A sensor event tells us something reached the inspection position. A camera frame is the image associated with an observed moment. And a result is an interpretation of the submitted frame. These need separate identities, even if we start with a single camera. A stable inspection reference links the expected carton passage to the capture and the inference request. The result must carry that reference back to the application.

How do we know that the frame really belongs to the expected carton? We need an acquisition contract. A trigger might cause a properly configured camera to capture a new image, or the acquisition software might select a frame using a validated time relationship. If we simply read the newest available image from a video stream, it could have been captured earlier and held in a buffer. The time our application receives a frame is not necessarily the time its sensor exposed the image. The real station needs a confirmed trigger-to-capture relationship and enough evidence that the correct physical item was observed. No software identifier invented after the event can establish that relationship on its own.

Now consider the inference request. Store the reference and actual capture identity before submitting the data. Include the approved model and preprocessing bundle. When using OpenVINO's asynchronous request queue, the application can supply its own context, called user data, and receive that context in the callback that runs when a request completes. This is a useful way to correlate a result with its original inspection. It does not provide our physical identity contract automatically. We also have to manage the lifetime and ownership of the input. If another thread reuses the image buffer while the model is still reading it, the identifier alone cannot protect the contents. Check the API's copying and shared-input behavior for the chosen implementation.

There is also a time boundary. In our teaching case, the review application expects a result within an agreed interval for each observed carton. If the result arrives after that interval, the record can say it was late; we should not present the old result as a timely new observation. The policy does not tell us that the physical product is bad. It tells us that the inspection service failed to provide timely evidence. Keep the manual process in control.

The first request finishes after the second and then appears a second time during an upload retry. We can accept both observations against their own identities without depending on their order. The repeated message must not increase the number of inspected cartons. If a duplicate with the same identity reports a different score or decision, preserve the conflict so a reviewer can investigate it. Do not silently overwrite the observation and then count it as a second success. Reusing a capture from another carton is another fault that must be visible.

This is why I would count the expected inspection opportunities independently of the inference results. Suppose the station recorded one hundred confirmed carton passages. Ninety-five produced valid timely observations, three had no captured image, and two did not finish in time. The inspection coverage in this illustrative interval is ninety-five out of one hundred. A report that starts from the ninety-five returned predictions may show perfect coverage by construction. It has removed five failures from the denominator. We need to check the trigger count against independent production evidence as well, because a missing trigger may itself be a fault.

For the pilot, use prepared events before working with actual cameras. Give two requests different completion orders, repeat one response, expire another, and insert an old result from a previous station session. The observation records should retain the correct association, show missing evidence instead of a passing prediction, and keep all product quality decisions with the existing process. The important skill is to design the evidence path from the carton to the reviewer, not merely to run inference quickly.

<figure>
  <img src="/assets/img/learning/architecture-bytes/inspection-result-identity.svg" width="480" height="326" loading="lazy" decoding="async" alt="Carton B has a later capture but an earlier inference receipt than carton A. Both results keep the original capture and request identity.">
  <figcaption>Return order differs from capture order. The stable reference preserves the association; the times are prepared examples.</figcaption>
</figure>

## Let us challenge the detector
{: #walkthrough}

Take twenty cartons. Eight acceptable cartons are captured under the original lamp. Another eight acceptable cartons are captured under a different illumination condition. Four cartons have known label defects, confirmed by the quality team. We want to understand whether the camera and model recognise the defect or simply react to a change in the appearance of the scene.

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

In a prepared example, the detector refers six of the eight intact cartons under the new lamp and three of the four defective cartons. Assume none of the eight cartons under the original lamp is referred. The result is nine operator referrals, including six false alarms. One defective item escaped referral. That is a very different picture from merely reporting the number of correctly classified images.

The model finds three out of four known defects, so its observed recall on this tiny set is seventy-five percent. Its precision among the nine referrals is one third. Neither percentage is a reliable estimate of production performance. The sample is intentionally small and designed to reveal failure modes. Use it to ask better questions, then evaluate with a larger, independently selected test set.

One useful next step is to repeat the comparison with stable lighting and the simple region-of-interest rule. If the rule reliably recognises the missing labels, it may be the better operational option for that defect type. If the anomaly detector finds examples that the rule cannot handle, its additional cost may be justified. Do not combine the two simply because both techniques are available. Define which rule or model decides which kind of observation and how disagreements reach the reviewer.

## Measure the conditions under which it fails
{: #pilot-test}

For the larger evaluation, split the images by physical carton and production batch, not randomly by individual frame. A camera can capture several nearly identical pictures of one carton. If some appear in training and others in the blind test, a detector may look more reliable than it is. Keep a separate evaluation set for new material, lighting changes, shift variation and product types. The [MVTec AD 2 benchmark page]({{ page.source_links[2].url }}) is valuable for understanding challenging industrial conditions, but check its non-commercial licence before using its images. A company pilot can use its own approved samples.

The reviewer workload deserves its own measure. Let's say the line presents a thousand items an hour and the detector refers five percent of them. That is fifty additional reviews an hour. If the review process can resolve thirty, the backlog will grow even if the model produces an answer in milliseconds. The acceptance criteria therefore cover the number of missed defects, false referrals by condition, observation coverage, latency and review capacity. Quality, throughput and the practical cost of implementing the solution belong in the same decision.

For a release test, alter the crop version without changing the model and confirm that the runner reports an incompatible bundle. Disconnect the camera in a controlled software test and confirm that missing observations are visible. Replay a delayed upload and check that it does not create duplicate inspection records. Review a random sample of passing observations as well as every referral, subject to the approved retention policy. A dataset consisting only of items the model already suspects cannot tell us what the model missed.

My mental model for edge inspection is measure, recognise, decide. First make the image a reliable measurement. Then choose a recognition technique that fits the physical requirement. Finally, make sure the decision is still owned by the appropriate quality process. An anomaly score is one contribution to that decision. It is not proof that a product is acceptable or unacceptable.

**After listening: Calculate the review burden.** For twenty proposed cartons, compare referral counts under the old lamp, new lamp and known defect set. Then test mismatched model bundles, missed capture and data leakage by carton or batch. Twelve local decision assertions passed; no inference model, camera or industrial controller was exercised.


### Practice: match the callback to the inspection

For this offline case, one station session has four independently supplied expected triggers, each with a prepared capture window and observation deadline on one clock. A trusted acquisition adapter establishes the trigger-to-frame association before registration; the exercise does not validate the physical association, camera timestamps, data provenance, threading, transport or hardware. One registered capture and request per trigger are allowed in this deliberately small model. An observation is not a quality acceptance or command to any controller.

Predict the result when B completes before A, when the same A result is received again with a new receipt time, when C misses the deadline and D has no capture. The current coverage summary includes all four expected passages, not only returned results. A changed outcome for the same accepted request causes a conflict. In a production record include the validated result payload and independently established model/observation evidence; this fixture compares only the two categorical outcomes.

Save as `inspection_receipts.py` and run `python3 inspection_receipts.py`.

~~~python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Capture:
    session: str
    trigger: str
    frame: str
    request: str
    bundle: str
    captured_ms: int

@dataclass(frozen=True)
class Result:
    capture: Capture
    received_ms: int  # receiver-observed time on the same station clock
    outcome: str  # "refer" or "no referral"; neither is product acceptance

class Ledger:
    def __init__(self, session, expected, bundle):
        # Expected independently supplied trigger IDs -> (trigger, deadline).
        self.session = session
        self.expected = dict(expected)
        self.bundle = bundle
        self.requests = {}
        self.frames = set()
        self.by_trigger = {}
        self.results = {}
        self.conflicts = set()
        self.last_received_ms = -1

    def register(self, c):
        if (c.session != self.session or c.bundle != self.bundle
            or c.trigger not in self.expected):
            return "wrong context"
        start, end = self.expected[c.trigger]
        if type(c.captured_ms) is not int or not start <= c.captured_ms < end:
            return "capture outside window"
        if c.request in self.requests:
            return "duplicate capture" if self.requests[c.request] == c else "request reused"
        if c.frame in self.frames or c.trigger in self.by_trigger:
            return "already assigned"
        self.requests[c.request] = c
        self.frames.add(c.frame)
        self.by_trigger[c.trigger] = c.request
        return "registered"

    def receive(self, r):
        if type(r.received_ms) is not int or r.received_ms < self.last_received_ms or r.received_ms < 0:
            return "invalid receiver clock"
        self.last_received_ms = r.received_ms
        c = r.capture
        if c.session != self.session:
            return "wrong session"
        registered = self.requests.get(c.request)
        if registered is None:
            return "unknown request"
        if c != registered:
            return "identity mismatch"
        if (type(r.received_ms) is not int or r.received_ms < c.captured_ms
            or r.outcome not in ("refer", "no referral")):
            return "invalid result"
        prior = self.results.get(c.trigger)
        if prior is not None:
            if prior.capture == r.capture and prior.outcome == r.outcome:
                return "duplicate result"
            self.conflicts.add(c.trigger)
            return "conflict"
        if r.received_ms >= self.expected[c.trigger][1]:
            return "late result"
        self.results[c.trigger] = r
        return "recorded"

    def coverage(self, now_ms):
        # Current summary, not a historical as-of query.
        # Coverage is of expected passages for this independently supplied cohort.
        # Unknown trigger opportunities are outside this local model.
        if type(now_ms) is not int or now_ms < self.last_received_ms:
            raise ValueError("historical or invalid clock")
        states = {}
        for trigger, (_, deadline) in self.expected.items():
            if trigger in self.conflicts:
                states[trigger] = "conflict"
            elif trigger in self.results:
                states[trigger] = "observed"
            elif now_ms >= deadline:
                states[trigger] = "missing result" if trigger in self.by_trigger else "missing capture"
            else:
                states[trigger] = "pending"
        return states

if __name__ == "__main__":
    def capture(trigger, frame, request, ms):
        return Capture("shift-1", trigger, frame, request, "bundle-1", ms)
    A = capture("A", "frame-a", "req-a", 10)
    B = capture("B", "frame-b", "req-b", 30)
    C = capture("C", "frame-c", "req-c", 50)
    ledger = Ledger("shift-1", {"A": (0,100), "B": (20,120),
                    "C": (40,140), "D": (60,160)}, "bundle-1")
    actions = [
        (ledger.register(A), "registered"),
        (ledger.register(A), "duplicate capture"),
        (ledger.register(replace(A, frame="new")), "request reused"),
        (ledger.register(replace(B, frame=A.frame)), "already assigned"),
        (ledger.register(replace(B, captured_ms=19)), "capture outside window"),
        (ledger.register(replace(B, captured_ms=120)), "capture outside window"),
        (ledger.register(replace(B, bundle="other")), "wrong context"),
        (ledger.register(B), "registered"),
        (ledger.register(C), "registered"),
        (ledger.register(replace(C, request="other", frame="other")), "already assigned"),
        (ledger.receive(Result(C, 49, "refer")), "invalid result"),
        (ledger.receive(Result(B, 60, "refer")), "recorded"),
        (ledger.receive(Result(C, 70, "pass")), "invalid result"),
        (ledger.receive(Result(A, 80, "no referral")), "recorded"),
        (ledger.receive(Result(A, 80, "no referral")), "duplicate result"),
        (ledger.receive(Result(replace(A, trigger="B"), 80, "refer")), "identity mismatch"),
        (ledger.receive(Result(replace(A, session="shift-0"), 80, "refer")), "wrong session"),
        (ledger.receive(Result(replace(A, request="absent"), 80, "refer")), "unknown request"),
    ]
    assert all(actual == expected for actual, expected in actions), actions
    assert ledger.results["A"].outcome == "no referral"
    assert ledger.results["B"].outcome == "refer"
    assert len(ledger.results) == 2
    assert ledger.coverage(80) == {"A":"observed","B":"observed","C":"pending","D":"pending"}
    assert ledger.receive(Result(C, 140, "no referral")) == "late result"
    assert ledger.receive(Result(C, 139, "no referral")) == "invalid receiver clock"
    assert ledger.receive(Result(A, 150, "no referral")) == "duplicate result"
    assert ledger.coverage(160) == {"A":"observed","B":"observed","C":"missing result","D":"missing capture"}
    assert ledger.receive(Result(A, 160, "refer")) == "conflict"
    assert ledger.coverage(160)["A"] == "conflict"
    assert sum(v=="observed" for v in ledger.coverage(160).values()) == 1
    try:
        ledger.coverage(140)
    except ValueError:
        pass
    else:
        raise AssertionError("historical summary accepted")
    # Exactly at the observation deadline is no longer timely.
    check = Ledger("shift-1", {"A": (0,100)}, "bundle-1")
    assert check.register(A) == "registered"
    assert check.receive(Result(A,100,"no referral")) == "late result"
    assert check.coverage(100)["A"] == "missing result"
    print(f"{len(actions)+15} checks passed; no inference or physical control performed.")
~~~

The result is two timely observations before a contradictory duplicate of A reduces the usable count to one. C and D remain explicitly missing after the test window closes. No late or unknown result is counted as quality approval. Receiver-observed time, not a caller's claimed completion timestamp, determines timeliness in the fixture. The supplied receipt clock must not move backwards. A current summary is not a historical as-of query. Production would require durable, concurrency-safe records and independent coverage of missed physical triggers; those guarantees are outside this sequential model.

See [OpenVINO AsyncInferQueue](https://docs.openvino.ai/2026/api/ie_python_api/_autosummary/openvino.AsyncInferQueue.html) for the documented callback context and input ownership details (verify the actual installed version). For camera capture behavior, [OpenCV VideoCapture](https://docs.opencv.org/4.13.0/d8/dfe/classcv_1_1VideoCapture.html) describes frame retrieval and empty results; do not assume it establishes a physical trigger relationship. Use [When a Reading Can Be Trusted](/labs/from-electronics-to-product/when-a-reading-can-be-trusted/) for checking the physical measurement itself.


## Update log

- **26 December 2026:** Added the inspection identity and asynchronous callback walkthrough with 33 offline checks. No camera, model or line controller was operated.
- **24 December 2026:** Expanded the narrated architecture for image acquisition, recognition, quality ownership, model bundles, evaluation and review capacity.
