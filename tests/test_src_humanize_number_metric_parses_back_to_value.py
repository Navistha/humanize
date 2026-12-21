"""Property: src.humanize.number.metric#parses-back-to-value.

Multiplying the displayed number by the meaning of its SI prefix gives back
the input within the rounding error allowed by ``precision`` significant digits.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import metric

_mantissa = st.sampled_from([1.0, 1.5, 9.994, 9.996, 9.9996, 9.999999]) | st.floats(
    1, 9.999999
)
strategies = {
    "value": st.builds(
        lambda s, m, e: s * m * 10.0**e,
        st.sampled_from([1, -1]),
        _mantissa,
        st.integers(-29, 29),
    ),
    "precision": st.integers(1, 8),
}

POWERS = {
    "": 0,
    "k": 3,
    "M": 6,
    "G": 9,
    "T": 12,
    "P": 15,
    "E": 18,
    "Z": 21,
    "Y": 24,
    "R": 27,
    "Q": 30,
    "m": -3,
    "\u03bc": -6,
    "\u00b5": -6,
    "n": -9,
    "p": -12,
    "f": -15,
    "a": -18,
    "z": -21,
    "y": -24,
    "r": -27,
    "q": -30,
}


def check(value, precision):
    out = metric(value, precision=precision)
    number, _, prefix = out.partition(" ")
    assert prefix in POWERS, (value, precision, out)
    parsed = float(number) * 10.0 ** POWERS[prefix]
    allowed = abs(value) * (0.5 * 10.0 ** (1 - precision) + 1e-12)
    assert abs(parsed - value) <= allowed, (value, precision, out, parsed)


def _record_bins(value, precision):
    if 1 <= abs(value) < 999:
        event("no-prefix")
    if abs(value) < 0.99:
        event("small-prefix")
    if abs(value) >= 1000:
        event("large-prefix")
    if precision <= 3 and 999.5 <= abs(value) < 1000:
        event("carry-changes-prefix")
    if precision == 1:
        event("precision-one")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_metric_parses_back_to_value(value, precision):
    _record_bins(value, precision)
    check(value, precision)
