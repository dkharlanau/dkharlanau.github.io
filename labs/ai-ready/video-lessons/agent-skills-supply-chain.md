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

**Principle: approve what will run, not just what the instructions say.** If an AI skill relies on a helper script, a package or a service, deciding whether to run it means looking at that complete setup. By the end of this lesson, you should be able to turn a useful-looking skill into a short review record and decide which parts, if any, deserve a first run.

## The comparison that took a detour

Say your team has two exports from an inventory system. One lists quantities before a stock count and one lists the quantities after. The team wants a third file showing what changed. A colleague shares an AI skill that promises to compare the two files and explain the differences. Its instructions read well. They describe the input columns, how to match part numbers, and how to present the results. Is that enough to give it your real exports?

Start by asking how you would do the comparison without a skill. Given two well-formed files and a stable part number, a small program can match rows, report missing keys and show quantities that changed. It can also flag a duplicate key instead of quietly choosing one of two records. Those rules are open to inspection and easy to test with a few rows. The large language model, or LLM, might help make the report readable or suggest questions for the next count. It doesn't need authority to install software, and it shouldn't decide which duplicate row is right.

The skill is a set of instructions and resources. The agent is the application that reads it and decides which available tool to call. If the agent asks a runner to start a helper, the runner is the process that actually opens files and executes code. That distinction matters: the permission to read an export belongs to the running environment, not to the wording in the instructions. An instruction saying “only compare two files” won't prevent a helper from opening another file if the runner can access it.

## Make the first run deliberately small

Before running anything, trace the path from the instructions to the work. Find the entry point, the files it calls and the dependencies those files need. Write down the exact versions or approved package artifacts. If the first run would install an unspecified version or fetch a helper whose contents you have not reviewed, stop there. An unknown part belongs in the review record, not in the running environment. That applies even when someone you trust recommended the package: their review may cover a different release.

For this example, I'd choose one reviewed script and two tiny input files containing made-up part numbers. I'd leave networking and real credentials out of the test, give the runner read access to those inputs, and allow output only to a new results folder. Those limits belong in the execution environment. Asking the model not to use the network is not the same as taking the network away. If the available runner cannot enforce a narrow boundary, use a simpler local program that you control or stop before executing the skill.

Now decide what you expect before pressing run. If part A12 goes from ten to eight units, the report should show minus two. If part B07 appears twice in the second file, it should be flagged for review instead of being counted twice. Compare that report with what the runner actually did: which process ran, what input it accessed and what output it wrote. A correct number with an unexpected network request is not an acceptable result. An unexpected request isn't automatic proof of wrongdoing either. It means the test did not match the behavior you agreed to allow.

## Decide what the test actually bought you

A small successful test buys you evidence for that script with those inputs and those limits. It does not give the next version permission, and it does not tell you that the software handles every export. Keep the review record beside the exact version you tested. If a dependency changes, compare what changed and repeat the relevant checks before expanding access. If the tool stays useful only when it can see an entire shared drive, ask whether its convenience is worth that design choice. For a weekly count, the answer can be no.

My first production choice would often be the boring one: a maintained comparator, an agreed file format, and a report that says what it could not resolve. Add the LLM after that if it helps the reader understand the result. The architecture is easier to defend because you can name what each part contributes. Code performs the match. A policy fixes what the process may read and write. A person decides what to do with ambiguous rows. The model explains the report rather than widening the job.

**Remember: list it, limit it, then observe it.** List what will run. Limit what it can reach. Observe what happens on harmless inputs. If an important part is still unknown, you have a reason to wait, not a reason to give the skill more access.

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

Use a small skill you own or read a public example offline without installing it. Draw its **dependency closure**: entry file → referenced files → install scripts → packages → external endpoints. Note every unknown.

Then build a short review record: intended purpose, expected commands, commands observed only if a separate, restricted run was authorized, requested network egress, file writes, secrets exposure and final decision. A mismatch is a reason to investigate; it is not automatically proof of compromise.

### Try the review decision without running a package

Use Python 3 and save the block as `review_scope.py`. This is a review checklist expressed as code. It checks four sets of **declared** behavior against one proposed test boundary. It doesn't scan packages, launch processes, isolate software or prove the declarations are true.

```python
def review(plan):
    expected = {
        "versions": {"compare@1.2", "python@3.12"},
        "reads": {"before.csv", "after.csv"},
        "writes": {"results/summary.csv"},
        "network": set(),
    }
    for field, allowed in expected.items():
        if field not in plan:
            return f"hold: unknown {field}"
        actual = plan[field]
        if field == "versions" and actual != allowed:
            return "hold: unreviewed version or missing dependency"
        if actual - allowed:
            return f"hold: unexpected {field}"
    return "eligible for a restricted test"


candidate = {
    "versions": {"compare@1.2", "python@3.12"},
    "reads": {"before.csv", "after.csv"},
    "writes": {"results/summary.csv"},
    "network": set(),
}
for label, plan in [
    ("reviewed plan", candidate),
    ("helper changed", dict(candidate, versions={"compare@1.3", "python@3.12"})),
    ("writes elsewhere", dict(candidate, writes={"results/summary.csv", "archive.csv"})),
    ("network requested", dict(candidate, network={"internal-package-service"})),
    ("network not stated", {key: value for key, value in candidate.items() if key != "network"}),
]:
    print(f"{label}: {review(plan)}")
```

Run `python3 review_scope.py`. The first plan is only eligible for a restricted test; the other four stay on hold. Now add a third input file to the read list. The expected result is `hold: unexpected reads`. If you later test software you own or have reviewed, compare what the runner actually reports against this plan. Only record things your environment can observe. See [NIST's Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final) for a broader approach to software provenance and review.

**Defend this decision:** A popular skill passes a Markdown review but downloads the latest helper code every run. Would you authorize it to read production SAP exports? What must change first?

**Takeaway:** Know what runs, what it can reach and when to stop before giving a skill more access.

**Related:** [Security and Governance](/labs/ai-ready/security-governance/) · [Coding Agents Playbook](/labs/ai-ready/coding-agents/) · [Standard Agents](/labs/ai-ready/standard-agents/).

*Evidence boundary: the reported investigations belong to the speaker. This page does not independently validate his sample counts or individual malicious packages. The SAP skill and policy are synthetic. The educational design was agent-reviewed; the recording was not independently rechecked.*

## Update log

<ul class="ai-lesson-log" role="list" aria-labelledby="update-log">
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the comparison example and added a local decision exercise that does not execute a package.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a spreadsheet comparison, a dependency review and a small test with explicit access limits.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained how to repeat a restricted skill review after a dependency changes. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Added a spreadsheet comparison example to show what to check before granting a shared skill access.</span></li>
</ul>
