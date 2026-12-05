# Find evidence and resume library work

From a clone of this repository, run the following commands in a Python environment with PyYAML. On a fresh machine, use `python3 -m venv .venv`, activate it, then run `python -m pip install PyYAML`. The lookup reads the checkout. Only `--live` needs network access. The public GitHub API requires no key for this small run.

~~~sh
python3 scripts/library_evidence.py --mode reader 'IDoc status 51'
python3 scripts/library_evidence.py 'What does the draft research on compact documentation measure?'
python3 scripts/library_evidence.py --verify-claim
python3 scripts/library_evidence.py --live 'Which PR holds the current course candidate?'
python3 scripts/library_evidence.py --live 'Which PR holds the current course candidate?'
~~~

Read the source at the printed file and line (tool catalog entries use a tool ID). Check the status and the surrounding paragraph before citing it. An editor can use a draft or a catalog artifact as a lead. Reader mode requires a current eligible source and matching generated inventories. A weak match produces “Insufficient evidence.” A register match directs the next session to the existing decision. Look for an open issue or PR before adding a signal to the [course register](../labs/ai-ready/engineering-course/COURSE_PROGRESS.md). Preserve the question, evidence, owner and next action in its row. Lookups perform no writes. GitHub errors leave live status unknown.

A fresh session can fetch `pull/570/head` into a separate worktree, open this file and resume `LIB-COURSE-CANDIDATE`. Its fix lives in [#570](https://github.com/dkharlanau/dkharlanau.github.io/pull/570), stacked on [#569](https://github.com/dkharlanau/dkharlanau.github.io/pull/569). On 4 December 2026, two consecutive live runs found the same single register row and both existing draft PRs. Neither created work. A register match is a dated handoff. Live title matching can miss a differently worded issue and cannot establish that nobody else is working on a topic.

## Where the evidence comes from

| Existing owner | Role in this workflow |
|---|---|
| [Visitor search](../search/index.md) | Jekyll builds its page and collection index with search/sitemap filters. The browser scores title and description substrings and exact expertise tags. It helps a visitor navigate. |
| [Markdown clusters](../ai/markdown-clusters.json) and [verified pages](../ai/verified-pages.json) | Atlas generation provides the Markdown inventory, readiness decisions and reviewed URLs. The lookup opens the current source and applies the shared content model. A missing review declaration or stale review flag cannot open reader access. |
| [Atlas edges](../ai/rag/related.json) | Declared links between eligible Atlas pages supply related reading. An edge never earns a claim credit. |
| [Atlas signal matcher](https://github.com/dkharlanau/dkharlanau.github.io/blob/7dd0a13298cd38e99882105b1dc43b949196b77d/scripts/match_atlas_signal.py) | An editorial dry run takes an enriched external signal, checks evidence fields, and scores the Atlas compact index for update or review. It has no full-page passage search or issue tracking. |
| [Teaching ranker](../labs/ai-ready/practice/retrieval-benchmark/retrieval_benchmark.py) | Runs lexical overlap, toy concept vectors and hybrid search over labelled fixtures. The smoke replay sends real metadata through its unmodified rank function. |
| [Documentation contracts](https://github.com/dkharlanau/dkharlanau.github.io/blob/7dd0a13298cd38e99882105b1dc43b949196b77d/datasets/documentation-contracts/README.md) and [lab](../lab/documentation-contracts/index.html) | The raw fixtures support recomputation. The Python benchmark measures token budgets and retained evidence. The browser workbench edits synthetic records and uses bytes. |
| [Tool launcher](https://github.com/dkharlanau/dkharlanau.github.io/blob/7dd0a13298cd38e99882105b1dc43b949196b77d/_data/enterprise_engineering_toolkit.yml), [dataset manifest](../datasets/manifest.json), [skill packages](https://github.com/dkharlanau/dkharlanau.github.io/tree/7dd0a13298cd38e99882105b1dc43b949196b77d/agent-skills/skills) | These owners supply runnable surfaces, source artifacts and installable procedures. A skill can have both a human guide and a different installable source. |
| [Course regression](https://github.com/dkharlanau/dkharlanau.github.io/blob/7dd0a13298cd38e99882105b1dc43b949196b77d/.github/workflows/ai-engineering-course.yml) | Its offline job checks small evidence, policy and register fixtures on the candidate SHA. The paired full-library experiment runs on demand. |

At corpus revision `50969f2e`, the local index had 1,471 source entries. The 1,062 Markdown entries missed 178 tracked HTML sources in product directories (including the CV, assessments and documentation lab), 150 manifest dataset files, five documentation-contract JSON files, 64 skill packages and 12 tool launcher entries. Reader mode admitted 256 sources. These counts describe entries, including different surfaces of one project. The lookup does not crawl external tools, execute code in sources, render Liquid, or read arbitrary files from the user's machine. Its reader coverage is conservative for resources outside the verified Markdown inventory.

## Paired experiment

We froze 11 English questions in [4d3f5189](https://github.com/dkharlanau/dkharlanau.github.io/commit/4d3f5189). The fixture names the mode, acceptable source paths and the words required in an accepted passage. Six development questions cover four supported requests and two negatives. Five held-out questions cover different families with three supported requests and two negatives. The split and labels are public and author-designed. Families represent tasks. The qRFC and installable-skill questions share queue vocabulary. We chose the default in [73ad499a](https://github.com/dkharlanau/dkharlanau.github.io/commit/73ad499a) before running the held-out families.

A ranks by normalized token overlap with metadata. B adds the best body line's score, weighted by term rarity. Both select the same way among lines within a source. Both require a body match and at least 65% weighted query coverage across the chosen line and metadata to emit a candidate. Each mode ranks the same pool in both arms. A ranked result can fall below that threshold. The source metric checks the frozen path before abstention. Passage support additionally requires the top candidate to be accepted and its displayed line to match every frozen expression. These narrow checks measure source and excerpt availability. They do not grade a generated answer.

| Split and method | Expected first | Expected in first three | Accepted and passage supported | Accepted on no-source questions |
|---|---:|---:|---:|---:|
| Development · A | 4/4 | 4/4 | 2/4 | 0/2 |
| Development · B | 3/4 | 4/4 | 2/4 | 0/2 |
| Held-out · A | 2/3 | 2/3 | 1/3 | 0/2 |
| Held-out · B | 2/3 | 3/3 | 1/3 | 0/2 |

A returned six candidates across all 11 questions. Three passed passage support. A found the process article but quoted its heading. It found the compact-documentation article but quoted another study. Both methods ranked the executable browser lab first and withheld it under the coverage rule. Both selected the human queue-skills guide when the expected artifact was the installable skill. B moved the package into the top three, but it also displaced the compact-documentation article with a different research page. Both abstained on the reader-only compact-study request, bicycle repair, lunar ice and the mixed SAP/bicycle torque request. Keep A for first-result discovery. The next experiment should test lines with the conditions a reader actually needs.

Replay from the [exercise revision](https://github.com/dkharlanau/dkharlanau.github.io/tree/7dd0a13298cd38e99882105b1dc43b949196b77d). Omitting `--brief` returns each top three, line, source and grade plus the teaching-ranker replay.

~~~sh
corpus=$(mktemp -d)
git worktree add --detach "$corpus" 50969f2e011dfbc758fb2905ce56217146bb40ee
python3 labs/ai-ready/practice/retrieval-benchmark/library/evaluate.py "$corpus" --brief
~~~

## Four smoke questions, two independent systems

We ran the teaching ranker on all 1,062 Markdown titles, descriptions and tags. Its lexical and hybrid modes put the IDoc status diagnostics and AI-ready process documentation pages first. Both chose the Skill Hub research method for the compact study and an SAP supply-chain page for bicycle repair. For all four questions the toy vector's best score was zero. Its first item came from its path tie-break. The function always returns a ranking. Two additional wording checks explain why a smoke result depends on the question. With just “compact documentation,” lexical and hybrid select the draft study first. With “bicycle repair,” they select SAP tax determination diagnostics. These keyword checks are outside the eleven scored questions.

We separately built the parent revision with Jekyll and ran the same four questions in Chrome against the rendered search UI. The real visitor result counts and first destinations were:

| Question | Results | First destination |
|---|---:|---|
| IDoc status 51 | 19 | SAP IDoc status diagnostics |
| AI-ready process documentation | 49 | AI-Ready Process Documentation |
| What does the draft research on compact documentation measure? | 484 | AMS dataset 026 |
| How do I repair a bicycle chain? | 542 | AMS dataset 046 |

The draft study appeared in none of those visitor lists. Common terms produce many substring matches. The local evidence gate serves a different task, so this experiment leaves visitor ranking alone. To replay the browser check, serve a Jekyll build of the frozen corpus, install Python Playwright and its Chromium browser, then run `python3 labs/ai-ready/practice/retrieval-benchmark/library/visitor_smoke.py http://127.0.0.1:4000/search/` from the exercise checkout.

## Two claim receipts

**Raw count, supported.** The [research article at the tested revision](https://github.com/dkharlanau/dkharlanau.github.io/blob/50969f2e011dfbc758fb2905ce56217146bb40ee/research/executable-knowledge-architecture/index.md#L221) says “The scorer checks 141 required evidence instances across those questions.” We summed the lengths of the required-ID lists in the [raw task file](../datasets/documentation-contracts/tasks.json). The sum is 141 across 42 tasks. A repeated ID counts once per task occurrence. This check uses neither results.json nor the article's table as an input count. It supports the stated denominator. Token costs, model answers and learner outcomes remain outside this check. The article and Python benchmark use these fixtures. The browser lab cannot verify token counts.

**Current pointer, stale.** The [course home at the tested revision](https://github.com/dkharlanau/dkharlanau.github.io/blob/50969f2e011dfbc758fb2905ce56217146bb40ee/labs/ai-ready/engineering-course/index.md#L78) said “To try the current course candidate” and linked #558. On 4 December 2026 the public GitHub PR records showed [#558 merged at 08:40:51 UTC](https://github.com/dkharlanau/dkharlanau.github.io/pull/558), [#568 merged at 12:19:55 UTC](https://github.com/dkharlanau/dkharlanau.github.io/pull/568) and [#569 open at 50969f2e](https://github.com/dkharlanau/dkharlanau.github.io/pull/569). All three links worked. We corrected the course home's instruction to reproduce the 2 December run at [5dec634](https://github.com/dkharlanau/dkharlanau.github.io/commit/5dec634990bf01535076874ba883cec24aa5d7ee). Its dated test counts are historical. The register now routes current work through the live status check. Human approval of either PR remains unknown until the owner records it.
