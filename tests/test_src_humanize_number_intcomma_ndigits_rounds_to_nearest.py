"""Property test: src.humanize.number.intcomma#ndigits-rounds-to-nearest.

With ndigits set, a float is shown with exactly ndigits decimals and the shown
number is within half a unit of the last shown place of the original value.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import intcomma

strategies = {
    "value": st.floats(-1e15, 1e15)
    | st.floats(-2000, 2000)
    | st.floats(999, 1000)
    | st.integers(-4000, 4000).map(lambda n: n / 2),
    "ndigits": st.integers(0, 8),
}


def check(value, ndigits):
    out = intcomma(value, ndigits)
    frac = out.partition(".")[2]
    assert len(frac) == ndigits, (value, ndigits, out)
    shown = int(out.replace(",", "").replace(".", ""))
    num, den = value.as_integer_ratio()
    error = abs(shown * den - num * 10**ndigits)
    assert 2 * error <= den, (value, ndigits, out)


def _record_bins(value, ndigits):
    if ndigits == 0:
        event("ndigits-zero")
    if ndigits == 0 and abs(value) % 1 == 0.5:
        event("exact-half-at-ndigits-zero")
    if 999 <= value < 1000:
        event("just-below-one-thousand")
    if value < 0:
        event("negative")
    if value == int(value) and ndigits > 0:
        event("whole-float")


@settings(deadline=None)
@given(**strategies)
def test_intcomma_ndigits_rounds_to_nearest(value, ndigits):
    _record_bins(value, ndigits)
    check(value, ndigits)
