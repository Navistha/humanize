"""Property test: src.humanize.number.ordinal#int-convertible-forms-agree.

A float or integer string that int() converts to n gives the same ordinal
as n itself.
"""

from hypothesis import event, given, settings
from hypothesis import strategies as st

from humanize.number import ordinal

strategies = {
    "n": st.integers(-130, 130) | st.integers(-2**50, 2**50),
    "frac": st.sampled_from([0.0, 0.25, 0.5, 0.75]),
    "pad": st.sampled_from(["", " ", "\n"]),
}


def check(n, frac, pad):
    as_float = n + frac if n >= 0 else n - frac
    as_text = pad + str(n) + pad
    expected = ordinal(n)
    from_float, from_text = ordinal(as_float), ordinal(as_text)
    assert from_float == expected, (n, frac, as_float, from_float, expected)
    assert from_text == expected, (n, pad, as_text, from_text, expected)


def _record_bins(n, frac, pad):
    if n == 0:
        event("bin: zero")
    if n < 0 and frac > 0:
        event("bin: negative-fraction")
    if frac == 0.75:
        event("bin: rounding-would-change-it")
    if pad != "":
        event("bin: padded-string")


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_ordinal_int_convertible_forms_agree(n, frac, pad):
    _record_bins(n, frac, pad)
    check(n, frac, pad)
