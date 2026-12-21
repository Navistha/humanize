"""Property test: src.humanize.number.intword#sign-mirrors

Target: src/humanize/number.py::intword
Claim: Negating a positive integer only adds a leading minus sign to its text.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import intword

strategies = {
    "n": st.one_of(
        st.integers(1, 2000),
        st.builds(lambda m, e: m * 10**e, st.integers(1, 9999), st.integers(0, 101)),
        st.builds(lambda e, d: 10**e - d, st.integers(3, 101), st.integers(0, 60)),
    )
}


def check(n):
    pos, neg = intword(n), intword(-n)
    assert not pos.startswith('-'), (n, pos)
    assert neg == '-' + pos, (n, pos, neg)


def _label_bins(n):
    if n < 1000:
        event("below-thousand")
    if n == 1000:
        event("exactly-thousand")
    if n > 10**5 and str(n).startswith('99999') and len(str(n)) % 3 == 0:
        event("rounds-up-to-next-scale")
    if n >= 10**100:
        event("googol-or-more")


@settings(max_examples=2000, deadline=None)
@given(n=strategies["n"])
def test_intword_sign_mirrors(n):
    _label_bins(n)
    check(n)
