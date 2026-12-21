"""Property test: src.humanize.number.intword#number-part-fits-scale

Target: src/humanize/number.py::intword
Claim: For values from one thousand up to 100 decillion, the shown number is at
least 1 and below 1000 after rounding, whatever the number of decimals.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import intword

strategies = {
    "n": st.one_of(
        st.integers(1000, 10**7),
        st.builds(lambda m, e: m * 10**e, st.integers(1000, 9999), st.integers(0, 31)),
        st.builds(lambda m, e: m * 10**e, st.integers(999000, 999999), st.integers(0, 29)),
        st.builds(lambda e, d: 10**e - d, st.integers(4, 35), st.integers(0, 60)),
    ),
    "precision": st.integers(0, 5),
}


def check(n, precision):
    text = intword(n, f'%.{precision}f')
    number = float(text.split(' ')[0])
    assert 1 <= number < 1000, (n, precision, text)


def _label_bins(n, precision):
    if n == 1000:
        event("exactly-thousand")
    if len(str(n)) % 3 == 0 and str(n).startswith('9999'):
        event("just-below-a-scale")
    if precision == 0 and len(str(n)) % 3 == 0 and str(n).startswith('9995'):
        event("half-step-no-decimals")
    if n >= 10**24:
        event("large-scale")
    if precision >= 4:
        event("many-decimals")


@settings(max_examples=2000, deadline=None)
@given(n=strategies["n"], precision=strategies["precision"])
def test_intword_number_part_fits_scale(n, precision):
    _label_bins(n, precision)
    check(n, precision)
