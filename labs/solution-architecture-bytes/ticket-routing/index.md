---
layout: solution-study
breadcrumb_label: Multilingual ticket routing
study_sections:
- id: problem
  label: Define the target
- id: architecture
  label: Systems and ownership
- id: walkthrough
  label: Trace T91
  exercise: true
- id: pilot-test
  label: Evaluate the pilot
- id: study-title
  label: Practice questions
title: Routing multilingual support tickets with SetFit and Jira
description: Compare rules, classifiers and manual dispatch on multilingual support requests. Measure handoffs
  and misrouted messages by language.
permalink: /labs/solution-architecture-bytes/ticket-routing/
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
search_intent: Routing multilingual support tickets with SetFit and Jira architecture, alternatives, failure
  tests and pilot size
career_impact: mapped
career_skills:
- ai-evaluation
- ai-business-value
tags:
- enterprise-architecture
- solution-design
- ai
- business-ai
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: '2025-06-10'
  organisation: AWS
  kind: Technical demonstration
  finding: AWS demonstrated an email support workflow that creates service tickets in Jira Service Management
    and processes them with models.
  question: Would a smaller classifier help a multilingual desk choose the next team before anyone drafts
    an answer?
source_links:
- title: AWS · Email support with Jira Service Management
  url: https://aws.amazon.com/blogs/machine-learning/automate-customer-support-with-amazon-bedrock-langgraph-and-mistral-models/
- title: Hugging Face · SetFit
  url: https://huggingface.co/docs/setfit/index
- title: scikit-learn · Text classification with sparse features
  url: https://scikit-learn.org/stable/auto_examples/text/plot_document_classification_20newsgroups.html
related:
- /labs/solution-architecture-bytes/meeting-actions/
- /labs/solution-architecture-bytes/visual-inspection/
# ai-discovery-managed:start
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--ticket-routing.json"
entity_mentions:
  - "business-ai"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "Local meeting notes with whisper.cpp and Ollama"
    url: "/labs/solution-architecture-bytes/meeting-actions/"
  - type: "related_topic"
    title: "Visual inspection on an industrial PC with Anomalib and OpenVINO"
    url: "/labs/solution-architecture-bytes/visual-inspection/"
# ai-discovery-managed:end
---
# Routing multilingual support tickets with SetFit and Jira

{% include labs/solution-byline.html %}

“The replacement arrived broken and the original invoice is still wrong.” I can label that message correctly twice and still send the customer to the wrong desk.
{: .journal-lead}

The [AWS support demonstration]({{ page.source_links[0].url }}) connects email, Jira Service Management and generative models. I would start a smaller experiment with a service team. Can we remove one avoidable transfer before we invest in drafting a reply?

## The last queue is an unreliable training label
{: #problem}

A billing specialist may close a ticket after Logistics has already organised a replacement. Training on the closing team teaches a model where the last line was entered. I want the first team that could take a useful action.

Ask two dispatchers to label the first message with that rule. Keep a separate mixed category when the desks disagree. Split the sample by conversation and time before training. Remove quoted replies and old queue signatures so the classifier cannot read yesterday’s answer.

## Where a classifier fits in the service desk
{: #architecture}

I would test keyword rules and a [sparse text classifier]({{ page.source_links[2].url }}) first. Then try [SetFit]({{ page.source_links[1].url }}) with a multilingual sentence model. Compare the same queues on the same held-out conversations by language.

{% include labs/solution-architecture.html %}

A model score of 0.91 is useful for ranking candidates. I would want to see the mistakes in that score band before allowing an automatic move. A single overall threshold can give a smaller language group a much worse service.

The integration gets permission to read the initial message and suggest a queue. I would keep internal notes and attachments outside the classifier. A request that only makes sense with its attachment goes to a dispatcher.

My acceptance test starts with a bilingual complaint and an invoice attachment. I would accept an extra manual review here. The other option carries a larger risk if Logistics sees billing details it has no reason to read.

## Follow the customer through both desks
{: #walkthrough}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">One customer, one accountable owner</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Intake</strong><span>Two requests</span><small>Keep the whole conversation under T91. Preserve both the broken part and the disputed invoice.</small></li>
    <li><strong>Model</strong><span>Two plausible queues</span><small>Billing ranks first. Logistics is close. The mixed-case rule requests review.</small></li>
    <li><strong>Dispatcher</strong><span>Logistics leads</span><small>The local policy gives replacement handling priority. Assign one owner and send Billing a linked task.</small></li>
    <li><strong>Supervisor</strong><span>Count transfers</span><small>Check whether the customer had to explain the damage again. A linked internal task does not count as a customer transfer.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

## The chart I would show the service owner
{: #pilot-test}

For each language, plot the share of messages the classifier would route against the fraction sent to the wrong first owner. Show the manual queue size next to it. A model can improve accuracy by refusing almost every difficult case.

I would keep the rules if the model only improves easy password enquiries. Replay the next product launch with an unseen defect code. The useful failure is a visible request for review, with the message intact.
