---
layout: default
title: "What Should Drive the Next Change?"
description: "Choose between test-driven, behaviour-driven, domain-driven, spec-driven and eval-driven development by asking what you still need to find out."
permalink: /labs/ai-ready/engineering/what-should-drive-the-next-change/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
review_method: "Editorial and linked source review of method distinctions and the illustrative exercise; no measured delivery or AI performance outcomes are claimed."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "choose between test-driven behavior-driven domain-driven spec-driven and evaluation-driven development"
source_links:
  - https://www.domainlanguage.com/ddd/reference/
  - https://dannorth.net/blog/introducing-bdd/
  - https://www.informit.com/store/test-driven-development-by-example-9780321146533
  - https://github.github.com/spec-kit/quickstart.html
  - https://developers.openai.com/api/docs/guides/evaluation-best-practices
last_modified_at: 2026-12-17
hide_global_cta: true
career_impact: mapped
career_skills: [delivery-lifecycle, delivery-testing, ai-evaluation]
tags: [engineering, architecture, testing, requirements, ai-evaluation]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--what-should-drive-the-next-change.json"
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
# What Should Drive the Next Change?

Start with what you need to find out. If two people mean different things by the same word, a test won’t settle it. If they agree on the rule but don’t trust the code, a test is exactly where I’d start. The method depends on what’s still unclear.

I use three words to keep that straight: **Decide. Check. Change.** Name the decision. Find the evidence you need. Then make the smallest change that helps.

## One delivery, three different answers

Ten boxes arrive at a warehouse. Nine pass inspection. One is damaged. The warehouse says the delivery has arrived, but the business system still shows it as open. A planner asks, “Can I promise the stock to a customer?”

The first thing I’d ask is, “Which number should the planner see: ten, nine, or something else?” Ten tells me what arrived. Nine tells me what passed inspection. Neither number tells me what the system has posted. In this case, let’s agree that the planner can promise stock only once the accepted boxes are posted.

## What would you do first?

If the team uses *received* for both “on the floor” and “posted in the system,” I’d give those events different names. Then I’d ask who can confirm each one. That’s the useful part of **domain-driven design** here: get the business language right before you build around it.

If the words are clear but the team still disagrees about the rule, I’d write down a case we can all walk through. Nine boxes passed inspection, but none are posted. What should the planner see? In this case, nine accepted and none available to promise. That’s **behaviour-driven development**: agree on what should happen in a concrete situation.

Now suppose everyone agrees that scanning the same label twice must count as one box. I’d write a test that scans it twice. First I’d watch the test fail. Then I’d fix the code and run the test again. That’s **test-driven development**. The test gives us a way to know if that rule still works after the next change.

If the warehouse and the sales system need to share these states, I’d write a short agreement before either team changes its software. What message do we send? What tells us it belongs to this delivery? What do we do if it never arrives? That’s where I’d use **spec-driven development**. Two teams can build different parts and still check them against the same agreement.

And if we add AI to read warehouse notes, I’d give it a few cases before changing its prompt. One note says the boxes arrived. Another confirms posting. A third doesn’t give enough information. A useful assistant should tell those apart and say when it can’t confirm the result. That’s **evaluation-driven development**: decide what a good answer looks like, then compare the answers you actually get. The assistant can explain what it found. It doesn’t get to release the stock.

## Take it to your next ticket

Back to those nine boxes. **Decide:** can the planner promise them? **Check:** find the record that shows whether the nine were posted. **Change:** show “accepted” and “available to promise” separately, if that’s the confusion the planner needs you to fix.

Try the same three words on a task you’re about to start. If you can’t say what would change your decision, write down what you need to learn before you ask anyone, or any AI agent, to build the solution.

---

## After listening: pick a method for tomorrow’s work

**Operating context.** This exercise is for a change where the team has not agreed what problem it must solve or how to verify success. Keep project constraints visible: for the warehouse example, stock availability is an inventory decision, and neither the status view nor the AI assistant is allowed to post a receipt.

Find a ticket you’re about to start. Write its decision in a sentence and name a case that could make a plausible solution fail. Then ask what’s missing: shared meaning, an agreed example, a code check, an interface agreement, or a representative set of AI cases. Use the corresponding method to close that gap before adding process.

The warehouse case is a teaching example. It does not establish a particular ERP’s configuration or an AI model’s accuracy. A green test, signed-off spec or high evaluation score answers a narrower question than “Is this safe to release?”

### Further reading

- [Eric Evans, Domain-Driven Design Reference](https://www.domainlanguage.com/ddd/reference/)
- [Dan North, Introducing BDD](https://dannorth.net/blog/introducing-bdd/)
- [Kent Beck, Test-Driven Development: By Example](https://www.informit.com/store/test-driven-development-by-example-9780321146533)
- [GitHub Spec Kit quickstart](https://github.github.com/spec-kit/quickstart.html), one way to practise spec-driven development
- [OpenAI, Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)

**Related:** [AI Engineering course](/labs/ai-ready/video-lessons/) · [Prompt and Context](/labs/ai-ready/engineering/prompt-context/) · [Evals and Reliability](/labs/ai-ready/evals-reliability/).
