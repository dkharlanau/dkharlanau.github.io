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
last_modified_at: '2026-12-30'
last_reviewed: '2026-12-16'
review_method: Agent review of public sources and the proposed design. The scenario and pilot size are illustrative.
  No implementation or measured result is claimed. Selective prediction research and illustrative deterministic manual queue replay reviewed; no actual classifier or staffing outcome measured.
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
- title: Geifman and El-Yaniv · SelectiveNet (ICML 2019)
  url: https://proceedings.mlr.press/v97/geifman19a.html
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

A ticket classifier should help the customer reach the first team that can take a useful action. Correctly identifying the subject of a message is not the same thing as choosing the right owner. Unless we separate those questions, a very accurate classifier can make a service desk less effective.
{: .journal-lead}

Imagine a customer writes that the replacement part arrived damaged and the original invoice is still wrong. The message contains two recognisable problems: Logistics needs to investigate the replacement, and Billing needs to check the invoice. A topic classifier might correctly identify both. That still does not tell us who should own the conversation or how the two teams should work together. If we send the ticket to Billing, they may correct the invoice and then transfer the customer to Logistics. If we send it to Logistics, they may replace the goods but never tell Billing that another action is pending.

The [AWS demonstration of customer support automation]({{ page.source_links[0].url }}) connects email, Jira Service Management and generative models. I would begin with a smaller question in our example: can we remove one avoidable transfer before anyone tries to generate a customer reply? That is easier to measure and lets us learn whether the classification really helps the service team.

## The last queue is an unreliable training label
{: #problem}

Suppose we have several thousand historical tickets with an assigned queue. It looks like a ready-made training dataset. The danger is that the final queue may tell us where somebody closed the ticket, not where the customer should have been sent initially.

Think of the replacement and invoice example. Logistics might first arrange a proper replacement, then ask Billing to correct the amount due. The eventual closing record belongs to Billing. A model trained to predict the team that closed the case can learn the wrong lesson about the original message. It may reproduce historical handoffs rather than help prevent them.

Before choosing a training framework, I would sit with two dispatchers and define the actual target: which team can take the first useful action on the information available at intake? Agree a local precedence rule for cases requiring multiple teams. In our example the service owner has decided that replacement handling leads the case, while Billing receives a linked internal task. That is a design assumption, not a general rule for every service desk.

Keep both the business topics and the proposed first owner in the annotation where possible. A message with two topics is not automatically a single-label routing case. If the dispatchers disagree about the primary responsibility, record that disagreement. A mixed or unclear category is a valid result; do not force a model to decide a policy issue the organisation has not resolved. Record the operational requirements before training: supported languages, permissible queues, the maximum wait for a dispatcher and the priority rule for mixed cases. Those are service decisions; training accuracy cannot supply them.

The dataset should reflect the input that the classifier will actually receive. A new ticket does not yet contain the later answer from an employee or the final queue name. Remove quoted resolution messages, queue signatures, and labels that are available only after routing. Split by whole conversation so similar replies to the same ticket cannot appear in both training and testing. Keep a later time period for evaluation, particularly when the product catalogue or support rules have changed. An excellent test score is not useful if the model already knew yesterday's answer from the same conversation.

## Where a classifier fits in the service desk
{: #architecture}

The intake component receives the first customer message and creates a case in the support workbench. It preserves the original language and body under the appropriate access controls. A preprocessing component prepares the part of the text the classifier is allowed to use. It may strip boilerplate and quoted history that would not be available on a real first message, while retaining the customer's problem. Do not remove useful negative words or identifiers just because they make the text less tidy.

I would start with two baselines. The first is the dispatch policy the desk already uses, perhaps a small rule set for recognised product categories or service request types. The second is a [sparse text classifier]({{ page.source_links[2].url }}) built with a library such as scikit-learn. Sparse text features represent patterns of words or character sequences numerically without needing a large language model to generate an explanation. The classifier can learn associations between those patterns and the agreed first-owner labels. It is a relatively small, inspectable option that is useful when the labels are stable and recurring message patterns are informative.

Next I would compare it with [SetFit]({{ page.source_links[1].url }}), which supports few-shot fine-tuning of sentence-transformer models. A sentence transformer produces an embedding, a numerical representation of the text. With a multilingual checkpoint that covers the supported languages, we can test whether similar problems written differently or in different languages are represented usefully for classification. That is not a promise of equal performance across languages. A model that works well on English invoices may still fail on technical complaints written in another language, and a small training sample cannot justify a broad performance claim.

{% include labs/solution-architecture.html %}

The collector of those predictions should not be the authority for all routing. The application takes the predicted labels or rankings, checks the current dispatch policy and decides whether the case is eligible for an automatic recommendation. For unclear or mixed messages, it requests human review. A large number such as a score of zero point nine one is not automatically a ninety-one percent chance of being correct. The score may be poorly calibrated, especially after a vocabulary change. Measure the error rate among the cases actually accepted within that score range on independent data.

The integration that writes to Jira should have permission only for the supported assignment operation and permitted fields. The classifier receives the initial message it is authorised to process, not unrestricted internal notes, invoice attachments or other customer records. If the message cannot be understood without an attachment, a dispatcher with appropriate permission should open it. If the queue permissions differ, ensure that assigning a ticket or creating a linked task does not expose protected billing information to a team that has no need to see it. Classification output cannot change those access rules. A classifier timeout, stale queue policy or unavailable model should send the intact message to a named dispatcher as the fallback. The intake and service deadline must remain visible even when auto-routing fails.

The architectural choice is between routing more tickets automatically and controlling the cost of a wrong transfer. A slightly more selective model might route fewer messages but cause fewer customers to repeat their story. An extremely selective one may look accurate because nearly everything goes to the manual queue. We need to account for the work we avoid and the work we move to somebody else.

## Follow the customer through both desks
{: #walkthrough}

Let us return to ticket T91. The message contains both the damaged replacement and the disputed invoice. A sparse classifier ranks Billing highest because the invoice terms are familiar. A semantic classifier also assigns a strong score to Logistics. The first-owner policy says that such a mixed request needs a dispatcher, rather than whichever score is largest.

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

The dispatcher examines the original message, chooses Logistics as the accountable owner for the customer conversation, and ensures the billing question is recorded for a linked internal action. The two problems remain visible without opening two independent customer conversations. The assistant's ranking helped the dispatcher find the alternatives, but the policy determined how to coordinate them.

Now suppose the same customer sends the message in Polish with an English product name and a local invoice term. A language-detection step might infer Polish, but that does not tell us whether the model has seen similar bilingual cases. Use representative mixtures in the evaluation. If a prediction relies on a language that we have insufficient evidence to support, keep the message intact and send it for an authorised manual decision. Do not silently accept lower confidence or lose information by inventing a translation.

The recorded evaluation needs to include the queue recommendation, the version of the model and policy, the dispatcher outcome, and whether the customer had to explain the problem again. If the dispatcher overrules the suggested owner, the reason can help identify a policy gap or a mistaken prediction. Do not blindly feed every override into the next training set. Some overrides may be made because a queue was temporarily unavailable, not because the model misread the message.

## The chart I would show the service owner
{: #pilot-test}

For each supported language, measure the fraction of tickets that the proposed policy would automatically route. Among those routed, count the share whose first owner is wrong. Alongside those measurements, show the number of manually reviewed cases and the time required to resolve the actual handoff. An overall average can hide poor service for a smaller language group, while a high automatic accuracy number can hide a growing manual queue.

Start in observation mode with the same held-out cases for the rules, sparse classifier and SetFit model. Keep the language groups and mixed requests visible. Choose thresholds on a separate validation set, not by adjusting them until the held-out test looks good. Evaluate again after a vocabulary or queue-policy change. A new product defect code or a bilingual complaint should lead to a visible review request if the evidence is insufficient, not an arbitrary confident transfer.

If a simple rule recognises the predictable enquiries and a dispatcher handles the rest with acceptable effort, keep that solution. Extend the model only when it demonstrably reduces avoidable transfers without worsening access, language coverage or the manual workload. I would pay particular attention to cases where a wrong first assignment exposes sensitive information or leaves a time-sensitive customer request waiting.

A useful pilot also has to check what happens after the classifier refuses to choose. A common mistake is to treat human review as a free resource. The model may decline more cases and become more accurate on the rest. But every refusal creates work for the dispatcher. If the review queue cannot absorb that work within the service deadline, we have improved one metric at the expense of another.

This is called selective prediction: the system makes a prediction on some inputs and declines to decide on the others. We can measure coverage, the share of cases it accepts, and the error rate among the accepted cases. Neither measurement tells us how long the rejected cases will wait for a person. A decision about automation needs that third measurement because the customer is still waiting, even when the model has correctly decided that it should not guess.

Think of the dispatch desk as a small workshop. Someone has to open each message, read it, look at the policy and decide which owner can help. If one dispatcher takes three minutes per case, six cases require eighteen minutes of attention, even when the machine takes only a fraction of a second to rank them. The time required for a person to handle a case is a different measure from the time taken by the classifier. I would reserve both in the service design.

Imagine eight tickets arriving one minute apart. We compare two prepared routing policies against the same agreed first-owner labels. The first policy automatically assigns five tickets, two to the wrong owner. The other policy is more conservative: it automatically assigns only two, both correctly, and sends six to a dispatcher. It would be tempting to choose the second policy because its accepted error rate is zero in this tiny example. But look at the timing. One dispatcher works through the manual cases in the order they arrive, taking three minutes for each. Under the first policy, all three manual reviews finish within five minutes of their arrival. Under the second, four of the six finish late. If a second equally capable dispatcher is available throughout the period, the six manual reviews can all meet the illustrative five-minute limit.

Notice what has not changed. We have not trained a better language model or made the classifier more confident by adding a dispatcher. We have changed the capacity of the human part of the system. The second policy with two dispatchers has a different staffing cost from the same policy with one dispatcher. It might be worth that cost if a wrong assignment is particularly serious. It would not be honest to call it a saving without measuring the time and effort required to recover incorrect assignments under the first policy.

In a real pilot, keep the actual arrival times, review start and finish, accepted errors, case priority, and the workload already assigned to the available reviewers. Measure the manual deadline from intake rather than from the moment a reviewer opens the case. Check outstanding cases at the end of each reporting window, instead of counting only the ones that finished. If the service cannot safely handle either an automatic or manual decision, the system needs an escalation path and named owner. It should not lower its access or safety rules just to empty a queue.

The selection threshold is therefore part of a service design, not merely a model setting. Compare candidate policies with the same arrival history and staffing assumptions. Then ask which policy satisfies the error constraints and the response requirements together. Measure the workload with the service owners before committing to production. That is how an architect can distinguish a useful automation from an AI system that has simply moved the work to another desk.

The three words I keep in mind are topic, owner and action. What is the customer asking about? Who is responsible for moving the case forward? What should that person be able to do? A model is useful when it helps the desk answer those questions, not when it merely assigns a label that looks convincing.

**After listening: Read the coverage next to error.** Take a prepared comparison with nineteen correct and one incorrect English auto-routes, and two incorrect Polish auto-routes plus two Polish cases held for review. Calculate the accepted-error rate separately for each language and the manual coverage. A combined accuracy score hides the smaller group. Ten prepared policy and metric assertions passed; these inputs are not calibrated predictions, actual classifier performance or production thresholds.

### Paper exercise: replay the manual review queue
{: #replay-manual-review-capacity}

The [selective prediction research]({{ page.source_links[3].url }}) motivates comparing accepted risk and coverage. The local exercise below adds a separate service-capacity constraint. It is a deterministic queue replay with eight prepared tickets, not a trained classifier, an estimate of customer resolution time or a production staffing recommendation. Both policies use the same arrivals and known first-owner assessment. For this example, the narrower policy defers two additional incorrect automatic routes and one other route. Reviewers are identical, initially free, continuously available, and use first-in, first-out service. All manual reviews take three minutes; the deadline is completion within five minutes of arrival, inclusive. The replay follows every manual ticket to completion, even after the last intake. A correct first-owner review is assumed for manual cases; that assumption must be verified in a real service.

Save as `routing_capacity.py` and run `python3 routing_capacity.py`. Compare accepted errors (wrong automatic assignments out of automatic assignments), manual completions after the deadline, and total reviewer minutes. When no case is automatically assigned, the accepted-error rate is undefined, not zero. The queue model intentionally does not include the cost of recovering wrong automatic assignments, reviewer skill differences, existing work, interruptions or priorities.

~~~python
from fractions import Fraction
from heapq import heapify, heappop, heappush

# ID, arrival minute, wrong if assigned automatically.
CASES = tuple((i, i, i in {2, 5}) for i in range(8))
WIDER = {1, 4, 7}          # checked manually
NARROWER = {0, 1, 2, 4, 5, 7}


def replay(cases, manual_ids, reviewers, review_minutes=3, deadline=5):
    if reviewers < 1 or review_minutes < 1 or deadline < 0:
        raise ValueError("invalid review capacity or deadline")
    ids = [case[0] for case in cases]
    if len(ids) != len(set(ids)) or not manual_ids <= set(ids):
        raise ValueError("unknown or duplicate case identity")
    free = [0] * reviewers
    heapify(free)
    completions = []
    automatically_routed = wrong = 0
    for case_id, arrival, wrong_if_auto in sorted(cases, key=lambda c: (c[1], c[0])):
        if case_id not in manual_ids:
            automatically_routed += 1
            wrong += int(wrong_if_auto)
            continue
        start = max(arrival, heappop(free))
        finish = start + review_minutes
        heappush(free, finish)
        completions.append((case_id, start, finish, finish - arrival))
    return {
        "auto": automatically_routed,
        "wrong": wrong,
        "accepted_error": Fraction(wrong, automatically_routed) if automatically_routed else None,
        "late_reviews": sum(row[3] > deadline for row in completions),
        "review_minutes": len(completions) * review_minutes,
        "trace": tuple(completions),
    }


wide = replay(CASES, WIDER, 1)
narrow = replay(CASES, NARROWER, 1)
staffed = replay(CASES, NARROWER, 2)
assert (wide["auto"], wide["wrong"], wide["accepted_error"]) == (5, 2, Fraction(2, 5))
assert (wide["late_reviews"], wide["review_minutes"]) == (0, 9)
assert wide["trace"] == ((1, 1, 4, 3), (4, 4, 7, 3), (7, 7, 10, 3))
assert (narrow["auto"], narrow["wrong"], narrow["accepted_error"]) == (2, 0, Fraction(0, 1))
assert (narrow["late_reviews"], narrow["review_minutes"]) == (4, 18)
assert tuple(row[3] for row in narrow["trace"]) == (3, 5, 7, 8, 10, 11)
assert (staffed["auto"], staffed["wrong"], staffed["late_reviews"], staffed["review_minutes"]) == (2, 0, 0, 18)
assert tuple(row[3] for row in staffed["trace"]) == (3, 3, 4, 3, 4, 3)
assert replay(CASES, set(range(8)), 1)["accepted_error"] is None
assert replay(CASES, set(), 1)["trace"] == ()
assert replay(tuple(reversed(CASES)), NARROWER, 1) == narrow
print("11 routing-capacity checks passed")
~~~

<figure>
  <img src="/assets/img/articles/ticket-routing-review-capacity.svg" width="340" height="442" loading="lazy" decoding="async" alt="Wider policy: five auto-routes, two wrong; three manual reviews, zero late, nine reviewer minutes. Narrower with one dispatcher: two auto-routes, zero wrong; six manual, four late, eighteen reviewer minutes. Narrower with two dispatchers: two auto-routes, zero wrong; six manual, zero late, eighteen reviewer minutes. All are prepared calculations, not measured service performance.">
  <figcaption>Same arrivals, different review demand. Changing staffing can reduce manual delay without changing the classifier or the total reviewer time required by a given set of manual reviews.</figcaption>
</figure>

The wider policy accepts five out of eight and makes two incorrect assignments. The narrower policy accepts two out of eight, with no incorrect assignment in this fixture. With one dispatcher, four manual reviews are late; with two, none is late. The accepted-error calculation is unchanged by staffing. The manual work is still eighteen reviewer minutes in both narrower scenarios, even though the second can finish it sooner. The example does not compare total service costs: rework from incorrect automatic routes and the expense of additional staffing would need their own evidence. In a pilot, use actual arrival traces and reviewer availability, preserve unfinished cases, and agree the deadline and action for cases exceeding it. Do not use these sample counts as a real staffing or model-quality claim.

## Update log

- **30 December 2026:** Added a comparison of selective routing, manual review capacity and completion deadlines, with a checked replay and accessible visual.
- **24 December 2026:** Expanded narrated multilingual routing, label quality, baseline comparison, selective coverage, and accountable ownership.
