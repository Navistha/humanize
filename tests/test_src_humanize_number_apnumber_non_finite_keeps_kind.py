"""Property: src.humanize.number.apnumber#non-finite-keeps-kind

A non-finite value gives the same string whether passed as a float or as
text, and that string still denotes the same infinity sign or NaN.
"""

import math

from hypothesis import given
from hypothesis import strategies as st

from humanize.number import apnumber

strategies = {
    "text": st.sampled_from(
        [
            "inf",
            "+inf",
            "-inf",
            "INF",
            "Infinity",
            "-Infinity",
            "nan",
            "NaN",
            "-nan",
            " inf ",
            "1e999",
            "-1e999",
        ]
    )
}


def check(text):
    number = float(text)
    from_text, from_float = apnumber(text), apnumber(number)
    assert isinstance(from_text, str), (text, from_text)
    assert from_text == from_float, (text, from_text, from_float)
    parsed = float(from_float)
    if math.isnan(number):
        assert math.isnan(parsed), (text, from_float)
    else:
        assert parsed == number, (text, from_float)


@given(text=strategies["text"])
def test_apnumber_non_finite_keeps_kind(text):
    check(text)
