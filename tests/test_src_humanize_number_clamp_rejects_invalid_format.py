"""Property: src.humanize.number.clamp#rejects-invalid-format

For any finite value, a format that is neither a string nor a callable raises
ValueError, whether or not the value is clamped.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import clamp

num = st.integers(-5, 5) | st.floats(-1e6, 1e6)
strategies = {
    "value": num,
    "limits": st.lists(num, min_size=2, max_size=2).map(sorted),
    "bad_format": st.none()
    | st.integers(-5, 5)
    | st.binary(max_size=5)
    | st.lists(st.integers(0, 3), max_size=3),
}


def check(value, limits, bad_format):
    try:
        out = clamp(value, format=bad_format, floor=limits[0], ceil=limits[1])
    except ValueError:
        return
    raise AssertionError(
        f"no ValueError for value={value!r}, limits={limits!r}, "
        f"format={bad_format!r}: {out!r}"
    )


def _record_bins(value, limits, bad_format):
    if bad_format is None:
        event("format-none")
    if isinstance(bad_format, bytes):
        event("format-bytes")
    if value < limits[0]:
        event("below-floor")
    if value > limits[1]:
        event("above-ceil")
    if limits[0] <= value <= limits[1]:
        event("within-limits")


@settings(max_examples=500, deadline=None)
@given(**strategies)
def test_clamp_rejects_invalid_format(value, limits, bad_format):
    _record_bins(value, limits, bad_format)
    check(value, limits, bad_format)
