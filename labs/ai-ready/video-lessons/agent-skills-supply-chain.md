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

**Review what a skill can run, not just what its instructions say.** A skill can make repeated work easier by telling an assistant which files to read and which steps to follow. The review gets more important when those steps include running software you didn't write.

## The comparison that took a detour

Suppose a colleague gives you a skill to compare two lists of products. One list comes from the sales system, the other from the warehouse. You want a short report of products that appear in only one list. The skill's description is exactly what you'd hope to see: open the two spreadsheets, match them by product reference, and write the differences to a file.

Then you follow one line in the instructions. It says to run a helper that isn't in the repository. The helper will be downloaded when the skill runs. Maybe it's a perfectly good library for reading Excel files. But if it arrives at run time, what exactly would you be approving today? Would the next run use those same bytes? And does this small comparison really need a network connection once the two files are already on the computer?

I don't need to decide whether the author had good intentions to answer those questions. I need to decide which code the team is willing to run and what that code will be able to reach. A description is a claim about the job. A versioned helper is something we can examine. A restriction in the environment is something that can still hold if the instructions are mistaken.

## Make the first run deliberately small

For a local spreadsheet comparison, I'd write down the expected boundary first. It can read two practice files and write one report. It doesn't need company login details, other folders or a network connection. Use a disposable workspace with no production records. Let the runtime enforce that boundary; don't rely on a sentence in the skill saying it will behave.

Before running anything unfamiliar, follow the references from the instructions into the scripts and libraries they depend on. Check where they come from, which versions are used, and whether setup and runtime use the same environment. If this is work we repeat every week, I would prefer a small package with a fixed version over a download that changes every time. If the job really needs a dependency, somebody has to review that dependency and decide how to obtain it. The spreadsheet itself gives us no reason to turn on unrestricted network access.

I would then run the reviewed version on two small files. Give it one product on both lists, one that's missing from the second, and a repeated reference with two different descriptions. I'd expect it to report the missing product and flag the repeated reference for review rather than quietly choosing one description. Those examples help me see whether the report is useful; the environment's access record tells me whether the run stayed within its bounds. If the helper asks for another folder or fails because the network is off, stop to understand why. A restriction getting in the way may expose a legitimate requirement or an unnecessary step. Turning it off immediately would hide the distinction.

## Decide what the test actually bought you

At this point I'd compare what I expected with what I saw. Did the comparison produce the right three outcomes? Did it read just the files we permitted, and write only the report? If a feature of the skill wasn't used in this run, I can't claim we observed that path. A test with sample data gives me evidence about the version and cases I tried under those restrictions. It doesn't make logging in to a production system the next automatic step.

The practical choice might be to keep using a small script the team controls. Or it might be to accept the external helper after pinning its version and checking that it's useful within the boundary. Either way, record the decision with the versions you reviewed. When an update replaces a dependency, repeat the relevant checks rather than carrying over the old approval. If the comparison later needs a live product lookup, I'd add that as a separate, reviewed tool. Give it the product reference it needs rather than sending both spreadsheets to it.

Here's a way to explain the review in your own words: **what runs, what can it reach, and what remains after it stops?** If you're not sure about one of those, don't give the skill more access just to find out. First make the job smaller and decide what evidence would let you trust it.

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
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a spreadsheet comparison, a dependency review and a small test with explicit access limits.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained how to repeat a restricted skill review after a dependency changes. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Added a spreadsheet comparison example to show what to check before granting a shared skill access.</span></li>
</ul>
