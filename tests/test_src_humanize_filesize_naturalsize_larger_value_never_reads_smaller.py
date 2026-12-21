"""Property: src.humanize.filesize.naturalsize#larger-value-never-reads-smaller.

A larger byte count never produces text that denotes a smaller size than the
text for a smaller byte count.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.filesize import naturalsize

bases = st.sampled_from([1000, 1024])
near = st.builds(
    lambda b, k, d: b**k + d, bases, st.integers(1, 11), st.integers(-1000, 1000)
)
just_below = st.builds(
    lambda b, k, j: b**k - b**k // j,
    bases,
    st.integers(1, 11),
    st.integers(2, 100000),
)
size = (
    st.integers(0, 2000)
    | st.integers(0, 10**34)
    | near
    | just_below
    | st.floats(0, 1e7)
)
strategies = {
    "value": st.builds(lambda v, s: v * s, size, st.sampled_from([1, -1])),
    "step": st.integers(0, 2000) | st.integers(0, 10**31),
    "binary": st.booleans(),
    "gnu": st.booleans(),
}


def denoted(text, base, gnu):
    number, unit = (text[:-1], text[-1]) if gnu else text.split(" ")
    power = (
        0 if unit.startswith("B") else "KMGTPEZYRQ".index(unit[0].upper()) + 1
    )
    return float(number) * base**power


def check(value, step, binary, gnu):
    base = 1024 if (gnu or binary) else 1000
    low = naturalsize(value, binary, gnu)
    high = naturalsize(value + step, binary, gnu)
    assert denoted(low, base, gnu) <= denoted(high, base, gnu), (
        value,
        step,
        binary,
        gnu,
        low,
        high,
    )


def _record_bins(value, step, binary, gnu):
    if 0 <= value < (1024 if (gnu or binary) else 1000) <= value + step:
        event("crosses-base")
    if value < 0 < value + step:
        event("crosses-zero")
    if 0 <= value < (1024 if (gnu or binary) else 1000) ** 2 <= value + step:
        event("crosses-second-suffix")
    if value != int(value):
        event("fractional-bytes")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_naturalsize_larger_value_never_reads_smaller(value, step, binary, gnu):
    _record_bins(value, step, binary, gnu)
    check(value, step, binary, gnu)
