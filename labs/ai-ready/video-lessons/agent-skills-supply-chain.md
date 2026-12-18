---
layout: course-lesson
title: "A Skill File Is Not a Security Review"
description: "How to assess agent skills as software dependencies: transitive code, network behavior, sandboxes and runtime evidence."
permalink: /labs/ai-ready/video-lessons/agent-skills-supply-chain/
study_course: videos
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-12
evidence_review_mode: selective_or_heuristic
review_method: "Agent page-level editorial review: Review dependency closure, isolation, mock-data test and egress controls; reported investigations remain speaker-attributed. Original recordings were not independently rechecked; no live SAP or vendor experiment claimed."
search_intent: "assess AI agent skills as software supply chain dependencies"
last_modified_at: 2026-12-17
hide_global_cta: true
tags: [ai, skills, supply-chain, security, prompt-injection, sandbox, video-learning]
career_impact: mapped
career_skills: [ai-security, ai-agents-mcp, delivery-cicd]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--video-lessons--agent-skills-supply-chain.json"
semantic_links:
  - type: "parent_context"
    title: "AI Engineering: Design, Test and Operate AI Agents"
    url: "/labs/ai-ready/video-lessons/"
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "A Cheap Model Can Still Run an Expensive Agent"
    url: "/labs/ai-ready/video-lessons/agent-caching-task-economics/"
  - type: "same_domain"
    title: "Documentation for Humans and Agents: Small, Clear, Verifiable"
    url: "/labs/ai-ready/video-lessons/agent-first-documentation/"
  - type: "same_domain"
    title: "Before You Add Another AI Agent"
    url: "/labs/ai-ready/video-lessons/agent-harness-rebuild/"
  - type: "same_domain"
    title: "Your AI Agent Used a Token. Who Actually Did the Work?"
    url: "/labs/ai-ready/video-lessons/agent-identity-delegation/"
# ai-discovery-managed:end
---
# A Skill File Is Not a Security Review

**Review what a skill can run, not just what its instructions say.** A skill can be a short file that explains a task. It can also point to other programs. Those programs may have access to things the person reading the file never thought about.

Say a colleague shares a skill that compares two product lists. The instructions describe a simple job: read two spreadsheets and write a report. When you look at how it does that, you find that it downloads a helper program. That changes the question. Now you need to know which version of the helper you would run, what it can reach, and whether it can change the next time you use the skill.

For a first check, I'd give it two small sample files and nowhere else to look. I'd leave out credentials and keep the test offline. If a download is required before it can compare two local spreadsheets, I'd stop and find out why. The test might show a missing dependency rather than a security problem, but I'd want to identify that dependency before making an exception.

Then I'd compare the observed reads and writes with the job we agreed on. I expect it to read the sample files and create one report. If it also writes somewhere unexpected, that doesn't tell me why, but it does give me a reason to pause.

The decision isn't whether the skill sounds useful. It's whether I can account for what I'm about to let it do. I would keep that decision tied to the version I reviewed.

I'd keep the review small enough to repeat. Write down which files the skill needs and which result it should leave behind. After an update, check the version of each helper before repeating the same run. A restriction that prevents a download is doing its job; turning off that restriction just to make the test pass would hide the very decision we need to make.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A spreadsheet skill works offline on Monday. On Tuesday it needs a helper it downloads when it runs. Explain three things you would check before trusting Tuesday's version.

<details>
<summary>What to listen for in your answer</summary>
<p>Identify the exact helper and version, check what it can read or write, and compare a restricted run with the agreed job. A clean Monday result can't approve changed dependencies. Find out why it needs the new helper before granting network access.</p>
</details>

**Source:** Roey Ben Chaim (Zenity / MATS Fellowship), *“You Can't Tell What an Agent Skill Will Do by Reading It”*, AI Engineer, 10 November 2026 (14 min). [Detailed talk notes and chapters](https://www.qabash.com/bash-tv/74559) · [AI Engineer channel](https://www.youtube.com/@aiDotEngineer).

## Why the first file is not the whole story

~~~text
SKILL.md
  -> setup instructions
     -> dependency install
        -> script or plugin
           -> process / filesystem / network / credentials
~~~

Some of these steps are legitimate. A cloud diagnostic tool, for example, may read credentials and query a metadata endpoint for a legitimate purpose. The very same behavior can resemble credential theft. That makes review harder than looking for a few suspicious keywords.

The speaker describes an **agent detonation chamber**: run the skill in an isolated environment, supply safe mocked services to exercise paths, and observe child processes, network access and file operations. This is an investigation approach, not a promise that one scan can distinguish every malicious action.

## A practical trust model

| Layer | Review question | Required control |
| --- | --- | --- |
| Entry instructions | What goal, files, tools and privileges are requested? | Human-readable capability and scope review. |
| Dependencies | Which scripts, versions and child skills will be loaded? | Pin versions, inspect provenance and transitive downloads. |
| Execution | Which commands and child processes actually run? | Isolated sandbox, no production secrets by default. |
| Network | Where can data leave the environment? | Destination policy, egress logs, deny-by-default where possible. |
| State | What files, hooks or scheduled tasks survive the run? | Ephemeral environment and persistence review. |
| Evidence | Can we reconstruct the observed behavior? | Process, filesystem, network and tool-call traces. |

Reading the code helps map the path. A controlled run shows whether the path you tested matches that map. Neither tells you what an untested branch will always do. If the job really needs a network connection, review the destination and what data will leave before you allow it.

## SAP case: an innocent “BP extract helper”

Suppose a public skill says: *“Help a consultant compare Business Partner data between systems.”* It asks to install a tool that reads local exports and uploads diagnostic logs.

Before installation, ask where the exports go, whether the tool reads other local files, and whether a remote update can change the executable later. A mock extract is enough for initial testing—**never evaluate an untrusted skill using live customer records or productive credentials**.

A useful policy for an SAP diagnostic skill might be:

~~~yaml
skill: bp-reconciliation-helper
scope: synthetic-fixtures-only
filesystem:
  read: ["./fixtures"]
  write: ["./output"]
network:
  mode: denied
execution:
  sandbox: ephemeral
  credentials: none
human_review:
  required_for:
    - new_dependency
    - external_upload
    - write_connector
~~~

This YAML is an **illustrative policy document**, not configuration accepted by a specific agent product. The enforcement must exist in the runtime, operating system, network and credential architecture; prose by itself will not enforce anything.

## 35-minute exercise: inspect without executing

Take a publicly available skill or create a synthetic example. Draw its **dependency closure**: entry file → referenced files → install scripts → packages → external endpoints. Note every unknown.

Then build a short review record: intended purpose, expected commands, observed commands in a safe sandbox, requested network egress, file writes, secrets exposure and final decision. A mismatch is a reason to investigate; it is not automatically proof of compromise.

**Defend this decision:** A popular skill passes a Markdown review but downloads the latest helper code every run. Would you authorize it to read production SAP exports? What must change first?

**Takeaway:** Know what runs, what it can reach and when to stop before giving a skill more access.

**Related:** [Security and Governance](/labs/ai-ready/security-governance/) · [Coding Agents Playbook](/labs/ai-ready/coding-agents/) · [Standard Agents](/labs/ai-ready/standard-agents/).

*Evidence boundary: the reported investigations belong to the speaker. This page does not independently validate his sample counts or individual malicious packages. The SAP skill and policy are synthetic. The educational design was agent-reviewed; the recording was not independently rechecked.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained how to repeat a restricted skill review after a dependency changes. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Added a spreadsheet comparison example to show what to check before granting a shared skill access.</span></li>
</ul>
