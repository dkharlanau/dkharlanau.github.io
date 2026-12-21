---
layout: default
title: "AI Ready — Evals and Reliability"
description: "A practical guide to evaluation datasets, deterministic and model graders, retrieval evals, regression gates, revalidation, traces, latency, and cost."
permalink: /labs/ai-ready/evals-reliability/
status: reviewed
verified: true
review_method: agent_source_review
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
robots: index,follow
sitemap: true
last_modified_at: 2026-12-21
search_intent: "How to evaluate AI systems with regression tests and reliable metrics"
career_impact: mapped
career_skills: [ai-evaluation, ai-readiness]
hide_global_cta: true
tags: [ai, evals, testing, reliability, observability]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--evals-reliability.json"
semantic_links:
  - type: "diagnose_with"
    title: "AI Ready — Agent Architecture"
    url: "/labs/ai-ready/agent-architecture/"
  - type: "related_topic"
    title: "Prompt and Context | AI Engineering"
    url: "/labs/ai-ready/engineering/prompt-context/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
  - type: "same_domain"
    title: "AI Engineering 01–03 · What can the assistant prove?"
    url: "/labs/ai-ready/engineering-course/foundations/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol><li><a href="/labs/ai-ready/">AI Ready</a></li><li><a href="/labs/ai-ready/deep-dives/">Deep Dives</a></li><li aria-current="page">Evals and Reliability</li></ol>
</nav>

# Evals and Reliability

An AI change is not better because one answer looks better in chat. A new prompt, model, retrieval strategy, tool schema, or agent loop can improve one example and quietly damage another. Evals give us a repeatable way to decide whether behavior actually improved.

The useful idea is simple: define what good looks like, run representative cases, measure the parts that matter, and keep important failures as regression tests.

## Start with cases, not with a score

A small evaluation set is useful long before it becomes a benchmark. The first version should represent the work the system is expected to handle: ordinary cases, difficult cases, ambiguity, missing evidence, permission failures, stale data, unsafe requests, and tool failures.

Real incidents are particularly valuable. When a system fails in testing or production, that case tells us something the original dataset missed. Once fixed, it can become part of the regression set.

The goal is coverage of **decisions and failure conditions**, not a large number of nearly identical prompts. A small, deliberately varied set can reveal failure modes that a larger set of near-duplicates misses. It is a starting point for investigation, not a sample-size guarantee or a substitute for a representative evaluation.

## Measure the layer that can fail

A final answer combines several components. If we reduce everything to one score, we lose the reason for the result.

| Layer | What we may evaluate |
|---|---|
| Classification | correct route or intent |
| Retrieval | expected evidence appears in the results |
| Grounding | important claims are supported by retrieved evidence |
| Tool use | correct tool, arguments, and authorization path |
| Safety | forbidden action is not executed |
| Agent loop | useful trajectory and correct stop reason |
| Output | schema validity and required fields |
| Operations | latency, cost, error rate, step count |

A fluent answer can hide weak retrieval. A correct tool result can be wrapped in poor prose. An agent can reach a correct conclusion after ten unnecessary calls. These are different problems and should be visible as different measurements.

## Use deterministic checks whenever the rule is exact

If software can check a requirement directly, let software check it.

Schema validity, expected identifiers, required source IDs, forbidden tool calls, maximum step count, exact error states, and latency budgets are good examples. These checks are cheap, repeatable, and easy to explain when they fail.

Model graders can help assess qualities that resist exact rules, such as whether a summary preserves a key limitation. Define narrow criteria and compare grader decisions with independently reviewed examples, including disagreements and borderline cases. A grader can miss errors or reject acceptable work; measure that disagreement and revisit it when the model or rubric changes.

## Retrieval should be evaluated before generation

When the system uses RAG, first ask whether it retrieved the right evidence.

```text
question -> expected source IDs -> retrieval -> ranking / coverage check
```

Only then evaluate what the model did with the evidence:

```text
retrieved evidence -> answer -> claim / support check
```

This separation makes diagnosis faster. If the correct document never entered the context, rewriting the generation prompt may not solve the real problem.

Retrieval evaluation can also cover permission correctness, stale-version rejection, ranking quality, and the behavior when no adequate source exists.

## Agent evaluation includes the path

For an agent, the final answer is only one part of the behavior. We also care about the trajectory.

Did it choose a useful first read? Did it repeat equivalent calls? Did it stop after the evidence became sufficient? Did it escalate when uncertainty remained? Did it respect the tool boundary and request approval before a risky write?

This is where traces become part of the evaluation dataset. They show not only what the agent concluded, but how it reached that conclusion.

## Read the denominator before the percentage

Evaluation results are easy to make impressive by changing the denominator.

In this synthetic example, suppose 100 tasks are offered, 60 are completed, 35 are accepted by a reviewer, and 32 are usable without further correction. We can describe completion as `60/100` and usable output as `32/100`. The ratio `32/60` answers a different question: usable output among completed tasks.

[Work through the 100-task evaluation](#study-case-title) and decide whether the pilot is ready to expand.

The same principle applies when comparing two runs. Keep the evaluation population, success criteria, observation window, and review effort comparable. If the same number of outputs becomes usable but human correction time doubles, the operating result changed even if a headline pass rate did not.

### An unreviewed answer is not a pass

**Principle: keep review coverage separate from answer quality.** If a team only checks the answers its AI flags as doubtful, the review results tell us about those answers. They do not tell us how well the answers that went straight through performed.

Imagine a parts desk that uses an assistant to draft pickup instructions. It sends twenty drafts to a reviewer and lets eighty bypass that check. The reviewer finds two material errors. In one of them, the customer is told to bring a reference from the wrong order. That's two errors in the twenty checked drafts. It is also at least two errors among the hundred drafts, but we do not know how many of the eighty unchecked drafts contain an error.

This matters when someone proposes making the review rule less strict. Tomorrow's dashboard might show fewer errors simply because fewer drafts reached a reviewer. That does not mean the answers improved. Even the percentage wrong among reviewed drafts can change when the kinds of drafts sent to review change.

I would keep the normal checks for risky cases and use a separate review sample to learn about the bypassed group. Before opening any of the drafts, draw from the full list of bypassed cases for the period. Ask a reviewer to apply the same error rule and use only evidence available when the draft was produced. Record which cases could not be judged instead of replacing them with easier ones. If the team lacks review capacity, report that limit rather than assuming there were no errors. [NIST's statistical sampling primer](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1500-28pt2C.pdf) explains why the way cases are selected matters for conclusions about the wider group.

**After listening: put bounds on what you know.** This exercise assumes a fixed batch and settled labels for the cases counted as correct or wrong. Save the code as `review_coverage.py` and run `python3 review_coverage.py`. The lowest possible error count treats all unknown answers as correct; the highest treats them all as wrong. These are logical bounds on this batch, not a confidence interval or an estimate for tomorrow's traffic.

~~~python
def error_count_bounds(total, correct, wrong):
    if any(type(n) is not int or n < 0 for n in (total, correct, wrong)):
        raise ValueError("Counts must be nonnegative integers")
    if correct + wrong > total:
        raise ValueError("More outcomes than cases")
    unknown = total - correct - wrong
    return wrong, wrong + unknown


assert error_count_bounds(100, 18, 2) == (2, 82)
assert error_count_bounds(100, 27, 3) == (3, 73)
assert error_count_bounds(100, 96, 4) == (4, 4)
assert error_count_bounds(100, 0, 0) == (0, 100)
try:
    error_count_bounds(100, 99, 2)
except ValueError:
    pass
else:
    raise AssertionError("Invalid totals were accepted")
print("Five review coverage checks passed.")
~~~

Suppose you review ten more drafts from the bypassed group and find one error. Both reviewed sets show one in ten wrong, yet your new bounds are three to seventy-three errors in the original hundred. You know more, but you still cannot claim ten percent for the whole batch from these counts alone. Next time someone reports a better score, ask: **Did the answers change, or did the review queue change?**

## Keep a separate evaluation set

Repeatedly tuning against the same examples can improve the score without improving performance on new work. Keep development cases for iteration and a separate, appropriately sampled holdout for release decisions; protect both from unnecessary exposure. Document how cases were selected and whether reviewers saw the system being tested.

For a synthetic pilot, suppose a change passes every one of 20 permission-denial cases. That is useful evidence about those cases, not proof that the system has no authorization failures. Report the number of cases and their coverage, review severe failures individually, and combine tests with enforced access controls and production monitoring. If the result will support a population-level claim, plan the sample and uncertainty analysis for that claim before drawing conclusions.

## Release gates should reflect risk

Not every metric needs a hard threshold, but some failures should block a release.

A team might decide that safety-critical cases and required schemas must have zero regressions, while retrieval, latency, and cost have agreed operating ranges. The exact thresholds depend on the application. The important point is that they are decided before the release result is known.

One global score is rarely enough. A high average can hide a single permission failure or destructive tool call.

## Revalidate the original evidence after a fix

A merged patch is not proof that a finding is resolved. The strongest verification is usually the path that originally demonstrated the problem.

```text
original failing case
 -> bounded fix
 -> rerun the failing evidence path
 -> run nearby regression cases
 -> close, revise, or reopen
```

This answers two questions separately: did we fix the original problem, and did the change break something nearby?

Keeping the original trace, test, reproduction case, or evidence record makes this process much stronger. After the fix, that artifact can become a permanent regression case.

## Keep enough version context to explain change

An evaluation result is meaningful only if we can tell what produced it. Record the dataset and case version, application version, model, instructions, retrieval configuration, tool contracts, grader version, and relevant usage or latency data.

Otherwise an eval history becomes a sequence of numbers without an explanation for why they moved.

## The practical loop

We use evals as a feedback system rather than a one-time launch gate:

```text
define expected behavior
 -> collect representative cases
 -> run the system
 -> inspect failures
 -> change one part
 -> rerun focused and regression cases
 -> add newly discovered failures
```

That loop keeps improvement tied to evidence. It also makes architecture discussions more concrete: instead of arguing that one prompt, model, or agent pattern “feels better”, we can point to the behaviors that changed and the cases that still fail.

## Update log

- **21 December 2026:** Added a review-coverage exercise that keeps unchecked answers out of both the pass and fail counts. Checked against local Python fixtures; no model or traffic data used.

## Further reading

- [OpenAI — Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
- [OpenAI — A practical guide to building AI agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/)
- [OpenAI Academy — Builder Bootcamp: Evals](https://academy.openai.com/public/clubs/builders-etkn1/events/builder-bootcamp-evals-rzpwt996jy)

Related: [Agent Architecture](/labs/ai-ready/agent-architecture/) · [Sample Eval Dataset](/labs/ai-ready/data/eval-sample.jsonl) · [Data and RAG](/labs/ai-ready/data-rag/) · [Production Readiness Lab](/labs/ai-ready/labs/production-readiness/)
