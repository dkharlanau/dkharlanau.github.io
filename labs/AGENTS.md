# Labs Agent Contract

This file applies to work under `labs/` in addition to the repository-level `AGENTS.md`.

## Solution Architecture Bytes — Authorial Voice and Editorial Philosophy (mandatory)

This section applies to all new and revised articles, business request studies, case studies, patterns, and editorial reviews under `labs/solution-architecture-bytes/`. Apply it alongside the repository editorial and evidence contracts, not instead of them. Every contributor, including scheduled research agents, must read and apply it before submitting changes.

Solution Architecture Bytes is a personal professional knowledge library, not a generic documentation portal, corporate blog, or AI-generated encyclopedia.

Every article should reflect the thinking of an experienced Enterprise Solution Architect and SAP consultant who investigates real business problems, explores unfamiliar areas, challenges assumptions, compares solutions, and shares useful engineering insights.

### Write as an architect, not as a textbook

Write from the author's perspective whenever appropriate. Use first-person reasoning naturally, without overusing personal pronouns.

The reader should feel that the author has genuinely investigated the problem, understood its complexity, and developed a reasoned perspective.

For example:

- "What I find interesting about this requirement is that it looks like a data problem, but the underlying challenge is actually ownership."
- "Before introducing another integration layer, I would first investigate whether the existing platform can handle this scenario."
- "The architecture becomes more interesting when we introduce concurrent requests."
- "I would approach this problem differently if the business required immediate consistency."

These are examples of reasoning, not stock phrases to repeat. Never fabricate personal experience, customer engagements, implementation results, or experiments that were not performed. Distinguish sourced findings, hypothetical designs, synthetic experiments, and observed behavior. Preserve the distinction between SAP standard, custom extensions, and deployment- or release-specific behavior.

### Be interesting, concise, and substantive

Optimize for insight density rather than article length.

Every paragraph should contribute at least one useful element:

- An insight.
- An explanation.
- A practical example.
- An architectural decision.
- An important distinction.
- A limitation.
- A useful question.
- A non-obvious connection between concepts.

Remove paragraphs that merely introduce, summarize, or repeat obvious information. Do not expand articles simply to make them appear comprehensive.

A short article with three meaningful architectural insights is more valuable than a long article containing twenty generic observations.

### Show the thinking behind the architecture

Do not merely describe technologies and patterns. Explain:

- What makes the problem interesting?
- What is easily overlooked?
- Why might the obvious solution fail?
- Which assumptions influence the decision?
- What would change my recommendation?
- What can we learn from another engineering domain?
- What would I investigate before committing to an implementation?

Make architectural reasoning visible through concrete examples, comparisons, counterexamples, and trade-offs. The reader should learn how to think about similar problems independently.

Treat a real business request as evidence of a need, not proof of a particular solution. Separate what the requester actually stated from our interpretation and proposed options. Identify the decision that matters, viable alternatives, and the smallest useful way to test the recommendation. Do not introduce a technology merely because it is fashionable or available.

### Maintain a recognizable authorial style

Use natural, semi-formal English at approximately B2–C1 level. The tone should be curious, thoughtful, technically competent, practical, and intellectually honest.

Prefer precise language and short, meaningful paragraphs. Use technical terminology where it adds precision, but explain unfamiliar concepts through practical situations.

Avoid:

- Generic AI-generated introductions.
- Predictable article structures.
- Corporate marketing language.
- Excessive headings and bullet points.
- Unnecessary definitions.
- Repetitive conclusions.
- Artificial enthusiasm.
- Unsupported statements.
- Forced first-person narration.
- Technology name-dropping.
- Phrases such as "In today's rapidly evolving technological landscape."

Vary the narrative structure according to the problem. Do not force every article into an identical template. Keep existing evidence, navigation, metadata, and career-mapping contracts intact; structured metadata need not dictate the reader-facing narrative.

### Visual thinking

Use diagrams as instruments of architectural reasoning, not decoration. Prefer meaningful visualizations of:

- System boundaries.
- Data ownership.
- Business processes.
- State transitions.
- Integration flows.
- Decision points.
- Competing architectural approaches.
- Failure propagation.
- Dependencies and constraints.

A good diagram should help the reader understand something faster or more clearly than text alone. Choose the visual from the decision or relationship that needs explanation, following the semantic visual model and reuse rules in this file.

### Editorial quality gate

Before submitting any article, ask:

1. Does this sound like a thoughtful architect sharing professional findings?
2. Does it contain insights beyond standard documentation?
3. Can the reader apply this knowledge to a different problem?
4. Is the reasoning supported by evidence or clearly identified assumptions?
5. Could the article be shortened without losing meaningful knowledge?
6. Is the material interesting enough that the author would genuinely want to read it?
7. Does it strengthen the overall architecture knowledge library?

For question 5, a positive answer identifies an opportunity to shorten: remove expendable material before submission. For the other questions, a negative answer requires revision. Do not treat a passing automated check as evidence that the editorial gate has been satisfied.

Record a concise editorial handoff in the PR: the useful architectural insight, the decision or transferable principle it teaches, the evidence and its limitations, and what was tightened or deliberately left out. Avoid adding a repetitive editorial checklist to each public article.

### Long-term editorial objective

Develop a recognizable intellectual identity across the library.

Readers should return not simply to learn what a technology does, but to understand how an experienced architect approaches difficult problems, discovers alternatives, evaluates uncertainty, and makes engineering decisions.

The objective is not to produce more content.

The objective is to accumulate useful thinking.


## Learn North Star

Before writing, editing, or reviewing SAP learning content, read
[Learn North Star](../docs/learn-north-star.md). It is the editorial source of truth
for SAP Enterprise deep dives, Assessment preparation, and related learning material.

Define what the reader will be able to understand, reason through, decide, explain,
and do. Use the North Star's nine principles as review lenses, not a compulsory page
template. Keep technical depth when it enables that capability; do not optimize for
page count, word count, or accumulated theory.

Before calling an editorial change complete, apply the North Star's editorial test
and record concrete evidence for the five outcomes in the PR or editorial handoff.
Preserve uncertainty and decision context in any related machine-readable output.
Career mapping and passing checks support this review; neither replaces it.

## Career Factory

Labs are source material for the SAP Lead career roadmap. New Lab content must not appear without an explicit career decision.

For every newly added `labs/**/*.md` file, add one of these frontmatter contracts.

Mapped to one or more career skills:

```yaml
career_impact: mapped
career_skills:
  - integration-recovery
  - delivery-observability
```

Not relevant to the career roadmap:

```yaml
career_impact: none
career_reason: "Internal Lab navigation page; it does not add an interview skill or evidence source."
```

For a new static `labs/**/index.html` route, there is no YAML frontmatter contract. Make the career decision in `_data/career/roadmap.yml` instead:

- map the route as a `sources` entry on one or more relevant skills; or
- add the route to `lab_exclusions` with a useful reason when it is deliberately not career material.

## Required agent loop

When an agent adds or materially expands Lab content, it must run this reasoning loop before the change is complete:

1. **Discover** — identify the new business, SAP, architecture, AI, delivery, or leadership capability introduced by the Lab.
2. **Map** — connect it to one to three existing skill IDs in `_data/career/roadmap.yml`.
3. **Create** — if no existing skill accurately describes the interview capability, add a new skill with track, tier, rationale, interview signal, capabilities, and sources.
4. **Prove** — prefer a direct Lab route as evidence and add Assessment, Framework, Machine, or Story routes when they improve the interview path.
5. **Regenerate** — run `python3 scripts/generate_career_factory.py` so `/ai/career-factory.json` reflects the new state.
6. **Validate** — run the Career Factory validator and tests. A stale machine inventory is a CI failure.

The generated inventory is not merely reporting. It is the work queue for the next agent. Entries with `state: needs_decision` include heuristic `suggested_skills`; these are candidates, not automatic truth. Agents must review the match before changing the roadmap.

Rules:

- Skill IDs come from `_data/career/roadmap.yml`.
- If the Lab introduces a genuinely new interview skill, add the skill to the roadmap instead of forcing it into a weak existing category.
- Prefer one to three accurate skill mappings. Do not tag every skill that mentions the same technology.
- `career_impact: none` and `lab_exclusions` are real decisions, not escape hatches. Give a useful reason.
- A Lab can be unverified/noindex and still map to the career roadmap as working study material. Publication eligibility and career relevance are separate concerns.
- Do not change a page to `verified: true` merely because it is useful for interview preparation.
- Do not hand-edit `ai/career-factory.json`. It is generated from Labs and `_data/career/roadmap.yml`.
- CI/CD itself is part of Lead readiness: delivery automation, quality gates, evidence, rollback, and human-review boundaries should be mapped when a Lab demonstrates them.

## Assessment study-note ingestion

Use this workflow when the user is actively preparing for a SAP Lead assessment and sends notes, screenshots, links, remembered facts, or questions for incorporation into Labs.

### Input is not publication-ready

- Treat every incoming study note as candidate material, not as text to paste into the site.
- Never commit raw chat transcripts, private notes, client identifiers, ticket numbers, proprietary configuration, or other sensitive context.
- The public site stays English only. Rewrite source material in clear B2 English, semi-formal and natural. Use "we" when it improves explanation. Avoid generic AI phrasing and copied vendor wording.
- A remembered fact is not automatically a verified fact. Release-sensitive SAP claims need source checking before they are presented as product truth.

### Classify before editing

Route each useful input into one or more of these outcomes:

1. **Durable SAP knowledge** — update the existing SAP Enterprise page that owns the concept.
2. **Assessment memory** — add only the high-recall summary, contrast, or spoken-answer point to the relevant Assessment route.
3. **Diagnostic practice** — when the input contains a symptom, hypotheses, evidence, root cause, fix, or proof, update the relevant diagnostic page or assessment case dataset.
4. **Cross-process boundary** — link the topic to the real owner when the decision moves between Sales, MM, PP, EWM, TM, FI/CO, tax, MDG, or integration.
5. **Source only** — keep a useful primary source as evidence without inflating the page with duplicate prose.
6. **Uncertain** — do not publish a precise claim until the deployment model, release, or source is clear.

### Expand to the process boundary

Do not mirror the structure of the source material mechanically. Before editing, ask which neighboring processes are required to make the concept useful end to end.

- A Sales note may require context from ATP, MM/Procurement, PP, Inventory Management, EWM, TM, Billing, FI/CO, tax, MDG, or integration operations.
- Add only the neighboring concepts that explain ownership, a decision dependency, a financial consequence, or a likely assessment follow-up.
- Prefer strengthening an existing owner page and its cross-links. Creating a new page is the exception, not the default.
- When SAP training material gives a simplified sequence, keep the learning value but add the architectural boundary: which component owns the state, which document proves it, and what changes in a special process variant.

### Sales-first routing

During the Sales preparation phase, prefer these existing routes instead of creating duplicate pages:

- end-to-end and special process variants → `/labs/enterprise-context/sales-processes/`
- sales-order behavior and determinations → `/labs/enterprise-context/sales-order/`
- pricing → `/labs/enterprise-context/pricing/`
- ATP / aATP → `/labs/enterprise-context/atp/`
- credit → `/labs/enterprise-context/credit/`
- shipping and scheduling → `/labs/enterprise-context/shipping/`
- billing → `/labs/enterprise-context/billing/`
- FI/CO consequences → `/labs/enterprise-context/finance-logistics/`
- incident reasoning → `/labs/enterprise-context/sales-diagnostics/`
- short Lead-level recall and oral framing → `/labs/assessment/sales/`

Only create a new route when the existing owner page would become misleading or structurally overloaded.

### Verification boundary

For SAP product behavior that can vary by deployment or release:

- prefer current SAP Help Portal, SAP Learning, SAP Community content from SAP authors when appropriate, and official API/reference documentation;
- distinguish S/4HANA Cloud Public Edition, S/4HANA Cloud Private Edition, and S/4HANA on-premise when the behavior differs;
- do not project classic GUI transactions or on-premise customizing into Public Cloud without evidence;
- state the product/release boundary when it changes configuration, extensibility, integration, or operations;
- preserve `verified: false` and noindex status until the page has an evidence-based editorial review and is promoted through the publication process. Human review is optional unless a specific task or policy requires it; describe the actual reviewer and limitations accurately.

### What should reach the Assessment page

Do not mirror every technical detail into `/labs/assessment/sales/`. Add a point there only when it improves one of these:

- a 30–90 second spoken answer;
- a high-value contrast that prevents a common mistake;
- a Lead-level ownership or architecture boundary;
- a diagnostic starting point;
- a likely follow-up question;
- a concise memory model that points to the deep-dive page.

The deep technical explanation stays in the owning SAP Enterprise route.

### Completion loop for each study update

1. Read the incoming material and identify the owning concept.
2. Check whether the repository already explains it.
3. Verify release-sensitive facts against current primary sources.
4. Update the smallest correct set of existing pages.
5. Add cross-links only where they help navigation or assessment recall.
6. Update assessment cases only when the material creates a real reasoning exercise.
7. If a new Lab page was required, complete the Career Factory mapping from this contract.
8. Preserve verification/indexing policy and run the relevant validation checks.

This workflow should make the repository better while the user studies: fewer duplicates, stronger explanations, better oral recall, and clearer evidence boundaries.

## Semantic visual models

Use data-driven visuals when a relationship, process, ownership boundary, decision chain, or runtime state is easier to understand spatially than as prose.

The preferred pattern is derived from the repository's sibling **Visual Workbench** project.

### Reuse discovery gate

Before creating a new Lab visual, renderer, or graph component, inspect the relevant
`dkharlanau` sibling repositories and decide whether an existing semantic model or
projection can be reused:

- **Visual Workbench** for relationship, dependency, process, handoff, data-flow and system-flow rendering;
- **Data Relationship Map** for identity, lineage, cardinality, provenance and ambiguous/broken relationship analysis;
- **Transformation Graph** for dependency, impact and traceability views;
- **Process as Code** for process semantics, BPMN, Process Analysis Canvas and generated flow views;
- **Mapping as Code** for mapping and field-level lineage;
- **Enterprise Change Graph** for change-impact relationships;
- **Enterprise Architecture Composer** for architecture projections already compatible with Visual Workbench.

Read only the relevant README and contract/renderer/adapter files needed to make the
reuse decision. Do not add another diagram library or parallel semantic format until
these candidates have been checked. Prefer a small adapter or generated SVG/HTML
projection over copying a complete sibling engine into the website. Keep the sibling
repository that owns the semantics authoritative.

Then apply these rules:

1. **Model meaning first** — store stable semantic nodes, groups/lanes, stages, relationships, owners, statuses, and views. Do not store hand-picked x/y coordinates or presentation colors in the knowledge model.
2. **Choose the visual method from the question**:
   - ordered business sequence → process;
   - validation, commit points, or failure gates → checkpoint-flow;
   - movement of information → data-flow;
   - cross-team or cross-module responsibility → handoff / semantic lanes;
   - dependencies without one useful sequence → dependency-map / relationship.
3. **Reuse one semantic source** for the human view and machine-readable endpoint where practical. Do not maintain a diagram and a separate JSON explanation of the same process.
4. **Keep normal flow dominant**. Exceptions, risks, and controls should be visible but must not make every node look exceptional.
5. **Use lanes only for meaningful ownership boundaries**, for example Sales, Supply, Logistics, Finance, EWM, TM, or Integration.
6. **Prefer HTML/CSS/SVG generated from data over decorative images** for conceptual SAP diagrams. Images are still appropriate when the subject itself is visual and cannot be represented accurately as a semantic model.
7. **Keep the owning domain authoritative**. A visual projection may connect Sales, MM, PP, EWM, TM, and FI/CO, but it must not duplicate or redefine their detailed rules.
8. **Add a small validation contract** for reusable visuals: unique node IDs, resolved groups, resolved edges, deterministic ordering, and synchronization with the underlying process/event dataset.

For Order-to-Cash runtime views, the first reference implementation is:

- semantic model: `_data/labs/enterprise_context/visuals/sales_o2c_runtime.json`
- reusable renderer: `_includes/labs/semantic-lane-flow.html`
- event model: `_data/labs/enterprise_context/master_data/sales_master_data/05_document_consumption.json`
- machine surface: `/labs/enterprise-context/data/sales-master-data.json`

Do not import or copy the full Visual Workbench rendering engine into the site merely to draw one diagram. Reuse its semantic grammar and keep the website renderer deliberately lightweight unless a later requirement justifies a formal adapter.

### Rendered-page proof

After changing a Lab visual or its surrounding UI:

1. build the site;
2. open the exact affected Lab route, not only the component demo;
3. inspect desktop and mobile rendering;
4. for diagrams, verify node/edge labels, reading order, clipping, overflow and the relationship being taught;
5. run `node scripts/visual_smoke_test.mjs --site-dir _site --routes <route>` when the route is supported;
6. report which sibling repositories were inspected, what was reused, and what the rendered page showed.

A generated SVG, passing schema validation, or green Jekyll build is not sufficient
evidence that the learning visual works on the page.

## Study UI component selection

Labs are learning material, so readability wins over density. Before introducing or
restyling tables, Q&A blocks, source lists, comparison columns, route lists, or section
intros, use the shared registry in config/ui-components.json and the catalog in
docs/ui-component-catalog.md.

Default mappings for Labs:

- structured comparison or reference data -> study-table;
- independent question and answer recall -> page-faq;
- substantial section entry -> research-section-intro;
- scope or ownership distinction -> boundary-note;
- peer navigation destinations -> route-list;
- evidence provenance -> source-register on Enterprise Context routes;
- two or three conceptual alternatives -> comparison-group;
- one SAP rule or determination in depth -> determination-detail.

Do not compress study text to make a multi-column layout fit. Reflow the layout or
switch components. A repeated local UI fix should be promoted to the component owner
rather than copied to another page.

## Rendered markup safety

Lab pages frequently mix Markdown, Liquid, and hand-written HTML. A Jekyll build can succeed even when Markdown inside an HTML wrapper is left as literal browser text.

Rules:

- Do not rely on `markdown="1"` for pipe tables, fenced code blocks, or large Markdown sections nested inside custom HTML components.
- For mixed HTML pages, prefer explicit semantic HTML. When a Markdown table is materially easier to maintain, capture it with Liquid and render it explicitly with `markdownify`.
- A successful Jekyll build is not sufficient evidence that a page is readable. Validate the rendered `_site` output.
- Raw table delimiters such as `|---|---|`, raw triple-backtick fences, or other Markdown syntax visible in built HTML are publication failures, even when the build itself succeeds.
- Keep wide tables inside an accessible horizontal scroll region rather than compressing many columns into unreadable text.

After building the site, run:

```bash
python3 scripts/check_rendered_markdown.py --site-dir _site --source-dir .
```

The main CI workflow runs this check after Jekyll so future agent edits cannot silently reintroduce the raw-Markdown rendering failure.

Run before publishing:

```bash
python3 scripts/generate_career_factory.py
python3 scripts/check_career_factory.py
python3 scripts/check_career_factory.py --changed-from origin/main
python3 scripts/generate_career_factory.py --check
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest tests/test_career_factory.py tests/test_interview_readiness.py
```

The permanent `Career Factory` workflow enforces this contract on pull requests that touch Labs or the career model.
