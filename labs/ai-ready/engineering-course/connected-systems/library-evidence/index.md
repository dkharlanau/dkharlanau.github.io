---
layout: default
title: "Can our knowledge library answer its own questions?"
description: "Run a search on this library, inspect the line it returns, and decide when an editor or a reader can use it."
permalink: /labs/ai-ready/engineering-course/connected-systems/library-evidence/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-04
hide_global_cta: true
tags: [retrieval, evaluation, evidence]
career_impact: mapped
career_skills: [ai-retrieval, ai-evaluation]
---

[AI Engineering](/labs/ai-ready/engineering-course/) / [Module 04 · Connected systems](../)

# Can our knowledge library answer its own questions?

We asked this library for “AI-ready process documentation.” The first result was the right article. The line it returned said **“AI-ready process documentation.”** Imagine handing that line to a colleague who needs to decide whether to follow an instruction. Can they tell who owns the instruction or which evidence supports it?

Open [the article](/atlas/ai-operations/ai-ready-process-documentation/). Its paragraph beginning “Practical implication” names scope, authority, review status, evidence and an owner. The information was available. The problem was how the tool chose a line to show.

## Predict what a change will do

Method A ranks pages using their titles, descriptions and tags. Once it picks a page, it looks for a matching line. Method B also gives the best matching line a vote when it ranks pages. Both use the same rule for showing a result. Predict which method will find more expected pages first. Then predict which one will return more lines that pass the evidence check. Write down both answers before you run the code.

Run this from the root of the [exercise checkout](https://github.com/dkharlanau/dkharlanau.github.io/tree/7dd0a13298cd38e99882105b1dc43b949196b77d). Use a Python environment with PyYAML installed. The second checkout holds the library as it was before this lesson existed.

~~~bash
corpus=$(mktemp -d)
git worktree add --detach "$corpus" 50969f2e011dfbc758fb2905ce56217146bb40ee
python3 labs/ai-ready/practice/retrieval-benchmark/library/evaluate.py "$corpus" --brief
~~~

Read the two `process` rows. Both show `True` for the expected first page and `False` for passage support. Of the seven questions with a named source, A found six first and B found five. Both returned three accepted lines that met the evidence rule. We kept A. On the held-out skill question, B did move the installable skill into its first three results. Neither method placed it first. The human guide and the installable package serve different jobs. One limitation matters here. A line can contain the words in a label and still leave out a condition the reader needs. Read the surrounding paragraph before using it.

## Decide what you can give a reader

An editor wants to extend the study of compact documentation. Open the [draft research](/research/executable-knowledge-architecture/) and find “141 required evidence instances.” Predict what you would count. An evidence ID can appear in two different tasks. Each occurrence matters because each task requires it.

~~~bash
python3 scripts/library_evidence.py 'What does the draft research on compact documentation measure?'
python3 scripts/library_evidence.py --verify-claim
python3 scripts/library_evidence.py --mode reader 'How do I repair a bicycle chain?'
~~~

The research gives the editor a place to continue. Its `needs_verification` status is visible. The recount adds the lengths of the required-ID lists in 42 tasks and gets 141. That check supports one sentence. Human review of the article is a separate decision.

For the bicycle question, the tool reports insufficient evidence. In the teaching benchmark, the word “chain” helped a supply-chain page win. That page offers no instructions for fixing a bicycle. A reader who follows it would have to start again.

## Try it on another part of the library

A hiring manager asks where Dzmitryi worked on automotive logistics. Predict whether a Markdown-only inventory includes the [CV](/cv/). Run the question in editorial mode and inspect the dated career entry. Then run it in reader mode. Which parts of your answer come from that entry? What does the site's reader policy allow you to cite through this tool?

For a handoff, run the same question twice with `python3 scripts/library_evidence.py --live 'Which PR holds the current course candidate?'`. Find the signal key and its next action in the [course register](/labs/ai-ready/engineering-course/progress/). Tell the next editor which record to continue and which observation would make it stale. [Experiment results and source owners](https://github.com/dkharlanau/dkharlanau.github.io/blob/4035cb9ee43836d26c0be4f358e14f054ee9776d/docs/library-evidence.md)
