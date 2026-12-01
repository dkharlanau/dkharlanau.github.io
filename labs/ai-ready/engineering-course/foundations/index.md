---
layout: default
title: "AI Engineering 01–03 — Foundations"
description: "Build a small model application, inspect inference and evaluate it before adding complexity."
permalink: /labs/ai-ready/engineering-course/foundations/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-01
hide_global_cta: true
tags: [ai, engineering, learning, agents, evals]
career_impact: mapped
career_skills: [ai-readiness, ai-evaluation]
---

[AI Ready](/labs/ai-ready/) / [AI Engineering Course](/labs/ai-ready/engineering-course/)

# Phase 1 — Foundations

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

### 1.7 Prove you can explain it

Without looking at the lesson, give a 60-second answer in English: “What happens after my application sends a prompt, and why can a low-temperature model still be wrong?” Include tokens, logits, selection, cache and the application evidence boundary.

Return tomorrow and explain the difference between model weights and KV state. A week later, predict what happens to latency and memory if a second independent long-context request arrives. Then identify which measurements would actually confirm your prediction.

Do not use an LLM to establish the equality of two known fields. In our project, normal code remains the authoritative comparator. The model can interpret a request and explain the verified result.

**Source scope:** official versioned Tokenizers and Transformers references and the 2023 PagedAttention paper, checked 1 December 2026. The sample contains invented logits, byte encoding, seeded draws and an analytical cache estimate; no trained-model accuracy, speed or memory benchmark is claimed.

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

With stream false, the example waits for the entire response. In streaming mode, local Ollama sends successive newline-delimited JSON objects. Partial content may look complete before generation finishes. Treat the chunks as provisional; assemble the content, verify termination, then parse and validate the final proposal. Do not execute tools from partial text. See [Ollama streaming](https://docs.ollama.com/api/streaming), checked 1 December 2026. Streaming and retry logic are design exercises here, not implemented or tested in application.py.

If a trusted local model is already installed, inspect its tag with ollama list, record the runtime version, then try:

~~~bash
python3 application.py --ollama YOUR_INSTALLED_MODEL --bp 100
python3 application.py --ollama YOUR_INSTALLED_MODEL --bp 300
~~~

The five-second blocking timeout may be too short for cold model loading. Change it deliberately, record the configuration, and distinguish server startup time from generation. Do not send any client data, use cloud-routed model tags, or introduce API keys in source code. The actual Ollama runtime and model were not available for this editorial test.

### 2.5 Break and fix

1. Basic: change GOOD to use record:999. Predict the outcome of the ok scenario and explain why the HTTP request still succeeds. Restore the fixture.
2. Intermediate: remove the semantic check from validate. Run the tests and identify which assertion detects the regression. Restore it. Add a new subcase where a response looks correct but contains an unexpected business_status field.
3. Advanced: extend the adapter to handle a fake server that sends HTTP 503 once, then 200. Allow at most one retry, only for the approved inference operation, and account for both attempts. Add a test where a server remains unavailable. Separately add a delayed-response fixture to test TIMEOUT without changing the real model timeout. State how you would implement a total deadline.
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

A team says its AI is better because the new answer sounds more professional. That tells us nothing about whether it solves the right problem. Define success before optimizing the model.

An evaluation case contains an input, expected outcome or rubric, and the evidence needed to judge it. An eval runner executes the application; a grader decides whether each outcome meets the criteria. An experiment report compares a named configuration with a baseline on the same cases.

~~~bash
python lab.py --mode baseline
python lab.py --gate
python lab.py --self-test
~~~

Read the eight synthetic cases. A response is accepted only when its status, exact evidence reference and recorded tool events satisfy the small grader. The recorded trace is generated by this toy runtime; it is not an external audit of the system. The weak mock has no evidence and guesses a mismatch; the other mock computes the status deterministically. The difference measures the teaching design, not model improvement.

Add an unseen case before tuning your prompt. Keep some cases out of development so that you can test whether a change generalizes. Test negative scenarios: a missing record, an unauthorized write, conflicting evidence, invalid output, unavailable tools. Run multiple repetitions when comparing real model configurations. Keep per-case failures, not just an average.

**Build.** Add a new synthetic case with a valid record and misleading request wording. Write the expected result first. Change grade to reject a correct status with an incorrect evidence reference. Inspect the fail reason. Then create a separate test set and avoid including it in prompts.

**Advanced exercise.** For an open-ended explanation, define a human rubric: factual accuracy, evidence, uncertainty and actionable next step. Calibrate an LLM judge against independent human labels before relying on it. Keep deterministic checks for exact fields and safety rules.

**Exit test.** Explain to a manager why an eight-out-of-eight mock result is not evidence of model reliability. The correct answer should mention synthetic coverage, deterministic behavior, unseen cases and real execution traces.

### Read more

- [System boundaries](/labs/ai-ready/system-boundaries/)
- [Evals and reliability](/labs/ai-ready/evals-reliability/)
- [Ollama chat API](https://docs.ollama.com/api/chat) — request/response contract.
- [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) — evaluation methodology, not a requirement to use its hosted Evals platform.

[Course home](../) · [Next: connected systems](../connected-systems/)
