"""Property: ordinal() falls back to str(value) for values int() cannot convert.

Target: src/humanize/number.py::ordinal
Claim: A value that int() cannot convert is returned as str(value) without
raising, for either gender.
"""

from hypothesis import given, settings
from hypothesis import strategies as st

from humanize.number import ordinal


def not_int(value):
    try:
        int(value)
    except (TypeError, ValueError):
        return True
    return False


strategies = {
    "value": (
        st.text(alphabet="0123.- x", max_size=20)
        | st.builds(lambda a, b: f"{a}.{b}", st.integers(-200, 200), st.integers(0, 99))
        | st.lists(st.integers(-5, 5), max_size=5)
        | st.none()
    ).filter(not_int),
    "gender": st.sampled_from(["male", "female"]),
}


def check(value, gender):
    out = ordinal(value, gender)
    assert out == str(value), (value, gender, out)


@settings(max_examples=2000, deadline=None)
@given(**strategies)
def test_ordinal_non_integer_input_falls_back_to_str(value, gender):
    check(value, gender)
