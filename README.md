# Dzmitryi Kharlanau · Enterprise Architecture, SAP & Applied AI

I write about the decisions that make enterprise systems work across teams and platforms. Who can confirm an order after a cutover? Which record proves a payout reached the bank? What should an AI reviewer do when a source is missing?

This is the source repository for my [personal site](https://dkharlanau.github.io/). I work as an SAP consultant and system analyst at EPAM Systems. The site is an independent research and learning project.

## Start here

| If you want to… | Start with |
| --- | --- |
| Find a passage for a decision | [Search the library](https://dkharlanau.github.io/search/) or [choose a framework](https://dkharlanau.github.io/frameworks/) |
| Compare an integration, automation or AI design | [Solution Architecture Bytes](https://dkharlanau.github.io/labs/solution-architecture-bytes/) |
| Explore designs across cloud, open-source and enterprise platforms | [Cross-platform studies](https://dkharlanau.github.io/labs/solution-architecture-bytes/?track=independent#proposals) |
| Diagnose an SAP process or integration | [Enterprise Atlas](https://dkharlanau.github.io/atlas/) and [Scenarios](https://dkharlanau.github.io/scenarios/) |
| Practise AI engineering with enterprise evidence | [AI Engineering course](https://dkharlanau.github.io/labs/ai-ready/engineering-course/) |
| Try a tool or inspect a public dataset | [Practical Lab](https://dkharlanau.github.io/lab/) and [Datasets](https://dkharlanau.github.io/datasets/) |
| See my experience and public credentials | [About](https://dkharlanau.github.io/about/) and [LinkedIn](https://www.linkedin.com/in/dkharlanau/) |

The architecture studies pair public evidence with proposed pilots. Each traces a business decision through a diagram, names what the platforms already provide, and specifies the custom work, pilot scope and failure tests. The [workshop guide](https://dkharlanau.github.io/labs/solution-architecture-bytes/solution-navigator/) shows how to put one of these designs to the test with the people who own the process.

## Use this folder as a knowledge workspace

For the complete offline edition, [download the workspace ZIP](https://dkharlanau.github.io/assets/downloads/decision-library.zip),
extract it and run **node desk.mjs** with Node.js 22 or later.

You can also copy or clone this repository. With Node.js 22 or newer, run these commands
from its root. No package installation, API key or website build is required.

~~~sh
node scripts/desk.mjs verify
node scripts/desk.mjs
~~~

Open [the local library](http://127.0.0.1:4203/). Try “IDoc status 03”.
Inspect the diagnostic workflow, read a skill, then copy a decision brief for
an assistant. Search runs locally. The CLI also works from another project
when given the path to the script.

~~~sh
node scripts/desk.mjs search "master data ownership" --json
node scripts/desk.mjs skill sap-idoc-diagnostics
node scripts/desk.mjs brief "Matching migration row counts" --workflow migration
~~~

A fresh checkout searches the reviewed catalogue and includes the worked
passages. A production build followed by evidence extraction adds full passage
search. The [portable edition](scripts/decision-desk/PORTABLE.md) bundles
those passages with the reasoning method, skills and MCP servers. After a
fresh build, export a new ZIP outside this checkout.

~~~sh
python3 scripts/pack_agent_workspace.py --desk ../decision-library.zip
~~~

Extract the ZIP and run **node desk.mjs**. The folder is also usable as a
separate Git repository. Keep the included license terms with any copy.

## Try a decision before reading the explanation

Open the [Decision Library](https://dkharlanau.github.io/decisions/#timeout).
A customer needs an order, but the request timed out. Choose whether to send it again
or check the receiver. Each choice raises a different question. Compare the risks,
change one assumption and follow the link to the original passage.

The exercises are fictional. Only the source excerpt is quoted. “Quote and cite”
opens the passage in Search, where you can copy a section citation or download
an RIS record. The exercises work without an AI account. The offline JSON and
MCP lookup include the same teaching notes under `passage.exercise`.

## Ask the library about a decision

Try “Our order timed out. Should we retry it?” in the [Decision Desk](ask/index.html).
The browser matches a worked case or retrieves relevant article sections. It keeps
the question in the tab. Open a numbered reference to read the exact passage.
Only that passage quotes the author.

For an adaptive answer on your own Mac, build the public site, then run the
local edition with an existing llama.cpp server and GGUF model. It needs Node 22+
and a server that supports Unix sockets, reasoning control and JSON schemas.
The Mac launcher detects a local LM Studio Qwen 3.5 9B installation. You can also
set `DESK_SERVER` and `DESK_MODEL` to your own absolute file paths.

```sh
JEKYLL_ENV=production bundle exec jekyll build --trace
python3 scripts/build_decision_evidence.py _site
scripts/decision-desk/Start.command
```

Open [the local edition](http://127.0.0.1:4201/). Choose **Change one fact** and
add “The receiver confirms one completed order under the same reference.”
Each change revisits the original question. Use **Start over** for a new one.
The local process unloads idle weights after 15 minutes. Ctrl+C stops it.

The model sees only the question, the optional change, relevant text and
instructions. It has no tools, account access or authority to act. The application
selects the sources and validates citation numbers. A valid link cannot establish
that an inference is sound. Check the evidence and local rules. Use public or
fictional cases and keep sensitive information out of both editions.

## Follow a decision back to its source

[Who should approve a refund?](https://dkharlanau.github.io/search/?q=Who+should+approve+a+refund%3F)
In the [returns study](https://dkharlanau.github.io/labs/solution-architecture-bytes/returns-and-repair/#architecture),
an inspector can establish the condition of a returned pump. That finding alone
doesn’t give the inspector authority to issue a credit. Which record identifies
the person who can release it in your process?

Try the same approach with [a missing order response](https://dkharlanau.github.io/search/?q=Can+I+retry+an+order+after+a+timeout%3F)
or [an AI answer that cites the right document](https://dkharlanau.github.io/search/?q=Does+a+citation+prove+the+AI+answer+is+correct%3F).

Search works with topics and short codes such as `IDoc`. For selected questions
it also shows a passage, a link to the exact section and a follow-up question.
Only the passage quotes the article. If the words point to several decisions
or none, you still get ordinary search. The search URL includes your query.
Use public examples and keep customer details out of it.

## Use the library with an assistant

**In a browser**, open “Use this passage with an AI assistant” below a quotation.
Review the text and copy it into your preferred assistant. Ask which sentence
supports the recommendation and what fact would change it. The site runs no
language model and sends no prompt to an AI provider.

**In a local checkout**, run the lookup with Node.js 20 or newer. The committed
index works offline, without installing packages or building Jekyll.

```sh
node scripts/ask-library.mjs "Should we upgrade the model or fix retrieval?"
node scripts/ask-library.mjs "AI"
```

The first command returns `matched` with a cited passage and a reusable prompt.
The second returns `no_clear_match`. Inspect the [available questions and evidence](ai/rag/decisions.json)
or [reviewed page inventory](ai/verified-pages.json) to see the scope of each.

**In an MCP client**, connect the [read-only diagnostics server](mcp/sap-diagnostics-mcp/README.md)
over stdio and call `find_decision_passage` with
`{"query":"Can I retry an order after a timeout?"}`. The [setup guide](https://dkharlanau.github.io/machine/#agent-setup)
covers both local tools and assistants with web access.

**For another project**, run the following from a Git checkout with Python and
PyYAML. Choose an unused output filename.

```sh
python3 scripts/pack_agent_workspace.py ../sap-workspace.zip
```

Start with `DECISION-REVIEW.md` for a single text file containing the public
passages, questions and links. Open `START.md` for the included skills and MCP
servers. The bundle is a snapshot. Rebuild it after updating the checkout.
An assistant’s interpretation is its own. A real decision still belongs to
the person responsible for the process.

## Open-source tools

The [Enterprise Transformation Toolkit](https://dkharlanau.github.io/products/) groups tools that can be used independently or combined through shared records and explicit ownership. Its [machine-readable product manifest](products/manifest.json) describes their boundaries.

| Need | Project |
| --- | --- |
| Model and govern a process, decision or mapping | [Process as Code](https://github.com/dkharlanau/process-as-code), [Decision Tables as Code](https://github.com/dkharlanau/decision-tables-as-code), [Mapping as Code](https://github.com/dkharlanau/mapping-as-code) |
| Specify an integration and reconcile records across systems | [Interface as Code](https://github.com/dkharlanau/interface-as-code), [Data Relationship Map](https://github.com/dkharlanau/data-relationship-map), [Reconciliation as Code](https://github.com/dkharlanau/reconciliation-as-code) |
| Assess dependencies, impact and cutover readiness | [Transformation Graph](https://github.com/dkharlanau/transformation-graph), [Enterprise Change Graph](https://github.com/dkharlanau/enterprise-change-graph), [Cutover Graph](https://github.com/dkharlanau/cutover-graph) |
| Connect evidence to decisions and make it easier to review | [Project Evidence Graph](https://github.com/dkharlanau/project-evidence-graph), [Signal to Insight](https://github.com/dkharlanau/signal-to-insight), [Visual Workbench](https://github.com/dkharlanau/visual-workbench) |
| Ground an agent in operational or published evidence | [SAP Agentic Operations](https://github.com/dkharlanau/sap-agentic-operations), [Agent-Ready Web Profile](https://github.com/dkharlanau/agent-ready-web-profile) |

The [dataset repository](https://github.com/dkharlanau/dkharlanau-datasets) and [AI-Ready CV Builder](https://github.com/dkharlanau/ai-cv-builder) are companion projects.

## Use the site as a source

Start at the [AI discovery page](https://dkharlanau.github.io/ai/) or [llms.txt](https://dkharlanau.github.io/llms.txt) for machine-readable entry points. Research and study pages link to their evidence and identify illustrative scenarios. Cite the individual page and its underlying source when reusing a finding. See [citation guidance](CITATION.md), the [code licence](LICENSE) and the [data licence](LICENSE-DATA).

Use public or synthetic material in contributions. Keep client documents, private incident details and credentials out of the repository. Validate any SAP configuration or integration proposal against the intended landscape.

## Review a change locally

Use the Mac or any local checkout with Python 3.12 and PyYAML. The following commands need no account, API key or model. The focused tests also use pytest and Node.

```sh
python3 scripts/site_map.py assets/css/article-engine.css
python3 scripts/site_review.py find DET-SD-PLANT
python3 scripts/site_review.py brief sales-order --step DET-SD-PLANT
python3 scripts/site_review.py check sales-order
```

The [local map](PROJECT_MAP.md#local-change-review) supplies a short impact report and optional checks. The [site maintenance profile](agent-skills/profiles/site-maintenance.yml) covers evidence review, [visual study authoring](agent-skills/skills/visual-study-authoring/SKILL.md) and layout regression. Use `python3 agent-skills/exporters/export_codex_skills.py --profile site-maintenance` or the Claude exporter in the same folder. Exporting replaces copies of those named skills in this checkout. Edit their canonical files in `agent-skills/skills/`.

Run `node scripts/desk.mjs workflow article` for the three steps or `node desk.mjs workflow article` inside the extracted library. For a new page, start with the reader's decision and the [worked examples](agent-skills/skills/visual-study-authoring/references/examples.md). For an existing site build, `scripts/site study --action VISUALIZE --limit 5` suggests candidates. Follow the [article engine guide](scripts/article-engine/README.md) to check the rendered passage, citation and interaction.

## Work on the site

Use the Ruby version in [`.ruby-version`](.ruby-version) and Bundler. From the repository root, build the site and serve the generated files locally.

```sh
bundle install
JEKYLL_ENV=production bundle exec jekyll build --trace
python3 scripts/build_search_metadata.py _site
python3 scripts/build_decision_evidence.py _site
python3 -m http.server 4000 --bind 127.0.0.1 --directory _site
```

The search step requires Python 3.12 and PyYAML. It checks the rendered HTML
sitemaps, completes JSON-LD from visible navigation, illustrations and source links,
and leaves the homepage unchanged. Run `python3 scripts/check_structured_data.py _site`
to validate the result. The existing Google Search report tracks sitemap processing
and live links between monitored pages separately from URL inspection results.

Open `/search/` on the local server. Try a question, follow its citation and
compare the exact words with the source. Try a single keyword to check the
ordinary results. Use [AGENTS.md](AGENTS.md) for the editing and verification
workflow, [PROJECT_MAP.md](PROJECT_MAP.md) for route ownership and the
[content quality guide](docs/content-quality-pipeline.md#decision-passages)
for the excerpt format. Changes belong in the source files. Jekyll replaces
`_site/` on the next build.

To include checks of rendered pages, run the full Python suite after the
production build and the two generation steps above:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -ra tests
```

The suite requires pytest, PyYAML and Pillow. It reports skips and their
reasons; tests for local-only Atlas documents are skipped when those documents
are absent from a public checkout. Never copy private documents into a site
build or publish them to make those checks run.
