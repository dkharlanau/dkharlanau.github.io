---
layout: solution-study
breadcrumb_label: Settlement across two processors
study_sections:
- id: problem
  label: Matching and cutoff
- id: architecture
  label: Systems and ownership
- id: walkthrough
  label: Trace payout P18
  exercise: true
- id: pilot-test
  label: Failure tests
- id: study-title
  label: Practice questions
title: Reconciling payouts across payment processors and a bank
description: Trace payments, fees and late refunds from two processors to bank deposits. Design reconciliation,
  an exception queue and checks for repeated imports.
permalink: /labs/solution-architecture-bytes/processor-settlement/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-21'
last_reviewed: '2026-12-21'
review_method: Agent review of public sources and the proposed design. The scenario and pilot size are illustrative.
  The payout status exercise was checked locally against prepared records. No live payment, bank, or accounting system was used.
search_intent: Reconciling payouts across payment processors and a bank architecture, alternatives, failure
  tests and pilot size
career_impact: mapped
career_skills:
- integration-ownership
- integration-observability
tags:
- enterprise-architecture
- solution-design
- distributed-systems
- workflow
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: '2024-02-16'
  organisation: Stripe Engineering
  kind: Engineering account
  finding: Stripe describes a ledger and cross-system checks for the quality and completeness of money movement
    data.
  question: How would a merchant account for two processors and a deposit the bank has yet to confirm?
source_links:
- title: Stripe Engineering · Ledger and payment data quality
  url: https://stripe.dev/blog/ledger-stripe-system-for-tracking-and-validating-money-movement
- title: Stripe · Payout reconciliation
  url: https://docs.stripe.com/reports/payout-reconciliation
- title: PostgreSQL · Unique constraints
  url: https://www.postgresql.org/docs/current/ddl-constraints.html#DDL-CONSTRAINTS-UNIQUE-CONSTRAINTS
related:
- /labs/solution-architecture-bytes/integration-cutover/
- /labs/solution-architecture-bytes/order-process-mining/
# ai-discovery-managed:start
primary_topic: "solution-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--processor-settlement.json"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Migrating an order integration with one live writer"
    url: "/labs/solution-architecture-bytes/integration-cutover/"
  - type: "related_topic"
    title: "Finding stalled orders with process mining and SQL"
    url: "/labs/solution-architecture-bytes/order-process-mining/"
# ai-discovery-managed:end
---
# Reconciling payouts across payment processors and a bank

{% include labs/solution-byline.html %}

The settlement file says £1,248.30. The bank statement agrees. A refund for £60 reached the processor after cutoff. Can Finance explain where the refund belongs before closing the batch?
{: .journal-lead}

[Stripe Engineering’s ledger account]({{ page.source_links[0].url }}) describes how Stripe represents money movement and checks data completeness. The merchant example here starts with two processors, one legal entity and one settlement currency. I want an analyst to trace a difference back to source rows and see when business timing explains it.

## Agree which record answers which question
{: #problem}

The processor owns which entries belong to a payout. The bank owns whether it received the cash. The merchant’s finance team owns the ledger decision. Match at two levels: transactions to the processor payout, then payout to the bank entry. A matching total is weak evidence when two opposite discrepancies could cancel each other.

Define cutoff by source timezone and save both the business date and the raw timestamp. Store amounts with their currency and use exact decimal arithmetic. The first choice is stable processor IDs and bank references. For the pilot, send missing or ambiguous references to review, even when an amount and date look plausible. [Stripe payout reconciliation]({{ page.source_links[1].url }}) exposes itemized rows for supported payout reporting flows.

## The bank and providers are independent sources
{: #architecture}

Persist the raw report with its content digest and receipt time, then stage normalised records tied to file and row identities. Each import interface has its own completeness checks. Test with a second provider whose adjustments use different naming and signs. Agree how to identify a corrected file before enabling automated imports.

{% include labs/solution-architecture.html %}

Use a unique constraint on the source and stable row identity where the feed supplies one, and preserve upstream corrections as versions. [PostgreSQL documents unique constraints]({{ page.source_links[2].url }}) for enforcing such keys. A deduplication key alone cannot tell an analyst whether a source file is incomplete. Check manifests, statement sequence or agreed completeness evidence separately.

## Replay the refund at the boundary
{: #walkthrough}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">A clean total and a valid late adjustment</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Processor</strong><span>P18 closes</span><small>Match the provider’s entries to their payout using the provider’s cutoff.</small></li>
    <li><strong>Bank</strong><span>P18 deposit arrives</span><small>Find the bank posting by reference. Keep the two dates visible.</small></li>
    <li><strong>Refund</strong><span>Accepted after cutoff</span><small>Keep the £60 open until the provider includes it in a later payout.</small></li>
    <li><strong>Reload</strong><span>Same report is imported</span><small>Retain one material row per identity and show any provider-issued correction for review.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

## Test the difference that disappears in a total
{: #pilot-test}

Remove a £25 fee and one equal offset from a synthetic file. The total still agrees. The review should surface the missing rows through a replay comparison or completeness check. Interrupt a nightly import and load the same file again. Analysts should see a complete, repeatable run or an incomplete status with a recovery owner.

Remove the bank statement for one day. The processor payout remains awaiting bank evidence. Compare a manual reconciliation with the proposed queue using the same set of exceptions. Measure unexplained exposure by currency, close effort and the number of proposed matches that Finance rejects. Keep source and reviewer permissions scoped to the entity.

## A payout marked paid is not a bank receipt
{: #a-payout-marked-paid-is-not-a-bank-receipt}

**Principle: let each source prove only what it owns.** Suppose the processor reports P18 as paid on Friday. Finance has the processor’s report, but the bank statement has no deposit for P18. I would leave the payout open. The processor’s status is useful for following up; it cannot fill in a bank posting that we have not seen.

The distinction matters because the status can change. In [Stripe’s event definitions](https://docs.stripe.com/api/events/types#event_types-payout.paid), `payout.paid` means the funds are expected to be available. A failure can still be reported later. Another processor may use different names or guarantees. Read its contract before mapping a status into the same workflow.

Now change one detail. On Monday the bank statement has a credit with the agreed reference, amount and currency. That is evidence of a bank posting. If the processor later reports failure for the same payout, the two sources disagree. I would reopen the case for review, keep both observations and ask Finance to verify whether the bank subsequently returned the money. Do not delete a bank row because the processor status changed, and do not treat an unrelated credit for the same amount as proof of receipt.

**After listening: classify the evidence.** This Python exercise uses prepared records. Start with one payout and a complete bank statement for the period under review. The normalized provider status is either paid or failed. The inputs contain active bank credits only; a reversal needs a separate event and reconciliation policy. No accounting entry is generated.

~~~python
def state(payout, credits):
    reference, amount, currency, provider = payout
    same_ref = [c for c in credits if c[0] == reference]
    if len(same_ref) > 1 or (same_ref and same_ref[0][1:] != (amount, currency)):
        return "review_bank_match"
    if provider == "failed":
        return "review_conflict" if same_ref else "processor_failed"
    return "bank_confirmed" if same_ref else "await_bank"

paid = ("P18", 124830, "GBP", "paid")
failed = (*paid[:3], "failed")
credit = paid[:3]

assert state(paid, []) == "await_bank"
assert state(paid, [("P99", 124830, "GBP")]) == "await_bank"
assert state(paid, [credit]) == "bank_confirmed"
assert state(paid, [("P18", 124830, "EUR")]) == "review_bank_match"
assert state(paid, [("P18", 124829, "GBP")]) == "review_bank_match"
assert state(paid, [credit, credit]) == "review_bank_match"
assert state(failed, []) == "processor_failed"
assert state(failed, [credit]) == "review_conflict"
print("Eight evidence checks passed.")
~~~

The amounts are in minor units: 124,830 pence is £1,248.30. In the fourth case the number and reference match but the currency does not. In the last case the statement row is still present, so neither “nothing arrived” nor “all clear” is supported. For a failure rehearsal, change the last line of `state` to always return `bank_confirmed`. The empty-statement check should fail. In a real integration, keep statement completeness and duplicate-import handling upstream of this decision. An unavailable statement is not an empty one.

**Remember:** the processor reports its payout; the bank reports its posting; Finance resolves the difference.

## Update log

- **21 December 2026:** Added a receipt-versus-status exercise with a later failure, ambiguous matches and conflicting evidence.
