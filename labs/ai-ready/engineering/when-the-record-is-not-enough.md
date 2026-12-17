---
layout: default
title: "When the Record Is Not Enough"
description: "Write an evidence contract for an AI-assisted packing decision. Test what happens when a record is current, stale, missing or attached to the wrong order."
permalink: /labs/ai-ready/engineering/when-the-record-is-not-enough/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
review_method: "Editorial review and local replay of published practice fixtures; no production results or external validation."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "AI engineering evidence contract data freshness and business decisions"
last_modified_at: 2026-12-17
hide_global_cta: true
career_impact: mapped
career_skills: [ai-data-governance, ai-retrieval, ai-evaluation]
tags: [engineering, data-quality, ai-evaluation, architecture]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--when-the-record-is-not-enough.json"
semantic_links:
  - type: "same_domain"
    title: "Give the Pilot a Stop Rule"
    url: "/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/"
  - type: "same_domain"
    title: "What Should Drive the Next Change?"
    url: "/labs/ai-ready/engineering/what-should-drive-the-next-change/"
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
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/learn/">Learn</a></li><li><a href="/labs/ai-ready/video-lessons/">AI Engineering</a></li><li aria-current="page">Module 2 workshop</li></ol></nav>

# When the Record Is Not Enough

**Before an assistant uses a record to make a recommendation, decide what that record is allowed to prove.** Finding the right number is not enough. You need to know what it counts, which order it belongs to, and whether it is still current.

Picture two boxes on a table at a parcel shop. One has your name on it. The other is going across town. If you ask whether your parcel is ready, “there are two boxes on the table” is a true answer to a different question. The same mistake is easy to make in a warehouse system. Ten filters on the shelf are not ten filters reserved for your order.

Now suppose the assistant finds a reservation for your order. It says ten, and you need ten. The last check was sixteen minutes ago. In this exercise the workshop team has agreed to use a reservation no more than fifteen minutes old. The assistant can tell you what it found, but it cannot say the order is ready under that rule. That limit is a choice for the exercise. In a real workflow I'd ask how quickly stock can be reassigned, who owns the reservation data, and whether a printed label might lead someone to act on an old result.

There's another difference worth making. If a fresh reservation shows zero, we know why the order has to wait. If the lookup times out, we do not know how many filters are reserved. Both cases stop a ready answer, but one calls for more stock and the other calls for a reliable read.

The three words I'd keep are **source, scope, time**. Who owns the record? What exact order and quantity does it cover? When was it current? A model can help turn a messy request into a clear question. This check should still run in ordinary code. To see why, try giving the code the right quantity from the wrong order.

---

## After listening: write the evidence contract

**Problem.** A valid quantity can be attached to the wrong order. A system that checks only the quantity can recommend starting work on an order that has no confirmed reservation.

**Scope and constraints.** The system reads saved records only. The order supplies the requested quantity; the reservation must cover the same order and satisfy the freshness rule. A shelf count cannot take either record's place. Even a passing result does not post stock, send a warehouse command or approve release.

1. Download the practice files from the [packing replay lab](/labs/ai-ready/video-lessons/#practical-lab-replay-a-packing-decision). Before opening the answer key, write a rule for a current shortage, a stale reservation, and a denied read.
2. Run the three cases below. Then run `--verify` to compare decisions, reasons and observed checks with the answer key. A ready answer is not justified by a reservation for a different order, even when the quantities match.
3. Copy the records file before you edit it. Change only the stale case's age to fifteen. Predict the decision, then run it. Now change that same reservation's order reference, not its quantity. Predict again. Explain which check changes the result each time.

~~~bash
python3 packing_replay.py --case shortage
python3 packing_replay.py --case stale
python3 packing_replay.py --case denied
python3 packing_replay.py --verify
~~~

**Check your reasoning.** A current shortfall is a known shortage. The stale or denied read cannot justify ready. Fifteen minutes is inside this exercise's limit; a mismatched order stays unverified. If the age cannot be established in a real system, ask for a fresh read rather than estimating it from when the reply appeared.

**Design notes.** Keep source references and the decision reason in the application output so a reviewer can check them against the original record. The [NIST Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) provides broader guidance on measuring and managing generative AI risk. The example above is a local decision exercise, not evidence about SAP configuration or model accuracy.

**Next:** [Return to Module 2](/labs/ai-ready/video-lessons/#2-knowledge-retrieval-graphs-and-business-data) or try [Give the Pilot a Stop Rule](/labs/ai-ready/engineering/give-the-pilot-a-stop-rule/).
