---
layout: solution-study
breadcrumb_label: Offline price file checker
study_sections:
  - id: try-it
    label: Try it locally
  - id: architecture
    label: Systems and ownership
  - id: handoff
    label: File to SAP
    exercise: true
  - id: version
    label: Rules and recovery
  - id: study-title
    label: Practice questions
title: "Check a sales price file on a PC before it reaches SAP"
description: "Try a local CSV checker for overlapping price dates. See where a desktop tool should hand control to SAP S/4HANA and the pricing team."
permalink: /labs/solution-architecture-bytes/price-file-check/
author: Dzmitryi Kharlanau
content_model: architecture
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_modified_at: '2026-12-29'
last_reviewed: '2026-12-16'
review_method: Agent review of the public evidence and product scope. The scenario and size are illustrative. No client delivery or tenant test is claimed.
search_intent: "Check a sales price file on a PC before it reaches SAP architecture, alternatives, risks and pilot size"
career_impact: mapped
career_skills:
  - sales-pricing
  - delivery-testing
tags: [enterprise-architecture, sap-s4hana, solution-design, integration]
hide_global_cta: true
structured_data:
  type: TechArticle
market_signal:
  date: "2026-08-25"
  organisation: "Department for Education"
  kind: "Desktop release guide"
  finding: "The department publishes an offline tool for checking learner data against versioned rules before submission."
  question: "Could a pricing team run the same kind of check before importing a new price list?"
source_links:
  - title: "Department for Education · Offline FIS release guide"
    url: https://www.gov.uk/government/publications/check-how-accurate-your-ilr-data-is-with-fis/fis-release-guide-2025-to-2026
  - title: "SAP Help · Manage Prices – Sales, F4111"
    url: https://help.sap.com/docs/r/a376cd9ea00d476b96f18dea1247e6a5/latest/en-US/b2a4b6024aa54e30af5a523ff62f43bc.html
  - title: "MDN · Using files from web applications"
    url: https://developer.mozilla.org/en-US/docs/Web/API/File_API/Using_files_from_web_applications
related:
  - /labs/solution-architecture-bytes/desktop-dispatch/
  - /labs/solution-architecture-bytes/b2b-order-portal/
# ai-discovery-managed:start
primary_topic: "sap-architecture-decisions"
ai_sidecar: "/ai/pages/labs--solution-architecture-bytes--price-file-check.json"
entity_mentions:
  - "sap-s4hana"
  - "sap-integration"
semantic_links:
  - type: "parent_context"
    title: "Solution Architecture Bytes — enterprise solution studies"
    url: "/labs/solution-architecture-bytes/"
  - type: "related_topic"
    title: "An attended Windows robot for a carrier portal without an API"
    url: "/labs/solution-architecture-bytes/desktop-dispatch/"
  - type: "related_topic"
    title: "B2B order portal connected to SAP S/4HANA"
    url: "/labs/solution-architecture-bytes/b2b-order-portal/"
# ai-discovery-managed:end
---
# Check a sales price file on a PC before it reaches SAP

{% include labs/solution-byline.html %}

The cheapest reliable validation is often the one that happens before a change reaches the business system. But local validation and final business acceptance are different responsibilities. A tool that checks a price file should explain which rules it has verified and which questions only SAP and the pricing owner can answer.
{: .journal-lead}

Imagine a pricing analyst prepares a file to change the price of a product from July. The old price ends on the thirtieth of June, and the new price also starts on the thirtieth of June. Both dates are inclusive according to this company's proposed rule. For one day, two records claim to represent the applicable price.

The mistake is easy to see when there are two lines on a page. It becomes harder in a spreadsheet with thousands of products, customers and date ranges. Sending the entire file to SAP and waiting for an error is one way to discover the problem. I would prefer to catch simple, well-defined mistakes on the analyst's own computer.

The [UK Department for Education's offline checking tool]({{ page.source_links[0].url }}) provides a useful analogy. Validate a file using a known version of the rules before it is submitted to its destination. The industry is different, but the architecture question is the same: what can the receiving system verify, and what can we help the person verify earlier?

## Understand the business key before validating the dates
{: #try-it}

[Open the offline checker](/assets/downloads/price-file-check.html), or <a href="/assets/downloads/price-file-check.html" download="price-file-check.html">save the single HTML file</a> and open it in a desktop browser. No installation or SAP account is required. We will use a simplified teaching format with customer, product, currency, starting date, ending date and price.

For this exercise, we assume one sales organisation, one condition type and one unit of measure. The combination of customer, product and currency identifies a group of records. In an actual SAP pricing solution the relevant condition type, condition table and access determine which business attributes make up the condition key. Other commercial dimensions may be needed. The key in our demonstration is deliberately smaller than the key in a real pricing interface.

Consider customer C01 and product P17. The current price in euros covers the first to the thirtieth of June. A second euro price for the same customer and product begins on the thirtieth of June and extends into July. Those two intervals share one date. If the next row belongs to customer C02, the same product and date range do not necessarily conflict. We are comparing two independent customer agreements. This is why grouping by the correct business key comes before validating any dates.

Dates bring their own engineering decisions. Can a record start and end on the same day? Does the end date count as part of the active period? What is the representation of an open-ended agreement? For the example, we use valid calendar dates in year-month-day format and include both start and end. Two intervals overlap whenever the start of one is not later than the end of the other, and its end is not earlier than the other start. If one ends on the thirtieth and the other starts on the first of July, they do not overlap.

In the checker, identifiers and dates are validated, and positive prices with up to two decimal places are accepted. These rules define a teaching CSV, not a full currency implementation or a general SAP pricing template. The tool does not tell the employee which price should win. Even a duplicated record with the same amount violates the proposed requirement for one active price per key. A pricing owner must decide what the two lines are supposed to mean.

## Give the desktop tool a bounded responsibility
{: #architecture}

The offline solution is a single HTML document with JavaScript that runs within the browser. The [browser File API]({{ page.source_links[2].url }}) lets a user select a local file for processing by the page. The checker reads the selected text, checks its format, groups records and looks for conflicts. The current tool has no network requests or browser storage and does not modify the input file or SAP.

{% include labs/solution-architecture.html %}

The overlap algorithm is worth understanding. First check the file shape, keys, dates and price format, reporting errors against the source lines. Rows without a valid key or calendar interval cannot take part in the comparison. A price-format error is also reported, even if its dates can still be compared. For each usable key, sort its periods by starting date. Walk through the sorted list and retain the earlier record with the furthest ending date so far. If the next record begins on or before that ending date, the two records overlap. Keep the furthest ending date for the next comparison. Checking only the immediately preceding row can miss a long interval that contains several shorter ones.

The checker accepts up to five thousand data rows or one MiB of input and flags a conflicting earlier period for each later row where it detects an overlap. It is not a complete list of every possible conflicting pair. For a person correcting a file, an identified pair of source lines is useful. For a downstream remediation report, I would first ask what the pricing team needs to review together.

Take three proposed price agreements in June for the same customer, product and currency. The first is valid from the first to the tenth. The second covers the eighth to the fifteenth. The third starts on the fourteenth and ends on the twentieth. The first and second overlap for three days. The second and third overlap for two days. The first and third never share a day.

If three different people receive these reports, the person changing the middle interval could invalidate both other decisions. I would prefer to give one reviewer all three records. They form a connected group of conflicts, even though not every two records conflict directly. The fourth agreement begins on the twenty-second. It belongs to the same customer but doesn't share any date with the first group. Another agreement with exactly the same dates for a different customer is also outside the group.

This is a small but important difference in the design of validation reports. We need to distinguish a pair of conflicting rows from a connected group of records that should be reviewed together. We also need to distinguish that group from the actual days with multiple active prices. In our example, there are only five such days, not twenty. I would not use the group as a reason to reject sales for the entire month or assume that all members require correction.

A simple algorithm can find these groups. Sort the intervals for each business key by their start date, and keep the furthest day covered so far. As long as the next interval starts on or before that day, add it to the same group. When the next interval starts later, close the group and start another. Keep single records out of the conflict list. The expensive alternative is to compare every pair and retain all those relationships. We may need those pairs for a detailed analysis, but not just to allocate the review work. With five thousand rows under one key there can be nearly twelve and a half million pairs to examine. Sorting and walking the intervals is sufficient for this narrower question.

The group has a purpose: avoid sending related corrections to people who will make incompatible decisions. It is not a recommendation to shorten any of the periods. That decision must still come from the commercial agreement and from checking the actual receiving system.

The operational advantages are clear. There is no need to upload customer-specific spreadsheets to a new web service. An analyst can repeat the same checks with a downloaded copy even when SAP is not available. A straightforward rule also does not require an LLM. An AI assistant could help explain an exception or navigate approved documentation, but it should not calculate the definitive validity intervals or rewrite the agreed price based on a guess.

Local processing does not eliminate every data risk. A browser may be on a managed or unmanaged laptop; files and exported reports can remain on disk or appear in backups. The company needs to approve distribution, access and retention. I would demonstrate the checker with sample records and distribute only a reviewed version, rather than telling employees to open an arbitrary HTML file they receive from somewhere.

## Now hand the corrected file to the SAP specialist
{: #handoff}

Return to the original June example. After we identify the shared date, the pricing analyst checks the approved commercial agreement. The intended new price is valid from the first of July. The analyst corrects the source row and reruns the local checker. In the provided sample, change the second start date to 2027-07-01 and run it again. The file now contains no overlapping dates under our narrow rule.

<figure class="atlas-process-map" aria-labelledby="case-flow">
  <figcaption id="case-flow">Two rows for one customer can cover the same day</figcaption>
  <ol class="atlas-process-map__steps">
    <li><strong>Sales analyst</strong><span>C01 · P17 · EUR</span><small>The current row covers 1–30 June. A second row starts on 30 June.</small></li>
    <li><strong>Local check</strong><span>One shared day</span><small>Group by the full pilot key and report both source records. Keep the original file unchanged.</small></li>
    <li><strong>Price owner</strong><span>1 July or 30 June?</span><small>Check the signed agreement. Amend the start or end date in the source, then rerun the check.</small></li>
    <li><strong>SAP specialist</strong><span>Verify in SAP</span><small>Check the released template and existing records. Simulate an order before and after the change.</small></li>
  </ol>
</figure>

{% include labs/solution-choice.html %}

We are not ready to import just because that result is green. Suppose SAP already holds another valid record for the same pricing condition, ending on the fifteenth of July. The local checker sees only the selected file, not that existing record. The import may create or modify condition records and their validity periods according to the receiving functionality and system configuration.

[SAP's Manage Prices – Sales documentation]({{ page.source_links[1].url }}) describes the maintenance of sales pricing condition records and spreadsheet import. SAP documentation also explains how [the condition table holds validity and key information](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/b48dc95360267214e10000000a174cb4.html?locale=en-US). The actual overlap behaviour can depend on the released application, condition key and operation. Some supported workflows can adapt existing validity periods when a new condition is created. Therefore the local rule rejecting overlaps represents our chosen pre-submission policy, not proof that all overlaps in SAP are invalid or will be rejected by SAP.

I would verify the supported target template, actual condition type and table, intended create or change operation, existing records and required approvals in the target landscape. Test order pricing on the day before the boundary, the boundary day and the day after. Include a quantity break if the condition has scales, and another customer if the change must remain isolated. What we want to demonstrate is the resulting business price in a representative sales document, not just a successful upload.

If the upload response is lost, the specialist should check the supported import result and existing target records before retrying. A local check cannot decide whether a previous submission succeeded. In a more automated solution, the import process needs a traceable file version, record identity and an authorised recovery procedure.

## Make each release of the checker identifiable
{: #version}

I would keep the checker and its small regression cases together in source control, with a visible rule-set version in each exported report. One change might introduce a new validation rule, such as restricting the accepted date range. Another may fix a bug in grouping or handling malformed input. The person reviewing a report should be able to see which tool version produced it, and the team should be able to reproduce the same result from controlled test data.

For a pilot, prepare a clean file, a one-day overlap, a nested interval, a reversed date, a duplicate and an independent customer. Verify that a corrected file passes and the invalid examples are reported. Then deliberately use a scenario that passes the local rules while conflicting with an existing target record in a test environment. The boundary between the two checks should be obvious to the pricing analyst.

If the business requires a guaranteed current view of SAP pricing conditions before submission, a managed service with a supported SAP read may be a better option. Such a service adds authentication, connectivity, data protection and an operational owner. A local checker is a better first choice when file-internal errors are common, confidentiality matters and the checks can be described precisely without live data.

My mental model is check the file, check the system, check the business result. The file proves that a proposed change satisfies a limited set of local rules. SAP confirms the actual condition records and permitted operations. The pricing test confirms the expected outcome for a customer. Keeping those three responsibilities distinct gives an architect a much more useful definition of a successful pricing change.

**After listening: Run the actual local checker.** [Open the offline checker](/assets/downloads/price-file-check.html). Change the second start date to 2027-07-01 and rerun. Try a nested interval and a separate customer. Twelve assertions passed against the existing JavaScript validator function, without exercising the browser UI or SAP. A local pass is not permission to import.

### Review connected validity groups

Compare the same closed intervals in this timeline. A and C are not directly in conflict, but both depend on the resolution of B. D is independent. E uses customer C02 rather than C01. Each labelled range includes both endpoints.

<figure>
<img src="/assets/img/articles/price-validity-review-groups.svg" alt="June timeline: C01 A days 1–10, B 8–15, C 14–20 form one connected review group; D 22–24 is separate, and E for C02 days 1–20 uses a different key. A and C never overlap directly." width="600" height="430" loading="lazy" decoding="async">
<figcaption>One connected review group is not a claim that all its rows overlap each other. The conflicting days are 8–10 and 14–15. The fourth and fifth rows are outside that group.</figcaption>
</figure>

The following Python 3 example is a separate report prototype, not a change to the downloadable browser checker or an SAP importer. It assumes the same simplified customer, product and currency key, previously parsed calendar dates, one unit and one condition type. The input row number identifies the original line in one file. Use a file identity as well if combining files. A connected conflict group contains at least two rows; the implementation deliberately does not list every intersecting pair or select the winning price. It takes a list of parsed periods, not arbitrary CSV text. See [Python's date type](https://docs.python.org/3.12/library/datetime.html#date-objects) for the calendar representation.

Save as `price_groups.py` and run `python3 price_groups.py`.

~~~python
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from itertools import product


@dataclass(frozen=True)
class Period:
    line: int
    key: tuple[str, str, str]
    start: date
    end: date


def conflict_groups(periods):
    # Input is already parsed from the teaching file.
    # Reject malformed intervals or ambiguous source identity.
    if (any(type(p.line) is not int or p.line < 2
            or type(p.start) is not date or type(p.end) is not date
            or p.start > p.end or len(p.key) != 3
            or any(not isinstance(k, str) or not k for k in p.key)
            for p in periods)
            or len({p.line for p in periods}) != len(periods)):
        raise ValueError("Invalid interval or repeated source line")
    by_key = defaultdict(list)
    for p in periods:
        by_key[p.key].append(p)

    groups = []
    for items in by_key.values():
        current, furthest = [], None
        for p in sorted(items, key=lambda p: (p.start, p.line)):
            if current and p.start > furthest:
                if len(current) > 1:
                    groups.append(tuple(sorted(current)))
                current, furthest = [], None
            current.append(p.line)
            furthest = p.end if furthest is None else max(furthest, p.end)
        if len(current) > 1:
            groups.append(tuple(sorted(current)))
    return sorted(groups)


def period(line, start, end, key=("C01", "P17", "EUR")):
    return Period(line, key, date(2027, 6, start), date(2027, 6, end))


def pairwise_oracle(periods):
    # Independent, deliberately simple graph for small valid fixtures.
    edges = {p.line: set() for p in periods}
    for a in periods:
        for b in periods:
            if (a.line != b.line and a.key == b.key
                    and a.start <= b.end and b.start <= a.end):
                edges[a.line].add(b.line)
    groups, seen = [], set()
    for line in edges:
        if line in seen:
            continue
        pending, component = [line], set()
        while pending:
            item = pending.pop()
            if item not in component:
                component.add(item)
                pending.extend(edges[item] - component)
        seen.update(component)
        if len(component) > 1:
            groups.append(tuple(sorted(component)))
    return sorted(groups)


a, b, c, d = (period(2, 1, 10), period(3, 8, 15),
              period(4, 14, 20), period(5, 22, 24))
other = period(6, 1, 20, ("C02", "P17", "EUR"))
cases = [
    ([], []),
    ([a], []),
    ([a, b, c, d, other], [(2, 3, 4)]),
    ([other, d, c, b, a], [(2, 3, 4)]),
    ([a, c], []),
    ([a, period(3, 10, 10)], [(2, 3)]),
    ([a, period(3, 11, 20)], []),
    ([a, period(3, 2, 3), period(4, 4, 9)], [(2, 3, 4)]),
    ([a, period(3, 1, 10)], [(2, 3)]),
    ([a, period(3, 2, 4), period(4, 15, 16),
      period(5, 16, 20)], [(2, 3), (4, 5)]),
    ([a, period(3, 1, 10, ("C01", "P17", "USD"))], []),
    ([a, period(3, 1, 10, ("C01", "P18", "EUR"))], []),
    ([a, other], []),
]
for rows, expected in cases:
    assert conflict_groups(rows) == expected
    assert pairwise_oracle(rows) == expected

invalid = [[a, a], [period(2, 10, 1)], [period(1, 1, 2)],
           [period(2, 1, 2, ("", "P17", "EUR"))]]
for rows in invalid:
    try:
        conflict_groups(rows)
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid input was accepted")

# All triples of closed intervals over four days, including
# identical ranges on different lines and rows in arbitrary order.
intervals = [(start, end) for start in range(1, 5)
             for end in range(start, 5)]
count = 0
for ranges in product(intervals, repeat=3):
    rows = [period(i + 2, start, end)
            for i, (start, end) in enumerate(ranges)]
    assert conflict_groups(rows) == pairwise_oracle(rows)
    count += 1
print(f"{len(cases)} cases, {len(invalid)} invalid inputs, "
      f"{count} generated triples passed.")
~~~

**Expected result:** 13 named valid cases, four invalid-input cases and 1,000 generated triples agree with the expected groups or independent pairwise graph. The sample yields lines 2, 3 and 4 as one review group. Removing B leaves no direct conflict between A and C. Sorting costs roughly n log n comparisons; a sweep needs only one pass after sorting. A complete pair list can be quadratic in its output size. Neither approach identifies which agreement is correct or proves SAP's behavior. Verify the effective SAP key, existing records, operation and approval in the particular release; [SAP Help's Manage Prices – Sales FAQ](https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/62e5462fde6a4cbba7ad1b519458a485.html?version=2023.latest) discusses overlap handling and creation sequence in an import. This prototype never reads or modifies SAP.

## Update log

- **29 December 2026:** Explained connected validity conflicts versus pairwise overlaps and added a timeline and independently checked local report prototype.

- **24 December 2026:** Expanded the narrated price-file validation design around the complete business key, inclusive dates, local versus SAP acceptance, and versioned checks.
