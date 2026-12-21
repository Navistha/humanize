"""Property: src.humanize.number.clamp#outside-gives-token-and-limit.

A finite value beyond a limit gives that side's token verbatim followed by
the formatted limit, whether format is a string or an equivalent callable.
"""

from hypothesis import given, settings
from hypothesis import strategies as st

from humanize.number import clamp

tokens = st.text(alphabet="<>{}% a", max_size=5)
strategies = {
    "limit": st.just(0) | st.integers(-1000, 1000) | st.floats(-1e6, 1e6),
    "gap": st.integers(1, 1000) | st.floats(0.001, 1e6),
    "width": st.none() | st.integers(0, 1000),
    "below": st.booleans(),
    "fmt": st.sampled_from(["{:}", "{:.0%}", "{:.2f}", "{:,}"]),
    "as_callable": st.booleans(),
    "floor_token": tokens,
    "ceil_token": tokens,
}


def check(limit, gap, width, below, fmt, as_callable, floor_token, ceil_token):
    if below:
        value, floor = limit - gap, limit
        ceil = None if width is None else limit + width
        token = floor_token
    else:
        value, ceil = limit + gap, limit
        floor = None if width is None else limit - width
        token = ceil_token
    out = clamp(
        value,
        format=fmt.format if as_callable else fmt,
        floor=floor,
        ceil=ceil,
        floor_token=floor_token,
        ceil_token=ceil_token,
    )
    info = (value, fmt, as_callable, floor, ceil, floor_token, ceil_token, out)
    assert out.startswith(token), info
    assert out[len(token):] == fmt.format(limit), info


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_clamp_outside_gives_token_and_limit(
    limit, gap, width, below, fmt, as_callable, floor_token, ceil_token
):
    check(limit, gap, width, below, fmt, as_callable, floor_token, ceil_token)
