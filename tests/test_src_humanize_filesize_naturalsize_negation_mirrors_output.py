"""Property: src.humanize.filesize.naturalsize#negation-mirrors-output.

For any size of at least one byte, formatting the negated value gives the same
text with a leading minus sign.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.filesize import naturalsize

near = st.builds(
    lambda b, k, d: max(1, b**k + d),
    st.sampled_from([1000, 1024]),
    st.integers(1, 11),
    st.integers(-1000, 1000),
)
strategies = {
    "value": st.integers(1, 2000)
    | st.integers(1, 10**34)
    | near
    | st.floats(1, 1e7),
    "binary": st.booleans(),
    "gnu": st.booleans(),
    "digits": st.integers(0, 4),
}


def check(value, binary, gnu, digits):
    fmt = "%." + str(digits) + "f"
    pos = naturalsize(value, binary, gnu, fmt)
    neg = naturalsize(-value, binary, gnu, fmt)
    assert not pos.startswith("-"), (value, binary, gnu, fmt, pos)
    assert neg == "-" + pos, (value, binary, gnu, fmt, pos, neg)


def _record_bins(value, binary, gnu, digits):
    if value == 1:
        event("one-byte")
    if 1 < value < 1000:
        event("below-base")
    if value == (1024 if (gnu or binary) else 1000):
        event("exactly-at-base")
    if gnu:
        event("gnu-mode")
    if value >= 1024**10:
        event("beyond-largest-suffix")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_naturalsize_negation_mirrors_output(value, binary, gnu, digits):
    _record_bins(value, binary, gnu, digits)
    check(value, binary, gnu, digits)
