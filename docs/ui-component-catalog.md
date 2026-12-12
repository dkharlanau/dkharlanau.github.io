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
| Inspect a solution case revision and discuss a claim | solution-case-record (candidate) |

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

Purpose: navigation among peer destinations.

One row equals one destination. The row should contain enough information to choose
the route without adding a duplicate button. Do not use route lists for facts that
are not links.

Library and course directories use `.research-route-list--directory` with a linked title and an optional description. Use a semantic list with one destination per row. Dates and domain codes can help identify entries. A link title and its focus style supply the navigation cue.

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

## solution-case-record

Purpose: expose a Solution Architecture Bytes case's identity, revision, evidence
boundary and meaningful history, with public GitHub feedback links. This is a
candidate semantic include, not a new visual style. It reuses native disclosures,
normal document flow and the existing library-link-list treatment.

Append `{% include solution-case-record.html %}` after the case's practical content,
sources and related links. Its canonical input is the page frontmatter:

- `case_id`: a permanent ID such as `SAB-006`, never reused for another study;
- `case_revision`: a positive integer;
- `solution_scope`: `product`, `release` and `boundary` text;
- `solution_evidence`: `sources`, `local_check` and `target_system` text, including
  explicit unknown or untested boundaries;
- `case_next_check`: one concrete remaining evidence question;
- `case_history`: entries in ascending revision order, each with `revision`, `date`,
  `change_type`, `summary` and `reason`.

History types are `initial`, `baseline`, `scope`, `recommendation`, `evidence` and
`correction`. Optional `source_commit` identifies a full known 40-character commit
SHA containing that recorded revision. A tracking baseline points to the existing
content before tracking was added; it does not invent earlier revision numbers.
New cases can omit a snapshot until a source commit exists. The include can use
`site.github.build_revision` for the current entry only when available as a full SHA;
otherwise it provides Git history without calling the mutable branch an immutable
snapshot. When adding the next revision, pin the previous entry to its known commit.
An optional `correction_url` points to the existing `/trust/corrections/` record;
material corrections must not create a parallel ledger.

Existing `status`, `verified`, `last_reviewed` and `review_method` keep their existing
meaning. Case revisions neither promote publication status nor reset a review date.
Feedback uses the repository's existing Issues capability and
`.github/ISSUE_TEMPLATE/solution-library-feedback.yml`; there is no embedded comment
client, live issue counter or copied issue-status registry. Keep the stable case ID
in issue titles so case-specific search links remain useful.

Reference implementation:
/labs/solution-architecture-bytes/migration-reconciliation/#case-record-title

## atlas-provenance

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
