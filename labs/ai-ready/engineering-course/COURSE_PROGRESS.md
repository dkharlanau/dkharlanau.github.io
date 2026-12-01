---
layout: default
title: "AI Engineering Course — Development and Mastery Register"
description: "A dated, evidence-based development register for the living AI Engineering course."
permalink: /labs/ai-ready/engineering-course/progress/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-01
hide_global_cta: true
career_impact: none
career_reason: "Editorial development register; competencies and evidence belong to the mapped course modules."
---

[Course home](/labs/ai-ready/engineering-course/)

# Development and mastery register

This is the single editorial backlog for the course. It records what is ready to try, what is still missing, and what evidence is required before calling a lesson complete. It does **not** represent learner progress or a certification.

## Definition of done

A complete core lesson must enable the learner to predict a result before running code, build or modify a small implementation, diagnose a deliberately introduced failure, compare alternatives using evidence, and defend a decision. It must contain a new transfer problem, not merely the same example with different names. Put solutions after the independent exercise, separated from the question.

Use the existing Learn North Star and career mappings. Distinguish source-backed facts, measured observations, deterministic toy behavior, assumptions, and tasks not yet run. Keep core material concise; move mathematical derivations or vendor-specific details to optional deep dives. No model, framework, or platform is required simply because it is popular.

## Initial audit — 1 December 2026

Current baseline: PR #558, branch head d0191d292f2afebae3d6c601d1776ae114949c4a, base 92fae028442aa00339d5655dc802bba870796282, nine commits ahead and zero behind main at inspection. Five course pages and two executable teaching files exist. At the initial audit all twelve modules were introductory drafts; independent learner mastery has not yet been demonstrated. The existing AI Ready architecture reference and 22-video curriculum remain useful companion resources, not duplicate course content.

| Module | Current evidence / prerequisite | Gap and next executable deliverable | Exit evidence |
| --- | --- | --- | --- |
| 01 Inference | Core lesson expanded; basic Python and terminal; inference.py tested (9 tests) | Optional real model observations and independent learner completion remain open; serving measurements in module 09 | Predict how a change in context or decoding changes behavior, distinguish toy distribution from real model inference, explain latency and memory |
| 02 Application | Core lesson expanded; 01; application.py tested against scripted loopback HTTP (four test methods, eight HTTP subcases); starter rejects unexpected fields | Real runtime smoke test, total deadline, retry and streaming implementation remain open; exercises defined | Independently write a bounded request, validate response and diagnose three failures |
| 03 Evals | Expanded core lesson; 02; evaluation.py and eval_cases.json, 12 scripted cases (6 dev/6 public holdout), five unittest methods, paired report and exit-code gate | Real repeated model observations, independent blind holdout, calibrated human/model rubric, actual CI wiring and stronger dataset schema remain open | Reject a correct outcome with a wrong trajectory; defend the release gate and distinguish designed coverage from statistical reliability |
| 04 Context / RAG | Expanded core lesson; 03; retrieval.py, nine synthetic queries, five tests, versioned chunks and scope filters | Learned embedding and reranker, actual token accounting, independent queries, real authorization and paraphrase entailment remain open | Distinguish source, ranking, packing and answer failures; justify retrieval choice and safe abstention |
| 05 Tools / MCP / skills | Read-only function allowlist, SDK reading assignment; 02–04 | Actual read-only MCP server and client integration on pinned SDK, schema validation, discovery, transport, trust boundary; skill discovery test | Inspect real tool list, call allowed tool, block malformed/unauthorized operation; explain MCP vs native APIs |
| 06 Agents | Scripted planner in harness.py; 03–05 | Model adapter for a bounded loop, state transition rules, independent budgets, repeated-action handling, fixed-workflow comparison | Explain and reproduce stop conditions; measure whether adaptive decisions help |
| 07 Harness | Checkpoint and deterministic scripted planner; 06 | Strong checkpoint invariants, interrupted state, replay safety, unknown write outcome simulation without real side effects, context budget, independent completion gate | Resume correctly without duplicate confirmed work; show safe reconciliation of an unknown result |
| 08 Security | Read-only allowlist; simplistic keyword filter; 05–07 | Threat model, adversarial prompts and retrieved content, scoped authorization, approval binding, trace redaction, negative tests | Prove that untrusted content cannot expand tool authority even if model follows it |
| 09 Serving | Timing field in lab.py; 01–03 | Measured local inference, cold/warm runs, tokens per second and queueing, quantization caveats, workload comparison; simulated scheduling only when labeled | Distinguish throughput, latency and cost per accepted task; justify a deployment option |
| 10 LLMOps | JSON report and toy gate; 03, 07–09 | Versioned run manifest, spans, per-case metrics, CI artifact, release/rollback and degraded mode, budgeted real evaluation | Trace a failed result and block a known bad release |
| 11 Enterprise design | Option comparison and ADR assignment; 04–10 | Simulated ERP process/evidence ownership, supported integration choices with release checks, authorization and business economics, explicit alternatives | Defend a constrained integration design and change recommendation under a new business condition |
| 12 Capstone | Deliverables and rubric; all modules | Full reproducible project, independent hidden-to-learner scenario set, reviewer answer key, evidence-based architecture defense | Run system and tests from clean checkout; explain limitations and defend business value |

**Priority order:** build foundations before frameworks. Next pass: module 05, actual read-only MCP server/client, protocol discovery and negative tests. Address correctness issues in the starter as soon as their lesson is edited; do not silently expand the claimed capabilities.

## Executable baseline, rerun on 1 December 2026

The two files in the local starter archive match the exact GitHub blob hashes:
- lab.py: 56fc901be85f463cb78b2b797b69fda28148d0d6
- harness.py: e8ff47b63f42a7effcca47c8b5d05d9c3ba901ca

Observed under Python 3.13.5, no network model access:
- python lab.py --self-test: six offline assertions passed.
- python harness.py --self-test: six harness assertions passed.
- Evidence-aware mock: 8/8 cases, gate exit 0.
- Weak mock: 2/8 cases, gate exit 1.
- Pause after first step and resume: DONE, two steps, one recorded read.

These are deterministic teaching checks, not an LLM benchmark. The supplied model adapter, MCP implementation exercise, production-grade security and deployment remain unverified. The current toy grader allows a trace with no events; the original model result schema could preserve extra fields (fixed in module 02). Trace completeness remains a gap for module 03, not proof of runtime authority or security.

## Source and validation backlog

- Evaluation method: [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) checked 1 December 2026. Use task-level evaluation methodology without making a hosted vendor Evals platform a course dependency.
- Candidate references for upcoming implementation passes: the actual model runtime API documentation, official MCP specification and pinned SDK, primary inference papers and engineering documentation, OWASP GenAI Security Project, and relevant SAP documentation for chosen release. Check each before making precise claims; record verification date and version in its owning lesson.
- Full checkout and Jekyll validation remain blocked in this execution environment: git could not resolve github.com. GitHub connector reads and commits work. Run the repository content-quality, career factory generator and validators, build, links and rendered QA in a full checkout before publication.
- Repository guidance references docs/content/author-editorial-profile.md and docs/templates/README.md, both returned 404. Use available AGENTS, Labs AGENTS, Learn North Star and site content design contract meanwhile; resolve missing references before editorial sign-off. Keep all course pages unverified/noindex until authorized human review.

## Repeatable progress update

For each substantive pass append one dated entry or update the relevant row: lesson, capability added, exact source/version, executable checks and observed output, unresolved limitations, changed paths and next priority. Do not count unrun exercises as tests. Avoid a second competing progress register.

**2026-12-01 — baseline audit:** inspected PR and existing course/reference pages, re-ran local exact-source tests, identified module-specific gaps and recorded mastery exit evidence. Next: module 01. No publication or merge.

**2026-12-01 — module 01 inference:** expanded the existing Foundations lesson in place; no new content route or CSS. [inference.py](https://github.com/dkharlanau/dkharlanau.github.io/blob/33c0c3d02bda6c4bc0c3fe8a664c3cf114d1074a/labs/ai-ready/engineering-course/inference.py) exact tested blob 09103d0c594149b5e7469734ce9ef8a168fc01c7. Lesson commit f2369175035f05dbf4145e1cdb458c5a38c3753c. Python 3.13.5: nine unit tests passed; six rows of 10,000 seeded draws executed. Missing-context INSUFFICIENT count 2454 at T=1 and 182 at T=0.25; wrong MISMATCH probability 66.52% to 98.17%; ideal KV payload 256 MiB at 2,048 tokens and 1,024 MiB at 8,192. Invented scores, not real model results. Source checks: Tokenizers v0.23.1, Transformers generation v4.56.1, KV cache v4.52.2, PagedAttention (2023); links in lesson. North Star evidence: 1.1–1.2 explain mechanism and authority; 1.3 discriminates scores vs selection; 1.4–1.5 compare memory and safe design alternatives; 1.7 spoken explanation; 1.5 negative tests and independent invoice transfer. No learner assessment, real inference, rendered QA or full site validation performed. Git DNS failure reproduced. Existing career mappings and noindex unchanged. Next: module 02 strict output contract, typed status, local fake HTTP failure tests, optional real runtime check; address known schema gap without conflating it with eval grading.

**2026-12-01 — module 02 application boundary:** main 92fae028442aa00339d5655dc802bba870796282 and pre-cycle PR head c19df53bb0dc6f40e269e966b4906d8f4bb8129e checked; existing draft only. [application.py](https://github.com/dkharlanau/dkharlanau.github.io/blob/b621b9c42fa9cb33886c6897c9b536d45df16bb0/labs/ai-ready/engineering-course/application.py) blob 286a8eecbdd75c566a3b5c605ed7d2acb8c1ee89 matches locally executed code; Python 3.13.5, four unittest methods passed including eight HTTP subcases, missing-source acceptance, duplicate JSON key and authority override. HTTP 200 with wrong status yielded SEMANTIC_MISMATCH; HTTP 503 yielded HTTP_503; both preserved independent MISMATCH. No real model used. Starter blob 2b39ebb314f94753b1c619497276219b52078c74 adds strict field set and forged case ID regression: seven assertions passed, harness six passed, mock gate exits unchanged (0/1). Lesson commit eeaf102e316504da89e3e16c618ac1c30ccc0232, existing route, no CSS. Sources checked 1 December: Ollama chat/structured outputs/streaming docs, RFC 9110 (2022), Python urllib reference; no provider version inferred. North Star evidence: 2.1 identifies boundaries, 2.2–2.3 discriminate errors, 2.4 weighs fallback and retry semantics, 2.6 oral defense, 2.5 break/fix and independent procurement transfer. Retry, delayed-response and streaming exercises not implemented/tested; no real Ollama test, production security or learner mastery claimed. DNS checkout failure reproduced; missing editorial paths and full build/career/render validation remain unresolved. Next: module 03, strict trace grader and held-out evaluations without changing the authoritative comparator.

**2026-12-01 — module 03 paired evaluation:** checked main 92fae028442aa00339d5655dc802bba870796282 and pre-cycle draft head c3efc065a8256906eb6913d22d6f8cfdb16697ee. [evaluation.py](https://github.com/dkharlanau/dkharlanau.github.io/blob/bdc078e028bf7a50b9ed9fb79647d778635eb7e2/labs/ai-ready/engineering-course/evaluation.py) blob 64c24622cbc613da4ac4787d4d590de7745824fa and eval_cases.json blob 149abf7b2c7664c003c7b304fc7872bf5dde5afc both match locally tested exact source. Python 3.13.5: five unittest methods passed, including trace and result mutations, split checks and empty gate. Baseline 8/12; candidate 10/12 with four improvements, two critical regressions (D06/H06: read before denial) and gate exit 1; repaired 12/12 with gate exit 0. These are actual runs of scripted synthetic workflows, not real model results. Public holdout is not blind; intent is supplied; no model judge, external authorization audit, independent learner assessment or real CI job performed. Existing starter remains introductory, and its trace weakness is explicitly documented rather than used as the release gate. Lesson commit 5cc44ce1bc61fe2709463f1790fa9b1c7c72f682. Sources checked 1 December: OpenAI evaluation best practices, OpenAI agent skills eval article (22 January 2026), NIST Wilson confidence interval reference. North Star: 3.1 boundary and mechanism, 3.2 discriminating paired evidence, 3.3–3.4 sampling and judge trade-offs, 3.5 break/fix and warehouse transfer, 3.6 spoken defense. DNS checkout failure reproduced; Jekyll, career generation, render checks and unresolved editorial document paths remain blockers. No new route/CSS or indexing changes. Next: module 04, separate retrieval vs answer quality with a versioned corpus and metadata filtering before ranking.

**2026-12-01 — module 04 retrieval diagnostics:** checked main 92fae028442aa00339d5655dc802bba870796282 and pre-cycle draft head 1330eb4e9e4c2168382efa75bacd4d63030c41a0. [retrieval.py](https://github.com/dkharlanau/dkharlanau.github.io/blob/e52b74b55ecdd627e4e3d28cd32afc16aa0d7b98/labs/ai-ready/engineering-course/retrieval.py), exact tested blob 20d8429ff01b6e6c938fefa8e71bf5928e6d1886, Python 3.13.5: five unittest methods passed. Actual execution of nine designed synthetic queries (seven positive, two abstention): lexical hit@3 4/7, answer 6/9; hand-built vector and hybrid hit@3 7/7, answer 9/9 each. Hybrid with filters disabled: 4/9 forbidden contexts, answer 6/9; zero packing budget: hit@3 7/7 but packed hits 0/7 and answer 2/9; deliberately wrong reader: packed hits 7/7 but answer 2/9. No actual embedding or LLM inference. Concept vectors are hand-authored; version and role filters are toy metadata only; exact quotation grader does not verify paraphrase entailment. Independent retrieval dataset, learned embedding, reranker, actual token counter and real authorization remain open. Lesson commit 6215d204e3d1e40f063e1d99beb0d58c7825a062. Sources checked 1 December: Lewis et al. RAG (2020), Reimers and Gurevych Sentence-BERT (2019), Cormack et al. RRF (2009), Microsoft Azure AI Search vector filtering documentation. North Star: 4.1–4.2 explain component ownership and mechanism, 4.3–4.4 distinguish failure evidence and compare options, 4.5 break/fix and independent procurement transfer, 4.6 spoken defense and spaced review. No learner assessment, Jekyll build, career generation or rendered QA; git DNS failure reproduced and missing editorial paths remain unresolved. Existing route, mapping and noindex unchanged. Next: module 05 actual read-only MCP server/client with pinned SDK, discovery and negative tests; verify current protocol docs first.
