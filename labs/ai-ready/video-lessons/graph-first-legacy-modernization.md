---
layout: course-lesson
title: "AI Can Translate Code. Can It Preserve the Whole Business Process?"
description: "Practical AI Engineer lesson about legacy modernization, graph lineage, parity testing, applied to synthetic SAP decisions and reproducible evaluation."
permalink: /labs/ai-ready/video-lessons/graph-first-legacy-modernization/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review business parity and dependency evidence beyond code symbols; vendor scale and duration remain reported claims. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "legacy modernization business parity testing and dependency graphs"
last_modified_at: 2026-12-21
hide_global_cta: true
tags: [ai, video-learning, architecture, sap, evaluation]
career_impact: mapped
career_skills: [integration-ownership, integration-recovery, ai-data-governance]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--graph-first-legacy-modernization.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "The Agent Was Fine. The Platform Failed."
    url: "/labs/ai-ready/video-lessons/agent-platform-beyond-model-harness/"
  - type: "same_domain"
    title: "How Do You Evaluate an AI Answer with No Single Right Answer?"
    url: "/labs/ai-ready/video-lessons/evaluating-answers-with-no-ground-truth/"
  - type: "same_domain"
    title: "One Changed Cell, One Defensible Decision"
    url: "/labs/ai-ready/video-lessons/evidence-for-every-data-cell/"
# ai-discovery-managed:end
---
# AI Can Translate Code. Can It Preserve the Whole Business Process?

**Principle: preserve the business result, not every detail of the old implementation.** Before you replace a system, name what the people who depend on it must still be able to do. Then check that result where they actually use it.

## The invoice that matched until finance opened it

A team is moving one part of billing from an old system to a new service. Both paths take the same order and calculate an invoice for one hundred and twenty euros. The comparison report shows the same total. Would you let the new route handle the next invoice?

I would ask to see what finance receives. In our case, the old service sends the customer reference as a string of four characters: zero, zero, four, two. The new code treats it as a number, so it sends four, two. A spreadsheet may display both as the same number. To the receiving system they identify different records, or the shorter one may not identify a record at all. Finance cannot match the invoice to its customer even though the calculation was correct.

Start your map at that failed task. The billing service calculates the amount and prepares a message. A connector delivers it to the finance application, which reads the customer reference and records the posting. A posting is the accounting record created by that operation. The last question is not “did billing send the message?” but “can finance find the right posting under the right customer?” It helps to choose one invoice reference that can be followed from intake to the consumer. Then the team can see where the record stopped or changed meaning.

You do not need a graph database to draw four boxes. Start on paper. Label each connection with the field or event that crosses it and the evidence you have seen. A sample payload supports a claim about what was sent; the stored finance record supports a claim about what arrived and was used. An AI assistant can look through allowed code and suggest more consumers to check. I would treat that as a list of questions, not proof that those paths run. If it finds a reference in a year-end report, ask the owner or inspect a relevant trace before declaring the dependency obsolete or covered.

## Decide what should change on purpose

Now introduce a second observation from the same billing route. On a retry, the legacy service can post the invoice twice when finance saves the record but the reply never reaches billing. If the customer reference needs to stay as it was, should we also preserve the double posting? No, provided the process owner has agreed that one approved invoice must create just one posting. We want to retain the business meaning of the reference and correct the effect of a retry. “Match the old system” is too vague to tell us which of those to do.

I'd write the expected outcomes before asking an AI tool to translate code or generate regression tests. For this example, finance should find one posting for the approved invoice, assigned to customer zero, zero, four, two, with the agreed amount and currency. If the old system produces two postings, that is evidence of an old fault, not permission to repeat it. If the new system produces the right amount under the wrong customer, that is a new error and should hold the change. If all you have is a message and no access to the finance record, the posting count is unknown. It is also a hold, but the next step is to get evidence, not to fix a duplicate nobody has observed.

This is what **business parity** means here. You agree on the result that must still be true and name any correction you intend to make. The old and new systems are both compared with that agreement. Neither gets to decide the answer just because it ran first.

## Replace one route before replacing the whole process

Start with a small trial where somebody can inspect the final record. Before any real switch, compare both versions on the same set of approved examples without letting both post. Keep the candidate in a separate test environment or capture what it proposes to send, without a connection that can make the real accounting entry. A trace can show which services took part. A contract test can check whether the sender and receiver agree on a field or response. Neither can replace checking the final accounting record when you are ready for a controlled pilot.

Decide what will stop the pilot before it begins. A missing leading zero or an unknown posting outcome might be enough to pause this route and ask finance to reconcile the affected invoices. Be precise about what “switch back” means. It moves new work to the old path; it does not undo a record already posted by the new path. Before any replay, check which invoices had a real effect, which are waiting, and which need a fresh decision. If you cannot tell, do not replay the whole batch and hope the totals balance.

I would begin the first meeting with three questions: **What must stay? What changes on purpose? Where do we check the result?** When the team can point to the same customer and posting in finance, it has something worth testing. Until then, a matching total is a clue, not an acceptance decision.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. The total is right, the new customer reference is shorter, and nobody can find the finance posting after a retry. Explain which outcome is a confirmed mismatch, which is unknown, and what you would verify before replaying.

<details>
<summary>What to listen for in your answer</summary>
<p>Keep the exact reference if the interface defines it as part of customer identity. Missing posting evidence does not prove that no posting occurred. Use the invoice reference to check the receiving record before replay, and compare both paths against the approved one-posting requirement.</p>
</details>

**Parity problem.** Translated code can return the same value and still emit the wrong event, assign it to the wrong order, or post twice. Compare business effects across the old and new paths before retiring the old one.

In [How We Mapped a 35-Million-Line Mainframe in 4 Days](https://aietalks.com/talks/how-we-mapped-a-35-million-line-mainframe-in-4-days), Stephen Chin (Neo4j) and Neeraj Deshmukh (Blitzy) describe mapping a legacy estate as a graph. The reported speed and scale come from the presenters. The transferable idea is to find dependencies and test observable outcomes as you go.

## Translation is not modernization

A function can return the same value for one input while the new system breaks the business process.

| Layer | What must remain equivalent | Typical missed dependency |
| --- | --- | --- |
| Calculation | Formula, decimals, rounding, currency | Changed precision or rounding behavior |
| Data | Layout, types, field meaning, identity | Numeric string treated as a number |
| Flow | Batch sequence, triggers, idempotency | Different processing order |
| Side effects | Database updates, events, status flags | Missing update to a second table |
| Interfaces | Output structure and error contracts | Downstream system rejects a changed payload |
| Operations | Scheduling, restart, recovery | A retry doubles a posting |

The speakers advocate extracting semantic relations from source code and metadata and using a knowledge graph to give agents **small, relevant slices** of the complete estate. The graph is not proof that all relationships were discovered. It is a tool for making missing dependencies inspectable.

## Apply the method to an SAP migration

**SAP practice case:** A legacy ERP feeds a new S/4HANA order-to-cash process. A migration team wants to move only customer and sales order data.

A dependency walk may discover other business objects that change the result: sales-area data, partner functions, route inputs, open deliveries, pricing records, billing references, credit dependencies and FI handoffs. The relevant objects are **landscape and scenario dependent**; do not assume each exists in every deployment.

Instead of asking an agent to "map everything", start from one concrete question:

> What must be true before a migrated sales order can be processed and billed correctly?

Model relationships with four required properties: source reference, relation type, owning system, and observation/effective date. Every inferred edge stays marked **unverified** until supported by configuration, data or a test.

## Parity testing: compare the business effects

<figure>
  <img src="/assets/img/learning/ai-engineering/graph-first-legacy-modernization.svg" width="400" height="160" loading="lazy" decoding="async" alt="Legacy and new results feed one offline comparison against the agreed outcomes.">
  <figcaption>Replay the same cases on both paths without posting twice. Compare the results against the agreed rule and keep the receiving finance record as separate evidence.</figcaption>
</figure>


For each practice case, run both implementations or an approved reference model and compare:

1. Input normalization, customer/material identity and effective dates.
2. Output values and field-level differences.
3. Generated document relationships or events.
4. Persisted status changes.
5. Error behavior and recovery path.
6. Numeric precision, currency and rounding.

"Compiled successfully" is weaker than "same business result." Even value equality in one test is weaker than equivalence across process variants.

## A useful graph contract

~~~yaml
change: legacy-billing-rule-modernization
nodes:
  - {id: input, kind: source_record}
  - {id: calculate, kind: business_rule}
  - {id: post, kind: accounting_effect}
edges:
  - {from: input, to: calculate, type: consumes, status: observed}
  - {from: calculate, to: post, type: produces, status: unverified}
checks:
  - output_value_parity
  - rounding_parity
  - side_effect_parity
~~~

This is a teaching sketch, not SAP configuration or a Neo4j import format.

## 60-minute practical exercise

Take a **practice** legacy rule with three upstream inputs and two downstream outputs. Draw the smallest graph that proves its impact. Then deliberately change precision or the execution order and add a regression test that catches the difference.

If you need a visual, [Visual Workbench](https://github.com/dkharlanau/visual-workbench) can be the projection layer. For relationship semantics and transformation dependencies, inspect the existing [Data Relationship Map](https://github.com/dkharlanau/data-relationship-map) and [Transformation Graph](https://github.com/dkharlanau/transformation-graph) first.

Use the leading-zero example as the first regression: keep the amount unchanged and let only the customer identifier lose its zero. The comparison must flag the changed identifier and its affected consumer, even though the total still matches.

### Try it: preserve the reference, fix the duplicate

Download the [Python comparator](/assets/examples/billing-parity/parity_check.py) and [three practice cases](/assets/examples/billing-parity/cases.json) into the same folder. Run `python3 parity_check.py`. No network, ERP, or model is needed. The expected values were set separately from both recorded outputs using the stated teaching rule: one approved invoice has one posting, and the customer reference is a string.

Before running it, decide which mismatch should hold the candidate. The normal case should match; the lost leading zeros should produce `HOLD` and exit code 1; the approved duplicate fix should match even though the legacy record does not. Now repair only the candidate reference to `0042` in the second case and rerun. The three candidate rows should match and the command should exit 0. This checks a comparison against prepared records, not production billing or delivery to a finance system.

For a real switch, start with a [small dependency map](https://mermaid.js.org/syntax/flowchart.html) and compare it with an observed [service trace](https://opentelemetry.io/docs/concepts/signals/traces/). Use [consumer contract verification](https://docs.pact.io/implementation_guides/python/docs/provider) if teams deploy the interface separately. Keep the downstream reconciliation check: an interface contract is evidence about specified interactions, not proof that finance can use the posting.

### Keep the rounding rule, not just the formula

**Principle:** In a migration, the point where you round a value is part of the rule. Carry it over explicitly, or agree to change it.

The problem can be as small as one cent. Imagine a billing service that records a handling fee of thirty-three and a half cents for each of three lines. The finance team’s rule for this exercise is to round each line to two decimal places, then add the recorded lines. Each line becomes thirty-four cents, and the total is one euro and two cents.

Now let a coding assistant translate the calculation. The replacement code uses exact decimals, but rounds only after adding the raw fees. The three fees sum to one euro and half a cent before rounding. The new total is one euro and one cent. Both versions use the same formula and neither has a floating-point error. They disagree about when the rounded value becomes the value that the receiving process uses.

Would I make the old code the answer key? No. I would write the expected result from the agreed rule before running either implementation. If the team actually wants document-level rounding, that can be a legitimate rule too. It needs an explicit decision and a check of which totals the downstream process receives. Ask the model to help find the calculation and propose test cases. Let deterministic code check the values against the approved examples.

#### After listening: test the point where you round

Save this as `rounding_parity.py` and run `python3 rounding_parity.py`. For this exercise only, the policy is to round ties away from zero at two decimal places. The checks include an exact-cent control and a credit with the opposite sign. The expected totals are written by hand, not taken from the code under test.

~~~python
from decimal import Decimal, ROUND_HALF_UP

def cents(value):
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def round_each(lines):
    return sum((cents(Decimal(value)) for value in lines), Decimal("0"))

def round_total(lines):
    return cents(sum((Decimal(value) for value in lines), Decimal("0")))

fees = ("0.335", "0.335", "0.335")
credit = ("-0.335", "-0.335", "-0.335")
control = ("0.33", "0.34", "0.35")

assert round_each(fees) == Decimal("1.02")
assert round_total(fees) == Decimal("1.01")
assert round_each(control) == round_total(control) == Decimal("1.02")
assert round_each(credit) == Decimal("-1.02")
assert round_total(credit) == Decimal("-1.01")
assert round_each(("0.325",)) == Decimal("0.33")
print("Six rounding checks passed")
~~~

Change `round_each` so that it uses `round_total` instead. The whole-cent control still passes, but the boundary cases expose the change. Restore line rounding and try rounding ties to even: which single-line check now fails? See the [Python decimal reference](https://docs.python.org/3/library/decimal.html#rounding-modes) for the explicit rounding modes. This verifies a stated practice policy, not any company's billing rule or SAP configuration.

### Rehearse the missing observation

After you repair the candidate reference, make a copy of the exercise JSON. In the third case, remove `posting_count` from the **candidate observation only**. Do not change the expected count, which stays at one. Run `python3 parity_check.py your-copy.json`. The comparator should hold and flag `posting_count`. Now enter two as the observed count and run it again. It should still hold. Inspect the observation to decide why:

- **Missing:** the exercise does not have the finance record. Find it by the invoice reference and record the evidence before replaying.
- **Two:** the exercise has a conflicting count. Investigate the observed duplicate and agree on remediation with the owner.
- **One from the right receiving record:** this particular check is satisfied. It does not prove other routes or cases passed.

For the team building the migration, use two separate review fields: **observed result** and **source of observation**. An absent count and a count of zero are different facts. This practice compares saved records; it does not produce or cancel a real posting.

**Architect question:** What would convince you that an AI-generated modernization plan covers a business process rather than just code symbols?

Related: [SAP Enterprise](/labs/enterprise-context/) · [Graph Engineering](/labs/ai-ready/video-lessons/graph-engineering-execution-context/) · [Source transcript](https://ainotes.us/summary/how-we-mapped-a-35-million-line-mainframe-in-4-days-stephen-chin-neo4j-neeraj).

**Remember:** Match the process outcome, not just the function output.

**Source boundary:** Mapping scale, duration and vendor workflow are reported by the presenters. The SAP migration case is a practice example, not a certification of process parity.

*Agent-reviewed educational interpretation; SAP cases are for practice. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a rounding parity exercise with line, document, credit and exact-cent cases.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rebuilt the spoken modernization case and added a rehearsal that separates missing evidence from a confirmed duplicate posting.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with an invoice that cannot reconcile, an explicitly approved duplicate correction, and a testable switch between billing routes. Added a downloadable practice comparator.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a leading-zero invoice example to show why matching totals is not enough.</span></li>
</ul>
