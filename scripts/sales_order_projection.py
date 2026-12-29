"""Evidence boundary for the one reviewed Sales Order reading segment."""
import re


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_case(case):
    # This graph stores English statements. Fail closed on a changed example,
    # including an extra fact which might qualify the original outcome.
    require(case["id"] == "SCN-SD-ORDER-100" and case["evidence_type"] == "synthetic_example",
            "Expected the synthetic order")
    facts = case["facts"]

    def one(pattern):
        matches = [m.groups() for line in facts if (m := re.fullmatch(pattern, line))]
        require(len(matches) == 1, "Review the case fact matching " + pattern)
        return matches[0]

    require(len(facts) == 5, "Review changed case facts")
    one(r"Ship-to customer has a different transportation zone from the sold-to customer\.")
    plant, = one(r"Customer-material information contains (Plant [A-Z])\.")
    default, = one(r"Material master contains (Plant [A-Z]) as a more general sales default\.")
    point, = one(r"The shipping point is valid for (Plant [A-Z]) and the material loading group\.")
    qty, location = one(r"Available-to-promise can confirm (\d+) units for the material availability date at (Plant [A-Z])\.")
    order = re.search(r"orders (\d+) units .*?only (\d+) units are confirmed", case["description"])
    require(order and order[2] == qty and 0 < int(qty) < int(order[1])
            and location == plant == point and plant != default, "Inconsistent order evidence")
    return dict(id=case["id"], plant=plant, default=default, confirmed=int(qty), requested=int(order[1]))


def project(graph, registry):
    require(graph["id"] == "GRAPH-SD-SALES-ORDER-DECISIONS", "Wrong graph")
    # Take the reverse closure of the two outputs. Preserve predicates and source
    # order. A changed branch must be reviewed before reusing the narration.
    edges = graph["causal_edges"]
    nodes = {"ATTR-SD-CONFIRMED-DATE", "ATTR-SD-CONFIRMED-QUANTITY"}
    while more := {e["from"] for e in edges if e["to"] in nodes} - nodes:
        nodes.update(more)
    selected = [e for e in edges if e["to"] in nodes]
    roles = ("PARTNER", "PLANT", "SHIPPING-POINT", "ROUTE", "SCHEDULING", "AVAILABILITY")
    steps = {"DET-SD-" + role: None for role in roles}
    for d in graph["determinations"]:
        if d["id"] in steps:
            require(steps[d["id"]] is None, "Duplicate determination")
            steps[d["id"]] = d
    require(all(steps.values()), "Missing determination")
    partner, plant, shipping, route, scheduling, atp = steps
    location, point, transit = (steps[k]["output"][0] for k in (plant, shipping, route))
    date = "material availability date"
    require(date in steps[scheduling]["output"] and point in steps[scheduling]["inputs"]
            and set(steps[atp]["output"]) == {"ATTR-SD-CONFIRMED-DATE", "ATTR-SD-CONFIRMED-QUANTITY"},
            "Check scheduling and confirmation inputs")
    required = {
        (partner, "provides_context_to", plant), (partner, "provides_context_to", route),
        (plant, "writes", location), (location, "read_by", shipping), (location, "constrains", atp),
        (shipping, "writes", point), (point, "provides_context_to", route),
        (route, "writes", transit), (transit, "influences", scheduling),
        (scheduling, "produces", date), (date, "read_by", atp),
        *((atp, "writes", key) for key in steps[atp]["output"]),
    }
    require(len(selected) == len(required) and
            {(e["from"], e["predicate"], e["to"]) for e in selected} == required,
            "Review changed dependencies")
    priority = steps[plant]["priority"]
    require(steps[plant]["mechanism"] == "prioritized_default_with_override"
            and "manual or integration-provided item value" in steps[plant]["inputs"]
            and priority == ["customer-material information record", "ship-to customer master", "material master"],
            "Review plant priority and explicit input")
    require(location in steps[shipping]["inputs"] and transit in steps[scheduling]["inputs"]
            and {location, date} <= set(steps[atp]["inputs"]), "Check the branch inputs")
    refs = {}
    for key, step in steps.items():
        require(step["source_refs"] and set(step["source_refs"]) <= set(graph["source_refs"]),
                f"No graph evidence for {key}")
        for ref in step["source_refs"]:
            r = registry.get(ref, {})
            require(r.get("status") == "source_verified" and r.get("verified_at")
                    and r.get("release_scope") == "SAP S/4HANA 2025 FPS01"
                    and r["url"].startswith("https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/"),
                    f"Review evidence for {ref}")
            refs[ref] = {k: r[k] for k in ("id", "title", "url", "release_scope", "verified_at")}
    return dict(graph=graph["id"], status=graph["status"], case=read_case(graph["synthetic_case"]),
                priority=priority, edges=selected, bindings={k: v["source_refs"] for k, v in steps.items()},
                sources=refs)
