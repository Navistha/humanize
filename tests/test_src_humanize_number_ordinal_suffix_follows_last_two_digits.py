"""Property test: src.humanize.number.ordinal#suffix-follows-last-two-digits.

For non-negative integers the suffix is unchanged by adding hundreds, matches
that of the last digit alone outside 11 to 13, and is the same as for 4 when
the last two digits are 11, 12 or 13.
"""

from __future__ import annotations

from hypothesis import given, settings
from hypothesis import strategies as st

from humanize.number import ordinal

strategies = {
    "hundreds": st.integers(0, 20) | st.integers(0, 10**10),
    "rest": st.integers(0, 99) | st.integers(10, 14),
}


def check(hundreds: int, rest: int) -> None:
    out = ordinal(100 * hundreds + rest)
    suffix = out[-2:]
    base = ordinal(rest)
    assert suffix == base[-2:], (hundreds, rest, out, base)
    reference = ordinal(4 if 11 <= rest <= 13 else rest % 10)
    assert suffix == reference[-2:], (hundreds, rest, out, reference)


@settings(max_examples=1000)
@given(hundreds=strategies["hundreds"], rest=strategies["rest"])
def test_ordinal_suffix_follows_last_two_digits(hundreds: int, rest: int) -> None:
    check(hundreds, rest)
