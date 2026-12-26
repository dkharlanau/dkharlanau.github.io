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
last_modified_at: 2026-12-24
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

You download an AI skill that promises to compare two spreadsheets. It contains a nicely written instruction file, a few examples, and a small script. You give it two exports from your company and run it.

Here's my question. Do you know which files that script can open?

The instructions may say that it only needs the two exports. But the program that runs the script might have permission to read much more than that. Today I'd like to talk about agent skills as executable software. We'll follow a simple example and work out what needs to be reviewed before we install or run one.

## The comparison that took a detour

Let's say an inventory analyst needs to compare two reports: one taken before a stock count, and one after it. Every row has a part number and a quantity. The analyst wants to see what changed.

It's a straightforward task. We match the rows by part number, compare the quantities and note the parts which only appear in one report. If we see the same part number twice, we need to understand why before using it.

I might write a small Python script to do the comparison. A language model could then turn the results into a clear explanation, especially if the analyst wants help understanding several types of differences.

But suppose a colleague has already prepared a skill which does this. In an agent application, a skill is a way to package instructions and supporting resources for a repeated task. It may contain only text. It may tell the agent to use tools already available in the application. Or it may include a helper program that the application can run.

Those are important differences. For instance, imagine that the instructions say to load the first report, run the comparison helper and write a summary. The agent reads those instructions. Its model proposes running the helper. The application passes the request to a process that can execute a program, often called a runner.

The runner is the part that actually opens files and writes the report. So the question I'd ask is not only what the model was told to do. I'd ask what the runner is allowed to do.

If it can read your entire documents folder, that access exists whether the skill needs it or not. If it has permission to contact external services, an instruction saying to compare local files does not enforce a network restriction. This can be a problem even with a well-intentioned piece of code. We may simply have given it more access than the author expected it to have.

## Make the first run deliberately small

Take a look at two versions of our inventory skill. The first has a Markdown file with instructions and uses a Python function we already maintain. The second contains almost the same Markdown, but starts by downloading a package and installing a few dependencies.

I wouldn't review those two packages in the same way.

The second version introduces an installation step. Even before the comparison runs, something can change the environment. So I would follow the path from that line in the instructions to the actual code being executed. Which script runs? Does it install an external library? Does our review identify the exact version and the files that will be used?

A lock file, for example, can record dependency versions selected for an installation. That helps keep later installations consistent. It doesn't mean those dependencies are safe. Similarly, a cryptographic hash can help establish whether a reviewed file matches the file we're about to run; it cannot tell us if the original file was written responsibly.

The useful distinction is between identifying the material and evaluating its behavior. We need both. If the package downloads code each time it runs, I would want to know what specific material is fetched and executed before allowing access to company data. A colleague's successful run last Tuesday might not be evidence about today's version.

Now imagine that we have reviewed the helper. How could we try it with a meaningful limit on what it can affect?

I would prepare a new folder with two small made-up inventory exports and another empty folder for the result. One sample part, A twelve, has ten units in the first file and eight in the second. Another part appears twice in the same file. We know what the program should report before we run it.

The execution environment should restrict the helper to the approved inputs and output location. The test doesn't need real credentials or network access, so don't give it those capabilities. An isolated process or sandbox is useful when it actually enforces these restrictions. A directory name ending in test does not itself create isolation.

This matters in practical agent work. You may have a tool that can execute a shell command, read a repository, or interact with a shared drive. Every one of those capabilities has an access boundary. If the agent can choose another unrestricted tool to reach the same data, we haven't enforced the restriction consistently.

What happens after the test runs? I expect the report to show a reduction of two units for A twelve. I also expect a duplicate warning for the other part. If we get the right numerical answer, that proves only one part of the test.

I also want to inspect what the helper executed, what files it opened and where it produced the result. If the environment records attempted access outside the allowed area, those events are worth looking at too. An unexpected network request, for example, is a reason to investigate. It isn't enough evidence to accuse the author of a malicious intention.

There is also a less obvious information boundary. A malformed line in one of our business exports may contain details the analyst doesn't need in the report. If the helper simply copies the entire line into a general error log, we may expose more information than necessary. I'd rather keep a safe record reference and describe the reason that the line needs review. This is something we can plan before using real business data.

## Decide what the test actually bought you

I'd keep a small review record alongside the skill. It should say what exact version was reviewed, which helper and dependencies execute, which inputs are allowed, which output is expected, and how the execution environment enforces its restrictions.

Think about why that record is useful when the skill changes. Someone improves the comparison algorithm and replaces the helper, but the Markdown instructions stay the same. Or somebody decides to run it from a different environment with a much wider set of file permissions.

The previous test may still be perfectly valid for the old combination of code and runner. We need fresh evidence for the changed combination. This is why I would treat the skill, the helper, the dependencies and the execution boundary as one thing to review.

The small exercise on my website lets you check whether a recorded setup contains the required evidence for a constrained trial. It's a useful way to reason about the decision, but it doesn't execute the helper or establish that an operating system is enforcing the stated permissions. For a production solution, you still need to validate the actual runner.

Let's finish by going back to the inventory analyst. Her task was just to understand which parts changed after a stock count. Maybe the little local Python comparison already does everything she needs, and the agent adds a convenient explanation. If another package offers genuine additional value, we can evaluate that package with a precise boundary. We don't have to make a choice between trusting all skills and rejecting all skills.

Before I would approve one for a business workflow, I'd like to be able to describe the entire route in plain words: what the agent reads, what program actually runs, what that program can reach and what evidence we're going to collect.

Try this on the next skill you consider installing. Find the first executable action behind the instruction file, then check which component controls its access. If you cannot answer either question yet, you have located the next part of your review.

In the next episode, we'll move from an isolated comparison task to an enterprise support incident. We'll see what a useful AI teammate might do without needing the power to change production.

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
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the comparison example and added a local decision exercise that does not execute a package.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a spreadsheet comparison, a dependency review and a small test with explicit access limits.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained how to repeat a restricted skill review after a dependency changes. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Added a spreadsheet comparison example to show what to check before granting a shared skill access.</span></li>
</ul>
