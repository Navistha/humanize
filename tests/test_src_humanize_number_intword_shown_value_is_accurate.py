"""Property test: src.humanize.number.intword#shown-value-is-accurate

Target: src/humanize/number.py::intword
Claim: The shown number times its named unit equals the input to within half a
step of the last shown decimal, and values below 1000 are shown exactly.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import intword

strategies = {
    "n": st.one_of(
        st.integers(0, 2000),
        st.integers(1000, 10**7),
        st.builds(lambda m, e: m * 10**e, st.integers(1, 999999), st.integers(0, 99)),
        st.builds(lambda e, d: 10**e + d, st.integers(3, 101), st.integers(-60, 60)),
    ),
    "precision": st.integers(0, 4),
}

UNITS = {
    'thousand': 10**3, 'million': 10**6, 'billion': 10**9, 'trillion': 10**12,
    'quadrillion': 10**15, 'quintillion': 10**18, 'sextillion': 10**21,
    'septillion': 10**24, 'octillion': 10**27, 'nonillion': 10**30,
    'decillion': 10**33, 'googol': 10**100,
}


def check(n, precision):
    text = intword(n, f'%.{precision}f')
    if n < 1000:
        assert int(text) == n, (n, precision, text)
        return
    number, name = text.split(' ')
    assert name in UNITS, (n, precision, text)
    unit = UNITS[name]
    # Integer arithmetic: both sides are scaled by 10**precision.
    shown = int(number.replace('.', '')) * unit
    actual = n * 10**precision
    float_slack = actual // 10**12 + 1
    assert 2 * abs(shown - actual) <= unit + 2 * float_slack, (n, precision, text)


def _label_bins(n, precision):
    if n == 0:
        event("zero")
    if 990 <= n < 1000:
        event("just-below-thousand")
    if n == 1000:
        event("exactly-thousand")
    if precision == 0 and n >= 1000:
        event("no-decimals")
    if 10**36 <= n < 10**100:
        event("between-decillion-and-googol")


@settings(max_examples=2000, deadline=None)
@given(n=strategies["n"], precision=strategies["precision"])
def test_intword_shown_value_is_accurate(n, precision):
    _label_bins(n, precision)
    check(n, precision)
