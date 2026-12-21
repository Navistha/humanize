"""Property test: src.humanize.number.apnumber#float-uses-integer-part.

A finite float gives the same result as its integer part, with the fraction
dropped toward zero.
"""

from hypothesis import event, example, given, settings
from hypothesis import strategies as st

from humanize.number import apnumber

strategies = {
    "whole": st.integers(0, 12) | st.integers(0, 10**9),
    "fraction": st.sampled_from([0.0, 0.25, 0.5, 0.75, 0.984375]),
    "negative": st.booleans(),
}


def check(whole, fraction, negative):
    sign = -1 if negative else 1
    value = sign * (whole + fraction)
    from_float, from_int = apnumber(value), apnumber(sign * whole)
    assert from_float == from_int, (
        whole,
        fraction,
        negative,
        value,
        from_float,
        from_int,
    )


def _record_bins(whole, fraction, negative):
    if whole == 9 and fraction > 0.9 and not negative:
        event("bin: just-below-ten")
    if whole == 0 and fraction > 0 and negative:
        event("bin: between-minus-one-and-zero")
    if fraction == 0:
        event("bin: integral-float")
    if whole == 10 and fraction == 0 and not negative:
        event("bin: exactly-ten")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
@example(whole=9, fraction=0.984375, negative=False)  # just-below-ten
@example(whole=0, fraction=0.5, negative=True)  # between-minus-one-and-zero
@example(whole=7, fraction=0.0, negative=False)  # integral-float
@example(whole=10, fraction=0.0, negative=False)  # exactly-ten
def test_apnumber_float_uses_integer_part(whole, fraction, negative):
    _record_bins(whole, fraction, negative)
    check(whole, fraction, negative)
