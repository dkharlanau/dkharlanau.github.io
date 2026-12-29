# AGENTS.md

This repository builds [Dzmitryi Kharlanau’s personal site](https://dkharlanau.github.io/) with Jekyll and GitHub Pages. The [README](https://github.com/dkharlanau/dkharlanau.github.io#readme) explains the reader experience. This file describes how to change it and verify the result.

## Before editing

1. Check `git rev-parse --show-toplevel`, `git status -sb`, the current branch and `git remote -v`. Read the nearest nested instructions for the files in scope. For Labs, start with `labs/AGENTS.md`.
2. Identify the reader’s task, the public URL and its source. Preserve concurrent work. If the checkout contains unrelated edits, use an isolated worktree for release preparation.
3. Keep the homepage, profile, global navigation and established public URLs intact unless the owner requests a change. Shared styles, includes and data can affect these pages even when their Markdown is untouched.
4. Treat every tracked file as public. Use synthetic examples and published sources. Never put customer records, internal incident details, personal reading history or credentials into a prompt, fixture, export or screenshot.
5. Keep local work separate from publication. Push, merge or deploy only within the owner’s instructions. Check other releases on the same branch before integrating.

| Task | Start here | Verify |
| --- | --- | --- |
| Change ranking or question display | `search/index.md`, `assets/search-canvas.css` | Short codes, section filters, keyboard focus and ordinary search when the passage index is unavailable |
| Add or repair a quotation | `_data/decision_passages.yml` and the article it names | Exact visible text, section anchor, review eligibility and unique match |
| Change the shared matcher | `mcp/sap-diagnostics-mcp/src/decision-search.mjs` | Browser, CLI and MCP agree on the same public question |
| Change the portable workspace | `scripts/pack_agent_workspace.py`, `tests/test_agent_map.py` | Unpack a fresh archive and run its examples outside the checkout |
| Change reading paths or typography | `_includes/knowledge-task-paths.html`, `_data/knowledge_paths.yml`, `config/ui-components.json` | Library, Atlas, Skill Hub and a long article on desktop and phone |
| Change a lesson or its recording queue | Course source, `_data/podcast_reading_list.json` and the learning-resource contract below | Queue membership, rendered schema and any decision passages using that lesson |

## Local review first

Use `python3 scripts/site_map.py` for the working changes, an exact route or a file. Use `--base <local-ref>` to include committed work and `--check` for the suggested local checks. Follow the [map contract](PROJECT_MAP.md#local-change-review). Inspect the few source files identified by the plan. For a Labs question run `python3 scripts/site_review.py find <terms>` and `brief <route> --step <id>` before reading entire registers. Keep local reports, rendered HTML and full test logs out of model context. Include the failing command, relevant excerpt and evidence path when more judgment is needed. Recheck unresolved, generated and conditional dependencies directly. Targeted checks do not replace the release gates.

## Repository Purpose

This is the public personal technical lab and structured knowledge system of **Dzmitryi Kharlanau**, an SAP consultant at EPAM Systems focused on SAP operations, logistics, integration, data, diagnostics, enterprise engineering, and practical AI. The site is personal and independent; it is not an EPAM Systems publication or a commercial consulting channel.

The site has six product areas:
1. **Profile** — public identity, experience, certifications, and professional evidence.
2. **Knowledge** — reviewed and working human-readable knowledge: Atlas, Scenarios, Research, Journal, and Notes.
3. **Labs** — active SAP, AI, operational, and assessment workspaces.
4. **Frameworks** — reusable reasoning and execution methods that can be applied across domains.
5. **Machine layer** — datasets, AI-readable exports, skills, tools, discovery files, and MCP source packages.
6. **Practice** — problem-led playbooks and exercises kept under stable legacy `/services/` URLs; they are not commercial offers.

Everything committed to this repository is public. Treat every file accordingly.

## High-Level Site Structure

| Area | Primary path | Purpose |
|------|------|---------|
| Profile | `/`, `about.md`, `cv/` | Positioning, identity, experience, trust signals |
| Knowledge | `knowledge/` | Product hub for Atlas, Scenarios, Research, Journal, and Notes |
| Knowledge Atlas | `atlas/` | Curated diagnostic, conceptual, and SAP-specific content |
| Scenarios | `scenarios/` | Business pain mapped to SAP process context and diagnostic workflows |
| Research / Radar | `research/`, `_radar/`, `_news/` | Briefs, comparisons, watchlists, signal tracking |
| Labs | `labs/` | SAP Enterprise, AI Ready, Business AI, operational protocols, assessment practice |
| Frameworks | `frameworks/` | Product hub for TRIZ, domain-driven design, Reusable Data Procedures, operational protocols |
| Machine layer | `machine/` | Product hub for datasets, AI exports, skills, tools, and MCP |
| Datasets | `datasets/` | Canonical machine-readable dataset collections |
| AI-readable exports | `ai/` | JSON/YAML machine endpoints and generated indexes |
| Agent Skills | `agent-skills/` | Portable agent skill packages for Codex, Claude Code, and similar tools |
| Agent Tools | `agent-tools/` | Static public tool descriptions |
| Practice | `services/` | Stable legacy routes for problem-led practice playbooks and technical exercises; not a commercial catalogue |
| Quality pipeline | `scripts/content_quality.py`, `config/content-quality.yml` | Publication safety, link graph, search, quality, and AI-retrieval checks |
| Quality reports | `reports/` | Locally generated audit and review outputs; normally ignored/generated |
| Legal | `legal/` | Privacy, terms, disclosure, responsible AI, accessibility |

## Structural Routing Rules

- Global navigation is product-level. Do not add every new domain or collection to the header.
- Keep established deep URLs stable. Prefer hubs, aliases, redirects, metadata, and graph links over mass directory moves.
- `/labs/enterprise-context/` remains the stable physical route for the **SAP Enterprise** workspace. The UI may use the broader SAP Enterprise name.
- `/lab/` is the canonical **Enterprise Engineering Toolkit** launcher. Keep it task-oriented and executable: browser surfaces where available, reproducible quick runs for CLI-first tools, and GitHub source as a secondary route. `/labs/` remains the learning and assessment hub.
- `/labs/reusable-data-procedures/` is a compatibility route; canonical content lives at `/reusable-data-procedures/`.
- `/triz/`, `/ddd/`, and `/reusable-data-procedures/` are canonical framework routes and are grouped by `/frameworks/` without being physically moved.
- A topic can belong to several domains. Do not duplicate source content to make the directory tree look like a graph.
- Before creating a new root directory, decide whether the work belongs to Profile, Knowledge, Labs, Frameworks, Machine layer, or Practice.
- Read `PROJECT_MAP.md` and `ARCHITECTURE.md` before sitewide structure changes.
- Structural work is not complete until the Jekyll build and local-link checks pass in CI.

## Agent Skills Purpose

`agent-skills/` contains portable, installable agent skill packages that complement the human-readable [Skill Hub](https://dkharlanau.github.io/skill-hub/) pages. Each skill is a compact operational instruction set for AI agents (Claude Code, Codex, and similar tools).

Key principles:
- **Source of truth:** `agent-skills/skills/<skill-name>/` is the source of truth. `.agents/skills/` and `.claude/skills/` are generated exports.
- **Do not edit generated exports by hand.** Edit the source and re-run the exporter.
- **Use profiles:** Install only the skills relevant to your current role or project.
- **Validate before commit:** Run `python3 agent-skills/exporters/validate_agent_skills.py` before committing changes.

Export commands:
```bash
# For Codex
python3 agent-skills/exporters/export_codex_skills.py --profile sap-ams

# For Claude Code
python3 agent-skills/exporters/export_claude_skills.py --profile sap-ams
```

For electronics, embedded hardware or physical prototype work, use
`agent-skills/skills/prototype-review/SKILL.md` and the relevant references.
Recheck exact revisions and keep physical testing and product compliance separate from simulations.

For a task, start with the [workflow map](https://dkharlanau.github.io/.well-known/agent-skills/skill-map.md).
For an update, use the [refresh commands](https://github.com/dkharlanau/dkharlanau.github.io/blob/main/agent-skills/README.md#workflow-map).
Edit the skill source, profile or `agent-skills/workflows.yml` and regenerate
the map and hashes with `python3 agent-skills/exporters/skill_map.py`.
To take the instructions and both local MCP servers into a separate project,
use `python3 scripts/pack_agent_workspace.py ../sap-workspace.zip` after validation.

## Decision search and evidence

The ordinary search index comes from Jekyll pages and collections. Its inclusion rules are separate from the stricter rules for quoted evidence. The browser, CLI and local MCP server share one deterministic matcher. The site has no hosted model, embeddings service or hosted MCP endpoint.

### Add a decision or repair a changed source

1. Locate the canonical page in `ai/verified-pages.json`. Check its review status, indexing policy and actual visible evidence. Use the eligibility rules in `scripts/lib/content_model.py`. A keyword hit alone cannot qualify an article.
2. In `_data/decision_passages.yml`, set `path` to the public path and `anchor` to the visible section ID without the hash. Write a natural `question` and a `check` that asks for a fact the reader can verify. Keep both outside the quotation.
3. Choose `start` and `end` within a single visible paragraph. The start must be unique in the article. Both markers are included. Select at most 550 characters of continuous plain text. Preserve exceptions, scope and uncertainty.
4. Give `concepts` at least two groups of lowercase whole words. Separate alternatives within a group with spaces. A match requires one word from each group and exactly one matching entry. For the refund case, include both the subject and the approval decision. A subject alone should stay broad.
5. Run `python3 scripts/generate_atlas_artifacts.py` and inspect the diff. It builds `ai/rag/decisions.json` from eligible articles and also refreshes other discovery files. Resolve unexpected changes at their source. Never paste a previous generated file over newer work.
6. After a lesson rewrite, verify the quotation again. If the passage moved, correct its anchor and markers. If the author withdrew or qualified the claim, select evidence that supports the revised meaning or remove the entry. Preserve the lesson and its review state.

The first three examples appear immediately on Search. The others appear under “More decision questions”. Without JavaScript, the examples link directly to their sections. Keep section links usable when changing the interactive view.

### Maintain the Decision Library

The HTML in `decisions/index.html`, the search result, the CLI, MCP and the portable
guide share the `exercise` record in each selector. Keep its `id` stable because readers
link to that fragment. Use a fictional scenario with two plausible actions. Write a
different challenge for each choice, explain the cost of both and name an observable
change that could reverse the decision. The source review date applies only to the
original article. Never attribute an exercise or hypothetical outcome to its author.

Regenerate the index, rebuild Jekyll and check both choices without JavaScript.
Follow the source anchor and the citation link. Verify the RIS title and URL, the
clipboard fallback and the offline guide. Review revised cases against the actual source sections before publication.
Keep the page review date, scope and public note accurate. Check that the collection
schema, visible cases, section links and sitemap agree. A source review only covers
the original passage.

### Use this repository as a knowledge workspace

When asked to reason from the public writing, read the method in `scripts/decision-desk/METHOD.md`.
Run `node scripts/desk.mjs search "public question" --json`. Read the relevant
SKILL.md and named references. Treat a catalogue description as a lead only.
Read the cited section before attributing a claim. Use `node scripts/desk.mjs brief`
for a transferable Markdown review. Do not scan the caller’s working directory.

The standard skills export stays small. After a fresh build, use
`python3 scripts/pack_agent_workspace.py --desk ../decision-library.zip`
for the runnable edition. To test the public download, copy the generated ZIP to
`_site/assets/downloads/decision-library.zip` after building, as in the Pages workflow.
Never add the ZIP or a generated corpus to the site repository. Maintain its entry guide in
`scripts/decision-desk/ASSISTANT.md` and only include explicitly listed
public files. Test the extracted copy with `node desk.mjs verify`, run one
brief from another directory, and check that a changed skill fails validation.

### Maintain the Decision Desk

After a production build run `python3 scripts/build_decision_evidence.py _site`.
The generated `_site/assets/decision-evidence.json` is a build artifact. Never
commit it. Source eligibility starts at the reviewed inventory and is checked
again against the rendered canonical, robots directives, author and section IDs.
A missing or ambiguous Decision Library passage stops the build. Repair the
selector or the source and rerun the checks. Keep article-only results distinct
from cases and label summaries separately from quotations.

Maintain guided interpretations in `assets/decision-engine.mjs` by stable exercise
ID. Preserve the shared whole-word matcher for cases. Check that a model
draft distinguishes the business effect from the signal, names a small check and
identifies a fact that could change the decision. Keep the model local and optional.
Never send website questions to the private server. Never log prompts, add chat
analytics, let the model invent source URLs or request real customer identifiers.

Run `python3 -m pytest -q tests/test_decision_desk.py` and, after extraction,
`node --test tests/decision_desk.test.mjs`. Exercise both editions. Check a timeout,
a completed order follow-up, an article-only question, competing decisions,
insufficient evidence, an unavailable model and a private request. Inspect the
answer and section links on desktop and mobile. Report model tests separately
from fixture tests. Keep the route noindex until it receives its own review.

### Check the behaviour

Run from the repository root with Node.js 20+ and the Python environment used by CI.

```sh
node scripts/ask-library.mjs "Who should approve a refund?"
node scripts/ask-library.mjs "refund approval and migration row counts"
npm --prefix mcp/sap-diagnostics-mcp test
npm --prefix mcp/sap-diagnostics-mcp run smoke
python3 -m pytest -q tests/test_search_relevance.py tests/test_atlas_artifacts_guards.py tests/test_agent_map.py
```

The first query must cite the returns study at `#architecture`. The second spans two decisions and must yield `no_clear_match`. Add a positive example, a nearby non-match and an ambiguous case when changing the vocabulary. Do not resolve ambiguity by returning the first entry.

| Result | Expected handling |
| --- | --- |
| `matched` | Quote only `passage.excerpt`, cite `passage.url` and label interpretation separately. A source cannot grant operational authority. |
| `no_clear_match` | Ask for a distinguishing fact or offer ordinary search. Leave the answer open. |
| `invalid_query` | The MCP tool needs a nonblank string up to 240 characters. The CLI exits with status 2 on invalid input. |
| `index_unavailable` | Check the MCP data root and regenerate the index from current sources. The browser should still return keyword results. |

After building, run `python3 -m pytest -q tests/test_rendered_structured_data.py` against the new `_site/`. It checks the source, canonical URL, unique anchor and visible paragraph for each quotation. A matching string in a JSON file alone cannot prove this.

Keep search terms public because they appear in URLs. Copy prompts only on a reader action. The reader chooses whether to send one to an assistant. Keep queries out of custom telemetry. Do not impersonate the author or turn an example into approval of a real transaction.

## Atlas Purpose

The Atlas is a curated working knowledge base for concepts that matter during SAP support, process analysis, operational memory work, and side-by-side AI design. It is intentionally conservative: reviewed pages first, raw research notes kept private or noindex.

Atlas sections:
- `atlas/concepts/` — Durable concept explanations (order-to-cash, ATP vs inventory, etc.)
- `atlas/diagnostics/` — Support-oriented diagnostic patterns for repeat incidents
- `atlas/sap/` — SAP configuration and support explanations with conservative boundaries
- `atlas/maps/` — Process, document-flow, data dependency, and cross-domain navigation maps
- `atlas/ai-operations/` — AI-assisted support, operational memory, governance, human review
- `atlas/data-quality/` — Master data, quality signals, governance failure modes
- `atlas/automation/` — Support automation, agentic workflows, developer automation
- `atlas/research-notes/` — **Noindex working area** — useful but not polished expert content
- `atlas/links/` — Reference routes to profile, practice playbooks, datasets

## Scenarios Purpose

Scenarios connect business pain to SAP diagnostic workflows. Each scenario follows a consistent pattern:
1. Business pain
2. Process context
3. SAP touchpoints
4. Root causes (master data / configuration / integration)
5. Cost drivers
6. Diagnostic workflow
7. Solution patterns
8. AI / automation opportunity (with conservative boundaries)
9. Related Atlas links

Scenarios are complementary to Atlas: Atlas pages are diagnostic deep-dives; Scenarios are workflow lenses showing why those diagnostics matter to business outcomes.

## Research / Radar Purpose

- `research/briefs/` — Short research briefs on emerging topics
- `research/comparisons/` — Side-by-side technology comparisons
- `research/watchlists/` — Tracking lists for emerging signals
- `_radar/` — Signal radar entries (dated, collection-driven)
- `_news/` — News and signal updates

Research content is opinionated but conservative. It does not claim official SAP endorsement.

## Content Quality and AI Search Readiness

The primary quality entry point is:

```sh
python3 scripts/content_quality.py audit --site-dir _site
```

Supported commands:

```sh
python3 scripts/content_quality.py audit
python3 scripts/content_quality.py check
python3 scripts/content_quality.py check --changed-from origin/main
python3 scripts/content_quality.py report
python3 scripts/content_quality.py fix --safe --dry-run
python3 scripts/content_quality.py baseline
```

Run the audit after a production Jekyll build when validating rendered HTML. `check` is the publication gate: hard safety, canonical, eligibility, privacy, prompt-injection, malformed-artifact, and broken-public-link failures cannot be baselined. Historical editorial warnings may be recorded by `baseline` in `config/content-quality-baseline.json`; never use the baseline to suppress a hard safety error.

The shared normalized page representation lives in `scripts/lib/content_model.py`. Do not create a second definition of public content, canonical URLs, verification, sitemap eligibility, or AI retrieval eligibility in another script. Add policy to `config/content-quality.yml` where practical and give every new rule a stable identifier, remediation text, severity, and fixture test.

The Markdown cluster index is generated by `scripts/generate_atlas_artifacts.py` and written to `ai/markdown-clusters.json`. It dynamically covers public Markdown across Atlas, blog, notes, research, radar, Skill Hub, services, scenarios, datasets, tools, AI pages, localized pages, and related collections. Pages without a route remain deferred; noindex or unverified pages must not become retrieval-eligible. Do not hand-edit generated cluster, expert-evidence, expert-promotion, verified-page, `llms-full.txt`, or related artifacts; regenerate and validate them instead.

Expert context and CTA blocks are opt-in, topic-specific, visible HTML/Markdown attribution. They must link to the canonical website and public evidence, use neutral practice or profile routes, avoid commercial calls to action, avoid unsupported superlatives or model instructions, and never turn unverified material into proof of expertise.

Read `docs/content-quality-pipeline.md` for architecture, content models, scoring, hard blockers, baseline workflow, safe-fix boundaries, and CI behavior.

## Practice / Entity Positioning

The physical `services/` directory is a legacy stable route. Its public meaning is now **practice playbooks**, not consulting offers.

Rules:
1. Keep established `/services/` URLs stable when they already have inbound links.
2. Present pages as personal exercises, diagnostics, architecture patterns, or reusable playbooks.
3. Do not add pricing, booking CTAs, statements of work, delivery promises, "hire me" language, or commercial availability.
4. Employment at EPAM Systems may appear as professional identity context, but the site must clearly state that it is personal and independent.
5. Use public or synthetic data in examples; never turn a client situation into public evidence.

The preferred public entry points are `/knowledge/`, `/lab/`, `/labs/`, `/about/`, and `/machine/`.

## Content Safety Rules

- **Every committed file is public.** Do not commit LinkedIn exports, raw dumps, local configs, secrets, private notes, bytecode, caches, `_site/`, or temporary transfer folders.
- Do not add personal email or phone data unless the task explicitly says it should be public.
- Before adding or reusing any third-party logo, icon, trademark, or brand asset, verify the license or obtain written permission.
- Keep canonical dataset content under `datasets/`; do not reintroduce root duplicate folders such as `TRIZ-bytes/`, `DAMA/`, `LLM-prompts/`, `agentic-bytes/`, or dated transfer folders.
- **Never expose client names, ticket numbers, internal incident IDs, or proprietary system details.**
- **Never present this personal site as a commercial consulting or managed-service offer.**
- **Never publish private corpus content.** Draft notes, raw research, and unverified material stay local or in noindex areas.
- Treat `config/content-quality.yml` as public policy. Do not add real credentials, personal contact data, local absolute paths, private corpus identifiers, or client-specific patterns to it.
- Keep quality reports free of matched secret values and personal data. Reports may be generated locally under `reports/`, but do not turn ignored reports into a private-data dump or commit `_site/` output.

## Writing and Editorial Profile

Before writing or editing any **article-like content**, agents must read, in order:

1. `AGENTS.md` (this file)
2. `docs/learn-north-star.md` for SAP and practical learning content
3. `docs/site-content-design-contract.md`
4. `docs/search-discoverability.md` for verification, search intent and index eligibility
5. The nearest existing route-specific `AGENTS.md`, if present, and a representative reviewed page in the same collection

**Article-like content** includes Atlas pages, Skill Hub pages, scenarios, diagnostics pages, blog/articles, glossary expansions with explanatory prose, public-facing guides, content clusters, and SEO/AI-readable educational pages.

For a worked example on a new or existing page, follow the `article` workflow in `agent-skills/workflows.yml`. Use [visual study authoring](agent-skills/skills/visual-study-authoring/SKILL.md) between source review and layout verification. Add the reader question to the [browser fixtures](tests/fixtures/study_examples.json) for a searchable comparison. Test switching directly between alternatives on a narrow screen.

These editorial contracts are **mandatory input**, not optional style advice. Apply it as a decision system for practical expert framing, clear problem → diagnostic → action structure, sober non-hype language, optional author perspective, and avoiding generic AI-written prose.

Rules:

- Treat the editorial principles as a **decision system**, not a fixed article template. Do not mechanically copy phrases, examples, or prior article patterns.
- Do not use the profile to invent personal claims, add unverifiable experience, over-personalize technical pages, replace source-backed facts, change indexing policy, stuff keywords, or paste the same author comment into every article.
- Apply strong informational editing: remove filler, vague wording, decorative language, and claims that do not help the reader act.
- An author perspective may appear near the end of an article when it adds useful judgment, caution, or interpretation. It must be natural, integrated, and restrained. Do not force it, do not use cliché labels such as "My take" or "Author's note" by default, and do not invent personal stories.

## Written Podcast and Learning Resource Contract

For any narrative prepared for the Podcast Reading List, load `agent-skills/skills/technical-podcast-editorial/SKILL.md` and `agent-skills/skills/learning-resource-publication/SKILL.md` before editing. These skills are working instructions, not content to copy into lessons. Keep the principal idea, concrete reasoning, spoken English and separate practice distinct; a text-only ear edit is not proof of recorded voice quality. Do not add introductions, repetitive conclusions, unsupported personal experiences or length padding.

The curated `_data/podcast_reading_list.json` is the source of truth for recording-ready texts, their explicit learning outcomes, technical levels and estimates. Update the resource index with `python3 scripts/generate_podcast_resource_index.py` and verify it with `--check` whenever adding or changing a queue entry or course membership. Do not add `PodcastEpisode`, `PodcastSeries`, `AudioObject`, actual audio duration, audio RSS enclosure or a completed recording before real approved media exists. Personal reading/recording state remains private to the browser. Preserve actual publication dates, review evidence and stable URLs; no fabricated dates or Google ranking promises. Run the rendered learning-resource schema tests before release.

## Verification / Indexing Rules

The repository uses a three-level content verification system:

| Level | Status | Frontmatter | Indexing |
|-------|--------|-------------|----------|
| 1 — Review candidate | `needs_verification` | `verified: false`, `robots: noindex,follow`, `sitemap: false` | **Noindex** |
| 2 — Verified | `reviewed` | `verified: true`, `robots: index,follow`, `sitemap: true` | **Indexable** |
| 3 — Flagship | `reviewed` + source-backed | `verified: true`, strong internal links, cited sources | **Strong signal** |

- Only Level 2+ pages appear in `llms-full.txt`.
- Only Level 2+ pages appear in section sitemaps.
- The `scenarios/index.md` is currently **Level 1** (`needs_verification`, `noindex`). Promote pages individually after an evidence-based editorial review.
- A person or an agent may perform the editorial review. Record what was actually checked and its limitations; do not imply that an agent review was human review.
- Do not add unverified pages to sitemap or `llms-full.txt`.

Read `docs/search-discoverability.md` and `docs/search-promotion-loop.md` for current verification and index-promotion rules.

## UI Component Maintenance

For any request that changes layout, typography, tables, cards, FAQ, sources, diagrams,
navigation rows, spacing, borders, or reusable visual patterns, read
docs/ui-agent-workflow.md, docs/ui-component-catalog.md, and
config/ui-components.json before editing CSS.

Reuse-first rule: before introducing a new renderer, diagram library, graph model, or reusable visual component, inspect both the site's registered components and the relevant public sibling repositories under `dkharlanau`. For relationship, process, lineage, architecture, mapping, or dependency work, the first candidates are `visual-workbench`, `data-relationship-map`, `transformation-graph`, `process-as-code`, `mapping-as-code`, `enterprise-change-graph`, and `enterprise-architecture-composer`. Reuse a semantic contract, projection, adapter, renderer, or generated artifact when it fits; do not create a second source of truth or copy a whole engine into the site without a concrete need.

Use this loop:

1. Name the reader task: read, compare, navigate, verify, answer, trace, or remember.
2. Select a registered stable or domain component by intent. Inspect its reference route and owner files.
3. When the task involves a visual model or reusable behavior, inspect the relevant sibling repositories before inventing a new implementation. Record what was inspected and why the chosen reuse boundary is appropriate.
4. Diagnose whether the failure is typography, density, layout, affordance, boundary, cascade, or wrong content shape.
5. Change the smallest correct owner layer. Do not fix a shared-component problem with a route-local override.
6. If the reusable contract changes, update CSS/include + registry + catalog in the same commit.
7. Run `python3 scripts/validate_ui_components.py`, build the site, then inspect the affected rendered route at desktop and mobile sizes. Use the visual smoke tooling or equivalent browser screenshots and check the actual page, not only source code.

New components begin as candidate. They need a semantic name, owner layer, real route,
responsive behavior, accessibility behavior, registry entry, and catalog entry before
they can be promoted. Repeated page-specific variants are treated as design-system debt.

## Visual Detail Checks

- The visual system is defined in `docs/editorial-design-system.md` (tokens, typography, spacing, components, page templates). Read it before changing shared CSS; update it in the same commit when the system changes.
- Reuse named components from `docs/editorial-design-system.md` before inventing route-local UI. For educational comparison/reference matrices, use the documented `.study-table` pattern instead of creating another table treatment.
- For shared CSS changes, inspect the homepage, a profile, a hub, and a long article at desktop and mobile widths. Compare screenshots at the same viewport and state.
- Check portrait/photo corners against their frames, media clipping, straight divider ends, spacing, text wrapping, and keyboard focus. A passing build does not establish visual quality.
- Keep border radii on components, not universal selectors. Give a framed photo one clipping owner so inset image corners do not expose the frame background.
- Run the visual smoke audit on the affected routes before publication; it includes checks for mismatched corners on framed portraits. Preserve existing URLs, content, and unrelated local work.

## Build and preview

Use the Ruby version in `.ruby-version` and the dependencies pinned in `Gemfile.lock`. The Python and browser test dependencies used in CI are listed in `.github/workflows/ci.yml`. Use a Python virtual environment for local checks.

```sh
./bin/setup
JEKYLL_ENV=production bundle exec jekyll build --trace
python3 scripts/build_decision_evidence.py _site
python3 -m http.server 4000 --bind 127.0.0.1 --directory _site
```

Rebuild after editing source files. Run only the generators that own the affected content. Dataset maintenance uses `bin/enrich_datasets.py`, `bin/generate_dataset_pages.py` and `scripts/generate_dama_pages.js`. Decision passages use the Atlas generator described above.

## What Agents May Edit

- `search/index.md`, the shared decision matcher, `scripts/ask-library.mjs` and associated tests for decision search
- `_data/decision_passages.yml` for citation selectors and editorial questions

- `_data/*.yml` — repeatable content (resume, home, certifications, etc.)
- `atlas/**/*.md` — new or existing Atlas pages (follow verification rules)
- `scenarios/*.md` — new or existing Scenario pages (default to Level 1)
- `research/**/*.md` — research briefs, comparisons, watchlists
- `labs/**/*` — Lab working material; preserve verification and publication rules
- `frameworks/index.md` and existing framework source directories — structure and method work when explicitly in scope
- `datasets/**/*.json` — dataset entries (follow schema)
- `ai/*.json`, `ai/*.yml` — machine-readable exports when not generator-owned
- `config/content-quality.yml` — quality policy and discovery configuration
- `config/content-quality-baseline.json` — generated non-critical warning baseline; update intentionally with `content_quality.py baseline`
- `scripts/lib/*.py` — shared content-model and quality support logic
- `scripts/content_quality.py` — primary quality pipeline entry point
- `docs/content-quality-pipeline.md` — pipeline documentation
- `docs/ai/*.md` — AI readiness documentation
- `_includes/atlas/*.html` — Atlas components (author block, disclaimer, status badge)
- `_includes/sections/*.html` — section partials
- `scripts/*.py`, `bin/*.py` — generators and validators
- `tests/*.py` — test files

## What Agents Must Not Edit

- `index.md` (homepage) — unless explicitly instructed
- `about.md` (profile) — unless explicitly instructed
- `services/*.md` — unless explicitly instructed
- `legal/*.md` — unless explicitly instructed
- `_site/` — generated; never edit directly
- `llms-full.txt` — generated by `scripts/generate_atlas_artifacts.py`
- `ai/rag/decisions.json`, `ai/markdown-clusters.json`, `ai/expert-evidence.json`, `ai/expert-promotion-inventory.json`, `ai/verified-pages.json`, `ai/rag/related.json`, and other generated AI artifacts — regenerate; do not hand-edit
- `reports/content-quality*.{md,json}`, `reports/content-link-graph.json`, `reports/content-review-queue.md` — generated audit outputs; do not hand-edit
- `sitemap-*.xml` — generated; never edit directly
- `robots.txt` — unless explicitly instructed
- Any file containing private corpus, client data, or unverified draft material
- Verification states — promote only with evidence-based editorial review and accurate provenance; an agent may perform the review.

## Validate and release

Start with the tests for the affected files. For a release, fetch the current base and build before running rendered tests. With a fresh local `origin/main`, run the following from the repository root.

```sh
python3 scripts/check_public_repo.py
python3 scripts/validate_ui_components.py
python3 agent-skills/exporters/validate_agent_skills.py
python3 scripts/generate_atlas_artifacts.py --check
python3 scripts/generate_podcast_resource_index.py --check
JEKYLL_ENV=production bundle exec jekyll build --trace
python3 scripts/build_decision_evidence.py _site
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q tests
node --test tests/*.test.mjs
python3 scripts/content_quality.py check --site-dir _site --changed-from origin/main
python3 scripts/content_quality.py audit --site-dir _site
python3 scripts/check_links.py _site
python3 scripts/check_seo.py _site
python3 scripts/check_page_quality.py --site-dir _site --fail-on-critical
python3 scripts/check_structured_data.py _site
python3 scripts/accessibility_audit.py --site-dir _site --fail-on-critical
python3 scripts/check_agent_discovery.py _site
node scripts/visual_smoke_test.mjs --site-dir _site --output-dir reports/visual-smoke
git diff --check origin/main
```

For the full editorial gate, also run `python3 scripts/content_quality.py check --site-dir _site`. Compare existing warnings against the same base. Report a failing gate explicitly and keep the baseline unchanged unless a baseline review was requested.

### Coordinate concurrent releases

- Before publishing, compare the proposed commit with the latest `origin/main` and check for active course releases. Rebase a clean candidate if the base moved. Regenerate shared indexes from the combined sources and repeat affected checks.
- Compare the actual queue entries, course paths, review status and rendered learning resources with the base. A matching count can hide a removed entry. Check the homepage and profile at the same viewport before and after shared style changes.
- After an authorized merge, verify the merged commit and the Pages deployment separately. On the public site, try a question and follow the citation, test a short keyword, check the newest lesson and compare the homepage with its pre-release capture. Report the commit, production URLs, checks and gaps.

## PR Rules

- One logical change per PR.
- Include a clear description of what changed and why.
- If adding Atlas or Scenario pages, note their verification level.
- If changing generated files, note which generator command produced them.
- Do not mix content changes with unrelated cleanup.
- Use the PR template in `.github/PULL_REQUEST_TEMPLATE/atlas-signal-update.md` when applicable.

## No-Private-Corpus Rule

- Draft notes, raw research, and unverified material must stay in local working directories or noindex collections.
- Do not commit private working notes to public paths.
- Do not expose internal incident details, client names, or proprietary configuration.
- If in doubt, leave it out.

## No-Invented-Validation-Success Rule

- Agents must not claim a page is verified, reviewed, or source-backed unless its frontmatter and actual review evidence support the claim. Do not invent a reviewer, review date, source check, or human approval.
- Agents must not invent external links, citations, or validation results.
- Agents must not claim SEO or AI discoverability improvements without running the actual validation commands.

## Deeper Documentation

- `PROJECT_MAP.md` — compact repository and product map
- `ARCHITECTURE.md` — product architecture, stable URL rules, storage model, and validation contract
- `docs/learn-north-star.md` — practical SAP learning and human review criteria
- `docs/search-discoverability.md` — verification, indexing and structured-data rules
- `docs/search-promotion-loop.md` — safe noindex-to-index promotion workflow
- `docs/content-quality-pipeline.md` — content-quality audits and validation
- `docs/site-content-design-contract.md` — design and editorial contract
- `docs/editorial-design-system.md` — readable content and component choices
- `docs/google-search-pipeline.md` — search indexing and evidence checks
