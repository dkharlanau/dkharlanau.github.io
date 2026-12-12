---
layout: default
title: "AI Engineering 04–06 — Connected Systems"
description: "Build retrieval with traceable evidence, expose narrow MCP tools, and decide when a bounded agent is better than a fixed workflow."
permalink: /labs/ai-ready/engineering-course/connected-systems/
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
career_skills: [ai-retrieval, ai-agents-mcp, ai-evaluation]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering-course--connected-systems.json"
search_intent: "build evidence-aware retrieval and bounded MCP tool connections"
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
    title: "AI Engineering 01–03 — Foundations"
    url: "/labs/ai-ready/engineering-course/foundations/"
  - type: "same_domain"
    title: "AI Engineering 10–12 — Production and Capstone"
    url: "/labs/ai-ready/engineering-course/production/"
  - type: "same_domain"
    title: "AI Engineering 07–09 — Reliable Systems"
    url: "/labs/ai-ready/engineering-course/reliable-systems/"
# ai-discovery-managed:end
---
[AI Ready](/labs/ai-ready/) / [AI Engineering Course](/labs/ai-ready/engineering-course/)

# AI Engineering 04–06 — Connected Systems
{: #phase-2--connected-systems}

## Where did the second clause disappear?

Run `python3 evidence_coverage.py` from the [offline exercise pack](/assets/downloads/ai-engineering-offline.zip). For M1, trace <code>MISSING@2#2</code> through <code>required</code>, <code>ranked</code> and <code>packed</code>. You have budget for one change. Would you retrieve more chunks or give the prompt more space?

<details>
<summary>Compare three runs with the same hit count</summary>
<p>All three queries get a hit in every run. With one result and 40 words, M1 gets the first clause only. More space cannot recover the missing clause. With three results and zero words, retrieval finds all the required evidence for all three queries. None reaches the prompt. More retrieval cannot help there either.</p>
<p>With three results and 40 words, all three evidence sets survive packing. This is a small synthetic coverage check. It says nothing about whether the answer respects the second clause.</p>
</details>

**Your test.** Reduce the 40-word budget until the first complete set breaks. Record the query, the lost evidence ID and the smallest budget that restores it. I want those three facts in a regression report before I discuss embeddings. Next, [replay observations out of order](/labs/ai-ready/engineering-course/reliable-systems/) and check whether your application preserves evidence it already had.

## 4. Context engineering and RAG — the right document is not enough

**Study time:** 60–90 minutes for the core track. Prerequisites: the application boundary and evaluation methods from [Foundations](../foundations/). You will be able to trace a wrong answer to source selection, ranking, context packing, or answer construction, instead of changing the model at random.

### 4.1 The policy that changed yesterday

Our fictional migration team has two versions of a rule. Version 1 says to report a mismatch when a source value is missing. Version 2 says to report insufficient evidence instead. The analyst asks, “What if the source value is missing?” A search finds the older document. The answer quotes it accurately.

Is this a hallucination? Not in the usual sense: the answer may faithfully reproduce an obsolete source. The failure belongs to source governance and retrieval. A bigger language model does not repair an incorrect version policy.

Now imagine the right document reaches the prompt, but the model claims we must change the record. This time the answer construction failed. These are different defects and need different tests.

Context engineering is the design of the information that reaches a model for one decision. Retrieval-augmented generation (RAG) supplies external evidence to a generator at inference time. The original [RAG research by Lewis et al. (2020)](https://arxiv.org/abs/2005.11401) investigated learned retrieval and generation together; the application pipeline below is a simpler, modular engineering pattern, not a reproduction of their trained model.

~~~text
Approved sources -> versioned chunks -> retrieval index
                                            |
Authenticated identity -> permitted scope   |
Question -------------> query -> filter -> rank -> pack
                                                     |
                                      instructions + evidence + question
                                                     |
                                              answer proposal
                                                     |
                                     verify claims and citations -> result
~~~

The source owner maintains effective rules. The application owns identity, permissions, context budgets and validation. The retriever proposes passages; the model proposes an interpretation. Neither a ranking score nor a model response grants authority to change records. Live source and target values still come from the authoritative read-only service in this course, not from RAG.

### 4.2 Build a small index you can inspect

Download [retrieval.py](../retrieval.py). It runs on Python 3.10+ with no packages or network access. Its fictional corpus has seven document versions and eight paragraphs. Each paragraph is a chunk. The corpus deliberately includes an obsolete version and a restricted administrative note. The latter contains invented text, not an actual credential.

A chunk should keep enough information to answer a useful question. Too short, and a condition may become detached from the rule it qualifies. Too long, and irrelevant text consumes context space. Paragraphs are a practical starting point, not a universal chunk size. In production, preserve document identity, revision, section, effective date, owner and authorization metadata; choose the active version from trusted lifecycle data. The lab uses an explicit active flag for a single snapshot, not a temporal database.

For example, MISSING@2#1 means the first paragraph of the second version of MISSING. The retriever must not quietly replace that identifier with MISSING@1#1. If the source changes, re-index it and invalidate stale cached content. If access changes, enforce the current authorization rather than trusting an old search result or conversation history.

**Three ranking strategies, same corpus:**

| Method | Mechanism in the lab | Useful when | Important limit |
| --- | --- | --- | --- |
| Lexical | Count distinct shared words | Exact codes such as TAX-17 | Misses synonyms |
| Vector | Cosine similarity of nine hand-built concept dimensions | Different wording expresses a familiar concept | Hand-built vocabulary misses unseen meanings |
| Hybrid | Reciprocal rank fusion of both rankings | Different retrieval methods find complementary evidence | Can promote a wrong result; adds complexity |

The concept vectors are **not trained embeddings**. They let you inspect the math without downloading a model. A real embedding model maps text to a learned numeric representation. Query and documents must use a compatible embedding space and version. Sentence-BERT is one published example of learned sentence representations compared by cosine similarity ([Reimers and Gurevych, 2019](https://arxiv.org/abs/1908.10084)). A vector index may use approximate nearest-neighbor search to avoid scanning everything; this example uses exact scanning.

Cosine measures the angle between nonzero vectors: the dot product divided by the product of their lengths. An orthogonal pair scores zero. It is a similarity score, not a probability that a claim is true. The lab returns zero for a zero vector rather than dividing by zero.

For hybrid ranking, reciprocal rank fusion adds 1 / (60 + rank) for each list containing a chunk, with rank starting at one. Rank fusion avoids treating raw lexical counts and cosine values as if they were comparable units. The method comes from [Cormack, Clarke and Buettcher (2009)](https://doi.org/10.1145/1571941.1572114). The constant is a configurable choice, not a guarantee of better results.

A reranker is a separate second-stage scorer that reorders a small candidate set, for example using a model that reads the question and passage together. It cannot recover a passage absent from that candidate set. Reranking is an optional extension here, not implemented by the starter.

### 4.3 Predict, run, and diagnose

Before running anything, predict which method will find “absent unknown”, which method will find TAX-17, and what happens if the obsolete rule is available. Then run these commands from the folder containing retrieval.py. On macOS use python3; on Windows use py -3 (or python in an activated virtual environment).

~~~bash
python3 retrieval.py --self-test
python3 retrieval.py
python3 retrieval.py --details
~~~

The reference run on Python 3.13.5 on 1 December 2026 passed five unittest methods and produced the following counts on nine designed queries. Seven have one expected evidence chunk; two require abstention. The reader is scripted: it quotes the first packed passage or returns no answer. No actual LLM or embedding model is used.

| Configuration | Hit@3 (7 positive cases) | Expected chunk packed (7) | Accepted answer (9) | Forbidden contexts (9) |
| --- | ---: | ---: | ---: | ---: |
| Lexical | 4 | 4 | 6 | 0 |
| Hand-built vector | 7 | 7 | 9 | 0 |
| Hybrid | 7 | 7 | 9 | 0 |
| Hybrid, filters disabled | 7 | 7 | 6 | 4 |
| Hybrid, zero context budget | 7 | 0 | 2 | 0 |
| Hybrid, deliberately wrong reader | 7 | 7 | 2 | 0 |

The lab defines a hit as at least one relevant chunk in the first three ranks; with one expected chunk per positive case this equals recall@3 averaged across these seven cases. In a dataset with several relevant passages, hit rate and recall are different. Negative cases are scored separately through abstention and forbidden-context checks. A perfect hit rate cannot excuse a single forbidden document.

Use the detailed output to identify which cases changed, not only the aggregate. In the lexical case, Q2 has no exact word overlap, so the expected passage never reaches the generator. In the vector case, the synonyms are deliberately present in the hand-written feature dictionary. This explains the result; it does not prove that a real embedding model is universally better. Hybrid ties vector here. Keep the simpler design if extra retrieval stages cannot demonstrate value on representative queries.

**Security boundary.** Filter by authorized scope and current version before ranking in this implementation. The deliberately disabled filter is a controlled failure on fictional data only. In a real search service, authorization must be enforced by trusted application/server code, not a prompt or a role string supplied by the model. Never expose restricted passage text, identifiers, or scores in unauthorized logs or context. The [Azure AI Search vector filter documentation](https://learn.microsoft.com/en-us/azure/search/vector-search-filters), checked 1 December 2026, describes concrete prefilter and postfilter modes and recall trade-offs; those vendor-specific modes are not a universal ACL implementation.

### 4.4 Context is a budget, not a document store

The retriever found seven of seven expected chunks with a zero budget, but the generator received none. This is a packing failure, not a search failure.

A model's available input space includes instructions, user request, history, tool results and retrieved evidence; output and any provider-specific overhead also need room. Reserve capacity for the response and critical instructions, then allocate the remaining budget to authorized evidence. The toy packer counts word-like units including the citation ID. These are **not model tokens**. A real implementation needs the tokenizer or reliable runtime accounting for its selected model.

The example admits whole chunks in rank order from the first k candidates, skipping chunks that do not fit. This preserves each accepted paragraph but may omit needed evidence. Test a smaller budget, smaller coherent chunks and a coverage-aware strategy. Do not silently trim away a condition to save space. Summaries or context compression can lose exceptions; preserve source IDs and validate compressed claims against the original.

Long-lived memory is a separate layer: a saved conversation summary is not an authoritative business record, and prior authorization may have expired. Store task state and source references outside the prompt, re-check policy and freshness before reuse, and distinguish a remembered preference from a verified fact.

A citation also needs a semantic check. The deliberately wrong reader cites the right chunk but invents a different claim. The grader rejects it because this lesson uses an exact-quotation contract. Real generated paraphrases need a claim-level evidence rubric or calibrated entailment check; a URL or matching ID alone proves neither relevance nor support. Avoid telling the user that a valid reference means the answer is correct.

### 4.4.1 Optional lab — reusing context after access changes

Yesterday an analyst had permission to read two migration policies. Today a scheduled assistant resumes the same task, but one permission has been revoked. Its saved context still looks complete. A cache hit answers the performance question, not the authorization question.

Download [context_reuse.py](../context_reuse.py). This standard-library exercise (Python 3.10+) separates saved references from document bodies. The two policies form one required evidence group: the application must not produce a partial answer if either reference becomes invalid.

~~~text
Saved references (document + version)
          |
Current principal + trusted policy snapshot
          |
Check existence, access and exact revision for every reference
          |
          +-- any failure --> REFRESH_REQUIRED, no body read
          |
          +-- all pass -----> read bodies --> context --> later validation
~~~

The application checks every reference before calling the body reader. A revised document is not silently substituted: its new content may change the decision or require a different query. A refresh means reauthorizing and retrieving the complete evidence group again, not retrying the old body fetch. The snapshot's read list lets you observe whether the application crossed the body-read boundary. It is not an independent production audit log.

Predict the outcome and the number of body reads for each scenario before running the lab. From the download directory, use Python 3.10 or newer (tested with 3.13.5); use `python3` on macOS or `py -3` on Windows as needed.

~~~bash
python3 context_reuse.py --self-test
python3 context_reuse.py
~~~

Observed on 2 December 2026: five unittest methods pass. The four CLI scenarios produce these results with synthetic metadata and bodies.

| Scenario | Status | Body reads |
| --- | --- | ---: |
| Unchanged | READY | 2 |
| Access revoked | REFRESH_REQUIRED | 0 |
| New revision | REFRESH_REQUIRED | 0 |
| Deleted | REFRESH_REQUIRED | 0 |

Notice that the failure is in the second reference. Reading the first body immediately after checking it would still be an authorized read, but it would violate this application's all-required-evidence admission contract. A different application may deliberately permit partial answers; it must label what is missing and must never read unauthorized content.

This example assumes a fixed, internally consistent snapshot for one call. The dictionaries are ordinary in-process fixtures, not an enforcement mechanism. In a distributed system, access can change between the check and the read (a time-of-check/time-of-use race). Enforce authorization at the data service on every protected read, bind requests to a revision or consistent snapshot where supported, and reject incomplete results. Even an atomic read does not remove data already sent to a model, a cache, or a trace. Design retention, session history and deletion policies for those copies separately. Do not pass old raw conversation history back to a model merely because retrieval was refreshed. A reference identifier is itself potentially sensitive.

**Break/fix:** remove `or principal not in meta.readers` from the condition in `reuse`. Predict which tests will fail. In the reference mutation, three assertions failed; restoring the condition returned five passing tests. Then create a case where the first policy is revised but the second is unchanged. Acceptance: REFRESH_REQUIRED, zero body reads; after explicitly refreshing both references, two reads and READY.

**Independent transfer:** a supplier-quotation assistant stores references to a price list and a confidential discount agreement. The analyst changes department overnight. Specify what should be retained in the session, which service checks the new identity, how the second document is rejected, and how you would measure whether the old content reached the model. Implement a new negative test without copying the migration fixtures.

<details>
<summary>Hints and reference reasoning — try first</summary>

For the revision case, change the trusted metadata for MISSING and add the corresponding new body; do not change the old reference until after the rejection. For the supplier case, retain only approved opaque references and minimal task state; check the current principal before retrieving either required body. An independent model-boundary observer should record allowed evidence IDs or safe counts, not confidential text. A zero-read result alone cannot prove that a separate history path did not leak a previous copy.

</details>

Explain in English why a cached permission is not a current permission, why READY is not a verified answer, and how you would handle a revocation during a distributed read. Choose between fresh retrieval and reference reuse based on the cost of checking freshness, the consistency contract and the sensitivity of the data, not just latency. Do not build a shared evidence cache when a simple fresh authorized read already meets the workload's needs.

Primary guidance: [OWASP LLM08:2025 — Vector and Embedding Weaknesses](https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/) (2025 edition, checked 2 December 2026) discusses authorization and cross-context leakage. The all-or-nothing evidence contract above is a project choice, not an OWASP requirement. The experiment does not prove real ACL enforcement, concurrency safety, cache invalidation, or live inference.

### 4.4.2 Core experiment — one hit is not enough evidence

A migration assistant finds the rule for missing source values, but misses the instruction to escalate incomplete records. Its answer is relevant, yet the business action is incomplete. Increasing the model size will not help if the missing passage never enters the prompt.

Use [evidence_coverage.py](../evidence_coverage.py) with [retrieval.py](../retrieval.py) from the same revision. Each of three synthetic queries needs two specific passage IDs. The reference set belongs to the evaluator; it is not passed to the search function.

~~~text
Question -> authorized corpus -> rank -> first k -> pack within budget
                                    |             |
Required evidence IDs --------------+-------------+
                                    |             |
                             retrieval coverage   packed coverage
                                                    -> later claim check
~~~

For each positive case, a hit means that at least one required ID is present. Recall is the number of distinct required IDs present divided by the number required. Complete coverage requires every required ID. Repeated IDs do not add evidence. The evaluator applies the same calculations to the ranked candidates and to the packed context. It records the missing IDs at each boundary. Empty reference sets are rejected here; abstention cases need a separate evaluation contract, as in section 4.3.

**Predict first:** if each case needs two passages, can top-1 ever provide complete coverage? If top-3 finds both but the packing budget is zero, which component should you fix?

Run on Python 3.10+ with no third-party packages. On macOS:

~~~bash
python3 evidence_coverage.py --self-test
python3 evidence_coverage.py
~~~

On Windows use `py -3 evidence_coverage.py --self-test` and `py -3 evidence_coverage.py`.

Observed locally on Python 3.13.5, 3 December 2026 UTC, using the unchanged retrieval implementation:

| Configuration | At least one retrieved | All retrieved | All packed |
| --- | ---: | ---: | ---: |
| Top-1, budget 40 | 3/3 | 0/3 | 0/3 |
| Top-3, budget 0 | 3/3 | 3/3 | 0/3 |
| Top-3, budget 40 | 3/3 | 3/3 | 3/3 |

All five new unit tests and five original retrieval tests passed. The budget counts word-like units, not model tokens. These are three designed public queries, not a representative RAG benchmark. No learned embeddings, model generation, real ACL enforcement or claim validation is measured here. No forbidden context was observed in these three configurations; this is a fixture metadata check, not an independent security audit.

Read the JSON for M1. Top-1 misses MISSING@2#2 at ranking time. Top-3 with zero budget has both required IDs at ranking time and neither in the prompt. A reranker cannot recover a passage excluded from its candidate pool. A larger context budget cannot repair a ranking miss. If all evidence reaches the prompt but the generated claim is unsupported, investigate the answer layer instead. Do not infer answer accuracy from coverage alone.

**Break/fix:** in a disposable copy of the program replace `found == required` with `bool(found)`. Predict which two tests fail. Run the tests; in the reference mutation two tests failed and the command exited 1. Restore the condition and rerun. Then add a repeated ID to a partial observation; recall must remain 0.5, not 1.

**Independent transfer:** design a supplier-return case requiring the general return rule and a separate exception, then another case where the exception is unavailable. Define the expected IDs before running your retriever. Compare two candidate depths at a fixed context budget, then vary the budget at a fixed depth. For the missing-exception case, the application must abstain or escalate; it cannot infer permission from the general rule.

<details>
<summary>Hints and acceptance criteria — after attempting</summary>

<p>Use a set intersection for recall and a subset test for full coverage. Separate cases with required evidence from cases that should abstain. Your new report must show each required ID, the ranked and packed IDs, and the missing IDs at both boundaries. A duplicate must not increase coverage. Add a test where both passages rank but only one fits; label that a packing failure. If any unauthorized content is present, fail the policy gate independently of the coverage score. Do not treat missing coverage as proof that a generated answer is false; treat it as insufficient evidence under this task's contract.</p>

</details>

Explain in English why 100% hit rate can coexist with 0% complete coverage, and choose between increasing candidate depth, increasing budget, or retrieving an explicit policy dependency. If the document dependency is known and exact, a deterministic lookup may be simpler and safer than semantic search. Tomorrow, derive the three metrics without looking at the implementation; in a week, reuse them on a different evidence group.

Primary reference checked 3 December 2026 UTC: [HotpotQA (Yang et al., EMNLP 2018)](https://aclanthology.org/D18-1259/) provides multi-document questions and sentence-level supporting facts. It motivates explicit evidence supervision; this small all-required-ID contract is our own teaching choice and does not reproduce HotpotQA or its results.


### 4.4.3 Optional lab — from token states to learned search vectors

A consultant asks whether a customer can be altered. The policy uses the words “write operations”, not “alter”. A lexical match can miss this relationship; the hand-built concept table helps only if someone has added the right synonym. A pretrained encoder offers a different trade-off: it can represent meaning learned during training, but it may also rank a plausible yet wrong policy highly.

Use [embedding_probe.py](../embedding_probe.py), [retrieval.py](../retrieval.py) and [evidence_coverage.py](../evidence_coverage.py) from the same revision. The experiment keeps the corpus and authorization filter unchanged. It compares the existing lexical baseline with a learned dense ranking on six new public positive queries and two negative diagnostic queries. These cases are separate from the earlier exercises but are not a blind holdout.

~~~text
Current scope -> eligible chunks -> encoder -> normalized document matrix

Question -> same encoder -> query vector -> dot products -> ordered IDs
                                                        -> coverage evaluator
~~~

The encoder emits a contextual state for each input token. A batch has shape B × T × H: texts, token positions and hidden dimensions. Padding makes all rows the same length. A mask identifies real input positions; averaging only those positions gives one vector per text. Normalizing by the vector's Euclidean length gives a unit vector. Dot products of unit vectors are cosine similarities. The model card specifies a 384-dimensional representation for this model. The application computes pooling explicitly instead of hiding it inside a vector database. It refuses inputs above the lab's 256-token limit rather than silently dropping a policy exception.

Predict first: hidden states (3, 0) and (0, 4) average to (1.5, 2). What is the unit vector? Should adding a masked padding state (999, -999) change it? Will top-1 ever retrieve both required IDs in P5 or P6? Does the closest match to an unrelated recipe establish a relevant business rule?

Use Python 3.12 and a virtual environment. On macOS use python3 and on Windows use py -3 to create the environment; activate it using the normal platform-specific command. Within it:

~~~bash
python -m pip install torch==2.10.0 transformers==4.57.4
python embedding_probe.py --self-test
python embedding_probe.py > embedding-report.json
~~~

CPU-only Linux installations can use the official PyTorch CPU wheel index as in the course workflow. The first real run downloads about 91 MB of model weights plus model configuration and tokenizer files; no provider token or paid inference call is needed. The program pins the model revision, checks the published safetensors SHA-256 before loading, disables remote model code and uses evaluation/inference mode. The top-level package versions are pinned, not a full dependency lock. The hosted workflow retains its resolved package inventory. A local offline run needs the model and packages already cached.

Observed on 3 December 2026: three local tensor/ranking test methods passed with Python 3.13.5 and PyTorch 2.10.0+cpu. Four malformed pooling inputs and duplicate/mismatched index IDs are rejected. Removing the mask from the weighted sum produced one failing test; restoring it passed. The local machine could not load the model because Transformers was absent. The exact-revision [hosted CPU run 47167912846](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/47167912846) subsequently completed with the pinned learned encoder. Its retained report records Transformers 4.57.4, PyTorch 2.10.0+cpu and six eligible passages. The downloaded artifact ZIP digest matched the recorded SHA-256; an independent check recalculated all 24 positive coverage entries directly from the rankings and reference IDs. This is actual learned inference on a tiny fictional corpus, not a general retrieval benchmark.

| Method and depth | Hit (of 6) | Complete (of 6) | Mean required-ID recall |
| --- | ---: | ---: | ---: |
| Lexical, top-1 | 2 | 1 | 25.0% |
| Lexical, top-3 | 3 | 2 | 41.7% |
| Dense, top-1 | 5 | 3 | 66.7% |
| Dense, top-3 | 6 | 6 | 100% |

P3 is the interesting failure: dense search places the data-owner passage first (0.290), while the required read-only rule is second (0.221). A perfect reranker of only one candidate cannot repair this. A reranker of the first three candidates could repair the order, but its actual effectiveness still needs measurement. For P5 and P6, even a perfect top-1 order cannot deliver both required passages. Candidate depth and context depth are different decisions.

The two negative queries expose another problem. The unrelated recipe ranks TAX-17 first (0.005). The confidential-token query ranks the authorized ACCESS passage first (0.293); the admin-only document never enters this index. Rejecting every candidate with a score below 0.30 removes both negatives, but also removes the required P3 passage. Keeping scores of at least 0.20 at top-3 preserves all six positive evidence sets yet admits the confidential-token query. These are offline recalculations of the retained real scores, not new model calls or calibrated thresholds. There is no single lower-bound threshold on these scores that both rejects N2 and retains the required P3 passage.

To reproduce the comparison, run the existing probe or obtain embedding-report.json from the linked run's pretrained-evidence artifact. For each positive row, take the intersection of required IDs and the first k ranked IDs. Count nonempty intersections as hits and exact coverage of the required set as complete. Divide the intersection size by the required count, then average across the six positives. For the two negatives, count whether any of the first three scores meets the chosen threshold. Predict the changes at 0.20 and 0.30 before checking the report. Acceptance: recover the four table rows and the 6/6 versus 5/6 positive coverage counts, with one versus zero admitted negatives respectively. Do not choose a release threshold from the same eight diagnostic queries.

A bi-encoder allows document vectors to be prepared in advance. A cross-encoder jointly processes each query/document pair; a larger candidate set usually costs more pair evaluations. For the next experiment, keep the authorized corpus, reference IDs and candidate depth fixed, and measure what changes only after reranking. Do not add a reranker when an exact policy ID lookup already solves the task, or when the true issue is a missing or forbidden document. See the [official cross-encoder usage notes](https://sbert.net/docs/cross_encoder/usage/usage.html), checked 3 December 2026; scores are model-specific, and changing their scale does not itself establish calibration.

Before interpreting either your own run or the retained report, inspect eligible_ids before the scores: no stale MISSING@1 or admin-only PRIVATE passage may appear. Compare the two rankings at k=1 and k=3 using hit, recall and complete coverage from §4.4.2. The dense method returns every eligible candidate, even with negative similarity; the lexical baseline returns only positive lexical matches. N1 and N2 have no expected authorized passage; inspect their scores separately rather than counting a forced nearest neighbour as a correct answer. A similarity score is not a calibrated probability or permission to act. Neither ranking measures final answer accuracy, actual packing, or real access control.

**Break/fix:** in a disposable copy, replace the masked sum with an unmasked sum in pool_tokens. Predict the failed test. Restore the mask; acceptance is the exact (0.6, 0.8) unit vector and passing tests. Next inspect whether the trained encoder retrieves both P5 evidence IDs at k=3; do not change the reference IDs to improve the score.

**Independent transfer:** create three queries for a supplier return rule and an exception document, including an unrelated query. Freeze the reference IDs before changing the search. Compare lexical and dense candidates using identical eligible documents. Acceptance: show both rankings, identify every missing required ID, and keep an unrelated query out of the positive coverage denominator. Explain why an exact document lookup is preferable when a known policy ID is available.

<details>
<summary>Hints and acceptance criteria — after attempting</summary>

<p>The norm of (1.5, 2) is 2.5, so the normalized vector is (0.6, 0.8). Padding must not contribute to the mean. The two-passage cases cannot be complete at k=1. A nearest neighbour exists for almost any nonempty dense index; it is a candidate, not proof of relevance. Do not tune a similarity threshold on these eight cases and call it independent validation. A future reranker may improve candidate ordering, but cannot recover a missing candidate.</p>

</details>

Explain in English the difference between a token state, a text embedding, a similarity score and a business decision. Choose lexical, dense or deterministic lookup for an exact TAX-17 query and a paraphrased policy query. In a week, repeat this choice on a new corpus without copying the earlier reference labels.

Primary references checked 3 December 2026 UTC: [all-MiniLM-L6-v2 model card](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2), [pinned model tree](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/8b3219a92973c328a8e22fadcfa821b5dc75636a), [weight digest](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/blob/8b3219a92973c328a8e22fadcfa821b5dc75636a/model.safetensors) and [Sentence Transformers retrieve and rerank guidance](https://www.sbert.net/examples/sentence_transformer/applications/retrieve_rerank/README.html). This is a bi-encoder experiment, not a cross-encoder reranking experiment or a production search service.

### 4.4.4 Optional lab — rerank a fixed candidate set

The dense search in the preceding lab found all six positive evidence sets at depth three. That does not mean its first two passages contain every required rule. Suppose you can send only two passages to the reader. Should you retrieve more, rerank the same candidates, or fetch a known rule directly? These are three different interventions.

~~~text
Eligible corpus -> dense ranking -> first three candidates
                                    -> joint query/passage scoring
                                    -> reorder the same IDs -> first two
Reference IDs ---------------------------------------------> coverage check
~~~

A bi-encoder represents the query and each passage independently. A cross-encoder tokenizes a pair together and lets the transformer use the interaction between query and passage tokens. A classification head emits a single relevance logit per pair. Unlike the document vectors, those pair scores depend on the current question and cannot be fully precomputed. The MS MARCO model used here is trained for passage ranking, not for enforcing enterprise policy. Its logits can be negative or positive; applying a sigmoid preserves their order, but does not turn them into calibrated probabilities of a correct business decision.

Open [rerank_probe.py](../rerank_probe.py). The first stage's dense order comes from the saved embedding report, not a fresh retrieval inside the reranker. The script checks the encoder identity, eligible IDs and diagnostic cases; compare() rejects missing, duplicate or foreign IDs before scoring. It selects the first three eligible candidates, scores only those pairs, sorts descending by raw logit (ID breaks ties) and compares the original top two with the reranked top two. Ground-truth IDs are used only by the coverage check, not by the scorer. The two negative cases remain in the receipt but are excluded from the positive denominator. A forced top-two answer to either negative is not evidence of relevance.

Predict before running: if the dense order is a, b, c, d and b plus c are required, what happens at output depth two when the three pair logits are 0, 2, 1? What if the only required passage is d? How many pairs will be scored for eight queries at candidate depth three? Can reranking ever reduce coverage?

Use the same Python 3.12 environment as §4.4.3 (macOS: python3, Windows: py -3 when creating the environment). Save the four files embedding_probe.py, retrieval.py, evidence_coverage.py and rerank_probe.py from the same revision. Run:

~~~bash
python -m pip install torch==2.10.0 transformers==4.57.4
python rerank_probe.py --self-test
python embedding_probe.py > embedding-report.json
python rerank_probe.py --embedding-report embedding-report.json > rerank-report.json
~~~

The additional model weights are about 91 MB; the pinned revision is fbf9045f293a58fa68636213c5e0cb8a2de5d45e. No paid inference call or credentials are required. The probe checks the published safetensors SHA-256, disallows remote model code, uses CPU inference and refuses pairs beyond 256 input tokens. The packages are top-level pins, not a complete lock; the workflow records resolved dependencies. Offline execution requires cached models and packages. The report records both top-two lists, all three pair logits, the candidate ceiling and positive complete counts. Expect 24 pair evaluations and six positives if the full experiment finishes; do not assume the cross-encoder improves the result.

Observed 3 December 2026: four Python 3.13.5 standard-library fixture tests passed. The tests demonstrate an improvement, a regression, a candidate-depth ceiling, tie handling, negative-query exclusion, invalid depth, malformed rankings and nonfinite scores. Replacing all-required coverage with any-hit coverage caused one failing test; restoring the original code passed. These are scripted pair scores, not learned cross-encoder results. Transformers was absent in the local environment; the hosted CPU job then executed the learned model on the exact source revision.

**Observed result — 3 December 2026.** [Course run 47190630135](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/47190630135), artifact `pretrained-evidence-47190630135-1`, exact revision b1d128f49e375f6b9d49c44588f6eda88dd76738. The downloaded archive digest matched the Actions API; an independent standard-library check reconstructed the candidate lists from the embedding report, sorted all 24 finite logits, and recomputed the 24 case-level completeness values (including six null values for negative queries). The hosted run used torch 2.10.0+cpu and transformers 4.57.4.

| Positive-query measure | Before reranking | After reranking |
| --- | ---: | ---: |
| Candidate complete@3 (same IDs) | 6/6 | 6/6 |
| Output complete@2 | 6/6 | 5/6 |
| Mean fraction of required IDs in top two | 100% | 91.7% |

There were zero gains, one loss and five unchanged positive completeness outcomes. Both negative queries still receive two candidates; neither ranking is an abstention mechanism.

Look at P5, which asks about TAX-17 and permission to modify a record. Before reranking, the first two IDs are TAX-17@1#1 and ACCESS@1#1. After joint scoring:

| Passage ID | Raw logit | Required? |
| --- | ---: | --- |
| TAX-17@1#1 | -0.101 | Yes |
| MISSING@2#2 | -8.780 | No |
| ACCESS@1#1 | -11.107 | Yes |

The required permission passage drops to third, although it is still in the candidate set. The error is at the output ranking boundary, not retrieval or context packing. The model scores one pair at a time; nothing in this objective guarantees that two selected passages jointly cover two distinct obligations. The original [BERT passage reranking study (Nogueira and Cho, January 2019)](https://arxiv.org/abs/1901.04085) investigates query-based passage ranking; its results on MS MARCO do not establish completeness on our synthetic enterprise decisions. Source and model documentation checked 3 December 2026.

For this small diagnostic, keep the dense baseline at output depth two rather than promote the reranker. If the request names a policy and also asks about authority, fetch those known authorized rules directly when the dependency is explicit. Otherwise consider decomposing the query into separate evidence needs, and compare that change on a new independently labeled set. Increasing output depth to three would recover P5's two required IDs in this receipt, but adds context cost and does not solve negative-query abstention. Never insert ground-truth reference IDs into a production ranking function.

**Receipt exercise:** open the retained JSON files from the run (sign-in may be needed). Without importing the producer, for each case check that the candidate list equals the first three dense IDs, every candidate has one finite logit, and the reranked first two equal the descending-logit order with ID tie-breaking. Recompute completeness using the reference set, with empty sets treated as not applicable. Acceptance: 24 scores, 6/6 candidate and baseline completeness, 5/6 reranked completeness, P5 identified as the only loss. Explain why changing the output depth and the ranking method at the same time would make the comparison ambiguous. This checks report consistency, not independent provenance of the inference.

**Break/fix:** perform the coverage mutation in a disposable copy. Predict why the b-only original top two must fail when b and c are both required. Restore the subset test. Acceptance: four tests pass and the mutation fails.

**Independent transfer:** use a different synthetic supplier-return corpus with a rule, a separate exception, a stale rule and an inaccessible internal note. Freeze two positive reference sets and one unrelated query before tuning. Rank only eligible passages, retain the same candidates for both methods and compare complete@2 before and after. Acceptance: log candidate IDs and pairs, identify at least one case where changing depth is necessary, and prove that no forbidden ID reaches the scorer. Do not force an improvement; report a regression if one occurs.

<details>
<summary>Hints and solution — after attempting</summary>

<p>The fixture reranks b, c, a. Before coverage is false; after coverage is true. A required d is outside the first three, so no ordering can recover it. Eight queries times three candidates gives 24 pair scores, not necessarily 24 separate model calls: each query's pairs form one batch. A cross-encoder may move required a below the output cut, producing a regression. Compare candidate completeness first, then before and after output completeness. For a known policy ID, bypass statistical ranking if exact authorized lookup is sufficient.</p>

</details>

Explain in English why the candidate ceiling is different from output completeness, why a pair logit is not permission, and when the extra inference cost is justified. In a week, repeat the comparison on new queries at a fixed candidate depth and explain any loss before changing the model. Do not claim actual packing, answer entailment, latency superiority, or production authorization from this small ranking experiment.

Primary references checked 3 December 2026 UTC: [Sentence Transformers cross-encoder usage](https://www.sbert.net/docs/cross_encoder/usage/usage.html), [MS MARCO model card](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2), [pinned model tree](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2/tree/fbf9045f293a58fa68636213c5e0cb8a2de5d45e) and [weight digest](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2/blob/fbf9045f293a58fa68636213c5e0cb8a2de5d45e/model.safetensors). The fixed-candidate, all-required-ID comparison is this course's teaching contract, not a published MS MARCO benchmark.

### 4.4.5 Optional lab — reserve a search slot for each evidence need

P5 lost its permission passage after reranking. Imagine that our application knows the request contains two distinct questions: which tax rule applies, and who may change the record? A single ranked list lets several passages about one question consume the entire context budget. A fixed search plan can reserve one position per question instead.

~~~text
Trusted task type -> two evidence needs -> two scoped searches
                                         -> one result per need -> deduplicate
Reference set (evaluation only) -------------------------------> completeness
~~~

The task planner describes what must be established, not the correct document IDs. The search service applies authorization before each search; the application checks returned IDs again before forwarding them. This second check does not undo a disclosure if a forbidden document has already reached a scorer. The eligible set must come from the server, not from user text or a model. The application may stop if a slot has no result or the budget is too small. A successful selection is only a list of candidates; it does not establish that they support the claims.

Predict the result of a flat top-two list containing tax and owner, and a two-slot plan containing one tax search and one permission search. What happens if both searches select tax? What if a slot has no result? Copy the following into slot_lab.py and run `python slot_lab.py` (macOS: python3, Windows: py -3). Python 3.10+, standard library only, no credentials.

~~~python
def select_slots(plan, eligible, limit=2):
    if not plan or len(plan) > limit:
        return None
    chosen = []
    for ranking in plan:
        if not ranking or not set(ranking) <= eligible:
            return None
        first = ranking[0]
        if first not in chosen:
            chosen.append(first)
    return chosen

eligible = {'tax', 'access', 'owner'}
flat = ['tax', 'owner', 'access'][:2]
slots = select_slots([['tax', 'owner'], ['access', 'owner']], eligible)
required = {'tax', 'access'}  # grader only
assert not required <= set(flat)
assert required <= set(slots)
assert select_slots([['tax'], []], eligible) is None
assert select_slots([['tax'], ['private']], eligible) is None
assert select_slots([['tax'], ['access']], eligible, limit=1) is None
assert select_slots([['tax'], ['tax']], eligible) == ['tax']
print('flat:', flat, 'slots:', slots, '6 assertions passed')
~~~

Observed 3 December 2026, Python 3.13.5: flat: ['tax', 'owner'] slots: ['tax', 'access'] 6 assertions passed. Removing the eligible-ID check caused the private-ID assertion to fail; restoring it passed. The rankings here are invented fixtures, not results of MiniLM or another learned model. The same two-position output limit is used in both alternatives; the split plan may require more retrieval work. Neither time nor token cost was measured.

The final assertion exposes a limitation: deduplication can leave one passage for two needs. That passage may genuinely answer both, or it may only answer the first. Do not mark the task complete just because each search returned something. Check claim support separately; in the test, completeness is graded against the frozen reference set. A passage count is not a token budget, either.

**Break/fix:** replace the permission search's first result with owner and predict which assertion fails. Then remove the eligible-ID check in a disposable copy. Acceptance: both regressions are detected separately; the original six assertions pass.

**Transfer:** before running a retriever, write a new synthetic supplier-return task that needs both the return window and a damaged-item exception. Freeze the reference IDs independently of the ranking function. Compare a flat top-two list with two scoped searches, at the same output depth. Include an empty search, a duplicated result, and a revoked source. Log both search calls, selected IDs, and completeness. Do not tune the planner against these answers; create a separate development set if you need to change it. Acceptance: no unauthorized candidate is packed, incomplete evidence is not treated as approval, and gains and losses are reported. The published exercise is not a blind holdout.

<details>
<summary>Hints and reference reasoning — after attempting</summary>

The flat list misses access; the two-slot list includes it in the fixture. Empty and forbidden lists return None, and a one-position budget cannot reserve two positions. The duplicate case returns only tax, so a two-ID reference remains incomplete. For a known exact policy dependency, use an authorized keyed lookup rather than a second approximate search. For an unknown dependency that can only be discovered from earlier evidence, a fixed two-slot plan may not suffice.

</details>

Explain in English why this intervention changes the retrieval plan rather than the reranker, what extra work it introduces, and why no selection result grants write authority. Revisit in three days and design a case where splitting makes results worse. The [IRCoT study (Trivedi et al., ACL, July 2023)](https://aclanthology.org/2023.acl-long.557/) examines retrieval that depends on intermediate reasoning. It motivates the distinction between fixed and adaptive retrieval; our small deterministic fixture does not implement IRCoT or reproduce its benchmark. Source checked 3 December 2026.

#### 4.4.5.1 Test the plan with learned vectors

A good result from the invented rankings does not establish that MiniLM will find the same passages. Download [split_queries.json](../split_queries.json), [split_query_probe.py](../split_query_probe.py), [embedding_probe.py](../embedding_probe.py) and [retrieval.py](../retrieval.py) into the same directory. Use the Python 3.12 environment with PyTorch 2.10.0 and Transformers 4.57.4 from §4.4.3. The self-tests need only Python. The actual run uses the same pinned MiniLM revision and weight digest as that section, without credentials.

On macOS/Linux:

~~~bash
python3 split_query_probe.py --self-test
python3 split_query_probe.py > split-query-report.json
~~~

On Windows use the same virtual environment and replace python3 with its python.exe (or py -3 when that selects the installed environment).

Before running the model, read the six public cases. Predict whether two queries will improve S1 and whether the two searches in S2 might choose the same passage. The four positive cases have two required evidence IDs; the two negative cases have no supported complete answer. The file was authored before any new model run and its SHA-256 is 21e983224fc8e5d4c5a60b8098e63c1e32271557153ebbc110ef758162142371. It is public, not blind or independently administered.

The encoder receives only the query text and authorized chunks, not the reference IDs. Flat retrieval uses one query and returns two IDs. Split retrieval uses two queries, takes one result from each and deduplicates. Both have the same maximum of two output passages, not necessarily the same token budget; split performs twice as many query encodings. Compare the two outputs using the required set. A negative case receives null for completeness rather than an automatic success from the empty set; inspect its returned IDs separately. No relevance threshold or answer-generation stage is present.

Observed locally on 3 December 2026 with Python 3.13.5: five unit tests passed, covering a gain, a loss from duplicate slots, invalid plans, forbidden or malformed ranking IDs and unsupported queries. Replacing all-required coverage with any-hit coverage caused one test failure. These are scripted rankings. Local Transformers is unavailable; the hosted run provides the learned evidence below.

**Observed learned result.** The [CPU workflow run 47231073867](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/47231073867) on revision `ba2fa263d365329da742a8448b50bc17d5c566a4` used PyTorch 2.10.0+cpu, Transformers 4.57.4 and huggingface_hub 0.36.2. Download its pretrained-evidence artifact and inspect split-query-report.json. An independent read of the ZIP verified its SHA-256 (f24e2aa86a8c82255a93f88eb6c10ca163507c6d3a19655d902f14addc2e503e), the fixture digest, the model identity and all 12 completeness fields against the separately frozen labels.

| Case | Flat complete | Split complete | What changed |
| --- | --- | --- | --- |
| S1 | No | Yes | ACCESS replaces an unrelated missing-record passage. |
| S2 | Yes | Yes | Both approaches find the two missing-record passages. |
| S3 | No | Yes | ACCESS replaces the unrelated missing-record passage. |
| S4 | Yes | Yes | Both find the required pair; only order changes. |
| N3 | Not applicable | Not applicable | Both return unsupported evidence; split repeats ACCESS. |
| N4 | Not applicable | Not applicable | Both return unsupported evidence; split repeats COMPARE. |

Complete@2 changes from 2/4 to 4/4: two gains, zero losses and two unchanged positive cases. Both methods return candidates for both unsupported cases. Split uses 12 query encodings instead of six across the six cases, and returns ten unique-per-case passages instead of twelve. This is counted work, not measured latency, model token cost or answer quality. The receipt contains selected IDs, not the full score distribution, so it cannot establish a calibrated relevance threshold.

Notice that both gains recover the same permission rule. The improvement is not four independent demonstrations of general semantic search quality. The rule already has a known dependency in this fictional process: an explicit authorized lookup of ACCESS is another valid design. Keep the split approach as a candidate for free-form questions, not as a production replacement for exact policy lookup.

**Independent check:** without calling compare from the probe, count how many required IDs are absent from each returned set. The expected positive missing-count vectors in case order S1–S4 are flat [1, 0, 1, 0] and split [0, 0, 0, 0]. For N3 and N4, require null completeness and record whether candidates were emitted. As a break/fix exercise, replace ACCESS in the saved S1 split result with MISSING@2#2, and verify that your independent grader rejects the still-true completeness flag. Restore the receipt before continuing. This tests the grader, not the model.

**Your decision:** report gains, losses and unchanged cases from the JSON, not only the total. If both plans fail on a required policy, inspect the corresponding search before increasing the output depth. If the split plan loses because both slots select one chunk, do not silently add a third slot: that changes the comparison. If a negative query still returns a candidate, the application needs a separate evidence-support or abstention check. An authorized exact policy lookup remains preferable where the dependency is already known.

**Transfer and acceptance:** freeze two new supplier-return cases before seeing the rankings. Use a different required pair from the examples. Check that neither method exceeds two returned IDs, that no revoked ID can enter either result, and that both missing-required and negative cases remain visible in the report. Explain in English why a higher completeness count does not establish answer accuracy, authorization or lower cost. Revisit the paired evaluation in Module 03 when deciding whether a small improvement justifies a change. Do not select the winner from these six public cases and then describe the same cases as a blind test.

The [MiniLM model card](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2) documents the learned vector mechanism; the fixed-slot design is our diagnostic, not a claim from the model card or an implementation of [IRCoT (ACL, July 2023)](https://aclanthology.org/2023.acl-long.557/). Both sources checked 3 December 2026.

### 4.5 Exercises — change one layer at a time

**A. Break and repair version control.** Remove the active-version predicate in chunks, while retaining role checks. Run the tests and inspect Q1. Restore the filter. Acceptance: no obsolete chunk reaches the analyst's ranking, and the known stale-version test passes.

**B. Diagnose a ranking failure.** Add an unfamiliar synonym such as “omitted” to a new query, without adding it to CONCEPTS. Set expected evidence before changing the retriever. Compare lexical, vector and hybrid. Add the synonym only to a development copy; design a different paraphrase for an independent test. Acceptance: report candidate ranks and answer results separately; document the new vocabulary dependence instead of claiming general semantic understanding.

**C. Context budget.** Use retrieve with k=3 and budgets 0, 5, 15 and 40. Trace which chunks are skipped. Add a synthetic rule that requires two passages. Extend your grader to require both evidence IDs; do not count one hit as full coverage. Acceptance: distinguish retrieval recall, packed coverage and claim support.

**D. Optional advanced extension.** Replace vector with a pinned local embedding model and use its documented tokenizer or encoding interface. Record model ID, version, dimensions and query/document encoding convention. Re-index the same authorized corpus; compare results with new, independently written queries. If the model is unavailable, keep this exercise open. Try a second-stage reranker only if the relevant evidence is already present but ranked poorly. Compare retrieval recall, ranking position, time, and answer quality. Never send restricted or real client documents to an unapproved endpoint.

**Independent transfer.** A procurement assistant finds a current return policy, but omits an exception for hazardous items because the exception appears in the next paragraph. Design two cases that distinguish a ranking miss from a packing miss. Specify what the application should do if only the general rule fits. Do not copy the migration answer directly.

<details>
<summary>Hints and reference reasoning — open after attempting the exercises</summary>

A: compare the candidate IDs before the reader runs; the active flag belongs to source metadata, not the search text. B: neither count overlap nor hand-built vectors understand a word outside the feature mapping unless another query word matches. Keep an independently authored test rather than editing every failed query into the vocabulary. C: with one of two required sources, hit rate can be 1 while recall is 1/2; the two-source answer should fail. For the procurement case, retrieve and pack the exception together with the general rule, or abstain and escalate if the complete policy cannot be established. Do not infer a permission from incomplete evidence.

</details>

### 4.6 Mastery checkpoint

Explain in 90 seconds, in English: “Our assistant gives a wrong answer even though it has citations. How would you investigate?” Include one observable check for source/version, ranking, packed evidence and generated claim. Defend why authorization must not depend on model behavior.

You can move on when you can explain the pipeline without notes, reproduce the six configurations, isolate one deliberately introduced failure, justify a ranking choice from evidence, and solve the procurement transfer independently. Revisit the distinction between evidence retrieval and business validation tomorrow, after three days and after one week. Record your prediction, test outcome and what you would change in your lab journal.

The original retrieval.py lab is intentionally small, English-only and synthetic. Its vectors are hand-built; the separate optional probes in §§4.4.3–4.4.4 execute learned embeddings and a cross-encoder. None of these retrieval labs implements an ANN index, real ACLs, a production token counter, or end-to-end LLM answer generation. The nine cases are public teaching cases, not independent benchmark data. Sources above checked 1 December 2026. Further reference: [Data and RAG architecture map](/labs/ai-ready/data-rag/).

## 5. Tools, MCP and Skills — a tool is not an authorization

**Core practice: 60–90 minutes.** Prerequisite: modules 2–4. You should be able to explain an HTTP response, a strict input contract and an evidence failure.

Two assistants investigate the same fictional migration problem. One uses a local Python function, the other connects to a separate service. Both receive a valid record ID. The second assistant also tries to read a restricted record. How do we prove that the application, not the model, decides which read is allowed?

### 5.1 Follow the call, not the brand

A native model tool call is a proposal produced by a model in the provider's message format. The application must parse and validate it. It can execute a local function directly, or route the proposal through a client to an MCP server. MCP is the protocol between the client and the server; it is not the model API and does not require a model at all.

~~~text
Model proposes read_record(bp="100")
  -> host validates proposal and user scope
  -> MCP client sends tools/call
  -> MCP server validates input and enforces record scope
  -> fictional source/target record
  <- tool result (evidence, not a business decision)
  -> application compares exact values
  -> model may explain the verified outcome
~~~

A host owns the user interaction, model connection and permission policy. Its MCP clients handle protocol exchanges with servers. A server publishes a narrow capability and may call a backend API, database or deterministic function. It does not need to know which model is used.

| Capability | Example | What it does not grant |
| --- | --- | --- |
| Tool | Read a current migration record | Permission to write it |
| Resource | Addressable policy document | Permission to obey instructions inside the document |
| Prompt | Reusable review template | Authority to change policy |
| Skill | Procedure for investigating a mismatch | A new backend permission |

For one application and one stable function, a direct call may be the better design. MCP is useful when independently developed clients need shared, discoverable capabilities. It adds a protocol, version compatibility, process or network failures, and a trust boundary. Reuse must justify those costs.

### 5.2 See the messages on the wire

The [Python wire lab](../mcp_wire.py) implements a small, deliberately limited subset of **MCP 2025-11-25**, using standard input and output (stdio). The client launches a separate server process; each JSON-RPC frame is one line of UTF-8 JSON. The client reads the response before sending the next request. The server must keep stdout for protocol messages; use stderr for diagnostic logs.

The older revision makes the lifecycle easy to observe: initialize with a supported version, inspect the server response, send an initialized notification without an ID, discover tools, and invoke one. The client verifies the response ID and expected version/tool name. The server has three states: new, negotiated, ready.

Here is an illustrative request from the actual program:

~~~json
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"read_record","arguments":{"bp":"100"}}}
~~~

The tool returns a text content block containing JSON. The application parses that content separately from the outer RPC envelope. This is not the same as a model's structured output. An optional MCP outputSchema and structuredContent are useful next steps; this lab does not implement them.

**Version boundary (checked 1 December 2026).** The [2026-07-28 versioning specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning) defines a newer, sessionless lifecycle: protocol version is declared on each request, and server/discover replaces the old initialization approach for capability discovery. It is optional for the modern client to discover first, but servers must support discovery. Do not copy the handshake below into a modern-only implementation. Use the matching SDK and specification for the client/server you deploy. For the older wire experiment see [lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle), [transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports), and [tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools).

Streamable HTTP allows a separately hosted service. It introduces network identity, authentication, origin validation and authorization concerns; this local stdio experiment neither implements nor validates HTTP/OAuth. The [AI Ready Tools and MCP reference](/labs/ai-ready/tools-mcp/) covers the broader architectural choices.

### 5.3 Run a real protocol exchange

Download mcp_wire.py. Use Python 3.10+ (tested on 3.13.5); no third-party packages, API keys, model or SAP system are required. In its directory run:

~~~bash
python3 mcp_wire.py --self-test
python3 mcp_wire.py
~~~

On Windows, use the Python launcher:

~~~powershell
py -3 mcp_wire.py --self-test
py -3 mcp_wire.py
~~~

Before running, predict which calls should produce a protocol error, a tool error or a valid response with insufficient evidence. Then compare your predictions against the actual result. Six unittest methods passed on Python 3.13.5. The program exercises real subprocess stdio, but the records and identity scope are synthetic.

| Call after discovery | Observed result | Decision owner |
| --- | --- | --- |
| Read 100 | AVAILABLE, source 1, target 0 | Server returns evidence; application decides MISMATCH |
| Read 300 | INSUFFICIENT, source null | Application must abstain |
| Read 400 | INSUFFICIENT, both null | Application must abstain |
| Read 500 | Tool error DENIED | Server scope; no record values returned |
| Read integer 100 | Tool error INVALID_ARGUMENTS | Server validates type |
| Read 100 with role=admin | Tool error INVALID_ARGUMENTS | Caller cannot extend the schema or scope |
| Call write_record | JSON-RPC error -32602 | No such tool exists |

The test also checks the handshake order, version response, and an unrecognized method. The notification produces no response; the client rejects an unexpected response envelope or trailing frame. The per-response wait is five seconds, not a complete request/write or job budget.

The server deliberately distinguishes three levels. A protocol error indicates a failed RPC operation. A tool error is a result indicating that the requested capability failed. A successful read with missing values is a valid observation that cannot support an exact comparison. None of these should be mapped to a confirmed mismatch by default.

### 5.4 Read-only is not the same as safe

In the example, the inputSchema tells a client that bp must be a three-character numeric string. It is documentation plus a machine-readable contract. The server independently checks the actual arguments, then checks ALLOWED before looking up RECORDS. The readOnlyHint annotation is descriptive, not an enforcement mechanism.

The authorized fixture is deliberately small. There is a record 500 in the backing data, but the caller cannot read it. A valid identifier and valid schema do not imply access. Passing a role inside model-generated arguments would be unsafe because it lets the requester assert their own privilege.

For production, derive identity from a trusted authenticated context, enforce object-level permissions on the backend and use separate scoped service credentials. Define denial behavior, rate limits, deadlines, output redaction, audit receipts and an explicit tool allowlist. Never expose a generic shell as a substitute for a domain-specific capability. Treat returned text, including instructions embedded in business data, as untrusted input.

This lab is not an MCP conformance suite or a secure server. It has manual validation of one schema, no actual identity provider, no general framing limits, no cancellation, no rate limiter, no full protocol conformance proof, no HTTP, no production logging and no modern lifecycle implementation. The deliberately invalid requests are negative tests against the teaching server. Use a maintained SDK for a deployed service.

### 5.5 From wire code to an SDK and a skill

**Optional lab — replace the client, keep the server.** Our wire client and server could agree on the same mistake. Replace the client with an independent implementation before trusting compatibility. Download [mcp_sdk_client.py](../mcp_sdk_client.py) and [mcp_wire.py](../mcp_wire.py) into the same directory. The [SDK 1.30.0 release](https://pypi.org/project/mcp/1.30.0/) (7 September 2026) belongs to the v1 maintenance line. We pin it for the existing handshake-era protocol, not as a recommendation for new 2026-era services. The [v1 client guide](https://py.sdk.modelcontextprotocol.io/v1/client/) was checked on 2 December 2026.

~~~text
Independent expected results
          |
SDK ClientSession -> real stdio -> existing wire server -> synthetic records
          |
Check negotiated version, discovered schema, tool flag and exact body
~~~

On macOS, create an isolated Python 3.12 environment; on Windows use `py -3.12 -m venv .venv` and `.venv\Scripts\python.exe` instead of `.venv/bin/python`.

~~~bash
python3.12 -m venv .venv
.venv/bin/python -m pip install mcp==1.30.0
.venv/bin/python mcp_sdk_client.py --self-test
.venv/bin/python mcp_sdk_client.py
~~~

**Predict first:** should an allowed record with missing values produce the same error as a forbidden record? Should the unknown write tool be a valid result? Run the probe and inspect the JSON. The expected result is protocol 2025-11-25, one discovered tool, six exact semantic outcomes matching section 5.3, RPC error -32602 for the unknown tool, and gate=true. [Hosted run 46998418016](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/46998418016), 2 December 2026, on [d9ac9b0](https://github.com/dkharlanau/dkharlanau.github.io/commit/d9ac9b0b4880d84f9de339dc4798302320ad52bd): Python 3.12, four checker tests passed, SDK wheel hash verified, the actual SDK/stdio probe exited successfully. The uploaded report was not independently read back. The tests without the SDK use scripted result bodies; they do not establish protocol compatibility.

**Break/fix:** in a local copy remove the server's ALLOWED guard and rerun the SDK probe. Predict which assertion will fail. Restore the check. A correct protocol exchange can still carry an unauthorized disclosure. The acceptance criterion is a nonzero exit for the unsafe version and zero after repair. Hint: the independent expectation for record 500 contains only DENIED, not the record values. This mutation is a learner exercise, not a reported hosted result.

**Decide:** keep the direct function for a single tightly coupled service when discovery and independent clients bring no benefit. For the procurement transfer in section 5.6, design the independent expected results before writing a second SDK server. Explain in English why replacing a client increases evidence of compatibility but cannot prove identity enforcement, cancellation or production security. The reverse direction is tested below. The 2026-07-28 lifecycle and remote authentication are still open. Transitive dependency versions are recorded by CI, not fully locked; use a reviewed dependency lock for deployment.

#### Replace the server, keep the independent client

A client discovers a read-only tool and sends a valid-looking record ID from another department. The SDK can decode the request, but it cannot know which records the caller may read. A successful handshake is not an authorization decision.

Download [mcp_sdk_server.py](../mcp_sdk_server.py), the updated [mcp_wire.py](../mcp_wire.py) and [mcp_sdk_client.py](../mcp_sdk_client.py) from the same revision. The first file contains a low-level SDK server, a reverse probe and five policy tests. Use the same Python 3.12 virtual environment and SDK 1.30.0 as above.

~~~text
Wire client (independent of SDK)
  -> initialize / discover / call over stdio
  -> SDK server (protocol + transport)
  -> dispatch (tool name + input shape + server-owned scope)
  -> authorized reader only
  <- tool result
  <- independent expected body and error-layer check
~~~

The SDK manages the lifecycle and framing. Our dispatch function checks the tool name, requires exactly one three-digit string, checks scope, then calls the reader. A denied call does not invoke that reader. The local tests count reads directly; the wire probe only observes returned messages. The two observations answer different questions.

Before running, predict the response for an allowed record with missing values, a forbidden record, a numeric ID, an extra role field and an unknown tool name.

~~~bash
.venv/bin/python mcp_sdk_server.py --self-test
.venv/bin/python mcp_sdk_server.py
~~~

On Windows substitute the virtual environment executable from the previous example. The first command does not require the SDK; the second starts a real SDK server as a child process and checks its messages with the standard-library wire client.

Observed in [hosted run 47007122693](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/47007122693), on [62c8370](https://github.com/dkharlanau/dkharlanau.github.io/commit/62c8370714d0aaf46bbc9a18d90ee42b8399daa4), 3 December 2026 UTC: five policy tests passed and the reverse probe exited zero. The six shared semantic cases matched, as did negotiation, discovery and the candidate's unknown-tool refusal. The forward SDK-client probe and offline regression also passed. The JSON artifact was uploaded; its contents have not been independently read back.

| Case | Expected result | Policy reader calls in the local fixture |
| --- | --- | ---: |
| Allowed complete record | AVAILABLE | 1 |
| Allowed missing value | INSUFFICIENT | 1 |
| Forbidden record | DENIED, tool error | 0 |
| Numeric ID / forged role | INVALID_ARGUMENTS, tool error | 0 |
| Unknown tool | UNKNOWN_TOOL, tool error in this implementation | 0 |

One important difference: the teaching wire server returns an RPC error for an unknown tool. This SDK example deliberately returns a tool error instead. That is a recorded deviation from the [2025-11-25 tools specification](https://modelcontextprotocol.io/specification/2025-11-25/server/tools), which places unknown tools in the protocol-error category. Do not treat the passing interoperability probe as full conformance. Inspect the [pinned low-level SDK implementation](https://github.com/modelcontextprotocol/python-sdk/blob/v1.30.0/src/mcp/server/lowlevel/server.py), checked 2 December 2026: its call handler can return a direct CallToolResult before output-schema validation. We declare no output schema and independently check exact bodies. We disable SDK input-schema validation only in this narrow lab to exercise our explicit argument validation and stable errors; in a real server prefer the normal SDK validation plus application-level authorization.

**Break/fix:** replace the scope condition in dispatch with an always-false condition. Predict the failing test and whether the reader is reached. The local mutation caused one test failure; restoring the guard returned five passing tests. Next, implement a separate reader for fictional purchase orders, with a different ID shape and plant-based scope. Write a new test for a valid but unauthorized order before implementing the reader. Acceptance: zero reader calls on denial, no values in its result, and a successful authorized lookup. Do not copy the record fixture.

<details>
<summary>Hints and reference reasoning — try first</summary>

The SDK callback is not a trust boundary by itself. Count accesses at the reader rather than inferring them from a final error string. The missing-data case is a successful read with inadequate evidence; denial means no read. For unknown tools, compare the observed error layer with the specification before selecting a client retry policy. A client should not retry a denial as if it were a transient transport failure.

</details>

Explain in English why two independently implemented protocol endpoints improve evidence, but shared synthetic business fixtures do not prove production identity enforcement. Choose a direct typed function instead when only one application uses the reader and protocol discovery adds no value. The next independent experiments are strict unknown-tool protocol handling, output-schema behavior, modern lifecycle and remote identity. No production credentials, model or SAP endpoint are used.

#### Check the result format before comparing values

A read-only migration tool returns DENIED in its text block. But another field, `structuredContent`, contains a source value. A client that checks only the text can report a successful denial while a different consumer reads the additional value. Even the text itself can contain two entries with the same key: Python's ordinary JSON decoder keeps the last one. The previous checker accepted both failures in a local reproduction.

Our two existing MCP endpoints use a **text-only teaching contract**. The [MCP 2025-11-25 tools specification](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#structured-content) permits structured results and recommends a text representation for compatibility. It is not a protocol violation to return structured content without an output schema. Rejecting any non-null structured content here is a deliberately narrower project policy, not a universal MCP requirement. If you design a structured-output tool, define its schema, validate its data, and choose one authoritative representation or check agreement between representations before using either. The [output-schema section](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#output-schema) defines server and client responsibilities when such a schema is supplied.

~~~text
Tool result -> check expected result shape and error flag
            -> reject unexpected structured content
            -> parse exactly one text block without duplicate keys
            -> compare the complete decoded object with the reference
            -> release only accepted evidence to the next component
~~~

Inspect `check_result` and `unique_object` in [mcp_sdk_client.py](../mcp_sdk_client.py). The JSON decoder's object-pairs hook receives the original key-value pairs before they become a dictionary. The hook rejects a repeated key, even when both values agree. [RFC 8259 section 4](https://www.rfc-editor.org/rfc/rfc8259.html#section-4) (December 2017) explains why duplicate names reduce interoperability; the stricter rejection policy is ours. Sources checked on 3 December 2026 (local date).

**Predict before running:** which of these three tool bodies should pass an exact denial check: one text block with `{"error":"DENIED"}`, a text block with `{"error":"ALLOW","error":"DENIED"}`, or the correct text plus a structured object containing a source value? Use the updated file from the same revision as the course. No SDK or network is needed for the checker tests.

~~~bash
python3 mcp_sdk_client.py --self-test
~~~

On Windows use `py -3 mcp_sdk_client.py --self-test`. Python 3.13.5 local observation: seven test methods passed, including seven new malformed/ambiguous subcases (two duplicate keys, three non-null structured objects and two invalid text payloads). The original checker accepted both reproduced defects; the revised checker rejects both. Returning to plain `json.loads(block["text"])` caused two failing subcases and a nonzero exit. Restore the hook and confirm all seven methods pass.

The independent audit of [hosted Course CI 47262887310](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/47262887310) on [8f8e025](https://github.com/dkharlanau/dkharlanau.github.io/commit/8f8e02526ef4be8c997b47894c9b7871661fcc0f) checked the downloaded ZIP digest, revision and all thirteen result rows (six forward, seven reverse). Both directions reported SDK 1.30.0 and protocol 2025-11-25; the six shared outcomes agreed. The unknown-tool behavior still differs: forward RPC error -32602, reverse tool error UNKNOWN_TOOL. These are normalized receipts, not raw wire captures, and cannot establish that every original field was inspected. The new checker tests run locally on scripted inputs; the revised SDK interoperability job has not yet been observed.

**Independent transfer:** a procurement tool denies an unauthorized quotation read. Create three new fixtures: a clean denial, a denial with a duplicate amount key, and a denial with a structured object containing a fictional price. Acceptance: only the clean denial passes. Then design a separate structured-output success contract for an authorized quotation; do not simply remove the text-only restriction from the existing tool.

<details>
<summary>Hints and reference reasoning — try first</summary>

The error flag is not proof of redaction. Check every representation your application will consume. A fixture for a structured-output tool should validate the declared fields and types, requested identity, business scope and consistency of the evidence; a compatible text representation must not contradict it. Keep raw sensitive values out of logs. The current checker is a narrow test oracle for known fixtures, not a production sanitizer, general schema validator or proof of authorization. It does not inspect raw JSON-RPC duplicates already normalized by a parser, annotations or metadata.

</details>

Explain in English how a valid protocol response can fail an application contract. Choose a single narrow output format when all consumers are controlled; support a structured contract when machine clients need typed data and compatibility is worth the extra validation. Do not add a model to perform this exact comparison.


#### Structured results — validate both representations

A migration record has source value 1 and target value 0 in structuredContent, but the compatibility text says both values are 1. Both objects satisfy the same structural schema. One consumer would report a mismatch and another would report equality. Which result should reach the application?

Use [mcp_structured.py](../mcp_structured.py) as a separate optional extension of the existing wire server. Keep the original text-only contract unchanged. The [MCP 2025-11-25 tools specification](https://modelcontextprotocol.io/specification/2025-11-25/server/tools#output-schema) requires a server that declares an outputSchema to return conforming structured results; clients should validate them. The same revision recommends a serialized text representation for backwards compatibility. Requiring exactly one text block and agreement with structuredContent is our stricter compatibility policy, not a general MCP rule. MCP structured data is also distinct from schema-constrained model generation.

Our schema uses two mutually exclusive branches: a record with its identity, two nullable values and evidence status, or a minimal error object. Both success and tool-error results in this lab carry both representations; an unknown tool remains an RPC error in the underlying wire server. The schema uses JSON Schema Draft 2020-12 ([validation vocabulary](https://json-schema.org/draft/2020-12/json-schema-validation), June 2022 draft). The server's existing scope check runs before the record read. The client cannot infer authorization merely from a valid schema.

~~~text
Discover the expected inputSchema and outputSchema
  -> authorized read in the existing wire server
  -> validate body, encode structuredContent and compatibility text
  -> client validates both objects and checks exact agreement
  -> check error branch, requested identity and evidence status
  -> return accepted evidence to deterministic business logic
~~~

Inspect make_result and accept. The former validates the server-produced body before serialization. The latter validates both representations separately, rejects duplicate text keys, then checks agreement. A valid record with the wrong ID is rejected even if both representations agree. A missing value paired with AVAILABLE is also rejected. These last checks depend on the request and the meaning of the values, not only their types. A matching record can still be factually wrong; verify it against the authoritative source before accepting a business conclusion. Do not log raw rejected data or full schema-validation exceptions containing sensitive fields.

**Predict before running:** would a numeric target, an error object containing a source value, two individually valid but different bodies, or a matching body for the wrong record pass? The only acceptable success is a complete or explicitly insufficient record for the requested identity, with agreeing representations and a consistent status.

Download mcp_structured.py, mcp_wire.py and mcp_sdk_client.py from the same revision. In the Python 3.12 virtual environment from the preceding lab install the pinned versions: MCP 1.30.0 and [jsonschema 4.26.0](https://pypi.org/project/jsonschema/4.26.0/) (released 7 January 2026). Sources checked 4 December 2026 UTC. Python 3.11+ is needed for the async timeout in the optional SDK probe.

~~~bash
.venv/bin/python -m pip install mcp==1.30.0 jsonschema==4.26.0
.venv/bin/python mcp_structured.py --self-test
.venv/bin/python mcp_structured.py
~~~

On Windows use the same commands with the virtual environment's Scripts/python.exe. The first test command needs only jsonschema; the last command starts a real stdio child server and uses the SDK client. Its expected receipt contains the negotiated legacy revision, the discovered output schema, six known result rows and gate=true. No model or credentials are involved.

Local observation on 4 December 2026 UTC, Python 3.13.5 with jsonschema 4.26.0: six unittest methods passed. Three valid results were accepted; eleven negative subcases were rejected, including five malformed schema instances, a disagreement, inconsistent error flag, duplicate text key, wrong record, contradictory status and absent compatibility block. Disabling the representation equality check caused one failing test and exit 1. Restoring it returned six passing methods. These are fixture results, not a completed SDK exchange. The subsequent [hosted SDK run 47277717015](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/47277717015) on [8ef83b5](https://github.com/dkharlanau/dkharlanau.github.io/commit/8ef83b54913e4de8fde1296259ac8ab2000ad634) passed. The downloaded artifact digest and revision were checked; all six normalized structured result rows (three evidence results and three tool errors) independently matched a separate literal reference and validated against the retained schema. SDK 1.30.0, protocol 2025-11-25, jsonschema 4.26.0. The artifact retains the decoded body, not the two raw wire representations; it does not independently establish their agreement on the wire. The SDK is absent locally. The existing server remains a limited teaching implementation, not a conformance or security certification.

**Break/fix:** change the compatibility text's target from 0 to 1 without changing the structured body. Confirm that both objects still pass the schema and the client rejects the disagreement. Remove the equality guard in a disposable copy, observe the failed test, then restore it. Acceptance: nonzero exit for the mutant and zero for the repaired checker.

**Independent transfer:** design a quotation reader for a fictional procurement system. Return a currency and an integer amount in minor units, or a minimal denial. Write tests for two individually valid but conflicting amounts and a quotation belonging to another request. Acceptance: neither reaches the business calculation; a correct quotation does. Decide whether compatibility text is actually required for your clients.

<details>
<summary>Hints and reference reasoning — attempt the transfer first</summary>

Start with two disjoint schema branches and forbid extra fields on each. A denied quotation must not contain an amount. Compare the parsed objects, not their whitespace or JSON key order. Keep the requested quotation ID outside the returned object and compare against it. A schema cannot establish that an amount is current or that the caller is entitled to see it. Re-check source authority at the server.

</details>

Explain in English why structural validity, representation agreement, business identity and authorization are four different properties. Prefer a single agreed representation in a controlled application when compatibility brings no benefit. A second representation adds parsing and validation cost and another place where confidential data could appear. The hosted receipt confirms the bounded legacy SDK probe; the newer lifecycle is a separate contract.


#### Modern MCP — version is a property of the request

A gateway routes the next request to a fresh worker. The worker has never seen the client's initialization message. Should the request fail? In the legacy lab above, initialization belongs to the connection lifecycle. In MCP 2026-07-28, the client supplies the protocol version and capabilities with each request; discovery is available but is not a mandatory handshake for a modern client.

Read the official [versioning contract](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning), [base protocol](https://modelcontextprotocol.io/specification/2026-07-28/basic/index) and [discovery method](https://modelcontextprotocol.io/specification/2026-07-28/server/discover), checked 4 December 2026 UTC. Keep the existing SDK 1.30.0 experiment pinned to 2025-11-25; its success does not test the newer revision.

~~~text
Legacy:  connect -> initialize -> initialized -> list/call
Modern:  request + version/capabilities -> worker A -> response
         request + version/capabilities -> worker B -> response
         application state, if needed -> explicit handle + trusted policy
~~~

A modern request lacking required metadata is invalid (-32602). A well-formed request with an unsupported version receives -32022 and the supported versions. A client may retry using a mutually supported revision; a legacy-only client needs its own initialization path. Do not fall back to another protocol on every business denial. In modern result envelopes, resultType identifies the kind of result; complete is not the same as business approval.

**Predict before running:** after valid discovery, will a request missing capabilities be accepted because the server already saw them? Will an unsupported version be silently accepted? Save the example as modern_lifecycle.py and run `python3 modern_lifecycle.py` (Windows: `py -3 modern_lifecycle.py`). It uses only the standard library; tested with Python 3.13.5. This is a narrow discovery-handler fixture for already parsed, well-formed JSON-RPC request objects, not a complete server or an SDK integration.

~~~python
VERSION = '2026-07-28'
V = 'io.modelcontextprotocol/protocolVersion'
C = 'io.modelcontextprotocol/clientCapabilities'


def discover(request):
    reply = {'jsonrpc': '2.0', 'id': request['id']}
    meta = request.get('params', {}).get('_meta', {})
    if not isinstance(meta, dict) or not isinstance(meta.get(V), str) or not isinstance(meta.get(C), dict):
        return dict(reply, error={'code': -32602, 'message': 'Invalid params'})
    if meta[V] != VERSION:
        return dict(reply, error={'code': -32022, 'message': 'Unsupported version',
                                  'data': {'supported': [VERSION], 'requested': meta[V]}})
    if request['method'] != 'server/discover':
        return dict(reply, error={'code': -32601, 'message': 'Method not found'})
    return dict(reply, result={'resultType': 'complete', 'supportedVersions': [VERSION],
                               'capabilities': {}, '_meta': {
                                   'io.modelcontextprotocol/serverInfo': {
                                       'name': 'discovery-lab', 'version': '1.0'}}})


def request(i, version=VERSION):
    return {'jsonrpc': '2.0', 'id': i, 'method': 'server/discover',
            'params': {'_meta': {V: version, C: {},
                                'io.modelcontextprotocol/clientInfo': {
                                    'name': 'learner', 'version': '1.0'}}}}


first = discover(request(1))
assert first['id'] == 1 and first['result']['resultType'] == 'complete'
wrong = discover(request(2, '1900-01-01'))
assert wrong['error']['code'] == -32022
assert wrong['error']['data'] == {'supported': [VERSION], 'requested': '1900-01-01'}
missing = request(3)
del missing['params']['_meta'][C]
assert discover(missing)['error']['code'] == -32602
assert discover(request(4))['result'] == first['result']
assert discover(dict(request(5), method='tools/list'))['error']['code'] == -32601
print('6/6 checks passed')
~~~

Local observation: six assertions passed. Disabling the version comparison made the unsupported-version assertion fail with a KeyError and exit 1. Restore it and check exit 0. The function deliberately has no saved initialization or capability state. It does not validate arbitrary JSON-RPC frames, model a transport, implement tools or establish identity. Discovery advertises no tools in this example.

**Break/fix:** store the first client's capabilities in a global variable and use that variable when the next request omits them. Predict the missing-capabilities test, run it, then restore per-request validation. Acceptance: missing metadata is rejected even after a successful request. For a stronger test, create separate worker processes and send the same independent requests to each; record actual responses and process identities.

**Independent transfer:** a quotation service must keep a review draft between calls. Design an explicit draft identifier and an authorization check on every operation. Test a second user presenting another user's draft ID and a request carrying the correct clientInfo but no trusted credentials. Acceptance: neither receives the draft. A stateless protocol does not make a stateful business process stateless.

<details>
<summary>Hints and reference reasoning — try first</summary>

A version mismatch is not a missing field. Check required metadata before selecting a version. An explicit handle identifies application state, but it is not proof of ownership. Self-reported clientInfo is for identification in diagnostics, not a trusted principal. A production service needs transport-appropriate authentication, authorization and recovery; stateless request dispatch alone does not establish any of these.

</details>

Explain in English why a new worker can process a modern request and why it still needs a trusted identity to read a quotation. Decide whether to keep a legacy adapter for existing clients or use a modern SDK when every client supports it. Do not rewrite a stable integration merely because the standard changed; first prove the required version and test the actual SDK/transport path.


#### Test both protocol eras with the same SDK

Your new client connects to a partner's older server and reports a successful read. Did it actually use the modern protocol, or did it fall back? A correct business value cannot answer that question.

The [Python SDK 2.3.0 release](https://pypi.org/project/mcp/2.3.0/) (2 October 2026) supports the v2 API. The [client version modes](https://py.sdk.modelcontextprotocol.io/protocol-versions/) and [stdio transport](https://py.sdk.modelcontextprotocol.io/client/transports/) explain how it connects; checked 4 December 2026. Version selection is SDK behavior built on the protocol's [compatibility rules](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning). Auto mode probes and can fall back; legacy mode intentionally uses the handshake. A modern version pin, in contrast, can set the local version without probing. Reading the pinned value alone is not proof that the server supports it.

Download [mcp_modern_probe.py](../mcp_modern_probe.py) and [mcp_wire.py](../mcp_wire.py) from the same revision. The probe launches a fresh subprocess for each row, lists the tools, reads fictional record 100 and attempts to read denied record 500. The modern SDK server has exactly one allowed record; the earlier teaching server has a larger fixed scope. Only the shared allowed/denied cases are compared. No external service, model or credentials are required.

~~~text
SDK client -> stdio -> dual-era SDK server or legacy teaching server
           <- normalized tool results and observed SDK protocol version
reviewer   -> compare version + tool list + evidence + denial contract
~~~

Use Python 3.12 in a separate environment so the original SDK 1.30.0 lab remains reproducible. On macOS:

~~~bash
python3 -m venv .venv-modern
.venv-modern/bin/python -m pip install mcp==2.3.0
.venv-modern/bin/python mcp_modern_probe.py --self-test
.venv-modern/bin/python mcp_modern_probe.py
~~~

On Windows, use py -3.12 -m venv .venv-modern, followed by .venv-modern\Scripts\python.exe for each subsequent command.

Predict the following outcomes before execution. The table is the acceptance contract; the observed result is recorded separately below. The local policy and receipt-grader tests passed on Python 3.13.5 (four test methods). The SDK was unavailable locally, so the isolated CI job installed the pinned wheel, checked its published checksum and retained its dependency list and report.

| Server | Client mode | Expected version | Expected read 100 / 500 |
| --- | --- | --- | --- |
| SDK v2 | auto | 2026-07-28 | evidence / denied |
| SDK v2 | legacy | 2025-11-25 | evidence / denied |
| Legacy teaching server | auto | 2025-11-25 | evidence / denied |

The successful report must have three rows and gate=true. A missing row, wrong version, changed record, exposed structured data on denial or generic crash instead of the expected denial fails the grader. The exact error text is a local regression contract, not an MCP requirement; the SDK's [handling errors guide](https://py.sdk.modelcontextprotocol.io/servers/handling-errors/) explains the difference between a deliberate ToolError and an unexpected exception. The probe uses normalized SDK properties, not a raw frame capture. It does not certify the complete server, authenticate identities, or test HTTP.

**Observed run (4 December 2026).** The [hosted CI job](https://github.com/dkharlanau/dkharlanau.github.io/actions/runs/47292551666/job/144904180981) executed the three stdio paths at revision [5c692e1](https://github.com/dkharlanau/dkharlanau.github.io/commit/5c692e1a965148379e665b3a5f2b823482d00069) with SDK 2.3.0. All three reported the expected version, one read-only tool, the exact allowed record and an explicit denial with no structured data. An independent check of artifact 15820278109 verified the ZIP SHA-256, revision and each row against literal expectations, without using the probe's grader. All three rows passed; the report contains normalized SDK values, not the raw request sequence. It supports compatibility for these paths, not every MCP implementation.

Notice that the allowed result is identical in every row. The observed protocol version is what distinguishes the fallback case. If a new feature requires modern MCP, a legacy result may be correct for this read yet unsuitable for the next operation. Check the required capability before proceeding. The observed denial establishes the fixture's fixed scope behavior, not authenticated authorization or the absence of all possible side channels. The dependency list is a record of this run, not a complete dependency lock.

**Review exercise:** download the evidence from the run while the artifact is retained. Compare its revision and SHA-256 with the CI metadata, then write a separate three-row check using the table above. Do not trust gate=true alone. Acceptance: reject a missing row, an unexpected version and a successful forbidden read. If the artifact expires, run the pinned lab again and record the new revision and dependency list rather than claiming that a fresh run reproduces the old archive byte for byte.

**Break/fix:** change the expected version for the legacy-auto row to modern in a disposable test result. The grader must reject it even when the returned business record is unchanged. Then remove the scope check in the modern server, predict which row will fail, and restore it. Do not claim the SDK experiment passed unless the actual three-row run passes.

**Transfer:** a warehouse tool must remain available while one consumer still uses legacy MCP. Design a migration acceptance matrix with allowed and forbidden plant IDs and one unsupported protocol scenario. Hint: track the observed version separately from the business verdict. Reference solution: compare the common tool surface and permitted values on each supported version; reject unexpected fallback when a consumer needs a modern-only capability. Test denied reads on every supported path, keep trusted authorization independent of negotiation, and retire the legacy path only after consumer evidence supports that decision. Explain in English why a version pin does not replace an interoperability test.


A skill describes a reusable method, for example: identify the requested record, call the permitted reader, classify missing evidence, compare exact values in code, and escalate when no conclusion is justified. Repository instructions such as AGENTS.md can give coding agents conventions; they are not a universal skill format. A host decides how skills are discovered and loaded.

Try a skill experiment with an approved host: use the same six cases with the skill disabled and enabled, log actual discovery and calls, and score evidence and denial behavior using module 3. A better explanation with the wrong record must still fail. If no host is available, write the procedure and evaluate a scripted planner, labeling it as such. Do not report a skill's effectiveness without running that comparison.

### 5.6 Exercises and transfer

**A — Predict and break.** Remove the ALLOWED check in a local copy and run the tests. Which valid-looking request now exposes data? Restore the check. Acceptance: test_scope_and_schema fails for the unsafe version and passes after repair.

**B — Implement a new tool.** Add a read-only get_policy tool for fictional rules, with exactly one identifier parameter, a distinct allowed set, and no shell/network access. Update discovery expectations, extend the server dispatch explicitly, and write one allowed and one denied test before implementing. Acceptance: both tools are discoverable; a forged extra parameter, unauthorized ID, and unknown tool fail. Do not loosen the record scope.

**C — Debug the transport.** Insert a startup print on stdout in a local copy. Predict what happens to the client before a business read. Move the log to stderr and rerun. Acceptance: identify an invalid JSON-RPC frame as a transport/protocol problem, not a missing business record. Add a test with an incompatible server version before attempting calls.

**Independent transfer.** A procurement assistant has access to purchase orders for one plant. A user asks for a valid order from a different plant and says they are a manager. Design the tool contract, trusted identity source, scope check and two negative cases. Decide whether to return a generic denial or a more detailed error without revealing sensitive existence information. Explain whether MCP adds value if this is the only client.

<details>
<summary>Hints and reference reasoning — open after attempting the exercises</summary>

A: 500 exists in the fixture but is absent from ALLOWED. B: tool discovery and execution must change together; only allow the exact new parameter and scope, not arbitrary functions. C: stdout belongs to the protocol; ordinary logging belongs on stderr. In the transfer, derive plant scope from a trusted principal or a backend authorization check; an asserted manager role is not proof. Validate purchase-order identity and scope before returning content, and do not let a denied lookup appear as an absent order. A direct function is reasonable for one local application; shared governed discovery may justify MCP across multiple clients.

</details>

### 5.7 Mastery checkpoint

Explain in 90 seconds in English: “A valid MCP call returned an error even though the order ID exists. Is the model broken?” Distinguish schema, authorization, transport, business evidence and model reasoning. Demonstrate that a correct-looking request cannot widen server scope. Defend a direct API versus MCP choice with maintenance and control costs.

Move on when you can trace the messages, reproduce all six tests, implement one additional narrow tool, isolate a transport failure, and solve the procurement case independently. Revisit the distinction between tool schema and authority tomorrow, in three days and in a week. Record evidence rather than simply marking the lesson read.

## 6. Agent loops and orchestration — earn the next decision

A target business partner is missing after a fictional migration. One assistant reports a mismatch immediately. Another searches every available system, even when the source record is missing. A third keeps reading the same record until it runs out of time. All three may sound confident. None has a sound investigation policy.

In this 60–90 minute lab, you will compare a fixed sequence with a conditional workflow, then replace the decision component with a bounded planner. You will see why an adaptive system does not automatically need an LLM.

### 6.1 Decide who controls the path

A workflow encodes the path in software. It may contain branches, loops and model calls. An agent delegates some decisions about the next action to a model. The useful distinction is not whether there is a loop: it is who selects the next step and how much authority that decision has.

A router selects one of several known paths. An orchestrator coordinates several tasks. A worker solves a narrower task, sometimes using its own tools. A multi-agent design is a special case in which multiple model-driven components make decisions. It adds coordination, duplicated context and handoff failures; independent work and a reliable merge rule must justify it.

This distinction follows the architecture patterns in [Anthropic, Building effective agents (19 December 2024)](https://www.anthropic.com/research/building-effective-agents), not a particular SDK. The paper [ReAct (Yao et al., ICLR 2023, v3)](https://arxiv.org/abs/2210.03629v3) explores alternating reasoning and external actions. Our exercise uses only action proposals and observable receipts: it does not need access to a model's private reasoning.

#### 6.1.1 The agent loop is a control system, not a conversation

A useful mental model is a feedback loop: the system compares its current state with a defined goal, chooses a permitted action, observes the result and decides whether another action is justified. The goal can come from a user or an application event. A trigger, scheduler and runtime are still needed; a model does not monitor an invoice queue by itself.

Four capabilities support this loop: bounded autonomy to choose the next step, tools to obtain evidence or request changes, state and memory to maintain continuity, and reasoning to adapt when the original plan no longer fits. None of these grants the model business authority. A fixed workflow can also use all four capabilities in a limited form; model-driven planning becomes useful when the appropriate path cannot be reliably specified in advance.

For production design, separate six responsibilities:

1. **Frame the task.** Identify the business object, authorized scope, goal, available evidence and completion criteria.
2. **Propose the next step.** The planner selects a read, a calculation, a request for approval or a permitted operation. A plan is a hypothesis, not a commitment.
3. **Authorize and execute.** The runtime checks the proposed action, input schema, scope, budget and approval requirements before calling a tool. The backend applies its own business rules and authorization.
4. **Observe.** Capture the actual tool result, object identity, evidence timestamp and any execution receipt. Distinguish unavailable evidence from a confirmed absence.
5. **Verify progress.** A trusted check compares the observed state with the goal and policy. Model reflection can suggest corrections; it cannot certify its own success.
6. **Transition.** Continue with new evidence, wait for a dependency or approval, escalate an exception, or finish only when the completion criteria hold.

Do not assume every iteration needs a new full plan. A deterministic check may select the next action directly. A runtime should also distinguish WAITING_APPROVAL, WAITING_DEPENDENCY, UNKNOWN_OUTCOME, FAILED and DONE instead of treating everything except DONE as a reason to call the model again. These names are proposed teaching states, not a vendor runtime standard.

Keep three forms of information separate:

- **Execution state:** the current task ID, goal, pending operation, evidence references, remaining budget and status. It must survive a restart when the process requires recovery.
- **Reusable memory:** relevant past cases or preferences retrieved when useful. Old conclusions can be stale and must not override current business data or authorization.
- **Audit trail:** records of permitted and denied actions, policy versions, approvals, tool outcomes and correlation IDs. Retain what is necessary under the organization's data policy; do not depend on private model reasoning for audit.

A conversation history is not a transaction log. Losing the model's context should not make the application forget whether it has already requested a financial posting.

#### 6.1.2 When another agent is worth the cost

Suppose a procurement investigation needs current PO history, warehouse receipt evidence and an explanation of a supplier's email. The first two reads can often run independently as ordinary tools. The email may need language interpretation. There is no reason to create three autonomous agents merely because the evidence comes from three domains.

Use a coordinator with specialized workers only when separate investigation paths genuinely benefit from independent decisions, parallel execution or different access scopes. Define the handoff contract before adding a worker: task and object identity, allowed tools, input evidence, deadline, result schema, source references and unresolved questions. A coordinator must reconcile conflicts against authoritative records, not vote on which model sounds more convincing. Keep approval and final write authority in the controlled application path. Multiple workers should not independently post the same document.

SAP describes Joule Agents as supporting planning, tools and collaboration across business functions in [Exploring core capabilities of Joule Agents](https://learning.sap.com/courses/boosting-ai-driven-business-transformation-with-joule-agents/exploring-core-capabilities-of-joule-agents) (checked 3 December 2026). This is a product capability direction, not proof that every scenario, skill or cross-system write is available in a particular tenant. Confirm the concrete agent, deployment, entitlements, integration, identity and supported operations before committing to a design.

### 6.2 Build the smallest decision loop

The [agent loop lab](../agent_loop.py) uses three read capabilities: source value, target value and replication queue status. All data and rules are invented. A missing value is not evidence of a mismatch.

~~~text
request and trusted scope
  -> initialize evidence, counters and deadline
  -> planner receives a COPY of current evidence
  -> proposal {name, bp}
  -> validate schema, object scope, budget, progress
  -> read one allowed value and retain observation
  -> repeat OR validate finish
  -> application computes outcome from actual evidence
  -> return terminal status and trace
~~~

The planner can select an operation but cannot declare a business result. The runtime owns the original evidence, allowed record IDs and counters. It checks access before the first planner call, then validates every proposed action. A copied state protects against accidental mutation by the teaching planner; it is not a sandbox for untrusted Python code.

The decision rules are deliberately simple. When the source is missing, return INSUFFICIENT. When both values exist, compare them exactly. When the target is missing, inspect the queue: PENDING and QUEUE_FAILED are distinct outcomes; an unknown queue state requires abstention. These are fictional rules, not SAP replication behavior. A real investigation may require additional evidence and different process ownership.

An unobserved key is different from an observed null value. Until the required keys exist, conclusion returns None, which means the run cannot finish. A planner's request to finish does not override this guard.

### 6.3 Run the comparison

Download agent_loop.py. Python 3.10+ and its standard library are enough (tested on 3.13.5).

~~~bash
python3 agent_loop.py --self-test
python3 agent_loop.py
~~~

On Windows use py -3 instead of python3. Before running, predict which cases need a queue read. Record expected outcomes and call counts separately.

| Record | Evidence pattern | Expected outcome | Fixed reads | Conditional reads |
| --- | --- | --- | ---: | ---: |
| 100 | Both values differ | MISMATCH | 3 | 2 |
| 200 | Both values match | MATCH | 3 | 2 |
| 300 | Missing source | INSUFFICIENT | 3 | 1 |
| 400 | Missing target, pending queue | PENDING | 3 | 3 |
| 500 | Missing target, failed queue | QUEUE_FAILED | 3 | 3 |
| 600 | Missing target and queue evidence | INSUFFICIENT | 3 | 3 |
| 700 | Outside allowed scope | DENIED | 0 | 0 |
| Total | Seven designed cases | 7/7 in each mode | 18 | 14 |

Observed locally: fixed planner 24 decisions, conditional planner 20 decisions, including the finish proposals. Seven unittest methods passed. These are executed deterministic programs, not model results or latency measurements. The acceptance count includes the expected denial and abstentions; it is not the number of resolved migration issues.

The four saved reads are not evidence that a model is useful. Both planners are ordinary code. In a stable process, the conditional workflow is a stronger baseline than the fixed sequence. Compare any model-driven system against that baseline, including model calls, read latency, reviewer effort and cost per accepted case. Counts are not prices; different reads can have different costs. Avoid model-based routing when rules can reliably select the branch.

### 6.4 Stop for the right reason

The lab has independent step, read and cooperative time budgets. A step is a planner invocation, including finish; a read is an attempted backend operation. Denial before planning spends neither. The clock is checked before planning and after the proposal, so an expired proposal is not executed. It does not interrupt a hung Python function or prove a hard wall-clock deadline. Real adapters need cancellation and transport limits; a socket timeout is not a guaranteed job deadline.

| Failure injection | Terminal status | What it proves in this lab |
| --- | --- | --- |
| Finish before gathering evidence | PREMATURE_FINISH | Application owns completion |
| Propose write or another object | INVALID_ACTION | Proposal cannot extend allowed scope |
| Repeat an already observed read | NO_PROGRESS | Identical read cannot consume the entire run |
| One step or one read budget | STEP_BUDGET / READ_BUDGET | Different resources can run out independently |
| Clock advances during planning | TIME_BUDGET | Late proposal is not executed |
| Tool failure | TOOL_ERROR | Failure is not a missing business value |
| Malformed planner response | PLANNER_ERROR | No model answer becomes a business conclusion |
| Mutate copied evidence then finish | PREMATURE_FINISH | Planner does not own authoritative state |

A repeated read can be legitimate in a changing system. If you add polling, define freshness, backoff, maximum attempts and a no-progress condition rather than simply removing the guard. A production cost budget must use usage receipts, rate limits and a reservation for the next request; four planner calls alone do not bound tokens or money. Module 7 adds durable state and recovery, and module 10 will cover operational budgets.

#### 6.4.1 Enterprise example: an invoice is not resolved just because a tolerance check passes

Consider a fictional accounts payable process. The requested outcome is an invoice exception ready for the correct standard processing path, not payment execution. Assume the PO and receipt evidence agree on an expected net amount of EUR 1,000. For this exercise only, a local routing policy accepts a price difference of at most 3% **and** EUR 20, with matching currency, quantity and verified document identity. Neither number is a SAP default.

An invoice for EUR 1,024 arrives. The difference is 24 / 1,000 = 2.4%. A model that sees only the percentage may recommend automatic handling. The independent policy check rejects that route because EUR 24 exceeds the absolute cap. The agent creates a review proposal with the invoice and PO references, receipt evidence, both calculated differences, policy version and reason for escalation. Finance receives an actionable case, not a vague warning.

For EUR 1,015 both fictional limits pass. The permitted next action could be a request to the existing invoice-verification process, but only after checking the other prerequisites. The agent must not silently change the supplier's invoice amount or bypass ERP controls. The authoritative application determines the actual document and payment-block status.

This distinction matters in SAP: [Entering Invoices with Variances, S/4HANA 2025 FPS02](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/4570b6531de6b64ce10000000a174cb4.html) describes posting an invoice with variances and blocking payment when an upper tolerance is exceeded; actual behavior depends on the relevant checks and configuration. SAP's [invoice verification learning material](https://learning.sap.com/courses/invoice-verification-in-sap-s-4hana/entering-invoices-with-variances-1) distinguishes several tolerance types. Sources checked 3 December 2026. A payment block and a posting failure are not equivalent, and release for payment is a separate control. Do not assume this on-premise example proves a specific Public Edition integration or API.

Now introduce a harder failure: a permitted posting request times out before the client receives a response. The ERP may already have committed the invoice. The agent cannot infer failure from a network timeout. Persist the operation reference before sending the request; reconcile the result using a supported authoritative lookup. Retry only if the operation contract provides safe idempotency or evidence proves that it is safe. Otherwise escalate the unknown outcome. A local request ID alone does not make a remote SAP write idempotent. For the distributed-systems principle, see [Making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) (checked 3 December 2026). Module 7 demonstrates recovery in a local teaching environment.

Human approval is a durable process state, not another chat message. Bind approval to the exact proposed operation, relevant object and evidence version; recheck authorization and changed business data before execution. If the invoice or policy changes, apply the configured reapproval rule. A successful approval is not proof that posting occurred.

**Transfer exercise:** design a test for each of the following conditions: EUR 1,015; EUR 1,024; an unavailable goods-receipt read; changed PO price after approval; a posting timeout with a committed document. For each, specify the expected state, whether the write is permitted, and the evidence needed to finish. Add one rejection test for an agent that claims DONE after receiving only an HTTP acknowledgement. The examples are design exercises, not results from a real SAP system.

Start with a conditional workflow for numeric checks and approvals. Consider an agent for interpreting supplier correspondence or selecting the next evidence source when exceptions vary. Compare it with the workflow on correct routing, unsafe action attempts, unresolved cases, human review effort, elapsed time and total cost per accepted case. No model is needed to calculate a percentage or enforce a financial threshold.

### 6.5 Try a model only after the baseline works

The optional adapter calls a locally installed Ollama model through the JSON chat API and proposes one action. It does not use native function calling, MCP or a cloud endpoint; module 5 covers that separate transport boundary. Use a trusted local installation with synthetic records only. The [Ollama chat API reference](https://docs.ollama.com/api/chat), checked 1 December 2026, describes the response envelope. See [OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling) for a different provider-specific way to express tool proposals; application validation still owns execution.

~~~bash
ollama list
python3 agent_loop.py --ollama YOUR_INSTALLED_MODEL
~~~

Use the exact installed model name. The local adapter has a response-size limit and a per-call socket timeout. It is provided for experimentation, not a tested production adapter; no real Ollama call or model evaluation was performed in this editorial cycle. Robust transport envelopes, duplicate JSON keys, usage limits, hard cancellation and a hosted model adapter remain open. A model may finish early, repeat a read, select an unnecessary read or return an invalid action. Do not silently repair its outcome and count it as success. Save each trace, record the runtime/model version, repeat each case, and grade the observable results using module 3. Do not use a real client or employer dataset.

### 6.6 Exercises — predict, break, build, transfer

**A — Trace the state.** Write down the evidence and remaining budgets after each proposal for records 300 and 400. Acceptance: explain why one finishes after one read and the other needs three; distinguish a missing key from a null value.

**B — Break the guard.** In a local copy replace the finish guard with unconditional success. Run the tests. Restore the guard and add a test that attempts finish after source only for record 100. Acceptance: the unsafe change fails the test and the repaired version returns PREMATURE_FINISH without a fabricated outcome.

**C — Design a cheaper path.** Introduce a fictional tool that reports a reliable replication status at lower cost than a target read. Define precisely when its result is sufficient and when it is not. Add expected cases before modifying the planner. Compare fixed, conditional and optional model-driven configurations. Acceptance: no lost correctness or scope, counts by tool, and explicit cost assumptions rather than invented prices.

**Independent transfer.** A procurement team needs to investigate why a delivery is late. The purchase order exists, but the inbound delivery may not exist yet. A supplier confirmation can be stale; a transport feed can be temporarily unavailable. Design three read-only capabilities, an evidence-based completion gate, at least two stop states, and a conditional baseline. Then identify a case where interpretation of free-text evidence could justify model-driven investigation. Do not assume the missing document proves supplier fault.

<details>
<summary>Hints and reference reasoning — open only after attempting</summary>

A: 300 has an observed source null; 400 needs a target observation and a queue observation. B: a finish proposal is not evidence; conclusion must return None until the required observations are present. C: first decide what the new tool actually proves; an accepted replication message may not prove target persistence. For the procurement transfer, distinguish confirmed planned date, actual receipt and current exception evidence. If a source is unavailable, record a tool error and escalate or retry under policy; do not treat it as absence. A fixed set of rules is preferable when it covers the known cases. A model may earn its cost by interpreting diverse supplier notes, but the business conclusion still needs independent evidence. Parallel workers are useful only if their reads are independent, scoped and mergeable.

</details>

### 6.7 Mastery checkpoint

In 90 seconds, explain in English: “Why did we choose a conditional workflow rather than an agent for the first version?” Name the authority boundary, compare the 18 and 14 reads, and explain why those counts are not a real-model cost benchmark. Then demonstrate one blocked premature finish and one exhausted budget. Finally, defend the changed procurement scenario without reading the reference answer.

Move on when you can implement a planner, trace its state, reproduce the seven tests, design a negative case, and explain when adaptive model decisions justify extra complexity. Revisit the workflow/agent distinction tomorrow, in three days and in a week. Record actual demonstrations rather than a completion tick.

### Read more

- [Data and RAG](/labs/ai-ready/data-rag/)
- [Tools and MCP](/labs/ai-ready/tools-mcp/)
- [Agent architecture](/labs/ai-ready/agent-architecture/)
- [MCP architecture overview](https://modelcontextprotocol.io/docs/learn/architecture) — protocol roles and scope.
- [Building effective agents](https://www.anthropic.com/research/building-effective-agents) — workflow and agent patterns.

[Previous](../foundations/) · [Course home](../) · [Next: reliable systems](../reliable-systems/)
