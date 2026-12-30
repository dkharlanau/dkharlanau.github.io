"""Exact published byte-record exercise, checked independently of any board."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
import pytest

ARTICLE = Path(__file__).resolve().parents[1] / 'labs/from-electronics-to-product/build-for-the-day-it-fails.md'


def exercise():
    text = ARTICLE.read_text()
    match = re.search(r'(?ms)^~~~python\n(from struct import Struct.*?^print\(f"\{len\(cases\)\} record-admission checks passed"\))\n~~~', text)
    assert match, 'exact published exercise missing'
    ns = {}
    out = StringIO()
    with redirect_stdout(out):
        exec(compile(match.group(1), str(ARTICLE), 'exec'), ns)
    assert out.getvalue().strip() == '15 record-admission checks passed'
    return ns


def test_every_single_bit_change_is_rejected():
    ns = exercise()
    raw, admit = ns['pending'], ns['admit']
    assert len(raw) == 30
    for i in range(len(raw)):
        for bit in range(8):
            changed = bytearray(raw)
            changed[i] ^= 1 << bit
            assert admit(bytes(changed), 41, 3, 8) == 'checksum mismatch'


def test_every_truncated_length_and_extended_record_is_rejected():
    ns = exercise()
    raw, admit = ns['pending'], ns['admit']
    for i in range(len(raw)):
        assert admit(raw[:i], 41, 3, 8) == 'wrong length'
    assert admit(raw + bytes([0]), 41, 3, 8) == 'wrong length'
    assert admit(raw + raw, 41, 3, 8) == 'wrong length'


def test_valid_checksum_cannot_replace_independent_current_generation():
    ns = exercise()
    encode, admit = ns['encode'], ns['admit']
    for revision in (1, 7, 8, 9, 65535):
        for expected in (None, 1, 7, 8, 9, 65535):
            raw = encode(1, 41, 3, revision, 1, 7, 8, 21)
            want = 'generation unconfirmed' if expected is None else ('admitted pending' if revision == expected else 'generation mismatch')
            assert admit(raw, 41, 3, expected) == want


@pytest.mark.parametrize('fields', [
    (1, 41, 3, 8, 0, 7, 8, 21),
    (1, 41, 3, 8, 0, 0, 8, 21),
    (1, 41, 3, 8, 1, 0, 1, 21),
    (1, 41, 3, 8, 1, 7, 6, 21),
    (1, 41, 3, 8, 1, 7, 8, 0),
    (1, 41, 3, 8, 1, 4294967295, 0, 21),
    (1, 41, 3, 8, 2, 0, 1, 0),
])
def test_valid_checksum_does_not_make_invalid_state_coherent(fields):
    ns = exercise()
    assert ns['admit'](ns['encode'](*fields), 41, 3, 8) == 'invalid state'
