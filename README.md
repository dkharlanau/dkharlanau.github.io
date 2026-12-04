# Dzmitryi Kharlanau — Personal SAP & AI Lab

This repository powers the personal public technical lab and knowledge base of **Dzmitryi Kharlanau**, an SAP consultant and system analyst at **EPAM Systems** working across SAP transformation, enterprise operations, SD/MM, MDG, integrations, data governance, AMS, and practical AI.

The site is designed as four things at once: a professional profile, a source-backed enterprise knowledge base, a practical lab for tools and experiments, and a machine-readable discovery surface for search engines, retrieval systems, and AI agents. It is a personal and independent project, not an EPAM Systems publication or a commercial consulting service.

For repository work from ChatGPT or another coding agent, start with [AGENTS.md](AGENTS.md), then use [PROJECT_MAP.md](PROJECT_MAP.md) to route the task to the right sources and checks.

- **Live site:** https://dkharlanau.github.io/
- **Open-source products:** https://dkharlanau.github.io/products/
- **LinkedIn:** https://www.linkedin.com/in/dkharlanau/
- **Credly (public digital credentials):** https://www.credly.com/users/d-kharlanau
- **Accredible (digital credential wallet):** https://www.credential.net/profile/dzmitryikharlanau546809/wallet
- **Google Cloud Partner Skills (learning profile):** https://partner.skills.google/public_profiles/7e34cf52-f611-49ca-b1e5-6ca810783f08
- **About:** https://dkharlanau.github.io/about/
- **Practical lab:** https://dkharlanau.github.io/lab/
- **Practice playbooks (legacy stable route):** https://dkharlanau.github.io/services/
- **SAP / enterprise knowledge:** https://dkharlanau.github.io/atlas/
- **Datasets:** https://dkharlanau.github.io/datasets/
- **AI discovery:** https://dkharlanau.github.io/ai/
- **llms.txt:** https://dkharlanau.github.io/llms.txt

## Professional focus

- SAP transformation and enterprise delivery
- SAP SD/MM, order-to-cash, procure-to-pay, logistics, pricing, billing, delivery, and inventory issues
- Business partner, customer, vendor, MDG, master data governance, and migration
- IDoc, API, middleware, interface monitoring, and cross-system diagnostics
- SAP AMS, incident triage, root-cause analysis, operational handover, and support-model improvement
- Data quality, reusable runbooks, operational memory, and enterprise knowledge systems
- AI-assisted diagnostics, retrieval, documentation, automation, and agentic workflows
- Safe boundaries between deterministic enterprise processes and autonomous/agentic behavior

## Open-source product system

The public repositories form a composable **Enterprise Transformation Toolkit**. Each product has one bounded job and can be adopted independently; cross-product composition is based on explicit ownership, stable references, deterministic projections, and retained evidence.

Start from the problem rather than from the portfolio:

| Need | Product |
| --- | --- |
| Describe and govern a business process | [Process as Code](https://github.com/dkharlanau/process-as-code) |
| Make business rules executable and reviewable | [Decision Tables as Code](https://github.com/dkharlanau/decision-tables-as-code) |
| Govern source-to-target mappings | [Mapping as Code](https://github.com/dkharlanau/mapping-as-code) |
| Make enterprise integrations operable and reviewable | [Interface as Code](https://github.com/dkharlanau/interface-as-code) |
| Investigate cross-system identity, linkage and lineage | [Data Relationship Map](https://github.com/dkharlanau/data-relationship-map) |
| Prove migration or replication state | [Reconciliation as Code](https://github.com/dkharlanau/reconciliation-as-code) |
| Analyze transformation dependencies | [Transformation Graph](https://github.com/dkharlanau/transformation-graph) |
| Analyze the blast radius of a concrete change | [Enterprise Change Graph](https://github.com/dkharlanau/enterprise-change-graph) |
| Coordinate cutover readiness and contingency | [Cutover Graph](https://github.com/dkharlanau/cutover-graph) |
| Connect project claims to fresh evidence | [Project Evidence Graph](https://github.com/dkharlanau/project-evidence-graph) |
| Diagnose SAP-heavy operations from bounded evidence | [SAP Agentic Operations](https://github.com/dkharlanau/sap-agentic-operations) |
| Generate business-readable visuals from semantic models | [Visual Workbench](https://github.com/dkharlanau/visual-workbench) |
| Turn sources into evidence-backed cumulative learning | [Signal to Insight](https://github.com/dkharlanau/signal-to-insight) |
| Resolve public web interfaces for agent/tool use | [Agent-Ready Web Profile](https://github.com/dkharlanau/agent-ready-web-profile) |

The canonical portfolio map, product boundaries, and interoperability contracts live at **https://dkharlanau.github.io/products/** and in [`products/manifest.json`](products/manifest.json). The portfolio deliberately avoids a universal writable enterprise graph: domain semantics remain owned by their source products and are referenced or projected into analysis layers.

## Public knowledge system

The repository contains reviewed public material organized around practical enterprise work rather than generic AI demos. Main areas include:

- **Atlas** — SAP diagnostics, concepts, maps, data quality, AI operations, and automation notes
- **Scenarios** — business-problem-to-diagnostic-workflow mappings
- **Skill Hub** — reusable workflows for consultants, analysts, and AI agents
- **Research / Radar** — source-backed monitoring and comparisons
- **Datasets** — structured public data collections and schemas
- **AI endpoints** — machine-readable manifests, indexes, structured identity, and agent-routing surfaces

To find an existing passage, check a claim, or resume an open editorial decision, use the [library evidence procedure](docs/library-evidence.md).

## Agent-ready surfaces

The site exposes controlled public interfaces intended to make the same verified knowledge understandable to humans and machines:

- `robots.txt` and sitemaps
- `llms.txt` and reviewed Markdown resources
- Agent Skills / `SKILL.md` packages
- JSON/NDJSON datasets and schemas
- structured Atlas manifests and compact retrieval indexes
- provenance, citation, licensing, and verification metadata
- an Agent-Ready Web Profile reference implementation

This is complementary to normal SEO and public web publishing. It is not presented as a ranking shortcut.

## Why this repository exists

Professional learning increasingly needs more than a platform profile. This repository is my canonical, citable, version-controlled place for SAP knowledge, enterprise-engineering methods, AI-agent experiments, open-source tools, and technical practice.

The goal is to make my learning and engineering work inspectable: architecture, research, datasets, reusable methods, tools, and interoperability experiments are public where they can safely be public.

## Supporting and earlier projects

- **Dataset repository:** https://github.com/dkharlanau/dkharlanau-datasets
- **AI-Ready CV Builder:** https://github.com/dkharlanau/ai-cv-builder — an earlier experimental professional-identity prototype; the main site and ARWP now cover the broader use cases.

## Trust and boundaries

This is an independent personal project. I work at EPAM Systems, but this is not an official EPAM Systems, SAP, employer, or client repository, and it does not offer commercial consulting services.

Only intentionally public material belongs here. Client information, internal ticket numbers, private incident data, secrets, credentials, and proprietary exports must not be committed.

SAP-related material is practical diagnostic and research content, not official SAP documentation. Any configuration, process, integration, or automation decision must be validated in the relevant system landscape.

See [AGENTS.md](AGENTS.md), `CITATION.md`, `CITATION.cff`, `LICENSE`, and `LICENSE-DATA` for repository rules, attribution, licensing, and usage boundaries.
