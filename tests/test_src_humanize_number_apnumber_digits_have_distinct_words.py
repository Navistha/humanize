"""Property test for src/humanize/number.py::apnumber.

Property id: src.humanize.number.apnumber#digits-have-distinct-words

Claim: Each number 0-9 is spelled out in letters only, and two such numbers
share a word only when they are equal.
"""

from hypothesis import event, given
from hypothesis import strategies as st

from humanize.number import apnumber

strategies = {"a": st.integers(0, 9), "b": st.integers(0, 9)}


def check(a, b):
    x, y = apnumber(a), apnumber(b)
    assert isinstance(x, str) and x.isalpha(), (a, x)
    assert isinstance(y, str) and y.isalpha(), (b, y)
    assert (x == y) == (a == b), (a, b, x, y)


def _record_bins(a, b):
    if a == 0 or b == 0:
        event("includes-zero")
    if a == 9 or b == 9:
        event("includes-nine")
    if a == b:
        event("same-number")
    if abs(a - b) == 1:
        event("adjacent-numbers")


@given(**strategies)
def test_apnumber_digits_have_distinct_words(a, b):
    _record_bins(a, b)
    check(a, b)
