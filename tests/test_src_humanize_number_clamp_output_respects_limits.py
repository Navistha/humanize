"""Property test: src.humanize.number.clamp#output-respects-limits.

With empty tokens and the default format, the number shown by ``clamp`` is
never below ``floor`` and never above ``ceil``, for any finite value.
"""

from hypothesis import given, settings
from hypothesis import strategies as st

from humanize.number import clamp

num = st.integers(-5, 5) | st.floats(-1e300, 1e300)
strategies = {
    "value": num,
    "limits": st.lists(num, min_size=2, max_size=2).map(sorted)
    | num.map(lambda x: [x, x]),
    "use_floor": st.booleans(),
    "use_ceil": st.booleans(),
}


def check(value, limits, use_floor, use_ceil):
    floor = limits[0] if use_floor else None
    ceil = limits[1] if use_ceil else None
    out = clamp(value, floor=floor, ceil=ceil, floor_token="", ceil_token="")
    shown = float(out)
    info = (value, floor, ceil, out)
    assert floor is None or shown >= floor, info
    assert ceil is None or shown <= ceil, info


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_clamp_output_respects_limits(value, limits, use_floor, use_ceil):
    check(value, limits, use_floor, use_ceil)
