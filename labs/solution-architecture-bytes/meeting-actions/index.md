---
layout: solution-study
breadcrumb_label: Meeting notes on a laptop
study_sections:
- id: problem
  label: Review criteria
- id: architecture
  label: Systems and ownership
- id: walkthrough
  label: Play the correction
  exercise: true
- id: pilot-test
  label: Compare the baseline
- id: study-title
  label: Practice questions
title: Local meeting notes with whisper.cpp and Ollama
description: Turn a recording into a reviewable action list on one laptop. Compare local speech recognition,
  structured extraction and human approval against manual notes.
permalink: /labs/solution-architecture-bytes/meeting-actions/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-16'
last_reviewed: '2026-12-16'
review_method: Agent review of public sources and the proposed design. The scenario and pilot size are illustrative.
  No implementation or measured result is claimed.
search_intent: Local meeting notes with whisper.cpp and Ollama architecture, alternatives, failure tests and
  pilot size
career_impact: mapped
career_skills:
- ai-evaluation
- ai-data-governance
tags:
- enterprise-architecture
- solution-design
- ai
- business-ai
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: '2025-05-23'
  organisation: UK government
  kind: Public service trial
  finding: The UK government reported using Minute to take notes during a meeting chaired by the Prime Minister.
  question: Could a project office review commitments on a laptop without sending recordings to a hosted service?
source_links:
- title: GOV.UK · Minute in a government meeting
  url: https://www.gov.uk/government/news/ai-experiments-see-humphrey-help-townhalls-cut-costs-and-improve-services
- title: whisper.cpp · Local speech recognition
  url: https://github.com/ggml-org/whisper.cpp
- title: Ollama · Structured outputs
  url: https://docs.ollama.com/capabilities/structured-outputs
related:
- /labs/solution-architecture-bytes/ticket-routing/
- /labs/solution-architecture-bytes/visual-inspection/
# ai-discovery-managed:start
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--meeting-actions.json"
entity_mentions:
  - "business-ai"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Routing multilingual support tickets with SetFit and Jira"
    url: "/labs/solution-architecture-bytes/ticket-routing/"
  - type: "related_topic"
    title: "Visual inspection on an industrial PC with Anomalib and OpenVINO"
    url: "/labs/solution-architecture-bytes/visual-inspection/"
# ai-discovery-managed:end
---
# Local meeting notes with whisper.cpp and Ollama

{% include labs/solution-byline.html %}

“Maya could take the migration.” Two minutes later Maya says, “I can review the plan, but Arun owns the migration.” I would put those sentences in the first recording.
{: .journal-lead}

The [UK government’s report on Minute]({{ page.source_links[0].url }}) describes a real use of AI for meeting notes. It leaves me with a practical question for an engineering team. How much of the recording must a reviewer hear to reject a plausible but incorrect task?

## Start with the minutes people would dispute
{: #problem}

Use a scripted recording and have two reviewers write down decisions independently. Mark proposals, explicit commitments, reversals and unresolved dates. If the reviewers disagree about Arun, a useful application should make that disagreement cheap to inspect.

I would retain the words “next Friday” alongside the proposed date. Without the meeting date, time zone and an agreed convention, leave the calendar field empty. A beautifully formatted date can be the most expensive mistake on the page.

## A recording, two models and one local file
{: #architecture}

Preload the models, turn off network access and run the whole demonstration on the laptop the chair uses. I would count the time spent finding and correcting evidence alongside inference time.

{% include labs/solution-architecture.html %}

I would use [whisper.cpp]({{ page.source_links[1].url }}) for transcription and [Ollama structured outputs]({{ page.source_links[2].url }}) to constrain the fields. The application rejects an unknown segment ID. It still needs a person to hear whether “could” ever became “will”. A schema can make both sentences equally easy to store.

My first acceptance test is a laptop with its network disconnected and a second user account. Can the chair finish the minutes? Does the second account have permission to open the audio, the transcript or a temporary file left after a failure?

The chair has a choice about retention. Keeping the clips makes a dispute easier to settle and creates a privacy risk. I would let the chair approve the minutes, remove the working audio under the agreed retention rule and verify which copies still exist.

## What happens to Maya’s task?
{: #walkthrough}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Two statements about the same migration</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Segment 12</strong><span>A suggestion</span><small>Keep the exact words about Maya. An assigned owner would be premature.</small></li>
    <li><strong>Segment 19</strong><span>A correction</span><small>Retrieve both spans. Record plan review and migration as separate proposed actions.</small></li>
    <li><strong>Chair</strong><span>Check Arun</span><small>Ask whether Arun accepted. Keep ownership unresolved if nobody can show the commitment.</small></li>
    <li><strong>Export</strong><span>Reviewed minutes</span><small>Save the plan review if confirmed. Leave a visible question about the migration. No ticket is created.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

## When I would remove the second model
{: #pilot-test}

Give one reviewer a searchable transcript and another the proposed action list. Swap the tools for the next meeting. Measure missed commitments, invented owners and correction time. A reviewer who has to replay the entire file gets little value from extraction.

Next, interrupt inference and open the project again. Previously approved edits must survive. If minutes need to enter a shared task system, I would design a separate approval and export interface with a stable action ID.
