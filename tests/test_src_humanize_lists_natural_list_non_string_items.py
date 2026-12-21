"""Property: src.humanize.lists.natural_list#non-string-items.

Items of any type, including falsy ones such as 0, None and False, are treated
exactly like their str() text, and the input list is left unchanged.
"""

from hypothesis import given
from hypothesis import strategies as st

from humanize.lists import natural_list

strategies = {
    "items": st.lists(
        st.none()
        | st.booleans()
        | st.integers(-1000, 1000)
        | st.floats(-1e6, 1e6)
        | st.text(alphabet="ab", max_size=4)
        | st.tuples(st.integers(0, 9), st.integers(0, 9)),
        max_size=15,
    ),
}


def check(items):
    original = list(items)
    out = natural_list(items)
    from_text = natural_list([str(x) for x in original])
    assert out == from_text, (original, out, from_text)
    assert items == original, (original, items)


@given(**strategies)
def test_natural_list_non_string_items(items):
    check(items)
