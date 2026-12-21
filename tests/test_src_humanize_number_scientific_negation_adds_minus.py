"""Property: src.humanize.number.scientific#negation-adds-minus.

Negating a positive number only puts a minus sign in front of the output,
leaving the digits and exponent unchanged.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import scientific

strategies = {
    "value": st.integers(1, 10**30)
    | st.floats(min_value=0, exclude_min=True, allow_nan=False, allow_infinity=False)
    | st.floats(0.001, 1000)
    | st.sampled_from([0.125, 1.125, 2.5, 9.995, 1000]),
    "precision": st.integers(0, 20),
}


def check(value, precision):
    positive = scientific(value, precision)
    negative = scientific(-value, precision)
    assert not positive.startswith("-"), (value, precision, positive)
    assert negative == "-" + positive, (value, precision, positive, negative)


def _record_bins(value, precision):
    if isinstance(value, int):
        event("integer")
    if value < 1:
        event("below-one")
    if (value == 2.5 and precision == 0) or (
        value in (0.125, 1.125) and precision in (1, 2)
    ):
        event("rounding-tie")
    if precision == 0:
        event("no-decimals")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_scientific_negation_adds_minus(value, precision):
    _record_bins(value, precision)
    check(value, precision)
