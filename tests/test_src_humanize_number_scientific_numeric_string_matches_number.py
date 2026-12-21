"""Property: src.humanize.number.scientific#numeric-string-matches-number.

A number passed as its string form gives the same output as the number itself.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import scientific

strategies = {
    "value": st.integers(-(10**30), 10**30)
    | st.integers(-100, 100)
    | st.floats(allow_nan=False, allow_infinity=False)
    | st.floats(-1000, 1000),
    "precision": st.integers(0, 20),
}


def check(value, precision):
    from_number = scientific(value, precision)
    from_string = scientific(str(value), precision)
    assert from_string == from_number, (value, precision, from_string, from_number)


def _record_bins(value, precision):
    if value == 0:
        event("zero")
    if value < 0:
        event("negative")
    if isinstance(value, int) and abs(value) > 2**53:
        event("integer-above-float-precision")
    if "e" in str(value):
        event("string-has-exponent")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_scientific_numeric_string_matches_number(value, precision):
    _record_bins(value, precision)
    check(value, precision)
