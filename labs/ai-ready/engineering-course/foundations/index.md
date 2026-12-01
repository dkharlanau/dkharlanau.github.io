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

## 1. Inside a language model

Imagine two people ask the same model the same question. One receives the correct answer; the other receives a convincing mistake. A language model generates tokens conditioned on its input. It does not retrieve an authoritative business record simply because you ask for one.

A token is a unit used by the model, not necessarily a word. Inference is the computation that produces output from an already trained model. The input window contains instructions, conversation, evidence and tool results; it has finite capacity. Sampling changes how candidate tokens are selected. Low temperature can reduce variability but does not guarantee correctness or exact reproducibility. Reasoning behavior depends on the model and provider; do not infer it from answer length.

**Mental model:** model weights + current context + decoding settings → generated tokens. Model output is a proposal, not a committed business decision.

For deployment, distinguish model weights (stored parameters), activations (intermediate computation) and the KV cache (stored attention keys/values for prior tokens in many transformer implementations). Quantization can reduce memory requirements at a possible quality cost. The serving layer and model architecture determine the actual trade-off.

**Experiment.** Install a trusted local model using Ollama or an equivalent runtime. If you cannot use a model yet, start with the offline mock. Ask the same question three times: “The source value is 1. The target value is unknown. Is this a mismatch?” Record outputs, model version, settings and elapsed time. Repeat with a precise requirement to abstain without complete evidence.

**Transfer.** Would a longer context automatically make the answer correct? No: relevant evidence can still be absent, stale, or ignored. Context length is a capacity, not a truth guarantee.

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
