"""Property test: src.humanize.number.clamp#within-limits-no-token.

A value between floor and ceil, including exactly at either limit, is formatted
unchanged and without any token.
"""

from hypothesis import given, settings
from hypothesis import strategies as st

from humanize.number import clamp

num = st.integers(-5, 5) | st.floats(-1e6, 1e6)
strategies = {
    "triple": st.lists(num, min_size=3, max_size=3).map(sorted)
    | num.map(lambda x: [x, x, x])
    | st.tuples(num, num).map(lambda t: [min(t), min(t), max(t)])
    | st.tuples(num, num).map(lambda t: [min(t), max(t), max(t)]),
    "use_floor": st.booleans(),
    "use_ceil": st.booleans(),
}


def check(triple, use_floor, use_ceil):
    lo, value, hi = triple
    floor = lo if use_floor else None
    ceil = hi if use_ceil else None
    out = clamp(value, floor=floor, ceil=ceil, floor_token="under ", ceil_token="over ")
    info = (value, floor, ceil, out)
    assert "under" not in out and "over" not in out, info
    assert float(out) == value, info


@settings(deadline=None)
@given(**strategies)
def test_clamp_within_limits_no_token(triple, use_floor, use_ceil):
    check(triple, use_floor, use_ceil)
