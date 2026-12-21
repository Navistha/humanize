"""Property: src.humanize.number.clamp#negation-mirrors.

Negating the value and swapping the negated limits and tokens gives the same
token and the negated number.
"""

from hypothesis import given
from hypothesis import strategies as st

from humanize.number import clamp

num = st.integers(-5, 5) | st.floats(-1e6, 1e6)
strategies = {
    "value": num,
    "limits": st.lists(num, min_size=2, max_size=2).map(sorted),
    "use_floor": st.booleans(),
    "use_ceil": st.booleans(),
}


def check(value, limits, use_floor, use_ceil):
    floor = limits[0] if use_floor else None
    ceil = limits[1] if use_ceil else None
    neg_floor = None if ceil is None else -ceil
    neg_ceil = None if floor is None else -floor
    out = clamp(
        value,
        format="|{:}",
        floor=floor,
        ceil=ceil,
        floor_token="L",
        ceil_token="H",
    )
    mirrored = clamp(
        -value,
        format="|{:}",
        floor=neg_floor,
        ceil=neg_ceil,
        floor_token="H",
        ceil_token="L",
    )
    token, number = out.split("|")
    m_token, m_number = mirrored.split("|")
    info = (value, floor, ceil, out, mirrored)
    assert token == m_token, info
    assert float(number) == -float(m_number), info


@given(**strategies)
def test_clamp_negation_mirrors(value, limits, use_floor, use_ceil):
    check(value, limits, use_floor, use_ceil)
