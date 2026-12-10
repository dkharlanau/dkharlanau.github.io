# AI Engineering course review packet

Prepared 10 December 2026 for a designated human reviewer. The owner subsequently removed the blanket requirement for human approval and stated that they reviewed and approved the five pages. This packet remains a useful record of the material and checks; its detailed response template is optional, not a publication prerequisite. The owner's review date, sources and findings were not supplied. The owner confirmed that they reviewed and approved all five pages; the date and sources of that review were not supplied. On 10 December, an agent performed a targeted review and the candidate was prepared for indexing. The agent review sampled claims and sources; it was not an independent line-by-line verification of every claim. The automated checks below do not establish that every course claim has been verified.

## Review scope

Read each entire page, including its exercises, code examples, source links and limitations. Check whether a learner can understand, reason, decide, explain and act. Review the nine principles and five outcomes in [Learn North Star](../learn-north-star.md). Check the applicable source and product version for each consequential technical claim, including SAP edition and release where relevant. Check that synthetic fixtures and observed local results are distinguished from real model, user, production and security outcomes.

These SHA-256 hashes cover each page body after the YAML front matter. They allow publication metadata to change without changing the reviewed content. Any substantive content change after review needs another review of the affected material.

| Page | Body SHA-256 | Decisions to review | Human decision | Reviewer and date |
|---|---|---|---|---|
| [Course overview](../../labs/ai-ready/engineering-course/index.md) | `f84aff901adab0c5ec182fba8d7e0ecc09c3361993b5ee350619ebc71db06054` | Course scope, prerequisites, reproducibility claims and draft status. | Pending | Pending |
| [Foundations](../../labs/ai-ready/engineering-course/foundations/index.md) | `fae982d3ff81e43e672d886978677747a8bdcd55c70326d3361943d86e3106f9` | Model inference, tokenization, toy versus pretrained experiments, evaluation coverage and reported results. | Pending | Pending |
| [Connected systems](../../labs/ai-ready/engineering-course/connected-systems/index.md) | `25b9f5e197ada3e52469da9bb7a2aa5a0d283c526d7bcbe1957e6ddf05688a79` | Retrieval, evidence provenance, MCP protocol versions and the limits of local fixtures. | Pending | Pending |
| [Reliable systems](../../labs/ai-ready/engineering-course/reliable-systems/index.md) | `a20fd05c8ab395a7a9c5c133576ba7c1b1235b1b9be44e701100175655af1dbe` | Retry and recovery semantics, authorization, approval boundaries, serving assumptions and security claims. | Pending | Pending |
| [Production and capstone](../../labs/ai-ready/engineering-course/production/index.md) | `da378205027e1b2a4d09b25d0503628d5866a1f90eb3eba722daa284b7ab2f72` | Observability, SAP product and release boundaries, deployment trade-offs, independent verification and capstone claims. | Pending | Pending |

## Preparation evidence

- On 10 December, `check_course.py --timeout 60` returned 44 passes out of 44 offline checks on Python 3.12. These are deterministic local checks, not human assessment, production security validation, model evaluation or proof of learner mastery. The local receipt is `/tmp/sap-course-review.json`.
- The final site build passed. The full Python suite reported 897 passes and 16 skips. The publication contract passed with the five course pages excluded from the reviewed, indexable set.
- A bounded availability check of 28 selected primary-source links returned HTTP 200 on 10 December. The [URL-by-URL receipt](course-source-availability.json) records the sampled requests. Availability does not establish that a source supports every linked claim. Other references were not included in this check.
- A disposable promotion fixture used synthetic review dates solely to test the workflow. After fixing a fenced-code heading error in the metadata generator, generation and a second consistency check passed, and the contract passed for 99 pages including the five fixture pages. This is software test data, not evidence of approval. The actual pages remain unverified and noindex.
- Search Console and site-level checks do not verify the accuracy of course material. The 4 December promotion commit changed these pages to reviewed and indexable, while the course progress register states human review was unconfirmed. A Git author name alone does not identify a human reviewer.
- The source set includes [OpenAI evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices), [MCP lifecycle guidance](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle), [Python subprocess documentation](https://docs.python.org/3.13/library/subprocess.html), [AWS guidance on idempotent retries](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) and [OpenTelemetry traces](https://opentelemetry.io/docs/concepts/signals/traces/). These are examples of references to review, not a claim that every link or statement in the five pages has been verified.

## Reviewer record

For each page, record the reviewer name, role, review date, body hash, decision, actual sources checked, product or protocol versions, material findings, corrections made and unresolved limitations. A reviewer can approve one page while holding another. An approval must refer to the page as a whole, not merely a passing test.

### Response template

The reviewer may complete the record below for each page and return it to the owner, either in this file or in a message. Use the body hash in the table above. Name actual sources and versions checked; if a field has no findings, say so explicitly. Approve only after reviewing the complete page and resolving material issues. Mark a page as held if it needs corrections or cannot yet be approved.

```text
Page:
Body SHA-256:
Reviewer name and role:
Review date (YYYY-MM-DD):
Decision: APPROVED FOR INDEXING / HOLD
Sources and product or protocol versions checked:
Findings and corrections, or none:
Unresolved limitations, or none:
Evidence and gaps for understand, reason, decide, explain, and act:
```

Repeat for all five pages. If changes are needed, describe their location and what must change; the affected content must be reviewed again before approval. A reviewer can return decisions for individual pages at different times.

| Outcome | What the reviewer should record |
|---|---|
| Understand | A concrete example of the mechanism, owner and dependencies the page teaches. |
| Reason | Where the page distinguishes evidence, assumptions and plausible alternatives. |
| Decide | The options, trade-offs and condition that would change the choice. |
| Explain | Whether a reader can explain the business consequence and technical boundary. |
| Act | The next action, prerequisite and evidence needed to verify its outcome. |

## After an evidence-based editorial review

1. Confirm the body hash, document what was checked and resolve material findings. Re-review any material changes.
2. Record the actual review date and provenance on each ready page, distinguishing human and agent review. Change only pages supported by the review evidence to `status: reviewed` and `verified: true`.
3. Define distinct search intents and accurate entity relationships for the five routes. Generate their publication metadata and sidecars through the existing scripts, then use the search promotion workflow. Do not substitute modification dates or automated checks for review dates.
4. Confirm the course overview's current draft statement matches the actual review and publication decision.
5. Run the publication contract, full site build, tests, link and sitemap checks, rendered structured-data and visual checks. Review the exact production artifact and release authorization separately.

A page without sufficient documented review evidence remains `needs_verification`, `verified: false`, `noindex` and excluded from the sitemap. A separate human sign-off is not required.

## Proposed publication metadata for review

These intents, entity bindings and initial relationships are configured in the source registries. They do not change a page's review or indexing status. The existing `ai-architecture` entity is the candidate primary topic for all five pages. The course overview owns the broad course intent, while each module owns its narrower learning task.

| Page | Proposed search intent | Suggested human-readable relationship |
|---|---|---|
| Course overview | Practical AI engineering course from model fundamentals to deployment | Parent AI engineering learning area |
| Foundations | Understand inference and build evidence-based AI evaluations | Course overview and AI evaluation methods |
| Connected systems | Build evidence-aware retrieval and bounded MCP tool connections | Course overview and AI architecture |
| Reliable systems | Design recovery, authorization and inference-serving boundaries for AI systems | Course overview and AI security |
| Production and capstone | Evaluate AI release readiness and enterprise integration boundaries | Course overview and the SAP support AI evaluation guide |

Before generating relationships, confirm each target exists, is reviewed and indexable. The current course pages cannot serve as reviewed targets for one another until individually approved. When fewer than two genuinely relevant reviewed destinations exist, resolve that editorially rather than adding decorative links.

## Starting points for the editorial review

These passages are starting points, not a substitute for reading the complete page.

| Page | Evidence to assess against the five learning outcomes | Transfer or boundary to challenge |
|---|---|---|
| Overview | “One system, twelve decisions” and “Reproduce the course before changing it” connect the learning sequence to runnable evidence. | Check whether the dated 38-check observation is clearly distinguished from the current 44-check run and from learner outcomes. |
| Foundations | Sections 1.1–1.5 explain inference and give a predict–run–break exercise. Section 3.8.5 compares exhaustive finite rules with a language task. | Ask for a missing-value example that must produce insufficient evidence. Check that model confidence cannot authorize the business action. |
| Connected systems | Sections 4–6 connect retrieval, MCP and a bounded decision loop to evidence and ownership. | Ask how a retrieved instruction differs from an authorized tool action and what happens when a required record is missing. |
| Reliable systems | Sections 7–9 connect uncertain tool outcomes, authorization and serving trade-offs. | Ask what evidence distinguishes a timeout from a confirmed rollback, and who can approve a retry. |
| Production and capstone | Sections 10–12 connect observability, enterprise integration and independent report review. | Use the changed-location or missing-currency transfer example to test whether correct numbers are still rejected when identity or context is wrong. |

For each row the human reviewer should record evidence for understand, reason, decide, explain and act, together with any gap. These are assistant-selected passages; no learner has been tested and no human approval is implied.

## Publication decision, 10 December 2026

The owner confirmed review and approval of the five pages. An agent additionally inspected the course structure, selected technical claims, source availability, examples, limitations and offline checks. The agent corrected the overview status, clarified the historical capstone runner statement, and added a short example and contextual module links. The selected source checks do not establish every claim; production security, real SAP integration and learner mastery remain unverified. The `last_reviewed` date records the agent review on 10 December, not an inferred date for the owner’s review. The hashes in the original table are pre-correction review-packet hashes, preserved as historical evidence. The current page hashes are:

- `labs/ai-ready/engineering-course/index.md`: `53efc385d4cafaf871a235505a0ff9ca216425f663ca03defd353011b8a047c3`
- `labs/ai-ready/engineering-course/foundations/index.md`: `329db5e07b0106a3edcfd17fe612dc51e02ec47a706c649e389e9b75c2b8b589`
- `labs/ai-ready/engineering-course/connected-systems/index.md`: `f988b74f48ef9f806069d26513f1e6578390317c56fcb866f3332bad76db6fb8`
- `labs/ai-ready/engineering-course/reliable-systems/index.md`: `36e4a3ac4471f111c288d52cb308b863e339660fcace7fcd5ef763c83c542579`
- `labs/ai-ready/engineering-course/production/index.md`: `a808cdf95ba24a23dd6e6df7cd7c912be5d93aff53a03cac61924b754049c644`
