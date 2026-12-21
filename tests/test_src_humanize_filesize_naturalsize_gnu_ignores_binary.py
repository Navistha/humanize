"""Property test: with gnu=True, naturalsize ignores the binary flag.

Property id: src.humanize.filesize.naturalsize#gnu-ignores-binary

With gnu=True the binary flag has no effect. The output has no space and shows
the same number and unit letter as binary mode, because both modes use 1024.
"""

from hypothesis import example, given, settings
from hypothesis import strategies as st

from humanize.filesize import naturalsize

near = st.builds(
    lambda b, k, d: b**k + d,
    st.sampled_from([1000, 1024]),
    st.integers(1, 11),
    st.integers(-1000, 1000),
)
size = st.integers(0, 2000) | st.integers(0, 10**34) | near
strategies = {
    "value": st.builds(lambda v, s: v * s, size, st.sampled_from([1, -1])),
    "digits": st.integers(0, 4),
}


def check(value, digits):
    fmt = "%." + str(digits) + "f"
    plain = naturalsize(value, False, True, fmt)
    flagged = naturalsize(value, True, True, fmt)
    iec = naturalsize(value, True, False, fmt)
    info = (value, fmt, plain, flagged, iec)
    assert plain == flagged, info
    assert " " not in plain, info
    number, unit = iec.split(" ")
    assert plain == number + unit[0], info


@settings(max_examples=2000, deadline=None)
@given(**strategies)
# between-the-two-bases: 1000 <= abs(value) < 1024
@example(value=1000, digits=1)
@example(value=-1023, digits=0)
# exactly-1024
@example(value=1024, digits=1)
@example(value=-1024, digits=4)
# single-byte
@example(value=1, digits=1)
@example(value=-1, digits=0)
# zero
@example(value=0, digits=2)
# beyond-largest-suffix: abs(value) >= 1024 ** 11
@example(value=1024**11, digits=1)
@example(value=-(1024**11) - 1000, digits=3)
@example(value=10**34, digits=0)
def test_gnu_ignores_binary(value, digits):
    check(value, digits)
