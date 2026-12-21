"""Property: naturalsize gives the same text for a number and for that number as a string.

Target: src/humanize/filesize.py::naturalsize
Property id: src.humanize.filesize.naturalsize#numeric-string-same-as-number
"""

from __future__ import annotations

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.filesize import naturalsize

near = st.builds(
    lambda b, k, d: b**k + d,
    st.sampled_from([1000, 1024]),
    st.integers(1, 11),
    st.integers(-1000, 1000),
)
size = st.integers(0, 2000) | st.integers(0, 10**34) | near | st.floats(0, 1e7)
strategies = {
    "value": st.builds(lambda v, s: v * s, size, st.sampled_from([1, -1])),
    "binary": st.booleans(),
    "gnu": st.booleans(),
}


def check(value, binary, gnu):
    from_number = naturalsize(value, binary, gnu)
    from_text = naturalsize(str(value), binary, gnu)
    assert from_number == from_text, (value, binary, gnu, from_number, from_text)


def _record_bins(value) -> None:
    if value == 0:
        event("zero")
    if value < 0:
        event("negative")
    if abs(value) == 1:
        event("single-byte")
    if value != int(value):
        event("fractional")
    if abs(value) > 2**53:
        event("large-integer")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_naturalsize_numeric_string_same_as_number(value, binary, gnu):
    _record_bins(value)
    check(value, binary, gnu)
