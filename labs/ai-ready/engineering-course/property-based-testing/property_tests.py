"""Optional dependency: run explicitly with python -m pytest property_tests.py -q."""
from hypothesis import given, settings, strategies as st
from hypothesis.stateful import RuleBasedStateMachine, invariant, rule
import pytest

from property_lab import ReviewQueue, normalize_customer_id, propose_patch

VALID_ID = st.from_regex(r"[0-9]{10}", fullmatch=True)
FIELDS = st.sampled_from(["name", "country", "group"])
VALUES = st.text(max_size=12)
MAPS = st.dictionaries(FIELDS, VALUES, max_size=3)
ALLOWED = st.sets(FIELDS, max_size=3)
OPS = st.sampled_from(["A", "B", "C"])
PAYLOADS = st.sampled_from(["P1", "P2", ""])


@given(VALID_ID)
@settings(max_examples=100)
def test_preserve_identity(value):
    assert normalize_customer_id(value) == value


@given(st.one_of(st.text(max_size=12), st.integers(), st.none()))
@settings(max_examples=100)
def test_id_contract(value):
    valid = (isinstance(value, str) and len(value) == 10
             and all(char in "0123456789" for char in value))
    if valid:
        assert normalize_customer_id(value) == value
    else:
        with pytest.raises(ValueError):
            normalize_customer_id(value)


@given(MAPS, MAPS, ALLOWED)
@settings(max_examples=100)
def test_patch_is_sound_and_complete(current, proposed, allowed):
    before = (dict(current), dict(proposed), set(allowed))
    patch = propose_patch(current, proposed, allowed)
    for field, value in patch.items():
        assert field in allowed and field in current and field in proposed
        assert value == proposed[field] and value != current[field]
    for field in current.keys() & proposed.keys() & allowed:
        if current[field] != proposed[field]:
            assert field in patch and patch[field] == proposed[field]
    assert (current, proposed, allowed) == before


@given(MAPS, MAPS, ALLOWED)
@settings(max_examples=100)
def test_patch_is_idempotent(current, proposed, allowed):
    updated = current | propose_patch(current, proposed, allowed)
    assert propose_patch(updated, proposed, allowed) == {}


class ReviewQueueMachine(RuleBasedStateMachine):
    def __init__(self):
        super().__init__()
        self.queue = ReviewQueue()
        self.expected = {}

    @rule(op_id=OPS, payload=PAYLOADS, allowed=st.booleans())
    def submit(self, op_id, payload, allowed):
        prior = self.expected.copy()
        result = self.queue.apply(op_id, payload, allowed)
        if not allowed:
            assert result == "DENIED"
            assert self.queue.snapshot() == prior
        elif op_id not in prior:
            assert result == "CREATED"
            self.expected[op_id] = payload
        elif prior[op_id] == payload:
            assert result == "REPLAY"
        else:
            assert result == "CONFLICT"

    @invariant()
    def receipts_match_reference(self):
        assert self.queue.snapshot() == self.expected


TestReviewQueue = ReviewQueueMachine.TestCase
TestReviewQueue.settings = settings(max_examples=50, stateful_step_count=20)
