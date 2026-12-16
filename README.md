# Dzmitryi Kharlanau · Enterprise Architecture, SAP & Applied AI

I write about the decisions that make enterprise systems work across teams and platforms. Who can confirm an order after a cutover? Which record proves a payout reached the bank? What should an AI reviewer do when a source is missing?

This is the source repository for my [personal site](https://dkharlanau.github.io/). I work as an SAP consultant and system analyst at EPAM Systems. The site is an independent research and learning project.

## Start here

| If you want to… | Start with |
| --- | --- |
| Compare an integration, automation or AI design | [Solution Architecture Bytes](https://dkharlanau.github.io/labs/solution-architecture-bytes/) |
| Explore designs across cloud, open-source and enterprise platforms | [Cross-platform studies](https://dkharlanau.github.io/labs/solution-architecture-bytes/?track=independent#proposals) |
| Diagnose an SAP process or integration | [Enterprise Atlas](https://dkharlanau.github.io/atlas/) and [Scenarios](https://dkharlanau.github.io/scenarios/) |
| Practise AI engineering with enterprise evidence | [AI Engineering course](https://dkharlanau.github.io/labs/ai-ready/engineering-course/) |
| Try a tool or inspect a public dataset | [Practical Lab](https://dkharlanau.github.io/lab/) and [Datasets](https://dkharlanau.github.io/datasets/) |
| See my experience and public credentials | [About](https://dkharlanau.github.io/about/) and [LinkedIn](https://www.linkedin.com/in/dkharlanau/) |

The architecture studies pair public evidence with proposed pilots. Each traces a business decision through a diagram, names what the platforms already provide, and specifies the custom work, pilot scope and failure tests. The [workshop guide](https://dkharlanau.github.io/labs/solution-architecture-bytes/solution-navigator/) shows how to put one of these designs to the test with the people who own the process.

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

## Work on the site

Use the Ruby version in [`.ruby-version`](.ruby-version). The production Jekyll build generates the site into `_site/`.

```sh
bundle install
JEKYLL_ENV=production bundle exec jekyll build
```

Read [AGENTS.md](AGENTS.md) for repository rules and use [PROJECT_MAP.md](PROJECT_MAP.md) to find the source and checks for a route.
