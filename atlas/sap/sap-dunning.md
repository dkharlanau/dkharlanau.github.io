---
layout: default
title: "SAP S/4HANA Dunning: Process, Configuration and Diagnostics"
description: "Understand how FI-AR dunning works, configure procedures and levels, and trace why an assigned procedure may produce no payment reminder."
permalink: /atlas/sap/sap-dunning/
atlas_section: sap
domain: SAP operations
subdomain: Receivables management
concept_type: technical guide
content_model: technical_guide
sap_area: "FI-AR / SD-FI / Business Partner"
business_process: Order to cash
search_intent: "SAP S/4HANA dunning process configuration and why no dunning notice is generated"
status: needs_verification
verified: false
robots: noindex,follow
sitemap: false
last_modified_at: 2026-12-11
author: Dzmitryi Kharlanau
tags:
  - sap-s4hana
  - fi-ar
  - dunning
  - order-to-cash
  - master-data
related:
  - /atlas/concepts/order-to-cash/
  - /atlas/sap/sap-account-determination-diagnostics/
  - /skill-hub/sap-ams/sap-dunning-diagnostics-working-skill/
---

<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/sap/">SAP</a></li>
    <li aria-current="page">SAP Dunning</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">SAP FI-AR · Order to cash</p>
    <h1>SAP Dunning: a procedure is not a process</h1>
    <p class="note-subtitle">From an unpaid invoice to a payment reminder: what to configure, when to use it, and why a valid procedure can produce no notice at all.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <h2>Start with the unpaid invoice</h2>
    <p>Suppose a customer receives goods worth EUR 5,000 and has 30 days to pay. The invoice is posted to Accounts Receivable, but the money does not arrive. Someone now needs to decide whether to remind the customer, when to send another reminder, and how the message should change if the debt remains unpaid.</p>
    <p>That is the purpose of <strong>dunning</strong> in SAP. It turns a receivables policy into a repeatable process for identifying overdue financial items and generating payment reminders or more formal notices. It helps Accounts Receivable teams manage volume and maintain a consistent follow-up policy. It does not collect cash by itself.</p>
    <p>When I look at this from an SD or master-data perspective, the important distinction is that the billing process creates the financial obligation, while FI-AR owns the overdue receivable and the reminder. Maintaining a field in the Business Partner is only one step. A dunning procedure is a rule set, not evidence that a customer has received a letter.</p>

    <h2>Where dunning fits in Order-to-Cash</h2>
    <ol>
      <li><strong>Sales and billing:</strong> a customer buys goods or services. Billing transfers the relevant receivable to FI; an SD invoice without a successful accounting posting is not yet the FI open item needed here.</li>
      <li><strong>Accounts Receivable:</strong> the customer open item has an amount, baseline date, payment terms and a resulting net due date. Direct FI invoices can enter the same AR process without an SD order.</li>
      <li><strong>Payment and clearing:</strong> incoming payments, credit memos and clearing change the outstanding balance. An uncleared payment may require investigation before any letter is sent.</li>
      <li><strong>Dunning selection:</strong> a scheduled or manual run evaluates eligible accounts and items against the applicable procedure and current financial situation.</li>
      <li><strong>Proposal and notice:</strong> the team reviews proposed actions where necessary, creates notices and checks output. Relevant dunning history is updated during final notice processing, not simply because a proposal exists.</li>
      <li><strong>Follow-up:</strong> payment, dispute handling, collection activities or an approved escalation follow. A sent notice is an operational result; a cleared receivable is a different result.</li>
    </ol>
    <p>It helps to separate four states: <strong>configured → eligible → notice created → notice delivered</strong>. Payment is a fifth, independent outcome. Each state has different evidence and a different owner.</p>

    <h2>When it makes sense — and when it does not</h2>
    <div class="decision-table">
      <table>
        <thead><tr><th>Business situation</th><th>Reasonable starting point</th><th>What to avoid</th></tr></thead>
        <tbody>
          <tr><td>Many B2B customers pay on invoice terms</td><td>Periodic standard FI-AR dunning with segmented policies.</td><td>A separate custom program for each sales organization.</td></tr>
          <tr><td>A strategic customer needs a softer approach</td><td>A one-level reminder procedure or an approved manual exception.</td><td>Assuming a one-level procedure means exactly one letter forever.</td></tr>
          <tr><td>Prepayment or card payment before delivery</td><td>Assess whether meaningful open receivables remain. Dunning may not be needed.</td><td>Assigning a procedure just to fill a master-data field.</td></tr>
          <tr><td>Automatic direct debit is the normal payment method</td><td>Design the payment process and the failed-payment follow-up together.</td><td>Sending reminders while collection is still expected through the payment program.</td></tr>
          <tr><td>Complex disputes, promises to pay and collector portfolios</td><td>Consider Collections and Dispute Management in addition to, or coordinated with, dunning.</td><td>Using a generic reminder as a substitute for resolving a valid claim.</td></tr>
          <tr><td>An external platform already sends reminders</td><td>Choose the owner of the customer communication and reconcile the financial state.</td><td>Running two uncontrolled reminder engines.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Dunning and Credit Management are also different. Credit Management helps control future credit exposure; dunning responds to overdue posted receivables. A dunning level is not automatically an SD order block. If a company wants that connection, it needs a separately designed and verified control.</p>

    <h2>Translate the policy into configuration</h2>
    <p>I would first ask the Finance process owner for a simple rule sheet: Which debt is eligible? How long do we wait? Who must not receive a letter? When do we repeat it? What is the next action? Only then would I open customizing. Otherwise, we are choosing SAP values before we know the business policy.</p>
    <p>For classic FI-AR in S/4HANA on-premise or Private Edition, start in IMG: Financial Accounting → Accounts Receivable and Accounts Payable → Business Transactions → Dunning. Transaction <code>FBMP</code> is a familiar entry point for defining procedures in classic systems. Review available standard procedures and copy/adapt one when appropriate. Public Edition uses its configuration environment, including the activities Define Dunning Procedures and Define Dunning Block Reasons; do not assume every classic setting or transaction is exposed in the same way.</p>
    <div class="decision-table">
      <table>
        <thead><tr><th>Configuration object or setting</th><th>What it controls</th><th>Illustrative policy choice</th></tr></thead>
        <tbody>
          <tr><td>Dunning procedure</td><td>Reusable policy identifier and general controls.</td><td>ZB01: standard B2B; ZK01: key accounts.</td></tr>
          <tr><td>Line item grace period</td><td>How long an overdue item is tolerated for dunning.</td><td>3 days to allow for normal processing delays.</td></tr>
          <tr><td>Minimum days in arrears (account)</td><td>At least one relevant item must reach this age before account dunning.</td><td>7 days, to avoid unnecessary early contact.</td></tr>
          <tr><td>Dunning interval</td><td>Minimum wait between account dunning events; independent of the job schedule.</td><td>14 days, even if selection jobs run daily.</td></tr>
          <tr><td>Dunning levels</td><td>Escalation stages, arrears thresholds, message and optional behavior at each level.</td><td>7, 21, 35 days; reminder, overdue notice, escalation notice.</td></tr>
          <tr><td>Minimum amounts and percentages</td><td>Whether debt is material enough for a given level. A failed higher threshold can lead to a lower level.</td><td>EUR 25 / 50 / 100; percentage thresholds disabled for this exercise.</td></tr>
          <tr><td>Always dun</td><td>Whether to repeat an unchanged notice at the relevant level after the interval.</td><td>Off at levels 1 and 2; explicitly decide the final-level behavior.</td></tr>
          <tr><td>Charges, interest and payment deadline</td><td>Permitted charges, interest calculation and stated deadline in the notice.</td><td>No fees or interest initially. Obtain local legal and Finance approval before activation.</td></tr>
          <tr><td>Standard and special G/L transactions</td><td>Which types of FI open items can enter dunning.</td><td>Ordinary invoices initially; validate down payment requests separately.</td></tr>
          <tr><td>Dunning block reasons and dunning keys</td><td>Approved exclusions and item-level restrictions such as a maximum level.</td><td>Documented dispute hold; an approved cap for selected items.</td></tr>
          <tr><td>Company code settings and dunning areas</td><td>Organizational responsibility, grouping and separation of notices.</td><td>Start at company-code level; add areas only when different responsibilities justify them.</td></tr>
          <tr><td>Forms, sender and output</td><td>Notice wording, language, recipient, dispatch and payment instructions.</td><td>Finance-approved templates per level and language; controlled email or print delivery.</td></tr>
        </tbody>
      </table>
    </div>
    <p>These values are a synthetic workshop example, not SAP defaults or a recommended universal policy. SAP permits up to nine classic dunning levels, but more levels are not necessarily better. I would keep the number of procedures small and distinguish them by a real change in business treatment, not simply by customer group or country name.</p>

    <h2>Business Partner: where the procedure belongs</h2>
    <p>In S/4HANA, maintain the customer in the FI customer role (FLCU00), select the relevant company code and open the correspondence/dunning data. The exact UI depends on the app and release. Maintain the approved procedure, dunning block if justified, and relevant recipient or clerk information. If dunning areas are used, maintain the assignment at the applicable area. A dunning area is a financial organizational subdivision, not an SD sales area.</p>
    <p>For classic technical diagnostics, <code>KNB5-MAHNA</code> represents the customer dunning procedure and <code>KNB5-MADAT</code> the last dunning date. Read the dunning record in its company-code and dunning-area context. This is not a general BP attribute or a sales-area field in KNVV. Table names are provided for permitted read-only investigation, not for direct database maintenance or as a Public Edition integration contract.</p>
    <p>For migration or MDG, distinguish business-maintained policy data from operational history. A procedure code that exists in the source must have the same intended meaning and a valid target mapping. Decide with Finance whether and how historical dates and levels should be transferred. Carrying an old last-dunning date into the target can delay a first notice; resetting history indiscriminately can lead to an inappropriate repeat or escalation. Use supported BP maintenance and replication mechanisms and test the receiving FI system.</p>
    <p>A sales-only ship-to does not need a dunning procedure just because it is a customer role in SD. Determine which customer account actually holds the receivable. In a normal SD billing flow this is typically the payer's FI customer account; verify the actual accounting document.</p>

    <h2>Run it: from F150 to a real notice</h2>
    <p>In classic systems, use <code>F150</code> (Dunning). SAP Learning also documents the Create Dunning Notices app for cloud scenarios. Verify app availability, authorization and output configuration in the target edition.</p>
    <ol>
      <li><strong>Prepare the ledger.</strong> Post incoming payments and clear matched items before selection. Investigate exceptions and confirm the run scope and approved recipient policy.</li>
      <li><strong>Maintain run parameters.</strong> Use a run date and identification, the dunning date, documents-posted-up-to cutoff, company codes and customer range. Do not confuse the date identifying the run with the date used to assess arrears.</li>
      <li><strong>Schedule selection.</strong> The program evaluates the accounts, then their open items, then the account-level result. Inspect the proposal, not only the green job status.</li>
      <li><strong>Review the proposal.</strong> Check amounts, levels, exclusions, blocked accounts/items and sample letters. For a small failed case, targeted additional logging helps; avoid expensive detailed logs for every account in a large production run.</li>
      <li><strong>Finalize notice processing.</strong> Approve and generate the output. Classic final print processing updates dunning data on the relevant accounts and items. A proposal alone does not complete this step. A combined selection-and-print run removes the opportunity for a separate proposal review.</li>
      <li><strong>Verify communication.</strong> Check the generated document, intended recipient, correct language and output/spool or email status using the mechanism supported by the landscape. A successful print or email submission is not proof that the customer read the notice.</li>
      <li><strong>Control recovery.</strong> If output fails, check run history and delivery evidence before retrying. Do not create a second business notice just to repair a transmission. If master data or FI documents change after selection, re-create an unfinalized proposal as needed under the agreed operating procedure.</li>
    </ol>

    <h2>Can a procedure exist without any result?</h2>
    <p>Yes. There are several valid reasons for a customer with a populated dunning procedure to receive nothing. I find it more useful to locate the first failed condition than to describe the field as active or inactive.</p>
    <div class="decision-table">
      <table>
        <thead><tr><th>Observed situation</th><th>What to check before changing anything</th></tr></thead>
        <tbody>
          <tr><td>Procedure exists, but the company never runs dunning.</td><td>Job schedule, manual run history and company-code selection. Configuration does not execute itself.</td></tr>
          <tr><td>Customer is missing from selection.</td><td>Correct FI customer and company code, effective dunning area, scope, valid procedure and last dunning date/interval.</td></tr>
          <tr><td>Invoice is posted but not due, or still in grace.</td><td>Actual FI net due date, dunning date, posting cutoff and minimum account arrears.</td></tr>
          <tr><td>Debt is too small or offset by credit items.</td><td>Net dunnable balance and configured level thresholds. Check currency and the special account-balance option where relevant.</td></tr>
          <tr><td>Account or item is blocked, or capped.</td><td>Block reasons and item dunning keys. Do not lift a legitimate exception merely to make the test pass.</td></tr>
          <tr><td>Incoming payment is managed by automatic collection.</td><td>Payment method and payment-block context. In classic FI, incoming collection methods normally leave collection to the payment program unless payment is blocked.</td></tr>
          <tr><td>Customer was recently dunned.</td><td>Dunning interval. An overdue item does not override the waiting period.</td></tr>
          <tr><td>Debt remains at the same level and no new item is included.</td><td>Previous dunning data and the Always dun setting. An unchanged proposal need not result in another notice.</td></tr>
          <tr><td>Proposal exists but no notice was created.</td><td>Final processing status and proposal approval or output job. Check whether the proposal is still open.</td></tr>
          <tr><td>Notice created but customer reports no email.</td><td>Recipient, channel, form, dispatch status and retry history; do not start with procedure configuration.</td></tr>
        </tbody>
      </table>
    </div>
    <p>One particularly useful SAP behavior: a valid unchanged dunning result can be deliberately suppressed unless the relevant level permits repeated notices. When repetition is enabled, the interval still applies. That is why a one-level procedure and a daily job do not necessarily mean daily letters.</p>

    <h2>Try a small end-to-end example</h2>
    <p>Use a test customer with one EUR 500 standard FI-AR invoice due on 1 November. Assign the illustrative ZB01 policy above. Assume no credits, payment collection method, blocks or earlier history, and that each positive run is finalized successfully. Use a test output recipient only.</p>
    <div class="decision-table">
      <table>
        <thead><tr><th>Dunning date</th><th>Days overdue</th><th>Expected result</th><th>Reason</th></tr></thead>
        <tbody>
          <tr><td>4 November</td><td>3</td><td>No notice</td><td>Minimum account arrears not reached.</td></tr>
          <tr><td>8 November</td><td>7</td><td>Level 1</td><td>Age and amount qualify; no prior notice.</td></tr>
          <tr><td>15 November</td><td>14</td><td>No new notice</td><td>Only 7 days since the finalized 8 November notice.</td></tr>
          <tr><td>22 November</td><td>21</td><td>Level 2</td><td>14-day interval and next-level threshold reached.</td></tr>
          <tr><td>6 December</td><td>35</td><td>Level 3</td><td>Next level qualifies and interval elapsed.</td></tr>
          <tr><td>20 December</td><td>49</td><td>Depends on final-level policy</td><td>With no changes, Always dun off suppresses the repeat; on allows it if all other conditions hold.</td></tr>
        </tbody>
      </table>
    </div>
    <p>Now change one input at a time. Reduce the debt to EUR 10 before the first run: the EUR 25 minimum is not met. Set an item block: the invoice should be excluded. Clear the invoice before the next run: it should no longer be an overdue open item. Keep EUR 60 at the higher-level run: the EUR 100 threshold may lower the effective level, and an unchanged result may then suppress a repeat. For an old invoice never dunned before, do not assume the age alone jumps directly to the highest level; classic progression also uses existing item-level history. Test the exact outcome in the target system.</p>
    <p>The point of this exercise is not to memorize dates. It is to demonstrate that the same BP assignment can lead to very different results while remaining correct.</p>

    <h2>Implementation and cutover: how to know it works</h2>
    <p>A design is incomplete if the only acceptance criterion is that a procedure is visible in BP. Agree the approved policies and exclusions with AR; review company-code settings; map and load master data; validate open items and clearing; configure forms and output; define job ownership, frequency, review controls and restart rules; then run a restricted pilot with safe recipients. Compare the proposal and the finalized notice against agreed examples before opening production dispatch.</p>
    <p>Useful operational measures include eligible overdue balance, proposed notices, notices finalized, output failures, duplicate or wrong-recipient incidents, and the amount subsequently cleared. Keep the denominators distinct. A high count of notices does not prove improved recovery, and payment after a reminder does not by itself establish causation.</p>
    <p>Start with standard FI-AR unless a concrete requirement justifies something more. Extensions for delivery or specialized escalation must have an explicit owner, auditable rule, safe retry behavior and supported extension contract. AI may help classify exceptions or prepare a summary from approved evidence, but it should not independently remove dispute blocks or issue unreviewed legal demands.</p>

    <h2>Limitations and release boundaries</h2>
    <p>This guide covers ordinary FI-AR customer dunning. FI-CA (Contract Accounts Receivable and Payable) has a separate account model and proposal/activity processing; industry solutions can define additional actions. Do not apply their configuration steps to classic FI-AR. Output technology, available fields, apps and extensions differ between deployments. Financial and legal treatment must be approved for the relevant jurisdiction. The example has not been executed in a live SAP tenant.</p>

    <h2>Sources and further practice</h2>
    <p>Product behavior and configuration boundaries were checked against the following public SAP documentation on 11 December 2026. The policy, examples and diagnostic method are a working interpretation; validate them in your release.</p>
    <ul>
      <li><a href="https://learning.sap.com/courses/configuring-additional-settings-in-financial-accounting-in-sap-s-4hana/configuring-the-dunning-program">SAP Learning: Configuring the Dunning Program</a> — settings and organizational controls.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/3cb1182b4a184bdd93f8d62e3f1f0741/b7ebd353ca9f4408e10000000a174cb4.html">SAP Help: Dunning Procedures</a> — procedure and assignment.</li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/3cb1182b4a184bdd93f8d62e3f1f0741/c9ebd353ca9f4408e10000000a174cb4.html">SAP Help: Effect of Minimum Amounts and Percentage Rates on Dunning Levels</a> — thresholds and fallback.</li>
      <li><a href="https://learning.sap.com/courses/configuring-additional-settings-in-financial-accounting-in-sap-s-4hana/running-the-dunning-program">SAP Learning: Running the Dunning Program</a> — selection, history, proposals and repeat behavior.</li>
      <li><a href="https://help.sap.com/docs/SUPPORT_CONTENT/fiaccounting/3361880941.html">SAP Help: Periodic Customer Dunning</a> — classic F150 execution.</li>
      <li><a href="https://help.sap.com/docs/SAP_ERP/8edd56c114e74a5e9dff41c8c7add5ae/ec1f31d018974773b72c278c3eae8770.html">SAP Help: Processing Dunning Notices</a> — classic FBMP form-assignment example (Swiss localization).</li>
      <li><a href="https://help.sap.com/docs/PRODUCT_ID/918bca53037f408f91a2295d04ac16bc/e616af23d2b947fbb275deb759b7090b.html">SAP Help: Configuring Dunning and Outputs</a> — Public Edition 2608 configuration environment.</li>
      <li><a href="https://learning.sap.com/courses/closing-activities-in-receivables-management/executing-the-dunning-process_d355e4f8-e5cc-485e-b887-3a3ad51ca0a1">SAP Learning: Executing the Dunning Process</a> — Create Dunning Notices app.</li>
      <li><a href="https://help.sap.com/docs/signavio-process-insights/administration-guide/be4b0a35f6d048eb979899f569509c78.html">SAP Help: Semantic IDs for Performance Indicator Data</a> — KNB5 technical field references.</li>
    </ul>
  </div>

  <section class="atlas-related">
    <h2>Practice the skill</h2>
    <ul>
      <li><a href="/skill-hub/sap-ams/sap-dunning-diagnostics-working-skill/">SAP Dunning Design and Diagnostics — Working Skill</a></li>
      <li><a href="/atlas/concepts/order-to-cash/">Order to Cash</a></li>
      <li><a href="/atlas/sap/sap-account-determination-diagnostics/">SAP Revenue Account Determination</a></li>
    </ul>
  </section>
  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
