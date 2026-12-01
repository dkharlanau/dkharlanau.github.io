---
layout: default
title: "AI Engineering 04–06 — Connected Systems"
description: "Make AI work with evidence, typed tools and bounded decisions."
permalink: /labs/ai-ready/engineering-course/connected-systems/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-01
hide_global_cta: true
tags: [ai, engineering, learning, agents, evals]
career_impact: mapped
career_skills: [ai-retrieval, ai-agents-mcp, ai-evaluation]
---

[AI Ready](/labs/ai-ready/) / [AI Engineering Course](/labs/ai-ready/engineering-course/)

# Phase 2 — Connected systems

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

The lab is intentionally small, English-only and synthetic. It does not implement learned embeddings, an ANN index, real ACLs, a production token counter, a cross-encoder reranker, or real LLM generation. The nine cases are public teaching cases, not independent benchmark data. Sources above checked 1 December 2026. Further reference: [Data and RAG architecture map](/labs/ai-ready/data-rag/).

## 5. Tools, MCP and Skills

A model cannot know the current stock or master-data value from training alone. It can propose a typed operation. Your application checks the operation, executes an allowed function and returns the result. This is the tool-calling boundary.

MCP (Model Context Protocol) standardizes exchanges between an AI host, its client components and servers. A server can offer tools, resources and prompt templates. A host may connect to several servers. The transport can be local stdio or remote Streamable HTTP. MCP does not replace an ERP API, decide user permissions, or provide a complete agent runtime.

A skill is a reusable procedure packaged for an agent's environment. It can describe when to use a tool, how to interpret results, and what evidence to collect. A skill is not permission to run arbitrary code and its file format is not universal across hosts.

**Build.** Inspect execute in the starter. Define a contract for read_record: input business-partner ID, output source and target, explicit unavailable state. Write a test for an unknown ID and a rejected write. Use the [official MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) and its current getting-started example to wrap the read function in a local server. Pin the SDK version and follow its matching documentation. Use the Inspector or a supported host to list and call the read-only tool. No real SAP connector is needed. Do not expose a shell or filesystem tool to solve this exercise.

Create a small skill file describing the permitted job, evidence requirements, and stop condition. Compare with and without the skill using the same eval cases. Record whether the host actually discovers and follows it.

**Check.** Does a successful MCP call mean the answer is correct? No. It proves a protocol-level exchange succeeded; business meaning, authorization and verification still belong to the surrounding application.

## 6. Agent loops and orchestration

You know how to verify a tax class. Do you need an autonomous agent? If the steps are always read source, read target, compare, and return, a workflow is simpler. Use a bounded agent when the next useful action depends on information discovered during the task.

A minimal tool loop asks a model what to do, validates the selected operation, executes it, appends the result, and either continues or stops. State includes the request, evidence collected, allowed operations, budget and final status. A router selects a path; an orchestrator coordinates work; a worker has a narrower responsibility. More workers introduce coordination, duplicated context and failure modes.

**Build.** Extend the starter with a separate synthetic loop. Begin with a scripted planner; replace it with a real model only after the loop is tested.

~~~python
for step in range(3):
    action = planner(state)
    if action["name"] == "finish":
        break
    result = execute(action["name"], action["bp"])
    state["evidence"].append(result)
else:
    state["status"] = "BUDGET_EXHAUSTED"
~~~

This is a teaching fragment: define planner and state, validate action types and IDs, and verify that finish is accepted only when required evidence exists. A maximum iteration count is not a complete wall-clock or spend budget. Add timeouts and explicit error states. The original starter is a fixed workflow, not an autonomous agent.

**Experiment.** Inject a planner that repeats the same read. Show that the loop stops after three steps. Inject an unknown tool and verify rejection before execution. Compare the fixed workflow and adaptive loop on the same cases and record tool calls and elapsed time.

**Exit test.** Design a read-only SAP incident investigation with three allowed tools. Explain the condition that justifies adaptive planning rather than a fixed workflow, and why adding a second agent would or would not help.

### Read more

- [Data and RAG](/labs/ai-ready/data-rag/)
- [Tools and MCP](/labs/ai-ready/tools-mcp/)
- [Agent architecture](/labs/ai-ready/agent-architecture/)
- [MCP architecture overview](https://modelcontextprotocol.io/docs/learn/architecture) — protocol roles and scope.
- [Building effective agents](https://www.anthropic.com/research/building-effective-agents) — workflow and agent patterns.

[Previous](../foundations/) · [Course home](../) · [Next: reliable systems](../reliable-systems/)
