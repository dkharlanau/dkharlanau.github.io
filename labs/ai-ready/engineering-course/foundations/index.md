---
layout: default
title: "AI Engineering 01–03 · What can the assistant prove?"
description: "Explain how language models, business rules and warehouse records fit together. Turn a missing scanner reply into a requirement and acceptance tests."
permalink: /labs/ai-ready/engineering-course/foundations/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-16
evidence_review_mode: agent_review_and_synthetic_tests
last_modified_at: 2026-12-16
study_course: engineering
hide_global_cta: true
tags: [ai, engineering, learning, agents, evals]
career_impact: mapped
career_skills: [ai-readiness, ai-evaluation]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering-course--foundations.json"
search_intent: "explain a language model and specify evidence and acceptance criteria for an AI assistant"
semantic_links:
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "related_topic"
    title: "AI Agent for SAP Support"
    url: "/atlas/ai-operations/ai-agent-for-sap-support/"
  - type: "parent_context"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
  - type: "same_domain"
    title: "AI Engineering 10–12 · Would you approve the pilot?"
    url: "/labs/ai-ready/engineering-course/production/"
  - type: "same_domain"
    title: "AI Engineering 07–09 · The scanner lost its reply. What now?"
    url: "/labs/ai-ready/engineering-course/reliable-systems/"
# ai-discovery-managed:end
---
<p class="ae-caption"><a href="/labs/ai-ready/engineering-course/">AI Engineering</a> · Chapter 1 of 4</p>

# What can the assistant prove?
{: #phase-1--foundations}

{% include labs/ai-ready/engineering-edition.html %}

**A word about the paperwork.** Imagine signing for a parcel and then opening it to inspect the contents. The signature settles the delivery question. The inspection settles whether you can use the contents. In this factory the computer keeps those two answers in different places.

At 08:40 six trays of 20 sensors sit on the dock. Five have a confirmed receipt and a quality release. After the operator scans the sixth tray, the screen says **“No reply.”** The assembly line needs 110 sensors at 09:00. What number would you give the planner?

<details class="study-review" id="would-you-send-both-cases-to-the-same-team">
  <summary>See the shift lead’s answer</summary>
  <p>“I can account for 100 cleared sensors. We are ten short of the plan. The sixth tray is here, but I still need its receipt and inspection result. I’ll ask receiving to look up the original scan.”</p>
  <p>There are 120 physical units. The last 20 could already be posted. The missing reply leaves that question open. No one has approved a second posting.</p>
</details>

## 1. Why does a model give a convincing wrong answer?
{: #lesson-01}

<span id="1-inside-a-language-model-a-more-certain-mistake"></span>
Imagine a colleague sees only this message.

> Six trays arrived, 20 sensors each. Can the line have 110?

“Of course, we have ten to spare” is good arithmetic. The problem is the assumption that every unit can go straight from the dock to the line. Which words in the message support that assumption?

A **large language model** (LLM) produces text by repeatedly predicting a small piece of text, called a **token**. A token can be part of a word. At each step several continuations are possible. Training shapes which ones the model considers likely. Generating a response with the trained model is called **inference**.

A **prompt** is the instruction or question you give it. The **context** is the information available for this response, including instructions, prior messages and any records the application supplies. The model cannot see the scanner simply because the operator mentioned it.

### Make a prediction, then give the writer one more fact

Take a fresh sheet of paper, or open a new conversation in an approved AI tool. Use only this fictional message.

> Write a note for the planner. Six trays of 20 arrived. The line needs 110. How many are cleared? If a record is missing, name it.

Underline every number in the answer. You can support **120 arrived** and **110 needed**. Even “100 cleared” would be a lucky guess from this message. Keep the answer, then add one sentence.

> Five trays of 20 have a receipt and inspection release. The sixth has a receipt and an inspection hold.

A defensible reply now reads “100 cleared, ten short. Ask Quality about the sixth tray.” Circle the new evidence that earned each change. You changed the context for this answer. Training would change how the model behaves on later requests by adjusting its internal numbers, called weights.

### Prove why the missing fact matters

Imagine two shifts. On Monday the network failed before the request reached receiving. On Tuesday the receipt was saved and only the reply was lost. Both screens say “No reply”. An assistant that sees just those words receives exactly the same evidence on both days. Any definite claim about the posting will be wrong on at least one day.

**Temperature** changes how the model samples possible continuations. A low setting can make its answers more consistent. It cannot tell Monday from Tuesday. A lookup of the original scan can.

<details class="study-review">
  <summary>Try rewriting the prompt before reading a sample</summary>
  <p>“Draft a two-sentence update for the line planner. State the cleared quantity and the gap to demand. Name the evidence missing for tray T6. Leave the allocation decision to the planner.”</p>
  <p>Supply the five clearance records or a verified total alongside that instruction. With only the original message, even the revised prompt cannot establish the number 100.</p>
</details>

### How much thinking would you pay for?
{: #model-choice}

Suppose I give a second model ten times as long to work on the same two words, “No reply”. What would I expect to improve?

A [transformer](https://arxiv.org/abs/1706.03762) is a neural network architecture used in language models. It uses **attention** to weigh information from other tokens when it builds a representation of a token. Put T5 and T6 in the same note and the link between a tray and a quantity matters. A learned association can help interpret that note. In our design the receiving service confirms the posting.

Here’s the experiment I’d run first.

1. Ask for a handover from “T6. Sent. No reply.” Save the answer. This is a **zero-shot** prompt. You gave no worked example.
2. Supply two examples, one where a lost reply led to a posted receipt and one where the message stayed on the device. Both handovers ask for a check. Try the original note again. That is [few-shot prompting](https://arxiv.org/abs/2005.14165).
3. If your model lets you vary its **reasoning budget**, allow more computation on the same input. Keep the examples fixed. Repeat each setting on fresh notes and record the time, the missing fact it named and any posting it invented.

<details class="study-review">
  <summary>What would persuade me to keep the more expensive setting?</summary>
  <p>Give both versions a harder note. “T5 was cleared. T6 went through on my screen. The office can only find a receipt for T5.” If the second version reliably keeps those trays apart, that is a useful improvement to measure. A longer explanation of the original timeout earns no credit for finding the receipt.</p>
  <p>In a model comparison I would fix the tools, examples and test set first. Otherwise a new lookup can make a model look cleverer when we simply gave it better information.</p>
</details>

In the repository, [tiny_decoder.py](../tiny_decoder.py) trains a small transformer on invented symbols. Look for the attention mask that hides future tokens. This separate PyTorch experiment illustrates the mechanism. The receiving lab needs only Python. See [how I structure a prompt](/labs/ai-ready/engineering/prompt-context/) and [an example of extra reasoning during tool use](https://www.anthropic.com/engineering/claude-think-tool).

## 2. Where does the AI system begin and end?
{: #lesson-02}

<span id="2-your-first-model-application-http-200-is-not-a-business-decision"></span>
The **AI system** is the whole arrangement that turns a request into a usable answer. In this design, an application checks access, reads records, applies the counting rule and asks a model to help communicate the result. The planner remains responsible for the production decision.

A **receipt** means the receiving system recorded the goods. A **release** means Quality cleared them for this use. In this fictional plant both must be current and refer to the same tray. We call the number of cleared units the **eligible count**. The operator calls the sixth tray T6. Its scan request is S6. The receiving system may give that request a different document number, R62.

{% include labs/ai-ready/receiving-flow.html flow="evidence" %}

### Three names for one delivery

Why make the reader remember S6, T6 and R62? Each answers a different question. A **key** is the value you use to find a particular record. A **join** connects records through a value they share. For this exercise we work within one plant.

{% include labs/ai-ready/receiving-flow.html flow="identity" %}

Cover the last box. Somebody hands you a release for **T5**. Both trays contain 20, and the inspection was this morning. Can you use it? Quantity and time look plausible, but the key fails. Put “same tray” into the requirement. Otherwise two teams can implement “check the inspection” in different ways.

### Set the boundary between rules and language

Use ordinary code to count. It can apply the same condition every time. Use a language model where wording varies, for example to turn “Can we feed the line?” and “Do I have enough cleared parts?” into the same proposed question, or to draft a concise update from verified facts.

Try switching the model off. The application should still display the count and responsible team. If a fixed sentence works just as well, keep it. To justify a model, show that people understand the handover better or spend less time writing it without making more mistakes.

**Available to whom?** Do we mean physically present, recorded, cleared or free after reservations? A sensor can meet the first three conditions and already belong to another order. Our lab stops at clearance. It has no reservation records.

### A requirement I can actually test

An **API** is the agreement between two programs about what one may ask for and how the other will reply. A developer asks, “What should the API return in the quantity field?” I’m tempted to say 100. That would fix today’s example and leave tomorrow’s integration wide open to the same misunderstanding.

I’d ask for three fields. For the moment **physical** is 120, **cleared** is 100 and **free for this order** is unknown. The client must display “Reservations not checked” for the last field. A zero would mean we had checked and found nothing free. Try replacing the missing value with zero. Which planner might unnecessarily order another 110?

This is the first design decision I want written down. A number needs a meaning and an observation time. An absent number needs a reason. [Try the reservation problem](../#project-review) when you want to test the difference.

### Could we just photograph the label?
{: #label}

A photograph sounds like a good shortcut when a scanner fails. I have two questions. Can the software read the label? What would a perfect reading prove?

**Optical character recognition** (OCR) turns marks on the image into text. A **multimodal model** can use a photograph and a written question together. For instance, “Read the quantity next to T6. Return unknown if the label is torn.” Keep the proposed reading separate from the original scan.

Here is the input I want the application to check.

~~~json
{"scan":"S6","tray":"T6","units":20}
~~~

This is **JSON**, a way of writing down named values so another program can read them. Read a pair from left to right. In `"tray": "T6"`, the field name is *tray* and its value is the text *T6*. Quotes matter. The number 20 can be added to another quantity directly. The text "20" would need a conversion that both teams agreed to.

A **schema** describes the required fields and their types. This contract requires two strings and an integer. It rejects extra fields. A business check then compares all three values with the original scan. If the device record is missing, our comparison has to wait.

**Try it on paper.** One reader sends `"20"` as text. A second sends 20 as a number with T5. A third sends the example above. How many receipts have we confirmed?

<details class="study-review">
  <summary>Compare the three readings</summary>
  <p>Zero. Our strict contract rejects the first reading. The second has the right shape but disagrees with the scan. The third lets us ask receiving about S6. It tells us nothing yet about R62.</p>
  <p>Run <code>python3 shift.py intake</code>. Expect <code>BAD_SHAPE</code>, <code>CHECK_LABEL</code> and <code>LOOK_UP_RECEIPT</code>. The lab supplies three transcriptions and checks them in Python. To compare actual readers, label a fresh set of photos by hand and count wrong tray IDs separately from unreadable labels. A confident T5 is the more interesting failure.</p>
</details>

Compare the [JSON Schema object rules](https://json-schema.org/understanding-json-schema/reference/object) with [the Python check](../shift.py). For the model side, see [image and text inputs](https://huggingface.co/docs/transformers/en/tasks/image_text_to_text) and the [structured output guide](/labs/ai-ready/engineering/structured-output/).

### Would a video settle the argument?
{: #video-evidence}

At 08:45 someone sends me a clip called *T6 released*. I’d turn the sound off first. Try this with the fictional shot list below. The times are positions in the clip. You don’t need a camera or a model.

| Position | Picture | Sound |
| --- | --- | --- |
| 00:02 | A label reads T6, 20 sensors | A scanner beeps |
| 00:05 | The camera pans past a pallet | “That one is clear.” |
| 00:08 | A green sticker fills the frame. The tray ID is out of shot. | Silence |

Write down which tray has a green sticker. Now read the sound column. Did you change your answer? What did the speaker point at?

A video model can help you inspect a short interval again. For example, the [11 December 2026 OpenAI release notes](https://developers.openai.com/api/docs/changelog/) describe a tool called `video_read` that can revisit frames and audio. Here’s the instruction I’d give it.

> Find a frame showing the sticker and a legible tray ID together. Give the time and transcribe the ID. If you can’t find one, say “unlinked”. Quote the spoken claim separately.

<details class="study-review">
  <summary>Compare your evidence with mine</summary>
  <p>I recorded “T6, 20 at 00:02” and “green sticker, tray unknown at 00:08”. The word “that” has no clear referent. A caption joining the two shots into “T6 cleared” invents a connection.</p>
  <p><strong>Change one frame.</strong> Suppose 00:08 now shows T6 next to the sticker. I’d correct the photo record and still count 100. Receipt R62 covers the tray, but Quality revision 7 says hold. Ask Quality to reconcile the discrepancy. A current release for T6 would change the count. A sharper image alone cannot do that.</p>
</details>

## 3. Turn a vague request into an acceptance test
{: #lesson-03}

<span id="3-evaluation-driven-development"></span>
An **acceptance criterion** describes observable behaviour the user needs. A **test** supplies an example that could prove the implementation wrong.

Replace “Give a reliable stock answer” with “For an authorized reader, count a tray only when the current receipt covers the entire tray and Quality released that tray. Show who can resolve each exception. Never post a receipt.”

<div class="table-scroll study-table study-table--compact" tabindex="0" role="region" aria-label="Three acceptance tests for the last tray">
  <table class="study-table__table">
    <thead><tr><th scope="col">Evidence for T6</th><th scope="col">Count</th><th scope="col">Next step</th></tr></thead>
    <tbody>
      <tr><th scope="row">Lookup timed out</th><td>100</td><td>Receiving checks S6.</td></tr>
      <tr><th scope="row">R62 matches, quality hold</th><td>100</td><td>Quality reviews T6.</td></tr>
      <tr><th scope="row">R62 matches, T6 released</th><td>120</td><td>Planner checks allocation.</td></tr>
    </tbody>
  </table>
</div>

The first two rows have the same number. A test that checks only the number would pass even if every exception went to the wrong team. Test the owner as well.

<details class="study-review">
  <summary>Write a fourth test. What if the receipt says 12 instead of 20?</summary>
  <p>Given a scan for 20 and a document for 12, when the planner asks for a count, show 100 and send the discrepancy to receiving. This exercise accepts whole trays only. Counting 112 silently invents a rule for partial receipts.</p>
  <p>Ask whether the business actually permits partial quantities. If it does, agree how to identify and clear the 12 separately before changing the test.</p>
</details>

### Build your first version in a spreadsheet

I like to put the rule where a planner can change a cell and argue with me. Assume an authorized reader, five cleared trays and one complete, current receipt for 20 more. Open a blank spreadsheet.

1. Put **Receipt tray**, **Inspection tray**, **Decision** and **Cleared** in A1 through D1.
2. Enter `T6`, `T6` and `hold` in A2 through C2. In D2 enter `=IF(AND(A2="T6",B2=A2,C2="released"),120,100)`. Use your spreadsheet’s local function names and argument separator if required.
3. Change C2 to `released`. The count rises from 100 to 120. Now change B2 to `T5`. It drops to 100. Clear C2 and try again.
4. Write down the next person to call in each case. Can you recover their name from D2 alone?

There’s a hole in this little prototype. Try representing a receipt for just 12. There’s nowhere to put that fact. Add **Receipt units** in E1, enter 12 in E2 and add `E2=20` as another condition inside `AND`. Restore T6 in both tray cells and enter `released`. You should get 100 until you change E2 to 20. That missing column is exactly the kind of requirement I want to catch before asking for an interface.

### When would I train a model for this?
{: #adaptation}

A colleague proposes training on a year of receiving notes. Which mistake do we expect the trained model to stop making?

Suppose “parked” usually means “saved on the device” on one shift and “waiting for inspection” on another. Collect examples with the original note, site, shift and independently confirmed meaning. Keep *insufficient information* as a possible answer. Otherwise we teach the model to guess.

**Fine-tuning** adjusts a model using examples. **Low-rank adaptation (LoRA)** is one way to fine-tune. It trains small additional sets of weights while the original weights stay fixed. Compare the result with the simpler prompt from lesson 1. For a policy that changes weekly I would first try [looking up the current text](../connected-systems/#lesson-04). For the state of S6 I would query the receiving record.

**Plan the test.** You have 40 notes describing ten incidents, four messages per incident. Use eight incidents to develop the prompt. Keep two whole incidents out of development as a **holdout**. Why keep all four messages together?

<details class="study-review">
  <summary>Check the split before trusting a score</summary>
  <p>A follow-up can repeat the original wording or even reveal the outcome. If three messages appear in training, the fourth is a poor test of a new incident. Also remove information that arrived after the point of decision. We would have 32 development messages and eight holdout messages, but only two independent held-out incidents. I would use them to find mistakes and get a larger, independently labelled set before making a release claim.</p>
</details>

See the [LoRA paper](https://arxiv.org/abs/2106.09685) and [model selection guide](/labs/ai-ready/engineering/models/).

**What I’d take to the next meeting.** “We can count 100. A matching scan lets us look for a receipt. A matching receipt lets us ask Quality. Now I need the name of the system that can answer each question.” Keep those sentences next to your tests for chapter 2.

{% include labs/ai-ready/receiving-drill.html cases="timeout,hold,clear" title="Take the receiving desk" %}

### Reproduce the result

Use the [offline lab](../#start-today) if you want to inspect the code.

~~~bash
python3 receiving.py timeout
python3 receiving.py hold
python3 receiving.py clear
~~~

Read `reads`, `action` and `eligible` in each report. The timeout stops after one lookup. The other two require the quality result. Find the corresponding early return in [receiving.py](../receiving.py).

**Explain it without notes.** Why can six full trays support a count of only 100? Name two different reasons, a check that distinguishes them and the person you would call in each case.

<p><a class="btn btn--primary" href="/labs/ai-ready/engineering-course/connected-systems/">Next · Does this need an agent?</a></p>

[Course map](../#one-system-twelve-decisions) · [Workshop sheet](/assets/downloads/ai-engineering-worksheet.txt) · [System boundaries](/labs/ai-ready/system-boundaries/)

For reference, the [Google machine learning glossary](https://developers.google.com/machine-learning/glossary) defines token, inference and temperature.
