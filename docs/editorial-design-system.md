# Editorial Design System

SAP Enterprise author portraits use the picture frame as the sole clipping owner;
the nested image has zero border radius so it cannot expose the frame background.

The site's visual language: a calm editorial reading experience for long
technical material. White background, dark text, one blue accent, generous
whitespace, and typography that carries hierarchy instead of boxes.

This document is the contract for future site work. If you change the system,
change this document in the same commit.

## Principles

1. **Content first.** Every component must help the reader understand,
   navigate, compare, decide, or remember. If it does not, remove it.
2. **Typography is the hierarchy.** Headings, spacing, and rules structure the
   page. Borders and backgrounds are the exception, not the tool.
3. **Fewer boxes.** Do not put ordinary content in cards, panels, or bordered
   sections. Collections of comparable items may use a card; linear content
   uses hairlines and whitespace.
4. **One accent.** Cobalt blue marks links, active navigation, primary
   actions, and the category label. Semantic colors (green, amber, red) appear
   only in callouts and genuine status. Never as decoration.
5. **Honest UI.** No fake metrics, no gamification, no dashboard theater.
   Browser-local state is labeled as such.

## Component contract

The visual system has four coordinated sources of truth:

- this file defines tokens, visual principles, and component-level design rules;
- config/ui-components.json is the machine-readable registry used by coding agents and validators;
- docs/ui-component-catalog.md documents component intent, selection, markup, examples, and lifecycle;
- docs/ui-agent-workflow.md defines the AI editing loop and change-scope rules.

When a reusable component changes, update the registry and catalog in the same commit.
Do not create a route-local duplicate of a registered component.

## Files

| Layer | File | Owns |
|---|---|---|
| Tokens | `assets/css/tokens.css` | All custom properties |
| Base | `assets/css/base.css` | Reset, typography, links, focus, quotes, media, print, reduced motion |
| Layout | `assets/css/layout.css` | Containers, header, nav, footer, breadcrumbs, article shell, TOC, page furniture |
| Components | `assets/css/components.css` | Buttons, tables, code, callouts, cards, disclosures, forms, utilities, atlas process maps |
| Focus pages | `assets/site-focus.css` | Homepage, `/learn/`, service landing pattern (`focus-page`) |
| Hubs / labs | `assets/research-canvas.css` | Research-canvas pattern: hubs, labs, enterprise-context, interview-readiness |
| Services | `assets/services-canvas.css` | Services index and service-canvas pages |

Legacy files (`main.css`, `site.css`, `product-system.css`,
`diagnostic-portal.css`, `internal-page-polish.css`, and route canvases) are
compatibility layers kept small deliberately. They load **before** the
editorial system and must not re-introduce overrides for domains the editorial
system owns (header, article chrome, typography, buttons, tables).

## Tokens

### Color

| Token | Value | Use |
|---|---|---|
| `--color-bg` | `#ffffff` | Page background |
| `--color-text` | `#1f242c` | Primary text, headings |
| `--color-text-muted` | `#57606e` | Secondary text |
| `--color-text-faint` | `#868e9a` | Metadata, placeholders |
| `--color-border` | `#e3e6ea` | Hairlines, table rules, input borders |
| `--color-surface` | `#f7f8fa` | Code blocks, quiet fills |
| `--color-accent` | `#1254f5` | Links, active nav, primary actions, category label |
| `--color-accent-hover` | `#0d3fd0` | Hover/focus accent |
| `--color-accent-soft` | `#eef3fe` | Selected/hover fills |
| `--color-success` / `--color-warning` / `--color-danger` | `#1d7a4c` / `#8f6106` / `#b3261e` | Callouts only |

No gradients. No tinted page sections. No large colored panels.

### Type

| Token | Size | Use |
|---|---|---|
| `--text-xs` | 14px | Legal, fine print |
| `--text-sm` | 15px | Metadata, breadcrumbs, captions, TOC |
| `--text-md` | 17px | Supporting UI text |
| `--text-base` | 18px | Body, mobile |
| `--text-lg` | 21px | Body, desktop (≥768px) |
| `--text-xl` | 24px | H4 |
| `--text-2xl` | 28px | H3 |
| `--text-3xl` | 38px | H2 |
| `--text-4xl` | 48px | H1 |

Body line-height 1.7. Sans: Inter with system fallbacks. Serif (Source Serif
4) is reserved for article leads (`.note-subtitle`, `.lead`), blockquotes,
and canvas H1s. Mono for code.

Article reading measure: `max-width: 68ch` inside `--container-content`
(720px). Deep technical heroes may use `--container-wide` for the headline while
keeping explanatory copy and the article body on the narrower reading measure.

### Spacing

`--space-1` … `--space-10` = 4, 8, 12, 16, 24, 32, 48, 64, 96, 128px.
Section separation is `--space-7`/`--space-8`; page top/bottom
`--space-7`/`--space-9`.

### Radius

`--radius-sm` 4px, `--radius-md` 8px, `--radius-lg` 12px. Pills (999px) only
for real tags and status. Compact section labels use `--radius-md` rather than pill geometry.

### Containers

`--container-content` 720px (articles), `--container-medium` 920px (hubs,
landing pages), `--container-wide` 1200px (wide technical pages, tables,
diagrams).

## Components

- **Buttons**: `.btn--primary` (accent fill, white text), `.btn--secondary`
  (neutral border), text links otherwise. 44px minimum hit target.
- **Tables**: full width, 2px top/bottom rules, hairline row separators,
  strong header. Give cells real breathing room: use about 16px vertical and
  20–24px horizontal padding for normal tables. On mobile the table box scrolls
  horizontally; text never shrinks below readable size.
- **Study table**: use the named `.table-scroll.study-table` wrapper with a
  `.study-table__table` table for educational comparisons, reference matrices,
  assessment material, and compact object/field catalogues. It is the default
  reusable table pattern for new study content: 17px body text, 14px headers,
  relaxed cell padding, a quiet accent header, light row separation, and
  horizontal scrolling on small screens. Reuse this component before adding
  route-local table CSS. Use .study-table--compact for a lookup with short fields.
  Use .study-table--stacked for longer comparisons with a row header and
  repeated column labels up to 48rem of viewport width. See the study table in
  the UI catalog.
- **Code**: `pre` on `--color-surface`, 1px border, 8px radius, horizontal
  scroll. Inline code with a subtle border.
- **Callouts**: `.callout--note` (accent), `.callout--important` (amber),
  `.callout--warning` (red). Left rule + quiet fill; nothing brighter.
- **Hero evidence rail**: `.hero-evidence-rail` is a candidate factual inventory for hub heroes. It may show auditable counts such as working skills, deliverables, templates, or decision rules. It uses hairline partitions and no card chrome; never use it for KPIs, scores, readiness percentages, or estimated vanity metrics.
- **Key idea highlight**: `mark.key-idea` is a candidate inline learning pattern for
  one short rule, distinction, or decision that should be remembered. It uses the
  existing soft cobalt selection fill, keeps normal body contrast, wraps naturally
  across lines, and must not become paragraph-wide decoration or a substitute for
  semantic warning/status callouts.
- **Cards**: `.card` only for genuine collections (pathways, offers, related
  topics). Most pages should show almost no card chrome.
- **Page FAQ**: use the shared .page-faq include-driven component for independent question/answer material. Keep native details/summary, readable question/answer type, and a compact editorial eyebrow. Do not create route-local accordion JavaScript or tiny FAQ text.
- **Source register**: Enterprise Context source lists use .ecg-source-list. Provider, title, metadata, and action must remain readable; reduce columns before reducing type size.
- **Route list / boundary note**: research-canvas navigation uses .research-route-list; use .research-route-list--directory for a compact list of titles and descriptions. Keep counts and domain codes only when they help the reader choose. Method sections have a full-width heading and a vertical reading order. Short scope or ownership distinctions use .research-canvas__boundary. These are information structures, not decorative card variants.
- **Structured technical rows**: `.ecg-determination-detail` uses one divider per
  record, a narrow number/meta rail, and a compact title/context stack. Detail
  groups align under the title and use vertical separators rather than repeated
  horizontal rules. Do not repeat the same question in the header and body.
  Keep body text in normal sentence case and at a readable size.
- **Enterprise Context diagrams**: dependency rails and similar inline schemes need a small separation from the prose that follows. Keep about 16px of bottom space so the diagram reads as one visual unit instead of running directly into the next paragraph.
- **Enterprise Context comparison groups**: paragraph-heavy concepts must not be
  compressed into three or more narrow reading columns. `.ecg-decision-columns`
  wraps responsively, keeps body text at normal reading size, and removes legacy
  left indentation when there is no real number rail. Three columns are only
  acceptable when each block is short; long explanations should resolve to two
  or one column. The sentence after a comparison group may be shown as a quiet
  memory rule when it summarizes the distinction.
- **Reusable article examples** use `{% include study-comparison.html %}` at
  the point where the reader has enough information to choose between cases.
  Use the retry article for a fixed scale and the lineage article for a trace.
  Keep the answer in the visible description and give each disclosure a
  diagnostic follow-up. Cite the underlying mechanism separately from
  fictional numbers. Link the next question to the relevant example anchor.
  Journal examples appear in the article contents automatically. Use a
  partition only when the two quantities exhaust one known population.
  Label both parts and explain the arithmetic without relying on colour.
- **Worked example comparisons** use the article's own table, figure or
  disclosures. The selected case moves a marker or changes a bar against a
  stable scale. Keep the result in words, leave unknown positions unmarked
  and suppress transitions when reduced motion is requested.
- **Atlas process maps** use a single vertical reading order. The numbered
  rail connects the steps. At a figure width of 36rem or more, evidence aligns
  beside the object. Smaller containers stack the description below it. Keep the
  ordered list, figure caption and readable body text at every size.
  For a same-day backward calculation the optional clock uses the same steps.
  Time increases to the right. The marker travels left as the reader subtracts
  each duration. Always offer manual steps and respect reduced motion.
- **Reviewed directories** use the route list with a local filter. Each row
  pairs a title with enough context to choose the next guide. Related reading
  links carry their relationship in text. The review row identifies the author
  when the page records matching authorship. Shared navigation and share icons
  use inline outlines to preserve labels when fonts fail.
- **Breadcrumbs**: 14px, normal casing, `/` separators, muted with a darker
  current page. Never uppercase micro-labels.
- **TOC**: `reader-tools.js` injects `.reader-toc` from H2s (min 3, max 12).
  Desktop ≥1400px: sticky rail in the page margin. Mobile: disclosure. Journal articles publish a native contents disclosure from selected section links, including sources, that works with JavaScript disabled. Atlas, scenario and skill articles use an inline, collapsed contents list at every width. Place the optional article record after the explanation.
- **Eyebrows**: 14px, semibold, accent color, normal casing. Hero and page-category
  eyebrows stay as plain accent text. In research-canvas section headers, an eyebrow may use
  a compact `--color-accent-soft` plaque with `--radius-md`; keep it small and let the heading
  remain the primary signal. Keep the section heading and its supporting paragraph together
  as one readable block rather than splitting them into narrow columns.

## Page templates

- **Journal articles** use one topic link, a title, a short introduction and a byline. Show the original publication or import date and the recorded review date when available. Place the section links before the text and a few related articles and a correction link at the end.
- **Atlas, scenario and skill articles** put the explanation before the optional contents and provenance material in the source order. Group related resources after the practical guidance.
- **Research and learning directories** introduce the topics with a heading and descriptions. Reserve numbering for lessons or steps that have an actual order.
- **Technical labs** use .lab-intro for a title, introduction and optional link in normal document flow. Place secondary object details in a native disclosure. Keep prose in one reading column. Diagrams and field matrices can use a wider measure.
- **Home** (`focus-home`): the cutout portrait, consultant role, introduction and LinkedIn action
  share a single reading column. Searchable tags are grouped by logistics, data and integration, and development and AI.
  Two research questions precede the latest blog articles and the Business AI lab. The AI Engineering course links to its lessons and SAP exercise below them.
  The archive link follows the articles. A short professional background closes the page. Links to the CV,
  credentials and publications pair a small outline icon with a visible label.
  The shared footer pairs copyright and research notes with a personal-profile notice, privacy, terms of use, citation and accessibility links. The primary profile link goes to the CV. The compact author page at /about/ remains the attribution target.
- **CV and credentials**: both use the reading width and type scale in
  `assets/professional-record.css`. The CV pairs career history with references,
  and the directory keeps issuer links, issue dates and expiry dates together.

## Responsive and accessibility rules

- Test at 320, 360, 375, 390, 430, 768, 1024, 1280 and 1440 CSS pixels.
- No horizontal overflow except intentional table/code scroll.
- Visible `:focus-visible` outline (2px accent) on all interactive elements.
- Touch targets ≥44px where practical.
- The collapsed header navigation takes no flexible width or trailing gap, so the mobile menu
  toggle stays at the right edge while the brand stays at the left.
- `prefers-reduced-motion` disables smooth scroll and transitions.
- Print: chrome hidden, black text, external link URLs shown, code/quotes/
  tables avoid page breaks.

### Mobile reading width

Follow [Google's responsive layout guidance](https://web.dev/articles/responsive-web-design-basics).
Set `width=device-width, initial-scale=1`, preserve pinch zoom and reflow the
page without sideways scrolling. Keep the same primary text, headings, links
and structured data at every width. Load the explanation with the page even
when a native disclosure hides extra detail. See [mobile-first indexing](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing).

The following dimensions are site choices. [Web.dev's typography guide](https://web.dev/learn/design/typography)
informs the use of relative units and comfortable line lengths. Treat 68ch as
a ceiling. Let phones wrap naturally while retaining the user's font settings.

| Viewport at default font settings | One gutter on each side | Available prose width |
|---|---|---|
| Through 360px | 0.75rem | 296px at 320px |
| 361–640px | 1rem | 358px at 390px |
| Above 640px | Existing layout and reading cap | Up to 68ch for body copy |

Use `--reading-gutter` once per side. The reading shell owns it on journal and
Atlas pages. A full-width canvas delegates it to each reading section. Keep
headings, prose and process explanations on the same edges. Only the action
title shares space with a step number in figures up to 30rem wide. An answer
may spend another 0.5rem and a 2px rule on its leading edge. Keep ordinary
paragraphs at 18px and supporting explanations at least 17px by default.
Keep touch targets at least 44px. Never reduce type to fit a fixed line length.

Run `node tests/mobile_reading.browser.mjs _site` on the built site. Check
the actual text edges inside the component after resizing with an answer open.
The test doubles the root font size at 320px and 390px to catch fixed columns.
Stack stage labels above decision questions on phones. Check that the first line remains visible
when moving between answers. Use `node tests/study_examples.browser.mjs _site`
for keyboard, direct links and JavaScript-disabled checks.

Check related reading at the bottom, nested practice panels and the first size
above the phone breakpoint. Subtract gutters from the available parent width,
since the viewport can include a scrollbar. On phones, let process steps stack
in source order. Separate case labels from their values and align time values
across a row even when one label wraps. Supply an optional output directory
to `node tests/mobile_reading.browser.mjs _site reports/local-review/reading`
to capture the component checks at 320, 390, 768 and 1440px.

## What is deliberately gone

Score rings, readiness percentages, metric cards, calibration gaps, tile
strips with arrows, lime/cyan accents, uppercase mono eyebrows, tinted paper
backgrounds, decorative hero illustrations, route-list card borders, and
viewport-height heroes. Do not reintroduce them.

### Agent entry and profile reflow

The homepage offers one plain-language link after the topic routes for readers
who want to use its public knowledge with an AI assistant. Detailed setup and
the candidate `agent-connection` component live on `/machine/#agent-setup`.

The compact profile hero keeps one column through 800px. Desktop grid overrides
must not restore the portrait column after the mobile reflow rule. Preserve body
size rather than squeezing the profile copy into the remaining column.

Search filters use the candidate `search-filters` component: 44px native buttons,
wrapped labels, visible keyboard focus, and an `aria-pressed` selection. Result
descriptions use normal body size. Toolkit copy controls also use 44px targets.

On the English homepage, the programme collection uses explanatory vector
diagrams rather than decorative hero imagery. Titles and outcomes stay in HTML;
the collection stacks at narrow widths. Its scope and ownership are registered
as `home-programme-collection`.

## Reading layout during a stylesheet interruption

Keep the homepage's regular layout in site-focus.css. The shared layout layer
uses low-specificity defaults for the existing portrait, margins and spacing.
These defaults keep the content readable if the focus stylesheet is unavailable,
including when JavaScript is disabled. They must not alter a normal render.

The head retries a failed same-origin asset stylesheet once in its original
position. Do not retry third-party font requests. The visual smoke test checks
local stylesheets on each route and tests both recovery and fallback geometry
on the homepage at desktop and mobile sizes.
