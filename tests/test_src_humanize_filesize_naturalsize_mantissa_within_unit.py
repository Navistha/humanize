"""Property: src.humanize.filesize.naturalsize#mantissa-within-unit.

After rounding by format, the displayed number is always below the base unless
the largest suffix is in use, and is at least 1 whenever a suffix larger than
bytes is used.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.filesize import naturalsize

bases = st.sampled_from([1000, 1024])
near = st.builds(
    lambda b, k, d: b**k + d,
    bases,
    st.integers(1, 11),
    st.integers(-1000, 1000),
)
just_below = st.builds(
    lambda b, k, j: b**k - b**k // j,
    bases,
    st.integers(1, 11),
    st.integers(2, 100000),
)
size = st.integers(0, 10**34) | near | just_below
strategies = {
    "value": st.builds(lambda v, s: v * s, size, st.sampled_from([1, -1])),
    "binary": st.booleans(),
    "gnu": st.booleans(),
    "digits": st.integers(0, 4),
}


def check(value, binary, gnu, digits):
    fmt = "%." + str(digits) + "f"
    text = naturalsize(value, binary, gnu, fmt)
    number, unit = (text[:-1], text[-1]) if gnu else text.split(" ")
    shown = abs(float(number))
    base = 1024 if (gnu or binary) else 1000
    info = (value, binary, gnu, fmt, text)
    if not unit.startswith("Q"):
        assert shown < base, info
    if not unit.startswith("B"):
        assert shown >= 1, info


def _record_bins(value, binary, gnu, digits):
    base = 1024 if (gnu or binary) else 1000
    if abs(value) in [base**k for k in range(1, 11)]:
        event("exact-power-of-base")
    if any(0.9999 * base**k <= abs(value) < base**k for k in range(2, 11)):
        event("just-below-power")
    if digits == 0:
        event("no-decimals")
    if abs(value) >= 1024**11:
        event("beyond-largest-suffix")
    if value < 0:
        event("negative")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_naturalsize_mantissa_within_unit(value, binary, gnu, digits):
    _record_bins(value, binary, gnu, digits)
    check(value, binary, gnu, digits)
