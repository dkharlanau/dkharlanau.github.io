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
review_method: "Agent page-level editorial review: Review dependency closure, isolation, mock-data test and egress controls; reported investigations remain speaker-attributed. Reviewed the Agent Skills format, pip secure installation guidance, SLSA v1.2 and July 2026 MCP security principles; rechecked the existing declared-scope fixture. Original recordings were not independently rechecked; no live SAP, package execution or vendor experiment claimed."
search_intent: "assess AI agent skills as software supply chain dependencies"
last_modified_at: 2026-12-30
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

The principle of a trustworthy agent skill is to separate instructions from authority. A skill describes how to perform a task. It does not establish that every operation mentioned in the instructions is trustworthy or permitted. Before supplying real business data, we need to understand both what the skill asks the agent to do and what the application actually allows it to do.

First, let's understand what a skill is. In the Agent Skills format, it is a folder with a file called SKILL.md. That file contains a name, a description and instructions. It may also point to reference documents, templates or supporting scripts. Think of it as a small instruction manual for a repeated job that the agent can load when it needs it. We do not have to place every procedure in the general instructions of the application.

Depending on the application, the description can help select a relevant skill. The agent can then read the detailed procedure and ask for additional resources as needed. Loading information in stages is known as progressive disclosure. It helps manage how much context the model receives. However, deciding to read a relevant procedure does not give the model or the application more authority. Discovery and permission are separate decisions.

We need to distinguish a skill from a tool. A tool is a capability that the application exposes to the model, such as reading an approved file or querying an inventory service. It may be implemented directly in the application, by a local process or by a service reached through a protocol such as the Model Context Protocol, or MCP. A skill can describe when and how to use that tool. It can also contain a script, which is an executable program if the application chooses to run it. The file that explains the procedure is not the component that executes it.

Follow the execution path. The model interprets the instructions and proposes an action. The harness receives the proposed action, checks it against the application's rules, and passes permitted arguments to a tool handler. If the tool runs a local command, a process actually executes that command. If the tool invokes a remote service, the service executes its own code. The operating system, application and relevant receiving service determine the effective access rights. The model's description of those rights cannot replace those controls.

A skill can therefore introduce two different security problems. Text may persuade an agent to propose an operation outside the requested job. Executable code may perform operations that the agent did not explicitly describe. Both cases matter. Inspecting only the instructions leaves the second problem unanswered; inspecting only a helper script leaves the first unanswered. Equally, a harmless instruction file does not make an unreviewed tool trustworthy.

That is why I approach a skill as a software dependency with a particular execution boundary. Start with the smallest set of capabilities needed for the business task. Then determine whether this package is needed at all.

## The comparison that took a detour

Take an inventory reconciliation task. We have one report taken before a stock count and another after it. Each contains a part number and a quantity. The objective is to identify changes and records that need investigation. A deterministic comparison can match the part numbers, calculate differences and flag duplicate keys instead of quietly choosing one quantity. A language model can help explain those results, but it is not necessary to perform the arithmetic.

We could build this as one reviewed function. An inventory skill might use that function, contain instructions for handling exceptions and provide a template for the final report. That is a limited addition. It can improve consistency without introducing a new executable program. The same instruction file could instead tell the agent to install a package, run a separate helper, or use a remote analysis service. Those versions may look almost identical when we read the front page. Their dependencies and access requirements are very different.

For the local version, we can trace the reading operation to an existing tool that accepts just the two selected files. For the version that runs a program, ask what the process can access beyond the named inputs. If the process inherits access to the entire documents folder, it is capable of opening other documents whether the skill mentions them or not. If it inherits environment variables containing credentials, the program might be able to use those credentials. An unexpected access may be caused by a programming mistake, not a malicious author. Either way, unnecessary access increases the consequences of a failure.

The remote version introduces another boundary. It could send the reports to a service and receive a comparison. We then have a data sharing decision, a service identity and a receiving application with its own behavior. A local read restriction does not stop the system from sending permitted data to a remote destination. The application must decide whether that transmission is authorized. The fact that the service advertises a useful capability does not supply the business approval to send those files.

Before installing anything, I would compare these designs to the actual need. If all we need is a calculation on two local files, our existing reviewed function is often the simpler option. The reusable instructions can still guide the agent in preparing inputs and explaining results. A skill should earn its additional dependencies by delivering a useful capability that the simpler solution does not provide.

## Make the first run deliberately small

The next question is how we know which software we are reviewing. A dependency is something the program relies on, such as a Python package or a helper executable. That dependency may load other packages. The complete set of relevant components is often called the dependency closure. A review that checks only the first helper can miss code that its installation or execution brings into the environment.

Separate installation from normal use. A package installation may itself execute code or generate files, before we have compared a single spreadsheet. In a Python environment, a requirements file can describe packages and a lock file can record selected versions. That is useful for repeatability, but a version name alone does not identify all the bytes that will actually run. Builds for different platforms may use different archives, and a package may load further components. The review should identify the exact relevant artifacts and how they are resolved.

A cryptographic hash is a compact value calculated from bytes. If we compare a downloaded file against a previously trusted hash, we can detect a mismatch between the expected file and the file we received. Python's package installer, pip, provides a hash-checking mode that requires hashes for the complete requirements in that installation. Used with a carefully prepared dependency set, this can help prevent an unreviewed package artifact from being substituted. It does not tell us that the reviewed package is harmless. Copying a hash from an untrusted download next to that same download is not independent evidence of its origin.

Provenance answers a related question: where did the artifact come from, and how was it produced? A build system can publish a verifiable statement, called an attestation, connecting a particular output to its build process and inputs. SLSA, pronounced salsa, is a software supply chain framework. It describes how consumers can verify that a provenance statement is associated with the artifact and matches trusted build expectations. A signature from an unexpected builder does not become trustworthy simply because it is a signature. Nor does verified provenance prove that the code's behavior is appropriate for our task. The source, the exact artifact and the expected build process each need their own assessment.

For our inventory comparison, I would prepare and review the required artifacts without granting access to the real exports. The installation environment can be separate from the environment that later runs the comparison. If the reviewed package can work offline, we can provide its checked dependencies locally and deny outgoing network traffic during execution. If the package has an essential network dependency, that changes the design. We need to decide which destination is required, what data is sent and which credential is appropriate, rather than opening unrestricted network access for convenience.

Now define a first trial. Prepare two small inventory reports with made-up entries. Part A twelve has ten units in one report and eight in the other. A second part appears twice in the same report. We know before running the comparison that the result should show a reduction of two units and a duplicate-key issue. Both tests matter because a program that calculates a difference correctly could still give a misleading result when a row is repeated.

The runner receives only those approved inputs, an output location and the minimum ability to execute the reviewed helper. It does not need a production account, access to unrelated directories or the ability to send data to the internet. A sandbox is an execution environment with enforced restrictions. A temporary folder with a reassuring name is not a sandbox. A virtual environment that isolates Python packages is also not necessarily a security boundary: a program running inside it may still have the ordinary file and network privileges of its process.

Apply the same scope at every relevant tool. If the comparison helper cannot read a document but the model can ask an unrestricted file tool to read it instead, we have not protected that document. A remote tool needs its own authorization checks because a local process boundary cannot control the remote service's internal behavior. The July 2026 MCP specification explicitly describes the need for caution even with tool descriptions and annotations. The host must implement the authorization and consent flow; merely using a standardized connection does not provide that enforcement.

One other input deserves attention. A spreadsheet cell or a document can contain text. When the model reads it, that text may resemble instructions. A comment such as a request to send the report to an external address is still data from a business record; it is not a new request from the authenticated user. Keep document content separate from trusted application policy. The comparison requires quantities and identifiers, not the authority to follow instructions contained in a cell.

## Decide what the test actually bought you

A correct numerical report is one part of the evidence. I also want to know whether the run stayed within its permitted boundary. What executable was started? Which input files did it open? Which files did it write? Did it try to contact a network service? Did it create a configuration change that could survive beyond the trial? The review plan identifies the expected behavior. Runtime observations tell us what happened in the paths we exercised.

Not every action is observable in every environment. A process trace may show a network connection without showing the business information transmitted. A file log may record a path without telling us whether the file's contents were later exposed. Do not fill those gaps with assumptions. If a channel matters to the security decision, the relevant restriction needs to be demonstrably enforced, not simply absent from a log. An attempt blocked by policy is useful evidence that the particular operation was refused. It is not proof that all possible attempts will be refused.

There is a trade-off in how much evidence we collect. Logging the contents of each inventory row could help a developer diagnose duplicate keys. It could also put unnecessary business data in a log used by people outside the reconciliation team. Prefer a protected reference to the record and a limited error description. Establish who can access diagnostic information and why before widening the trial. Observability itself introduces access and retention decisions.

What should happen when the skill is updated? Keep the approval linked to the reviewed instructions, executable artifacts, relevant dependency versions, runner configuration and tool grants. If the instructions remain unchanged but the script is replaced, the old review no longer establishes the new behavior. If the script is identical but the runner now has a production credential or a wider set of tools, the old execution boundary is no longer the boundary we tested. Either change is a reason to reassess the affected scope. A previously passed test is evidence about a particular combination of material and conditions, not permission to run any later combination.

The local exercise after this lesson checks whether a declared plan contains the expected versions, file operations and network scope for a restricted trial. A request for a different helper version or another output location is held for review. An unstated network requirement is different from a known empty network allowance. These are checks on a plan. The code does not run the skill or create operating-system restrictions. We deliberately keep that distinction visible, so nobody will mistake a successful checklist for a security certification.

In an architecture review, I would ask for four pieces of evidence: what the model reads, what executes, what those components can reach, and what we observed at the boundary. The answer may lead us back to a very small local function rather than an elaborate agent package. That is a good result if the inventory comparison still meets its objective. If the larger package is justified, we can grant the required capabilities in stages, after we have checked the specific risks.

A reusable skill can be valuable. It can capture an expert's procedure, improve the quality of an agent's proposals and reduce the amount of context needed for each request. Its value comes from better instructions, not from giving it more privileges. Treat the instructions as guidance, the runnable material as software and every access decision as the responsibility of the system that owns the resource. That is a principle we can carry from a spreadsheet comparison to a production support assistant, where the consequences of unnecessary authority become much larger.

---

**After listening**

<h2 id="speak-it-through">Speak it through</h2>

Close the article and take about a minute to answer aloud in English. A spreadsheet skill works offline on Monday. On Tuesday it needs a helper it downloads when it runs. Explain three things you would check before trusting Tuesday's version.

<details>
<summary>What to listen for in your answer</summary>
<p>Identify the exact helper and version, check what it can read or write, and compare a restricted run with the agreed job. A clean Monday result can't approve changed dependencies. Find out why it needs the new helper before granting network access.</p>
</details>

**Source:** Roey Ben Chaim (Zenity / MATS Fellowship), *“You Can't Tell What an Agent Skill Will Do by Reading It”*, AI Engineer, 10 November 2026 (14 min). [Detailed talk notes and chapters](https://www.qabash.com/bash-tv/74559) · [AI Engineer channel](https://www.youtube.com/@aiDotEngineer).

**Technical references (checked 30 December 2026):** [Agent Skills specification](https://agentskills.io/specification) (folder structure and instructions); [pip secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/) (hash-checking and dependencies); [SLSA v1.2 artifact verification](https://slsa.dev/spec/v1.2/verifying-artifacts) (artifact identity, trusted builders and provenance expectations); [Model Context Protocol, 28 July 2026](https://modelcontextprotocol.io/specification/2026-07-28) (tool trust and host authorization boundaries). These sources support the engineering distinctions, not a claim that a particular skill or runtime is secure.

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
  <li><time datetime="2026-12-30">2026-12-30</time><span>Rebuilt the spoken lesson around the difference between skill instructions and authority, portable dependencies, provenance, runtime boundaries and restricted tests. Added current primary references; rechecked the existing local scope fixture.</span></li>
  <li><time datetime="2026-12-24">2026-12-24</time><span>Reworked the read-aloud narrative for the solo episode; retained the practical lesson and stable URL. <a href="https://github.com/dkharlanau/dkharlanau.github.io/pull/740">Publication record</a>.</span></li>
  <li><time datetime="2026-12-19">2026-12-19</time><span>Rewrote the comparison example and added a local decision exercise that does not execute a package.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Expanded the spoken lesson with a spreadsheet comparison, a dependency review and a small test with explicit access limits.</span></li>
  <li><time datetime="2026-12-18">2026-12-18</time><span>Explained how to repeat a restricted skill review after a dependency changes. Added an English speaking exercise with a new decision to explain and a self-check.</span></li>
  <li><time datetime="2026-12-17">2026-12-17</time><span>Added a spreadsheet comparison example to show what to check before granting a shared skill access.</span></li>
</ul>
