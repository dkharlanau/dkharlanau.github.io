---
layout: default
title: "What makes an AI factory?"
description: "Explore EPAM Hyperfactory, hyperscale computing and agent workflows. See when a project with MCP and skills becomes a repeatable delivery process."
permalink: /labs/ai-ready/engineering-course/production/ai-factories/
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-04
hide_global_cta: true
tags: [ai, engineering, agents, evaluation, enterprise-architecture]
career_impact: mapped
career_skills: [ai-agents-mcp, ai-business-value, ai-evaluation]
---

[AI Engineering course](/labs/ai-ready/engineering-course/) / [Production and architecture](/labs/ai-ready/engineering-course/production/)

# What makes an AI factory?

Your colleague shows you a repository with two MCP connections and a skill for investigating migration errors. The demo works. On Friday she goes on holiday. On Monday a new case arrives, the source system times out, and the business asks who will pick it up. To decide whether she built a personal tool or a small delivery factory, watch what happens on Monday.

The word *factory* has several real meanings in AI engineering. A good opening question is **“What comes out of this factory, and who decides that it is good enough?”** A cloud operator may sell inference capacity. A partner engineering team may deliver tested connectors. A support team may investigate cases until a reviewer can act. Each answer leads to a different architecture.

## What does the factory produce?

<div class="table-scroll study-table" tabindex="0" role="region" aria-label="Four uses of the word factory in AI engineering">
<table class="study-table__table">
<thead><tr><th scope="col">Name in use</th><th scope="col">What it delivers</th><th scope="col">What to inspect</th></tr></thead>
<tbody>
<tr><th scope="row">Infrastructure AI factory</th><td>Capacity to train or serve models. NVIDIA’s designs combine accelerators, networks, storage and software. At hyperscale, power and cooling become major design decisions.</td><td>How many requests can it serve within the latency target and power budget?</td></tr>
<tr><th scope="row">Factory for AI integrations</th><td>Reusable products for other teams. Google Cloud’s Gemini factory helps partners choose a use case, build an integration, test it and take it to Marketplace.</td><td>Can a customer install the connector, grant the intended permissions and complete the advertised task?</td></tr>
<tr><th scope="row">AI-assisted software or operations factory</th><td>Completed engineering work. StrongDM describes agents building software from specifications and testing it against scenarios. OpenAI uses a factory to investigate performance problems and check recovery.</td><td>What evidence would cause the team to reject a proposed fix or reopen a case?</td></tr>
<tr><th scope="row">EPAM AI Hyperfactory</th><td>A way to organize delivery across a portfolio. Teams share agents, automation, reusable factories and controls across planning, engineering, testing and operations.</td><td>What can a second team reuse, and who owns delivery quality and exceptions across teams?</td></tr>
</tbody>
</table>
</div>

These meanings can coexist. A team could use rented inference to run a software factory, and a portfolio could reuse that team's approach. The term *hyperscale* tells you about the scale of the computing infrastructure. In the sources below, *Hyperfactory* names EPAM's delivery model. The spelling *Hyper Scale Factory* alone gives you too little information to infer a specific product, stack or maturity level. The EU also runs an initiative called **AI Gigafactories**. EuroHPC's July 2026 call sought proposals for up to seven large computing facilities. [NVIDIA AI factories](https://www.nvidia.com/en-us/solutions/ai-factories/) · [Microsoft's hyperscale datacenter example](https://blogs.microsoft.com/blog/2025/09/18/inside-the-worlds-most-powerful-ai-datacenter/) · [EuroHPC call](https://www.eurohpc-ju.europa.eu/eurohpc-joint-undertaking-launches-ai-gigafactories-call-2026-07-30_en)

EPAM describes Hyperfactory in a public delivery leadership role. Its AI/Run material names CodeMie, ELITEA and DIAL as platform choices. EPAM's open-source DMTools project offers a related example. A change to a ticket can start a CI job, pull in the relevant context and produce a branch and pull request. Later stages handle review, rework and linked tests. This example shows how the pieces fit together. The public Hyperfactory description leaves the tooling for individual engagements open. [EPAM's definition](https://careers.epam.com/en/vacancy/portfolio-delivery-director-ai-native-engineering-hyperfactory-transformation-bltf89579yifnipq92w_en) · [AI/Run](https://solutionshub.epam.com/space/ai-run) · [DMTools workflow](https://dmtools.lab.epam.com/) · [StrongDM engineering account](https://factory.strongdm.ai/)

## Where MCP and skills fit

An **MCP server** can expose tools and resources to an AI application through a common protocol. For our case, a tool might read an approved pair of records. An **agent skill** packages instructions and can include scripts or reference material. Our skill might explain how to investigate a suspected mismatch and what evidence the reviewer needs. The application and the underlying systems still have to enforce access. [MCP introduction](https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro) · [Agent Skills](https://agentskills.io/home) · [Course module on connected systems](/labs/ai-ready/engineering-course/connected-systems/)

**Yes, one repository can contain a small factory.** For a delivery workflow, I would use that description once another operator can take the next case through to an accepted outcome or a named exception, using a process the team can inspect and improve. On Monday I would check four things.

1. **A case with an owner.** A ticket, file or event starts work. The case keeps its identity and state when the chat ends. A second delivery of the same event returns to the existing case.
2. **A trustworthy decision.** The runtime checks access and records the inputs and rule version. Code compares exact values. The model can explain a discrepancy. A reviewer can see the evidence and send the case back.
3. **A way out when work stops.** A failed read has a retry limit and an owner. The case stays open if the team still owes the business an answer. Someone else can resume it without reconstructing a conversation.
4. **Feedback from the outcome.** The team tracks accepted cases, review time, rework and failures. If the same mistake recurs, it becomes a test for the next change to the skill or model. Use the [course evaluation exercises](/labs/ai-ready/engineering-course/foundations/) to design that test.

That is a working test for this course. A queue, a database and an existing review screen may be enough. If a weekly batch already compares every record correctly and the reviewer needs only a list of differences, keep that baseline. Add a model where interpreting or explaining an exception saves measurable effort.

## How one team crossed that boundary

OpenAI's performance engineers published a particularly clear example on **19 November 2026**. They first taught Codex their investigation method through a reusable skill. It could diagnose a slowdown, but an engineer still copied alerts in and results out. They then automated the alert. This saved a handoff, yet someone still had to find the discussion later and check what happened to the proposed fix. [OpenAI engineering account](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/)

Their Performance Factory gives each investigation a persistent task. A dispatcher assigns ready work. An agent investigates, a separate session challenges its explanation, and an engineer decides whether to ship the change. A deployment event wakes the workflow and it checks the performance metric again. If there is no improvement, the investigation goes back to the team. *Pull request merged* and *users are seeing normal response times again* are two different observations. The latter is what justifies closing the incident. [Workflow and recovery checks](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast/)

## What changed recently?

Three announcements close to the **4 December 2026** source check illustrate different directions.

- **10 November — building integrations.** Google Cloud described its Gemini factory, previously called Agent Factory. Partners can choose between an MCP connector, a skill, a plugin or an agent. The program includes engineering support and validation on the path to a Marketplace listing. In this example, an MCP connector can be what the factory *produces*. [Google Cloud engineering walkthrough](https://cloud.google.com/blog/topics/partners/inside-the-gemini-factory-accelerating-partner-solutions)
- **1 December — operating a fleet.** AWS made Agent Registry fleet view generally available in the regions that offer the registry. An administrator can quarantine an AgentCore Runtime agent, ending active sessions and blocking new ones. AWS separately released cost estimates by session and trace in preview in three US regions. These controls help when several teams run agents and one starts failing or spending unexpectedly. [Fleet view and quarantine](https://aws.amazon.com/about-aws/whats-new/2026/12/aws-agent-registry-fleet-view-governance/) · [Cost visibility and preview scope](https://aws.amazon.com/about-aws/whats-new/2026/12/agentcore-agent-fleet-cost-visibility/)
- **2 December — deciding where inference runs.** AWS announced Anthropic Claude and OpenAI models through Amazon Bedrock on AWS AI Factories in customers' data centers. Model availability varies by geography. Here the design decision is where the model processes data. You still need to design the workflow that uses the answer. [AWS infrastructure announcement](https://aws.amazon.com/about-aws/whats-new/2026/12/ai-factories-frontiermodels-on-premises/)

## Try it on a migration review

A fictional SAP migration team asks for a factory to review business partner differences. Its output is a reviewed comparison or an exception with a named owner. A data steward owns corrections. The exercise uses synthetic records and runs offline.

Download [enterprise.py](../../enterprise.py). Before running it, predict the results for **mapped difference**, **old batch** and **target denied**. For which of them should the tool make zero reads? Then run the fixture locally.

~~~bash
python3 enterprise.py
~~~

Each row includes a case, a verdict, a reason, the number of reads and whether the fixture behaved as expected. Find two rows with `"pass": true` that require different business actions. On paper, add columns for the next action owner and the evidence needed to close the case. Give the records to a second operator and see whether they can continue without you.

<details>
<summary>Check your routing decisions</summary>
<p><strong>Mapped difference</strong> returns <code>MISMATCH</code> after two reads. The steward can accept a finding with the mapped keys and values, or challenge the rule. <strong>Old batch</strong> returns <code>INSUFFICIENT</code> after two reads. The extraction owner needs comparable snapshots before anyone can conclude the business data differ. <strong>Target denied</strong> returns <code>DENIED</code> with zero reads. The access owner can confirm the boundary or arrange approved access. All three pass their fixture. Only the first supports a mismatch finding.</p>
</details>

**Change one condition.** The source owner delivers a corrected snapshot tomorrow, and its notification arrives twice. Sketch the case states and the event identity you would store. Your design should reopen the waiting case, record the new snapshot version and create one review task for that version. Show what the operator sees after a restart. The supplied script tests comparison logic. This handoff and recovery design is your exercise.

**Defend the investment.** Two fictional pilot runs each receive 100 comparable cases. The current workflow costs €60 in review and processing and delivers 90 accepted cases within the deadline. The candidate costs €48 for model calls, processing and review, and delivers 60. Which would you expand? Calculate total cost divided by cases accepted by the deadline, then name one missing measure that could change your decision.

<details>
<summary>Compare your recommendation</summary>
<p>The current workflow costs about €0.67 per case accepted by the deadline. The candidate costs €0.80 and leaves more work outside the deadline. Keep the current workflow for this workload while you examine the rejected and late cases. Compare false acceptance rates on independently checked examples and the time needed to finish the backlog. If the new system catches costly errors that the old workflow approves, the extra cost may buy something valuable.</p>
</details>

A second migration team could reuse the case tracker, evidence format and retry handling. Its data steward would still have to approve its own field mappings. Reusing another market's business rules by accident would make the comparison faster and wrong.

**Thirty-second architecture exercise.** A sponsor says, “Both teams use the same MCP tools. Can we call this a Hyperfactory?” Answer in English. Name the output, one shared capability worth funding, and one decision the local process owner must retain. Then explain what evidence from a second team would change your recommendation.

[Return to enterprise architecture and the capstone](/labs/ai-ready/engineering-course/production/)
