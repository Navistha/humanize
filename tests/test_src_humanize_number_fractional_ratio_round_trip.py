"""Property: src.humanize.number.fractional#ratio-round-trip.

For a float computed as n/d with d at most 1000, reading the output back as a
whole, simple or mixed fraction gives exactly n/d, including its sign.
"""

from fractions import Fraction

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import fractional

strategies = {
    "n": st.integers(-3000, 3000) | st.integers(-(10**6), 10**6),
    "d": st.integers(1, 12) | st.integers(1, 1000) | st.sampled_from([999, 1000]),
}


def check(n, d):
    out = fractional(n / d)
    negative = out.startswith("-")
    parts = out[1:].split(" ") if negative else out.split(" ")
    total = sum((Fraction(p) for p in parts), Fraction(0))
    if negative:
        total = -total
    assert total == Fraction(n, d), (n, d, out)


def _record_bins(n, d):
    if n % d == 0:
        event("whole-value")
    if n < 0 and abs(n) > d and n % d != 0:
        event("negative-mixed")
    if n < 0 and abs(n) < d:
        event("negative-below-one")
    if d == 1000:
        event("max-denominator")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_fractional_ratio_round_trip(n, d):
    _record_bins(n, d)
    check(n, d)
