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
last_modified_at: 2026-12-29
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

When we modernize a service, we need to preserve the agreed business outcome, not just the result of a calculation. If an AI coding assistant translates an old billing program into a new language and the invoice total remains the same, that seems like a good beginning.

But before calling the migration successful, I want to see how the next system uses that invoice. Sometimes the most important change is outside the code we intended to replace.

## The invoice that matched until finance opened it

Let's take an invoice for one hundred and twenty euros. The old billing service calculates that amount and sends the invoice to finance. The new implementation produces the same amount.

The migration team has a comparison report showing a match. The finance team, however, cannot find that invoice under the expected customer.

There is a very small difference in the message. The old customer reference was four characters long: zero, zero, four, two. The new program converted the reference into a number and sent forty-two. Mathematically those two representations are equivalent. As identifiers, they may mean different things. The receiving system might not recognize the shorter value as the same customer.

This is a familiar type of migration risk. The developer has preserved an arithmetic result, but a business dependency has changed. I would start the investigation not with a more detailed comparison of the calculation, but with the sequence of business operations.

The billing service creates the invoice. An integration connector delivers the message. The finance application reads the customer reference and creates an accounting entry, also called a posting. That posting should belong to the intended customer, with the agreed amount and currency.

What does our new service have to preserve? Ultimately, the business needs that accounting entry. Having sent a valid-looking invoice message is not the same result.

This is why I find dependency maps useful when working with legacy modernization. Draw the source process and the downstream consumers. Follow the invoice reference between them, so we know which input and output describe the same business event. Identify the kind of data each consumer uses.

An AI coding assistant may help discover parts of this map. It can search permitted source code for places where the customer reference is read or transformed. It might find that another report groups open amounts by customer number. That is a useful lead to investigate. But the presence of a reference in a source file doesn't prove that a report is used in the current process. We need the relevant configuration, system traces or the knowledge of the people who own that process.

## Decide what should change on purpose

Now let's define what we need from the customer reference. It is an identifier, which means we are trying to refer to a particular business object, not perform a calculation. For the receiving interface in this example, the field is represented as four characters and the leading zeros have meaning.

We can agree on a field contract between billing and finance. It describes what information the sender provides, its form and how the receiver interprets it. A contract test can compare the candidate message with that agreement.

If we build our comparison by turning every apparent number into a numeric type, we may make the two references look equal again. The test would erase the problem it is supposed to detect. I'd rather check the actual representation that reaches finance, then verify the customer identity in the receiving system.

There's another interesting question about this migration. Suppose we discover that the old billing service has a problem with retries. Finance can save a posting and fail to return a reply. The billing service sometimes submits the same invoice again, and a second accounting entry appears.

Should we make the new service reproduce that behavior because we promised to maintain compatibility?

I would discuss the expected outcome with finance. If the agreed business requirement is one posting for an approved invoice, then duplicate postings are a legacy defect. Preserving the customer identity maintains a required business meaning; preventing a second posting corrects behavior that was already wrong.

A useful migration specification should distinguish those cases. For example, write a short explanation for each behavior: preserve, intentionally change with approval, or investigate because the expected result isn't yet clear. If finance has adopted a new identifier format, that might be an intentional change, but we need an agreed mapping and evidence that the consumers recognize the new format.

What I want to avoid is treating everything in the old system as correct simply because it was there before. Observed old behavior is valuable evidence, especially when documentation is incomplete. It is not automatically the business requirement.

For our example, we can state the expected outcome without referring to either implementation. One approved invoice should produce one posting for the correct customer, amount and currency. If we observe two postings in the old system, it has violated that rule. If the new system produces the right amount under the wrong customer, it has violated another part of it. And if we cannot read the receiving posting at all, its state is unknown.

That gives us something much more useful than a report that says all numerical values match.

## Replace one route before replacing the whole process

Let's think about how I would test the candidate service.

We don't want two systems creating real accounting entries for the same invoice just because we are comparing them. One approach is to run the original production path as before and let the candidate produce a proposed outgoing message in an isolated test environment or equivalent comparison mode. The connection that actually posts the invoice should be disabled for the candidate during that comparison.

We can inspect the two messages: amount, currency, customer reference and the reference that connects the invoice with any later operation. We can run sender and receiver contract tests. If several services participate, traces can help establish which components handled the request.

Those are useful observations, but they don't prove that the production finance system has created the expected accounting record. The controlled trial in which the candidate is authorized to take real work needs to check that consumer outcome as well.

A common modernization pattern is to replace one route or well-defined slice of the old system at a time, while the rest of the process continues to operate. This is sometimes referred to as the Strangler Fig pattern. It can reduce the number of changes the team has to introduce together. But choosing which route handles the next invoice is different from deciding what to do with invoices that have already left the candidate service.

Imagine that a defect is found halfway through a controlled trial and we move new work back to the legacy route. Reversing the routing decision does not reverse the accounting entries already created. We need to reconcile which invoices completed, which are still waiting and which outcomes are unknown. Without that information, sending the unknown ones again could create the duplicate problem we intended to fix.

So the migration plan should include a rule for stopping the trial and a procedure for treating unresolved operations. I would get the business owner and technical owners to agree on those decisions before switching traffic, not while an incident is already happening.

Try the small test cases in this lesson. Keep the amount at one hundred and twenty euros but shorten the customer reference. Next, preserve the reference and change the posting count to two. Then remove the observed finance result so the posting count is unknown.

All three cases tell us something different about the comparison. In two of them we have observed evidence of a wrong outcome. In the third we don't have sufficient evidence to claim either success or failure. The local practice demonstrates the acceptance logic; it doesn't establish a live finance system's behavior.

If somebody asks an agent to translate another legacy program, my first request would be to map one consumer outcome before rewriting the code. Choose an actual record that the downstream team relies on and trace how it reaches them. That may reveal a requirement that never appears in a comparison of the old and new calculation.

## First check that the whole test population is present

There is one more reason why a comparison can look better than it really is. We have discussed a wrong customer reference and a duplicate posting. What happens if the comparison does not receive an invoice at all?

Think of three invoices in our migration trial. The first and the third have matching results. The second is the one with the shortened customer reference. Now the candidate's export might exclude that second invoice because it selects only records which reached a successful status. The comparison receives two rows, both correct. It reports that every result matches.

The comparison may have calculated exactly what we asked it to calculate. The problem is that we asked the wrong question. We tested the invoices that appeared in the file. We did not test whether the file contained all the invoices that should have appeared.

This distinction matters when AI helps write migration tests. An agent might inspect a report, generate a loop over its rows and conclude that all cases passed. If the same agent also decides which cases count, it can accidentally narrow the test to the behavior of the new implementation. No deliberate trick is required. A reasonable filter, perhaps added to avoid incomplete records, may be enough.

Agree on a list of case identities before the replay. For our billing example, the list comes from the cases selected for the trial, not from the successful output of either billing service. The expected values come from the agreed business rules. Then an independent observer collects what the candidate actually produced, including missing or unresolved outcomes. We need a stable reference linking each observation back to the intended invoice.

The comparison has two jobs, in that order. First, check membership. Do we have exactly the cases we planned to examine? A missing result is not a passing result; an unexpected result is not silently ignored. If the same invoice occurs twice in the observation file, we need to know why. It might be a repeated observation rather than a second posting. Don't confuse duplicate evidence rows with duplicate business effects.

Only then should we compare the field values for each identity. Two invoices can have the same amount and still belong to different customers. Sorting both lists by amount or comparing grand totals cannot establish that the correct invoice reached the correct customer. Join them by the agreed identity, not by their position on the screen.

A small mismatch report is more useful here than a percentage. If one case is missing, it names the case. If another has a wrong customer, it names the field. Those are different investigations. For the first, we need to check the export, the delivery path and whether the result is still pending. For the second, we can follow the customer mapping.

This also tells us what to delegate. Let an AI assistant propose interesting boundary cases or help find the path that dropped an invoice. Keep the agreed list of cases and expected values outside its generated results. A release decision should depend on the required evidence, not on the set of evidence which happened to arrive.

Remember the distinction: check who is present before checking who is right.

The test of good modernization is not how closely the new source code resembles the old implementation. It's whether the business meaning is preserved, the intentional changes are explicit, and the result is observable at the point where somebody needs to use it.

In the next lesson we'll measure something beyond correctness: how much a complete, accepted result actually costs to produce.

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

### Check the case list before comparing the values

The earlier download compares only cases present in its input file. Run it on a copy of the original JSON with the failing second case removed: both remaining candidate rows match, so the command exits zero. That result is correct for the rows still present, but it cannot establish coverage of the three originally planned cases.

The next bounded example separates the expected roster from the candidate observations. All three invoices have the same amount but different identities and customers. The approved rule is one posting per invoice. An observation row represents the receiving outcome for one invoice, not an individual posting or an event. Keep the planned roster independent of the candidate export: the program assumes the fixture and its identifiers are trusted, and does not verify the source system or data acquisition.

Save the code as `coverage.py` and run `python3 coverage.py`.

~~~python
"""Local case coverage and business field comparison; no live ERP."""
from collections import Counter
from itertools import permutations
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Observation:
    invoice: str
    customer: str
    amount_minor: int
    posting_count: int

EXPECTED = (
    Observation("INV-1", "0042", 12000, 1),
    Observation("INV-2", "0043", 12000, 1),
    Observation("INV-3", "0044", 12000, 1),
)

def compare(expected, observed):
    """One observation per invoice in this fixture, not an event log."""
    if not expected or len({r.invoice for r in expected}) != len(expected):
        return ("invalid expected roster",)
    count = Counter(r.invoice for r in observed)
    wanted = {r.invoice: r for r in expected}
    problems = []
    for key in sorted(wanted.keys() - count.keys()):
        problems.append(f"missing:{key}")
    for key in sorted(count.keys() - wanted.keys()):
        problems.append(f"unexpected:{key}")
    for key, n in sorted(count.items()):
        if n > 1:
            problems.append(f"duplicate evidence:{key}")
    for row in observed:
        if row.invoice not in wanted or count[row.invoice] != 1:
            continue
        ref = wanted[row.invoice]
        for field in ("customer", "amount_minor", "posting_count"):
            value, target = getattr(row, field), getattr(ref, field)
            if type(value) is not type(target) or value != target:
                problems.append(f"mismatch:{row.invoice}:{field}")
    return tuple(sorted(problems))

def checks():
    a, b, c = EXPECTED
    n = 0
    def check(rows, expected_problems, expected=EXPECTED):
        nonlocal n
        actual = compare(expected, rows)
        assert actual == tuple(sorted(expected_problems)), (rows, actual)
        n += 1
    # An honest reorder must not change the decision.
    for rows in permutations(EXPECTED):
        check(rows, ())
    check((a, c), ("missing:INV-2",))
    check((), ("missing:INV-1", "missing:INV-2", "missing:INV-3"))
    check((a, a, c), ("duplicate evidence:INV-1", "missing:INV-2"))
    check((a, b, c, a), ("duplicate evidence:INV-1",))
    check((a, b, c, replace(c, invoice="INV-4")), ("unexpected:INV-4",))
    check((a, b, replace(c, invoice="INV-4")),
          ("missing:INV-3", "unexpected:INV-4"))
    check(EXPECTED, ("invalid expected roster",), expected=())
    check(EXPECTED, ("invalid expected roster",), expected=(a,a))
    check((a, replace(b, customer="43"), c), ("mismatch:INV-2:customer",))
    check((a, replace(b, posting_count=2), c), ("mismatch:INV-2:posting_count",))
    check((a, replace(b, posting_count=None), c), ("mismatch:INV-2:posting_count",))
    check((a, replace(b, posting_count=True), c), ("mismatch:INV-2:posting_count",))
    check((a, replace(b, amount_minor=12000.0), c), ("mismatch:INV-2:amount_minor",))
    swapped = (replace(a, customer=b.customer),
               replace(b, customer=a.customer), c)
    # Both amounts and grand total still match.
    for rows in permutations(swapped):
        check(rows, ("mismatch:INV-1:customer", "mismatch:INV-2:customer"))
    # Retaining two matching rows must not conceal a missing failure.
    for rows in permutations((a,c)):
        check(rows, ("missing:INV-2",))
    print(f"{n} coverage and field checks passed")

if __name__ == "__main__":
    checks()
~~~

Expected: `27 coverage and field checks passed`. An absent second invoice is reported as missing; repeating the first invoice does not fill that gap. The two exchanged customer values are rejected in every row order, even though the amounts and overall total have not changed. The expected roster cannot be empty or contain a repeated identity. Duplicate evidence rows are a separate defect from a posting count of two. Unknown posting count is not evidence of zero postings or a successful outcome. A real migration needs an independently established source scope and verified receiving-system observations. This code compares prepared, typed in-memory records; it does not read or modify an ERP, run an LLM, validate arbitrary external input or establish real migration completeness.

The Python [set and dictionary reference](https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset) describes membership and set differences. A set alone hides repetitions, which is why the example counts rows before evaluating individual values. For a real comparison, preserve the planned roster, scope and evidence identifiers with the report; do not silently redesign them from the rows that arrived.

**Architect question:** What would convince you that an AI-generated modernization plan covers a business process rather than just code symbols?

Related: [SAP Enterprise](/labs/enterprise-context/) · [Graph Engineering](/labs/ai-ready/video-lessons/graph-engineering-execution-context/) · [Source transcript](https://ainotes.us/summary/how-we-mapped-a-35-million-line-mainframe-in-4-days-stephen-chin-neo4j-neeraj).

**Remember:** Match the process outcome, not just the function output.

**Source boundary:** Mapping scale, duration and vendor workflow are reported by the presenters. The SAP migration case is a practice example, not a certification of process parity.

*Agent-reviewed educational interpretation; SAP cases are for practice. Speaker reports are not independent findings.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-29">2026-12-29</time><span>Added a spoken explanation of missing-case coverage and a local invoice roster comparison. Retained the original parity and rounding exercises; checked 27 fixture outcomes. No ERP or LLM was run.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-21">2026-12-21</time><span>Added a rounding parity exercise with line, document, credit and exact-cent cases.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rebuilt the spoken modernization case and added a rehearsal that separates missing evidence from a confirmed duplicate posting.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with an invoice that cannot reconcile, an explicitly approved duplicate correction, and a testable switch between billing routes. Added a downloadable practice comparator.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time> <span>Added a leading-zero invoice example to show why matching totals is not enough.</span></li>
</ul>
