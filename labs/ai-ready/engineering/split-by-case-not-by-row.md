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
last_modified_at: 2026-12-18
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
