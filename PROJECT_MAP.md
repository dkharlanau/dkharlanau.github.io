# PROJECT_MAP.md

Compact map of `dkharlanau.github.io`.
Last updated: 2026-08-18.

## Local change review

Run from the repository root. These commands make no model calls and never push, merge, submit URLs or change publishing settings.

| Question | Local command |
|---|---|
| Which publication warnings need work? | `scripts/site warnings --refresh` audits the current production build. Use `scripts/site warnings` to read the last snapshot. |
| Where does a generated dataset page come from? | `scripts/site map /datasets/view/ams/ams-050/` identifies the record, manifest and generator. |
| What did I change, including staged, unstaged and untracked paths? | `python3 scripts/site_map.py` |
| What does the branch change? | `python3 scripts/site_map.py --base <local-ref>` |
| Which routes load a shared asset? | `python3 scripts/site_map.py assets/css/article-engine.css` |
| Which file owns this page? | `python3 scripts/site_map.py /labs/enterprise-context/sales-order/` |
| Which focused checks apply? | Append `--check` to run the suggested local commands. Inspect any unclassified paths. |
| Where is a mechanism taught? | `python3 scripts/site_review.py find shipping point --limit 3` |
| Which released source supports it? | `python3 scripts/site_review.py brief sales-order --step DET-SD-SHIPPING-POINT` |
| Does a compiled article reproduce? | `python3 scripts/site_review.py check pricing` or `check sales-order` |
| Where could a visual explanation help? | After a production build with Decision Desk evidence, use `scripts/site study` or `scripts/site study atp`. See the [review workflow](scripts/article-engine/README.md#review-the-next-article). |
| What does the reader see? | `python3 scripts/site_review.py visual sales-order` builds a fresh local `_site`, then checks desktop and narrow layouts. Other Labs routes use the standard visual smoke test with external requests blocked. |

The map uses the normalized content model for Markdown and HTML sources with resolved permalinks. It follows literal data references, includes, layouts, known generator owners and component registry entries. Shared-template consumers are conservative possibilities. Actual asset consumers come from HTML in the last `_site` snapshot, which can be missing or stale. It does not evaluate Liquid branches, client-side imports, aliases, text substitutions or every generator. A removed file or an empty impact set needs manual review. A clean result from `--check` only covers the listed checks.

Two disposable indexes live under `reports/local-review/`. `site-map.json` stores routes, template dependencies, incoming links and rendered resource references. `coverage.json` holds the Labs audit described in the repository at `scripts/article-engine/ARCHITECTURE.md`. Source content fingerprints include uncommitted changes. Built HTML uses size and nanosecond modification time. Use `--refresh` to force a scan. Checks and builds always run afresh. `impact.json` contains the latest plan and each run has separate logs. The ordinary terminal summary is usually sufficient. For a source dispute pass a single mechanism, matching evidence and missing inputs. For a visual dispute pass the actual screenshot. No token or billing estimate is inferred from file sizes.

`visual` requires local Bundler dependencies, Playwright Core 1.55.0 and Chrome. It replaces the generated site in the current checkout. Keep a baseline in a separate output directory. Build the release-only downloads and structured metadata separately as described in AGENTS.md. The portable Decision Desk includes the skills and reference files. The repository scripts require the site checkout.

### Review warnings on the Mac

1. Build the checkout and run `scripts/site warnings --refresh`. The command requires a built `_site`. It never rebuilds the site or changes the baseline. An outstanding warning gives a nonzero exit and still produces a report.
2. Save `reports/content-quality.json` outside the build, for example with `cp reports/content-quality.json reports/local-review/before.json`. Grouping uses the native rule, content model and owning directory. Use `--historical` for the older backlog. Use `--limit 5` to keep output short.
3. Use `scripts/site map` on one representative path. Check the template and data first. A directory needs working destinations, a table needs field and usage guidance, and a worked example needs a relevant source. Preserve review and indexing flags. An illustrative case cannot verify a product claim.
4. After a dataset change run `python3 bin/generate_dataset_pages.py --preserve-landing` and inspect the diff. After rebuilding, run `node tests/dataset_reader.browser.mjs _site` for the narrow header, structured fields, keyboard navigation and raw JSON fallback.
5. Run `scripts/site warnings --refresh --before reports/local-review/before.json`. Review `reports/local-review/warnings.json` for resolved and introduced findings, missing pages, model changes and publication drift. The comparison uses the current baseline for both reports. Use the same baseline and quality configuration throughout. A changed model still needs a reader-task review. Compare the actual rendered output and run the normal publication gates separately.

### Local maintenance commands

| Task | Command | Review |
| --- | --- | --- |
| Suggest taxonomy | `scripts/site topics` | Reads the native missing-topic findings and proposes collection and page slugs for Skill Hub, its research notes and glossary entries. No network calls or source writes. |
| Apply a reviewed subset | `scripts/site topics --apply reports/local-review/approved.json` | Copy selected objects from `reports/local-review/topics.json` into a separate JSON array without editing their values. Inspect the diff. Existing tags and topics are left alone. A changed hash, duplicate or unexpected path stops preflight. Writes are per file. Check Git after any interruption. |
| Maintain the dataset reader | `python3 bin/generate_dataset_pages.py --preserve-landing` | The manifest identifies the records. Curate directory titles and descriptions plus optional page titles, descriptions and checks in `scripts/dataset_reading.json`. Use `collection/id` keys. Keep record names, data and citations in their original sources. Test regeneration with `python3 -m pytest -q tests/test_dataset_research_references.py`. |
| Check a content-only batch | `scripts/site preserve --base <local-ref>` | After regeneration, compare the working tree with an exact local commit. Review `reports/local-review/preservation.json`. The command flags additions as well as losses. Inspect deliberate inventory changes separately. |
| Refresh public agent downloads | `python3 scripts/refresh_static_public_artifacts.py` | Rebuild the site and regenerate the corpus and two ZIP files committed for source-based Pages publishing. Review the diff. The archive records the source revision used before the generated files are committed. CI compares the stored outputs with a fresh build. |
| Review mixed markup | `python3 scripts/review_markdown_tables.py --site-dir _site` | Render each flagged source table with bundled Kramdown and compare every cell, its order and links with the built page. Visual and accessibility checks remain separate. The rendered Markdown gate runs this automatically. |
| Require an empty queue | `scripts/site warnings --strict --refresh --before reports/local-review/before.json` | After rebuilding, fail on every warning, including a previously resolved baseline finding. The default publication gate stays unchanged. The JSON comparison separates `historical_resolved` and `historical_returned` from new regressions. |

The preservation check compares Atlas and verified page identities, review state, expert context, retrieval edges, dataset paths and actual Career Factory decisions. It separately compares the homepage and profile sources, podcast queue and index, expert links, audit policy and baseline byte for byte. It ignores revised prose and timestamps on generated exports. It reports heuristic skill suggestions and derived workbook priorities separately for review. Those two counts are advisory. Check changed downloads, rendered links, layout and actual reader interaction separately. Neither a clean audit nor intact mappings certify the claims in an article.

## Product Architecture

The public repository has many physical directories, but the site is organised around six product areas. The sixth area is a non-commercial practice layer kept on legacy URLs. Do not mirror every directory in the global navigation.

| Product area | Primary route | Purpose |
|---|---|---|
| Profile | `/`, `/about/`, `/cv/` | Identity, experience, certifications, public profile |
| Knowledge | `/knowledge/` | Human knowledge entry point for Atlas, Scenarios, Research, Journal, and Notes |
| Labs | `/labs/` | Active workspaces for SAP Enterprise, AI architecture, Business AI, operational protocols, interview readiness, and assessment practice |
| Frameworks | `/frameworks/` | Reusable methods: TRIZ Digital, Decision Design, Reusable Data Procedures, operational protocols |
| Machine layer | `/machine/` | Technical map for datasets, AI-readable exports, skills, tools, and MCP packages |
| Practice | `/services/` | Legacy stable routes for problem-led playbooks and exercises; not a commercial signal |

The global navigation should stay product-level. Deep domain navigation belongs inside the relevant product.

### Decision Lab foundation

The six product areas are connected by the canonical [SAP Enterprise & Business AI Decision Lab thesis](docs/decision-lab-product-thesis.md). Its north-star chain links a business problem to process, decision, evidence, architecture/control, outcome, and a reusable Lead recommendation.

Business AI graph and data work must use `_data/labs/business_ai/contract.yml`, explained in [`docs/business-ai-data-contract.md`](docs/business-ai-data-contract.md). New graph artifacts, analytics, and agent context are views over this contract, not new sources of truth.

## Canonical Route Rules

- Keep established deep URLs stable unless there is a strong technical reason to move them.
- Prefer a hub or alias over a mass directory move. A clean taxonomy is not worth breaking external references.
- `/labs/enterprise-context/` remains the canonical physical route for the SAP Enterprise workspace. In UI copy, call the workspace **SAP Enterprise** because its scope now covers far more than context.
- `/lab/` is the canonical **Enterprise Engineering Toolkit** launcher for executable process, decision, integration, mapping, reconciliation, graph, cutover, architecture, visual, and SAP operations tools. `/labs/` remains the learning and assessment product hub.
- `/labs/reusable-data-procedures/` is a compatibility route that redirects to the canonical `/reusable-data-procedures/` workspace.
- `/triz/`, `/ddd/`, and `/reusable-data-procedures/` remain canonical framework routes even though they are grouped under `/frameworks/` in navigation.
- Generated artifacts, sitemaps, and AI exports must not be hand-edited when a generator owns them.

## Knowledge

| Section | Path | Role |
|---|---|---|
| Knowledge hub | `knowledge/index.md` | Routes users to the correct knowledge maturity and format |
| Atlas | `atlas/` | Curated concepts, diagnostics, SAP notes, maps, data quality, automation, AI operations |
| Scenarios | `scenarios/` | Business pain mapped to process context and diagnostic workflow |
| Research | `research/` | Briefs, comparisons, watchlists, working evidence |
| Journal | `_blog/`, `blog/` | Long-form analysis |
| Notes | `_notes/`, `notes/` | Short-form working observations |
| Radar / News | `_radar/`, `_news/`, `radar/`, `news/` | Dated signals and updates |

## Labs

`labs/` is for active exploration and practice, not for every reusable method.

| Workspace | Physical path | Scope |
|---|---|---|
| SAP Enterprise | `labs/enterprise-context/` | SAP business domains, processes, logistics, data, integration, development, analytics, industries |
| AI Ready | `labs/ai-ready/` | Data, RAG, MCP, agents, evals, security, deployment, production decisions |
| Business AI | `labs/business-ai/` | Process → AI job → pattern → technology → control → outcome → evidence |
| Operational Protocols | `labs/templates/` | RCA, incident response, integration failures, runbooks, cutover, hypercare |
| Interview Readiness | `labs/interview-readiness/` | Interview roadmap, questions, project stories, mixed practice, and browser-local progress across SAP Lead domains |
| SAP Lead Assessment | `labs/assessment/` | Cases, mocks, review, reasoning levels, evidence coverage, progress |

### Interview Readiness relationship

Interview Readiness is a preparation layer over existing Labs. It does not duplicate SAP or AI source material.

- `roadmap/` records four topic states: Not reviewed, Refreshed, Can explain, Can defend.
- `questions/` provides explain, trace, diagnose, design, challenge, and Lead-level prompts.
- `stories/` stores browser-local interview stories structured around context, role, decision, trade-off, result, and lesson.
- `practice/` mixes Sales, Logistics, Integration, AI, and Lead judgment into a balanced session.
- `progress/` combines roadmap depth, practice history, and story coverage.
- Browser-local Interview Readiness state is separate from the scored attempt history used by `labs/assessment/`.

### SAP Enterprise domain map

The existing `labs/enterprise-context/` tree is intentionally not mass-moved. Treat it as a graph with several domain families:

- **Core context:** `domains/`, `model/`, `frameworks/`, `industries/`, `deployment-models/`
- **Sales:** `sales-processes/`, `sales-order/`, `pricing/`, `atp/`, `shipping/`, `billing/`, `credit/`, `tax/`, `condition-contract-management/`, `sales-analytics/`, `sales-diagnostics/`
- **Procurement and logistics:** `procurement/`, `inventory-management/`, `material-behavior/`, `ewm/`, `transportation-management/`, `production/`, `quality-management/`
- **Master data:** `master-data/`, `mdg/`, `data-governance/`, `data/`
- **Technology:** `integrations/`, `integration-operations/`, `development/`, `business-ai/`, `end-to-end-analytics/`, `iot-devices/`
- **Cross-functional / industry:** `automotive-jit/`, `finance-logistics/`, `logistics-capabilities/`

A topic may belong to several families. Do not duplicate it only to satisfy the directory tree. Express cross-domain meaning through links, metadata, and graph relationships.

## Frameworks

| Framework | Canonical path | Purpose |
|---|---|---|
| TRIZ for Digital Systems | `triz/` | Contradictions, separation operators, resource scan, digital patterns, cases, workbench |
| Decision Design | `ddd/` | Decision canvas, structured decision model, schemas, examples, agent context |
| Reusable Data Procedures | `reusable-data-procedures/` | Repeatable file discovery, mapping, validation, procedure execution and governance |
| Operational Protocols | `labs/templates/` | Reusable operational analysis and execution protocols |

Frameworks must remain reusable across SAP, AI, data, and general digital-system cases.

## Machine Layer

| Area | Path | Purpose |
|---|---|---|
| Datasets | `datasets/` | Canonical machine-readable data collections |
| AI-readable exports | `ai/` | JSON/YAML indexes, discovery maps, evidence, generated exports |
| Skill Hub | `skill-hub/` | Human-readable capability map |
| Agent Skills | `agent-skills/` | Portable installable agent skill packages |
| Agent Tools | `agent-tools/` | Static public tool descriptions |
| MCP | `mcp/` | Source and documentation for local MCP packages; GitHub Pages does not execute them |
| Discovery | `.well-known/` | Machine discovery and agent skill manifests |
| Search | `search/` | Human search surface |

## Practice and Profile

- `services/` keeps stable historical URLs but now contains personal practice playbooks, diagnostics, and technical exercises. It is not a commercial service catalogue.
- `about.md`, `cv/`, `certifications.md`, `education.md`, and `publications.md` form the public profile layer. Current employment at EPAM Systems is identity context; the site remains personal and independent.
- Localised home/profile routes live under `de/`, `fr/`, `es/`, `it/`, `nl/`, `pl/`, `pt-br/`, `ar/`, and `zh-cn/`.

## Platform and Build Directories

| Directory | Purpose |
|---|---|
| `_data/` | Jekyll data and structured content inputs |
| `_includes/` | Shared components, navigation, SEO, product partials |
| `_layouts/` | Shared page structure |
| `assets/` | CSS, JavaScript, images, icons |
| `config/` | Content-quality and discovery policy |
| `docs/` | Internal project documentation and contracts |
| `scripts/`, `bin/` | Generators, validators, maintenance tools |
| `tests/` | Automated test suite |
| `.github/` | CI workflows and PR templates |
| `legal/` | Public policies |

## Generated Artifacts

Common generated files include `_site/`, `llms-full.txt`, Atlas manifests and AI indexes, sitemap files, quality reports, and other outputs named by their generators. Never edit generated output to fix the source problem. Fix the source or generator, regenerate, and validate.

## Link Integrity

Structural changes must preserve link integrity.

Minimum validation before merge:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest tests
python3 scripts/check_public_repo.py
bundle exec jekyll build --trace
python3 scripts/check_links.py _site
python3 scripts/check_seo.py _site
python3 scripts/content_quality.py check --site-dir _site
python3 scripts/generate_atlas_artifacts.py --check
```

CI contains additional indexing, sitemap, date, accessibility, AI-endpoint, and Lab publication checks. A structural PR is not ready while required CI checks are failing.

## Where New Work Goes

Use the problem type, not the technology name, to choose the home:

- Durable reviewed explanation → `atlas/`
- Business problem / diagnostic workflow → `scenarios/`
- Fast-moving cited evidence → `research/`
- Active SAP / AI exploration, interview preparation, or assessment practice → `labs/`
- Reusable reasoning or execution method → existing framework under `/frameworks/`
- Canonical structured data → `datasets/`
- Generated or curated machine endpoint → `ai/`
- Portable agent capability → `agent-skills/` or `agent-tools/`

Do not create a new root directory simply because a topic has become large. First decide whether it is a domain inside an existing product, a reusable framework, or a machine-facing representation of existing knowledge.
