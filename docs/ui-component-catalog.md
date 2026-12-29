# UI Component Catalog

This catalog is the human-readable companion to config/ui-components.json.
The JSON registry is the machine contract. This document explains the design intent,
selection rules, markup expectations, examples, and limits that an AI coding agent
must understand before editing the visual layer.

## How to choose a component

Choose from the reader task, not from visual similarity.

| Reader task | Default component |
|---|---|
| Compare structured facts, fields, rules, or objects | study-table |
| Read common questions independently | page-faq |
| Enter a substantial Labs/research section | research-section-intro |
| State a scope or ownership distinction | boundary-note |
| Choose among peer destinations | route-list |
| Find a diagnostic by symptom | atlas-pathfinder |
| Inspect the evidence for a decision | search-passage |
| Choose among three to six peer destinations with similar weight | faceted-route-grid (candidate) |
| Remember and choose a compact skill family | skill-memory-grid (candidate) |
| Inspect provenance and evidence | source-register |
| Distinguish review history from updates in Atlas | atlas-provenance |
| Compare two or three concepts | comparison-group |
| Trace one SAP determination in depth | determination-detail |
| Offer secondary deep-dive links | context-links |
| Show a short ordered recall sequence | compact-sequence (candidate) |
| Summarize auditable hub content in a hero | hero-evidence-rail (candidate) |
| Remember one central rule or distinction inside prose | key-idea-highlight (candidate) |
| Share or cite the current page | site-share |

If the content does not fit, first change the information structure. Do not create
a new component merely because a page-specific selector is easier.

## Status model

- stable — approved default inside its declared scope.
- domain — approved inside one product/domain family.
- candidate — useful pattern still being evaluated.
- legacy — existing compatibility pattern; no new usages.
- deprecated — do not use; migrate when touched.

A candidate becomes stable or domain only after it has a real route, responsive
behavior, accessibility behavior, documentation, and registry validation.

## Shared readability floor

Meaningful body copy should normally be at least 17px. Metadata and compact labels
should normally be at least 14px. Interactive targets should be at least 44px where
practical. On mobile, preserve type size and change layout instead of shrinking text.

## study-table

Purpose: educational comparisons, field matrices, reference tables, and assessment
material.

Markup contract:

    <div class="table-scroll study-table" tabindex="0" role="region"
         aria-label="Meaningful table description">
      <table class="study-table__table">
        ...
      </table>
    </div>

Use semantic th elements. Wide tables scroll horizontally. Do not add a second
route-local table skin on top of this component. For compact lookups such as Business Partner roles, add .study-table--compact to the wrapper. Its code, purpose and scope columns can wrap within a phone viewport.

For longer comparisons, opt into `.study-table--stacked`. Keep native row and
column headers, explicit table roles for the block layout and a matching
`data-label` on every data cell. At viewport widths up to 48rem, the rows
stack with their labels; above that, preserve the normal table layout and
horizontal scrolling when needed.

Reference implementation:
/labs/enterprise-context/master-data/#high-leverage-fields

## page-faq

Purpose: independent questions with concise answers.

Use the shared include and data model:
_includes/page-faq.html + _data/page_faqs.yml.

Native details/summary is part of the contract. Do not replace it with custom
JavaScript disclosure behavior. The eyebrow is a compact editorial plaque, not an
uppercase micro-label. Question and answer text stay at reading size.

Reference implementation:
/services/sap-o2c-process-audit/

## research-section-intro

Purpose: keep eyebrow, section heading, and supporting paragraph together as one
reading unit on Labs and research pages. A Lab page header uses .lab-intro. Title, paragraphs and links flow vertically. Put additional reference fields in a native details element.

The heading is the primary signal. The eyebrow is secondary. Do not split the heading
and explanation into narrow columns simply to fill horizontal space.

Reference implementation:
/labs/enterprise-context/master-data/#sales-master-data-catalog

## boundary-note

Purpose: a short scope, ownership, or interpretation boundary.

Use it when one distinction prevents a likely conceptual mistake. It is not a warning
component and should remain visually quiet. If the content is a true warning or
status, use the semantic callout system instead.

Reference implementation:
/labs/enterprise-context/master-data/

## route-list

The reviewed directories at /atlas/diagnostics/ and /atlas/concepts/ pair a guide title
with its description. Stack these on narrow screens. The optional search field
filters the rendered links in place and announces the number of matches. Keep
the unfiltered list and its ItemList in the same order.

Purpose: navigation among peer destinations.

One row equals one destination. The row should contain enough information to choose
the route without adding a duplicate button. Do not use route lists for facts that
are not links.

Library and course directories use `.research-route-list--directory` with a linked title and an optional description. Use a semantic list with one destination per row. Dates and domain codes can help identify entries. A link title and its focus style supply the navigation cue. Use `--text-base` for the title and `--text-md` for a description up to 68ch wide.

Reference implementations include /research/ and /labs/enterprise-context/pricing/.

## faceted-route-grid

Status: candidate.

Purpose: present a small set of peer destinations as compact, clearly clickable
cards when a plain vertical route list feels too sparse. The silhouette is
hex-inspired, but the content remains ordinary readable text.

Use it for roughly three to six destinations with comparable importance and short
descriptions. The whole card is one link. Keep the title and description inside the
same anchor; do not add duplicate Read more buttons.

Do not use it for long paragraphs, dense comparison data, non-navigation facts, or
large inventories. For seven or more routes, prefer route-list or another denser
navigation pattern.

On wide screens the component uses two columns; an odd final card is centered. On
mobile it becomes one column without reducing text size. The faceted background is
decorative only, and hover or focus must not be the only signal that an item is a
link.

Reference implementation:
/skill-hub/architecture/

## skill-memory-grid

Status: candidate.

Purpose: turn a small skill family into a visual memory map without adding
illustrations. Each card uses one simple icon, a short memory cue, a title, and a
compact explanation. The icon is a mnemonic anchor; the text remains the source of
meaning.

Use it for roughly four to nine skills when remembering the structure matters as much
as opening the destination. Keep icons from the shared Material Symbols set so the
visual language stays consistent with the site. Use one icon per skill and one short
cue such as "Ask → clarify → verify" or "If → then → exception".

Do not use photographs, generated illustrations, decorative icon collections, or
different visual styles per card. Do not use this component for ordinary article
sections or for large inventories where scanning density matters more than memory.

The full card is one link. Icons and arrows are aria-hidden. On wide screens the
component uses three columns, then two, then one on mobile without shrinking reading
text.

Reference implementation:
/skill-hub/business-analysis/

## source-register

Purpose: compact source provenance for Enterprise Context pages.

Provider, source title, metadata, and action remain readable. The component may use
three columns on wide screens, two on medium screens, and one on mobile. Never
preserve the grid by shrinking meaningful text.

Reference implementation:
/labs/enterprise-context/shipping/

## comparison-group

Purpose: compare two or three conceptual alternatives.

Use only while every block remains comfortably readable. Paragraph-heavy concepts
wrap into fewer columns. If the content becomes a dense matrix, use a study table.
If it becomes a sequence, use a process or sequence component.

Reference implementations include /research/ and /labs/enterprise-context/pricing/.

## determination-detail

Purpose: explain one SAP determination as a technical record.

Use for inputs, rule logic, output, evidence, failure modes, or diagnostic detail
that belong to one determination. It is not a generic card.

Reference implementation:
/labs/enterprise-context/credit/

## context-links

The shared related reading list pairs each topic with a plain-language label from
`_data/relation_labels.yml`. Keep the linked title as the primary text. The label
moves above its title on narrow screens. Preserve link order from the source.
On a full-width canvas, inset this list by the reading gutter. Check the last
link above the share panel as well as the beginning of the article.

Purpose: secondary internal deep dives.

Use for a small set of related links after the explanation. If route choice is the
primary task, use route-list instead.

Reference implementation:
/labs/enterprise-context/master-data/#master-data-deep-dives

## compact-sequence

Status: candidate.

Use an ordered list for steps that depend on each other and an unordered list
for alternative checks or concepts. Each item holds its heading and explanation.
Native markers keep the number beside the action at any viewport width.

Reference implementation:
/labs/enterprise-context/master-data/#master-data-o2c

## hero-evidence-rail

Status: candidate.

Purpose: summarize a hub's auditable content inventory inside the hero without
turning the page into a KPI dashboard. It is for facts about the material itself,
such as working skills, deliverables, reusable templates, or explicit decision rules.

Markup contract:

    <dl class="hero-evidence-rail" aria-label="Content inventory">
      <div>
        <dt>Working skills</dt>
        <dd><strong>6</strong><span>Short supporting context</span></dd>
      </div>
    </dl>

Use only numbers that can be derived from the current public content. Keep the title
and lead dominant. The rail uses hairline separators and normal reading colors; it
must not gain card backgrounds, score rings, progress states, or performance framing.
On medium screens it becomes two columns and on narrow mobile it becomes one column.

Reference implementation:
/skill-hub/integration-architecture/

## key-idea-highlight

Status: candidate.

Purpose: give one central rule, distinction, or decision a quiet inline emphasis
inside normal prose. It is for memory and scanning, not for status.

Markup contract:

    <mark class="key-idea">The distinction the reader should retain.</mark>

Use only short phrases or sentences. Keep the surrounding paragraph as ordinary prose.
Do not highlight most of a paragraph, repeat the pattern on every list item, or use it
for warnings, compliance states, or verification. Multi-line highlights wrap naturally
and keep the same soft cobalt selection treatment on each line.

Reference implementation:
/skill-hub/architecture/capability-mapping-working-skill/

## atlas-provenance

For verified Atlas pages with matching authorship, link the author name in the
header. Keep the CV link with the full attribution after the explanation.

Purpose: show a reviewed knowledge page's status and its recorded update date
without presenting the update as a new human review. The shared Atlas status and
trust includes own the labels. Modification dates use the same precedence as
article JSON-LD; review dates come only from explicit review metadata. Omit an
unknown date rather than substituting another kind of date. The independent research
disclosure points readers to sources without claiming that every fact was verified.

An Atlas or scenario article leads with its title and a brief status. Sources and scope follow the explanation in a native disclosure. A compact byline links to the author. Status remains text, and dates use semantic `time` elements. The metadata row wraps
on small screens. An update after the recorded review does not imply that the new
content has been human reviewed.

Reference implementation:
/atlas/ai-operations/ai-agent-for-sap-support/

## site-share

Header search and share actions use inline outline icons with visible labels.
Icons stay hidden from assistive technology and work without remote fonts.

Purpose: provide standard share, copy-link, citation, email, and lightweight
feedback actions without depending on the width of the current route canvas.

Use the shared include _includes/site-share-widget.html. The component owns its own
centered width, neutral surface, 44px actions and spacing before the footer. Copy link uses the shared blue accent. On narrow screens actions wrap below the heading. Route CSS
must not stretch it to the viewport edge or create a second share treatment.

Reference implementation:
/blog/

## Component ownership

- Global editorial components: assets/css/components.css.
- Site share utility: assets/css/layout.css and _includes/site-share-widget.html.
- FAQ: assets/page-faq.css and _includes/page-faq.html.
- Research/Labs composition: assets/research-canvas.css.
- Enterprise Context domain components: assets/enterprise-context-polish.css.
- Route-specific CSS may own genuinely unique subject visuals, not a second version
  of a table, FAQ, source list, heading block, or comparison component.

Because Enterprise Context polish loads after the global component layer, a domain
selector can override a global component. When one component should own the final
visual behavior, remove the competing rule or explicitly carve out the shared
component. Do not solve cascade conflicts by continuously increasing selector
specificity.

## New component lifecycle

1. Write the reader task in one sentence.
2. Confirm that no stable or domain component fits after content restructuring.
3. Add the new pattern as candidate.
4. Put reusable CSS in the correct shared or domain owner layer.
5. Use semantic HTML and define keyboard/focus behavior.
6. Define mobile behavior without reducing the readability floor.
7. Add a real source route.
8. Add the component to config/ui-components.json.
9. Document it here.
10. Run python3 scripts/validate_ui_components.py and the normal site build.
11. Promote only after the rendered component has been reviewed.

## Anti-patterns

Do not add route-local table skins, decorative cards around normal prose, uppercase
decorative micro-labels, tiny source metadata, dense three-column paragraph layouts,
duplicate Open or Read more actions, or repeated rules that fragment one explanation.
These are information-design problems, not styling opportunities.

## agent-connection

The setup guide offers a downloadable Markdown skill map and JSON catalog.
Keep the downloads separate from the prompt and the local MCP instructions.

Status: candidate.

Purpose: let readers give the site's public sources to their own agent. Reuse
`_includes/agent-connection.html` on the machine hub. The native
disclosure keeps the prompt inspectable without filling the landing page with
configuration. A shared `data-copy-target` action copies it; `data-copy-status`
points to a live region. Clipboard failure opens and selects the prompt for manual
copying. Actions have 44px targets and wrap on mobile.

The machine hub explains web retrieval and local stdio MCP separately. Do not
present the static site as a hosted MCP endpoint. Preserve review and retrieval
eligibility when describing public sources.

Owner: `assets/agent-connection.css`; copy behavior: `assets/lab-toolkit.js`.
Reference route: `/machine/#agent-setup`. The guide target keeps a header
offset for fragment navigation; its secondary link opens the technical sources
on the same page.

## search-filters

Status: candidate.

Purpose: narrow results by content area. Reuse `.search-canvas__filters` on
`/search/`; native buttons expose `aria-pressed`, the active state has a visible
border, and the live status announces the result count. Labels use the reading
UI scale, targets are at least 44px high, and the row wraps on mobile.
Owner: `assets/search-canvas.css`; behavior: `search/index.md`.
Legacy `/services/` results are labeled Practice without changing their URLs.

Show up to twelve matches at a time. Keep the filter active when the reader
requests more results and move focus to the first new link.

## atlas-pathfinder

Status: candidate.

Reuse `_includes/knowledge-task-paths.html` for the same diagnostic paths in the
Library, Atlas and Skill Hub. Supply a distinct scope for stable fragment links.
The anchor list and all methods work before `assets/product-system.js` adds tabs.
Arrow keys, Home and End move focus and select the corresponding method.
`assets/css/layout.css` keeps targets at least 44px tall, wraps the labels and
leaves room above the linked heading. Example at `/knowledge/#knowledge-task-paths`.

## decision-desk

Candidate at [/ask/](/ask/). The question, provisional response and passages share
one reading column. Each reference opens a native disclosure and moves keyboard
focus to it. Suggested questions stack after the main task on a phone. Preserve
the distinction between an article quotation, a guided case, a local model draft
and an unresolved question. Keep ordinary search and the cases reachable on failure.

## search-passage

Status: candidate.

At `/search/?q=Who+should+approve+a+refund%3F`, `search/index.md` displays one
quotation with its linked source in a figure. Keep the follow-up question
outside the quotation. The optional assistant prompt reuses the agent-connection
disclosure and copy control. Keep a single reading column in `assets/search-canvas.css`.
If the index is unavailable or several decisions match, ordinary search still works.

## prototype-review

Candidate at [/labs/from-electronics-to-product/agent/](/labs/from-electronics-to-product/agent/).
The brief and its current findings sit side by side on wide screens. On a phone
the findings follow the form and the review action moves focus to the result.
Use the existing documentation contract editor field layout, shared buttons and
callouts, stacked study table and agent connection copy fallback. The route owns
only the layout for comparison and kit selection.

Keep unknowns distinct from zero, remove stale exports on invalid input and
preserve a manual path if the script or board data is unavailable. Inputs and
the optional comparison stay in the current tab until the reader exports a file
or copies the review. The result never authorises wiring or product release.

## documentation-contract-editor

Status: candidate.

The `/lab/documentation-contracts/` research tool lets a reader edit a bounded JSON
record, compile Markdown and task context, and inspect simulated evidence changes.
It reuses `study-table`, shared buttons, callouts and article typography. The route
CSS owns only editor layout and control sizing. Native labels, disclosures, keyboard
focus and text status messages remain available. At narrow widths the controls stack
without reducing text size; long source text wraps inside a scrolling region.

The tool rejects unknown fields rather than silently dropping them. A context that
exceeds the byte budget returns an explicit insufficient-budget result. No model or
live source is connected, and matching declared fields does not establish runtime
correctness. This is an authoring experiment, not a production policy editor.

## study-comparison

Status: candidate.

Use a comparison to hold the outcome fixed while changing one observation,
or to show how much of a request a different assumption covers. Set
`study_example.comparison` to true. Mark an introductory paragraph with
`data-study-compare` and a `data-question`. Its following siblings up to the
next heading contain the named `data-case` rows or answer disclosures.
The shared include gives the anchor a `study-comparison-heading` class.
Check a direct link from Ask on a fresh load as well as in-page navigation.
Write a complete finding that makes sense without the highlighted label.
Quote time and number labels in YAML, including times with a leading zero.
Run `scripts/site study` on the production build. It compares the rendered
choices and findings with their source in order. A clock label such as
`"09:02"` can otherwise turn into a number during publication.

* `trace` uses pipe-separated `data-stages`. A case has a zero-based
  `data-at` and a short `data-finding`. Use `?` when the position is unknown.
* `measure` animates one non-negative integer `data-value` against a constant
  `data-max`. Specify the common `data-unit` and state the arithmetic in prose.
  The scale starts at zero. A position on this scale need not be a target.
  For a partition, set `remainder` on the example. The shared include emits
  `data-remainder` and the striped part represents the total minus the solid
  part. Both labels must count the same population in the same units.
  Keep the total fixed between cases. Never infer missing observations
  from a partial count. See the warehouse productivity example.
  For up to four named items, use `members` with short unique labels separated
  by pipes. Each label sits under its share of the bar. Only use this when
  the first N items have the first outcome and all remaining items have the
  second. Name the affected items in each finding for readers using text
  alone. See the [OData batch example](/atlas/diagnostics/sap-odata-service-diagnostics/#odata-change-sets).
  For a fixed comparison instead, set `benchmark` to a positive value on the
  scale and `benchmark_label` to a short name such as “Before”. The labelled
  tick stays still while the bar moves. The freight example compares the cost
  of each shift with the old cost. Never combine this tick with a partition.
* `quantity` uses the request in the paragraph's `data` element. The ATP
  example adds `data-later` to `data-early` for the cumulative day 10 result.
  Keep the days and units consistent with the static table.
* `limit` reads the age in minutes from the preceding evidence figure's
  `data` element. Each case supplies its team's `data-limit` in minutes.

The article owns the facts and the accessible fallback. Keep controls optional,
use a distinct label for each choice and preserve simultaneous answer disclosures.
On phones, reserve extra scroll space after a focused answer question. The
enhancement reveals its first line when opened by keyboard, without moving
focus or closing another answer. Without JavaScript, native keyboard
scrolling must reach the answer while both disclosures remain open.
The shared include prints the case and its stage or quantity inside each
disclosure, including the remainder or reference where applicable.
Check the outputs against the static evidence with
`node tests/study_comparison.browser.mjs _site` before publication.

## atlas-process-map

Status: candidate.

Use a captioned figure with an ordered list when a reader needs to follow one
process. Each step pairs a strong action name and an object with the evidence
needed at that handoff. The component uses the figure width to decide whether
evidence fits beside the step. On phones it follows the object. Keep steps in
source order and reserve the connector for sequential relationships.
At figure widths through 30rem, align the number with the title and let both
the object and evidence use the whole line below. A divider separates steps.
Remove inherited list indentation. Follow the [mobile reading width rules](editorial-design-system.md#mobile-reading-width).

Reference implementation:
/atlas/maps/procure-to-pay-map/

For a backward calculation see [Shipping](/labs/enterprise-context/shipping/#shipping-date-for-atp).
Set `study_example.backward_clock: true` in front matter and add
`data-backward-clock` to the figure. Start each step title with a plain
`<time>HH:MM</time>` and put the reason for the deduction in the adjacent
`span`. Use strictly decreasing times in one uninterrupted working day.
The clock derives distances and minute differences from these values. On very
narrow phones (up to 23rem), leave extra space for the endpoint labels; do not
compress the tick labels or hide a distinct time just to fit the rail.
Leave branches, calendar exceptions and overnight calculations in the text.
The complete ordered list remains available in print and without JavaScript.
Run `node tests/backward_clock.browser.mjs _site` on the built example.

The AI Engineering chapters project the ordered steps in
`_data/labs/receiving_flows.yml` through `labs/ai-ready/receiving-flow.html`.
Each figure follows a single run. Alternative outcomes belong in the exercise.

## receiving-drill

Status: candidate.

Use this exercise for the AI Engineering receiving case. One decision has two
independent answers, the count a caller may see and the next action. Generate
the examples from the Python lab with `python3 scripts/package_ai_course.py`.
Each chapter uses the relevant case IDs in reading order.

Keep the full observation outside the select. Short labelled controls wrap on
phones, and a polite status message explains the reasoning in text. Without
JavaScript, each example has a native disclosure with its worked answer.
No input is sent or saved.

Reference implementation:
/labs/ai-ready/engineering-course/foundations/#practice

## engineering-reader

Status: candidate.

The AI Engineering syllabus and reading outline both use the four chapters in
`_data/labs/engineering_program.yml`. The lesson link opens the question and
the second link opens a technique in the same lesson. Desktop navigation stays
beside the text. On narrow screens a disclosure keeps the headings visible.

The opening figure replays the Quality revisions used by the Python lab.
Six trays of twenty sensors remain in place while the last tray changes status.
Run `python3 scripts/package_ai_course.py` to update its observations.
The text gives both quantity and consequence for each time. Without scripting
the first observation and the link to the comparison remain available.

Reference implementation for the [shift and syllabus](/labs/ai-ready/engineering-course/).

## solution-study

Candidate for Solution Architecture Bytes. The `solution-study` layout puts a
four-level breadcrumb above a reading column. List short section labels and
existing heading IDs in `study_sections`. Keep the article in Markdown with
one H1. The index stays in the margin on wide screens. Below 64rem it uses a
native contents disclosure. All links work without JavaScript, which adds
the current section and closes the narrow menu after a jump.

Use `solution-architecture.html` for a component diagram with named connections
and the corresponding responsibility table. The Visual Workbench system-flow
uses adjacent stages and parallel endpoints. Keep each component ID in sync
with its project work. For the mobile receipt study reuse the existing
two-way flow and add only the table. The workshop brief reads the same markup.

Use `solution-byline.html` for the dated byline and a short glossary. Reading
time is an approximation based on 200 words per minute of visible study text.
Place `solution-choice.html` after the process trace. Each choice uses a
native disclosure and explains the circumstances that justify that action.
The paired study link follows the pilot. Keep the glossary, prompt and
responses under the study slug in `reading.yml`.

Reference implementation:
/labs/solution-architecture-bytes/offline-mobile-operations/

## mobile-flow

Candidate for a two-way warehouse integration. Use the Visual Workbench
`system-flow` contract in `_data/labs/solution_architecture/offline_mobile.json`.
The projection groups the two BTP services, keeps node positions stable on
wide screens and follows the chosen direction in document order. Nodes use
the subtitle for the outbound action and the description for the return.
The native radio group selects the view, and each disclosure lists the
actual edges and transferred data. Phones stack nodes in transfer order.

Reference implementation:
/labs/solution-architecture-bytes/offline-mobile-operations/#a-candidate-btp-architecture

## solution-library

Candidate for Solution Architecture Bytes. The collection reads the proposal
list from `_data/labs/solution_architecture/proposals.yml` in editorial order.
Use the study directory name as the slug. Provide an icon in
`_includes/labs/solution-symbol.html`. Each entry links to the article and
its pilot size. Search, business area and size filters enhance the full
static list. Sorting follows the order in `sizes.yml`.

The Research view lists only studies with a dated `market_signal` in their
front matter. Put the original public source first in `source_links`. Keep
the source type, organisation, publication date and finding separate from the
architect’s question. Pilot size and technology come from the proposal.
The research links, paths and studies are readable without JavaScript.

Each study belongs to one question in `reading_paths.yml`. Provide two
distinct case slugs in reading order. The library and end-of-study navigation
reuse the same pairing. Both data files live beside `proposals.yml`.
The paths are also ordinary links when scripts are disabled. The saved view
reads only explicitly selected slugs under `dk.solution-architecture.saved.v1`.
Removing the last saved study removes the key. A storage error leaves
selection available on the current page with an explanatory message.

Reference implementation:
/labs/solution-architecture-bytes/

## solution-proposal

Candidate for solution studies. Match the proposal slug to the last part of
the page URL. Choose a `pilot_size` from `sizes.yml` based on the decision
and handoffs in scope. Write a case-specific `size_reason` and include the
four deliverables in `proposals.yml`. The size describes relative complexity
and excludes rollout and optional experiments. Both views use
`solution-sizes.html`. Keep the original `#estimate` anchor for saved links.
The Markdown brief includes the pilot, criteria, size key and decision exercise.


Reference implementation:
/labs/solution-architecture-bytes/production-execution/#estimate

## home-programme-collection

The English homepage offers four programmes after the professional profile.
Use the `route-list` directory in `_includes/sections/home-focus.html`. Each
list item has one link containing a title and a one-sentence outcome. Use
the entire row for pointer and keyboard navigation. Keep diagrams in lessons
and exercise links under Practice & tools. The programme list sits beside
research on wide screens and below it through 720px. The homepage composition
is owned by `assets/site-focus.css`.

## article-engine

Size a full article and its practice panel against the available parent width.
Keep the gutter through tablet widths. An embedded segment inherits its host
column. Check the transition from 640 to 641px and a browser with scrollbars.

**Candidate for Enterprise Context.** Use a document comparison when the reader needs to follow one item across a change of context. The [Pricing example](/labs/enterprise-context/pricing/#pricing-trace) traces an order into billing. It marks the selected price and separates the net difference from the tax difference. Changing a setting replays only this synthetic item. The explanation and reference figures below remain at the initial values.

Use a static table for exact rules, a bar chart for magnitudes or a line for equal intervals. A process shows one sequence. A decision tree shows alternatives with one parent per outcome. Keep arbitrary dependencies in the existing graph tools. A static chart includes an equivalent study table. A diagram uses real ordered or nested lists. A local calculation requires explicit rules and tests for missing inputs and stopped paths.

Enable `article_engine` on an article only when it supplies its own case, diagnosis and sources. This keeps automatic practice and FAQ blocks out of the article. Other pages retain their existing layout. The two document rows become columns on narrow screens, the inspector stacks above its result and wide study tables scroll within labelled regions. Native controls and an announced explanation support keyboard use. Escape closes the settings.

The source and regeneration instructions live in `scripts/article-engine/`. The figure format also accepts rows saved by DK Article Studio after binding their reference to the topic registry.

The [Sales Order example](/labs/enterprise-context/sales-order/#dependency-engine) uses the same ordered evaluation list in a single embedded segment. Enable only `article_segment` to retain the host article and its appendices. Two labelled paths rejoin at the check. Each path keeps its own reading order as the columns stack. Native radios compare an evidenced example with an explicitly unknown outcome. Older browsers display both cases. Never present a missing result as zero. Keep relationship types, scope and source IDs under a native disclosure.
