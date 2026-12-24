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
last_modified_at: '2026-12-24'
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

Reconciliation needs to prove both the amount and the set of business movements behind it. A matching total can still hide missing transactions. This principle changes how we design a financial interface, how we store the evidence and when we let an automated match proceed.
{: .journal-lead}

Imagine a merchant that accepts payments through two processors. Both send money to the merchant's bank account. Finance receives a report that says a payout amounts to one thousand two hundred and forty-eight pounds and thirty pence. The bank statement has a matching credit. Just before the day closes, someone asks what happened to a refund of sixty pounds. If the refund belongs to the next settlement, the current payout may be perfectly correct. If it belongs to the current one, there is an unresolved difference. The matching deposit alone will not tell us which explanation is right.

[Stripe Engineering's account of its ledger]({{ page.source_links[0].url }}) is a useful reference because it describes why independent systems need consistent representations of money movement and checks for data quality. Our design is considerably smaller than Stripe's own platform: one merchant, one legal entity and one settlement currency. The goal is to give Finance a defensible explanation for a payout using the information that each participant actually controls.

## Agree which record answers which question
{: #problem}

Think of a payout as an envelope containing many financial movements. The processor provides a list of what went into the envelope. The bank confirms whether it received the envelope's money. And the finance system records the accounting treatment. These are related questions, but they need different evidence.

For the payout called P18, imagine the processor's report contains sales of thirteen hundred pounds, a refund of twenty-five pounds and total fees of twenty-six pounds and seventy pence. That gives the expected net amount of twelve hundred and forty-eight pounds and thirty pence. Now add two legitimate movements to that example: a positive adjustment of twenty-five pounds and a separate fee for the same amount. The net total is still unchanged. If an import loses both new rows, a check of the final balance passes. Count the expected rows and compare their stable references as well as the amount. Where the provider supplies no independent membership or completeness evidence, be explicit about what cannot be verified.

Start with two levels of matching. At the first level, compare the individual payment, refund, fee and adjustment records with the processor's own payout membership. At the second, match that payout to the incoming bank credit. The processor's identifier is important here, but identifiers may be unique only within a processor account. A merchant entity and a provider account belong in the scope when we identify a payout. For the bank match, use the agreed bank reference and account, and verify the amount and currency. If a payment reference is missing or several rows could match it, send the case to Finance for review rather than guessing. Our first pilot assumes one identified payout maps to one bank credit. A bank might instead combine several payouts in one credit, or charge a separate fee. A wider design needs a documented grouping rule and a traceable allocation, not a nearest-amount search that silently chooses a plausible result.

We must also agree on time. A card payment, a processor balance movement, a payout and a bank posting may all have different dates. Friday evening in one timezone may already be Saturday in another. Save the original timestamp with its timezone, the report's business date and the time when we received the evidence. These values answer different questions. The date on a bank statement should not be silently reused as the processor's cutoff.

For available automatic-payout reporting flows, [Stripe's payout reconciliation report]({{ page.source_links[1].url }}) groups the balance movements associated with a payout and offers an itemized export. Other payout types and providers need different methods. For instant or manual payouts, check what the reporting contract actually supports before assuming that the same membership information exists. The design should adapt to that difference instead of forcing a convenient common status onto every source.

## The bank and providers are independent sources
{: #architecture}

I would divide the implementation into three responsibilities. First comes ingestion, which receives the processor reports and the bank statements. Next comes normalization, which converts each provider's format into a small shared model. Finally comes the reconciliation service, which compares the normalized evidence and records its proposed result. A human reviewer decides what to do with uncertain or conflicting cases. The interface can calculate what it expects to receive, what the statement actually contains and which part is unexplained. That is reconciliation. Posting to the merchant's ledger is a separate workflow with its own finance control and approved entries. None of these calculations needs a language model.

The first part of ingestion is to keep the original report. Store the file identity, a digest of its contents, the provider's reporting period and the receipt timestamp. Give each normalized row a reference back to the source report and the provider's native transaction identity, where one is available. A finance analyst should be able to open a disputed match and find the originating records rather than having to trust a number on a dashboard.

The second processor may use different names and signs for its adjustments. One might report a refund as a negative number; the other might provide a positive amount with an operation type that means money was deducted. Define the rule for normalizing each format before comparing anything. An amount also needs a currency. For our single-currency case, storing integer minor units, such as pence, makes simple addition exact. In a wider system, use the correct number of minor units for each currency or an appropriate exact decimal type. Do not add pounds and euros together to make one convenient reconciliation number.

{% include labs/solution-architecture.html %}

Now suppose the nightly import is interrupted. Half of the report has reached the database. The scheduler starts the job again. A unique constraint over a stable source-scoped row identity can prevent the same financial row from appearing twice. [PostgreSQL documents how such constraints work]({{ page.source_links[2].url }}), including combined column keys. Do not rely on a nullable identifier to behave like a complete key: missing identities require separate handling rather than invented values that collide.

But the key cannot tell us whether the remaining rows arrived. For that, the ingestion service needs its own completeness evidence: a manifest, a sequence of statements, an agreed reporting interval or another documented source contract. Keep the run status incomplete until that evidence is present. A partially imported statement is not the same thing as an empty statement. If the processor corrects a previously issued report, retain the correction and the prior observation. Derive the current accepted view according to the correction rules; a file digest alone does not tell us whether a changed file is legitimate.

An AI assistant could be useful for explaining why a case was routed to review, translating a provider's description or helping an analyst locate the relevant documentation. I would not let it invent a match, recalculate the financial totals or post an accounting adjustment. It can read the evidence allowed for the entity and offer a reasoned explanation; the deterministic checks and Finance remain responsible for the result.

## Replay the refund at the boundary
{: #walkthrough}

Return to P18 and the sixty-pound refund. Suppose the processor closes P18 at its agreed cutoff. The refund is accepted after that boundary. The bank credit that arrives for P18 is the amount we expected from the earlier membership. Finance does not need to force the late refund into the earlier payout to make an operational report appear current. Instead, keep the adjustment visible as an open item awaiting its eventual payout assignment or other documented outcome.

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

What should the exception queue show? Not simply a red icon. It should state which evidence is available, which is missing, whose decision is needed and whether the original proposal was later corrected. A sixty-pound refund with a documented timing explanation is different from a sixty-pound difference whose origin cannot be traced. Give those cases different states and keep their history. The queue then helps Finance prioritize actual unresolved exposure. For example, a validated sixty-pound refund pending the next scheduled payout is not the same case as an unexplained sixty-pound difference after the expected settlement period. Keep the source references and time of the last check, the expected next observation, and an owner for items that become overdue. That turns a dashboard into a worklist rather than another screen for someone to monitor.

## Test the difference that disappears in a total
{: #pilot-test}

For the initial trial, I would choose one completed reporting period and collect the same source records for manual and automatic review. Ask Finance to identify the correct expected results for a sample of clean matches, delayed adjustments, missing reports and wrong-currency entries before either solution sees the final answers.

The most revealing exercise is to remove two equal and opposite entries from a prepared input. The total remains correct, but the row membership is incomplete. Next, interrupt the import and reload the same file. No additional financial rows should appear. Remove the bank statement for a day and confirm that a processor report does not become a verified cash receipt. Finally, provide two plausible bank credits for one reference and verify that the proposed workflow does not choose one automatically.

Evaluate the number of unresolved cases by currency, the time analysts spend resolving them and the frequency with which Finance rejects a proposed match. Avoid a single improvement percentage that hides incorrect confirmations. A small group of high-value mistakes may matter more than hundreds of correctly matched routine entries. The architectural choice is between holding some valid receipts for review and automatically confirming a receipt that belongs to someone else. For a high-value or ambiguous credit I would accept the extra review; for predictable results with a strong reference and complete evidence, automate the proposed match to preserve analyst capacity. If a simpler accounting-system import and a clear exception report already meets these acceptance criteria, it may be a better first step than a new reconciliation platform.

## A payout marked paid is not a bank receipt
{: #a-payout-marked-paid-is-not-a-bank-receipt}

There is one other detail I would challenge in the design review. The processor reports P18 as paid on Friday, but the bank statement still has no corresponding deposit. The two observations are not necessarily contradictory. A transfer can be in progress. In [Stripe's event definitions](https://docs.stripe.com/api/events/types#event_types-payout.paid), the paid event indicates that funds are expected to be available, and a later failure is possible. Another provider's contract could differ.

On Monday, imagine the bank statement includes the agreed reference, amount and currency. That is independent evidence of a posting. If the processor then reports a failure, we have a conflict requiring review. We should not remove the bank observation or assume that the failure is harmless. Finance can investigate whether there is a subsequent reversal or return. The reconciliation must preserve both pieces of evidence and distinguish a new event from an edit to an older status.

The mental model I use is the envelope, the receipt and the decision. The processor describes what was transferred, the bank records what arrived, and Finance decides how the evidence belongs in the accounts. Keep these responsibilities separate, and even a delayed refund or a failed transfer becomes a question that somebody can investigate rather than a number that the system tries to hide.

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

**Additional practice: compare membership before totals.**Calculate the payout using the three P18 amounts, then add a positive adjustment and an equal fee of twenty-five pounds. Remove both new rows. Design the reconciliation result for each of these inputs: all five rows available; only three rows available; the report is missing; two matching bank credits appear. The target answers are verified membership, membership mismatch, incomplete evidence, and review respectively. Matching amounts alone do not resolve the last three cases. A local demonstration exercised these prepared inputs with integer minor units; nine local checks passed. It did not read a real bank statement or create a posting.

## Update log

- **21 December 2026:** Added a receipt-versus-status exercise with a later failure, ambiguous matches and conflicting evidence.
- **24 December 2026:** Expanded the spoken case study with transaction membership, report completeness, scoped matching and exception ownership; added prepared reconciliation practice.
