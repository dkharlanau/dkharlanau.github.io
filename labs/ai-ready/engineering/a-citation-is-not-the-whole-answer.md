---
layout: default
title: "A Citation Is Not the Whole Answer"
description: "Keep the source link, remove the exception, and test whether an AI evaluator notices that part of an answer lost its support."
permalink: /labs/ai-ready/engineering/a-citation-is-not-the-whole-answer/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
last_modified_at: 2026-12-17
review_method: "Editorial read-aloud, primary ALCE reference and seven executed checks with hand-labelled evidence. No model ran."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "test whether an AI citation supports each claim and exception"
career_impact: mapped
career_skills: [ai-evaluation, ai-retrieval]
hide_global_cta: true
tags: [ai, engineering, evaluation, retrieval]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--a-citation-is-not-the-whole-answer.json"
semantic_links:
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
  - type: "same_domain"
    title: "AI Engineering 01–03 · What can the assistant prove?"
    url: "/labs/ai-ready/engineering-course/foundations/"
# ai-discovery-managed:end
---
# A Citation Is Not the Whole Answer

**Check that the evidence supports every part of an answer that could change someone's decision. Getting the source right is only the first step.**

A customer wants to return a made-to-order shelf. The support adviser checks with an assistant, which replies, “Standard orders can be returned within thirty calendar days. Made-to-order items are excluded.” It points to the returns policy. The extract includes both the deadline and the exception, so the adviser can see why the rule applies differently to this order.

Now give the assistant a different extract from the same policy. Keep the sentence about thirty days, but replace the exception with a line about how refunds are paid. If the assistant gives the same answer, the citation still looks right. The conclusion might even agree with the full policy. But the assistant no longer has the evidence it needs to tell the adviser to refuse the return.

I would test those two extracts as a pair. Keep the question, policy link and answer fixed. Change one line of evidence and ask the checker to tell the two cases apart. In the second case, the assistant should fetch the missing clause or say it can't verify whether the shelf qualifies. If the extract explicitly says made-to-order items are included, that's different. Now the answer conflicts with what the evidence says.

Start with the facts that would change someone's next step: the deadline, which order it applies to, and any exception. If a policy service gives you named fields, a short test can check them. If the policy is written in prose, start with a reviewer who can point to the line behind each claim. You can try an automated judge once you have a few examples where it must disagree with an answer that sounds convincing.

Here's the question I'd take into a review: **If I take away this one sentence, can you still say that?** The link may stay the same. Your confidence shouldn't.

## After listening: change one fact, not the citation

**Problem.** An evaluator that checks only the source identifier passes both answers, even when the adviser has lost the reason to refuse the return.

**Operating context.** The exercise uses one policy and one answer with two claims. Treat the fields as notes a reviewer made from the excerpt, not as text the program understands.

**Worked example.** In the full case, the excerpt supports both the window and the exclusion. In the paired case, the source and window stay the same, but the refund method replaces the exclusion. Checking only the source passes both. Checking the claims marks the second excerpt as incomplete. A third case keeps the exclusion field but reverses its value; it contradicts the answer.

Download [the Python exercise](/assets/examples/ai-citation-swap/citation_swap.py) and run `python3 citation_swap.py`. Predict the result for the swap and contradiction before looking at the output. Then compare the swap with the extra-detail case. Both mention the refund method, but only the latter still supports the exclusion. Adding an unrelated detail shouldn't make an otherwise supported answer fail.

**Constraints.** This does not read policy prose or score an AI model. In a real test, store the policy revision and exact passage as well as the document ID. Keep expected judgements separate from the system outputs you score. For a broader benchmark, see [Gao et al. on evaluating answers with citations](https://aclanthology.org/2023.emnlp-main.398/).

**Next:** [Return to Module 3](/labs/ai-ready/video-lessons/#3-measure-and-improve-the-whole-agent) or compare [When a Better Score Hides a Worse Decision](/labs/ai-ready/engineering/when-a-better-score-hides-a-worse-decision/).
