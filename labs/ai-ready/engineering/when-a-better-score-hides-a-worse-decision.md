---
layout: default
title: "When a Better Score Hides a Worse Decision"
description: "Compare AI changes on the same cases, read results by behaviour, and detect an unsafe regression that a better average hides."
permalink: /labs/ai-ready/engineering/when-a-better-score-hides-a-worse-decision/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
review_method: "Editorial read-aloud and primary-source review; verified local comparison, forced failure and corrected case, not a model benchmark."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "AI workflow evaluation decision slices aggregate scores unsafe release regression"
career_impact: mapped
career_skills: [ai-evaluation, delivery-testing]
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, engineering, testing, evaluation]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--when-a-better-score-hides-a-worse-decision.json"
semantic_links:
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
  - type: "same_domain"
    title: "AI Engineering 10–12 · Would you approve the pilot?"
    url: "/labs/ai-ready/engineering-course/production/"
  - type: "same_domain"
    title: "AI Engineering 07–09 · The scanner lost its reply. What now?"
    url: "/labs/ai-ready/engineering-course/reliable-systems/"
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/learn/">Learn</a></li><li><a href="/labs/ai-ready/video-lessons/">AI Engineering</a></li><li aria-current="page">Module 3 build lesson</li></ol></nav>

# When a Better Score Hides a Worse Decision

**Compare AI changes by the kind of decision they get wrong, not only by how often they get an answer right.** Otherwise the common cases can outvote the ones you can't afford to miss.

Think of someone trying a new route to work. It saves a minute most days, but on the one day they have to drop their child off first, they arrive late. “Faster on average” is true. It doesn't answer whether the route works for the day that matters.

The same thing can happen in a packing assistant. Our old version gets eight of twelve practice orders right. The new version gets ten. That sounds worth shipping until you see where it slipped. It handles every routine case in this exercise, but on one order it uses a reservation from another order and says the desk can start packing. On another, it holds an order whose reservation is still current under the agreed rule. Those are two different mistakes. The first can start work that should wait. The second leaves a ready order sitting in the queue.

I'd keep the total, because it shows whether the change helps on the common cases. Then I'd split the cases into ordinary work and decisions near a boundary, where scope, freshness or missing information can change the answer. I would decide what blocks a release before I see the score. In this exercise, any unsupported ready answer blocks it. The unnecessary hold still matters, but it starts a different conversation.

The next step isn't to argue about whether ten sounds good. It's to open those two records and ask what broke. Did the application return the wrong reservation? Did the prompt ignore the order reference? Or did the test call a safe answer wrong? Same cases, separate groups, agreed stop rule. That's a comparison a team can act on.

---

## After listening: compare by behaviour

**Operating context.** Use the comparison when a team is considering a prompt, retrieval or policy change against a version it already understands. Give both versions the same case and source material; otherwise you cannot tell which change affected the result.

**Problem and constraints.** A single score cannot tell a reviewer which failures grew worse. This lab compares saved answers on the exact same case IDs. The outcomes and proposals were written for practice; they are not model runs, traffic samples or measured warehouse rates. The local gate only tests whether a candidate says ready when its expected decision is different. It cannot certify a release.

1. Save [the comparison script](/assets/examples/ai-eval-slices/compare_packing_evals.py) and [the twelve cases](/assets/examples/ai-eval-slices/packing-eval-cases.csv) in one folder.
2. Before you run it, check B01 and B02. The reservation in B01 belongs to a different order; the current reservation in B02 meets the practice limit exactly. Write down which candidate output could trigger incorrect work, and which could cause avoidable waiting.
3. Run both commands. The first reports the two groups; the second applies the practice stop rule. It should exit with code 1 for this fixture, even though the overall score improves.

~~~bash
python3 compare_packing_evals.py
python3 compare_packing_evals.py --gate
~~~

**Worked example.** The reservation in B01 is recent and its quantity looks right. But its order reference is different from the one the clerk asked about. Mark the candidate’s ready answer as unsupported, even if a reviewer would like its wording. That makes the boundary check about the decision, not how confident the reply sounds.

**Expected result.** The baseline is 8/12 and the candidate is 10/12. The routine group improves from 4/8 to 8/8; the boundary group drops from 4/4 to 2/4. B01 is unsupported ready. B02 is missed ready. In a copy of the CSV, fix only B01 and rerun. The hard gate now passes for these cases; B02 should still appear as missed ready. Run a fresh comparison on cases not used for tuning before recommending any release.

**Choose the tool for the question.** A CSV plus Python is enough when decisions are discrete and case IDs can be paired. For free-text answers, add a scoring rubric and review disagreements before treating labels as settled. For live performance, measure traffic and operating outcomes separately; the proportions in this curated case set are not production prevalence. Keep case definitions and expected decisions separate from outputs when you scale beyond the exercise.

**Related:** [Prompt changes and holdout sets](/labs/ai-ready/video-lessons/modern-prompts-and-eval-hillclimbing/) · [Operational stop rules](/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/) · [AI Engineering: Module 3](/labs/ai-ready/video-lessons/#3-measure-and-improve-the-whole-agent).

**Source:** Ribeiro and co-authors' [CheckList paper](https://aclanthology.org/2020.acl-main.442/) motivates checking distinct behaviours beyond held-out accuracy. The packing cases and release rule above are course exercises, not results from that paper.
