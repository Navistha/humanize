"""Property: src.humanize.number.fractional#negation-mirrors-output.

Negating a non-negative float only puts a single minus sign in front of the
output, and leaves the output unchanged when it is '0'.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import fractional

strategies = {
    "x": st.floats(0, 5)
    | st.floats(0, 1e12)
    | st.builds(
        lambda n, e: n + e,
        st.integers(1, 50),
        st.sampled_from([-1e-7, 1e-7, 0.0]),
    ),
}


def check(x):
    pos, neg = fractional(x), fractional(-x)
    expected = pos if pos == "0" else "-" + pos
    assert neg == expected, (x, pos, neg)


def _record_bins(x):
    if x == 0:
        event("zero")
    if 0 < x < 1:
        event("below-one")
    if x > 1 and x != int(x):
        event("mixed")
    if 0 < round(x) - x < 1e-6:
        event("just-below-whole")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_fractional_negation_mirrors_output(x):
    _record_bins(x)
    check(x)
