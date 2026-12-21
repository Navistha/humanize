"""Property: src.humanize.number.intword#non-numeric-returned-as-text.

A value that cannot be read as a number, including None, comes back as its
plain string form instead of raising.
"""

from hypothesis import given
from hypothesis import strategies as st

from humanize.number import intword

strategies = {
    "value": st.one_of(
        st.none(),
        st.text(alphabet="xkz,.- ", max_size=20),
        st.integers(-10**12, 10**12).map(lambda n: f"{n}k"),
    )
}


def check(value):
    out = intword(value)
    assert isinstance(out, str), (value, out)
    assert out == str(value), (value, out)


@given(**strategies)
def test_intword_non_numeric_returned_as_text(value):
    check(value)
