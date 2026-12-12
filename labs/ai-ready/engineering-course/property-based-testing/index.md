---
layout: default
title: "Beyond Happy Paths — Property-Based Testing with Hypothesis"
description: "Learn to define business invariants, find small counterexamples, test agent state and review AI-generated tests with Python Hypothesis."
permalink: /labs/ai-ready/engineering-course/property-based-testing/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-06
hide_global_cta: true
tags: [ai, engineering, testing, hypothesis, agents]
career_impact: mapped
career_skills: [ai-evaluation, ai-agents-mcp]
---

[AI Engineering Course](../) / [Evals](../foundations/) / [Harness engineering](../reliable-systems/)

# Beyond happy paths: testing what must always be true

**Elective lab · 60–90 minutes · Python 3.11+ · after module 3, revisit after module 7.**

An AI coding agent writes a migration utility. Fifty tests pass. Then a customer ID beginning with zero loses a digit, a deliberate empty value is ignored, or a retried request opens a second review ticket.

The problem is not that fifty is a small number. The problem is that those tests may ask fifty variations of the same question.

I prefer to start with a different question: what must remain true even when the input is unusual, incomplete, repeated or out of order? A business contract gives us something we can test without asking the model whether its own answer is correct.

By the end of this lab, you can turn a business rule into an executable property, use a generator and read a counterexample, distinguish a test oracle from a test input, and test a sequence of agent actions against a small reference model. All data and services here are fictional. Nothing connects to SAP or a model.

## 1. From examples to properties

An example test fixes input and expected output. It is still useful for a known defect, a specific tax case, or an agreed business example. Property-based testing (PBT) instead describes an input space and checks a general claim within that space.

A **strategy** describes how to generate inputs. A **property** expresses the expected rule. A **test oracle** decides whether the observed result is acceptable. **Shrinking** searches for a simpler input that still fails; it is not a promise of the globally smallest possible example.

For instance, assume our fictional interface accepts exactly ten ASCII digits and treats IDs as strings. This is a local contract, not a universal SAP numbering rule.

~~~python
def normalize_customer_id(value: str) -> str:
    return str(int(value))  # deliberately broken
~~~

A familiar ID without leading zeros passes. An ID such as "0000000042" becomes "42". The failure is not in arithmetic. We have treated an identifier as a number.

~~~python
from hypothesis import given, strategies as st

@given(st.from_regex(r"[0-9]{10}", fullmatch=True))
def test_id_is_preserved(value):
    assert normalize_customer_id(value) == value
~~~

Predict a failing example before running the full lab. Then distinguish a legitimate conversion required by a mapping contract from accidental data loss. Never infer such a contract from the implementation.

The [Hypothesis tutorial](https://hypothesis.readthedocs.io/en/latest/tutorial/introduction.html) explains strategies and properties. [Hypothesis on PyPI](https://pypi.org/project/hypothesis/6.170.29/) records the pinned teaching release, published 5 December 2026.

## 2. Learn a vocabulary of properties

- **Preservation:** a transformation keeps the required identity, count or total. For duplicates, compare a multiset rather than a set.
- **Idempotency:** repeating the same operation under the same stable identity does not repeat its business effect. Equal payloads with different operation IDs can represent different intents.
- **Round trip:** decoding an encoding restores the defined meaning, not necessarily the original bytes.
- **Invariance:** protected fields or authorization decisions remain unchanged across permitted transformations.
- **Reference equivalence:** an optimized implementation agrees with a simpler, independently justified reference implementation.
- **Metamorphic relation:** if the input changes in a controlled way, the outputs must have a defined relationship. Reordering independent rows may leave a keyed result unchanged; reordering dependent events may not.

A property that only checks a result is a dictionary or that a function does not crash is usually too weak for a business guarantee. Think about a program that always returns an empty result. Which of your properties would reject it?

## 3. Run the experiment

Download [property_lab.py](./property_lab.py) and [property_tests.py](./property_tests.py) into the same new local directory. Use a disposable folder and a trusted package source. The main course's standard-library runner does not depend on Hypothesis; this optional lab has its own environment.

~~~bash
python property_lab.py
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install "hypothesis==6.170.29" pytest
python -m pip freeze > lab-dependencies.txt
python -m pytest property_tests.py -q
~~~

The first command runs five standard-library example tests. The second test command runs four generative tests and one rule-based state machine. Each uses bounded input sizes; the state machine is limited to 50 generated examples and 20 steps per example. These are budgets, not exact test counts or a measure of reliability.

The expected baseline is that all tests pass. The Hypothesis run and its exact dependency resolution remain to be verified on the review candidate; this page does not claim an observed generative result. Record your Python version, resolved package versions, source revision, exit code and any counterexample. The fixed examples remain useful if the optional dependency is unavailable.

## 4. Migration: the empty field is a value

Our simulated migration accepts a proposed field change only when the field already exists, is allowed by policy, and differs from the current value. An empty string is an explicit value, not a missing proposal. Unknown fields are ignored in this teaching contract. No output is written to a real system.

~~~python
current = {"name": "Alice", "country": "DE"}
proposed = {"name": "", "country": "PL"}
allowed = {"name"}
# expected patch: {"name": ""}
~~~

The generator builds varying current/proposed maps from a small field vocabulary, including empty strings and Unicode. The oracle checks both directions: every emitted change is authorized and different, and every eligible change is present. It also checks that the inputs have not been modified.

A rule that only checks for protected fields is not enough: an implementation that emits nothing would pass. Completeness and safety are separate properties.

**Break/fix experiment:** in a disposable copy, add "and value" to the eligibility condition in propose_patch. Predict which property and fixed example should fail. Run the tests, save the simplified failure, restore the implementation, and rerun. Do not weaken the assertion to make the test green.

## 5. Agent harness: retry is not a new intent

The simulated assistant can create a local review ticket only after authorization. It cannot write to ERP. The queue accepts an operation ID and a payload. It returns CREATED, REPLAY, CONFLICT or DENIED. Its snapshot exposes the accepted receipts.

The contract:

- An authorized new ID creates one receipt.
- An authorized replay with the same ID and payload creates no receipt.
- Reusing the ID with another payload is rejected without changing state.
- A denied request never changes state, even if its ID already exists.

Start with the fixed sequence: allow A/P1, allow A/P1, deny A/P2, allow A/P2. Predict each result and final snapshot. Then run the state-machine test. It generates combinations of IDs, payloads and authorization states, including repeated operations, and checks the real queue against a separate dictionary-based reference model after each step.

The small ID and payload alphabets are intentional: they make collisions and retries common. A generator that always creates a fresh UUID could miss this entire class of failures.

**Break/fix experiment:** change the CONFLICT branch to return REPLAY. Which test should catch the false acceptance? Next move the authorization check after the existing-ID check. A denied replay must still be denied. Finally remove the recording of a new receipt. A test that only checks status strings may miss this missing effect; the state-machine snapshot should reject it.

This is an in-memory sequential model. It does not prove database atomicity, crash recovery, concurrent safety, remote idempotency, or independent authorization. For a durable ticket service, combine these tests with transactional and failure-injection tests. See [module 7](../reliable-systems/) for the uncertain-outcome boundary and the [Hypothesis stateful testing guide](https://hypothesis.readthedocs.io/en/latest/stateful.html).

## 6. Why this matters for AI Engineering

A model may be nondeterministic, but its surrounding application has rules we should not negotiate with a prompt. Test the structured output validator, the tool authorization policy, receipt reconciliation, retry budget and state transitions with deterministic or simulated dependencies.

Use a representative eval dataset and calibrated reviewers for language quality, evidence relevance and task usefulness. Generated variations can extend that dataset, but a passing schema or a metamorphic check is not proof of a correct business conclusion.

A useful boundary:

- Example tests protect agreed cases and known regressions.
- PBT searches a described input space for violations of explicit properties.
- Fuzzing explores unexpected inputs or execution paths; the techniques overlap, but a rich business oracle adds more than crash detection.
- Mutation testing deliberately changes implementation or behavior to assess whether a test suite notices.
- AI evals measure task quality and behavior on defined scenarios, including cases where no exact deterministic oracle exists.

These methods complement each other. High coverage, a large example budget and green tests do not establish correctness. Generators can exclude the interesting cases and an oracle can encode the same error as the production code.

## 7. From Hypothesis to agentic testing: Ephyra

On 24 November 2026 Datadog introduced [Ephyra](https://www.datadoghq.com/blog/ai/agentic-property-based-testing-with-ephyra/), an experimental research framework. Its [open-source repository](https://github.com/datadog-labs/ephyra) is Rust-based and supports testing systems written in other languages.

The interesting part is the division of work. Engineers specify the rules; a coding agent can improve input generators using evidence from executions and coverage. Datadog reports 535 previously unknown bugs across 26 open-source systems, including 313 already fixed at the time of its article. These are research-team-reported results, not our replication, not a general detection rate, and not proof that Ephyra outperforms Hypothesis. The framework is experimental, not a supported Datadog product. The researchers explicitly identify controlled cost, reliability and generality studies as future work.

Try the engineering idea before adding another tool: hold the property and test budget fixed, ask an agent to propose a generator improvement, and compare the baseline and candidate on the same known faults. Measure distinct confirmed failures, reached code paths if coverage instrumentation is available, elapsed time, and model/token cost. An agent must not change the oracle to make itself pass. Keep the actual failure input as a regression.

For the first experiment, the queue generator might use only new IDs. Improve it to include reused IDs, changed payloads and denied replays. Compare detection of the conflict and authorization mutations above. Use fresh test state per run and record the outcome, including negative results. No Ephyra run or external agent execution is required or claimed in this lab.

## 8. Independent transfer and mastery

Design tests for a purchase-order import with a business-approved set of protected fields. Its operation ID is stable across transport retries. The same ID with a different requested quantity must be rejected, and an unauthorized retry must not alter a receipt.

Before consulting the reference files, write three properties, one generator that makes duplicate IDs likely, and an oracle based on the stated business contract. Introduce a mutation that would pass a happy-path unit test. Show that the property catches it and retain the counterexample. Explain why your test does not prove crash safety.

Completion evidence: a short lab journal containing the original contract, generated input domain, test command and versions, failing example, corrected result, mutation outcome and residual risks. In a 60-second spoken explanation, defend the difference between a property, a generator and an oracle. The final criterion is transferring the approach to a different system without copying its business rules from this lab.

## 9. Reuse the method with a coding agent

The [portable Property-Based Testing skill](https://github.com/dkharlanau/dkharlanau.github.io/tree/main/agent-skills/skills/property-based-testing) turns this workflow into a reusable instruction set for Codex and Claude Code. During review, use the skill source from the same candidate revision rather than assuming the main-branch link already contains it.

Use it when a transformation, parser, integration, reconciliation job or tool harness has a testable contract. Ask for independent properties, realistic generators, mutation evidence, minimized regressions and explicit limits. The agent must not install dependencies or execute untrusted code without authorization.

## Sources and review boundary

Primary sources checked on 6 December 2026: [Hypothesis introduction](https://hypothesis.readthedocs.io/en/latest/tutorial/introduction.html), [stateful tests](https://hypothesis.readthedocs.io/en/latest/stateful.html), [settings and reproducibility](https://hypothesis.readthedocs.io/en/latest/settings.html), [release 6.170.29](https://pypi.org/project/hypothesis/6.170.29/), [Datadog's announcement](https://www.datadoghq.com/blog/ai/agentic-property-based-testing-with-ephyra/), and [Ephyra repository](https://github.com/datadog-labs/ephyra).

This is an independent teaching draft, not a certification, production reliability claim or human-reviewed publication. No live model, client data, SAP connection or Ephyra benchmark was used. The optional generative tests, full site build and generated career inventory require validation before publication.
