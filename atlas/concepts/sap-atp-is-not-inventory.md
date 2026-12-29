---

layout: default
title: "SAP ATP Is Not Inventory"
description: "A practical explanation of why SAP available-to-promise is customer commitment logic, not a simple inventory count."
permalink: /atlas/concepts/sap-atp-is-not-inventory/
last_modified_at: 2026-12-29
atlas_section: concepts
domain: SAP operations
subdomain: Sales and fulfillment
concept_type: business concept
sap_area: "SD availability check / ATP"
business_process: Order to cash
status: reviewed
verified: true
level: 2
last_reviewed: 2026-05-06
author: Dzmitryi Kharlanau
article_visual: atp-inventory-promise-context
og_image: /assets/img/articles/atp-inventory-promise-context.webp
og_image_width: 1536
og_image_height: 1024
og_image_alt: "Inventory differs from ATP confirmation: scope, demand and date matter."

tags:
  - order-to-cash
  - sap-sd
  - diagnostics
related:
  - /atlas/concepts/order-to-cash/
  - /atlas/diagnostics/sap-sales-order-block-diagnosis/
  - /services/sap-ams-consulting/
  - /atlas/concepts/sap-stock-exists-not-promisable/
  - /atlas/maps/order-to-cash-map/
robots: index,follow,max-image-preview:large
sitemap: true
study_example:
  comparison: true
  anchor: stock-in-scope
  name: Why can ATP cover only 30 of 40 units when inventory shows 100?
  description: The inventory report shows 100 units. In this simplified ATP example, 50 units of earlier demand compete
    with a new request for 40. If the check includes 80 units, 30 remain for the new order. Hold the date and demand
    fixed, with no other receipts or controls, and vary only the stock in scope.
  citation: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/d0960a564b52fb37e10000000a44147b.html
  reference: SAP S/4HANA scope of availability check
  prompt: How many of the 100 units are eligible?
  mode: measure
  maximum: 40
  unit: covered
  remainder: short
  cases:
  - label: 70 units
    value: 20
    finding: Half the request is covered.
    summary: Where did the other 80 units go?
    detail: Thirty units fall outside the check and earlier demand uses fifty. Reconcile those two groups separately
      before looking for a shortage on the warehouse floor.
  - label: 80 units
    value: 30
    finding: Ten units of the request remain uncovered.
    summary: What would explain a different answer?
    detail: Inspect which requirements competed for stock at the time of the check. An earlier order cancelled later
      can make the current position look better than the original one.
  - label: 90 units
    value: 40
    finding: The eligible balance covers the whole request.
    summary: Can sales promise the delivery date?
    detail: Check the actual schedule line and the time needed to pick and transport the goods. This exercise isolates
      the supply quantity and cannot establish the arrival date.
  related_example: /atlas/concepts/order-to-cash/#payment-application
  related_label: Follow an invoice from payment to clearing
---
<nav class="breadcrumbs" aria-label="Breadcrumb">
  <ol>
    <li><a href="/">Home</a></li>
    <li><a href="/atlas/">Knowledge Atlas</a></li>
    <li><a href="/atlas/concepts/">Concepts</a></li>
    <li aria-current="page">SAP ATP Is Not Inventory</li>
  </ol>
</nav>

<article class="section note-detail atlas-page">
  <header class="note-header">
    <p class="eyebrow">Atlas Concept</p>
    <h1>SAP ATP is not inventory</h1>
    <p class="note-subtitle">ATP is promise logic. Inventory is stock visibility. Confusing the two creates bad support tickets and bad customer commitments.</p>
    <div class="atlas-pill-row">{% include atlas/status-badge.html %}</div>
  </header>

  <div class="note-body">
    <p>Worked example · <a href="#stock-in-scope">Change the stock available to ATP</a></p>
    {% include article-visual.html %}
    <h2>Core idea</h2>
    <p>Available-to-promise answers a commitment question: what quantity can the business responsibly promise to a customer, and when? It is not the same as asking what quantity exists physically in a plant or warehouse.</p>
    <p>Conceptually, an ATP result is shaped by eligible stock and receipts minus relevant requirements, evaluated for a date and document context. The actual categories are not universal: SAP uses the checking group and checking rule to determine the scope of availability check, including which stocks, receipts, issue elements, and requirements are considered.</p>

    <h2>Inventory question versus ATP question</h2>
    <table>
      <thead><tr><th>Inventory asks</th><th>ATP asks</th></tr></thead>
      <tbody>
        <tr><td>What quantity is recorded in this stock category and location?</td><td>What quantity can this demand confirm, on which date, under this checking scope?</td></tr>
        <tr><td>What is physically or financially present now?</td><td>Which current and future supply/requirements are eligible for the calculation?</td></tr>
        <tr><td>Where is the stock and what status does it have?</td><td>Can this document, customer, channel, or priority consume it?</td></tr>
        <tr><td>Has inventory changed?</td><td>Has supply, demand, allocation, protection, or the requested date changed?</td></tr>
      </tbody>
    </table>

    <h2>Why the distinction matters</h2>
    <p>Many support issues start with a user seeing stock in one report while the sales order confirms less than expected. The first useful question is not whether ATP is wrong. It is which supply and demand elements the check is allowed to consider for this material, location, requested date, and document context.</p>
    <p>Classic availability checking and advanced ATP do not have identical capabilities. Where advanced ATP functions are active, product allocation, supply protection, backorder processing, and alternative confirmation can further shape or reassign confirmations. Treat those as explicit controls, not invisible adjustments.</p>

    <h2>Diagnostic sequence</h2>
    <ol>
      <li>Capture the sales document/item, material, plant and storage location if applicable, requested quantity/date, and confirmed quantity/date.</li>
      <li>Identify the material checking group and the checking rule used by the business process. Confirm the resulting scope of check rather than relying on a remembered default.</li>
      <li>Review the eligible stock and receipt elements by date. Record which supply is included, excluded, delayed, or outside the check horizon.</li>
      <li>Review requirements and existing commitments that consume the available quantity. Use the same segment, location, and time context as the original check.</li>
      <li>If aATP is active, inspect product allocation, supply protection, backorder processing, or alternative confirmation evidence relevant to the item.</li>
      <li>Repeat or simulate the check only after the original context is reproducible, then compare the new confirmation with the documented cause.</li>
    </ol>

    <h2>Evidence for a useful ATP incident</h2>
    <ul>
      <li>Material, plant, storage location or stock segment, document/item, sales area, and requirement class where relevant.</li>
      <li>Requested and confirmed quantities/dates before and after the issue.</li>
      <li>Checking group, checking rule, scope of check, and availability result.</li>
      <li>Relevant supply and demand elements with dates, plus any active allocation or protection object.</li>
      <li>The inventory report and selection criteria used for comparison.</li>
    </ul>

    <h2>A small example: reconcile the quantities before changing the check</h2>
    <p>First reconcile two different gaps. Of 100 recorded units, 20 fall outside the check. Of the 80 included, earlier orders need 50. That leaves 30 for a request of 40, a shortfall of ten.</p>
    <p>The excluded stock and the earlier orders have different owners and evidence. Match stock categories to the active checking scope, then identify the requirements by date. This arithmetic illustrates that distinction. It assumes no further receipts or controls and does not reproduce the full ATP calculation.</p>
    <details class="study-review">
      <summary>Practise the explanation, then open the review</summary>
      <p><strong>Question:</strong> which two observations would you request before proposing a change to the confirmation?</p>
      <p>First reconcile the inventory selection with the check scope: material, location, category and date. Then inspect the eligible supply and consuming requirements in that same context. A larger inventory total does not establish that those units can satisfy this demand.</p>
      <p><strong>Change the condition:</strong> 25 additional units are due tomorrow while the customer requests delivery today. Explain which scheduling and eligibility facts you need before promising a quantity or date. A receipt quantity alone cannot establish a customer delivery date.</p>
    </details>

{% include study-comparison.html %}

    <section>
    <h2 id="listen-scope-sequence-commitment">Listen: scope, sequence and commitment</h2>
    <p>A customer promise must be based on the supply that the business can commit by the required date, not on the stock it can see at this moment. That is the principle I would use to explain available-to-promise, or ATP, to a sales manager, a developer or an enterprise architect. A stock figure describes a position. A promise describes an obligation. The interesting part is the reasoning between those two.</p>
    <p>Let us imagine a company selling industrial replacement parts. On Monday morning an inventory report shows one hundred pieces of a certain product in plant A. A customer asks for twenty-five pieces, and the sales application cannot confirm the whole quantity for the requested date. The salesperson opens the report and sees one hundred. From that perspective, the problem looks obvious: there is more than enough stock. Why does the system refuse the order?</p>
    <p>The first thing I would do is resist the temptation to change the availability check. There are several possible explanations. The report may contain stock that the order cannot consume. An earlier customer may already have a confirmation. A purchase receipt may be due later than we expect. Or the organisation may have established a priority rule to protect supplies for a particular group of customers. We need to identify which of those explanations changed this particular result.</p>
    <h3>Stocks, receipts and commitments</h3>
    <p>Start with the physical position. In our example, eighty pieces are eligible for the chosen check and twenty are in an excluded inventory category. Perhaps they are awaiting a quality decision. That is an assumption about this configuration, not a universal rule that SAP always excludes inspection stock. The report includes both categories. The promise calculation includes only the eighty. We know why the first difference exists.</p>
    <p>Now consider two existing customer commitments. Fifty pieces are needed on Monday and thirty-five on Wednesday. We expect a receipt of twenty pieces on Wednesday and another receipt of twenty-five on Thursday. These quantities are assumptions for a small planning ledger, with reliable receipts included according to our model&#x27;s rules.</p>
    <p>A quick calculation on Monday looks encouraging. Eighty pieces minus the fifty already committed leaves thirty. The new customer only wants twenty-five. Why not confirm all twenty-five today?</p>
    <p>Look at Wednesday. After the Monday commitment, thirty pieces remain. We receive twenty, taking the balance to fifty. The other customer requires thirty-five, leaving fifteen. If we have already offered the new customer twenty-five pieces on Monday, Wednesday&#x27;s balance becomes minus ten. We have fulfilled the new order at the expense of an earlier obligation.</p>
    <p>This is a useful way to think about availability over time. In a deliberately simple planning policy that must preserve all earlier commitments through Thursday, the new quantity consumed on Monday must remain feasible on every later date in that horizon. The lowest residual balance after the requested date is fifteen pieces. We can offer fifteen on Monday under that policy, not thirty. On Thursday the additional receipt increases the balance to forty before considering the new request. Once fifteen has been offered for Monday, there is enough to consider the remaining ten from Thursday, assuming partial fulfilment is allowed.</p>
    <p>This is our explanatory ledger, not SAP&#x27;s ATP calculation algorithm. Real ATP behaviour depends on the product, checking mode, order context, horizon, scheduling rules and other configured controls. Some businesses intentionally allow later commitments to be reassigned according to priority. Others use replenishment lead time or a different definition of eligible future supply. Those policies change the answer. The important lesson in our example is that availability is not a subtraction from today&#x27;s inventory alone. We must ask what the proposed new obligation does to supply and demand over time.</p>
    <h3>Why the requested date is not always the date in the calculation</h3>
    <p>In the conversation with sales, the customer usually asks for a delivery date. The warehouse needs to have the material available earlier if packing and transport require time. For example, if the customer wants to receive a part on Friday, the goods may need to be available for preparation on Wednesday. A receipt scheduled for Thursday may therefore be too late even though it arrives before Friday.</p>
    <p>SAP documentation describes product availability checking in terms of the material, plant, requirement quantity and relevant material availability date, with confirmation quantities and dates as outputs. Detailed scheduling and the resulting sales document behaviour depend on the process and configuration. That is why I would ask for the actual requested and confirmed schedule lines, rather than assume that a date in a warehouse report and the customer&#x27;s delivery date are equivalent.</p>
    <p>A schedule line is the part of a sales order item that describes the quantities and dates associated with fulfilment. One item may have several schedule lines. A customer who needs twenty-five parts may accept fifteen first and ten later, or may require the entire quantity together. The arithmetic can be the same while the business decision changes. Under the complete-delivery requirement in our simplified example, I would not promise fifteen today. I would evaluate the candidate date when all twenty-five can be committed together, then account for delivery scheduling.</p>
    <p>That distinction matters for the architecture of a web shop. An application that stores a single integer called available stock may not have enough information to express a partial confirmation or an alternative date. If the business really needs a reliable promise, its interface should carry the requested quantity and date, the relevant sourcing context, the resulting confirmations and any conditions or limits. If it merely wants to display a rough inventory indicator, a simpler read-only view may be enough. These are different products and should not pretend to offer the same guarantee.</p>
    <h3>Where the check gets its rules</h3>
    <p>In an SAP landscape I would begin with the actual business process. Is this a sales order, a stock transfer, a production requirement or an external fulfilment request? The type of check and the resulting scope may differ. SAP uses the material&#x27;s availability checking group and a checking rule associated with the relevant process to determine which stock, receipt and requirement categories are taken into account. The settings and available categories depend on release and architecture. We should inspect the configured combination for the affected document instead of relying on a remembered default.</p>
    <p>For example, our hundred-piece report may be selected at plant level, but the order may be assessed against stock at a particular location or segment. A second location may contain additional pieces, yet the business might not allow them to fulfil this particular request without a transfer. The stock may even belong to a special inventory context, such as stock associated with another customer order. The key point is that the supply must match the scope of the promise.</p>
    <p>Material master data may contribute the checking group and other process settings. The sales document contains the material, plant, requirement and scheduling details. The availability service evaluates the configured eligible supply and requirements. The confirmation is recorded in the order context. The warehouse and transport processes later execute and report what was actually shipped. That is a chain of responsibilities rather than one field called available stock.</p>
    <p>In advanced ATP, also known as aATP, additional controls can influence confirmations. Product allocation can limit the amount a defined group of demand is allowed to consume according to its allocation rules. Supply protection can preserve supply for specified demand groups against competing demand. These are related but distinct controls. Imagine we still have fifteen pieces available under our planning ledger, but the customer&#x27;s applicable allocation permits only ten. Under a simple sequential interpretation, the candidate drops to ten. A protected supply policy can constrain consumption for a different reason: some quantity must remain available for a protected group. The actual SAP interaction of these checks must be verified in the relevant configuration, not inferred from this simple example.</p>
    <p>Backorder processing can revisit existing confirmations under agreed strategies when supply or demand changes. That may be appropriate when the business wants to prioritise more urgent orders after a disruption. However, it is a business decision to change an existing promise. It is not a harmless technical fix. Before designing an automatic reassignment process, I would ask who can alter a commitment, which customers must be informed, and what evidence establishes that the new distribution follows the approved priority policy.</p>
    <h3>Reconstruct the original decision before changing it</h3>
    <p>If a support ticket arrives saying that ATP is wrong, the most useful evidence is a reproducible comparison. Record the order item, requested quantity and date, confirmed schedule lines, relevant source location, material and checking context. Then obtain the inventory report selection and its timestamp. Reconstruct the supply and demand considered by the check at the relevant time, including the active restrictions and the configuration version where evidence permits.</p>
    <p>Imagine that the order was checked at ten in the morning and a screenshot was taken at four in the afternoon. A receipt could have been posted in between. A previous order could have been cancelled. An allocation period could have changed. Running the check again may produce a larger quantity without telling us what happened at ten. The new result is useful, but it is not proof that the earlier calculation failed. If the original evidence is unavailable, mark that limitation instead of inventing a historical explanation.</p>
    <p>I would also distinguish a simulation from a saved commitment. Suppose two sales channels ask for the same twenty-five pieces at nearly the same time. Both simulations may consult the same available supply. If each then treats the result as an exclusive reservation, the company may promise the same pieces twice. The availability interface must state whether the response is informational, temporarily reserved, or associated with an accepted business operation. When a solution creates or changes a sales document, use the supported authoritative business transaction and verify what was actually confirmed. A local spreadsheet calculation, even an excellent one, cannot reserve production supply.</p>
    <p>An API call can therefore be technically successful and still return an unsatisfactory business result. The response might say fifteen on the first date and ten on a later date. That is not a transport failure. Retrying the request until the service returns twenty-five today is the wrong strategy. We should interpret the result, investigate supply and constraints when necessary, and provide the customer with an appropriate option. Distinguish integration reliability from order fulfilment.</p>
    <h3>What would I build?</h3>
    <p>For an ordinary SAP sales order process I would first use the configured availability and confirmation capabilities already available in the landscape. For an external order portal, I would design its interface around an authoritative confirmation service if the customer expects a promise. It needs clear input context, a result that can express multiple dates and quantities, and a recovery procedure for uncertain order creation. A cached availability number could help a page render quickly, but it should be presented only at the freshness and commitment level it actually supports.</p>
    <p>If the problem is a small internal planning tool, a separate deterministic ledger may help analysts test assumptions before discussing changes with the process owner. The exercise below deliberately implements that type of limited analysis. It cannot replace configured ATP, reserve stock, or predict the exact result of a sales document. It helps make a time-based constraint visible and allows us to compare simple policies against the same data.</p>
    <p>Where would I put AI? A language model can help an analyst turn a captured availability result and relevant evidence into an explanation for a business user. It can propose which sources to inspect next, especially if different teams describe the same problem using different terms. But it should not independently calculate a binding customer promise from a few paragraphs. The authoritative service should return the quantities, dates and results. Explain the discrepancy from the verified evidence and make clear which configuration or historical facts remain unknown.</p>
    <p>The mental model is scope, sequence and commitment. Scope says which supply and demand belong to the decision. Sequence says when those elements become available or consume supply. Commitment says what the system actually agreed to provide and under whose policy. Once we separate those questions, the difference between one hundred pieces in inventory and fifteen pieces available for a particular request becomes understandable. More importantly, we can explain what evidence would justify a different answer.</p>
    </section>

    <section>
    <h2 id="after-listening-date-ledger">After listening: test a commitment against dated obligations</h2>
    <p>Use integer quantities in pieces, with Monday as day zero and Thursday as day three. All earlier obligations in the approved horizon must remain feasible at each daily close. The ledger contains an externally supplied complete-scope assertion and the included category decision for each typed fixture; it cannot independently establish that a real extract has all rows, valid units, correct configuration or an authorised scope. In this local exercise a shortage anywhere in the existing horizon is an exception, not permission to reassign orders. The optional allocation limit is a separate illustrative cap, not a model of SAP PAL or SUP. Shortening the horizon to Monday raises the candidate to 25 but deliberately removes Wednesday's constraint. This is a policy demonstration, <strong>not an SAP ATP implementation or customer confirmation service</strong>. Save as <code>promise.py</code> and run <code>python3 promise.py</code> using Python 3.10 or newer.</p>
    <pre><code class="language-python">from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Element:
    key: str
    material: str
    plant: str
    day: int
    kind: str
    quantity: int
    included: bool = True

def candidate(elements, *, material, plant, request, day, horizon,
              complete, allocation=None):
    # Integer days from Monday; all quantities in pieces.
    if complete is not True:
        return &quot;unresolved&quot;, 0, ()
    if (type(day) is not int or type(horizon) is not int
        or not 0 &lt;= day &lt;= horizon or type(request) is not int or request &lt;= 0
        or (allocation is not None and
            (type(allocation) is not int or allocation &lt; 0))):
        return &quot;invalid request&quot;, 0, ()
    scope = [e for e in elements if (e.material, e.plant) == (material, plant)]
    if (not scope or any(not e.key or type(e.day) is not int or e.day &lt; 0
                        or type(e.quantity) is not int or e.quantity &lt; 0
                        or e.kind not in (&quot;stock&quot;, &quot;receipt&quot;, &quot;requirement&quot;)
                        or (e.kind == &quot;stock&quot; and e.day != 0)
                        or type(e.included) is not bool for e in scope)
        or len({e.key for e in scope}) != len(scope)):
        return &quot;invalid ledger&quot;, 0, ()
    balance = 0
    trace = []
    for t in range(horizon + 1):
        for e in scope:
            if e.included and e.day == t:
                balance += -e.quantity if e.kind == &quot;requirement&quot; else e.quantity
        trace.append(balance)
    if min(trace) &lt; 0:
        return &quot;existing shortage&quot;, 0, tuple(trace)
    cap = request if allocation is None else min(request, allocation)
    # This policy protects all existing obligations through the supplied horizon.
    return &quot;candidate only&quot;, min(cap, min(trace[day:])), tuple(trace)

def run_checks():
    count = 0
    def check(actual, expected):
        nonlocal count
        assert actual == expected, (actual, expected)
        count += 1

    def row(k, day, kind, qty, **kwargs):
        return Element(k, kwargs.get(&quot;material&quot;, &quot;M1&quot;), kwargs.get(&quot;plant&quot;, &quot;A&quot;),
                       day, kind, qty, kwargs.get(&quot;included&quot;, True))

    ledger = [
        row(&quot;eligible&quot;, 0, &quot;stock&quot;, 80),
        row(&quot;inspection&quot;, 0, &quot;stock&quot;, 20, included=False),
        row(&quot;prior1&quot;, 0, &quot;requirement&quot;, 50),
        row(&quot;receipt1&quot;, 2, &quot;receipt&quot;, 20),
        row(&quot;prior2&quot;, 2, &quot;requirement&quot;, 35),
        row(&quot;receipt2&quot;, 3, &quot;receipt&quot;, 25),
    ]
    def ask(rows=ledger, **kwargs):
        args = dict(material=&quot;M1&quot;, plant=&quot;A&quot;, request=25, day=0,
                    horizon=3, complete=True)
        return candidate(rows, **(args | kwargs))

    trace = (30, 30, 15, 40)
    check(sum(e.quantity for e in ledger if e.kind == &quot;stock&quot;), 100)
    check(ask(), (&quot;candidate only&quot;, 15, trace))
    check(ask(list(reversed(ledger))), ask())
    check(ask(day=3), (&quot;candidate only&quot;, 25, trace))
    # Record the hypothetical first 15 in the analysis, then ask for 10 later.
    check(ask(ledger + [row(&quot;new-first&quot;, 0, &quot;requirement&quot;, 15)],
              day=3, request=10), (&quot;candidate only&quot;, 10, (15, 15, 0, 25)))
    check(ask(allocation=10), (&quot;candidate only&quot;, 10, trace))
    check(ask(allocation=0), (&quot;candidate only&quot;, 0, trace))
    check(ask(request=5), (&quot;candidate only&quot;, 5, trace))
    check(ask(ledger + [row(&quot;elsewhere&quot;, 0, &quot;stock&quot;, 100, plant=&quot;B&quot;)]), ask())
    check(ask(ledger + [row(&quot;other-product&quot;, 0, &quot;stock&quot;, 100, material=&quot;M2&quot;)]), ask())
    check(ask(ledger + [row(&quot;future&quot;, 4, &quot;receipt&quot;, 100)]), ask())
    check(ask([replace(e, day=3) if e.key==&quot;receipt1&quot; else e for e in ledger]),
          (&quot;existing shortage&quot;, 0, (30, 30, -5, 40)))
    check(ask([replace(e, included=False) if e.key==&quot;receipt1&quot; else e
               for e in ledger]), (&quot;existing shortage&quot;, 0, (30, 30, -5, 20)))
    check(ask([replace(e, included=True) if e.key==&quot;inspection&quot; else e
               for e in ledger]), (&quot;candidate only&quot;, 25, (50, 50, 35, 60)))
    check(ask(complete=False), (&quot;unresolved&quot;, 0, ()))
    check(ask(complete=&quot;yes&quot;), (&quot;unresolved&quot;, 0, ()))
    check(ask(horizon=0), (&quot;candidate only&quot;, 25, (30,)))
    check(ask(day=4), (&quot;invalid request&quot;, 0, ()))
    check(ask(request=True), (&quot;invalid request&quot;, 0, ()))
    check(ask(allocation=-1), (&quot;invalid request&quot;, 0, ()))
    check(ask([]), (&quot;invalid ledger&quot;, 0, ()))
    check(ask(ledger + [ledger[0]]), (&quot;invalid ledger&quot;, 0, ()))
    check(ask(ledger + [row(&quot;bad&quot;, 1, &quot;receipt&quot;, -1)]), (&quot;invalid ledger&quot;, 0, ()))
    check(ask(ledger + [row(&quot;bad&quot;, 1, &quot;unknown&quot;, 10)]), (&quot;invalid ledger&quot;, 0, ()))
    check(ask(ledger + [row(&quot;bad&quot;, 1, &quot;stock&quot;, 10)]), (&quot;invalid ledger&quot;, 0, ()))
    check(ask([replace(e, quantity=True) if e.key==&quot;eligible&quot; else e for e in ledger]),
          (&quot;invalid ledger&quot;, 0, ()))
    print(f&quot;{count} checks passed&quot;)

if __name__ == &quot;__main__&quot;:
    run_checks()
</code></pre>
    <p>Expected: <code>26 checks passed</code>. The balance before adding the request is 30, 30, 15 and 40. The greatest Monday candidate preserving the supplied commitments is 15. A hypothetical first 15 on Monday leaves a zero balance on Wednesday and 25 on Thursday; the remaining 10 is feasible on Thursday. Delaying the first receipt creates an existing shortage. Unknown completeness, invalid records and duplicates cannot become a commitment. Ten deliberately broken variants were rejected in local tests. No SAP system, live availability API, inventory reservation, concurrent order processing, real demand or shipment was tested.</p>
    <p>Ask the sales owner whether split deliveries are allowed. Compare the Monday candidate with a single complete proposal on Thursday; then add the relevant scheduling constraints. What does a successful simulation tell you, and what evidence would prove the actual sales document confirmed the same result?</p>
    <h3>Sources for the walkthrough</h3>
    <ul>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/86990a56d448792de10000000a44538d.html">SAP: Product Availability Check</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/7ddf05566d667c65e10000000a44147b.html">SAP: Delivery Options</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/7b70a95723d06b10e10000000a441470.html">SAP: Product Allocation configuration</a></li>
    </ul>
    <h3>Update log</h3>
    <p>25 December 2026: added a spoken walkthrough on dated supply and demand, schedule-line context, configuration and commitment boundaries, plus a local planning-ledger exercise with contrasting failure cases. Checked SAP documentation for the availability check, scope, delivery options, product allocation and supply protection. Retained the original review record.</p>
    </section>

    <h2>Before changing the promise</h2>
    <p>Do not diagnose ATP from stock quantity alone. Diagnose the promise result from its time, location, document, supply, demand, and prioritization context. Changing the scope may improve one confirmation while weakening other commitments, so configuration changes require process ownership and regression evidence.</p>

    <h2>Boundaries and non-goals</h2>
    <p>This page explains the diagnostic distinction; it is not a configuration recipe. Release level, classic versus advanced ATP, fulfilment sourcing, external order management, industry functions, and custom enhancements can change the applicable monitor and calculation. Confirm the active architecture before using transaction-level advice.</p>
    <p>For the deeper design view — PAC, Product Allocation, Supply Protection, BOP, ABC, Supply Creation-Based Confirmation, configuration layers, APIs and operational evidence — continue to the <a href="/labs/enterprise-context/atp/">ATP / aATP Enterprise Context Lab</a>.</p>

    <h2>Official references</h2>
    <ul>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/d0960a564b52fb37e10000000a44147b.html">SAP: scope of availability check</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/10e9ab50bc27406296b0b78eff3f9fba.html">SAP: checking rules for the product availability check</a></li>
      <li><a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/e541e617043545a0bb60e5067d037046.html">SAP: supply protection integration with product availability check</a></li>
    </ul>
  </div>

  <aside class="atlas-meta-panel atlas-record">
    <details class="atlas-record-info"><summary>Sources and article details</summary>
    <dl>
      <div><dt>Process</dt><dd>Order to cash</dd></div>
      <div><dt>SAP area</dt><dd>Availability check / ATP</dd></div>
      <div><dt>Reviewed</dt><dd>06 May 2026</dd></div>
    </dl>
    <p><strong>Sources.</strong> <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/d0960a564b52fb37e10000000a44147b.html">SAP scope of availability check</a>, <a href="https://help.sap.com/docs/SAP_S4HANA_CLOUD/32da8359c8ee4e8b8e8c5e15cacba5aa/10e9ab50bc27406296b0b78eff3f9fba.html">SAP ATP checking rules</a>, and <a href="https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/e541e617043545a0bb60e5067d037046.html">SAP supply protection integration</a>.</p>
    <p><strong>Date checked.</strong> 2026-08-11</p>
    <p><strong>Confidence.</strong> high for the checking-group/rule/scope relationship; medium for the result of any customer-specific ATP design.</p>
    <p><strong>Related reading.</strong> <a href="/atlas/concepts/sap-stock-exists-not-promisable/">sap stock exists not promisable</a></p>
    <p><strong>Practical implication.</strong> Compare the ATP result with its included supply, demand, date, location, and prioritization rules—not with a standalone stock total.</p>
    </details>
  </aside>

  <section class="atlas-related">
    <h2>Related Atlas Pages</h2>
    <ul>
      <li><a href="/labs/enterprise-context/atp/">ATP / aATP Enterprise Context Lab</a></li>
      <li><a href="/atlas/concepts/order-to-cash/">Order to Cash</a></li>
      <li><a href="/atlas/concepts/sap-stock-exists-not-promisable/">SAP Stock Exists but Is Not Promisable</a></li>
      <li><a href="/atlas/maps/order-to-cash-map/">Order to Cash Map</a></li>
      <li><a href="/atlas/diagnostics/sap-sales-order-block-diagnosis/">SAP Sales Order Block Diagnosis</a></li>
    </ul>
  </section>

  {% include atlas/author-block.html %}
  {% include atlas/disclaimer.html %}
</article>
