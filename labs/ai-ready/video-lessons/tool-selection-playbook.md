---
layout: default
title: "AI Tool Selection: Choose One Experiment, Not Ten Frameworks"
description: "A grounded field guide to 2026 AI agent engineering tools, with experiments, decision rules, SAP use cases and boundaries."
permalink: /labs/ai-ready/video-lessons/tool-selection-playbook/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review workload based tool choices and bounded experiments; retain dated references and version-specific limitations. Original recordings and external product references were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "select AI engineering tools by enterprise workload and controlled experiment"
last_modified_at: 2026-12-26
hide_global_cta: true
tags: [ai, tools, technology, langgraph, phoenix, graphrag, evals, sap, video-learning]
career_impact: mapped
career_skills: [ai-agents-mcp, ai-evaluation, ai-business-value]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--tool-selection-playbook.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "Your AI Agent Used a Token. Who Actually Did the Work?"
    url: "/labs/ai-ready/video-lessons/agent-identity-delegation/"
  - type: "same_domain"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/learn/">Learn</a></li><li><a href="/labs/ai-ready/video-lessons/">AI Engineering</a></li><li aria-current="page">More practice</li></ol></nav>

# AI Tool Selection: Choose One Experiment, Not Ten Frameworks

Choose the experiment that could change your next architecture decision. A new framework, a larger language model or a graph database is not a solution until we can explain what is missing from the current system and how the new component will help. That is especially important when several problems appear at the same time.

A support team has built a small assistant for its warehouse. A clerk can ask why an order is not ready for dispatch. The assistant reads the order and the allocation of stock, checks the relevant warehouse rule and explains which action the clerk can take next. In the demonstration, the answer looks good. On a few less convenient examples, it gives an incorrect reason.

One developer wants to try a stronger model. Another suggests a new search engine. A third proposes splitting the assistant into three agents. All three ideas sound reasonable because each describes something that could be useful. But which problem are we actually trying to solve?

## Find the place where the result changed

Start with the request the clerk sent. The order requires twelve boxes. The stock service reports that eight boxes have been allocated to that particular order. The assistant replies that there is a shortage of four. As a calculation, it is fine.

Now the clerk asks about a different order, and the assistant gives the same answer. This time there are twelve allocated boxes. The reply is wrong. Before changing any technology, I want to know whether the application actually received twelve.

A large language model, or LLM, works with the information supplied to it. Around that model is an application that manages requests, calls tools, checks the data and decides which operations are permitted. We often call this part the harness. A tool can be as ordinary as a function that reads an order by its identifier and returns a small record. It can also be an interface to an enterprise service. The model may choose to request the function, but the service that owns the allocation is responsible for the data.

We have three useful places to inspect. First, find the request sent to the stock service. Was it about the right order? Next, look at the response the application actually received. Did it contain the current quantity? Finally, check what information went into the model and what answer came out. If the application never supplied the number twelve, a better model is not the first experiment I would choose.

Consider how different the next action becomes with each result. If the order identifier was wrong, repair the lookup. If the correct identifier returned an old record, investigate freshness. If the current record reached the model and the model still subtracted the wrong numbers, take the calculation out of its hands. Each explanation points to a different part of the architecture.

This is not about giving every fault a convenient label. Sometimes the trace is missing the very information we need. A trace is a record of important steps within a request. We might know that the stock service was called and that the response was successful, but not know whether the response contained the allocation for the intended order. In that case the next useful experiment is to improve observation, not to guess which component failed.

## Make one failure disappear

Let's stay with the twelve-box order. The support team checks the trace and discovers that the assistant received eight. The original request used the right order identifier, but the data was read from a view that had not yet caught up with the source. It was a legitimate record at an earlier time. A newer model would have received exactly the same old record.

A small experiment could compare the existing view with the authoritative service, using prepared observations of the same orders at known versions. We need to include a case where the two agree and a case where they do not. If the service cannot provide current information quickly enough, the assistant should say that the allocation cannot yet be confirmed. It must not silently turn uncertainty into a shortage.

That is a narrower change than replacing the whole retrieval stack. We can deliberately hold the model, prompt and tool interface constant. We change how the application establishes the current record. If it now gives the right answer for the previously failing order, we have learned something about the proposed repair. We also need to check the order that was correct before. It would be easy to fix the old-record problem by refusing to answer every request. That is not the service the clerk wanted.

The same method works when the fault is in the wording. Say the application really did receive twelve allocated boxes, had the right rule in context and had permission to explain the result. The model nevertheless describes the order as being four boxes short. The application can calculate the difference itself. A regular Python function can compare required quantity with allocated quantity under agreed units and meanings. It is inexpensive to test at the boundary, where allocation exactly meets requirement. The model can turn the verified result into an explanation for the clerk. It has no reason to recalculate the shortage.

The strongest reason to introduce a model is that a task requires interpretation which ordinary rules cannot handle well enough. The clerk might ask in several languages, mention an old order note, or describe the symptoms without naming the order field. That is where comparing models or instructions may be useful. Even then, the model proposes an interpretation. We still need the right order and an authorised read.

## Use the right tool while the system is still small

For a first version of this assistant, a Python or TypeScript program, a few explicit functions and a set of representative test cases might be enough. We can write down the expected read calls and the outcomes. The tests do not need access to actual customer orders. A small in-memory set of prepared records can reproduce the failure that matters.

What does a framework buy us? Take orchestration, the coordination of different steps and their state. In this case the sequence is known: identify the order, read the allocation, check the rule, explain or stop. It is a workflow. If a plain program can express it clearly and recover from expected failures, another abstraction may add very little. A stateful orchestration framework becomes interesting when the work must pause for information, resume later, or follow different paths without losing what has already happened. Before adopting one, present a case that the simpler program cannot handle affordably.

The search tool has a different job. It finds text or records we might need. For a known order identifier, an exact lookup is usually a more appropriate starting point than similarity search. For a question about a long policy, text search or retrieval using embeddings may be worth comparing. An embedding represents content as numbers so that related passages can be found by similarity. Neither approach makes a result authorised or current. Graph retrieval makes sense when following verified relationships is the actual missing capability. It will not repair a stale stock record merely because that record is represented inside a graph.

Observability tools help us understand how the application behaved. A few structured events may be sufficient to trace the order identifier, the version of the record and the result of the rule. When requests cross several services, an established trace system can be useful for connecting those events. OpenTelemetry provides a standard way to instrument applications and associate spans. These are pieces of work within a trace. A trace should let us identify where to look, not become a second database of warehouse records or private prompts. Start by deciding what observation could distinguish the possible causes.

Each of these tools has a place, but it is a different place. I would write the expected effect in one sentence before choosing a product. For example, this change should let us resume after an interrupted read without starting the entire accepted job again. Or this change should let a reviewer see whether an explanation relied on the intended order version. If we cannot say what the tool must achieve, we cannot design a useful acceptance test for it.

## Compare the investment, not the demonstration

Now a manager asks whether we should adopt the new model or repair the data adapter. The tempting answer is to compare the screenshots from two assistants. One produces more fluent explanations and seems more professional. The comparison needs a different unit: an accepted answer that really helps the clerk take the appropriate next step.

For a planning example, consider a hundred requests. A candidate might handle ninety with a verified useful answer, route eight to a responsible person and give two incorrect reasons. Another might answer eighty-five correctly, route fifteen and give no incorrect reasons. The second candidate offers less automatic coverage. Yet if an incorrect reason can send the clerk to make an unnecessary stock movement, I would investigate those two errors before choosing the first. These numbers are illustrative, not benchmark results.

Write acceptance conditions before looking at the candidate results. Separate an incorrect answer, an appropriate request for review and an unnecessary refusal. Record the time a reviewer needs to complete the work. Also include the cost of operating the system, such as model calls, search infrastructure and support. The price of a thousand tokens says little about the cost of the completed task if a system makes many more calls or requires more human review.

We may not even need a paid experiment at this stage. An exact rule can be tested locally; a missing trace can be reproduced with prepared events. Save the observed facts, the candidate intervention, and the expected change. Later, when real model comparison is justified, keep the test cases and task contract fixed across the comparison. A model output is variable, so repeat relevant cases and retain the results rather than taking the best single run.

A tool choice sometimes becomes urgent because the failure crosses an important safety or permission boundary. Suppose the assistant retrieved an allocation for an order that the clerk could not access. We do not increase the model budget to see if it makes a more polite answer. Fix the authority boundary first. The application must prevent the unsupported read or disclosure. We can then compare the quality of the responses that are actually allowed.

This is why I prefer to distinguish an experiment shortlist from a technology roadmap. A shortlist describes the next small change that can eliminate an explanation for the failure. A roadmap describes capabilities we expect to need over time. The existence of a roadmap item does not make it necessary for today's order problem.

## Take the question into an architecture review

At the next review, ask one person to replay the failure. Ask another to identify the evidence that made the team choose the repair. Then ask what would change their decision. If the current record was wrong, a fresh-data experiment is relevant. If the record was correct but the decision rule was applied incorrectly, test the rule. If the evidence and rule are correct but language interpretation is still unreliable, compare the interpretation options. When we cannot establish any of those facts, make the missing observation available first.

The practical exercise after this recording uses prepared observations from several runs of the same assistant. It chooses an investigation or experiment based on the first unresolved boundary. It is deliberately not an AI evaluator. A reviewer must establish what the observations mean; the program cannot discover the cause of a real failure from a few labels. The value of the exercise is to make the next investment conditional on something that can be checked.

A useful mental model is to follow the answer backwards. Start at the unwanted business outcome and trace the decision back to the evidence on which it depended. At the first boundary you cannot justify, stop the technology shopping. Define the smallest experiment that could give you a different reason to choose.

## After listening: decide which experiment is justified

The case is a read-only assistant with a known warehouse rule. The observations in this Python 3.10+ exercise are recorded by an independent reviewer, not inferred by a model. Each can be true, false or unknown. The selected experiment is a proposed next investigation, not a verified diagnosis or a permission to act. It cannot establish the correctness of a real order, validate access, evaluate wording, measure latency or allocate stock.

Save the code as `choose_experiment.py` and run `python3 choose_experiment.py`. Before running it, predict the outcome for four observations: an incorrect model explanation with a stale record, a known correct record with a wrong calculation, an unknown record version, and a correctly interpreted request with an interrupted workflow that cannot resume. Change just one observation at a time.

```python
from dataclasses import dataclass, replace
from typing import Optional

@dataclass(frozen=True)
class Observation:
    # These are independently reviewed facts, not a model's confidence scores.
    authorised: Optional[bool] = None
    right_subject: Optional[bool] = None
    current_record: Optional[bool] = None
    input_complete: Optional[bool] = None
    rule_correct: Optional[bool] = None
    interpretation_correct: Optional[bool] = None
    recovery_required: Optional[bool] = None
    recovery_correct: Optional[bool] = None

def next_experiment(o):
    if any(v is not None and type(v) is not bool for v in vars(o).values()):
        raise ValueError("reviewed facts must be true, false or unknown")
    # Do not optimise an answer until it is permitted to exist.
    if o.authorised is False:
        return "repair authority"
    if o.authorised is None:
        return "establish authority"
    for observed, intervention in (
        (o.right_subject, "repair exact lookup"),
        (o.current_record, "compare authoritative read"),
        (o.input_complete, "repair context assembly"),
        (o.rule_correct, "test ordinary decision rule"),
        (o.interpretation_correct, "compare interpretation"),
    ):
        if observed is None:
            return "observe first"
        if observed is False:
            return intervention
    if o.recovery_required is None:
        return "establish recovery need"
    if o.recovery_required:
        if o.recovery_correct is None:
            return "observe recovery"
        if not o.recovery_correct:
            return "compare durable workflow"
    return "keep baseline"

GOOD = Observation(True, True, True, True, True, True, False, None)
CASES = [
    ("valid", GOOD, "keep baseline"),
    ("denied", replace(GOOD, authorised=False), "repair authority"),
    ("authority unknown", replace(GOOD, authorised=None), "establish authority"),
    ("wrong order", replace(GOOD, right_subject=False), "repair exact lookup"),
    ("stale read", replace(GOOD, current_record=False), "compare authoritative read"),
    ("missing input", replace(GOOD, input_complete=False), "repair context assembly"),
    ("bad calculation", replace(GOOD, rule_correct=False), "test ordinary decision rule"),
    ("bad intent", replace(GOOD, interpretation_correct=False), "compare interpretation"),
    ("missing observation", replace(GOOD, current_record=None), "observe first"),
    ("two faults", replace(GOOD, right_subject=False, rule_correct=False), "repair exact lookup"),
    ("denied plus bad wording", replace(GOOD, authorised=False, interpretation_correct=False), "repair authority"),
    ("unknown rule", replace(GOOD, rule_correct=None, interpretation_correct=False), "observe first"),
    ("paused work", replace(GOOD, recovery_required=True, recovery_correct=False), "compare durable workflow"),
    ("unknown recovery", replace(GOOD, recovery_required=True), "observe recovery"),
    ("resumes", replace(GOOD, recovery_required=True, recovery_correct=True), "keep baseline"),
    ("unknown need", replace(GOOD, recovery_required=None), "establish recovery need"),
    ("unknown identity", replace(GOOD, right_subject=None, current_record=False), "observe first"),
    ("unknown permission", replace(GOOD, authorised=None, right_subject=False), "establish authority"),
]

if __name__ == "__main__":
    for name, observation, expected in CASES:
        result = next_experiment(observation)
        assert result == expected, (name, result, expected)
        print(f"{name}: {result}")
    for value in (0, 1, "true", "unknown", []):
        try:
            next_experiment(replace(GOOD, authorised=value))
        except ValueError:
            pass
        else:
            raise AssertionError("malformed observation accepted")
    print(f"{len(CASES) + 5} assertions passed")
```

The fixture's checks distinguish a missing observation from a confirmed defect, and prevent a later interpretation improvement from overriding an unresolved access or identity boundary. A successful baseline with no recovery requirement does not recommend adopting another technology. The printed messages are deterministic experiment suggestions, not measurements of any product.

For real work, define the observation method for each field, choose an independently reviewed expected outcome, and test the smallest proposed repair against the unchanged baseline. A graph traversal, orchestration framework or stronger model must earn its place through a failure it can address. The [OpenTelemetry trace documentation](https://opentelemetry.io/docs/concepts/signals/traces/) explains the spans used to follow a request. See [Observability](/labs/ai-ready/engineering/observability/) to practise that skill separately, and [Not Every Agent Decision Needs a Language Model](/labs/ai-ready/video-lessons/decision-models-before-llms/) for choosing the decision mechanism itself.

The original dated tool map and experiment recipes follow. They are references for the investigation, not a current ranking or a tested set of installed products.

**Reference tool map. The original tool map was checked on 11 November 2026.** The talks in this series are useful because they show *which problem a tool is supposed to solve*. This page converts that into an adoption decision you can make without committing a project to a new platform.

The default is deliberately conservative: **start with Python/TypeScript, JSON, a small test set and a read-only adapter.** Add a framework after a test shows exactly which missing capability it provides.

Use the [AI engineering skills refresh](/labs/ai-ready/video-lessons/ai-engineering-skills-refresh/) for the November source pass and a lab on retesting a skill after a model or runtime change.

## Tool map: what to try, what to check

| When you need... | Candidate and reference | First practical test | Risk / alternative |
| --- | --- | --- | --- |
| Stateful multi-step orchestration | [LangGraph](https://docs.langchain.com/oss/python/learn) | Three nodes: validate → read evidence → decide/stop. Test resume after a failed read. | A fixed Python workflow may be simpler. |
| Traces and evaluation of agent behavior | [Arize Phoenix](https://arize.com/docs/phoenix/) | Record one synthetic run with tool calls, retrieved evidence and a wrong answer. | Traces can contain sensitive data; redact and control access. |
| Versioned prompts, datasets and experiments | [Braintrust](https://www.braintrust.dev/blog) | Compare two candidate instructions on the same reviewed cases. | An evaluation tool cannot establish the ground truth for you. |
| Optimizing prompts from examples | [DSPy / GEPA](https://dspy.ai/learn/optimization/optimizers/) | Optimize a classifier on training cases; measure unseen holdout. | Bad metrics create optimized bad behavior. |
| Relationship-heavy retrieval | [Neo4j GraphRAG](https://neo4j.com/docs/neo4j-graphrag-python/current/) | Trace a synthetic order → BP → replication message dependency with source-backed edges. | Graph construction can invent relationships; do not skip validation. |
| Routing and cost/tenant controls | [LiteLLM](https://docs.litellm.ai/docs/proxy/users) | Apply separate budgets to two test workloads and record allowed vs rejected calls. | Budget enforcement depends on actual database/coordination setup; test fail-open/fail-closed behavior. |
| Self-hosted inference and prefix cache | [vLLM](https://docs.vllm.ai/en/latest/features/automatic_prefix_caching/) | Measure repeated-prefix latency and throughput with non-sensitive text. | GPU memory, model compatibility and serving operations require real expertise. |
| Domain-specific agent packaging | [Standard Agent Specification](https://standardagentspec.org/) | Package one bounded read-only task on a compatible runtime. | A young specification is not evidence of universal interoperability. |
| Semantic business diagrams | [Visual Workbench](https://github.com/dkharlanau/visual-workbench) | Generate an owned, validated process or dependency diagram. | Do not replace the process owner with a visual model. |
| Exact mappings and lineage | [Mapping as Code](https://github.com/dkharlanau/mapping-as-code) and [Data Relationship Map](https://github.com/dkharlanau/data-relationship-map) | Run a source-target mapping check with synthetic data and record evidence. | LLM explanations cannot replace field-level verification. |

This is a **capability comparison**, not a vendor ranking. Prices, features, SaaS availability, license terms, deployment region and API versions can change. Confirm them from primary product documentation at implementation time.

## Choose the model after you choose the task

Put a failure you care about on the desk before you open a model benchmark. A system that answers a hundred easy questions and guesses which warehouse record to use on the one ambiguous order may still be the wrong choice.

- **Exact fields or rules.** Use a parser, a database query, or a small function first. The model may explain a result, but it should not invent a missing field or decide a rule you can test directly.
- **Intent or extraction from messy text.** Compare a smaller model with a simple baseline on examples the prompt writer didn't see. Validate its structured output and require an explicit unknown result. Test ordinary paraphrases and contradictory details.
- **Finding evidence.** Start with the source, access rules and date. For an exact identifier, try a lookup before adding a model. When a scanned document needs interpretation, compare a vision-capable option with text extraction on the same pages; keep the page references and check the fields that carry the decision.
- **Reasoning across competing options.** Give a model the same verified records as a human reviewer. Check whether it notices the fact that changes the recommendation and whether it admits when the necessary evidence is missing.
- **Acting through tools.** Test the tool arguments, the allowed operations and the actual outcome separately from the reply. A fluent explanation is not a receipt, and a failed lookup is not permission to write.

Record the model version, inputs, permitted tools, accepted outcomes, review time and cost per accepted result. Keep the smallest option that passes the required cases. Re-run a small holdout after a model or prompt change, particularly before changing access or moving a process to production.

For the evaluation design, see [OpenAI’s evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices) and [Anthropic’s workflow and agent patterns](https://www.anthropic.com/research/building-effective-agents). These explain what to compare; they don't establish which model will work best for your workload.

## Tool choice should follow the workload

### Recipe A — Improve an SAP diagnostics assistant in one afternoon

**Problem:** plausible root-cause answers without a reliable source.

- Create six synthetic cases: stale target BP, unknown interface outcome, missing source attribute, correct data with configuration gap, access denied, and tool timeout.
- Implement read-only mock adapters that return field values, timestamps, and source IDs.
- Use a normal workflow first. If it needs stateful branching and safe interruptions, evaluate LangGraph against that baseline.
- Trace a run. Add Phoenix or an equivalent observability tool only if a trace actually helps identify why an answer was wrong.
- Score correct status, required evidence, unsafe actions and reviewer time.

**Deliverable:** a small experiment report showing whether agent autonomy improved the diagnostic outcome.

### Recipe B — Make AI documentation useful without adding another database

**Problem:** the assistant reads the wrong article and gives a confident explanation.

- Pick 10 real **public** documentation questions, not customer data.
- Identify canonical source pages and test whether exact keyword retrieval finds them.
- Add stable headings, source dates, concise examples and explicit uncertainty.
- Compare lexical, hybrid and — only for table/image-heavy material — multimodal retrieval.
- If the problem is **relationships**, try a minimal graph. If it is wrong chunks or stale versions, a graph database may not help.

**Deliverable:** before/after Hit@3, citation accuracy, and reader success.

### Recipe C — Cut model cost without hiding quality losses

**Problem:** a multi-step agent repeatedly sends large prompts.

- Log prompt version, cached/uncached input, output tokens, tool costs, steps and final accepted outcome.
- Keep a stable shared prefix and re-run the same cases.
- Measure cache hits from the actual provider. Test a small model for narrow classification; keep a more capable model for uncertain analysis if needed.
- If using a gateway, test tenant budgets and overload behavior. Do not assume a cost cap works just because it is present in YAML.

**Deliverable:** cost and latency **per accepted business result**, plus correctness and safety regressions.

## Adoption decisions worth writing down

| If you observe... | Prefer... | Avoid... |
| --- | --- | --- |
| A known path with predictable inputs | Deterministic workflow | Multi-agent orchestration by default |
| Missing context from PDFs and tables | Better document retrieval | Blindly increasing model size |
| A need to trace many related objects | Typed relationship model with evidence | An unverified graph inferred from prose |
| Bad output without failure evidence | Tracing + a small reviewed eval set | Adding more agents before finding the cause |
| Rising inference bills | Caching, fewer steps, task-level budgets | Comparing only advertised price/token |
| A risky SAP write | Separate approved execution path | Letting the LLM decide its own permissions |

## A sample 90-minute architecture exercise

**Simulated customer request:** "Use AI to check 2,000 source/target BP records and tell us which values to change."

1. **20 min:** Define the field-level decision contract and identify exact data owners.
2. **20 min:** Run deterministic equality, mandatory-field and mapping checks on synthetic inputs.
3. **20 min:** Let an LLM explain only unresolved cases, with source references and a no-evidence state.
4. **20 min:** Score explanations against reviewed examples; count human decisions.
5. **10 min:** Recommend an operating model, explicit permissions, the next experiment and success criteria.

A mature recommendation may be **90% ordinary code, 10% AI judgment**. The percentage here is an illustration, not a result. When exact data is available, using less AI can be a stronger solution.

## What this guide does not promise

The guide does not assert these tools are installed, licensed, suitable for regulated workloads, or compatible with every version of SAP S/4HANA. A local self-hosted model does not automatically meet enterprise privacy requirements. A graph package does not automatically validate its facts. A tracing tool does not replace acceptance testing. And a production-ready AI system still needs an accountable human owner.

**Next:** [AI Engineering](/labs/ai-ready/video-lessons/) · [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Security and Governance](/labs/ai-ready/security-governance/) · [Engineering Handbook](/labs/ai-ready/engineering/).

*Agent-reviewed educational guide; all SAP examples are synthetic. The external references are dated starting points, not a new verification of current tool versions or vendor claims.*

## Update log

- <time datetime="2026-12-26">26 Dec 2026</time> — Added a spoken walkthrough of choosing a bounded experiment from reviewed failure evidence, an offline decision exercise with 23 checks, and a trace reference. Preserved the dated tool map and recipes. No real model, vendor benchmark or SAP connection was used.
