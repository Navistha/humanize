from hypothesis import given
from hypothesis import strategies as st

from humanize.number import apnumber

strategies = {
    "number": st.integers(-20, 20) | st.integers(-10**25, 10**25),
    "zeros": st.integers(0, 3),
    "pad": st.sampled_from(["", " ", "\n", "\t "]),
}


def check(number, zeros, pad):
    sign = '-' if number < 0 else ''
    text = pad + sign + '0' * zeros + str(abs(number)) + pad
    from_text, from_int = apnumber(text), apnumber(number)
    assert from_text == from_int, (number, zeros, pad, text, from_text, from_int)


@given(**strategies)
def test_apnumber_integer_text_matches_integer(number, zeros, pad):
    """A string that int() can parse gives the same result as the integer it
    represents, including with surrounding spaces or leading zeros."""
    check(number, zeros, pad)
