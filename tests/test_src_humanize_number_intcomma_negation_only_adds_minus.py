"""Property: src.humanize.number.intcomma#negation-only-adds-minus.

Negating a positive number changes the output only by putting a single minus
sign in front.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import intcomma

strategies = {
    "value": st.integers(1, 10**30)
    | st.integers(1, 2000)
    | st.floats(0, 1e20, exclude_min=True)
    | st.floats(0.001, 2000),
    "ndigits": st.none() | st.integers(0, 6),
}


def check(value, ndigits):
    pos = intcomma(value, ndigits)
    neg = intcomma(-value, ndigits)
    assert neg == "-" + pos, (value, ndigits, pos, neg)


def _record_bins(value, ndigits):
    if 100 <= value < 1000:
        event("three-digit-whole-part")
    if isinstance(value, int):
        event("integer")
    if isinstance(value, float) and ndigits is not None:
        event("float-with-ndigits")
    if value < 1:
        event("below-one")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_intcomma_negation_only_adds_minus(value, ndigits):
    _record_bins(value, ndigits)
    check(value, ndigits)
