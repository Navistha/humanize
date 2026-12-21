"""Property: apnumber() returns non-integer input unchanged as str(value).

Target: src/humanize/number.py::apnumber
Claim: None and text that int() cannot parse, other than spellings of
non-finite numbers, come back as str(value) without any change.
"""

from hypothesis import given, settings
from hypothesis import strategies as st

from humanize.number import apnumber


def not_intable(text):
    try:
        int(text)
    except ValueError:
        return True
    return False


strategies = {
    "value": st.one_of(
        st.none(),
        st.sampled_from(["", " ", "foo", "1.5", "7.0", " 5.0 ", "-0.0"]),
        st.text(alphabet="fox .-+057", max_size=20).filter(not_intable),
    )
}


def check(value):
    out = apnumber(value)
    assert isinstance(out, str), (value, out)
    assert out == str(value), (value, out)


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_apnumber_non_integer_input_unchanged(value):
    check(value)
