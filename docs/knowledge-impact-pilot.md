# Knowledge impact pilot — ENDGAME-inspired engineering experiment

Date: 2026-12-06. Status: experimental, editorial tooling only.

## Diagnose

The site already has a canonical content model, a site-wide Markdown inventory, a reviewed Atlas graph, an evidence and publication policy, agent skills and generated discovery artifacts. Preserve these assets. In particular, PR #570 proposes library evidence retrieval, and PR #569 covers AI factories learning material; this pilot intentionally does not alter either feature or any course page.

The missing capability addressed here is a bounded inverse navigation query: when a page is edited, which other pages explicitly link to it through their `related` metadata and might merit inspection? This is not a claim-dependency graph.

## Reference and decisions

ENDGAME's khub was inspected at commit [810fb1d](https://github.com/endgame-build/khub/tree/810fb1df4495f92cd1b6292a5e58ac1fce41e905). The [README](https://github.com/endgame-build/khub/blob/810fb1df4495f92cd1b6292a5e58ac1fce41e905/README.md), [concepts](https://github.com/endgame-build/khub/blob/810fb1df4495f92cd1b6292a5e58ac1fce41e905/docs/concepts.md), [schema](https://github.com/endgame-build/khub/blob/810fb1df4495f92cd1b6292a5e58ac1fce41e905/docs/schema.md), [CLI](https://github.com/endgame-build/khub/blob/810fb1df4495f92cd1b6292a5e58ac1fce41e905/docs/cli.md), Apache-2.0 LICENSE and NOTICE were reviewed. This implementation is independently authored; no khub code, ontology files or branded assets are vendored.

| Pattern | Decision |
| --- | --- |
| Git-backed entities, derived graphs | Adopt: existing Markdown and YAML remain canonical; graph is ephemeral. |
| Single-sided relations and derived inverses | Adopt: traverse existing related fields without writing reverse edges. |
| CLI and machine-readable output | Adopt: local, bounded, deterministic JSON; no new runtime or service. |
| Typed ontology | Evaluate only after the existing site and Business AI contracts are mapped. Do not create a second canonical model. |
| Structural validation vs truth | Adopt: findings are editorial leads; human review and existing hard publication gates remain authoritative. |
| Exact search, evidence retrieval | Reuse PR #570 if accepted; do not build competing search. |
| Freshness, verification per content revision | Next experiment; modification date is not proof of verification. |
| Write-back and automatic promotion | Defer: public repo safety, authorization and review remain mandatory. |
| khub binary and OKF/Ossie interoperability | Isolated evaluation only, after checking pinned release, provenance, licenses and runtime costs. No installation in this PR. |

## Prove

Run from the repository root:

    python3 scripts/knowledge_impact.py check
    python3 scripts/knowledge_impact.py impact /atlas/ --depth 2 --limit 30
    python3 scripts/knowledge_impact.py impact atlas/index.md
    python3 scripts/knowledge_impact.py --snapshot ai/markdown-clusters.json check
    python3 -m pytest tests/test_knowledge_impact.py

The default mode reuses the existing generator in check mode, building the inventory in memory from the current checkout. Snapshot mode is explicit and labels potentially stale inputs. The query walks inbound navigation edges breadth-first; chains are shortest paths, cycle-safe, deterministic, and bounded by depth and result limit. A source path or route can be a starting point. An ambiguous route fails rather than resolving arbitrarily. The graph contains only routable inventory entries; review eligibility is copied from the existing policy. Output contains paths and flags, not page bodies. No network, write-back, new public endpoint or publication occurs.

A link may be unrelated to a claim, point to a non-Markdown HTML page, or be missing from the inventory. An isolated page may be intentionally standalone. Neither finding is automatically a defect. An unreviewed target can be an editorial lead; it cannot be promoted to evidence by this query. Do not use the result as a semantic dependency graph or as a substitute for link checks, source reading or human review.

### Evaluation protocol

1. Freeze a clean base commit; record graph coverage from check and preserve the report locally.
2. Select 15 real, public change scenarios across Atlas, SAP and AI Engineering before viewing candidate results. For each, an editor records relevant cross-page review targets independently, including negative and no-link cases.
3. Compare manual navigation with assisted review under the same task instructions. Record time, inspected pages, relevant pages found, false positives, missed links, and review-boundary violations. Label noindex candidates as editorial only.
4. Report precision and recall against the independently recorded set, median review time, and number of missed material changes. These measure the workflow, not knowledge accuracy. Report raw counts and limitations; no invented performance claims.
5. Proposed adoption gate: zero false claims of review eligibility, zero writes, no duplicate canonical model, and no degradation of relevant-target recall. Aim for 20% median review-time reduction; treat that as a hypothesis, not a result. If coverage is inadequate, retain the CLI as an exploratory tool.

Unit tests cover normalization, duplicates, cycles, depth/limit, review status, missing targets, and read-only snapshot use. A live smoke test projects the real inventory without writing. No measurement results are claimed here.

## Scale backlog — sequenced, not approved for publication

| Priority | Experiment | Exit criterion |
| --- | --- | --- |
| P0 | Run coverage and independently labeled change-impact tasks | Recorded baseline, false-positive/negative analysis, pass adoption gate. |
| P1 | Revision-bound review receipt | Test one public synthetic claim; any meaningful content edit invalidates its receipt without changing review status automatically. Define canonical hash inputs and reviewer authority. |
| P1 | Typed links pilot | One small existing Atlas or course cluster; distinguish prerequisite, explains, supports, contradicts and supersedes. Require explicit source attribution; preserve navigation links. No inferred links presented as facts. |
| P1 | Agent context budget | Use existing evidence lookup plus graph scope in paired tasks; compare recall, tokens, time and unsupported statements. |
| P2 | Knowledge freshness triage | Rank candidates using explicit review intervals and source changes; never infer truth from Git dates. |
| P2 | Ontology compatibility | Map existing content and Business AI contracts to a minimal OKF/Ossie export; evaluate isolated khub workspace using a pinned version and synthetic data. No duplicated authority. |
| P2 | Course transfer | After PRs #569/#570 settle, propose a hands-on AI Engineering lesson on read-only impact analysis, review receipts and graph-vs-RAG tradeoffs using measured results. |
| P3 | Agent maintenance loop | Diagnose → propose → test → evidence challenge → human approval → merge. Measure rejected suggestions, regressions, cost and lead time. No autonomous publication. |

The site remains the canonical learning and knowledge system. Use existing validation, CI, and review policies for all future experiments.
