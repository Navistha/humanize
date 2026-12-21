"""Property: src.humanize.number.metric#negation-only-adds-minus.

Negating a positive finite value changes the output only by adding a leading
minus sign.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import metric

_mantissa = st.sampled_from([1.0, 2.5, 9.994, 9.996, 9.9996, 9.999999]) | st.floats(
    1, 9.999999
)
strategies = {
    "value": st.builds(lambda m, e: m * 10.0**e, _mantissa, st.integers(-40, 40))
    | st.integers(1, 10**6),
    "unit": st.sampled_from(["", "V", "\u00b0"]),
    "precision": st.integers(1, 8),
}


def check(value, unit, precision):
    positive = metric(value, unit, precision)
    negative = metric(-value, unit, precision)
    assert negative == "-" + positive, (value, unit, precision, positive, negative)


def _record_bins(value, unit, precision):
    if 999.5 <= value < 1000:
        event("carry-near-thousand")
    if value < 1:
        event("below-one")
    if isinstance(value, int):
        event("integer-input")
    if value >= 1e34 or value < 1e-31:
        event("scientific-fallback")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_metric_negation_only_adds_minus(value, unit, precision):
    _record_bins(value, unit, precision)
    check(value, unit, precision)
