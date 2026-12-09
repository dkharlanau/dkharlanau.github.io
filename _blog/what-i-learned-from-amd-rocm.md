---
layout: blog
title: "What I learned from AMD ROCm"
description: "A SAP consultant's reflection on the AMD ROCm Certified Associate qualification and why understanding AI computing matters in enterprise projects."
slug: what-i-learned-from-amd-rocm
permalink: /blog/what-i-learned-from-amd-rocm/
date: 2026-12-08
last_modified_at: 2026-12-08
author: "Dzmitryi Kharlanau"
category: AI Engineering
tags: [ai-engineering, rocm, gpu, architecture]
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
---

In November 2026, I passed the AMD ROCm Certified Associate exam. My usual work is much closer to business processes, SAP systems, data and integration than to GPU programming. So there is a reasonable question: why spend time learning about accelerated computing?

When we discuss an AI solution in an enterprise project, we often talk about models, business value, data access and integration. Somewhere behind those discussions is a machine that has to do the actual work. I wanted to understand that part of the system better.

## What the certification covers

The [AMD Associate program](https://developer.amd.com/rocm-certified/) has five modules. It starts with the ROCm environment and GPU fundamentals, continues with AMD Instinct architecture and AI libraries, and then introduces HIP programming, CUDA porting and performance profiling. The learning path includes practical labs and assessments, followed by a certification exam.

ROCm is AMD's software stack for accelerated computing. It is not a processor family. Ryzen AI is a separate product family, and support for a particular device or workload must be checked rather than assumed.

The material moves between hardware and software: what a GPU can do, how an application uses it, and how to investigate the difference between expected and actual performance. The Associate exam is a useful foundation, but passing it does not make me an experienced GPU kernel engineer or prove that I can size a production cluster.

## Where the time goes

A GPU is useful when a workload can benefit from many computations running in parallel. Matrix operations in neural networks are a familiar example. But a fast accelerator is only one part of the solution.

The model needs memory for its weights and intermediate data. During language model inference, the key-value cache also consumes memory as requests and context grow. Data has to move between different parts of the system. The runtime and libraries must support the hardware and the operations the model uses.

Consider a model with eight billion parameters. At 16 bits per parameter, the raw weights alone require about 16 GB of memory (decimal units). At four bits, the theoretical raw weight size is about 4 GB. Neither number is a complete deployment estimate: quantization metadata, runtime buffers, cache and other allocations still matter. Quantization may also change output quality or performance. A model fitting into memory does not tell us how well it serves ten simultaneous users.

This is why I find the distinction between memory capacity, memory bandwidth and computation useful. Capacity tells us how much can fit. Bandwidth tells us how quickly data can move. Compute capability tells us something about how quickly arithmetic can be performed. Any of them can become a constraint, depending on the workload.

## A question I would bring to an SAP project

Imagine a team wants AI to investigate sales order errors and explain them to a support consultant. The assistant retrieves process documentation, reads authorized ERP data and produces an explanation.

Suppose the response takes 25 seconds. Where should the team investigate?

- ERP queries and authorization checks may take most of the time.
- Document retrieval or reranking may be slow.
- A long prompt may make model processing expensive.
- The inference service may be queuing requests or running short of memory.
- An agent may be making unnecessary sequential tool calls.

Buying a faster GPU would address only some of these possibilities. First, I would measure the time spent in each stage. Then I would decide whether to improve the process, retrieval, model, runtime or infrastructure.

This is an illustrative scenario, not a report from a client project. Its point is that the hardware question belongs inside a wider system diagnosis.

## How much of this does a consultant need?

A business analyst probably does not need to write a HIP kernel. But the analyst needs to understand why a requirement such as “instant answers for everyone” is incomplete. How many people will use the assistant? How long are their documents? What response time is acceptable? What happens during a peak?

A systems analyst can go further and identify where inference sits in the system, what data crosses the boundary, what can be cached and how the application behaves when the model is unavailable.

A developer needs to understand framework compatibility, data types, profiling and resource usage, especially when the team owns the runtime. A solution architect needs enough of all these perspectives to compare deployment options and know when specialist input is necessary.

For a consultant using a managed AI API with a small workload, the detailed GPU architecture may have little immediate value. For a team evaluating private inference, local models, document processing at scale or accelerator portability, these questions become much more relevant.

## Would I recommend taking the exam?

For someone working only with standard business configuration, it would not be my first priority. For someone moving toward enterprise AI architecture, it is a reasonable way to explore a layer of the system that is easy to ignore.

I would not treat the AMD qualification as a reason to select AMD for a project. The right platform depends on model compatibility, performance under representative load, security, operational skills and total cost. AMD, NVIDIA, CPU inference and managed services may all be reasonable options in different situations.

The next step after an introductory certification is to measure a real workload. Even a small experiment comparing prompt length, memory consumption and response time can teach more about a proposed solution than a table of theoretical accelerator specifications.

I have turned that idea into a practical [AI workload assessment skill](/skill-hub/architecture/ai-workload-assessment-working-skill/). It is a method for asking the right questions before committing to a model or an infrastructure decision.

Further reading: [AMD certification program](https://developer.amd.com/rocm-certified/), [AMD's description of the certification](https://www.amd.com/en/developer/resources/technical-articles/2026/announcing-the-rocm-certification-program.html), and [my public credential profile](https://www.credly.com/users/d-kharlanau).
