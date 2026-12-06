---
name: property-based-testing
description: Use this skill when a transformation, parser, data reconciliation, API contract, idempotent operation, or AI agent harness needs generative tests against explicit invariants and independently justified oracles.
---

# Property-Based Testing

## Purpose
Turn a business or technical contract into executable properties, explore meaningful inputs and action sequences, and keep reproducible counterexamples. Prefer deterministic enforcement for hard rules; generated tests are not formal proof.

## Use when
- Reviewing AI-written code, mappings, parsers, data pipelines and tool adapters.
- Testing preservation, protected fields, round trips, replay, retry, permission boundaries or state transitions.
- Strengthening example tests with previously unexplored combinations.

## Do not use when
- No accepted contract or oracle exists. Clarify the requirement first.
- A subjective language-quality judgment is the main task; use AI evaluation and calibrated review.
- Testing requires unauthorized access, real customer data or uncontrolled side effects.

## Required inputs
- Accepted contract, domain owner and relevant constraints; label unresolved assumptions.
- Target code or interface, permitted test environment, existing tests, dependency policy.
- Input domain, side-effect boundary, desired test budget and available independent evidence.

## Workflow
1. Read the smallest relevant implementation and existing tests; identify inputs, observable effects and failure modes.
2. Write properties in business language before coding tests. Define what must change as well as what must not change.
3. Choose independent oracles: explicit contract, simpler reference model, conservation rule or metamorphic relation. Do not compute expected values by calling the target implementation.
4. Create bounded strategies that generate valid, invalid and collision-prone cases intentionally. Prefer constructive generators over excessive filtering.
5. Start with fixed examples, then use an approved local generative framework such as Python Hypothesis. Generate sequences with a reference state machine when outcomes depend on history.
6. Run under a bounded budget and safe isolation, capturing commands, dependencies, revision, exit codes and failures. Do not install packages or access live systems without authorization.
7. Preserve the minimized failure as a regression. Diagnose whether it is an implementation defect, a generator defect, an oracle defect or an ambiguous requirement.
8. Introduce small controlled mutations in disposable code; verify that tests detect known failures. Restore the code and rerun.
9. Optionally improve only the generator with execution or coverage feedback while keeping the property, budget and reference model fixed. Treat Ephyra and similar agentic tools as experimental unless separately evaluated.
10. Report results and gaps; propose the smallest fix supported by the contract. Never silently weaken properties or claim a test was run when it was not.

## Decision rules
- A pass is evidence about explored inputs, not universal proof.
- A permission refusal and a successful policy test can coexist. Check actual side effects, not only status strings.
- For uncertain operations, test retries, stable IDs and conflicting payloads. Do not equate sequential in-memory behavior with durable or concurrent guarantees.
- Keep model-quality evals separate from deterministic authority and integrity checks.
- A weak oracle that always passes or shares the production bug is worse than an explicit unresolved requirement.

## Output format
Produce a **Property Test Record** with contract and scope; properties and oracle sources; generator domains and excluded cases; test commands and versions; baseline and mutation results; minimized regressions; unresolved assumptions, residual risk and next experiment. Mark each observation RUN, NOT RUN or BLOCKED.

## Quality gates
- At least one fixed example and one nontrivial property address the target contract.
- Safety and completeness are checked where both matter.
- Generated examples are bounded and reproducible failures are retained.
- Known failure mutation is detected or the weakness is explicitly reported.
- No real data, credentials or external effects without authorization.
- No claim of correctness, production readiness or independent verification from a green run alone.

## References
- `references/method.md`
- `references/templates.md`
- `references/examples.md`
