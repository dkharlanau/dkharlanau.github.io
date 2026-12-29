# Reading a decision from evidence

A consultant should be able to point to the value on the item, name its owner, explain which later check consumed it and identify the next observation that could change the diagnosis.

## What the existing paths already do

The source scan found 428 titled, non-redirect Labs pages with front matter. Of these, 200 are Enterprise Context, 52 Solution Architecture Bytes, 26 Assessment and 15 Interview Readiness. These are routes including hubs and drafts. The Career inventory also counts files outside this contract. All counts below describe this review snapshot. Regenerate the inventory for a new revision.

| Reader task | Existing owner and evidence | Implication |
|---|---|---|
| Reconstruct a mechanism | Enterprise Context has 29 routes with an extracted model, 74 with literal tables and 12 with rails. Pricing already has a document replay, ordered lookups and static figures. | Use the mechanism's own source. Preserve the full guide around a compact diagram. |
| Explain an answer | The 12-route core study contract starts with Sales Order. Seven of 87 published cases link to the guide. Six Assessment pages link from their bodies. | Reuse the core question and evidence path. A case link alone does not prove coverage of plant precedence. |
| Practice under uncertainty | All 15 Interview Readiness pages use disclosures. Nine contain native controls. Decision Cards contrast choices. Diagnostic Lab's `atp-stock` progressively reveals a zero confirmation with a scope exclusion. | That case has different evidence. Avoid diagnosing the synthetic partial confirmation from it. No direct Interview Readiness body link to Sales Order was detected. |
| Carry a decision across systems | 38 Bytes routes include both architecture and choice views. The B2B order portal connects buyer actions to SAP order references. | Use that owner for interface design. An inbound plant is a provenance question on the order. |
| Find the skill | The guide now supports `sales-o2c` through the roadmap. Memory Atlas and Boss Battles share that skill. Shipping and ATP already have owners. | Share the capability without copying exercises, adding progress state or inventing a new skill. |

### Authoring grammar

A card is the smallest coherent explanation. Pair a principle with an input, condition, outcome and a check that could disprove it. Label master records, configuration and runtime evidence separately. Choose per passage.

| Question | Representation | Boundary |
|---|---|---|
| Which combination selects a rule? | Determination funnel from inputs through a rule to its output. Use a table for exact keys. | Require verified keys and deployment scope. |
| Which source wins? | Priority staircase using `renderEvaluationPath`. Mark the first hit and skipped defaults. | Keep manual entries and inbound values outside the fallback list. |
| What consumes the result? | Typed path with named predicates, backed by the graph. | Distinguish writing, reading, constraining and influencing. |
| Where do two effects meet? | Branch and join with a labelled direct path above the intermediate steps, or alongside on phones. | A dependency does not prove execution order. |
| What changed? | Compare before and after in the same place. Pricing computes an invoice delta. Sales Order invalidates unsupported results. | Change one assumption and name the missing evidence. |
| Which path was used? | Highlight the reached row, spell out the rule and use a dashed line for a hypothesis. | Never present skipped inputs as failed lookups. |
| When is supply needed? | Timeline with milestone labels, calendars and explicit direction. | No invented duration or scale. |
| What explains the balance? | Waterfall only when signed movements reconcile to the published total. | A single confirmed fraction needs only a labelled proportion. |
| How much detail now? | Semantic zoom from answer to checks, spoken explanation and typed evidence using native disclosures. | The core answer stays visible. No score or forced mode. |

Funnel, full timeline and waterfall are authoring recommendations. This pilot implements only the priority, comparison, dependency and disclosure pieces.

### Worked case and limits

The graph `GRAPH-SD-SALES-ORDER-DECISIONS` is marked `researching`. Its eight selected source records are marked `source_verified` for SAP S/4HANA 2025 FPS01 with on-premise Help URLs. These are registry declarations. The reviewed page, the graph, a particular system and the synthetic case have different evidence states. The [SAP Learning explanation of plant determination](https://learning.sap.com/courses/exploring-business-processes-for-supply-chain-execution-in-sap-s-4hana-cloud-private-edition/posting-the-goods-issue-for-a-sales-order_c0ec19d1-076a-4974-927d-67f6540aa719) corroborates the lookup order. [Shipping Points](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/c7894a248ca14f74aca67f97528e5ad7/5d1bbf53d25ab64ce10000000a174cb4.html) and [Route Determination](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/c7894a248ca14f74aca67f97528e5ad7/601bbf53d25ab64ce10000000a174cb4.html) distinguish loading and transportation inputs. No new transaction, table or field is claimed.

`SCN-SD-ORDER-100` gives Plant B on the customer-material record, A in the material master and 60 confirmed of 100 at B. The ship-to plant is unspecified. Removing the specific record would leave a gap. The alternative assumes an explicit value was accepted. It supplies no new shipping point, route, date or quantity. The adapter validates the 13 upstream triples for both ATP outputs. Shipping point also appears in the scheduling input list. It remains an input without an invented edge.

For an interview, first name the document level and distinguish an explicit value from a proposal. Then follow location and timing separately. Compare the actual ship-to zone, configured point assignment, route, calculated date, scope and competing requirements. Recreate the check with the same material and quantity, compare the new schedule lines and retain evidence of the first divergence. The graph cannot identify which requirement caused this shortage. This structure lets an interviewer challenge any link independently.

### Next five existing articles

1. [Shipping](../../labs/enterprise-context/shipping/index.html) — expose backward scheduling and the boundary with delivery redetermination. The pilot ends precisely where dates need proof.
2. [ATP](../../labs/enterprise-context/atp/index.html) — reconcile the existing dated example before visualizing receipts and demand. Separate a scope exclusion from a shortage.
3. [Customer-material records](../../labs/enterprise-context/master-data/customer-material/index.html) — verify the four keys and deployment-specific evidence before comparing two records. This page has inline links but no detected bound register or case.
4. [Sales control plane](../../labs/enterprise-context/sales-processes/control-plane/index.html) — connect the seven backbone rules to eligibility. Prove the difference between a check that never ran and a zero result.
5. [Sales diagnostics](../../labs/enterprise-context/sales-diagnostics/index.html) — reveal the first contradictory observation in one of the six existing cases. Resolve case references before expanding technical claims.

### Audit contract, version 1

Run `python3 scripts/audit_article_coverage.py /tmp/article-coverage.json`. Stable keys and sorted route discovery allow a text diff. Keep generated inventory outside published content. The fixture is `tests/fixtures/article_coverage.json`.

- `routes[permalink]` contains the source file, editorial state, layout, literal anchors, links, inline URLs, managed citations, registered sources and detected components. `registers[name][]` carries ID, URL, status, verification date, release, explicit deployment and the Help URL namespace separately. Null means undeclared. Register membership alone does not verify a claim.
- `models[]` records declared graph or process identity, status, typed edges, mechanisms, inputs, outputs, priority, evidence IDs, synthetic example IDs and drill IDs where available. `unresolved_models` lists bindings outside the parsed file shapes. Folder-backed models, dynamic includes, images, external links and free prose require manual review.
- `core` joins the canonical study contract by route. `cases` joins human references from the published case manifest. `incoming_practice` counts literal inbound practice routes. `skills` comes from Career Factory. `shared_skill_interviews` indicates overlap only. No title similarity, length score or keyword ranking decides coverage.
- `gaps` flags missing structured evidence, unmatched step references, absent parsed mechanisms, figures or direct practice. These are review leads. `review[]` is a human-readable interpretation keyed to real anchors. `coverage-review.json` stores only the ordered queue and editorial reasons. The audit rejects unknown actions, missing anchors or unreviewed targets. KEEP preserves an explanation, COMPRESS identifies repetition, VISUALIZE selects a mechanism, CONNECT names an owner, INTERACT isolates a variable, REFERENCE preserves detail and VERIFY withholds a claim.

### Evidence for the design

| Research observation | Design hypothesis to test |
|---|---|
| [Chandler and Sweller, 1992](https://doi.org/10.1111/j.2044-8279.1992.tb01017.x) studied split attention when learners had to integrate sources. [Mayer and Chandler, 2001](https://tecfa.unige.ch/tecfa/teaching/methodo/Mayer_Chandler01.pdf) found a transfer advantage under a pacing condition in narrated lightning animations. | Place source and outcome together. Let the reader choose when to inspect details. Static SAP text and retention were not tested here. |
| [Carroll and Carrithers, 1984](https://doi.org/10.1177/001872088402600402) studied blocking error states for novices using a word processor. | Progressive disclosure of technical details is a related design hypothesis. Experienced readers still need direct access to sources. |
| [Chase and Simon, 1973](https://www.sciencedirect.com/science/article/pii/0010028573900042) studied familiar chess configurations. [Roediger, 1980](https://psychnet.wustl.edu/memory/wp-content/uploads/2018/04/Roediger-1980_JEPHLM.pdf) distinguished ordered recall from recall of individual items under mnemonic strategies. | Group by meaningful decisions. Keep the location and date paths spatially distinct when rotating the layout. Neither study sets a universal card size. |
| [Gentner, Loewenstein and Thompson, 2003](https://groups.psych.northwestern.edu/gentner/papers/GentnerLoewensteinThompson03.pdf) compared negotiation cases. [Klahr and Nigam, 2004](https://www.cmu.edu/dietrich/psychology/pdf/klahr/PDFs/KlahrNigam.PsychSci.pdf) studied instruction in controlling variables with children. | Hold the item context fixed. Ask what must be rechecked if the source changes. No measured learning or retention gain is claimed. |

A useful follow-up would compare the original and new explanation with consultants, counterbalance presentation order and ask for an unaided explanation of a different order the next day. Record unsupported promises, missing dependencies, time to first discriminating check and source retrieval. No participant data has been collected.

### ADR 01 · Keep the graph at build time

**Decision.** Project the bounded subgraph in Python. Use the existing reader, static ordered lists, tokenized CSS, five decorative inline SVG marks and native radio inputs. No browser graph layout, network lookup, JS dependency, credentials or API calls are added. Normal Jekyll builds render all facts and sources. The CSS fallback retains the worked diagram and both explanations. Text is escaped, links are scoped to SAP Help and Liquid input is rejected.

**Alternatives.** The single-parent tree would lose the join. Visual Workbench and the existing semantic lane include fit larger process maps. The inspected Data Relationship Map and Transformation Graph address lineage. Process as Code, Mapping as Code, Enterprise Change Graph and Enterprise Architecture Composer address governed processes, mappings, impact and architecture configuration. Their identifiers and renderers would add another owner for this five-node projection. Reuse directed paths, labelled states and the graph's own IDs.

Measured standalone files from the npm registry, bytes before and after gzip level 9. These are comparison versions only. Nothing was installed.

| Option | Raw / gzip bytes | Trade-off |
|---|---:|---|
| Native HTML and SVG | 0 additional library bytes | Local, selectable, keyboard accessible and simple to publish. Maintain the bounded contract and responsive connectors. |
| [ELK.js 0.10.0](https://registry.npmjs.org/elkjs/0.10.0) · EPL-2.0 · `lib/elk.bundled.js` | 1,585,569 / 459,790 | [Layout only](https://github.com/kieler/elkjs). An offline build step could avoid runtime cost but would still require labelled HTML, rendering and font measurement. Revisit for many crossing edges. |
| [Mermaid 11.6.0](https://registry.npmjs.org/mermaid/11.6.0) · MIT · `dist/mermaid.min.js` | 2,666,850 / 768,845 | [Diagram syntax and SVG](https://mermaid.js.org/config/usage) add parsing, sanitization and maintenance. Pre-rendering could keep the browser offline. Still needs a readable alternative for detailed labels. |

Reconsider layout automation only after multiple reviewed cases demonstrate a routing problem. Any new parser would need strict inputs, a pinned reviewed version, offline builds, safe SVG output and an equivalent text route.
