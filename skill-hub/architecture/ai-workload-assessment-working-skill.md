---
layout: default
title: "AI Workload Assessment"
description: "Assess AI workload feasibility, resource constraints, performance and deployment options before committing to infrastructure."
permalink: /skill-hub/architecture/ai-workload-assessment-working-skill/
author: "Dzmitryi Kharlanau"
last_modified_at: 2026-12-09
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
tags: [ai-engineering, solution-architecture, performance]
related:
  - /blog/what-i-learned-from-amd-rocm/
  - /skill-hub/architecture/non-functional-requirements-working-skill/
---

<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/skill-hub/">Skill Hub</a></li><li><a href="/skill-hub/architecture/">Architecture</a></li><li aria-current="page">AI Workload Assessment</li></ol></nav>

<article class="section note-detail atlas-page" markdown="1">

# AI Workload Assessment

Turn a business request for AI into a measurable workload description and a deployment feasibility decision. The objective is not to choose a GPU brand. It is to identify the resources, dependencies and evidence needed to deliver the required service.

## When to use it

Use this method before a private model deployment, an AI service procurement, an inference scaling decision or a performance investigation. For a small managed API integration, use a lighter version focused on latency, quotas, data policy and cost.

## Start with the work, not the machine

Describe the business task, acceptable output quality, request volume, peak concurrency, input and output sizes, response-time target, confidentiality restrictions and failure behavior. Separate interactive requests from batch workloads. Record unknowns and their owners instead of filling gaps with guesses.

Map the processing stages: source access, preparation, retrieval, model execution, tool calls, validation and response. Identify which team owns each stage. For every viable model and runtime, check supported hardware, operating system, driver, framework version and data types. The [AMD ROCm certification curriculum](https://developer.amd.com/rocm-certified/) offers a starting point for understanding the accelerator software layer. For a ROCm deployment, record the relevant [compatibility matrix](https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html) and check the exact device, release and framework. Do not infer support from the GPU brand alone.

Estimate raw weight memory as parameter count multiplied by bits per weight, divided by eight (bytes). For mixed precision, estimate each weight group separately. Add documented or measured allowances for quantization metadata, KV cache, runtime buffers and other allocations. Record context lengths, active sequences and cache precision; these affect cache size. Keep host RAM and accelerator memory distinct unless the platform actually shares them. On a shared-memory platform, account for other consumers of the same memory. Leave headroom and measure peak use under representative load. Treat the calculation as a feasibility screen, not a final sizing result.

## Compare the options

| Option | When it may fit | Evidence needed |
|---|---|---|
| Managed model API | Low operational capacity or variable demand | Data policy, quotas, latency, cost and exit options |
| CPU or local inference | Small models, modest volumes or offline requirements | Quality, latency and memory under actual load |
| Self-hosted accelerator | Sustained demand or control requirements | Compatibility, capacity, utilization, operational support and total cost |

Reject options that fail mandatory security or quality requirements before ranking the remaining options. No platform wins by default.

## Design a small experiment

Use representative synthetic or approved inputs. Keep the model version, weight format, prompt, output limit, decoding settings and evaluation set fixed when comparing hardware. Record runtime versions, warm-up behavior, request arrival rate, concurrency and test duration. Measure end-to-end p50 and p95 latency, time to first token (TTFT), generation speed per request, aggregate token throughput, completed requests per minute, peak memory, error rate and output quality. Define a quality threshold before testing: for a support assistant, check factual correctness, agreement with authorized evidence and whether it recommends a safe next step. AMD's [serving benchmark guide](https://rocm.docs.amd.com/projects/atom/en/latest/serving_benchmarking_guide.html) explains the inference metrics; measure the complete business workflow separately. Record infrastructure and operating costs over a stated period; compare cost per accepted result, not only cost per token.

If a test misses its target, break latency down by stage and distinguish memory pressure, compute saturation, queueing, external service delays and unnecessary application work. For example, compare short and long prompts at the same concurrency to investigate input processing, then vary concurrency at a fixed input and output profile to test queueing and memory pressure. Use runtime telemetry and, if needed, GPU profiling (such as [ROCm Compute Profiler](https://rocm.docs.amd.com/projects/rocprofiler-compute/en/latest/quick-reference/rocprofiler-compute-at-a-glance.html)) to confirm a suspected compute or bandwidth bottleneck. Change one relevant variable at a time and repeat the test.

## Practice case

A synthetic support assistant must process 2,000 error explanations during an eight-hour window and support occasional interactive requests. The batch average is about 4.17 requests per minute. This does not define the peak capacity or interactive latency requirement. Ask for the peak arrival pattern, input lengths, quality threshold and maximum queue delay. Test batch and interactive traffic together, then consider separate queues if the batch workload harms interactive response time.

Change the case: the data may no longer leave the approved network. Re-evaluate deployment options, access controls, telemetry and operational ownership before changing hardware.

## What to deliver

Produce a one-page feasibility record:

| Field | Record |
|---|---|
| Business task and acceptance criteria | Quality, latency, volume, failure behavior |
| Workload profile | Input/output distribution, concurrency, peak and batch windows |
| Mandatory constraints | Data boundary, compatibility, budget, availability |
| Candidate options | Model, runtime, platform, owner |
| Evidence | Test configuration, measurements, quality results, sources and clearly labeled estimates |
| Decision | Preferred option, rejected alternatives and rationale |
| Open risks | Unknowns, specialist input and next verification step |

Do not claim production readiness from a single successful run. Escalate detailed capacity planning, kernel tuning and cluster design to the relevant infrastructure specialists. An AI agent using this skill should return assumptions and missing evidence explicitly, never invent benchmark numbers, and distinguish measured results from estimates.

Continue with [Non-Functional Requirements](/skill-hub/architecture/non-functional-requirements-working-skill/) and the field note [What I learned from AMD ROCm](/blog/what-i-learned-from-amd-rocm/).

</article>
