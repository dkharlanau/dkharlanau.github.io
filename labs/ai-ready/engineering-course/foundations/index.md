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

## 2. Your first model application

A chat interface hides a crucial engineering boundary. Your program sends messages over an API, receives a response, validates it, and decides what to do. An API error is not a business answer. JSON syntax is not semantic correctness. A valid JSON object can contain a wrong status.

Open [lab.py](../lab.py). The function local_model sends a JSON request to a locally running Ollama server. The function run supplies synthetic evidence and checks the returned structure and references. The function execute is an independent read-only tool allowlist. The real adapter is optional.

~~~python
def decide(record):
    if record["source"] is None or record["target"] is None:
        return "INSUFFICIENT"
    return "MATCH" if record["source"] == record["target"] else "MISMATCH"
~~~

Notice that this operation is exact. A language model is not needed to compare two values. A model becomes useful when we must interpret an informal question or explain the evidence to a human.

**Build.** Run the offline lab. Read the two mock modes and the JSON returned by evaluate. Change the local model prompt to require a short explanation in a separate field, validate its type, and compare what changes. Never include secrets in logs. If no local model is available, inject an invalid mock response instead and verify the error path.

**Experiment.** Stop the local runtime and invoke the adapter. Inspect how ERROR differs from INSUFFICIENT. The first means execution failed; the second means evidence is incomplete. A production system must also distinguish permission denial and unknown execution outcome.

**Check.** Why not return raw model text to the application? Because downstream code needs an explicit contract, and a valid-looking model response is still untrusted input.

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
