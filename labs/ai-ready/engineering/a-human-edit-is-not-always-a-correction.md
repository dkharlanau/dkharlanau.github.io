---
layout: default
title: "A Human Edit Is Not Always a Correction"
description: "Tell model mistakes apart from later policy changes and order-specific exceptions before using reviewer edits as evaluation examples."
permalink: /labs/ai-ready/engineering/a-human-edit-is-not-always-a-correction/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-18
last_modified_at: 2026-12-18
review_method: "Editorial read-aloud, NIST reference, and six offline cases with one negative control. No model ran."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "classify reviewer edits before adding examples to an AI evaluation"
career_impact: mapped
career_skills: [ai-evaluation, ai-agents-mcp]
hide_global_cta: true
tags: [ai, engineering, evaluation, human-review]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--a-human-edit-is-not-always-a-correction.json"
semantic_links:
  - type: "same_domain"
    title: "A Citation Is Not the Whole Answer"
    url: "/labs/ai-ready/engineering/a-citation-is-not-the-whole-answer/"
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
  - type: "same_domain"
    title: "AI Engineering 01–03 · What can the assistant prove?"
    url: "/labs/ai-ready/engineering-course/foundations/"
# ai-discovery-managed:end
---
# A Human Edit Is Not Always a Correction

**Before you use a reviewer's edit to improve an AI system, find out what the edit actually corrected.**

Picture a service desk that uses an assistant to draft replies about order collection. The assistant says a shop will hold a parcel for three days. A reviewer changes the answer to five. That looks like a clean example of a model error. Now imagine three ways the same edit could have happened.

In the first, the policy on screen already said five days. The assistant missed it, even though the rule was in the material it received. In the second, the shop extended the hold after the draft was written. Three days was right when the assistant answered; five is right now. In the third, the policy still says three days, but a supervisor approved an exception for this order. If we turn all three edits into examples of the general rule, the assistant may learn to offer five days to everyone.

I would keep the original answer and the final answer, but I would also record a reason for the change. Was the original answer wrong against the evidence it had? Did the relevant facts change? Did someone make an exception, or simply prefer different wording? That reason tells you what to investigate. The original mismatch is worth turning into a test. Keep the earlier policy with it, so a later run is judged against the same rule. A change in policy points to how the system refreshes its information. An approved exception belongs with the order, not in the general answer.

It is tempting to make people fill in a long review form. I'd start with one reason field and an option to say “not sure.” Then I'd sample a few edits and check both the reason and the source used at the time. If reviewers keep choosing “not sure,” that tells us something useful: we may not be giving them enough evidence to explain the change. Picking a different model won't fix that.

The question I'd keep is simple: **Was the answer wrong then, or did something change after it?**

## After listening: route the edit before you score it

**Problem.** The edit log shows what changed, but it does not say whether the original draft was wrong. Your goal is to decide what should go into the evaluation set, not to count every change as a failure.

Download [the Python exercise](/assets/examples/ai-review-edits/review_edits.py). Use Python 3.10 or newer with no extra packages and run `python3 review_edits.py`. The records carry a review reason and whether a reviewer checked the supporting evidence. For the same three-to-five-day edit, predict the next action for each of the three cases above. Also check what happens when the supporting record is missing. The expected outcome is a request for review, not an automatic pass or fail.

Then replace the routing function with a rule that sends every changed answer to the evaluation set. Run the checks again. The policy update will now be counted as a model error even though the earlier answer was correct at the time.

**Constraints.** Only use an edit as an evaluation candidate when you can check the evidence available at draft time. If that evidence cannot be recovered, keep the case unresolved rather than making up a label. In a real system, store a restricted evidence reference instead of copying customer data into the evaluation log. The exercise routes already-reviewed cases; it does not infer reasons or verify sources. The [NIST AI Risk Management Framework Playbook](https://airc.nist.gov/airmf-resources/playbook/measure/) describes how to collect feedback in context and assess it alongside internal measures. The routing rules here are specific to this exercise.

**Next:** [Return to Module 3](/labs/ai-ready/video-lessons/#3-measure-and-improve-the-whole-agent).
