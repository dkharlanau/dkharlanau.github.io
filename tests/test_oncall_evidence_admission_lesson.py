"""Run the exact read-only teaching fixture, with independently varied evidence."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
import re

ARTICLE = Path(__file__).resolve().parents[1] / "labs/ai-ready/video-lessons/ai-oncall-sap-ams.md"


def exercise():
    text = ARTICLE.read_text()
    match = re.search(r'(?ms)^~~~python\n(def admit\(record, scope, now, max_age\):.*?^print\("17 evidence-admission checks passed"\))\n~~~', text)
    assert match, "exact published evidence admission fixture missing"
    ns, out = {}, StringIO()
    with redirect_stdout(out):
        exec(compile(match.group(1), str(ARTICLE), "exec"), ns)
    assert out.getvalue().strip() == "17 evidence-admission checks passed"
    return ns


def test_independent_requirements_must_all_hold():
    n = exercise()
    count = 0
    for good_system, good_id, good_field, good_read, good_time, good_ref, good_value in product((False, True), repeat=7):
        record = dict(n["order"], system="receiving" if good_system else "wrong",
                      object="order-42" if good_id else "order-43",
                      field="address" if good_field else "other-address",
                      status="current" if good_read else "denied",
                      observed_minute=95 if good_time else 94,
                      reference="observation-17" if good_ref else "",
                      value="Oak Street" if good_value else None)
        valid = all((good_system, good_id, good_field, good_read, good_time, good_ref, good_value))
        assert (n["admit"](record, n["SCOPE"], n["NOW"], n["MAX_AGE"]) == "eligible for comparison") == valid
        count += 1
    assert count == 128


def test_multiple_time_and_value_boundaries():
    n = exercise()
    for capture in (None, True, 94, 95, 96, 100, 101, "98"):
        record = dict(n["order"], observed_minute=capture)
        valid = type(capture) is int and 95 <= capture <= 100
        assert (n["admit"](record, n["SCOPE"], 100, 5) == "eligible for comparison") == valid
    for val in ("", " ", None, 42, [], "Oak Street", "Maple Street"):
        record = dict(n["order"], value=val)
        valid = isinstance(val, str) and bool(val.strip())
        assert (n["admit"](record, n["SCOPE"], 100, 5) == "eligible for comparison") == valid


def test_same_address_does_not_make_another_order_or_denied_read_evidence():
    n = exercise()
    test = lambda record: n["admit"](record, n["SCOPE"], 100, 5)
    assert test(dict(n["order"], object="order-43")) == "wrong scope"
    assert test(dict(n["order"], status="denied")) == "read not current"
    assert test(n["order"]) == "eligible for comparison"
