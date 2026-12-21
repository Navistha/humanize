"""Property: src.humanize.number.scientific#normalised-shape.

For every finite number the mantissa has one leading digit, which is zero only
for a zero value, followed by exactly precision decimals, and the superscript
exponent has no plus sign or leading zeros.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import scientific

strategies = {
    "value": st.floats(allow_nan=False, allow_infinity=False)
    | st.floats(-1000, 1000)
    | st.sampled_from([0.0, 9.999, -9.999, 9.995, 99.99, 0.9999, 999999.0]),
    "precision": st.integers(0, 20),
}


def check(value, precision):
    out = scientific(value, precision)
    info = (value, precision, out)
    mantissa, sep, exponent = out.partition(" x 10")
    assert sep, info
    if mantissa.startswith("-"):
        mantissa = mantissa[1:]
    whole, dot, decimals = mantissa.partition(".")
    assert len(whole) == 1 and whole in "0123456789", info
    assert (whole == "0") == (value == 0), info
    assert len(decimals) == precision, info
    assert all(c in "0123456789" for c in decimals), info
    assert (dot == ".") == (precision > 0), info
    assert exponent and all(c in "⁰¹²³⁴⁵⁶⁷⁸⁹⁻" for c in exponent), info
    plain = exponent.translate(str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻", "0123456789-"))
    assert str(int(plain)) == plain, info


def _record_bins(value, precision):
    if value == 0:
        event("zero")
    if precision == 0:
        event("no-decimals")
    if 9.99 <= abs(value) < 10 and precision <= 1:
        event("rounds-up-to-ten")
    if 0 < abs(value) < 0.1:
        event("negative-exponent")
    if precision > 16:
        event("high-precision")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_scientific_normalised_shape(value, precision):
    _record_bins(value, precision)
    check(value, precision)
