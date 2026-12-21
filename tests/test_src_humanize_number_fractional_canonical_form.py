"""Property test: src.humanize.number.fractional#canonical-form.

Every finite float is shown as a whole number, a proper fraction or a mixed
fraction, with a sign only at the front, the fraction in lowest terms, its
denominator from 2 to 1000, and no zero whole part or negative zero.
"""

import re
from math import gcd

from hypothesis import given, settings
from hypothesis import strategies as st

from humanize.number import fractional

strategies = {
    "x": st.floats(-5, 5)
    | st.floats(allow_nan=False, allow_infinity=False)
    | st.builds(
        lambda n, e: n + e,
        st.integers(-50, 50),
        st.sampled_from([-1e-7, 1e-7, -0.0005, 0.0005, -0.001, 0.001, 0.0]),
    ),
}


def check(x):
    out = fractional(x)
    assert out != "-0", (x, out)
    if re.fullmatch("-?[0-9]+", out):
        return
    m = re.fullmatch("-?(?:([0-9]+) )?([0-9]+)/([0-9]+)", out)
    assert m, (x, out)
    whole, num, den = m.groups()
    num, den = int(num), int(den)
    assert whole is None or int(whole) > 0, (x, out)
    assert 2 <= den <= 1000, (x, out)
    assert 0 < num < den, (x, out)
    assert gcd(num, den) == 1, (x, out)


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_fractional_canonical_form(x):
    check(x)
