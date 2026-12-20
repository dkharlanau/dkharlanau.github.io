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
last_modified_at: 2026-12-20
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

- **2026-12-20:** Added an offline replay exercise on late-arriving evidence and the difference between a supported answer and an eventual outcome.
