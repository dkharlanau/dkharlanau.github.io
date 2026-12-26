# Decision Library · offline workspace

A portable collection of Dzmitryi Kharlanau’s public writing, reasoning method and task instructions. Open this folder in a terminal with Node.js 22 or later.

~~~sh
node desk.mjs
~~~

Open [the local workspace](http://127.0.0.1:4203/). Stop it with Ctrl+C. On a Mac you can also double-click **Open Library.command**. You need no package installation, Python, Ruby, API key or model for browsing. This is a snapshot. Only following an original article link needs internet access.

## Try a decision

Search for “IDoc status 03”. What did the sending system actually prove? Find the passage, open the IDoc workflow and inspect its steps. Read the brief before copying it into an assistant. The brief separates quotations, interpretations, further reading and instructions for the assistant.

~~~sh
node desk.mjs verify
node desk.mjs search "IDoc status 03"
node desk.mjs ask "Can I retry an order after a timeout?"
node desk.mjs skills "reconciliation"
node desk.mjs skill sap-idoc-diagnostics
node desk.mjs workflows
node desk.mjs workflow migration
node desk.mjs brief "An IDoc shows status 03 but the receiving order is missing" --workflow idoc
~~~

Append --json for structured output. Questions on the command line may remain in shell history. Use only public or fictional situations. Searches stay local. No instruction file is executed and no assistant is contacted automatically.

## Work inside a project

Keep this folder intact. Copy it into another project as a subfolder or clone it alongside the project. Run the command by relative path from anywhere, for example **node ./decision-library/desk.mjs search "master data ownership"**. It reads the library’s own files and does not scan the host project. If another repository owns the top-level instructions, explicitly point the assistant to this folder’s [agent guide](AGENTS.md). There is no global installation.

Try giving a folder-aware assistant this request.

> Read the local agent guide and use the migration workflow. Two loads have the same row counts, but some keys changed. Give a provisional decision, the smallest discriminating check, the responsible role if known and a condition that would reverse the call. Cite exact article sections and distinguish them from the exercise.

For a text-only assistant, use **Copy decision brief**. If the assistant cannot read the folder, include selected skill instructions yourself. See the [reasoning method](scripts/decision-desk/METHOD.md), [skill and workflow map](SKILL-MAP.md), [ten case exercises](DECISION-REVIEW.md) and [two optional local MCP servers](START.md).

## Optional local model

On a Mac with an existing compatible llama.cpp executable and GGUF weights, run **zsh scripts/decision-desk/Start.command** and open [the private model edition](http://127.0.0.1:4201/). Set DESK_SERVER and DESK_MODEL if the default LM Studio Qwen 3.5 9B installation is unavailable. This optional tool drafts answers and can revisit one changed fact. It never contacts a remote model. Review the reasoning and citations before using it.

## Provenance and limits

Only indexed excerpts are quotations. Other results may point to further reading. Generated answers are interpretations. Nothing in this folder proves a live system state or authorizes a real-world action. The skills and catalogues come from the same website checkout. See [snapshot metadata](SNAPSHOT.json), [original project](https://github.com/dkharlanau/dkharlanau.github.io), [repository terms](LICENSE), [dataset terms](LICENSE-DATA) and the individual server licenses. The existing terms remain in force. To refresh, generate a fresh export of the upstream project and replace the folder as a unit, preserving any personal work separately.
