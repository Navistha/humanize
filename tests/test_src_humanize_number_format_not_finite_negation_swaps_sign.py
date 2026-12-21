"""Property test: negating the value only swaps the plus and minus signs in the result.

Target: src/humanize/number.py::_format_not_finite
Property id: src.humanize.number._format_not_finite#negation-swaps-sign
"""

from hypothesis import given, settings
from hypothesis import strategies as st

from humanize.number import _format_not_finite

strategies = {
    "value": st.one_of(
        st.sampled_from(
            [
                float("nan"),
                float("-nan"),
                float("inf"),
                float("-inf"),
                0.0,
                -0.0,
                1.7976931348623157e308,
                -1.7976931348623157e308,
            ]
        ),
        st.floats(allow_nan=True, allow_infinity=True),
    )
}


def check(value):
    out = _format_not_finite(value)
    negated = _format_not_finite(-value)
    swapped = out.translate(str.maketrans("+-", "-+"))
    assert negated == swapped, (value, out, negated)
    if value in (float("inf"), float("-inf")):
        assert negated != out, (value, out, negated)


@settings(max_examples=2000)
@given(value=strategies["value"])
def test_format_not_finite_negation_swaps_sign(value):
    check(value)
