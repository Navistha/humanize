"""Property: src.humanize.number.metric#unit-is-only-appended.

For any finite value the output ends with the given unit, and apart from
spacing the unit does not change the number or the prefix.
"""

from hypothesis import given, settings
from hypothesis import strategies as st

from humanize.number import metric

_mantissa = st.sampled_from([1.0, 1.5, 9.996, 9.999999]) | st.floats(1, 9.999999)
_scaled = st.builds(
    lambda s, m, e: s * m * 10.0**e,
    st.sampled_from([1, -1]),
    _mantissa,
    st.integers(-40, 40),
)
strategies = {
    "value": _scaled | st.integers(-2000, 2000) | st.just(0),
    "unit": st.sampled_from(["V", "m", "k", "Hz", "\u00b0", "\u2032", "\u2033"]),
    "precision": st.integers(1, 8),
}


def check(value, unit, precision):
    plain = metric(value, precision=precision)
    out = metric(value, unit, precision)
    assert out.endswith(unit), (value, unit, precision, out)
    body = out[: len(out) - len(unit)]
    assert body.replace(" ", "") == plain.replace(" ", ""), (
        value,
        unit,
        precision,
        plain,
        out,
    )


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_metric_unit_is_only_appended(value, unit, precision):
    check(value, unit, precision)
