---
layout: solution-study
breadcrumb_label: Local archive digitisation
study_sections:
  - id: station
    label: Desktop station
  - id: architecture
    label: Systems and ownership
  - id: matching
    label: Matching flow
    exercise: true
  - id: control
    label: Quality check
  - id: study-title
    label: Practice questions
title: "From scanned inspection cards to an SAP equipment history"
description: "Build a local OCR review station with Tesseract and SQLite. Match scanned cards to an SAP equipment extract and keep the page behind each accepted field."
permalink: /labs/solution-architecture-bytes/archive-digitisation/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-24'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "From scanned inspection cards to an SAP equipment history architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - logistics-master-data
  - ai-evaluation
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-06-16"
  organisation: "UK government"
  kind: "Programme announcement"
  finding: "The government described making Extract available to planning authorities to turn legacy documents into usable data."
  question: "Can a maintenance team trace an equipment number back to the exact place it appeared on a scan?"
source_links:
  - title: "UK government · Extract and digitisation of planning documents"
    url: https://www.gov.uk/government/news/ai-tool-to-slash-planning-decision-times-as-government-accelerates-push-to-build-15-million-homes
  - title: "Tesseract · Scan quality and deskewing"
    url: https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html
  - title: "Tesseract · Tab-separated OCR output"
    url: https://tesseract-ocr.github.io/tessdoc/FAQ
related:
  - /labs/solution-architecture-bytes/local-document-review/
  - /labs/solution-architecture-bytes/engineering-drawings/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--archive-digitisation.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "A desktop review queue for files outside Microsoft 365"
    url: "/labs/solution-architecture-bytes/local-document-review/"
  - type: "related_topic"
    title: "Which drawing belongs on an SAP maintenance order?"
    url: "/labs/solution-architecture-bytes/engineering-drawings/"
# ai-discovery-managed:end
---
# From scanned inspection cards to an SAP equipment history

{% include labs/solution-byline.html %}

Separate what a document says from the business fact that you intend to create from it. Reading an old inspection card and linking it to a piece of equipment in SAP are two different decisions. An excellent transcription can still produce a wrong equipment history.
{: .journal-lead}

Imagine a maintenance team taking over a factory line. There are several boxes of inspection cards from the past twelve years. You can search current equipment in SAP, but if you want to know when the motor on line seven was last inspected, someone has to find the right box and read the cards. One of them contains an equipment reference that looks like E170. The final character could be the letter O rather than the number zero. Both references exist in the equipment list. Which history should we update?

The [UK announcement about Extract]({{ page.source_links[0].url }}) describes a government initiative to make historic planning records available as usable digital information. Our factory archive is a different case, but it raises an equally important question: after information has been extracted from a document, how can we establish which business object it belongs to? I would treat that question as a design requirement before choosing a recognition engine.

## Give the reviewer the original pixels
{: #station}

Let's begin with what the local desktop actually does. A scanner captures the paper as an image. A small application records the batch number, page position and file identity. We keep that first image unchanged and make a working copy for recognition. If a page is tilted, we can rotate the working copy. If the text is faint, we might adjust the contrast. We do not replace the original with whatever the image processing produced.

Optical character recognition, or OCR, converts parts of the image into text. For a local first version, I would try Tesseract on a managed workstation, paired with a small Python application. The application can read a directory of approved scans, call the recognition engine and show the resulting fields in a review interface. Store the workflow records in SQLite so the reviewer can close the application and return to the same page tomorrow. Keep the source files in an approved protected location and manage backups together with the index.

[Tesseract’s guidance on scan quality]({{ page.source_links[1].url }}) explains how poor alignment can disrupt the recognition of text. Its [documented TSV output](https://tesseract-ocr.github.io/tessdoc/Command-Line-Usage.html#tsv-output) (see also the [Tesseract FAQ]({{ page.source_links[2].url }})) contains text, coordinates and confidence values at different levels of the page. That gives us more than a plain text file. We can display a word and highlight where the recognition engine found it. Keep the processed image, the method used, its version and its transformation back to the original page. If we crop the top or rotate the image, the coordinates change. A box on the processed page cannot simply be drawn at the same position on the original.

The recognition engine might offer E170 with a high confidence value. That value describes a result from the engine, not a confirmed identity in the maintenance system. The number zero and the letter O have very similar shapes. A confidence of ninety-five is no proof of which physical machine was inspected. In the review interface, I would put the original crop directly beside the transcribed field. People should be able to see both without opening another application or looking through an entire scanned box.

It is worth asking whether we need a general vision model. If our cards use a consistent printed layout and fixed fields, a simple OCR pipeline with layout rules may be cheaper and easier to maintain. If the archive contains complex handwritten notes or varying layouts, compare another recognition approach on the same representative pages. Keep the human review decision independent of the engine. We can replace the reader later without rewriting what the business accepts as evidence.

## How do we connect a scan to equipment?
{: #architecture}

We have three separate records now. The scan register knows where the paper came from. The reading record describes what the engine found and what a reviewer accepted as text. The equipment link records which asset, if any, that text refers to. The SAP equipment master is the authority for the registered asset identity. The equipment owner is responsible for resolving unclear matches. Our archive should not create a new piece of equipment simply because it could not find a clear reference.

{% include labs/solution-architecture.html %}

For a local pilot, I would ask the SAP owner for an approved dated equipment extract. It should contain the equipment identifiers, serial identifiers if available, and the relevant historical relationships needed for the pilot, not a dump of every master data field. We should record the extraction time and the scope. If the extract has no history, we cannot honestly claim it proves where a machine was installed five years ago.

Consider the ambiguous card on page one hundred eighty-four. Our search finds two candidate equipment records, E170 and E17O. The card also mentions line seven. The equipment register tells us that E170 was installed on line seven in 2020, while E17O was installed there after a replacement in 2023. The card is dated 2021. That historical information supports the first candidate, but I would want corroboration from another distinguishing field, such as a serial reference, as well as the asset steward's review.

Now remove the date from the card. A current equipment listing still says E17O is installed on line seven. It does not tell us which machine the old card describes. Using the current location as a shortcut would attach the inspection to the newer machine. This is not a failure of OCR. It is a failure of the matching design.

I would make the matching output explicit: possible candidates, the evidence supporting each, what is missing, and a status such as linked or needs review. The interface must allow saving a valid transcription even when the equipment remains unresolved. Then the maintenance employee can still search by date, batch or text. We avoid creating pressure to choose a machine just to get the card out of the queue.

## Both readings pass the lookup
{: #matching}

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Card 184 · keep the reading and the equipment decision separate</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Scan desk</strong><span>Page 184</span><small>Register the original and batch position. Retain a separate corrected image for recognition.</small></li>
    <li><strong>Local OCR</strong><span>E170 or E17O</span><small>Store candidate text, page coordinates and engine version. Show the original crop beside the field.</small></li>
    <li><strong>Asset steward</strong><span>Two matches</span><small>Compare both records with the serial plate reference and the installation history on the inspection date.</small></li>
    <li><strong>Archive index</strong><span>Link or hold</span><small>Record the approved asset, evidence and reviewer. Keep ambiguous pages visible in the queue.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

The important part of the architecture is the decision boundary. Suppose a reviewer corrects a transcribed serial number. That new reading may change the equipment match, so an earlier approval cannot be copied forward automatically. Preserve the previous reading and its decision as history, but require a new review of the changed evidence. The same applies if the equipment snapshot changes or a previously unavailable installation record appears.

My preferred first integration is an exception and reviewed-link file, not an automatic posting to SAP. Each accepted row should contain the asset ID, scan identifier, the inspection date, the reviewed fields, the evidence reference and the review revision. The file goes to the asset steward. Before any later upload, verify that the referenced asset still exists, that the approval still applies to this revision and that the maintenance process permits importing historical inspections. The method might be an approved upload or an existing integration service; the exact supported interface depends on the system and the customer's rules. A scan is not authority to create an inspection result.

For the local implementation, separate the physical file from its batch entry. A file hash can help recognise the same scan being imported again. It cannot prove that a paper was scanned only once: a second scan of the same card may look different at the byte level. If the same page position comes back with different content, do not overwrite it silently. Flag the conflict for review. A missing page also stays missing even when the rest of the batch appears complete.

Maintain a manifest which states which pages are expected, which were captured, which have a reading and which have an approved equipment link. A single controlled database transaction can save a reading revision and its review state together. SQLite supports such transactions; see its [transaction documentation](https://www.sqlite.org/lang_transaction.html). This does not make an external image file part of the database transaction. Before recording a captured page, confirm the intended file is stored and identifiable. On restart reconcile the manifest against the files rather than assuming a successful insert proves every image has survived.

## What would make me stop the batch?
{: #control}

For a pilot I would select a small set of cards that cover the actual document variations. Include a clean or clearly identified card, an angled page, the two similar identifiers, a card from before an equipment replacement, a missing page, and a repeated import. Optional recognition scores can help order the review queue, but they must not decide the accepted equipment link. The pilot is only valuable if it preserves the distinction between evidence and conclusion. The maintenance supervisor owns pilot acceptance; technicians should see only reviewed records for their authorised area.

Test whether a second reviewer can reconstruct a match from the recorded page, the marked area of that image, the accepted text, the relevant dated equipment evidence and the approval record. Then change one fact, such as the date of installation, or remove the serial reference. The result should become ambiguous when the required evidence is absent. Deliberately interrupt the process between file capture and saving the result. After the application restarts, its report should name the missing or orphaned files rather than counting them as completed items.

Measure how many cards are searchable, how many have a verified link, how long the reviewer spends on accepted and held cards, and how many accepted links are wrong in an independently reviewed sample. Those measures tell us different things. A very accurate text engine can still misread a single equipment identifier. That one error can dominate the business risk. A pilot that creates a confident wrong link should stop for root cause analysis, even if the overall character score is impressive.

Keep the first station local and accessible only to the approved staff. A document might include employee names or historic maintenance notes. Local storage by itself does not implement access control. Use the organisation's permitted workstation, file permissions and retention rules, and do not send scans to third-party recognition services unless that use has been approved. If several people later need to review in parallel, a shared service with reliable task ownership could replace the desktop queue. We should earn that complexity by proving the first workflow useful.

Remember the three steps: capture, read, link. Capture preserves the evidence; reading makes the contents accessible; linking creates a business relationship. We can digitise a paper archive without pretending every document has been resolved. That is the architecture I would trust to build an equipment history gradually.

## After listening: separate the reading from the equipment link

Draw the three records and their connections: scan, accepted reading, equipment link. Use the two possible identifiers E170 and E17O. In the practice policy, a reviewed serial, the inspection date, a relevant dated installation record and the original crop must support one unique equipment candidate before a reviewer approves a link. How would your decision change if the date were absent, if both candidates shared the same serial, or if the equipment extract changed after approval?

For the file manifest, expect pages 184 and 185. Import the same file for page 184 twice, then import different bytes at that position. On restart assume the first file is missing and an unregistered page 186 is present. Keep the missing page, altered or missing file and unregistered page as separate exceptions; do not replace the original.

These are illustrative decision checks. They do not exercise Tesseract, a live scanner, coordinate mapping, SAP or physical archive records.

## Update log

- **24 December 2026:** Expanded the desktop digitisation architecture, distinguished dated asset identity from OCR confidence, and described review revisions and restart reconciliation.
