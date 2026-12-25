---
layout: default
title: "Split by Case, Not by Row"
description: "Keep related AI evaluation examples together and check whether the same underlying case crosses from development into your test set."
permalink: /labs/ai-ready/engineering/split-by-case-not-by-row/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-18
last_modified_at: 2026-12-25
review_method: "Editorial read-aloud, scikit-learn reference, and local split-audit checks on the original fixture and two comparison copies. No model ran."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "prevent related cases crossing AI evaluation development and test splits"
career_impact: mapped
career_skills: [ai-evaluation, ai-agents-mcp]
hide_global_cta: true
tags: [ai, engineering, evaluation, dataset-splits]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--split-by-case-not-by-row.json"
semantic_links:
  - type: "same_domain"
    title: "A Citation Is Not the Whole Answer"
    url: "/labs/ai-ready/engineering/a-citation-is-not-the-whole-answer/"
  - type: "same_domain"
    title: "A Human Edit Is Not Always a Correction"
    url: "/labs/ai-ready/engineering/a-human-edit-is-not-always-a-correction/"
  - type: "same_domain"
    title: "When a Better Score Hides a Worse Decision"
    url: "/labs/ai-ready/engineering/when-a-better-score-hides-a-worse-decision/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
# ai-discovery-managed:end
---
# Split by Case, Not by Row

**An AI evaluation should test something the development process has not already taught the system to solve.** The word "something" is important. It might mean a new incident, a new customer, a new business process or a future operating period. Decide what must be new before you decide how to divide the data.

Imagine a team building an AI assistant to support a business partner migration. A business partner is an organization or person represented in an enterprise system. The assistant receives a description of a failed replication, some approved technical evidence and a question from a support specialist. It should explain the likely next investigation step. It should not change customer data or make a posting.

The team collects a hundred support tickets and prepares an evaluation. Some tickets include short descriptions. Others include a longer handover note, a technical log or a translation written by another colleague. One person prepares questions for a prompt. Another prepares a set of examples for testing. At the end of the week, the assistant answers nearly all their test questions correctly.

There is a problem with that result. The two people may have selected different documents from the same underlying incidents. The prompt could contain an example about a customer with a missing sales area, and the held-back question could be a slightly different description of the same incident. The assistant recognizes the circumstances, perhaps even a distinctive error message. It looks as though it solved a new case, but that was not the question we really tested.

## The business case is the unit of independence

Imagine one folder representing an incident. It contains a ticket, a screenshot, a note from the person investigating it and a resolution. Now imagine copying the contents into four rows in a spreadsheet. The spreadsheet has four rows, but we still have one incident. When we perform a split, I would assign the folder rather than its individual pages.

An evaluation split is a division of examples into sets serving different purposes. Development examples help us make changes. Validation examples help us compare alternative designs. A holdout is a separate set reserved for the eventual assessment of a selected design. In a language-model application we may not be training the model's weights at all. Changing a prompt, selecting a retrieval configuration or writing a new decision rule based on an example is still using that example for development.

Think about the decision a team makes after seeing a failing test. Suppose the assistant misinterprets an organizational scope. A developer adds a very specific explanation to the prompt, then runs the test again. That test is useful for verifying the fix. It is no longer independent evidence that the team can solve the same problem in a case it has not already examined. We must keep it as a regression case and reserve different incidents for that final question.

Now suppose that our goal is to automate support for more countries. Keeping a ticket and its handover note together is a start, but it may not be enough. If all of the customers from a newly planned pilot country appear in development, can our result show that the solution generalizes to a country it has never encountered? Not quite. We may instead want to hold out the relevant countries, or choose another business grouping appropriate to the actual transfer we intend to evaluate.

This is not a rule that says we should always split by the largest possible group. If the real goal is to help the same support team handle new incidents from its current customers, repeated customers may be part of the intended use. We still need independent incidents and appropriate access to customer information. A country-level evaluation asks a different question and can have a very different level of difficulty. I would report both separately if both matter commercially.

## A relationship can extend across several records

A simple grouping column is often a good starting point. For example, every note generated from incident number one receives the same incident identifier. But real datasets are not always that tidy. An engineer may start a second ticket after the first one has been closed. A translation may be linked to the second ticket, even though the original screenshot came from the first. A training question may combine information from both.

Let us say there are three incidents named A, B and C. We know that A and B concern the same underlying failure. We also discover that a note filed under C was derived from B. If those relationships make the cases dependent for our evaluation, then separating A from C is not sufficient just because there is no direct link between them. The chain connects them.

We can represent those relationships as a small graph. Each case is a node, and a relationship between two related cases is an edge. A connected component is a group in which nodes are joined directly or through a chain of other nodes. In this example, A, B and C belong to the same component. Assign the component as a unit when the relationships represent the independence boundary we have chosen.

This does not mean that every similar-looking ticket should be connected. Consider a standard error message about insufficient authorization. Many unrelated incidents may contain that message. That alone is not evidence that they are versions of the same case. If we automatically connect everything that mentions authorization, we might accidentally place an entire subject into one group and fail to test the relevant differences.

Use exact source references and known derivations first. A document fingerprint can help identify exact copies, while a text similarity method may suggest candidates for inspection. When someone adds a new relationship, record why it counts as dependence for this evaluation. Review uncertain relationships rather than silently accept or discard them. Do not send confidential tickets to an external similarity service without an approved data-handling arrangement.

A small local script or a database can be enough to audit groups. If you need repeated validation folds, the scikit-learn library provides GroupKFold, which takes group identifiers and prevents one group from appearing in both the training and test portions of the same fold. It cannot decide which grouping is meaningful for a support process. A stratified group split can also try to preserve class proportions while respecting grouping, but the group constraint may limit how closely the proportions can match.

## Keep a record of evidence used for development

Suppose we have finished assigning our groups. We now discover that somebody opened the holdout answers during a prompt review. Nothing in the dataset has moved. The group audit still reports clean separation. Yet we have a problem: the holdout has been used to make a development decision.

The mistake here is assuming that a column called "holdout" is enough to keep the set independent. Independence depends on what information the development process actually had access to and used. We need a record of exposure. That means knowing which examples, reference answers, detailed scores or case-specific findings were available to the people or tools that selected the candidate.

For instance, a developer may not see the original ticket but may read a message saying that the candidate failed because it did not account for a particular customer's old organizational assignment. If the developer adjusts the prompt on that basis, the evaluation has influenced development. We should move that lesson to the development or regression set and require a fresh independent assessment for the revised candidate. Renaming the case or paraphrasing it would not change the underlying dependence.

This is especially relevant when an agent proposes its own changes. An automated tuning process can select a new prompt based on previous validation outcomes. That's fine if those examples were assigned to validation. It is not fine if the process receives detailed results from the final set at every iteration and optimizes against them while we continue to call that set blind. Even repeated selection based only on an aggregate holdout score can progressively reduce its value as independent confirmation.

I would record which candidate was selected and when, then freeze the candidate before opening the final assessment. Record the prompt and retrieval configuration versions, the case manifest, the source versions and the scoring rules. If a critical issue is found, fix it; we should not ship a known harmful behavior to preserve the purity of an evaluation. But be equally honest that the next candidate needs new held-back evidence.

There is no reason to throw away the old examples. They become a valuable regression suite. We just change the claim we make from their results. A passing regression says that a known behavior remains intact. A genuinely held-back set helps us assess generalization beyond what informed the design.

## The time axis creates another boundary

Now take a case that is properly grouped and has never influenced a prompt. The support specialist had to make a decision at ten o'clock. A critical interface record was written before ten, but it was not visible in the monitoring system until twelve minutes later. If we rebuild the evaluation using the final version of the ticket, the assistant can see that record early and claim to know why the interface failed.

That is another form of leakage. The case is new, but the evidence in the replay comes from the future. We need to distinguish the time a business event occurred from the time the information became usable on the actual application path. A record can describe an old event and still represent new information.

Imagine using the eventual resolution as part of the prompt. We might score the assistant highly because it gives the fix recorded by the support team. In the real incident, the assistant had no such evidence at decision time. A better outcome could have been a cautious recommendation to check whether the job had finished or to hold the decision until the relevant log arrived.

There are two useful scoring questions. Was the answer supported by the information available when it was made? And did the eventual outcome agree with the conclusion? Keep those questions separate. A prediction can turn out to be correct without having been justified at the time. A cautious answer can be justified and still fail to predict what eventually happens. An evaluation designed for responsible operational decisions should not reward the first simply because the guess matched the outcome.

For chronological testing, libraries such as scikit-learn provide time-based splits where earlier observations are used to develop and later observations are used for evaluation. A time-based split does not itself ensure that related notes are separated, nor does it reconstruct what a particular tool could read at a particular time. In an enterprise application we may need grouping, temporal ordering and point-in-time evidence selection simultaneously. Use a snapshot of the original tool inputs when it is available. Otherwise reconstruct them from reliable versioned records and report the cases where that cannot be done.

## What makes a small test useful?

I would rather have twenty well-understood independent cases than two hundred variations of the same five incidents presented as independent evidence. Several variations of one case are useful. They tell us if the assistant copes with a different wording, a translation, or a different representation of the same evidence. Keep them together and report that kind of stability separately.

With a small dataset, some behavior groups may contain very few independent incidents. For example, a rare error involving a customer block removed during an asynchronous replication might occur only twice. If both cases are related to the same underlying incident, we cannot estimate how often the candidate succeeds on new cases of that kind. State the missing coverage instead of hiding it in an average.

The practical process is straightforward. First define what the intended release claim is. Make a case manifest that specifies original sources, related cases, version information and the proposed assignments. Then audit the assignments and the record of development exposure. For historical replay, check that every supplied record version was available at the intended decision time. Compare the same eligible examples for the baseline and candidate and choose the scoring criteria before the comparison. Preserve the reasons why a case is excluded.

The final report should say how many rows we evaluated, how many independent groups they represent, what was held back and where evidence was insufficient. If the examples are public, explain that they are practice examples rather than a secret final test. If a later evaluation uses real customer data, operate within the approved privacy and access boundaries.

A useful memory cue is case, exposure and clock. Which business case does this example come from? Who or what has already learned from it during development? What information was actually available when the decision had to be made? If you cannot answer those three questions, a percentage alone cannot tell you whether your AI engineering work has improved the system for tomorrow's incidents.

## After listening: original group-split practice

**If you want to know how a system handles a new case, keep all versions of the same case on one side of the test.**

For example, a support team is working through a migration. A customer reports that an account value looks wrong in the new system. The team opens a ticket, someone adds a screenshot, and a colleague writes a shorter version for the handover. Those are three records, but they still describe one case.

Now imagine using the original ticket to improve the prompt for an AI assistant and using the handover note to test it. The test might pass. The question is what you can learn from that result. You know the assistant handled another version of a case you already used to make decisions about the prompt. You do not know whether it can handle a case your team has never worked through.

I'd decide what needs to be new before I split the data. If the goal is to handle new incidents from the same customers, I'd keep the records from each incident together. If the goal is to handle customers outside the pilot, I'd group by customer instead. The second test asks a harder question, and it may leave you with fewer examples. That is worth knowing before you set a release target.

The pattern starts when the examples are collected. Keep the original case ID when you add another note, translate a message, or create a new version for an exercise. Assign the whole group to development or to the held-back set. Run a check before tuning the prompt and again when somebody adds examples. If the source of a record is unknown, don't quietly count it as a new case. Check the records you can trace and say what remains uncertain.

There is still a good reason to test several versions of one ticket. You might want to know whether the assistant reaches the same decision after somebody rewrites the note. Call that a wording test, and don't count those versions as separate evidence about new incidents.

A useful cue is: **the row is how you store it; the case is what you test.** Before you report a score, ask what had to be new for that score to mean anything.

## After listening

### Problem

Both versions of the exercise have six development rows and six holdout rows. In one version the same business partner appears on both sides. Your task is to find that overlap and repair the split without dropping records or changing the reference answers.

### When to use it

Use a simple cross-split audit when you can trace examples back to a source record. If you train with several folds rather than keeping one fixed test set, [scikit-learn's GroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.GroupKFold.html) keeps a supplied group out of more than one test fold. Neither approach can choose the right definition of a group for you.

### Practice

From the repository root, use Python 3 and the [existing split audit](https://github.com/dkharlanau/dkharlanau.github.io/blob/main/labs/ai-ready/engineering-course/split_audit.py). The [evaluation lab](/labs/ai-ready/engineering-course/foundations/) explains where these cases fit. No third-party packages, credentials, or model calls are needed.

```sh
cd labs/ai-ready/engineering-course
python3 split_audit.py --self-test
python3 split_audit.py
```

The original fixture reports no exact, reversed-value, or shared-partner pairs across its two splits. To make a focused counterexample, run this block in the same terminal. It writes two copies to a temporary directory and leaves the original dataset alone.

```sh
scratch=$(mktemp -d)
python3 - "$scratch" <<'PYTHON'
import json
import sys
from pathlib import Path

rows = json.loads(Path("eval_cases.json").read_text(encoding="utf-8"))
cases = {row["id"]: row for row in rows}
output = Path(sys.argv[1])
cases["H01"]["bp"] = cases["D01"]["bp"]
(output / "row-split.json").write_text(json.dumps(rows), encoding="utf-8")
cases["H01"]["split"], cases["D02"]["split"] = (
    cases["D02"]["split"], cases["H01"]["split"]
)
(output / "group-split.json").write_text(json.dumps(rows), encoding="utf-8")
PYTHON
python3 split_audit.py --dataset "$scratch/row-split.json"
python3 split_audit.py --dataset "$scratch/group-split.json"
```

The first audit reports `D01` and `H01` under `same_bp_pairs` and exits with status 1. The second exits with status 0. Both show six rows in each split. The same records and expected answers are present in both copies. Only their assignments changed.

### Constraints

This audit compares specific fields. Two similar incidents with different partner IDs and different values may still escape it. The exercise does not compare model accuracy, and a public fixture is not a blind test. For a release decision, check the origin of the examples and keep a separate set that the people tuning the solution have not used.

## Audit the declared split contract

Start with the source relationship manifest. This example assumes that the known dependencies are correctly declared, each row carries the relevant decision and availability time, and exposure records identify the cases that affected candidate selection. The code uses connected components to audit the transitive relationships, reports an unknown identifier rather than ignoring it, detects development exposure of a held-back component, and requires the candidate to be frozen before the final set is opened. It is an audit of a supplied manifest, not a proof that its lineage or access log is complete.

Save as `split_contract.py` and run `python3 split_contract.py` using Python 3 (standard library only). The times are illustrative integers with an inclusive availability cutoff and a strictly ordered freeze/open boundary.

~~~python
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Row:
    row: str
    case: str
    split: str
    decision: int
    available: int | None

def audit(rows, links, exposed, frozen_at, opened_at):
    """Audit a declared and complete lineage manifest, not semantic similarity."""
    issues = set()
    by_case = {}
    seen = set()
    for r in rows:
        if not r.case or not r.row or r.row in seen:
            issues.add("invalid lineage")
        seen.add(r.row)
        if r.split not in {"development", "validation", "holdout"}:
            issues.add("invalid split")
        by_case.setdefault(r.case, set()).add(r.split)
        if r.available is None or r.available > r.decision:
            issues.add("evidence unavailable at decision")
    if not rows or not any(r.split == "holdout" for r in rows):
        issues.add("no holdout")
    adj = {c: set() for c in by_case}
    for a, b in links:
        if a not in adj or b not in adj:
            issues.add("unknown linked case")
            continue
        adj[a].add(b)
        adj[b].add(a)
    if set(exposed) - set(adj):
        issues.add("unknown exposed case")
    remaining = set(adj)
    while remaining:
        component = set()
        pending = [next(iter(remaining))]
        while pending:
            c = pending.pop()
            if c not in component:
                component.add(c)
                pending.extend(adj[c] - component)
        remaining -= component
        splits = set().union(*(by_case[c] for c in component))
        if len(splits) != 1:
            issues.add("dependent cases cross splits")
        if "holdout" in splits and component.intersection(exposed):
            issues.add("holdout informed development")
    if frozen_at is None or opened_at is None or frozen_at >= opened_at:
        issues.add("freeze before opening holdout")
    return issues

rows = (
    Row("a-ticket", "A", "development", 60, 50),
    Row("a-handover", "A", "development", 60, 55),
    Row("b-ticket", "B", "development", 60, 59),
    Row("c-summary", "C", "development", 60, 60),
    Row("d-ticket", "D", "validation", 60, 58),
    Row("e-ticket", "E", "holdout", 60, 40),
    Row("f-ticket", "F", "holdout", 60, 60),
)
links = (("A", "B"), ("B", "C"), ("E", "F"))
def change(index, **fields):
    return tuple(replace(r, **fields) if i == index else r
                 for i, r in enumerate(rows))

def issues(data=rows, relations=links, exposed=("A", "D"),
           freeze=100, opened=101):
    return audit(data, relations, exposed, freeze, opened)

checks = [
    issues() == set(),
    issues(tuple(reversed(rows))) == set(),
    issues(relations=links + (("B", "A"),)) == set(),
    issues(change(1, split="holdout")) ==
    {"dependent cases cross splits", "holdout informed development"},
    issues(change(3, split="holdout")) ==
    {"dependent cases cross splits", "holdout informed development"},
    issues(change(2, split="validation")) ==
    {"dependent cases cross splits"},
    issues(exposed=("A", "D", "F")) == {"holdout informed development"},
    issues(exposed=("E",)) == {"holdout informed development"},
    issues(exposed=("missing",)) == {"unknown exposed case"},
    issues(relations=links + (("E", "missing"),)) == {"unknown linked case"},
    issues(change(5, available=61)) == {"evidence unavailable at decision"},
    issues(change(5, available=None)) == {"evidence unavailable at decision"},
    issues(change(5, available=60)) == set(),
    issues(freeze=101) == {"freeze before opening holdout"},
    issues(freeze=102) == {"freeze before opening holdout"},
    issues(freeze=None) == {"freeze before opening holdout"},
    issues(opened=None) == {"freeze before opening holdout"},
    issues(change(4, split="other")) == {"invalid split"},
    "invalid lineage" in issues(change(5, case="")),
    "invalid lineage" in issues(change(5, row="a-ticket")),
    "no holdout" in issues(rows[:-2], relations=links[:2]),
    "no holdout" in issues((), relations=(), exposed=()),
    # Exposing B makes C dependent even if the latter row has a new ID.
    "dependent cases cross splits" in issues(change(3, split="holdout"),
                                             exposed=("A",)),
]
assert all(checks), [i for i, c in enumerate(checks) if not c]
print(f"{len(checks)} split-contract checks passed")
~~~

Expected: `23 split-contract checks passed`. The declared groups A/B/C and E/F stay on their assigned sides. Moving a single row or C to the holdout violates the grouping and development exposure boundaries. Leaving the grouping unchanged while disclosing F also blocks the assessment. At decision time 60, evidence made available at 61 cannot be included; evidence available at exactly 60 is accepted in this agreed model. Unknown source links, missing time and an opened assessment before or at the freeze are flagged. Twelve deliberately faulty variants were rejected. The script checks the integrity of these declared inputs; it does not authenticate a manifest, verify completeness of the exposure log, train or run a model, or estimate accuracy. A real assessment needs protected holdout storage, authorized separate review, versioned manifests and reliable evidence of what the candidate received. If access or origins cannot be established, do not report a blind assessment.

For further implementation, [scikit-learn's cross-validation guide](https://scikit-learn.org/stable/modules/cross_validation.html) distinguishes group and time-based splits; [StratifiedGroupKFold](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html) attempts to preserve class frequencies while keeping groups separate. These splitters cannot recover a missing relationship or a missing access log. For the promotion decision after establishing an eligible set, see [When a Better Score Hides a Worse Decision](/labs/ai-ready/engineering/when-a-better-score-hides-a-worse-decision/).

## Replay what was known at the time
{: #replay-what-was-known-at-the-time }

**Principle: give an evaluation the evidence available at the moment of the decision. Keep later outcomes for scoring, not for answering.**

Grouping related tickets stops the same case from turning up on both sides of a test. It does not stop a single ticket from carrying information from the future. Suppose a customer asks at ten whether a parcel has arrived. The driver delivered it at nine fifty-five, but the device had no connection. The confirmation reached the support system at ten twelve. If you replay the ticket using its final state, the assistant can say “delivered” at ten. It looks right because you gave it evidence that the real assistant could not have read.

There are two times here. One tells you when the event happened. The other tells you when the application could read the record. The first matters to the delivery history. The second decides whether the record belongs in this replay. An old event can still be new information. At ten, a loading scan may be the best record the assistant can read, so “I can’t confirm delivery yet” is the right answer. At ten fifteen, the confirmation can support a different answer.

When you build the test, put the original question, decision time and available records on one side. Put the eventual outcome on the scoring side. The eventual outcome can tell you what happened. It cannot by itself tell you what the assistant was justified in saying earlier. I would keep both checks explicit: was the answer supported then, and what did we learn later?

If you have a reliable snapshot of exactly what the application read, start with that. If you reconstruct the input from a history table, use the time when each record became readable on that path. Do not fill in a missing availability time from the event time. Google’s [point-in-time guidance for BigQuery](https://docs.cloud.google.com/bigquery/docs/feature-serving#point-in-time_correctness) describes a related boundary for model features. Here we apply that idea to the evidence an assistant sees.

The cue is simple: **the event sets the timeline; availability sets the test input.**

### After listening: replay the delayed confirmation

Save this as `replay_time.py` and run `python3 replay_time.py`. The times are minutes after nine. The eventual outcome is kept out of the evidence selector and the answer rule.

~~~python
from dataclasses import dataclass


@dataclass(frozen=True)
class Record:
    kind: str
    event_minute: int
    available_minute: int | None


records = (
    Record("loaded", 20, 21),
    Record("delivered", 55, 72),
)
expected_at_decision = {60: "unconfirmed", 72: "delivered"}
eventual_outcome = "delivered"


def context_at(rows, decision_minute):
    return tuple(
        row.kind
        for row in rows
        if row.event_minute <= decision_minute
        and row.available_minute is not None
        and row.available_minute <= decision_minute
    )


def answer_from(context):
    return "delivered" if "delivered" in context else "unconfirmed"


assert context_at(records, 60) == ("loaded",)
assert context_at(records, 71) == ("loaded",)
assert context_at(records, 72) == ("loaded", "delivered")
missing_time = (Record("delivered", 55, None),)
assert context_at(missing_time, 75) == ()
assert all(
    answer_from(context_at(records, minute)) == expected
    for minute, expected in expected_at_decision.items()
)
final_packet = tuple(row.kind for row in records)
assert answer_from(final_packet) == eventual_outcome
assert answer_from(final_packet) != expected_at_decision[60]
print("Seven replay checks passed")
~~~

The last two checks show why comparing the early answer only with the final outcome can reward a test that leaks future information. This is a single-parcel exercise with an inclusive decision boundary and a simple rule in place of a model. In a real replay, define what happens when two events share a timestamp, preserve record versions and permissions, and check when each integration actually made its data readable. If you cannot reconstruct what was available, keep the case out of a scored replay or report its uncertainty separately.

**Speak it through:** The delivery took place at nine fifty-five. Why should the answer at ten differ from the answer at ten fifteen?

## Update log

- **2026-12-25:** Added a podcast-length explanation of independence, linked provenance, evaluation exposure, candidate freeze and time-aware replay; 23 local manifest checks with 12 faulty variants rejected. Previous split audit and seven time-replay checks retained. No model or customer system tested.

- **2026-12-20:** Added an offline replay exercise on late-arriving evidence and the difference between a supported answer and an eventual outcome.
