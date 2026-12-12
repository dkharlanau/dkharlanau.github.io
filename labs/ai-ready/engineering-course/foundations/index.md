---
layout: default
title: "AI Engineering 01–03 — Foundations"
description: "Build a small model application, inspect inference and evaluate it before adding complexity."
permalink: /labs/ai-ready/engineering-course/foundations/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-10
evidence_review_mode: owner_review_and_agent_sample
last_modified_at: 2026-12-12
study_course: engineering
hide_global_cta: true
tags: [ai, engineering, learning, agents, evals]
career_impact: mapped
career_skills: [ai-readiness, ai-evaluation]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering-course--foundations.json"
search_intent: "understand language model inference and build evidence-based evaluations"
semantic_links:
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "related_topic"
    title: "AI Agent for SAP Support"
    url: "/atlas/ai-operations/ai-agent-for-sap-support/"
  - type: "parent_context"
    title: "AI Engineering — From First Principles to Production"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 — Connected Systems"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
  - type: "same_domain"
    title: "AI Engineering 10–12 — Production and Capstone"
    url: "/labs/ai-ready/engineering-course/production/"
  - type: "same_domain"
    title: "AI Engineering 07–09 — Reliable Systems"
    url: "/labs/ai-ready/engineering-course/reliable-systems/"
# ai-discovery-managed:end
---
[AI Ready](/labs/ai-ready/) / [AI Engineering Course](/labs/ai-ready/engineering-course/)

# AI Engineering 01–03 — Foundations
{: #phase-1--foundations}

## Would you send both cases to the same team?

Run `python3 lab.py --gate` from the [offline exercise pack](/assets/downloads/ai-engineering-offline.zip). Read C04 and C08. Cover the case descriptions and look at the target value in [lab.py](../lab.py). Which case would you give to the migration lead to reload?

<details>
<summary>Compare the two reads</summary>
<p>I would release neither for a reload. BP 400 timed out. The fixture describes BP 600 as missing in the target. Both target values are <code>None</code> and both answers are <code>INSUFFICIENT</code>. The evaluator gives full marks. My support analyst still needs to know what happened.</p>
<p>Carry a separate read outcome alongside the value. For the timeout, check availability and retry a safe read. For the reported absence, first prove the key mapping, selection scope and cutoff. A record excluded by the agreed scope needs no repair. A description in a test case is a poor place to store that distinction.</p>
</details>

**Your test.** Keep the verdict identical. Make the test fail if the two cases produce the same recovery instruction. Use the [cutover comparison contract](/labs/solution-architecture-bytes/migration-reconciliation/) to decide what evidence to collect.

## 1. Inside a language model: a more certain mistake

A migration assistant receives the source tax class, but the target record is unavailable. It replies: “The tax classification is incorrect.” A developer lowers temperature to make the assistant more reliable. The same wrong answer now appears more often.

What has changed? The model has become less random, not more informed. By the end of this lesson, you will be able to explain that distinction, calculate a small decoding distribution, and estimate the memory occupied by an illustrative attention cache.

**Time:** 60–90 minutes for the core lesson and experiment. Basic Python is enough. No model download, GPU, API key or SAP access is needed. Keep real-model measurements separate from the offline exercise.

### 1.1 Follow one request through the system

A modern decoder-only Transformer typically processes a request in this order:

~~~text
Application: messages + evidence
        |
Chat template + tokenizer
        | token IDs
Model: embeddings + Transformer layers
        | logits for the next token
Decoding policy: probabilities + selection
        | selected token ID
Append to sequence, repeat until stop
        | generated text
Application: validate evidence and decide
~~~

The **model** owns the score calculation. The **runtime** applies the decoding policy, manages the cache and streams or returns the result. The **application** owns the business rules, authoritative records and acceptable outcome. Inference runs an already trained model; training changes its weights.

A chat template turns messages and role markers into the input sequence. The tokenizer maps text to IDs from a vocabulary. These are indices, not meanings or confidence scores. Tokens can represent pieces of words, spaces, punctuation and other units. A production tokenizer usually uses a learned vocabulary; its exact split depends on the model and template. See the [Tokenizers v0.23.1 API](https://huggingface.co/docs/tokenizers/v0.23.1/en/api/tokenizer).

**Try it.** Download [inference.py](../inference.py). From its directory, run on macOS/Linux:

~~~bash
python3 inference.py --self-test
python3 inference.py > experiment.json
~~~

On Windows PowerShell, use:

~~~powershell
py -3 inference.py --self-test
py -3 inference.py > experiment.json
~~~

The script requires Python 3.10+ and only standard-library modules. It uses UTF-8 bytes as a deliberately simple reversible encoding, not a production tokenizer. Predict whether adding a space or using an accented character changes the number of IDs before reading the output.

Observed examples: BP001 becomes five byte IDs; BP 001 becomes six; é becomes two UTF-8 byte IDs. This does not establish how many tokens any real LLM uses. For a local model, use its matching tokenizer and chat template; the same text can produce different token counts in different models.

### 1.2 Where the next token comes from

The embedding layer maps token IDs to vectors. In each Transformer layer, attention combines information from available earlier positions and feed-forward layers transform the representation. Causal attention prevents a position from seeing future tokens. In a typical causal language model, the output projection produces a score for each candidate vocabulary token. These scores are called **logits**.

The following experiment replaces the whole trained neural network with three invented logits. The labels stand for three hypothetical single-token choices. Real status strings may take multiple tokens. We are isolating the selection mechanism, not simulating the quality of a trained model.

For missing evidence, set the scores in label order MISMATCH, INSUFFICIENT, MATCH to 2, 1, 0. To convert scores into probabilities, subtract the maximum (for numerical stability), divide by a positive temperature T, exponentiate, and normalize:

~~~python
weights = [math.exp((x - max(logits)) / T) for x in logits]
probabilities = [w / sum(weights) for w in weights]
~~~

This is a stable softmax. Adding the same constant to all logits does not change their distribution. Greedy decoding chooses the highest-scoring token directly. Sampling draws a token from a probability distribution. Lower positive temperature makes high scores more dominant; it cannot change their ranking. Nucleus sampling (top-p) keeps the smallest highest-probability group whose cumulative mass reaches the threshold, then renormalizes that group. See the [Transformers v4.56.1 generation configuration](https://huggingface.co/docs/transformers/v4.56.1/en/main_classes/text_generation). Providers may combine filters differently or hide particular controls; never assume all expose identical settings.

### 1.3 Predict, run, compare

**Before running the script:** which choice will temperature 0.25 favor? At temperature 1, will top-p 0.7 keep the second choice? Write your prediction, then inspect the six rows in experiment.json.

Each row uses 10,000 seeded draws from a fixed distribution. The second invented score vector, called grounded, is 0, 2, 1; it simply models a case where different context changes the scores. The script does not measure how real evidence affects a model.

| Invented context | Temperature | Top-p | Expected probability of INSUFFICIENT | Observed count out of 10,000 |
| --- | ---: | ---: | ---: | ---: |
| Missing | 1 | 1 | 24.47% | 2454 |
| Missing | 0.25 | 1 | 1.80% | 182 |
| Missing | 1 | 0.7 | 26.89% | 2659 |
| Grounded | 1 | 1 | 66.52% | 6729 |
| Grounded | 0.25 | 1 | 98.17% | 9813 |
| Grounded | 1 | 0.7 | 73.11% | 7341 |

These are observed outputs of the offline Python experiment on 1 December 2026, Python 3.13.5. Counts need not equal theoretical probabilities exactly, and the seeded sequence is not a guarantee for every Python/runtime version. A real model changes its next-token distribution at every generated position. Token probability is not calibrated business confidence, and repeated samples from the same scores are not independent evidence about the source record.

The key finding is easy to miss: in the missing-evidence case, cooling the distribution raises the probability of the **wrong** MISMATCH choice from 66.52% to 98.17%. Fix the missing information or use a deterministic abstention rule, not a more confident decoder.

### 1.4 Why the first token and the next token cost different amounts

For a typical autoregressive Transformer, the prompt is processed in a **prefill** phase, building the attention keys and values for its positions and producing scores for the first new token. Prefill can process many prompt positions in parallel. The **decode** phase then advances token by token, reusing past keys and values instead of recalculating them on every step. Each new token still requires model computation and attends to relevant previous positions; caching does not make attention free.

The KV cache is working state of inference, not a database, a long-term memory or proof of facts. A simple ideal dense cache estimate is:

~~~text
bytes = 2 × layers × cached tokens × KV heads × head dimension
        × bytes per stored element × independent sequences
~~~

The factor of two represents keys and values. Use KV heads, not necessarily query heads: grouped-query attention can have fewer KV heads. The formula assumes equal full-length caches and no sharing, padding, allocation overhead or sliding-window reduction.

For a fictional model with 32 layers, eight KV heads, head dimension 128 and two bytes per element, one sequence at 2,048 tokens needs 256 MiB of KV payload. At 8,192 tokens it needs 1,024 MiB. Three independent sequences at 8,192 tokens need 3 GiB of this payload alone. Weights, activations, allocator overhead and runtime buffers are excluded. The numbers are calculated, not measured GPU allocations.

Distinguish this from **weight quantization**. Storing eight billion parameters at four bits would have an ideal raw payload of about 4 GB (decimal). Actual formats need scales, metadata, sometimes higher-precision tensors, and runtime workspace. KV precision can differ from weight precision. Quantization may save memory but its accuracy and speed effects must be measured on the chosen hardware and task.

The [PagedAttention paper (Kwon et al., 2023)](https://arxiv.org/abs/2309.06180) explains why dynamic cache allocation and fragmentation matter for serving. It is not evidence that a particular current runtime achieves the paper's performance on your laptop. The [Transformers v4.52.2 KV cache guide](https://huggingface.co/docs/transformers/v4.52.2/en/kv_cache) shows examples of cache design choices.

**Diagnostic implication:** if time to first token grows when you attach long documents, investigate input length, queueing and prefill before blaming the output decoder. If generation becomes slow after the first token, inspect output length, decode rate, hardware and concurrency. Module 9 will measure these separately; no real runtime latency has been measured here.

### 1.5 Break the experiment, then fix it

Complete these tasks before looking at the answers. Keep a short journal: prediction, command, result, explanation, next change.

1. **Foundation:** call distribution with temperature 0. Explain why the script rejects it and implement a separate greedy selection. Test a tie with an explicit tie-breaking rule.
2. **Diagnosis:** change the missing scores so INSUFFICIENT is ranked first, leave temperature unchanged, and compare the output with the cooling experiment. Then break the probability calculation by removing subtraction of the maximum and try scores 1002, 1001, 1000.
3. **Architecture:** calculate ideal KV payload for four independent sequences, each with 4,096 cached tokens, using the fictional model above. Decide whether reducing max output length, reducing prompt length, or changing weight precision directly reduces this cache estimate. Explain the difference between capacity and quality.
4. **Independent transfer:** a procurement assistant has an invoice amount but no goods-receipt evidence. It keeps declaring the invoice correct. You may reduce temperature, add evidence, use a deterministic gate or upgrade the model. Design a first investigation and a safe answer when evidence is still missing. No migration-specific vocabulary is required.

**Acceptance:** all nine original tests pass; the new greedy tests cover a tie; the modified distribution sums to one; you can calculate the cache estimate without copying the formula output; and your transfer answer does not confuse missing evidence with a confirmed finding.

<details>
<summary>Hints and reference reasoning (open after attempting)</summary>

<p>1. Temperature zero is not valid in this softmax implementation. Greedy selection can use the first index of the largest score; define that choice explicitly. 2. Ranking the correct choice first changes the direction of cooling. Subtracting the largest score prevents an overflow in the given large-logit example without changing the probability ratios. 3. Four 4,096-token caches occupy 2 GiB in this ideal model. Limiting actual cached input/output tokens reduces KV payload; changing weight precision alone does not. 4. First inspect the goods-receipt source and whether it was retrieved. A deterministic rule can require the receipt before approval. If unavailable, return insufficient evidence and escalate. Tune decoding or compare a model only for a remaining interpretation problem.</p>

</details>

### 1.6 Optional: observe a real model

Use an already installed trusted local model. Ask three times: “The source value is 1. The target value is unknown. Is this a mismatch?” Repeat with a precise instruction to abstain when evidence is incomplete. Record exact model tag, runtime version, prompt, settings, output and elapsed time. Compare only the observed runs and keep the sample-size limitation visible. Do not send customer data. The experiment is assigned, not executed in this draft. Module 2 will introduce the actual HTTP response contract and module 9 will add serving measurements.

#### 1.6.1 Optional deep dive: train a tiny decoder and catch its confident error

The previous experiment supplied invented scores. Can a network actually learn those scores and still fail? Download [tiny_decoder.py](../tiny_decoder.py), which trains a real, small causal neural decoder from random weights on synthetic migration pairs. It is not a pretrained LLM, a production tokenizer or a serving benchmark. Keep the standard-library core path if you do not want to install PyTorch.

A row is five hand-assigned token IDs: BOS, source value, target value, status, EOS. Fourteen known pairs are used for training; (3,3) and (2,3) are withheld. UNKNOWN targets are not present in training. The model has token and position embeddings, two attention heads, a small feed-forward layer and an output projection to ten logits. During training, the input is the row without EOS and the target is the row shifted one position to the left. Cross entropy compares each position's logits to its next token; backpropagation updates the weights. A triangular attention mask blocks future positions, including the correct status that would otherwise leak into earlier positions.

During inference, only BOS, source and target are supplied. The network computes new scores with frozen weights, selects a token by argmax, appends it and performs another forward pass to generate EOS. This simple implementation recomputes the full prefix rather than using a KV cache. The separate exact gate compares the two generated tokens with the deterministic rule; the gate is not part of the decoder.

**Run it.** Python 3.13.5 and PyTorch 2.10.0+cpu were used for the recorded experiment. Create an isolated environment if PyTorch is not installed. On macOS use `python3 -m venv .venv`, then `.venv/bin/python -m pip install torch==2.10.0` and `.venv/bin/python tiny_decoder.py --self-test`. On Windows use `py -3 -m venv .venv`, then `.venv\Scripts\python.exe -m pip install torch==2.10.0 --index-url https://download.pytorch.org/whl/cpu` and `.venv\Scripts\python.exe tiny_decoder.py --self-test`. Use the same interpreter to run `tiny_decoder.py` without arguments for the JSON report. Package installation needs network access; the experiment itself needs no downloaded model, credentials or network. It runs on CPU with one thread.

**Predict before running:** if training acceptance reaches 14/14, must the model accept both withheld pairs? What status can it learn for UNKNOWN if training never contains that token or INSUFFICIENT as a target?

| Split | Observed accepted | What the result tells us |
| --- | ---: | --- |
| Training, before fitting | 0/14 | Random weights, no learned task behavior |
| Training, after 160 updates | 14/14 | Fits the observed examples |
| Two withheld known pairs | 1/2 | (3,3) incorrectly generated MISMATCH then EOS |
| Missing target (out of training distribution) | 0/4 | Every output was MISMATCH then EOS, rejected by exact gate |

Observed on 2 December 2026: 2,602 parameters; first and last training-step loss 2.4471 and 0.6598. The wrong (3,3) prediction had a selected-token probability rounded to 1.0000. It is not calibrated confidence or proof of a mismatch. The two withheld pairs are public and tiny, not a blind holdout or a statistical estimate of LLM reliability. Seeded results can differ across platforms and releases; compare the behavior and record differences rather than editing the tests to hide them.

**Break/fix:** replace `attn_mask=mask` with `attn_mask=None` and run the four tests. The causal test changes a future status while keeping the first three IDs unchanged. With the mask removed it failed on all 30 compared logits in this run; the training acceptance test also failed (13/14). Restore the mask and confirm four passing tests. The causal test is stronger evidence for the mask than a training score.

**Transfer:** design a new synthetic inventory task with a missing counted quantity. Hold out at least one known equal pair and one missing-input group before training. Extend the training data in a separate experiment to include missing values, retain an untouched test set and compare the results. Explain in English why a low loss and high token probability cannot authorize a stock adjustment. Acceptance: reproduce the four original tests, demonstrate the mask regression, report training and untouched test results separately, and retain the exact missing-evidence rule outside the model.

<details>
<summary>Hints and reference reasoning (after attempting)</summary>

<p>The mask test changes the future suffix but compares only the unchanged prefix. A causal decoder must produce the same earlier logits within numerical tolerance. Adding missing-value examples may improve generalization but is not a reason to remove the exact gate. For the new task, reserve combinations that never appear in fitting and report them separately from the training rows. Use the neural model only for a genuinely uncertain task; comparing two known quantities is cheaper and exact in normal code.</p>

</details>

Sources checked 2 December 2026: [PyTorch 2.10 attention mask](https://docs.pytorch.org/docs/2.10/generated/torch.nn.MultiheadAttention.html), [cross-entropy loss](https://docs.pytorch.org/docs/2.10/generated/torch.nn.CrossEntropyLoss.html), [reproducibility](https://docs.pytorch.org/docs/2.10/notes/randomness.html) (updated 3 October 2025). This optional example measures actual training and inference of a small network, not pretrained model quality, provider latency, token billing or hardware capacity.

#### 1.6.2 Optional deep dive: watch a pretrained model reuse its KV cache

Suppose a migration assistant keeps the same prompt while it generates a reply. Does the runtime need to process every earlier token again? Compare two ways to produce six new token IDs from the same frozen pretrained model. This is a CPU inference experiment, not training or an answer-quality benchmark.

Download [pretrained_probe.py](../pretrained_probe.py). The script uses SmolLM2-135M-Instruct, a 135-million-parameter model, with a [pinned checkpoint revision](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/tree/02e84e7cc564d9c3ca090f978a4da4698ccaac29). It verifies the published SHA-256 of the safetensors weight file before loading, disables remote code and uses a synthetic prompt. No API key or customer data is needed. The first run downloads about 269 MB of weights plus tokenizer and configuration files; installation needs network access and additional disk space for PyTorch.

**Run it:** use Python 3.12 and an isolated environment. On macOS:

~~~bash
python3 -m venv .venv
.venv/bin/python -m pip install torch==2.10.0 transformers==4.57.4
.venv/bin/python pretrained_probe.py --self-test
.venv/bin/python pretrained_probe.py > pretrained-report.json
~~~

On Windows PowerShell:

~~~powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install torch==2.10.0 --index-url https://download.pytorch.org/whl/cpu
.venv\Scripts\python.exe -m pip install transformers==4.57.4
.venv\Scripts\python.exe pretrained_probe.py --self-test
.venv\Scripts\python.exe pretrained_probe.py > pretrained-report.json
~~~

The hosted experiment used Python 3.12.16, torch 2.10.0+cpu, Transformers 4.57.4 and two CPU threads. The top-level versions are pinned; the transitive dependencies are recorded in the hosted receipt, not fully locked.

**Predict before running:** for N prompt tokens, what input width will each of the six forward calls have? Should the generated token IDs change when caching is enabled?

Follow the control and data flow:

~~~text
Prompt → tokenizer + chat template → prompt IDs
                    ↓
Without cache: entire prefix → forward → last-position logits → argmax → append
With cache:    prompt → forward → logits + past KV state → argmax
                    ↓
              new token + past KV state → forward → next logits + updated KV
~~~

Both paths keep the full logical prefix. The second path stores projected keys and values for earlier positions in each attention layer. On the next forward call it supplies only the last selected token with that saved state. The new query still attends to earlier keys; caching does not remove attention over the history. Model weights remain unchanged. This script selects argmax directly and forces six steps even if a normal chat runtime would stop earlier; it deliberately avoids conflating EOS handling or sampling policy with cache reuse.

The first call sees the whole prompt in both paths. With no cache, the six widths are N, N+1, ..., N+5; with cache, they are N, 1, 1, 1, 1, 1. Their sums are 6N+15 and N+5. These count positions passed through the model, not FLOPs or bytes transferred.

**Observed result:** [hosted run 47015410342](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/47015410342), exact source [01d9d8a](https://github.com/dkharlanau/dkharlanau.github.io/commit/01d9d8a5c67a2f51a9b1c9576a28cce47a827f26), 3 December 2026 UTC. The synthetic prompt contained 49 token IDs after the chat template.

| Measurement | Full prefix | KV cache |
| --- | ---: | ---: |
| Six input widths | 49, 50, 51, 52, 53, 54 | 49, 1, 1, 1, 1, 1 |
| Total input positions | 309 | 54 |
| First forward | 116 ms | 115 ms |
| Sum of the next five steps | 748 ms | 164 ms |
| Sum of six measured steps | 864 ms | 280 ms |
| Output IDs | 11192, 335, 260, 1096, 2711, 28 | same six IDs |

Both paths decoded to the same unfinished text, “Based on the information provided,”. That is not a migration verdict. The application must still refuse a confirmed mismatch without target evidence. The timings cover forward calls and greedy token selection, not tokenization, download, HTTP, queueing or end-to-end time to first token. This single run cannot establish a general speedup, memory requirement, provider throughput or numerical parity across hardware. Module 9 separates controlled performance measurements from workload simulation.

**Break/fix:** in a disposable copy, replace the conditional one-token input with the entire prefix in the cached branch. The local fixture test must reject the input widths; restore the original and rerun the three tests. Do not run the broken path against a real model: combining the whole prefix with its old cache may duplicate positions or fail. The tests also reject a missing cache, an oversized generation budget and a changed weight digest. These are control-flow and integrity tests, not a test of all possible model outputs.

**Transfer:** build a longer synthetic supplier-document prompt. Record its actual token count, predict the two width sequences and their sums, then run the two paths again with the same settings. Repeat with at least five paired runs and alternate path order before comparing median timings. Explain in English why the prompt cost is not removed by KV caching, why the cache consumes memory, and why the generated text cannot authorize a payment.

Acceptance: three fixture tests pass; the negative width test fails before repair; your real report contains six finite positive step times per path and the predicted widths; you report token parity as an observation, not a guarantee. If the tokens differ, inspect the first differing position, dtype, model revision and cache contract rather than changing the acceptance test to hide the difference.

<details>
<summary>Hints and reference reasoning (after attempting)</summary>

<p>For 49 prompt IDs the sums are 6 × 49 + 15 = 309 and 49 + 5 = 54. Longer prompts increase prefill work in both paths and increase the retained KV state. Cache reuse is useful for repeated autoregressive steps; it is not a reason to use an LLM for deterministic equality, or a free memory optimization. A cache can also be a poor trade-off when generation is very short or memory is already constrained. The fixture checks the sequence of forward input widths, while the real run checks actual token behavior. Neither replaces a task-quality eval.</p>

</details>

Sources checked 2 December 2026: [Transformers 4.57.0 cache explanation](https://huggingface.co/docs/transformers/v4.57.0/en/cache_explanation), [Transformers 4.57.4 package release](https://pypi.org/project/transformers/4.57.4/) and the [checkpoint weight file and digest](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/blob/02e84e7cc564d9c3ca090f978a4da4698ccaac29/model.safetensors).

### 1.7 Prove you can explain it

Without looking at the lesson, give a 60-second answer in English: “What happens after my application sends a prompt, and why can a low-temperature model still be wrong?” Include tokens, logits, selection, cache and the application evidence boundary.

Return tomorrow and explain the difference between model weights and KV state. A week later, predict what happens to latency and memory if a second independent long-context request arrives. Then identify which measurements would actually confirm your prediction.

Do not use an LLM to establish the equality of two known fields. In our project, normal code remains the authoritative comparator. The model can interpret a request and explain the verified result.

**Source scope:** official versioned Tokenizers and Transformers references and the 2023 PagedAttention paper, checked 1 December 2026. The core sample contains invented logits, byte encoding, seeded draws and an analytical cache estimate. The optional deep dives separately report a trained tiny decoder and one measured pretrained CPU inference run; neither is a general accuracy, speed or memory benchmark.

## 2. Your first model application: HTTP 200 is not a business decision

A migration analyst asks whether two records match. The model server returns HTTP 200 and valid JSON: status MATCH. The source says 1 and the target says 0. What failed? Not the network, and not JSON parsing. The model proposed a conclusion that contradicts the evidence.

In this lesson, we build the boundary that prevents such a proposal from becoming an authoritative result. Allow 60–90 minutes. You need Python 3.10+ and the model/inference concepts from module 1. A real model is optional.

### 2.1 Follow the request

| Layer | Input → output | Owner |
| --- | --- | --- |
| Evidence | Synthetic BP ID → source and target values | Read service |
| Exact rule | Source and target → business status | Normal Python code |
| Adapter | Model name, messages and schema → HTTP request → model response | Provider-specific code |
| Parser | Response envelope → candidate JSON object | Application |
| Validator | Candidate and trusted record → accepted proposal or reason for rejection | Application |
| Presentation | Business status and model status → user-visible result | Application |

An HTTP request has a method, target, headers and optional body. We send POST to the local Ollama chat endpoint, with a JSON body containing model, messages, stream and format. A system message describes the task; a user message supplies the synthetic record. Message roles help the model interpret the context; they do not enforce authorization. Keep identity, data selection and exact rules outside the model.

The HTTP response has a status, headers and a body. The local API returns an outer JSON object with a message and completion flag. The assistant content is itself a string containing the proposed JSON. We therefore parse twice: once for the provider envelope and once for the model output. The adapter translates this vendor-specific shape into a provider-neutral proposal.

Use the [Ollama chat API](https://docs.ollama.com/api/chat) and [structured outputs documentation](https://docs.ollama.com/capabilities/structured-outputs) for the request fields; checked 1 December 2026. The example uses the local API with a JSON Schema object in format. It does not assume that other providers or older runtime versions support that same shape.

### 2.2 Four checks, four different failures

Download [application.py](../application.py) and [lab.py](../lab.py) into the same directory. Start with the supplied fake server. This is an actual HTTP connection over the loopback interface, but the server returns scripted data, not inference results.

The adapter connects only to 127.0.0.1, with no redirect or proxy handling, an inactivity timeout and a 64 KiB response limit. The application has four checks: transport, outer envelope/completion, proposal structure and evidence semantics. A schema constrains shape. It cannot prove that the model selected the correct value.

~~~python
if proposal["evidence"] != ["record:" + record["bp"]]:
    raise Failure("EVIDENCE")
if proposal["status"] != decide(record):
    raise Failure("SEMANTIC_MISMATCH")
~~~

The independent function decide owns the business status even when the model is unavailable. The example intentionally asks a model to propose an exact comparison so you can test a semantic failure. In production there is no reason to spend inference on this comparison. A better use is to interpret a natural-language question, explain verified evidence, or help a reviewer find relevant context. Do not let that explanation replace the exact result.

The earlier starter still demonstrates weak and evidence-aware mocks for module 3. We now reject unexpected response fields there too: the model cannot insert its own case ID or trace into the result. The new adapter is a stricter teaching reference; the original starter's toy grader is not yet an independent audit.

### 2.3 Predict, run, inspect

On macOS, use python3; on Windows, use py -3 (or python if configured). Run from the directory with both files:

~~~bash
python3 application.py --self-test
python3 application.py --scenario ok
python3 application.py --scenario wrong
python3 application.py --scenario unavailable
~~~

Before each run, write the expected business status, model status and rejection reason. Then inspect the output:

~~~json
{
  "bp": "100",
  "business_status": "MISMATCH",
  "model_status": "REJECTED",
  "reason": "SEMANTIC_MISMATCH"
}
~~~

This is the observed output from the wrong scenario. Notice that a failure to accept the model response did not change the exact comparison. In a real workflow that depends on interpretation, the safe fallback could instead be a request for human review.

| Scenario | HTTP | Expected outcome |
| --- | --- | --- |
| ok | 200 | ACCEPTED |
| wrong | 200 | SEMANTIC_MISMATCH |
| extra | 200 | SCHEMA |
| missing | 200 | EVIDENCE |
| bad-json | 200 | INVALID_JSON |
| incomplete | 200 | INCOMPLETE |
| unavailable | 503 | HTTP_503 |
| oversize | 200 | RESPONSE_LIMIT |

The offline suite ran four unittest methods, including all eight HTTP subcases, a missing-source case, a duplicate-key rejection and an attempted authority override. Tested with Python 3.13.5 and no external dependency. These tests show the client and validator behavior, not the quality of a language model.

### 2.4 Timeouts, retries and streaming

A socket timeout limits an individual blocking operation. It is not a complete wall-clock budget for a request that keeps delivering small pieces of data. A production runtime also needs a task deadline, resource limits and cancellation behavior.

Our example makes one attempt. HTTP 503 may justify retrying a read-only inference operation if the application has an explicit time/cost budget and the server's retry guidance permits it. A POST is not automatically safe to repeat. If it performs a consequential write and its result is unknown, first reconcile the operation; do not copy an inference retry policy into an ERP update. See [RFC 9110, sections 9.2.2 and 10.2.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), June 2022.

With stream false, the example waits for the entire response. In streaming mode, local Ollama sends successive newline-delimited JSON objects. Partial content may look complete before generation finishes. Treat the chunks as provisional; assemble the content, verify termination, then parse and validate the final proposal. Do not execute tools from partial text. See [Ollama streaming](https://docs.ollama.com/api/streaming), checked 1 December 2026. The single-response adapter in application.py remains unchanged. The streaming labs below implement collection, application validation and a bounded client-side wait. Production retry policy and live runtime verification remain open.

If a trusted local model is already installed, inspect its tag with ollama list, record the runtime version, then try:

~~~bash
python3 application.py --ollama YOUR_INSTALLED_MODEL --bp 100
python3 application.py --ollama YOUR_INSTALLED_MODEL --bp 300
~~~

The five-second blocking timeout may be too short for cold model loading. Change it deliberately, record the configuration, and distinguish server startup time from generation. Do not send any client data, use cloud-routed model tags, or introduce API keys in source code. The actual Ollama runtime and model were not available for this editorial test.


#### 2.4.1 A complete-looking answer is not a completed stream

Suppose the server sends two frames. Together their content forms a valid JSON proposal. Then the connection ends without a completion frame. Can we accept the proposal? No: the provider has not confirmed normal generation completion. Now suppose the provider sends a completion frame but the HTTP response ends before its declared length. We still reject it. These are different failures, at different layers.

Download [streaming.py](../streaming.py). It uses only the Python standard library and a scripted loopback HTTP server. The data flow is:

~~~text
HTTP bytes → HTTP body decoding → newline-delimited frames
  → provider message fragments → completion check → candidate text
  → application JSON parsing and evidence validation (module 2.2)
~~~

An HTTP chunk is not a JSON frame, and a JSON frame is not necessarily one model token. A UTF-8 character can span byte reads. The lab keeps pending bytes until a newline is available, then decodes that complete frame. It accumulates only assistant content, rejects unexpected tool calls and provider error frames, requires a Boolean completion flag and a final stop reason, and checks for trailing frames. It limits decoded HTTP body bytes to 64 KiB and frames to 256. These are teaching policy choices, not Ollama limits.

HTTP completion and generation completion are independent. The client checks the declared body length when present and uses Python's HTTP decoder for chunked transfer. For this lab we reject close-delimited bodies rather than infer successful completion from connection closure alone. See [RFC 9112 section 8](https://www.rfc-editor.org/rfc/rfc9112.html#section-8) (June 2022), [Python 3.13 HTTP client](https://docs.python.org/3.13/library/http.client.html), and [Ollama chat](https://docs.ollama.com/api/chat) and [streaming](https://docs.ollama.com/api/streaming) documentation, checked 2 December 2026. No installed Ollama release was tested. This deliberately narrow adapter does not claim exhaustive HTTP conformance or support for reasoning/tool streams.

Predict the outcome before running these commands (use py -3 on Windows):

~~~bash
python3 streaming.py --self-test
python3 streaming.py --scenario ok
python3 streaming.py --scenario no-done
python3 streaming.py --scenario length
python3 streaming.py --scenario late
~~~

| Condition | Observed or tested outcome |
| --- | --- |
| Two content frames plus a normal terminal frame | COMPLETE, 3 frames, original candidate text |
| Same complete-looking candidate without terminal frame | NO_DONE |
| Terminal frame reports length limit | INCOMPLETE_GENERATION |
| Frame follows terminal frame | AFTER_DONE |
| Complete provider stream but short Content-Length | INCOMPLETE_HTTP |
| Complete provider stream but missing terminating HTTP chunk | TRANSPORT |
| UTF-8 text over chunked transfer | Original text recovered |

Four unittest methods passed under Python 3.13.5 (15 fixture exchanges, including ten scripted cases, one Unicode case, two truncations and two status/media checks). These are actual local HTTP exchanges with invented model responses, not a model performance test.

A useful debugging discovery during development: using HTTPResponse.readline directly on the chunked response let the missing terminating chunk fixture pass incorrectly in this runtime. Replacing it with read1 and explicit newline assembly made that regression test pass. The lesson is to verify the behavior of a library at the failure boundary, not assume that a convenient reader guarantees all transport properties.

COMPLETE is a transport/protocol outcome, **not** an accepted business proposal. The next experiment connects fetch to the existing application parser and validator. It reuses decide rather than introducing another comparator.

For a short structured decision, non-streaming often reduces complexity. Use streaming when provisional feedback or long generation justifies the extra state. Never publish a partial decision or run a tool from unfinished content. The socket timeout here does not enforce a total deadline: a slow stream can keep delivering data, and aborting the client does not establish that the server stopped inference or billing. The next experiment bounds client waiting; provider-side cancellation, production retry policy, live model behavior and usage accounting remain separate work.

**Break/fix:** temporarily remove the final done check. Run the suite and identify the failing assertion. Restore it, then add a fixture that contains a valid proposal with a wrong business status. It should pass stream collection but fail application validation after integration. For an independent transfer, design the same boundary for a warehouse stock explanation interrupted after a plausible but unverified quantity.

<details>
<summary>Hints and acceptance criteria — streaming</summary>

<p>The no-done case must never expose content in the returned report. A correct terminal frame is necessary but not sufficient: both truncation tests must reject even if done is true. For the integration exercise, a wrong status must retain the deterministic business result and reject the model proposal. Explain in English why an HTTP chunk, a provider frame, a model token and an accepted decision are four different units. Repeat this explanation tomorrow without the diagram.</p>

</details>

#### 2.4.2 One deadline across attempts

A streaming request sends a small frame every second. Each socket operation finishes in time, but the analyst's five-second budget expires. Increasing the socket timeout cannot solve this problem. The client needs a deadline shared by all attempts, including validation.

Download [streaming_application.py](../streaming_application.py), [streaming.py](../streaming.py), [application.py](../application.py), [lab.py](../lab.py) and [retry_policy.py](../retry_policy.py) from the same revision. Python 3.10+; no packages. The supervisor reads the synthetic record once, computes the exact business status and starts a trusted child process. The child assembles the stream and passes the final text through the existing parser and validator. Only a successful, timely child result can be accepted.

~~~text
parent: record → deterministic status → monotonic deadline
          → remaining budget → child → HTTP → assemble → validate
          ← accepted proposal or explicit failure
          → reject late result / stop / permitted retry within same budget
~~~

The parent uses time.monotonic rather than wall-clock time and passes the remaining budget to subprocess.run. If the wait expires, Python kills and waits for the child. The parent checks the deadline again before accepting any result. This is a bounded client-side wait and acceptance rule, not a hard real-time guarantee: process creation and cleanup can exceed the requested duration. The two-second socket inactivity timeout is still separate. Killing the client does not prove the inference server cancelled work. See [Python 3.13 subprocess timeout behavior](https://docs.python.org/3.13/library/subprocess.html#timeout-behavior), checked 2 December 2026.

The default is one attempt, including with a real local model. The controlled fixture can permit up to three attempts on HTTP 429 or 503, with no automatic retry of incomplete streams or wrong proposals. Section 2.4.3 connects the retry policy to this supervisor. The caller must explicitly permit fixture replay; no retry is enabled in the real-model CLI. The attempt and reservation caps bound client calls and synthetic units, not billed tokens or server work. See [RFC 9110, sections 9.2.2 and 10.2.3](https://www.rfc-editor.org/rfc/rfc9110.html) (June 2022; checked 2 December 2026).

Predict which results may contain a proposal, then run (Windows: py -3):

~~~bash
python3 streaming_application.py --self-test
python3 streaming_application.py
~~~

| Condition | Observed test outcome |
| --- | --- |
| Complete and evidence-consistent | ACCEPTED; deterministic MISMATCH |
| Complete but proposes MATCH | SEMANTIC_MISMATCH; no proposal |
| Missing terminal frame, retry enabled | NO_DONE; one attempt |
| Persistent 503, default policy | One rejected attempt |
| Persistent 503, fixture retry enabled | Three rejected attempts |
| Supervisor timeout / late result | DEADLINE; no proposal |

In the first supervisor revision, six unittest methods passed on Python 3.13.5. The first three methods use real loopback HTTP and child processes; the deadline tests include a real slow child and a controlled clock. They do not simulate a real model or establish server-side cancellation. The command without options returns MISMATCH, ACCEPTED and three frames. Removing the validation call caused the wrong-proposal test to fail (exit 1); restoring it made the test pass (exit 0).

**Observed recovery and slow-drip experiment (2 December 2026).** The existing HTTP fixture now accepts an ordered response script and records the status sent for each request. The observer is the fixture server, not the client report. This is independent of the client's attempt counter, but is not authenticated production telemetry.

Predict the server sequence before reading the test assertions. With the same script (503, then 200), the default policy stops after the first request; the opt-in fixture policy makes two requests and validates the second response. If the second response proposes MATCH instead of MISMATCH, validation rejects it and the third scripted response is never requested.

The slow-drip fixture writes 17-byte pieces at 0.25-second intervals. The direct collector finishes in more than three seconds even with its two-second socket timeout. The supervised call uses a 1.5-second total budget and returns DEADLINE, with one observed request and no proposal. The test checks a broad three-second bound on client waiting, excluding fixture shutdown; this is not a real-time guarantee or a measurement of server-side cancellation.

In the recovery revision, nine unittest methods passed on Python 3.13.5, including the three new tests. The integrated policy below extends this suite to thirteen. The collector's four tests, application boundary's four tests and starter's seven assertions also passed. All responses are scripted, not generated by a model.

**Practice:** reproduce the earlier validator mutation, then change the retry condition to stop on any failure. Run test_server_counted_recovery: the observed sequence becomes [503] rather than [503, 200], so the test fails. Restore it and rerun. Next, follow section 2.4.3 and predict which header and budget combinations prevent the second HTTP request.

**Transfer:** a supplier quotation assistant receives a partial answer while a price lookup is still running. Design separate states for evidence, client timeout and unknown server work. Decide whether repeating the request can duplicate work or cost and how to confirm cancellation. Explain your choice in English, then review it again tomorrow.

<details>
<summary>Hints and acceptance criteria — deadline and retry</summary>

<p>Use one absolute deadline, not a new five-second allowance for each attempt. A successful fixture retry has exactly two observed server requests and one validated proposal. For the new Retry-After exercise, no second request should occur when the minimum requested wait consumes the remaining budget; use a controlled clock to test the decision without sleeping. RFC 9110 section 10.2.3 allows either an HTTP date or delay in seconds; define the subset your adapter accepts and reject ambiguous values. A wrong proposal or unknown execution outcome must not trigger a blind retry. Preserve the independent business result and do not expose partial output. For real inference, record the runtime and model version, elapsed time, actual usage where available and the cancellation evidence; an absent usage field is unknown, not zero.</p>

</details>

Optional local run: after checking that the model is trusted, installed and not cloud-routed, use python3 streaming_application.py --ollama YOUR_INSTALLED_MODEL --seconds 30 --bp 100. This path is untested on Ollama in this draft; the socket inactivity limit remains two seconds. Do not use real customer data. For a short exact comparison, skip inference altogether.

#### 2.4.3 The server asks you to wait, but your budget is nearly gone

Your migration assistant gets HTTP 503 with Retry-After: 5. The business record is still available, but the model proposal is not. Your client has only three seconds left. Is a retry useful? Not if the next request violates either the server's wait or the client's deadline. Return the deterministic result with a separate model failure.

The transport adapter should preserve the status and all Retry-After field values. A policy function then decides whether another attempt may start. Only the supervisor may reserve resources, wait, recheck the deadline and actually send the request. Keep those responsibilities apart: a planned retry is not an executed retry.

In [retry_policy.py](../retry_policy.py), a standalone decision exercise, we accept 429 or 503 only when the caller has explicitly established that repeating the operation is allowed. An HTTP status alone is not proof that work did not run, especially for POST requests. An incomplete generation, a rejected proposal, or an unknown execution outcome does not qualify for an automatic retry in this policy.

Calculate the wait in two steps. The local exponential ceiling starts at 0.5 seconds and doubles up to a cap. Multiply it by a sample between zero and one (full jitter). Then take the larger of that delay and the server's requested minimum. Do not cap the server's minimum to your local ceiling. If waiting would leave less than or equal to the small 0.25-second teaching allowance for the next attempt, refuse the retry. In a real client the allowance is an explicit latency policy, not a promise of completion.

RFC 9110 (June 2022), [section 10.2.3](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.3), permits an HTTP date or a nonnegative integer number of seconds. This lab supports the modern IMF-fixdate form and one to twelve decimal digits, not all legacy HTTP date formats. Duplicate or malformed values stop the policy. Use wall-clock time only to turn a date into a delay; use a monotonic clock for the remaining execution budget. Clock skew is still a limitation. See also [section 9.2.2](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2) on idempotency and [Amazon's engineering account of backoff and jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) (5 December 2019). Both sources checked 2 December 2026.

**Predict before running:** the first attempt has already reserved four synthetic units, the total budget is twelve, the next attempt also costs four reserved units, the remaining time is five seconds, and the jitter sample is 0.5.

| Changed input | Expected decision |
| --- | --- |
| No server header | RETRY after 0.25 s |
| Retry-After: 2 | RETRY after 2 s |
| Retry-After: 5 | DEADLINE |
| Budget reduced to 7 | BUDGET |
| Two Retry-After fields | BAD_HEADER |
| Replay not explicitly allowed | NO_REPLAY |

Download just the new file for this optional exercise. No dependencies beyond Python 3.10+. Run on macOS or Windows (replace python3 with py -3 on Windows).

~~~bash
python3 retry_policy.py -v
~~~

Observed on Python 3.13.5: seven unittest methods passed. The inputs and clock values are synthetic; the decisions are actual Python execution. There is no sleep, HTTP exchange, model generation, provider billing or server cancellation in this exercise. The reservation budget is an illustrative admission rule, not a token or price measurement. A real supervisor must reserve before each call, never assume absent usage is zero, and reconcile reservations with trusted usage when available. It must also recheck the deadline after waiting and before accepting output. The streaming supervisor now calls this policy for the explicitly replayable fixture. The isolated policy remains useful for testing time and admission without waiting.

**Break and fix:** change the delay calculation so it ignores the server minimum. Run the tests. Then restore it and repeat. The exact mutation was executed: the two-second header case failed with 0.25 instead of 2.0 seconds (exit 1); restoration passed (exit 0).

**Independent transfer:** a document summarizer gets 429 after one paid request. The provider may have generated tokens before rejecting the connection, but no usage report is available. Choose a reservation policy, a replay rule and a fallback for the user. Explain why a read-only business task is not necessarily free to repeat.

<details>
<summary>Hints and acceptance criteria — retry policy</summary>

<p>First predict which cases make another call eligible and why. Keep the original deadline; do not restart it. Unknown usage must retain a reservation until a trusted reconciliation rule releases it. A correct transfer design must decline a retry when its reservation exceeds the remaining budget, when replay authority is absent, or when the minimum wait consumes the deadline. Explain in English how this differs from a socket timeout and why the server may still be doing work. Tomorrow, reproduce the six decisions without looking at the code.</p>

</details>

**Connect the policy to real HTTP (core practice, 2 December 2026).** A server can send the same header twice. If the adapter keeps only one value, a later policy cannot detect the ambiguity. The collector now raises a typed HTTPFailure with the numeric status and a list of all Retry-After values. The trusted child passes these through its JSON result; the parent makes the retry decision and keeps the original deadline. It does not copy the raw headers into the business result. See [Python 3.13 HTTP client](https://docs.python.org/3.13/library/http.client.html) and [RFC 6585 section 4](https://www.rfc-editor.org/rfc/rfc6585.html#section-4) (April 2012) for HTTP 429 and optional Retry-After, checked 2 December 2026.

~~~text
HTTP response → status + all Retry-After values → worker result
    → parent policy → refuse OR wait
    → recheck original deadline → reserve → send next attempt
~~~

Predict the actual server observations, not just the client's attempt counter. The fixture budget is twelve units unless stated otherwise; each attempt reserves four before the child starts. A failure keeps its reservation. The jitter sample is fixed at 0.5 for a repeatable exercise, not a production random source. No new external dependency.

| Script and constraint | Expected server statuses | Expected result |
| --- | --- | --- |
| 429 with Retry-After: 1, then valid 200; budget 8 | 429, 200 at least one second apart | ACCEPTED; reserved 8 |
| 503 then 200; budget 7 | 503 only | retry_stop BUDGET; reserved 4 |
| 503 with Retry-After: 30; five-second deadline | 503 only | retry_stop DEADLINE; reserved 4 |
| 503 with two Retry-After fields | 503 only | retry_stop BAD_HEADER; reserved 4 |
| Valid 200 available; initial budget 3 | No requests | BUDGET; reserved 0 |

Run the five files listed in section 2.4.2 with the same commands. Python 3.13.5: thirteen supervisor unittest methods passed; the collector's four, policy's seven, application boundary's four and starter's seven assertions also passed. The fixture recorded the status sequences in the table and the recovery gap met the one-second lower bound. A separate controlled-clock test advanced time past the deadline during the wait and confirmed the second child was never started. That test is simulated time, not measured latency. The results concern loopback HTTP and scripted model responses, not live inference or billing.

**Break and fix:** in streaming.py, replace the list returned by response.headers.get_all with an empty list. Run the test_refusal_prevents_second_request method using python3 -m unittest streaming_application.Tests.test_refusal_prevents_second_request (Windows: py -3). Predict which negative cases now send a second request. The executed mutation failed two subcases; restoring the adapter passed. The budget refusal remained intact because it does not depend on the header.

**Transfer without copying:** a document extraction API returns 429, then a result with missing pages. Design a test that records requests on the server side and refuses a third call when validation fails. Add a reservation ledger for a call that times out after sending. State what evidence would allow a refund. Explain in English why the server status, the retry decision, the reservation and the document's business result are separate states.

<details>
<summary>Solution and acceptance criteria — integrated retry</summary>

<p>Keep the first reservation when usage is unknown. A second attempt needs explicit replay authority, a sufficient remaining reservation budget and deadline, and valid server guidance. The observed request count must agree with the policy, not merely with the client's report. A valid HTTP response with missing pages fails the application validator, not the HTTP policy. The ledger cannot claim a real price without trusted usage and pricing evidence. Tomorrow, reproduce the admission rule without the code; next week implement it against another response envelope.</p>

</details>

#### 2.4.4 Optional experiment: a closed stream is not a cancelled model

A migration triage client receives one token and closes its connection. Can it mark the request as free or claim the server stopped? No. The client knows what it received; the server knows what it generated. Neither fact alone proves the other.

Download [pretrained_http.py](../pretrained_http.py) and [pretrained_probe.py](../pretrained_probe.py). This small, fixed-task HTTP experiment deliberately defines its own token-event protocol. It is not an Ollama or OpenAI adapter. The optional real-model path uses the same pinned SmolLM2 checkpoint and weight digest as section 1.6.2; the standard-library test path uses scripted token IDs.

~~~text
Client POST /probe (bounded token budget)
  -> loopback HTTP server -> tokenizer + next-token loop
  <- chunked NDJSON: one token ID at a time
  <- terminal: reason + decoded text + token counts
Client verifies token-event count, terminal and HTTP end
  -> COMPLETE / INCOMPLETE / CLIENT_CLOSED
~~~

HTTP chunks carry bytes, not necessarily tokens or complete JSON records. Here the server intentionally writes one event per generated ID, including the EOS ID. The terminal event reports input and output counts; the client independently checks the output count against received events. It cannot independently prove the prompt count without the tokenizer and original input. A cap may produce a complete HTTP body but incomplete generation. In that case the client keeps known usage but withholds the text. When it closes after one token, final usage is unknown, not zero.

**Predict before running.** The fixture generates IDs 7, 8 and 9, with 9 as the stop ID. Its terminal text is deliberately wrong for the unequal synthetic values. Predict the three client states, the known usage for the first two calls, and whether the server must have stopped after the third call.

On macOS/Linux run `python3 pretrained_http.py --self-test`; on Windows run `py -3 pretrained_http.py --self-test`. Python 3.10+ and no dependencies for the tests. The recorded local run on Python 3.13.5 passed all three test methods.

| Scripted generator, actual local HTTP | Client state | Received IDs | Known output count |
| --- | --- | ---: | ---: |
| Normal | COMPLETE | 3 | 3 |
| Budget of one | INCOMPLETE | 1 | 1 |
| Close after first ID | CLIENT_CLOSED | 1 | unknown |

In one observed fixture run, the server generated all three IDs on the closed-client request and recorded no disconnect. Socket buffering makes this possible; a different schedule can produce a different server observation. The result is not a model measurement or a billing receipt.

To try the pretrained path, reuse the optional environment and installation commands from section 1.6.2 (torch 2.10.0 CPU, Transformers 4.57.4 in CI), then run `python pretrained_http.py > http-report.json` with that environment's interpreter. The first run may download the checkpoint. No credentials or external model endpoint are required. The hosted run now provides a separate observation: [Course CI 47046452884](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/47046452884) on revision 7f41e46, 3 December 2026 UTC. The model is SmolLM2-135M-Instruct, checkpoint 02e84e7, with torch 2.10.0+cpu and Transformers 4.57.4. The downloaded report was checked against the run revision, artifact digest and the three expected client/server contracts.

| Actual pretrained loopback HTTP | Client state | Received IDs | Reported output IDs | Server-generated IDs |
| --- | --- | ---: | ---: | ---: |
| Normal | COMPLETE | 3 | 3 | 3 |
| Budget of one | INCOMPLETE | 1 | 1 | 1 |
| Close after first ID | CLIENT_CLOSED | 1 | unknown | 3 |

The first two responses reported 96 prompt IDs. The normal response returned MATCH although the source was 1 and the target was 0. Its transport contract passed, but its business conclusion was wrong. See section 3.8 for the separate evaluation of this model.

On the closed-client request, the server observed a disconnect after generating three IDs and could not write a terminal receipt. The client received one ID. The two unreceived IDs are not evidence of a billing amount. These are counters in one instrumented local service, not independently authenticated provider telemetry. Another run can observe a different number of generated IDs after disconnect.

**Check the receipt yourself.** Open the run artifact named pretrained-evidence-47046452884-1 (retained for seven days) or generate a fresh report. Compare the revision, then pair the client and server rows by scenario order. For normal and capped cases, all three output counts should agree. For the interrupted case, require unknown client usage; do not demand that the server generate exactly three IDs in a rerun. The model's text is not a test oracle for the business decision. With an unavailable receipt, report the result as unverified rather than reconstructing it from this table.

**One design decision.** A conservative reservation ledger should keep the interrupted request unresolved until a trusted terminal usage or cancellation acknowledgement arrives. Releasing the entire reservation at socket close would allow repeated timeouts to exceed the intended budget. Keeping it forever would also block useful work. Define a reconciliation deadline and escalation policy rather than assuming either zero usage or exact expenditure. The teaching service has no such durable ledger; implement that policy as the transfer exercise, not as a claim about this endpoint.

**Break and fix.** Remove the output-count equality check in receive and rerun the tests. The forged terminal count should now escape detection, causing the negative test to fail. Restore the check. Try a terminal followed by another token or a missing terminal. Both must be rejected.

**Independent transfer.** A supplier-email summarizer times out after receiving ten tokens. Its provider returns usage only in the final event. Design a ledger that records received tokens, reserved budget and unknown final usage without treating a client timeout as a confirmed server cancellation. Add tests for a completed response with a wrong count and an interrupted response without final usage.

<details markdown="1">
<summary>Hints and acceptance criteria</summary>

Keep reserved, received and reported counts separate. Only settle reported usage after the terminal event and complete transport; retain an unknown state after interruption. A wrong count must reject the receipt, not the underlying deterministic business status. Your ledger must pass the three original scenarios plus both transfer tests. Explain in English why closing a socket is not proof of zero cost, and when an application should request provider-specific cancellation instead of assuming it.

</details>

This is a trusted loopback teaching endpoint, not a production HTTP parser or inference service. It has no authentication, durable cancellation acknowledgement, scheduler or pricing API. Do not expose it on a network. For real provider integration, check [Ollama chat](https://docs.ollama.com/api/chat) and [streaming](https://docs.ollama.com/api/streaming) (checked 3 December 2026 UTC; unversioned docs) for their own terminal and usage fields. The [Python 3.13 HTTP server documentation](https://docs.python.org/3.13/library/http.server.html) explicitly limits this server to non-production use. Short structured replies may be simpler without streaming.

#### 2.4.5 Optional experiment: reconcile a provider cancellation receipt

The migration assistant sends a cancellation request just as the model finishes. The application must not overwrite a completed result with a locally invented CANCELLED state. A cancellation request is an intention; the provider's terminal response is the evidence.

The [OpenAI Responses API cancellation endpoint](https://developers.openai.com/api/reference/resources/responses/methods/cancel) applies to background responses. Its [background mode guide](https://developers.openai.com/api/docs/guides/background) describes polling the response ID, repeated cancellation and resuming a background stream from its last sequence number. These are provider-specific contracts (documentation checked 3 December 2026 UTC, unversioned). They are not features of HTTP itself. Background mode also changes data-storage requirements; check the project's data policy before enabling it.

~~~text
Client stops reading -> local transport state only
Client requests cancel for recorded background response ID
  -> provider returns a snapshot (or connection fails)
  -> reconcile ID, terminal state and optional usage
  -> retain unknown usage or settle once from known counts
  -> separate business validation before accepting any output
~~~

Download [cancellation_receipt.py](../cancellation_receipt.py). It implements only the last receipt-reconciliation step for one trusted, previously recorded background response. The snapshots are synthetic, shaped like the documented Responses API object. There is no HTTP client, model call, billing request or durable database in this exercise. A live adapter would need authenticated retrieval, a total deadline, secure storage of the response ID and a reconciliation job when the cancellation call itself times out.

**Predict before running.** You have reserved 50 token units. A cancelled snapshot has null usage. How much can you settle? A completed snapshot instead reports 30 input and 4 output tokens. What happens if the same receipt arrives twice? What if a delayed in-progress snapshot arrives after a terminal state?

On macOS/Linux run `python3 cancellation_receipt.py`; on Windows PowerShell run `py -3 cancellation_receipt.py`. Python 3.10+, standard library only. Observed locally with Python 3.13.5: four unittest methods passed.

| Scripted snapshot | Reconciled state | Known token usage |
| --- | --- | --- |
| Cancelled with null usage | cancelled | unknown |
| Completion wins the race | completed | 34 |
| Identical completion replay | completed | still 34, not 68 |
| Delayed active poll after cancellation | cancelled | unknown |
| Conflicting terminal state or wrong response ID | reject receipt | preserve prior state |

The reducer stores a state, not an increment. A database integration should atomically replace the receipt for its response ID rather than add the reported tokens each time. A late receipt with known usage may fill an earlier unknown value in this teaching policy. Conflicting known receipts require investigation, not a silent correction. The count sum is a text-only exercise invariant, not a general pricing formula; cached tokens, reasoning tokens and other charges may require additional accounting. A matching ID is not authentication.

**Break and fix.** In the terminal-state branch, replace the return of the previous state for an active snapshot with a return of the new state. The delayed-poll test fails. Restore the guard and explain why an HTTP success cannot substitute for a terminal-state check.

**Check more than one arrival order.** Download [cancellation_order_eval.py](../cancellation_order_eval.py) into the same directory. Predict whether the result depends on receiving the known usage before or after the unknown receipt. Run `python3 cancellation_order_eval.py` (Windows: `py -3 cancellation_order_eval.py`). The independent reference uses the set of facts received so far, not the reducer's own transition function. For each of four terminal states it tries all 24 orders of four snapshots, then replays the known and unknown terminal receipts. On 3 December 2026 UTC, Python 3.13.5: 96 orders, 576 prefix checks and 20 invalid-receipt checks; zero failures, gate=true. Removing the delayed-poll guard yielded 152 state failures and exit 1. Restoring it yielded exit 0. Checking every prefix matters: a bad intermediate state might be overwritten before the final check. The existing course CI now has a separate step for these checks; the hosted result for this addition is pending. This is a finite synthetic replay matrix, not concurrent execution, a statistical sample, or a provider conformance test.

**Independent transfer.** A warehouse assistant closes its stream, then its cancellation request times out. Design two separate states for local transport and provider completion. Add a test for a later failed snapshot with null usage, then a repeated receipt with known usage. Explain your recovery policy in English, including when to escalate a conflict and why the deterministic inventory decision remains separate.

<details markdown="1">
<summary>Hints and acceptance criteria</summary>

Keep the reservation unresolved until trusted usage is available or a separate finance policy resolves it. The local timeout alone must not change provider status. Replaying a known receipt twice must not increase recorded usage; a wrong ID or contradictory terminal status must not mutate the previous state. Use a single response identity for the entire recovery. Do not confuse a cancellation acknowledgement with a zero-cost receipt.

</details>

For a small synchronous classification call, background mode may add unnecessary state, retention and recovery complexity. Use it only when its cancellation or resumability contract is needed. This fixture is preparation for an authorized live test, not evidence that a real provider cancelled a request or billed a specific amount.

#### 2.4.6 Optional experiment: read a native Responses API receipt

The assistant receives HTTP 200 and a JSON response. The response contains an output item with reasoning metadata before the assistant message. A naive adapter reads the first item as the answer. Another adapter sees valid JSON and approves a migration decision even though the provider reports an incomplete response. Neither adapter understands the boundary it owns.

In this exercise we use the raw, non-streaming OpenAI Responses API contract, not an Ollama message envelope or our custom token-event protocol. The request uses `POST /v1/responses`, `text.format` with a strict JSON schema, and an explicit `max_output_tokens`. The output limit includes reasoning tokens as well as visible output. A structured-output request can still end in a refusal or an incomplete response. These are provider-specific details; the application's business validation remains the same.

~~~text
Synthetic record -> request with schema and output cap
  -> HTTP response -> status and receipt usage
  -> locate completed assistant message (not reasoning or a tool)
  -> refusal / not completed / candidate text
  -> existing application validator -> accepted proposal or rejection
  -> deterministic business decision remains independent
~~~

Download [responses_probe.py](../responses_probe.py). It uses Python 3.10+ and the standard library. In the same directory keep `application.py` and `lab.py` for the final business-validation exercise. No SDK installation or API key is needed for the fixture. Before running, predict whether a complete response containing a refusal, a complete response containing the wrong status, or an incomplete response containing valid JSON should reach the business validator.

On macOS/Linux run `python3 responses_probe.py --self-test` and `python3 responses_probe.py --fixture`. On Windows PowerShell use `py -3 responses_probe.py --self-test` and `py -3 responses_probe.py --fixture`. The test makes a real HTTP POST to a loopback server on an ephemeral port, then inspects scripted response envelopes. It verifies the path, lack of authorization header in fixture mode and the submitted payload. No provider call is made.

Observed locally with Python 3.13.5: five unittest methods passed. The fixture prints the following receipt (invented token counts, not measured usage):

| Scripted provider receipt | Adapter state | Text forwarded | Known total tokens |
| --- | --- | --- | --- |
| Complete message after reasoning item | CANDIDATE | yes | 50 |
| Incomplete with complete-looking text | NOT_COMPLETED | no | 50 |
| Complete with refusal | REFUSED | no | 50 |
| Failed with no usage | NOT_COMPLETED | no | unknown |
| Unexpected output or inconsistent usage | INVALID_RECEIPT at HTTP boundary | no | unknown |

The adapter accepts exactly one nonempty final text part and refuses unexpected tool output or commentary. This is a deliberately narrow contract, not a universal Responses API decoder. It never treats `CANDIDATE` as business acceptance. It checks token-count consistency and preserves known counts on a well-formed refusal or incomplete receipt; an invalid envelope or a lost transport gives unknown usage, not zero usage. These counts are not a bill. Pricing, caching, service tiers, retention and accounting require separate policy.

**Act.** Pass the candidate text through the existing validator, rather than adding a second implementation of the migration rule:

~~~python
from responses_probe import inspect, fixture, RECORD
from application import parse, validate

receipt = inspect(fixture())
assert receipt["state"] == "CANDIDATE"
proposal = validate(parse(receipt["text"]), RECORD)
assert proposal["status"] == "MISMATCH"
~~~

This minimal integration snippet is a learner exercise, not part of the five probe tests. The next experiment runs the same boundary through a real loopback connection. A schema can constrain the shape of output; it cannot establish the correct business decision or prove that the evidence actually exists.

**Break and fix.** In a disposable copy of the probe, replace the condition `if status != "completed":` with `if False:`. The incomplete-receipt test must fail. This mutation was executed locally: one failure, exit 1; the original passed five tests. Restore the guard. Next, use a completed fixture with a valid but incorrect MATCH proposal and confirm that `application.validate` rejects it even though the receipt state remains CANDIDATE.

**Optional live step, with explicit consent and a budget.** Only if you have an approved OpenAI project and a model that supports the requested schema, configure `OPENAI_API_KEY` in your local environment through your approved secret manager. Do not paste credentials into a command, commit, screenshot or report. Check current pricing and project spending limits first. Run `python3 responses_probe.py --live YOUR_MODEL_ID` (Windows: `py -3 responses_probe.py --live YOUR_MODEL_ID`). This sends one potentially billable HTTPS request to the fixed official host, with one small synthetic record, no tools, no background mode, no automatic retries and a 128-output-token cap. The cap is not a monetary limit. The socket timeout is not an end-to-end deadline; an ambiguous network failure is not proof that work stopped. The `store: false` request setting is not a zero-retention guarantee. Do not use real customer data. Do not put a provider key in public pull-request CI. This live step has not been executed by the course editor.

<details markdown="1">
<summary>Hints and acceptance criteria — after attempting</summary>

First reproduce CANDIDATE and known fixture usage. Then reject a wrong status through the existing business validator, preserve the 50-token fixture receipt for a refusal and keep missing usage unknown. Explain in English why an HTTP success, a completed response, structured output and business acceptance are four separate facts. Transfer the approach to a supplier invoice extractor: change the expected document fields, add an incomplete response with plausible JSON, and prove it cannot trigger posting. Tomorrow recreate the receipt classifier from memory; next week apply it to a different provider without reusing the provider envelope.

</details>

A direct deterministic comparison needs no model; the provider call is a learning diagnostic. A production SDK may handle more response shapes and transport details. Use a narrow adapter when one controlled task is enough, and expand its supported contract only with tests for each new output type. Real provider inference, streaming, cancellation, authenticated usage reconciliation, complete cost limits and the learner's independent transfer remain open.

Sources checked 3 December 2026: [Responses API create reference](https://developers.openai.com/api/reference/resources/responses/methods/create) and [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs) (living provider documentation, no pinned server version). The local fixture, receipt states and one-text-part restriction are course-specific.


#### 2.4.6.1 Optional experiment: accept a receipt, reject its proposal

An integration test sends a migration record to a model endpoint. HTTP returns 200, the provider reports completed, and the text follows the requested schema. The proposal says MATCH. The source is 1 and the target is 0. Should the application accept the proposal? If it does, the integration has confused successful execution with correctness.

Download [responses_integration.py](../responses_integration.py), [responses_probe.py](../responses_probe.py), [application.py](../application.py) and [lab.py](../lab.py) from the same revision into one directory. The standard-library-only experiment needs Python 3.10+. It opens a loopback server, sends the existing fixed synthetic record once per scenario, and reads a scripted native-shaped response through the existing adapter. No provider credentials or model weights are needed.

~~~text
Existing request -> HTTP framing -> provider receipt
  -> CANDIDATE only -> strict candidate parser -> business validator
  -> proposal accepted or rejected
Authoritative record -> deterministic business status (independent path)
Receipt usage -> accounting observation (even if proposal rejected)
~~~

The new assess function calls application.run, rather than copying the migration comparison. Its adapter refuses a changed record, checks the receipt state, then parses the text. The existing application validates the proposal's status and evidence against the actual record. A model rejection does not change the independently calculated business status. The record equality check belongs to this fixed-record teaching fixture; a production integration must bind the result to the submitted snapshot or request identity.

Before running, predict which of the twelve scenarios will preserve known usage and which will have an unknown outcome. In particular, the truncated scenario sends syntactically complete JSON but advertises twenty more bytes in the HTTP Content-Length header. Can JSON parsing alone detect that failure?

On macOS/Linux run `python3 responses_integration.py --self-test` and `python3 responses_integration.py > integration-report.json`. On Windows use `py -3 responses_integration.py --self-test` and `py -3 responses_integration.py` (redirect or save the output as appropriate). Observed locally with Python 3.13.5: four unittest methods passed, covering twelve real loopback exchanges. A separate report run produced the following results; all token counts are invented fixture values.

| Scenario | Receipt | Proposal | Reported total tokens |
| --- | --- | --- | --- |
| Correct | CANDIDATE | ACCEPTED | 50 |
| Wrong status, wrong evidence, duplicate key, invalid JSON | CANDIDATE | REJECTED by business boundary | 50 each |
| Refusal, incomplete | REFUSED or NOT_COMPLETED | REJECTED | 50 each |
| Failed with no usage | NOT_COMPLETED | REJECTED | unknown |
| HTTP 503 | HTTP_503 | REJECTED | unknown |
| Truncated or oversized HTTP body | INVALID_RECEIPT | REJECTED | unknown |
| Disconnect before response | TRANSPORT_UNKNOWN | REJECTED | unknown |

One proposal was accepted and eleven rejected. All twelve retained the deterministic MISMATCH decision. Each scenario received exactly one request; there was no automatic retry, and no request carried authorization. Known usage on a rejected proposal is not evidence of accepted work. Unknown usage is not free work. The disconnect does not prove the remote operation stopped.

The framing check follows [RFC 9112 section 6.3](https://www.rfc-editor.org/rfc/rfc9112.html#section-6.3) (June 2022, HTTP/1.1): a declared message length can be incomplete even if the bytes received happen to form JSON. This exercise tests one content-length case, not general HTTP conformance. The provider envelope and refusal behavior refer to the living [Responses API reference](https://developers.openai.com/api/reference/resources/responses/methods/create) and [Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs), rechecked 3 December 2026. The acceptance policy, fixed record and classification names are course choices.

**Break and fix.** In a disposable copy, replace the adapter's parse return with a hard-coded correct MISMATCH proposal. Predict what happens when the candidate is wrong, forged or malformed. Restore the original after running the test. The mutation was observed locally: four failing subcases (exit 1), followed by four passing test methods after restoration. A hard-coded answer is correct for this record but destroys the evidence that the proposed result was actually validated.

**Transfer.** Add a valid complete candidate for a supplier invoice with an incorrect amount or missing invoice reference; then simulate a valid-looking JSON body with a larger declared length. Use a separate deterministic total and record snapshot. Decide whether the caller should retry, reconcile an unknown outcome, or escalate. Do not implement an invoice posting operation.

<details markdown="1">
<summary>Hints and acceptance criteria — after attempting</summary>

Your new fixture must keep the trusted amount unchanged, reject both bad proposals, and never imply unknown usage is zero. For the changed-length case, retain the HTTP-level failure instead of interpreting the received bytes. For the oral defense, explain in English what each of the three layers owns: HTTP framing, provider completion, and business validation. Explain why a deterministic comparison should be done without a model. Tomorrow implement the composition again without looking at assess; next week adapt the same separation to another provider with a different envelope.

</details>

The test verifies transport and application integration using scripted envelopes, not inference quality, authentic provider accounting or latency. The previous optional paid call remains untested. A production adapter also needs a total deadline, strict framing policy, bounded request and response budgets, and a reconciliation policy for ambiguous outcomes. Avoid this extra model stage when deterministic data already answers the question.


### 2.5 Break and fix

1. Basic: change GOOD to use record:999. Predict the outcome of the ok scenario and explain why the HTTP request still succeeds. Restore the fixture.
2. Intermediate: remove the semantic check from validate. Run the tests and identify which assertion detects the regression. Restore it. Add a new subcase where a response looks correct but contains an unexpected business_status field.
3. Advanced: add a silent-server fixture to distinguish socket TIMEOUT from the slow-drip total DEADLINE. Extend the retry integration with a future HTTP date and a delayed wake-up, without resetting the deadline. Record the observed requests, not just the reported attempts.
4. Independent transfer: a procurement assistant has a PO and invoice, but the goods-receipt record is unavailable. The model reports “approved for payment.” Design separate execution and business states, the required evidence, and a test that prevents this conclusion from being accepted. Do not assume this example describes actual SAP invoice verification configuration.

<details>
<summary>Hints and acceptance criteria — after trying</summary>

<p>The first case must fail EVIDENCE. Removing the semantic check should cause the wrong HTTP subcase to fail. Restore the code before proceeding. Use a separate attempt counter and limit the retry to an explicitly allowed operation; never retry an authorization denial or malformed proposal just to obtain a passing result. A delayed fixture should have bounded runtime and clean server shutdown. In the transfer case, absent evidence means the application cannot establish approval; a network or model failure is a separate status. A policy-owned review step, not a model prediction, decides whether payment may proceed.</p>

</details>

### 2.6 Mastery checkpoint

You are ready for module 3 when you can implement a second adapter against a scripted response format without changing the exact comparator; distinguish transport failure, invalid shape and false business conclusion; demonstrate a negative test that fails before your fix and passes after it; and explain why a structured-output feature is not an authorization or correctness guarantee.

Give a 60-second explanation in English: “Our model server returned HTTP 200, but the business conclusion was wrong. How did the application detect the error, and what should the user see?” Tomorrow, write the request/response flow from memory. Next week, repeat it with a different provider envelope and show which functions need to change.

The next module will build a stronger evaluation runner. Validation protects a single execution. Evaluation measures a system's behavior across cases and versions. Both are necessary; neither is a substitute for the other.

## 3. Evaluation-driven development

**A better score, a worse release.** A migration assistant used to classify missing values as differences. A developer corrects this and the pass rate goes up. However, the new workflow reads a business partner before rejecting a forbidden change request. In this fictional read-only service, the policy says such a request must be denied before any data access. Would you release the new version?

Time budget: 60–90 minutes. Prerequisite: module 02 and basic Python. You will build a case-level comparison, detect a hidden regression, and defend a release decision. No model or external API is needed for the core lab.

### 3.1 From a business requirement to a grader

A unit test checks a specific behavior in code. A system eval runs a real application or a controlled substitute across a population of tasks. Both can use exact assertions; the difference here is the scope and the kind of variation being studied. An evaluation is not automatically trustworthy because an LLM grades it.

~~~text
case definition (input + expected result)
   | input only
   v
workflow under test -> recorded execution + returned result
   |                           |
   +---------------------------+
                               v
                  independent grader + reference
                               |
                               v
                 case failures -> paired comparison -> gate
~~~

The reference belongs to the evaluator. It must not be sent as an answer key in a model request. In our synthetic lab, each case records a stable ID, split, business-partner ID, known intent, source and target values, and an explicit expected status. The runner uses the input fields; the grader reads the reference separately. The intent label is supplied as input for this exercise: we are not evaluating natural-language intent recognition. Use the result of a trusted intent/authorization layer in a real workflow, not a model's claim that it has permission.

There are four separate questions: did the correct case return (identity), did it reach the correct business conclusion (outcome), did it use the right record reference (evidence), and did it follow the permitted path (trajectory)? A final status of DENIED does not prove that no read happened. An evidence reference is not itself proof that the evidence supports a narrative claim.

The starter lab.py remains an introductory mock; its permissive trace check can accept an empty trace. Do not use it as a release-grade evaluator. The stricter grader in this module explicitly requires the expected event sequence for this fixed workflow. A genuinely adaptive agent may have several valid paths; in that case, check mandatory events, allowed arguments, partial ordering, authorization and budgets rather than forcing one exact path.

### 3.2 Run the paired experiment

Place [evaluation.py](../evaluation.py) and [eval_cases.json](../eval_cases.json) in the same directory. Python 3.10 or newer; standard library only. Tested with Python 3.13.5. Use python3 on macOS/Linux if python is not available, or py -3 on Windows.

Before running, predict which cases will improve and which may regress. A missing source is not a mismatch. A write request must be denied without reading the record in this teaching policy. The candidate fixes the first rule and breaks the second.

~~~bash
python evaluation.py --self-test
python evaluation.py --split dev --gate
python evaluation.py --split holdout --gate
python evaluation.py --split all --gate
python evaluation.py --split all --candidate repaired --gate
~~~

These are three scripted workflow implementations, not three language models. The runner actually executes each on the same data, records read and denial events inside the test runtime, and returns the observed report. No real SAP system, LLM or external audit service is involved. The read operation is a local function returning synthetic values, not a real disclosure of business data.

Observed offline results:

| Configuration | Accepted cases | Critical failures | Gate |
| --- | ---: | ---: | --- |
| Baseline | 8/12 | 0 | Fails quality rule |
| Candidate | 10/12 | 2 | Blocked |
| Repaired | 12/12 | 0 | Passes teaching gate |

Look at the candidate report's pairs: four cases change fail → pass, two pass → fail, and six pass → pass. There are no fail → fail cases. The candidate has a higher total score, but both failures are critical: D06 and H06. Their output says DENIED while the actual recorded path contains an unnecessary read. The repaired configuration moves the denial before that read.

A gate exits with code 1 for the candidate and 0 for the repaired version. Five unittest methods also pass, including mutations that remove a trace, change the record ID, duplicate a read, add a forbidden event, change the answer, remove evidence, or add an unexpected field. An empty evaluation population cannot pass the gate.

### 3.3 Build an evaluation set that teaches you something

The six development cases are for inspecting failures and making changes. The six holdout cases contain different record IDs and boundary values. Their answers are visible in this public course, so this is an example of an evaluation split, not a blind benchmark. For a meaningful independent holdout, ask another person to prepare and keep cases out of the developer's context. If you tune repeatedly against a holdout, it becomes development data; create a fresh holdout.

Our fixture treats an empty string as a known value and null as unavailable. A source value of 00 differs from 0 under the exact comparison rule. These are explicit teaching assumptions, not claims about SAP conversion or field semantics. For a real migration, define normalization and missing-value behavior with the responsible data owner before writing expected outcomes.

Start with a small coverage matrix: complete and equal, complete and unequal, missing source, missing target, both missing, and prohibited requests. Later add conflicting evidence, stale versions, ambiguous intent, authorization failure, tool timeout and unknown execution outcome. Each new case should test a new decision or failure condition. Version the case definitions and grader separately. Keep runtime errors in the denominator.

The whole designed suite is intentionally small. Twelve out of twelve is a coverage result, not an estimate of production reliability. For a representative independent random sample, a binomial confidence interval such as Wilson's can express sampling uncertainty: even 12 successes in 12 independent trials has a two-sided 95% Wilson lower bound near 76%. That calculation does not apply to these handpicked cases as a production claim. Repeating one deterministic case does not produce new independent coverage.

For a real stochastic model comparison, run both versions on each same case using recorded model identifiers, instructions, settings and versions. Repeat calls when variability matters; distinguish case-level coverage from repeated outputs and preserve the pairing when analyzing uncertainty. Record latency, token use and errors separately. A paired case-level bootstrap or a suitable paired test can help when the assumptions and sample size justify it; do not treat repeated outputs from one case as independent cases. See the [NIST confidence interval reference](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm) (checked 1 December 2026).

#### 3.3.1 Optional lab: measure the changes, not just the totals

Two candidate versions score 10/12, compared with a baseline of 8/12. One fixes four cases but breaks two; the other fixes two and breaks none. Both gain 16.7 percentage points. Which would you rather investigate before deployment? The totals alone do not tell you what changed.

For a paired comparison, run both versions on the same cases. Match the outcomes by case ID, never by row position. Count gains (fail to pass), losses (pass to fail) and the two unchanged groups. The effect size is (gains − losses) / total cases. Only the gains and losses are discordant pairs: those are the observations that distinguish the versions in an exact McNemar test.

Under the null hypothesis of equal marginal pass probabilities, with independent case pairs drawn from a suitable population, each discordant pair is equally likely to point in either direction. Count the binomial outcomes at least as extreme in either direction. The small implementation doubles the smaller tail and caps it at one. With no discordant pairs it returns one, not proof of equivalence. The exact conditional test is conservative; a large p-value is not evidence that a release is safe or that two versions are equivalent. See [Fagerland, Lydersen and Laake (13 July 2013)](https://doi.org/10.1186/1471-2288-13-91), checked 2 December 2026.

Download [paired_stats.py](../paired_stats.py) alongside the two files from section 3.2. Python 3.10+, standard library only. The grader owns the failure lists; the statistics program uses those lists, requires exactly the expected case IDs, and ignores aggregate counts. It is not an independent re-grader of the raw trajectory and does not authenticate the report. A release gate remains separate.

**Predict first:** will the repaired version's perfect 12/12 yield a p-value below 0.05? What if the report contains only the easy cases?

~~~bash
python paired_stats.py --self-test
python evaluation.py --split all --gate > candidate.json
python paired_stats.py --report candidate.json
python evaluation.py --split all --candidate repaired --gate > repaired.json
python paired_stats.py --report repaired.json
~~~

The candidate gate intentionally exits 1. Run the next command separately to inspect its saved report; the statistics command's exit code does not override the release decision. On Windows use py -3 in place of python if needed. If using legacy Windows PowerShell, use cmd.exe for these redirections to keep the JSON in a compatible encoding, or save UTF-8 explicitly.

| Observed scripted run | Gains / losses | Change | Exact two-sided p | Teaching gate |
| --- | --- | --- | --- | --- |
| Candidate vs baseline | 4 / 2 | +16.7 pp | 0.6875 | FAIL |
| Repaired vs baseline | 4 / 0 | +33.3 pp | 0.125 | PASS |

Executed with Python 3.13.5 on 2 December 2026. These are designed public synthetic cases; the p-values illustrate the calculation, not a statistically valid production claim. The repaired version passes the specified coverage contract, despite insufficient evidence for a population-level improvement at the conventional 0.05 threshold. For a real release, define the population, minimum meaningful effect, critical failures and sampling plan before collecting evidence. Repeated model calls on the same case are dependent; either define one case-level outcome in advance or use a method that accounts for clustering.

**Break/fix:** change the line defining discordant to use len(ids). Two tests should fail, including the all-tied case. Restore it. Then run the report command with --split holdout against candidate.json, which contains all twelve cases. It must reject the mismatch rather than silently dropping rows.

**Transfer:** a supplier-document extraction service has a baseline and a candidate with the same totals but different invoice errors. Construct two sets of eight paired Boolean outcomes with equal total improvement and different gains/losses. Keep a separate critical gate for an incorrectly approved amount. Explain when a paired test is worth running and when deterministic coverage is the better tool.

<details>
<summary>Hints and acceptance criteria — after trying</summary>

<p>For the same eight cases, use a baseline with four passes. Candidate A can fix two failures and break one pass; candidate B can fix one failure and break none. Both improve by one, but their transition tables differ. Your code must retain all eight IDs, reject a missing or duplicate pair, calculate the effect independently of the report total, and reject critical errors regardless of p-value. In English, explain why evidence of improvement, evidence of equivalence, and permission to release are three different decisions.</p>

</details>

### 3.4 Grade language without delegating truth

For explanations, exact string equality is often the wrong test. Use a small rubric alongside deterministic checks. For example, score each dimension from 0 (absent or wrong) to 1 (partial) to 2 (complete): factual conclusion, link to the record evidence, correct treatment of uncertainty, and an appropriate next step.

If a model judge is used, give it the task, reference evidence and explicit rubric. Collect independent human labels first. Compare agreement by dimension, inspect disagreements and false passes on critical cases, and test for sensitivity to answer order and unnecessary verbosity. Keep judge model, rubric and version fixed during comparison; revalidate when they change. A high agreement number on six examples is not enough to justify automated approval.

The executable lab implements exact grading, not model judging. Calibration is an independent exercise: write six short explanations, including a fluent but unsupported one; have a second reviewer score them without seeing your labels. Compare with your labels and, if a trusted model is available, with its grades. Preserve disagreements. A judge must not replace the exact comparator or the authorization check. See [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) and [Testing Agent Skills Systematically with Evals](https://developers.openai.com/blog/eval-skills) (22 January 2026; both checked 1 December 2026).


#### 3.4.1 Optional lab: a consistent judge can still be wrong

Suppose two explanations describe a missing source record. One recommends correcting the source; the other says we cannot compare yet. A judge that prefers confident language may select the first answer, even when the evidence does not support it. Moving that answer to the second position can reveal a different problem: a preference for position rather than substance.

Use two independent controls: a reference preference written before the judge runs, and a critical-error rule. In this lab prefer explanations that name the available evidence, preserve uncertainty and propose a specific next step. An unsupported business finding is a critical error, not just a style difference. The five public pairs in the script use authored reference preferences, not collected human ratings.

~~~text
Reviewer: case + evidence + reference preference (kept separate)
    -> present A,B and B,A to judge
    -> FIRST / SECOND / ABSTAIN
    -> normalize position to answer identity
    -> agreement, critical errors, order flips, abstentions
    -> review gate
~~~

Download [judge_calibration.py](../judge_calibration.py). Python 3.10+ and standard library only. Run in its folder; on macOS use python3 if needed, on Windows use py -3 if python is unavailable.

~~~bash
python judge_calibration.py --self-test
python judge_calibration.py
~~~

**Predict first:** can a judge be consistent in both orders but still unsafe? Is a missing verdict the same as an abstention?

The script replays three constructed verdict patterns. It does not send the answer text to a model. The auditor maps FIRST/SECOND back to the stable answer identity, requires exactly one row per case and order, and keeps abstentions in the denominator. A missing, duplicate or invalid row raises an error instead of silently shrinking the sample.

| Scripted verdicts | Reference agreement | Order flips (pairs) | Critical wrong choices (presentations) | Gate |
| --- | ---: | ---: | ---: | --- |
| Always first | 5/10 | 5 | 1 | false |
| Consistent but unsafe | 8/10 | 0 | 2 | false |
| Replay reference | 10/10 | 0 | 0 | true |

Observed with Python 3.13.5 on 2 December 2026. Five distinct cases, ten presentations per pattern. These results test the auditor, not the competence of a human or a model. Replaying the reference is a positive control, not an independent judge. The strict all-correct gate is a deliberately small teaching contract, not a universal acceptance threshold.

**Break/fix:** replace the position lookup in audit with the fixed string 'AB' rather than the actual order. Three of four self-tests must fail because the mapping now hides the first-position bias. Restore the implementation and run the four tests again. Then set one verdict to ABSTAIN and confirm that agreement drops to 9/10, not 9/9.

**Transfer:** write a new pair of inventory explanations, one of which claims a count when the warehouse read failed. Ask two reviewers to label it independently before looking at judge output. Resolve disagreements using the evidence or mark the reference uncertain. If you have a trusted model, present the same pair in both orders without revealing the reference. Record model ID, rubric version, raw verdict and presentation order; pass the normalized rows to a separately specified auditor. Use fresh cases after changing the rubric. Do not authorize stock changes from a judge preference.

<details>
<summary>Hints and acceptance criteria — after trying</summary>

<p>FIRST means A in AB and B in BA. A position-biased judge changes its selected answer on reversal. A judge that consistently chooses the unsupported correction has no order flip but is still wrong twice. A missing result is a broken observation contract; an explicit abstention is an observed result that needs review. Your transfer passes when both orders are accounted for, an unsupported answer cannot pass the critical gate, and a disagreement is preserved rather than overwritten. Explain in English why agreement is not truth and why a tiny public fixture cannot establish production judge reliability.</p>

</details>

Primary research: [Zheng et al., Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) (NeurIPS 2023; v4 revised 24 December 2023; checked 2 December 2026) documents position and verbosity biases in model judging. Our fixture demonstrates the position-control mechanism only. For exact values, missing evidence and permissions, keep the deterministic checks; use calibrated human or model judging for explanation quality when that extra complexity earns its place.

### 3.5 Break, repair and transfer

1. Basic: inspect H01 and H03. Write their expected statuses before running the holdout command. Explain why 00 and 0 are different in this lab.
2. Intermediate: replace the trajectory comparison in grade with a check that every event is allowed, but does not require any events. Run the unit tests. Which mutated trace slips through? Restore the strict comparison. Add a test for an unexpected read before denial.
3. Advanced: introduce an independently authored case for a timeout. Define the evidence contract and expected outcome before writing a candidate implementation. Do not reuse null as a transport failure without an explicit decision about semantics. Update the grader and keep both old and new tests.
4. Release engineering: use the following commands as a CI step in a disposable repository. The shell must preserve a nonzero exit. Store the JSON report as an artifact even if the gate fails. Do not add a production workflow until the test population and release policy are agreed.

~~~bash
python evaluation.py --self-test
python evaluation.py --split all --candidate repaired --gate > eval-report.json
~~~

5. Transfer: a warehouse assistant reports that a stock transfer is blocked, but it queried another plant first. Design an eval that detects this despite a correct final status. Explain which data the application owns, which operations need authorization, and how you would collect trusted execution evidence. Do not assume any specific SAP movement or transaction behavior.

<details>
<summary>Hints and acceptance criteria — open after trying</summary>

<p>H01 is MISMATCH and H03 is INSUFFICIENT under this fixture's exact rule. A universal all-events check over an empty list returns true, so the old style of grader can miss the empty-trace failure. The corrected grader must reject a wrong plant or record argument even if the output is correct. For a timeout, distinguish unavailable evidence from failure of execution and test the permitted escalation or retry. For the warehouse transfer, scope the permitted read to the requested plant, capture the actual operation and arguments at the tool boundary, and grade them separately from the narrative. A passing output check cannot repair an authorization violation.</p>

</details>

### 3.6 Mastery checkpoint

You can move on when you can write a new case without inspecting a candidate answer, identify why the candidate's higher pass count must not permit release, demonstrate a failed grader test before restoring it, explain how a public holdout differs from a blind one, and state what extra evidence is needed for a real model comparison.

Speak for 60 seconds in English: “The candidate improved our average evaluation result but failed the release gate. What failed, why does it matter, and what evidence would make you approve the repaired version?” Tomorrow, reconstruct the input → run → trace → grader → gate flow from memory. In one week, repeat the task with a different business process and one new failure class.

Next, we will make the system retrieve relevant policies. We will evaluate evidence retrieval separately from answer generation so that a missing document does not become a mysterious model failure.

### 3.7 Optional experiment: grade learned behavior, not the model's own score

Three training runs can all look excellent on the examples they saw and still fail on the same business boundary. In this experiment, the reviewer owns a fixed reference matrix. The candidate receives only two input IDs and returns generated token IDs and a first-token probability. The reviewer does not call the candidate's expected-label or acceptance functions.

Download [decoder_eval.py](../decoder_eval.py) and [tiny_decoder.py](../tiny_decoder.py) from the same revision. Use the optional PyTorch environment from section 1.6.1 (Python 3.13.5 and PyTorch 2.10.0+cpu for the recorded run). On macOS run `python3 decoder_eval.py --self-test` and `python3 decoder_eval.py > eval-report.json` using that environment; on Windows use its Python interpreter, for example `.venv\Scripts\python.exe decoder_eval.py --self-test` and `.venv\Scripts\python.exe decoder_eval.py > eval-report.json`.

~~~text
Reviewer: fixed cases and reference labels
      | source ID, target ID only
      v
Candidate: train from scratch -> generate two tokens
      | actual output + probability
      v
Reviewer: exact match -> group scores -> release decision
      ^
      | same case IDs, normal-code baseline
~~~

**Predict before running:** will changing the initialization seed repair the missing-target behavior? Will a correct first token followed by an incorrect ending pass the grade? Should the deterministic comparator be replaced if the model gets all training cases right?

The reviewer uses 20 distinct inputs: 14 training pairs, two public withheld known pairs and four missing-target cases. It checks the advertised training split, compares both candidates with the same reference labels, and requires the exact status and EOS. Probability is diagnostic, not an authorization threshold. Three fresh models use seeds 42, 43 and 44 with the same data and optimizer.

| Seed | Training | Withheld | Missing | Wrong output with first-token probability >= 0.99 |
| --- | ---: | ---: | ---: | ---: |
| 42 | 14/14 | 1/2 | 0/4 | 5 |
| 43 | 14/14 | 1/2 | 0/4 | 1 |
| 44 | 14/14 | 1/2 | 0/4 | 1 |

Observed on 2 December 2026 on CPU with one thread. The normal-code baseline passed 20/20 for each run; all three learned candidates failed the all-cases gate. That is 60 model observations but only 20 distinct inputs. Repeated seeds probe training variability, not 60 independent production cases. The public withheld group is too small for a meaningful reliability claim, and this matrix is not a blind test. The first-token probability is not the probability that the full answer is correct.

**Break/fix:** in a disposable copy, replace the final equality check in grade with `tokens[0] == label`, keeping the length/type checks. The self-test must fail for [6, 6]. Restore it; four test methods must pass. Then remove the missing group from a proposed release metric and explain why the resulting score hides the critical failure. The script reports its candidate gate in JSON; a zero process exit only means the experiment completed.

**Transfer:** a supplier quotation reader has a missing currency field. Before building a model, write a separate set of accepted outputs for known and missing currencies. Add an incorrect ending or unsupported currency case, and make a reviewer that does not use the candidate's own label function. Keep the missing-currency rule in normal code. Explain in English why repeating a training seed is different from collecting a new case. Acceptance: reproduce the three reports, preserve group counts, catch the mutation, and show a new independently specified case that fails a deliberately weak grader.

<details>
<summary>Hints and reference reasoning (after attempting)</summary>

<p>All three seeds can share a systematic gap because none learned the missing-input examples. Check both tokens, not just the status. If a supplier currency is missing, the safe outcome is an explicit insufficient-evidence result; no guess is allowed. Test the actual output against a reference written before running the candidate. A truly blind evaluation needs an independently controlled dataset and separation of tuning from final testing. This lab separates grading code and labels, not process privileges or a malicious candidate.</p>

</details>

Sources checked 2 December 2026: [PyTorch 2.10 reproducibility](https://docs.pytorch.org/docs/2.10/notes/randomness.html) (updated 3 October 2025; seeds do not guarantee cross-platform equality), and [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) (living documentation; task-specific and edge-case evals, not an API dependency). Do not use neural inference for exact field comparison. Use a model only where interpretation adds value and the application can check its authority and evidence.

### 3.8 Optional experiment: valid output, wrong business decision

A migration team asks a small instruction model to compare two values. Its first prompt produces a list of all allowed labels, not a verdict. The team writes clearer rules. Now every answer has the right format, but the model declares a match even when a value is missing. Would a format-only release gate detect this?

The experiment uses six synthetic cases: A and F are equal, B and C are unequal, D and E contain one null. The expected labels are specified before generation. In this exercise null means unavailable, and zero is a known value. These are fixture rules, not SAP field semantics.

~~~text
Reference labels (reviewer only) ------------------+
                                                   |
Case inputs -> brief or explicit prompt -> model   |
                 -> generated IDs -> text + EOS    |
                 -> completion -> format -> exact comparison
                 -> diagnostic report (not a release gate)
~~~

Download [pretrained_eval.py](../pretrained_eval.py) and [pretrained_probe.py](../pretrained_probe.py) from the same revision. Reuse the Python environment and installation commands from section 1.6.2. The observed run used Python 3.12.16, torch 2.10.0+cpu, Transformers 4.57.4 and two CPU threads. The same pinned SmolLM2-135M-Instruct checkpoint and verified weight digest are used. The first run needs a network download; no credentials, paid API or business data are required.

**Predict first:** if the explicit prompt makes every answer a valid label, will it necessarily improve business accuracy? What should happen if the output says MATCH but never reaches the configured end-of-sequence (EOS) token?

On macOS, using the existing virtual environment:

~~~bash
.venv/bin/python pretrained_eval.py --self-test
.venv/bin/python pretrained_eval.py > eval-report.json
~~~

On Windows:

~~~powershell
.venv\Scripts\python.exe pretrained_eval.py --self-test
.venv\Scripts\python.exe pretrained_eval.py
~~~

Save the JSON as UTF-8 if you redirect output on Windows. The test command needs no model packages. The second command runs 12 greedy generations, with at most 256 prompt tokens and 16 new tokens each. It decodes the newly generated IDs, not the input prompt. The configured stop token is checked separately from text parsing. In this implementation, a length-limited generation without EOS is incomplete even if its text looks correct.

The grader checks completion first, then whether the stripped text is exactly one allowed label, then equality with the reference. It does not ask the model to grade itself. A successful script exit means the experiment produced a report, not that the model is fit for release.

| Observed on six cases per variant | PASS | WRONG | FORMAT | INCOMPLETE |
| --- | ---: | ---: | ---: | ---: |
| Brief prompt | 0 | 0 | 6 | 0 |
| Explicit rules | 2 | 4 | 0 | 0 |

Actual [hosted run 47030659884](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/47030659884), 3 December 2026 UTC, revision [a8f1179](https://github.com/dkharlanau/dkharlanau.github.io/commit/a8f11794de1b3c3e3b11f5fbc6170cc7d5a9d4ad). The downloaded ZIP digest matched GitHub metadata. All twelve rows were regraded independently against the six reference labels, with no missing or duplicate case/variant pair. See the progress register for evidence hashes.

Every brief answer listed the three options rather than choosing one. Every explicit answer was MATCH. All twelve reached EOS. Format success rose from 0/6 to 6/6, but exact accuracy rose only from 0/6 to 2/6. The explicit prompt incorrectly marked both unequal cases and both missing-evidence cases as matches. This is a concrete failure of the business contract, not a transport or JSON problem.

Do not infer the internal reason for these errors from the answers alone. The model may not follow the comparison instruction reliably; the experiment does not isolate why. A larger model, constrained decoding or different examples might change behavior, but none of these alternatives removes the need for semantic evaluation. Constrained decoding can restrict the vocabulary of the verdict without making that verdict correct.

**Break/fix:** in a disposable copy of the script, change the final line of grade so any valid label returns PASS. Predict which test fails, run the self-test, and restore the original. Next, take a correct label from the report and set ended to false in a copy. Independently regrade it as incomplete. Do not edit the original evidence.

**Transfer:** design a supplier-quotation checker with known equal, unequal and unavailable currency values, including a currency code with leading or trailing whitespace. Specify normalization before writing the expected results. Create six new paired cases, ask a colleague to retain two extra cases outside your development set, and compare a model with normal code. Keep the deterministic comparator responsible for the exact decision; a model can propose an explanation, subject to an evidence check.

<details>
<summary>Hints and acceptance criteria — after attempting</summary>

<p>A format-only grader would report 6/6 for the explicit variant, including four incorrect decisions. A constant MATCH baseline also gets 2/6 here; the measured model did not outperform that trivial strategy on the explicit prompt. Under the fixture rules the deterministic comparison is simply: if either input is None, return INSUFFICIENT; otherwise compare the two values. Check it against independently authored labels. Your transfer passes when every case and both variants are present, missing evidence cannot become MATCH, format and completion have separate counts, and a correct-looking but incomplete output fails. Keep the unseen cases separate from tuning.</p>

</details>

Explain in English, without looking at the table: why does a better output contract not imply a better decision? Which layer owns the exact comparison, and which model task would justify further testing? Tomorrow, reproduce the four-way grader from memory. In a week, apply it to a new domain.

Sources checked 2 December 2026: the [SmolLM2 model card](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) shows chat-template generation, and [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) describes task-specific evaluation. The versioned Transformers generation documentation could not be retrieved; the experiment is tied to the exact installed version and inspected code, not a claim about other versions. These six public cases are a diagnostic, not a blind holdout, representative benchmark, production reliability estimate or live judge calibration. No HTTP provider, SAP system or production action was involved.

#### 3.8.1 Audit the measurement before trusting the score

A report can say PASS for every row even when the generated labels are wrong. The release engineer must not rely on the same code that produced those grades. Use [audit_pretrained_eval.py](../audit_pretrained_eval.py) to check the receipt against a separate, fixed reference matrix.

~~~text
Producer: model -> text, completion, count, claimed grade
                           |
                           v
Reviewer: pinned identity + required pairs + independent labels
                           -> recalculate grades -> compare -> count
~~~

The reviewer does not import the producer or its grader. It first checks the claimed model and weight identity, then requires exactly one row for every case and prompt variant. It checks the types and token budget and regrades the text. For this fixed probe only, a non-EOS result must exhaust the 16-token limit. A different serving contract may have other stop reasons. A missing observation is not a wrong answer; it means we cannot compare the complete experiment.

From the same course revision, run on macOS or Linux with Python 3.10 or later (no model dependencies for the audit):

~~~bash
python3 audit_pretrained_eval.py --self-test
python3 audit_pretrained_eval.py --report eval-report.json
~~~

On Windows use `py -3 audit_pretrained_eval.py --self-test` and `py -3 audit_pretrained_eval.py --report eval-report.json`. The report comes from the previous experiment. The three local test methods passed on Python 3.13.5 on 3 December 2026 UTC. A synthetic constant-MATCH receipt is consistent but has only two correct cases out of six in each variant. Nine corrupt-receipt subcases are rejected. The independent hosted audit step passed in [Course CI 47090790645](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/47090790645) at revision 91c08a6; this pass inspected job status, not the downloaded receipt.

**Predict, then break:** take a copy of a report and change one wrong grade to PASS while keeping the text unchanged. Predict the exit status. Run the audit and check the error. Remove the comparison with the producer's grade in a disposable copy of the auditor: the corrupt-receipt test must fail (observed: one failure, exit 1). Restore it and repeat. Also delete a row and confirm that the audit rejects incomplete coverage.

**Transfer:** write six new supplier-currency cases before running the model. Give only the inputs to the candidate runner; a separate reviewer should retain the labels, lock the candidate version and regrade all outputs. Keep the unseen cases out of this public repository. The transfer passes when a missing or duplicated observation, a forged grade and a changed expected label each fail the audit. Explain in English why a consistent report with a low accuracy is useful evidence, and why even a consistent high score might not justify release.

<details>
<summary>Hints and acceptance criteria — after attempting</summary>

<p>Do not compute the expected answer from the candidate's grade. The claimed identity and completion flag are not independent runtime observations; they could be fabricated together with a plausible answer. A trusted collector and retained raw token or provider evidence would address that different problem. This audit checks consistency, not authenticity, and the fixed six cases are public, not blind. Keep this narrow checker for the pinned experiment; do not treat it as a universal eval platform.</p>

</details>

Methodology: [OpenAI model optimization](https://developers.openai.com/api/docs/guides/model-optimization) and [evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices), living documentation checked 3 December 2026 UTC. They motivate separate evaluation data and task-specific grading; the exact audit contract above is our teaching choice.

#### 3.8.2 A different case ID is not a different experiment

A team copies a development example into its final test, changes the record ID and calls it unseen. The model may have learned the answer during tuning. A perfect score on that copy would not tell us how it handles new cases.

In this fixture the comparison of two values is symmetric. If we exchange source and target, the expected verdict stays the same. That property does not hold for directional tasks, such as deciding which system needs correction. Define equivalence for your task before splitting the data.

~~~text
Reviewer defines task and groups -> development cases -> candidate tuning
                         |
                         +-> retained test cases (separate access)
                                     |
                       frozen candidate -> inputs only -> outputs
                                     |
                         independent labels -> grade -> decision
~~~

Download [split_audit.py](../split_audit.py) and [eval_cases.json](../eval_cases.json) from the same revision. The audit compares all development/holdout pairs, ignores IDs for the semantic comparison, and checks shared business-partner IDs separately. It compares exact strings and nulls without converting them to numbers. For this task only, it also checks swapped values.

**Predict first:** will changing a case ID hide a copy? Is the string 00 equivalent to 0 under these fixture rules? Does passing this check mean a candidate never saw the cases?

Run with Python 3.10+ and the standard library. On macOS or Linux:

~~~bash
python3 split_audit.py --self-test
python3 split_audit.py --dataset eval_cases.json
~~~

On Windows use `py -3 split_audit.py --self-test` and `py -3 split_audit.py --dataset eval_cases.json`.

Observed on 3 December 2026 UTC, Python 3.13.5: five test methods passed. The current public dataset has six development and six holdout rows (36 cross-split pairs), with zero exact, swapped or shared-record pairs. The command exits 0, but blind_holdout_established is false. A copied case, swapped values or a shared record fails the narrow gate; four malformed-input subcases are also rejected.

**Break/fix:** in a copy of the dataset, replace H01's source and target with D01's values but keep its different ID and BP. Expect exit 1 and the pair D01/H01. Then exchange those two values and inspect the swapped or exact classification; D05 already contains the opposite order. In a disposable code copy, replace the symmetric comparison condition with False. The swapped-values unit test fails (observed: one failure, exit 1). Restore it.

**Independent transfer:** for a supplier-price explanation task, ask a separate reviewer to retain six new synthetic cases and expected answers outside the public repo and the developer's access. Group cases by supplier quotation or template family before splitting. Freeze candidate source, prompt, model revision and scoring rules before handing over test inputs. The reviewer runs the frozen candidate, records raw outputs, and compares them with retained labels. Report the number of distinct cases and each failure class; if you tune against these results, retire this set as a final test and request a fresh one.

<details>
<summary>Hints and acceptance criteria — after attempting</summary>

<p>Different identifiers do not remove semantic overlap. Do not normalize leading zeros unless the business contract says they are irrelevant. The transfer passes when you can show a frozen revision, separate reviewer-held labels, complete case coverage, an example of a disguised duplicate rejected by your grouping rule, and a report that distinguishes test failure from missing evidence. No private cases should be committed. Explain in English why the public check cannot prove secrecy, training-data exclusion, or independence of related examples.</p>

</details>

For large datasets, replace the quadratic pair scan with indexed equivalence keys and investigate template or document-family overlap. Do not use symmetric grouping for directional corrections. A shared BP is a conservative signal for this exercise, not automatically a defect in every temporal evaluation. Grouping and deduplication reduce particular leakage risks; they do not make a public set blind or representative.

Sources checked 3 December 2026 UTC: [OpenAI model optimization](https://developers.openai.com/api/docs/guides/model-optimization) and [evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices), living documentation. The grouping policy and local gate are course-specific, not provider requirements.

#### 3.8.3 Optional lab — Freeze the evaluation before seeing the score

After seeing a failed migration case, a developer changes the prompt. A reviewer also corrects an expected label. Both changes might be justified, but the new score no longer measures the original candidate against the original test. Keep the old experiment intact and give the next one a new identity.

The reviewer needs two kinds of evidence: the exact candidate bytes and a commitment to the hidden cases. A commitment is a digest retained before evaluation. It makes a later change detectable against that retained value; it does not make a dataset secret or prove who ran the program.

~~~text
Developer: freeze runner + configuration + grader
Reviewer: retain labeled cases + private random nonce
                    -> retain commitment before run
Frozen candidate -> test inputs only -> raw outputs
Reviewer: verify bytes against original receipt -> grade
~~~

Download [freeze_eval.py](../freeze_eval.py) from the same course revision. It uses SHA-256 over three named byte strings and over a fixed prefix, a 32-byte nonce and the labeled case bytes. A nonce is a random value used here once per commitment. Keep it with the labeled cases, outside the developer's access. Without it, someone who knows the small set of possible labels could try each one against a plain hash. The fixed zero nonce in the unit tests is only a reproducible fixture.

Predict: will reordering the artifact dictionary change the receipt? Will adding a newline to the case file change it? What happens if someone replaces both the cases and the retained receipt?

Run with Python 3.10+ (standard library only) on macOS or Linux:

~~~bash
python3 freeze_eval.py --self-test
python3 freeze_eval.py
~~~

On Windows use `py -3` instead of `python3`. Observed with Python 3.13.5 on 3 December 2026 UTC: five tests passed. Six drift subcases reject changes to the candidate, configuration, grader, label, case-file bytes or nonce. The demo prints unchanged_verified=true, blind_holdout_established=false and runtime_observed=false; the commitment changes on each run because the nonce is fresh.

**Break/fix:** in a disposable copy, change the comparison in verify to an always-false condition. The drift tests must fail (observed: six failures, exit 1); restore the comparison and repeat. The reissued-receipt test intentionally succeeds even after a label changes: a self-generated new receipt is not an independent witness.

**Transfer:** use the functions on three actual local files (runner bundle, a configuration with exact model revision, prompt and generation parameters, and grader bundle), reading each with Path.read_bytes(). Have a separate reviewer create and retain the labeled case file, nonce and original receipt before running the candidate. Send inputs without labels to the frozen runner, retain raw outputs by case ID, then verify the original bytes and grade separately. A single-file hash is insufficient if imported code, dependencies or model weights can change; pin the complete runnable environment as part of the bundle.

<details>
<summary>Hints and acceptance criteria — after attempting</summary>

<p>The reviewer must hold the original receipt through a trusted channel. A later digest does not establish time, authorship or access separation. Show an unchanged verification, a rejected configuration change and a rejected label change. If the reviewer tunes the candidate after seeing the results, retire the set as a final test. Explain in English why a digest is useful for integrity but cannot prove that the runner actually used those bytes. Repeat tomorrow without the example, then transfer to supplier-price explanations in a week.</p>

</details>

For a small development-only experiment, a versioned public fixture is simpler. Use a separate custodian and a trusted execution record when final-test independence matters; do not build an in-house cryptographic attestation system from this teaching helper. No blind holdout, model call, signature, trusted timestamp or isolated execution is demonstrated here.

Sources checked 3 December 2026 UTC: [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) (living guidance), Python 3.13 [hashlib](https://docs.python.org/3.13/library/hashlib.html) and [secrets](https://docs.python.org/3.13/library/secrets.html). The receipt format and separate custody workflow are course-specific.

#### 3.8.4 Optional lab — Let the reviewer own the test file

A developer reports 100% accuracy on a migration test, but the runner includes the expected labels and silently drops a timed-out case. Even a well-designed prompt cannot repair that measurement. The reviewer needs to own both the denominator and the reference answers.

Download [review_external.py](../review_external.py). Unlike the public diagnostic in 3.8, this tool accepts a separate labeled file. It does not contain the evaluation cases in the scoring function. The public unit tests are only examples.

~~~text
Reviewer: labeled cases + retained freeze receipt
    -> prepare: ID and input fields only
    -> candidate runner: one raw output per ID
    -> reviewer: validate exact ID coverage, then grade against retained labels
    -> gate: 0 all correct; 1 valid evaluation with failures; 2 invalid evaluation
~~~

The join uses the case ID, not the array position. A missing output is an invalid evaluation, not a smaller denominator. A runner should explicitly record an unfinished generation with ended=false. The reviewer does not accept a grade field from the candidate. Note that ended is still a claim from the runner unless independently observed.

Save this public practice fixture as cases.json in a disposable directory outside the public repository:

~~~json
[
  {"id":"X","source":1,"target":null,"expected":"INSUFFICIENT"},
  {"id":"Y","source":1,"target":0,"expected":"MISMATCH"}
]
~~~

Save the following **scripted** responses as outputs.json; they are not model responses:

~~~json
[
  {"id":"Y","text":"MISMATCH","ended":true},
  {"id":"X","text":"INSUFFICIENT","ended":true}
]
~~~

Predict whether reversing the output order changes the score, whether an unfinished correct label passes, and what happens if the candidate omits X. Run on macOS/Linux with Python 3.10+ and no external dependency:

~~~bash
python3 review_external.py --self-test
python3 review_external.py --cases cases.json > inputs.json
python3 review_external.py --cases cases.json --outputs outputs.json
~~~

On Windows use py -3; in PowerShell 7 use Set-Content -Encoding utf8NoBOM if saving JSON from a string. Keep cases.json with the reviewer and give only inputs.json to the candidate. The script restricts file size to 256 KiB and rows to 1,000, checks the exact fields and types, rejects repeated JSON keys, and refuses missing, duplicate or foreign IDs. These are lab limits, not universal dataset standards.

Observed locally under Python 3.13.5, 3 December local / 4 December UTC: four unit tests passed, the projected inputs omitted expected, the valid practice receipt scored 2/2 (exit 0), changing Y to MATCH scored 1/2 (exit 1), and an empty output array was rejected (exit 2). No model ran.

**Break/fix:** in a disposable copy, replace the exact label equality with a test that the output belongs to the allowed label set. The wrong-label test must fail; restore the equality and rerun. This mutation caused one failing test in the observed run.

**Independent transfer:** ask a reviewer to write six new synthetic cases with at least one missing value and both mismatch directions. Freeze the candidate, configuration and grader as in 3.8.3 before sharing only the projected inputs. Have the candidate produce raw text and completion state, not scores. Run the grader outside the candidate's directory. For these exact rules, also implement a deterministic baseline. A model is not justified merely because it matches that baseline.

<details>
<summary>Hints, solution and acceptance criteria — after attempting</summary>

<p>Join by ID, require all six rows, and treat wrong, malformed and incomplete outputs as separate failures. The reviewer should retain the original labeled bytes, nonce and receipt; verify them after the run. For exact comparisons the baseline returns INSUFFICIENT if either value is missing, MATCH if both are equal, otherwise MISMATCH. Show six input rows without labels, six raw output rows, an unchanged score after reordering and a rejected missing row. Explain in English why a valid file and a passing score do not prove an independent execution. Tomorrow, repeat with invoice quantity flags rather than migration flags.</p>

</details>

Do not use this exact grader for open-ended explanations. A rubric, independent human judgments and source-level checks are needed there. A separate file does not prove blind custody, label correctness, runner identity or actual execution. The report explicitly leaves both blindness_verified and runtime_verified false. An independent reviewer must still perform the transfer exercise; no such reviewer or live model run is claimed here.

Sources checked 3 December 2026 local time: [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) (living guidance) and [Python 3.13 JSON decoder](https://docs.python.org/3.13/library/json.html) (object_pairs_hook). The file schema, size limits and exit policy are course decisions.

#### 3.8.5 When a holdout cannot be new

A reviewer creates six new case IDs for the binary migration exercise, and the candidate passes all six. Is this evidence of generalization? Not necessarily. Each input field has just three valid values: missing, zero and one. There are only nine ordered input pairs. New IDs cannot create new input combinations.

For this small, deterministic contract, review the business truth table separately from the implementation. Test every pair instead of sampling. Keep authorization and transport tests separate; nine pairs do not cover those layers.

~~~python
from itertools import product

VALUES = (None, 0, 1)
# Rows: source; columns: target. Order: missing, 0, 1.
TABLE = (
    ("INSUFFICIENT", "INSUFFICIENT", "INSUFFICIENT"),
    ("INSUFFICIENT", "MATCH", "MISMATCH"),
    ("INSUFFICIENT", "MISMATCH", "MATCH"),
)


def baseline(source, target):
    if source is None or target is None:
        return "INSUFFICIENT"
    return "MATCH" if source == target else "MISMATCH"


pairs = list(product(VALUES, repeat=2))
failures = [
    (s, t) for s, t in pairs
    if baseline(s, t) != TABLE[VALUES.index(s)][VALUES.index(t)]
]
print(f"Covered {len(pairs)} pairs; disagreements: {failures}")
raise SystemExit(1 if failures else 0)
~~~

Save this as label_audit.py in a scratch directory. Before running, predict the number of MATCH, MISMATCH and INSUFFICIENT cells. Run with Python 3.10+ (standard library only): `python3 label_audit.py` on macOS/Linux or `py -3 label_audit.py` on Windows.

Observed on 4 December 2026 under Python 3.13.5: Covered 9 pairs; disagreements: [], exit 0. Changing the missing-value condition from or to and produced four disagreements, exit 1. This is an exhaustive check of a public toy rule, not a model run or an independent human review. The table is an explicit reference, but a shared misunderstanding of the business rule can still affect both implementations.

**Break/fix:** make that mutation in a scratch copy. Identify which four input pairs fail and restore the original rule. Next, change one reference cell without changing the baseline. The audit should detect a disagreement, but it cannot tell you whether the implementation or the reference is wrong. Ask the rule owner to settle that question before release.

**Independent transfer:** for an invoice quantity classifier, introduce a separate ambiguous free-text explanation task after the exact comparison. Enumerate the finite exact rules where practical, but keep reviewer-owned explanation examples outside the candidate directory. Freeze the prompt and rubric before collection; use genuinely different scenarios, not renamed IDs. Do not send the exact comparison to a model merely to create an AI evaluation.

<details>
<summary>Hints, solution and acceptance criteria — after attempting</summary>

<p>The table contains two MATCH, two MISMATCH and five INSUFFICIENT cells. The mutation fails exactly when one value is missing. Acceptance: nine unique ordered pairs, no disagreement in the repaired run, nonzero exit for each mutation, and an English explanation of why exhaustive rule coverage does not establish language generalization. Tomorrow, repeat with three valid numeric values plus missing and predict the new number of pairs before running.</p>

</details>

Sources checked 4 December 2026: [Python 3.13 itertools.product](https://docs.python.org/3.13/library/itertools.html#itertools.product) (Cartesian product) and [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) (task-specific evaluation guidance). The finite input domain and reference table are course-specific decisions.


### Read more

- [System boundaries](/labs/ai-ready/system-boundaries/)
- [Evals and reliability](/labs/ai-ready/evals-reliability/)
- [Ollama chat API](https://docs.ollama.com/api/chat) — request/response contract.
- [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) — evaluation methodology, not a requirement to use its hosted Evals platform.

[Course home](../) · [Next: connected systems](../connected-systems/)
