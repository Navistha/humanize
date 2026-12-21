"""Property: src.humanize.number.clamp#none-only-for-none.

The result is None exactly when value is None, and is a string for every
finite number, whatever the limits and tokens.
"""

from hypothesis import given
from hypothesis import strategies as st

from humanize.number import clamp

num = st.integers(-5, 5) | st.floats(-1e6, 1e6)
strategies = {
    "value": st.none() | st.just(0) | num,
    "floor": st.none() | num,
    "ceil": st.none() | num,
    "token": st.text(alphabet="<>{} ", max_size=5),
}


def check(value, floor, ceil, token):
    out = clamp(value, floor=floor, ceil=ceil, floor_token=token, ceil_token=token)
    info = (value, floor, ceil, token, out)
    if value is None:
        assert out is None, info
    else:
        assert isinstance(out, str) and out != "", info


@given(**strategies)
def test_clamp_none_only_for_none(value, floor, ceil, token):
    check(value, floor, ceil, token)
