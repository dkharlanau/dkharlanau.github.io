---
layout: default
title: "Keep the Meaning When a Tool Changes"
description: "Test old and new tool contracts together. Keep units explicit and protect a business rule when clients upgrade at different times."
permalink: /labs/ai-ready/engineering/keep-the-tool-contract-stable/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
review_method: "Editorial read-aloud, primary compatibility references, and 24 offline assertions. No live provider or contract-testing service was used."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "test backward compatible AI tool changes when clients and providers release separately"
career_impact: mapped
career_skills: [ai-agents-mcp, ai-evaluation]
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, engineering, integration, compatibility, contracts]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--keep-the-tool-contract-stable.json"
entity_mentions:
  - "sap-integration"
semantic_links:
  - type: "same_domain"
    title: "One Deadline for the Whole Request"
    url: "/labs/ai-ready/engineering/one-deadline-for-the-whole-request/"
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
# ai-discovery-managed:end
---
<nav class="breadcrumbs" aria-label="Breadcrumb"><ol><li><a href="/learn/">Learn</a></li><li><a href="/labs/ai-ready/video-lessons/">AI Engineering</a></li><li aria-current="page">Module 1 build lesson</li></ol></nav>

# Keep the Meaning When a Tool Changes

**When a tool changes, protect the meaning of the data as well as its format.** The same number can pass a type check and still change the decision your application makes.

A packing assistant checks how old an order reservation is. The warehouse agrees to treat anything older than fifteen minutes as out of date. The old reservation service sends the age in minutes. A team working on the next version wants seconds so it can be more precise. On an old record the number is sixteen. If the new assistant reads that as seconds, it calls a stale reservation current. Nothing crashes. The answer just looks more certain than it should.

I'd fix that at the boundary between the tool and the application, not in the prompt. The old version should say age in minutes, and the new one should say age in seconds. The application can tell which version it has, check the fields it expects, and convert both supported forms into seconds before it runs one freshness rule. If the version is missing or unknown, stop and report that the reservation couldn't be verified. Don't infer the units from the size of the number.

Now picture the release calendar. The warehouse team can update its service on Monday, but the packing application won't change until Thursday. On Tuesday, the old application still needs an answer it can read. The service can keep a version for that application while the updated one learns both forms. If one team controls both sides and can switch them together, that second version might be needless overhead. If different teams set their own release dates, I'd pay for the overlap and agree when to remove it.

There's one small detail I wouldn't leave to chance. Suppose the new service measures an age just one second past the limit. Round that down to fifteen minutes and the old application will call it current. A translation that changes the decision isn't compatible, even if it produces exactly the fields the old application expects. If the old format can't represent that case without losing the distinction, agree on a safe policy before rollout. Don't let a helper function make the business decision for you.

The rule I'd keep is **name the unit, check the version, test the pair**.

---

## After listening: test both sides of a tool upgrade

**Problem.** A rollout may preserve the response format and still change a warehouse decision. Compare what old and new callers conclude from the same reservation, not just whether both parse the response. An unknown version must never turn a missing freshness check into permission to proceed.

**Operating context.** Two teams deploy on different schedules. The reservation provider needs finer time precision, but the packing application must keep one business rule during the transition. The exercise checks freshness of recorded inputs only: it does not confirm stock quantity, authorize packing or call a live service.

1. Download [the Python contract exercise](/assets/examples/ai-tool-contracts/reservation_contract.py) and run it with `python3 reservation_contract.py`. It checks ten saved records, twelve app/provider combinations and two assertions for a value that the old form cannot express exactly, using the standard library.
~~~text
Old app   -> version 1 view -> minutes -> convert -> freshness rule
Mixed app -> version 1 or 2 view       -> convert -> same rule
~~~

2. **Worked example.** Compare the old form `version: 1, age_minutes: 16` and the new form `version: 2, age_seconds: 900`. Both have integer age fields. Only the second is current under the fifteen-minute rule, which accepts exactly nine hundred seconds. The fixture treats whole minutes as an exact value; for real inputs, establish whether the older producer rounds or truncates before promising equivalence.
3. A version-one reader rejects a version-two record on purpose. Run the matrix twice: once as if the upgraded provider still serves the version-one view to the old reader, and once as if it mistakenly sends version two. The second path must stop, even when the number would indicate current evidence. A reader that supports both normalizes either supported version before the check. Add a case for fifteen minutes on the mixed-version reader. Then try removing the version. The first case should pass the freshness check; the second should stay unverified.

**Choose the tool.** Start with unit tests like these when you control both sides and the formats are small. Use an interface description such as [OpenAPI](https://spec.openapis.org/oas/latest.html) for an HTTP boundary. When teams release independently, use a consumer contract check, such as [Pact](https://docs.pact.io/getting_started/what_is_pact), to verify the response the consumer depends on against the provider version you're about to deploy. Still write explicit business assertions near the age limit: a wire-format contract alone cannot prove that both sides agree on units. [Google's backward-compatibility guidance](https://google.aip.dev/180) distinguishes compatibility at the wire from the meaning clients rely on.

**Release constraint.** Keep the previous representation available or roll out a compatible adapter before switching callers. Remove the old contract only after checking who still uses it and agreeing what happens if the rollout needs to be reversed. This example refuses to translate 901 seconds to a whole-minute value rather than silently choosing a rounding rule. It does not test Pact, deployed routing, or a real rollback.

**Related:** [Module 1: Agent architecture](/labs/ai-ready/video-lessons/#1-agent-architecture-and-safe-execution) · [When the Record Is Not Enough](/labs/ai-ready/engineering/when-the-record-is-not-enough/) · [Tool Selection Playbook](/labs/ai-ready/video-lessons/tool-selection-playbook/).
