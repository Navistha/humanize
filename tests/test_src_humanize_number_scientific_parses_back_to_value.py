"""Property: src.humanize.number.scientific#parses-back-to-value.

With at least 16 decimals (17 significant digits), reading the mantissa and
exponent back gives exactly the original finite float.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import scientific

strategies = {
    "value": st.floats(allow_nan=False, allow_infinity=False)
    | st.floats(-1000, 1000)
    | st.sampled_from([0.0, 1.0, 10.0, 0.1, 5e-324, 1.7976931348623157e308]),
    "precision": st.integers(16, 25),
}


def check(value, precision):
    out = scientific(value, precision)
    mantissa, sep, exponent = out.partition(" x 10")
    assert sep, (value, precision, out)
    exponent = exponent.translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-"))
    back = float(mantissa + "e" + exponent)
    assert back == value, (value, precision, out, back)


def _record_bins(value, precision):
    if value == 0:
        event("zero")
    if 0 < abs(value) < 1:
        event("negative-exponent")
    if 1 <= abs(value) < 10:
        event("zero-exponent")
    if abs(value) >= 1e100 or 0 < abs(value) < 1e-99:
        event("three-digit-exponent")
    if value < 0:
        event("negative")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_scientific_parses_back_to_value(value, precision):
    _record_bins(value, precision)
    check(value, precision)
