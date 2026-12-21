"""Property test for humanize.filesize.naturalsize.

Property: src.humanize.filesize.naturalsize#text-decodes-to-value
Multiplying the displayed number by its displayed unit gives back the integer
byte count to within the rounding of format, and exactly when the unit is bytes.
"""

from hypothesis import HealthCheck, example, given, settings
from hypothesis import strategies as st

from humanize.filesize import naturalsize

bases = st.sampled_from([1000, 1024])
near = st.builds(
    lambda b, k, d: b**k + d, bases, st.integers(1, 11), st.integers(-1000, 1000)
)
just_below = st.builds(
    lambda b, k, j: b**k - b**k // j, bases, st.integers(1, 11), st.integers(2, 100000)
)
scaled = st.builds(
    lambda b, k, m: m * b**k, bases, st.integers(0, 10), st.integers(0, 1100)
)
size = st.integers(0, 2000) | near | just_below | scaled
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
    info = (value, binary, gnu, fmt, text)
    if unit.startswith("B"):
        assert int(number) == value, info
        return
    base = 1024 if (gnu or binary) else 1000
    scale = base ** ("KMGTPEZYRQ".index(unit[0].upper()) + 1)
    tolerance = 0.500001 * 10**-digits * scale + 1e-9 * abs(value)
    assert abs(float(number) * scale - value) <= tolerance, info


@settings(
    max_examples=2000,
    deadline=None,
    suppress_health_check=[HealthCheck.too_slow, HealthCheck.filter_too_much],
)
@given(**strategies)
# zero
@example(value=0, binary=False, gnu=False, digits=1)
@example(value=0, binary=False, gnu=True, digits=1)
# single-byte
@example(value=1, binary=False, gnu=False, digits=1)
@example(value=-1, binary=True, gnu=False, digits=0)
@example(value=1, binary=False, gnu=True, digits=2)
# last-plain-byte-count
@example(value=999, binary=False, gnu=False, digits=1)
@example(value=-1023, binary=True, gnu=False, digits=3)
@example(value=1023, binary=False, gnu=True, digits=0)
# exact-power-of-base
@example(value=1000, binary=False, gnu=False, digits=1)
@example(value=1024**3, binary=True, gnu=False, digits=2)
@example(value=-(1024**10), binary=False, gnu=True, digits=4)
@example(value=1000**10, binary=False, gnu=False, digits=0)
# beyond-largest-suffix
@example(value=1024**11, binary=False, gnu=False, digits=1)
@example(value=-(1024**11), binary=True, gnu=False, digits=4)
@example(value=1024**11 + 1000, binary=False, gnu=True, digits=0)
def test_naturalsize_text_decodes_to_value(value, binary, gnu, digits):
    check(value, binary, gnu, digits)
