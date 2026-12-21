"""Property: src.humanize.number._format_not_finite#empty-iff-finite

The result is the empty string exactly when the value is finite, and a
non-empty string for every NaN or infinity.
"""

import math

from hypothesis import given, settings
from hypothesis import strategies as st

from humanize.number import _format_not_finite

strategies = {
    "value": st.one_of(
        st.sampled_from(
            [
                float("nan"),
                float("inf"),
                float("-inf"),
                0.0,
                -0.0,
                5e-324,
                -5e-324,
                1.7976931348623157e308,
                -1.7976931348623157e308,
            ]
        ),
        st.floats(allow_nan=True, allow_infinity=True),
        st.integers(-(10**300), 10**300),
    )
}


def check(value):
    out = _format_not_finite(value)
    assert isinstance(out, str), (value, out)
    assert (out == "") == math.isfinite(value), (value, out)


@settings(max_examples=2000, deadline=None)
@given(value=strategies["value"])
def test_format_not_finite_empty_iff_finite(value):
    check(value)
